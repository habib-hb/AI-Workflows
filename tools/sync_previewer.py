#!/usr/bin/env python3
"""Generate previewer/snapshot.json and inject it into previewer/index.html.

Stdlib-only and deterministic (aside from the Asia/Dhaka snapshot_at timestamp).
"""

from __future__ import annotations

import argparse
from datetime import datetime, timedelta, timezone
import json
import os
from pathlib import Path
import sys

REPO_NAME = "habib-hb/AI-Workflows"
BRANCH_NAME = "main"
DHAKA_TZ = timezone(timedelta(hours=6), name="Asia/Dhaka")

INDEX_REL_PATH = "previewer/index.html"
SNAPSHOT_REL_PATH = "previewer/snapshot.json"
EXCLUDED_DIRS = frozenset({".git", "__pycache__"})
EXCLUDED_REL_PATHS = frozenset({SNAPSHOT_REL_PATH})

SNAPSHOT_START = "const SNAPSHOT = "
SNAPSHOT_END = ";\n\n(() => {"
MAX_COMMITS = 10


def count_lines(text: str) -> int:
    """Count lines consistently with previewer/index.html."""
    if not text:
        return 0
    normalized = text.replace("\r\n", "\n").replace("\r", "\n")
    if normalized.endswith("\n"):
        normalized = normalized[:-1]
    return normalized.count("\n") + 1


def replace_snapshot_span(html: str, payload: str) -> str:
    """Replace the value between SNAPSHOT_START and SNAPSHOT_END."""
    start_idx = html.find(SNAPSHOT_START)
    if start_idx == -1:
        raise ValueError(f"Missing start marker in {INDEX_REL_PATH}: {SNAPSHOT_START!r}")
    val_start = start_idx + len(SNAPSHOT_START)
    end_idx = html.find(SNAPSHOT_END, val_start)
    if end_idx == -1:
        raise ValueError(f"Missing end marker in {INDEX_REL_PATH}: {SNAPSHOT_END!r}")
    return html[:val_start] + payload + html[end_idx:]


def load_existing_commits(snapshot_path: Path) -> list[dict[str, object]]:
    """Preserve commits from an existing previewer/snapshot.json if present."""
    if not snapshot_path.exists():
        return []
    data = json.loads(snapshot_path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"Existing {SNAPSHOT_REL_PATH} must be a JSON object")
    commits = data.get("commits", [])
    if not isinstance(commits, list):
        raise ValueError(f"Existing {SNAPSHOT_REL_PATH} 'commits' must be a list")
    return [c for c in commits if isinstance(c, dict)]


def load_commit_json(commit_path: Path) -> dict[str, object]:
    """Load and validate a single commit dict passed via --commit-json."""
    data = json.loads(commit_path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("--commit-json must contain a JSON object")
    required = ("sha", "message", "date", "author", "changed")
    missing = [key for key in required if key not in data]
    if missing:
        raise ValueError(f"--commit-json missing required keys: {', '.join(missing)}")
    sha = data["sha"]
    if not isinstance(sha, str) or not sha.strip():
        raise ValueError("--commit-json 'sha' must be a non-empty string")
    raw_changed = data["changed"]
    if not isinstance(raw_changed, list):
        raise ValueError("--commit-json 'changed' must be a list")

    changed: list[dict[str, object]] = []
    for idx, entry in enumerate(raw_changed):
        if not isinstance(entry, dict):
            raise ValueError(f"--commit-json changed[{idx}] must be an object")
        entry_missing = [
            key for key in ("path", "status", "additions", "deletions") if key not in entry
        ]
        if entry_missing:
            raise ValueError(
                f"--commit-json changed[{idx}] missing keys: {', '.join(entry_missing)}"
            )
        changed.append(
            {
                "path": str(entry["path"]),
                "status": str(entry["status"]),
                "additions": int(entry["additions"]),
                "deletions": int(entry["deletions"]),
            }
        )

    return {
        "sha": sha,
        "message": str(data["message"]),
        "date": str(data["date"]),
        "author": str(data["author"]),
        "changed": changed,
    }


def merge_commits(
    existing: list[dict[str, object]],
    prepended: dict[str, object] | None,
) -> list[dict[str, object]]:
    """Prepend optional commit, dedupe by sha, and cap at MAX_COMMITS."""
    combined = ([prepended] if prepended is not None else []) + existing
    merged: list[dict[str, object]] = []
    seen_shas: set[str] = set()
    for commit in combined:
        sha = str(commit.get("sha", ""))
        if sha:
            if sha in seen_shas:
                continue
            seen_shas.add(sha)
        merged.append(commit)
        if len(merged) >= MAX_COMMITS:
            break
    return merged


def collect_files(
    repo_root: Path,
    index_placeholder: str,
) -> tuple[list[dict[str, object]], list[str]]:
    """Recursively collect UTF-8 text files sorted by POSIX relative path."""
    files: list[dict[str, object]] = []
    skipped: list[str] = []

    for root, dirs, filenames in os.walk(repo_root, followlinks=False):
        dirs[:] = sorted(d for d in dirs if d not in EXCLUDED_DIRS)
        root_path = Path(root)
        for filename in sorted(filenames):
            full_path = root_path / filename
            if full_path.is_symlink() or not full_path.is_file():
                continue
            rel_posix = full_path.relative_to(repo_root).as_posix()
            if rel_posix in EXCLUDED_REL_PATHS:
                continue
            if rel_posix == INDEX_REL_PATH:
                content = index_placeholder
                size = len(content.encode("utf-8"))
                lines = count_lines(content)
            else:
                raw = full_path.read_bytes()
                if b"\x00" in raw:
                    skipped.append(rel_posix)
                    continue
                try:
                    content = raw.decode("utf-8")
                except UnicodeDecodeError:
                    skipped.append(rel_posix)
                    continue
                size = len(raw)
                lines = count_lines(content)
            files.append(
                {
                    "path": rel_posix,
                    "size": size,
                    "lines": lines,
                    "content": content,
                }
            )

    files.sort(key=lambda item: str(item["path"]))
    skipped.sort()
    return files, skipped


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Rebuild previewer/snapshot.json and inject it into previewer/index.html."
    )
    parser.add_argument(
        "--commit-json",
        dest="commit_json",
        default=None,
        metavar="FILE",
        help="Optional JSON file with one commit object to prepend (deduped by sha, capped at 10).",
    )
    return parser.parse_args(argv)


def sync(commit_json_path: str | None) -> dict[str, object]:
    repo_root = Path(__file__).resolve().parent.parent
    index_path = repo_root / INDEX_REL_PATH
    snapshot_path = repo_root / SNAPSHOT_REL_PATH

    if not index_path.is_file():
        raise FileNotFoundError(f"Missing previewer HTML: {INDEX_REL_PATH}")

    index_html = index_path.read_text(encoding="utf-8")
    # Validate markers early and build the non-recursive null-placeholder copy.
    index_placeholder = replace_snapshot_span(index_html, "null")

    existing_commits = load_existing_commits(snapshot_path)
    new_commit = load_commit_json(Path(commit_json_path)) if commit_json_path else None
    commits = merge_commits(existing_commits, new_commit)

    files, skipped = collect_files(repo_root, index_placeholder)
    snapshot_at = datetime.now(DHAKA_TZ).isoformat()

    snapshot = {
        "repo": REPO_NAME,
        "branch": BRANCH_NAME,
        "snapshot_at": snapshot_at,
        "commits": commits,
        "files": files,
    }

    # Escape "</" so embedded "</script>" sequences cannot close the HTML script tag.
    snapshot_json = json.dumps(snapshot, ensure_ascii=False).replace("</", "<\\/")
    updated_index_html = replace_snapshot_span(index_html, snapshot_json)

    snapshot_bytes = snapshot_json.encode("utf-8")
    index_bytes = updated_index_html.encode("utf-8")

    snapshot_path.parent.mkdir(parents=True, exist_ok=True)
    snapshot_path.write_bytes(snapshot_bytes)
    index_path.write_bytes(index_bytes)

    return {
        "ok": True,
        "snapshot_at": snapshot_at,
        "files": len(files),
        "commits": len(commits),
        "skipped": skipped,
        "bytes": {
            "snapshot": len(snapshot_bytes),
            "index": len(index_bytes),
        },
    }


def main(argv: list[str] | None = None) -> int:
    try:
        args = parse_args(argv)
        result = sync(args.commit_json)
    except Exception as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, ensure_ascii=False))
        return 1
    print(json.dumps(result, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
