# Frame House LIVE ACTION — Platform Configuration (lean card)

## Image route
All images — sheets, plates, keyframes, inserts, Habib-ordered repairs — in
**Flow, Nano Banana 2.1, native 1K only, no upscale, x1 per locked prompt.**
No substitute model/resolution. Download single original (never preview/
screenshot/enhanced), `verify-image` (1K long edge, ratio within 2%), record
filename/dimensions/prompt+sidecar in manifest. Upscale-only = stop/report.

## Thinking route
Gemini latest frontier, High thinking (Neon High now; fallback another
frontier High, exact model recorded) writes text only, never images. Fresh
chat per operation/interval. Packet = step file + one style file
(`style-cinematic.md`/`style-iphone.md`/`style-tv-show.md`/
`style-real-life-ad.md`) + script capsule + actual labelled images. Upload
failure stops leg. One unit/prompt per message; verbatim transfer to Flow.

## Prompt format
Starter line + raw valid JSON, prose in string fields, no fences/outside
prose. Visual handles only; ratio in tool UI, never in prompt text; no tags/
placeholders; negations in `never`. Keyframe ratio = video ratio, full frame.

## Slots and jurisdiction
Keyframes/inserts: `slot_1` = approved location plate for the current place,
always (t=0, close-ups, cutaways, first frame after a transition included);
`slot_2` = previous frame (t>0). Then only minimal supporting sheets the
interval needs, declared order: identity/wardrobe, prop/product, scale,
acting. Acting Pose Sheet attaches when a slot is free, never displacing
slot_1/slot_2; its pose logic is always quoted in `acting_block`. Scale
measurements ride as written `scale_lock` (cm) when the Scale Sheet takes no
slot; never drop both.
**Jurisdiction:** plate wins fixed architecture/geography/furniture grids;
previous frame wins carried texture/material/colour/weathering, blocking,
prop/wardrobe state; both override doc/capsule wording; sheets govern only
detail neither image shows. State each slot's role in words.

## Script plumbing (deterministic; judgement stays human/Gemini/Flow)
`~/workspace/frame-house/tools/framehouse_plumbing.py`; one JSON object per
call; nonzero/`"ok": false` = stop that leg, report verbatim, no hand workaround.
- `verify-image --file <path> --ratio <W:H>`
- `validate-prompt --prompt <path> --sidecar <path> [--base-dir <dir>]` —
  persistence gate before every Flow submit: JSON parses; required fields
  present (`acting_block`, preflight/conflict table, `texture_lock`,
  `motivation_spatial_check`, `geography_fingerprint`,
  `attachment_manifest` where the step requires them); slot order/hashes/
  dimensions match files on disk. One mechanical bounce to Gemini, then
  stop/report. Attachment-manifest mismatch = hard block, do not submit.
- `assemble-capsule --manifest <path> --interval <id> --out <path>` — script
  capsule from manifest + sidecars; invents nothing, never retyped.
- `timeline-collage`, `verify-run`, `archive-update` per Step 5.
- `drive-upload` always `--dry-run` unless Habib explicitly approves real
  upload; owner main account only, verified.

## Batch and judgement
Habib commands batch scope. Operator executes x1 per prompt, sends every
result defective-or-not, chains the next frame from the actual previous
frame, no lock freeze, no mid-batch analysis. Habib judges and root-causes;
regeneration/repair single and only on his order. Mechanical blockers only
(upload failure, gate rejection after one bounce, Flow/sign-in block,
missing locked asset) stop a batch. No operator visual QA at any stage.

## Environment and record
Cloud browser Environment 1 only; if sign-in/blocked, preserve checkpoints
and report — never switch environment. Manifest records: style + style file,
Capture & Look Lock, ratio, dialogue language/gloss, Gemini model, account,
environment, x1 counts, batch scope, gate states, locked filenames.
