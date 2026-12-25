# Feedback

## P0 — Pipeline-Breaking Gaps & Hard-Stops

### P0-1
- (1) Segment name: `style-2d.md`
- (2) Problem: Triggers an immediate Step 1 hard-stop. Step 1 requires the style file to supply a verbatim 5-axis lock string, `cs-slot` palette tokens, a `flat_gray_close` block, and a verbatim `motion_cadence_lock`. `style-2d.md` is missing the verbatim 5-axis lock template, `cs-slot` palette tokens, and `motion_cadence_lock`, and carries legacy `keyframes` / `plates` / `turnaround` / `Nano Banana 2.1` terminology.
- (3) Exact replacement/addition clause: Insert the following block immediately before `<!-- /SEGMENT: style-2d.md -->`:

```markdown
## Verbatim Locks (Step 1 Mandatory Supply)
- `style_lock` (Step 1 fills `[brackets]` once; copy verbatim into manifest and every prompt):
  "5-axis style lock (2D): proportion [head units, limb length, shape language, silhouette exaggeration tier]; linework/shader/clay surface [locked variant: vector|painterly|hand-drawn, contour rule, line colour, shadow-shape count and edge type]; colour script [per-beat cs-slot palette, limited palette list, shadow colour family]; texture tier [clean digital|brush texture|paper tooth, grain strength, single tier everywhere]; motion language [hold length, squash/stretch allowance, smear style, camera move rules]."
- `cs_slot_tokens` (select one per beat in Step 1 Beat Sheet):
  - `cs-warm-day`: muted warm ochre/cream key, cool slate-blue graphic shadows, terracotta accent
  - `cs-cool-dusk`: desaturated indigo/teal ambient, deep plum shadow shapes, amber practical accent
  - `cs-neutral-overcast`: soft parchment/sage midtones, charcoal-gray shadow shapes, rust accent
  - `cs-high-contrast-night`: deep navy/charcoal ground, crisp warm-yellow key shapes, cyan rim accent
- `flat_gray_close` (verbatim):
  "Locked 2D variant held exactly across all panels, flat shadowless 18% neutral gray field, identical gray in every panel, no floor, no horizon, no cast shadow, no gradient, clean silhouette termination, no photographic light or texture."
- `motion_cadence_lock` (verbatim):
  "2D drawn animation cadence on 2s/3s stepped timing with deliberate held poses, clean anticipation-action-settle arcs, locked variant secondary motion (graphic arcs/stroke drag/subtle line boil), and restrained camera moves; zero 3D interpolation, zero photorealistic motion blur, zero live-action cloth or skin physics."
```

- (4) Reason: Unblocks Step 1's mandatory style-supply check and gives Step 2, Step 3, Step 4, and Step 5 deterministic verbatim strings without inventing values in a fresh session.

### P0-2
- (1) Segment name: `style-3d.md`
- (2) Problem: Triggers an immediate Step 1 hard-stop. Missing verbatim 5-axis lock template, `cs-slot` palette tokens, and verbatim `motion_cadence_lock`. Also contains legacy `keyframes` / `plates` / `turnaround` / `Nano Banana 2.1` terminology.
- (3) Exact replacement/addition clause: Insert the following block immediately before `<!-- /SEGMENT: style-3d.md -->`:

```markdown
## Verbatim Locks (Step 1 Mandatory Supply)
- `style_lock` (Step 1 fills `[brackets]` once; copy verbatim into manifest and every prompt):
  "5-axis style lock (Stylized 3D): proportion [head units, limb/hand scale, sculpt exaggeration, silhouette shape language]; linework/shader/clay surface [shader tier A/B/C, light-band count, shadow softness, specular/rim rule, edge treatment]; colour script [per-beat cs-slot palette, albedo palette, shadow/bounce colour family]; texture tier [flat albedo|painted texture|sculpted detail, texture scale, single tier everywhere]; motion language [squash/stretch allowance, stepped vs smooth timing, camera move rules]."
- `cs_slot_tokens` (select one per beat in Step 1 Beat Sheet):
  - `cs-warm-day`: warm sandstone/cream diffuse key, soft violet-blue bounce shadows, coral accent
  - `cs-cool-dusk`: slate-blue ambient diffuse, deep indigo contact shadows, warm tungsten accent
  - `cs-neutral-overcast`: balanced matte gray-green/ochre albedo, soft neutral-blue shadows, ochre accent
  - `cs-high-contrast-night`: deep charcoal-blue key falloff, crisp warm practical pools, cool teal rim accent
- `flat_gray_close` (verbatim):
  "Locked stylized 3D shader tier held exactly across all panels, flat shadowless 18% neutral gray field, identical gray in every panel, no floor, no horizon, no cast shadow, no gradient, no environment reflections, no photographic light."
- `motion_cadence_lock` (verbatim):
  "Stylized 3D posed-volume animation with clear line of action, weight shift, anticipation-overshoot-settle, and locked stepped or restrained-smooth timing; simplified secondary mass motion only; zero photorealistic PBR sheen, zero live-action mocap jitter, zero optical depth-of-field or bloom drift."
```

- (4) Reason: Satisfies Step 1's mandatory style-supply contract and aligns `style-3d.md` with Step 2–5 manifest and prompt consumers.

### P0-3
- (1) Segment name: `style-anime.md`
- (2) Problem: Triggers an immediate Step 1 hard-stop. Missing `cs-slot` palette tokens and verbatim `motion_cadence_lock`. Additionally, its existing `## Verbatim 5-axis string` references legacy `capsule` and `five_axis_verbatim` identifiers instead of `manifest.json` and `style_lock`.
- (3) Exact replacement/addition clause: Replace the existing `## Verbatim 5-axis string` section (just before `<!-- /SEGMENT: style-anime.md -->`) with:

```markdown
## Verbatim Locks (Step 1 Mandatory Supply)
- `style_lock` (Step 1 fills `[brackets]` once; copy verbatim into manifest and every prompt):
  "5-axis style lock (Anime): proportion [head units, eye size/placement, limb length, stylisation tier]; linework/shader/clay surface [ink weight/colour, cel tone count, shadow-edge hardness, hair-clump rule]; colour script [per-beat cs-slot palette, skin/hair/clothing colour design, shadow colour family]; texture tier [flat fill, grain/paper-tooth strength, BG paint medium]; motion language [held frames, 2s/3s stepped cadence, BG pan/cut-in rules]."
- `cs_slot_tokens` (select one per beat in Step 1 Beat Sheet):
  - `cs-warm-day`: sunlit cel cream/sky-blue haikei, crisp cool-violet cel shadows, vermilion accent
  - `cs-cool-dusk`: gouache twilight indigo/rose haikei, deep plum cel shadows, warm lantern-gold accent
  - `cs-neutral-overcast`: muted sage/slate wash haikei, cool gray-blue cel shadows, ochre accent
  - `cs-high-contrast-night`: deep navy/black haikei, sharp warm-amber cel highlights, cyan rim accent
- `flat_gray_close` (verbatim):
  "Pure flat colour-design fills with zero cast light, consistent ink weight across all panels, exact hair silhouette clumps with no stray photoreal hairs, clean silhouette termination against a flat shadowless 18% neutral gray field, identical gray in every panel, no floor, no horizon, no shadow of any kind."
- `motion_cadence_lock` (verbatim):
  "Limited anime cel cadence on 2s/3s stepped action with held frames (tome-e), anticipation-smear-settle, lock-offs, slow painted BG pans, and sharp cut-ins; zero continuous 3D camera drift, zero glossy 3D cel shading, zero live-action cloth or skin physics."
```

- (4) Reason: Removes legacy `capsule`/`five_axis_verbatim` mismatch, supplies the missing `cs_slot_tokens` and `motion_cadence_lock`, and prevents a Step 1 hard-stop.

### P0-4
- (1) Segment name: `style-clay-stop-motion.md`
- (2) Problem: Triggers an immediate Step 1 hard-stop. Missing verbatim 5-axis lock template, `cs-slot` palette tokens, and verbatim `motion_cadence_lock`. Also contains legacy `keyframes` / `plates` / `Nano Banana 2.1` terminology.
- (3) Exact replacement/addition clause: Insert the following block immediately before `<!-- /SEGMENT: style-clay-stop-motion.md -->`:

```markdown
## Verbatim Locks (Step 1 Mandatory Supply)
- `style_lock` (Step 1 fills `[brackets]` once; copy verbatim into manifest and every prompt):
  "5-axis style lock (Clay/Stop-Motion): proportion [head units, limb thickness, figure-to-set scale ratio, sculpt exaggeration]; linework/shader/clay surface [clay finish matte/slight sheen, fingerprint/tool-mark visibility, seam rule, eye/mouth construction]; colour script [per-beat cs-slot palette, clay colour palette, painted backdrop family]; texture tier [fingerprint strength, miniature set material mix, backdrop paint texture, single craft tier]; motion language [stepped frame-rate feel, hold length, squash by re-sculpting, camera move limits]."
- `cs_slot_tokens` (select one per beat in Step 1 Beat Sheet):
  - `cs-warm-day`: warm miniature tungsten-daylight key, soft earthy-brown contact shadows, ochre clay accent
  - `cs-cool-dusk`: cool painted-backdrop blue ambient, deep umber practical shadows, warm lamp-amber accent
  - `cs-neutral-overcast`: diffused studio-softbox miniature light, muted slate-gray shadows, muted brick accent
  - `cs-high-contrast-night`: tight practical miniature key pool, deep charcoal falloff, cool moonlight rim accent
- `flat_gray_close` (verbatim):
  "Hand-modelled clay figure with visible fingerprint and tool marks, flat shadowless 18% neutral gray field, identical gray in every panel, no floor, no horizon, no cast shadow, no gradient, no photographic room or full-size props."
- `motion_cadence_lock` (verbatim):
  "Stop-motion stepped frame-by-frame cadence with subtle frame-to-frame clay surface pulse, re-sculpted squash/anticipation/settle, handmade stepped secondary motion, and locked miniature camera moves; zero smooth digital interpolation, zero CGI plastic sheen, zero full-scale live-action physics."
```

- (4) Reason: Unblocks Step 1 and ensures Step 5 video prompts enforce stop-motion cadence and reject smooth CGI interpolation.

### P0-5
- (1) Segment name: `style-other-animation.md`
- (2) Problem: Triggers an immediate Step 1 hard-stop. Missing verbatim 5-axis lock template, `cs-slot` palette tokens, and verbatim `motion_cadence_lock`. Also contains legacy `plates` / `Nano Banana 2.1` terminology.
- (3) Exact replacement/addition clause: Insert the following block immediately before `<!-- /SEGMENT: style-other-animation.md -->`:

```markdown
## Verbatim Locks (Step 1 Mandatory Supply)
- `style_lock` (Step 1 fills `[brackets]` once; copy verbatim into manifest and every prompt):
  "5-axis style lock (Custom/Hybrid): proportion [head units/scale ratio per layer, shape language, exaggeration tier]; linework/shader/clay surface [declared medium per layer, contour/shading/material finish, edge logic]; colour script [per-beat cs-slot palette, palette per layer, shadow colour family]; texture tier [single declared simplification tier, per-layer texture strength]; motion language [timing per layer, squash allowance, camera rules, inter-layer motion rule]."
- `cs_slot_tokens` (select one per beat in Step 1 Beat Sheet; Step 1 may specialize per declared medium):
  - `cs-warm-day`: warm daylight key across declared layers, cool desaturated shadow family, primary craft accent
  - `cs-cool-dusk`: cool twilight ambient across declared layers, deep shadow-gap contrast, warm practical accent
  - `cs-neutral-overcast`: even diffused midtones across declared layers, soft neutral shadows, muted accent
  - `cs-high-contrast-night`: dark ground layer, crisp isolated key pools, high-contrast rim/edge accent
- `flat_gray_close` (verbatim):
  "Declared custom medium and tier held exactly across all panels, flat shadowless 18% neutral gray field, identical gray in every panel, no floor, no horizon, no cast shadow, no gradient, no undeclared photographic light or texture."
- `motion_cadence_lock` (verbatim):
  "Declared hybrid/custom animation cadence holding exact per-layer timing (stepped/held/smooth as locked), material-true secondary motion, and locked camera discipline; zero undeclared medium drift, zero photorealistic bleed into non-photographic layers, zero live-action skin/cloth physics."
```

- (4) Reason: Unblocks Step 1 for custom/hybrid runs while preserving the segment's recipe-first discipline.

### P0-6
- (1) Segment name: `frame_house_step3_chosen_world_sheets.md`
- (2) Problem: Producer/consumer deadlock on `style_lock_sha256`. Router (`frame_house_router.md`) forbids LLMs without code from computing hashes and instructs them to set `PENDING_TOOL_HASH`. Step 2 consolidation is an LLM chat, so it writes `PENDING_TOOL_HASH`. Step 3 never computes the hash, and Step 4 Mechanical Gate #4 hard-stops on `PENDING_TOOL_HASH`. No step ever resolves `PENDING_TOOL_HASH`.
- (3) Exact replacement/addition clause: Append to the final paragraph of `## Execution, Crop, Plan, Manifest` (immediately before `<!-- /SEGMENT: frame_house_step3_chosen_world_sheets.md -->`):

```
During deterministic crop/consolidation script execution, compute `style_lock_sha256` as the lowercase hex SHA-256 of the UTF-8 `style_lock` string (no trailing newline) and replace `PENDING_TOOL_HASH` in `manifest.json` before handing off to Step 4.
```

- (4) Reason: Step 3 already requires deterministic code execution (Pillow/ImageMagick cropping and SVG/PNG plan generation), making it the exact producer boundary to replace `PENDING_TOOL_HASH` so Step 4's Mechanical Gate #4 can pass.

## P1 — Cross-Segment Contradictions & Producer/Consumer Breaks

### P1-1
- (1) Segment name: `frame_house_step2_casting_world_variants.md`
- (2) Problem: Naming contradiction and missing `no_text_rule` in the Character JSON skeleton. Step 1 requires `flat_gray_close` from the style file, but Step 2's Character skeleton uses `"background":"<casting ground>"` instead of explicitly binding `flat_gray_close`, and omits `no_text_rule` (while Location JSON and all Step 3 skeletons include `no_text_rule` verbatim).
- (3) Exact replacement/addition clause: Replace the `Character:` line under `## Skeletons` (inside `<!-- SEGMENT: frame_house_step2_casting_world_variants.md -->`) with:

```
Character: {"asset":"char-<slug>-var<A-D>","style_lock":"<verbatim>","subject":"<handle+archetype>","scale_anchor":"<head-units and lead ratios, never cm>","pose_framing":"full-body front dead-on neutral centered","wardrobe":"<base handle>","background":"<verbatim flat_gray_close from style file>","no_text_rule":"NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim.","never":["dynamic pose","angled camera","text","labels","props","extra characters"]}
```

- (4) Reason: Closes the producer/consumer naming gap between Step 1's `flat_gray_close` and Step 2's casting ground, and enforces uniform `no_text_rule` protection across every image prompt.

### P1-2
- (1) Segment name: `frame_house_step3_chosen_world_sheets.md`
- (2) Problem: Two producer/consumer ambiguities between Step 3 and Step 4/5: (a) Step 3 does not explicitly state that 2-panel `act-char-<slug>-beat<NN>.png` action sheets are kept uncropped (a fresh session may accidentally crop them like 2x2 grids); (b) `beats[].non_hero_props` format is unspecified, while Step 4's Mechanical Gate #3 exempts "non-hero tags" and resolves them as `"<id> (non-hero, text-only)"`.
- (3) Exact replacement/addition clause: Replace the sentence `Crop deterministic Pillow/ImageMagick exact halves, raw archive/raw-grids/, seam inspect, crops exempt FILE-1K.` in `## Execution, Crop, Plan, Manifest` (inside `<!-- SEGMENT: frame_house_step3_chosen_world_sheets.md -->`) with:

```
Crop 2x2 location and prop grids deterministically via Pillow/ImageMagick exact halves, archive raw grids to archive/raw-grids/, seam inspect, crops exempt FILE-1K. Do NOT crop 2-panel action sheets (`act-char-<slug>-beat<NN>.png`); keep them as single 1K reference images. Record `beats[].non_hero_props` as bare prop IDs (`["prop-<slug>"]`) for Step 4 text-only tag resolution.
```

- (4) Reason: Prevents destructive cropping of action sheets and guarantees `beats[].non_hero_props` matches Step 4's resolution and Mechanical Gate #3 exemption.

### P1-3
- (1) Segment name: `style-2d.md`, `style-3d.md`, `style-anime.md`, `style-clay-stop-motion.md`, `style-other-animation.md`
- (2) Problem: Legacy pipeline terminology (`keyframes`, `plates`, `turnaround`, `Nano Banana 2.1`) contradicts the current Frame House Animation pipeline (Step 2 casting/world variants, Step 3 2x2 grids/action sheets, Step 5 video segments, model-agnostic Flow Contract).
- (3) Exact replacement/addition clause: In each of the five style segments, immediately after `## Purpose / scope` (inside each respective `<!-- SEGMENT: style-*.md -->` block), add the following compatibility note:

```
> **Pipeline Term Mapping:** In this workflow, "sheets/turnaround" = Step 2 casting variants & Step 3 outfit/action/prop sheets; "plates" = Step 2 world variants & Step 3 2x2 location grids; "frames/keyframes" = Step 5 generated video segments. Image generation follows the Router Flow Contract (native 1K, 1024px long edge, no upscaling).
```

- (4) Reason: Eliminates fresh-session confusion caused by legacy keyframe/plate/model-name references without rewriting the style bodies.

### P1-4
- (1) Segment name: `frame_house_step5_video_prompt_forge.md`
- (2) Problem: Pruning rule ambiguity on `seg-01`. Step 5 states: `Prune priority last-frame, action/outfit/base, primary location, hero prop, secondary char, secondary crops; never drop first two, exceed stops.` Because `seg-01` has no `last-frame`, "never drop first two" is ambiguous on `seg-01` (does it mean drop-protect `action/outfit/base` + `primary location`, or only `action/outfit/base`?).
- (3) Exact replacement/addition clause: Replace `Prune priority last-frame, action/outfit/base, primary location, hero prop, secondary char, secondary crops; never drop first two, exceed stops.` in `## Packing and Pruning` (inside `<!-- SEGMENT: frame_house_step5_video_prompt_forge.md -->`) with:

```
Prune priority (highest to lowest): 1. last-frame (seg-02..NN only), 2. action/outfit/base, 3. primary location, 4. hero prop, 5. secondary char, 6. secondary crops. Never drop mandatory floor: tiers 2+3 on seg-01, tiers 1+2 on seg-02..NN; if mandatory floor exceeds max_ref_images, stop.
```

- (4) Reason: Makes `seg-01` vs `seg-02..NN` pruning deterministic in a fresh session and prevents accidental dropping of the primary location on `seg-01`.

## P2 — Fresh-Session Executability & Clarity

### P2-1
- (1) Segment name: `frame_house_step4_prompt_pack.md`
- (2) Problem: Step 4's `## Pack` and `## Mechanical Gate` reference `style-lock.txt` and `motion_cadence_lock.txt` inside the zip, but do not explicitly instruct the Step 4 script to *emit* these two files directly from `manifest.json` (`style_lock` and `motion_cadence_lock`), nor specify UTF-8 encoding without trailing newline so byte+hash checks are reproducible.
- (3) Exact replacement/addition clause: Insert immediately after `Zip manifest.json, style-lock.txt, motion_cadence_lock.txt, beat-sheet.txt resolved from beats[], character/, location/, props/, non-generator-ref/.` in `## Pack` (inside `<!-- SEGMENT: frame_house_step4_prompt_pack.md -->`):

```
Script writes `style-lock.txt` and `motion_cadence_lock.txt` directly from `manifest.json` fields `style_lock` and `motion_cadence_lock` (UTF-8, no trailing newline) before running Mechanical Gate #4.
```

- (4) Reason: Prevents a fresh-session script from failing with "file not found" or trailing-newline SHA-256 mismatches.

### P2-2
- (1) Segment name: `frame_house_router.md`
- (2) Problem: Track Guard states `Step/style/manifest share track ANIMATION; shared references header SHARED; opposite-track stops.` However, all five style files use title-case `# Frame House Animation — Style: ...` instead of uppercase `ANIMATION`. A strict fresh-session check could false-stop on case mismatch.
- (3) Exact replacement/addition clause: Replace `Step/style/manifest share track ANIMATION; shared references header SHARED; opposite-track stops.` in `## Track Guard` (inside `<!-- SEGMENT: frame_house_router.md -->`) with:

```
Step/style/manifest share track ANIMATION (case-insensitive match on style file title header); shared references header SHARED; opposite-track (LIVE ACTION) stops.
```

- (4) Reason: Prevents false-positive track-guard stops on the existing style file headers while keeping opposite-track protection intact.

### P2-3
- (1) Segment name: `frame_house_reference_core_fix_codes.md`
- (2) Problem: 14 of the 16 core-fix codes are listed as bare tokens without definitions, reducing fresh-session accuracy when diagnosing defects or routing fixes.
- (3) Exact replacement/addition clause: Replace the first paragraph (between `# Frame House SHARED — Core-Fix Codes (lean)` and `## Routing`, inside `<!-- SEGMENT: frame_house_reference_core_fix_codes.md -->`) with:

```
FILE-1K (raw asset not 1024px long edge; crops exempt). STYLE-LOCK-MISSING (verbatim style_lock omitted/altered). VAR-BASE-MISSING (variant/outfit missing base reference). STYLE-TIER-BREAK (render/photoreal tier drift). ID-DRIFT (face/hair/silhouette mismatch). GRAY-FIELD (non-flat/shaded casting ground). PANEL-STATE (wrong pose/expression in panel). LABEL-TEXT (grid/sheet labels or borders). BG-COMPETE (background contrast/line competes with cast). TEXT-ONSCREEN (unscripted text/watermarks). WORLD-INCOHERENT (location breaks world matrix). CROP-BLEED (gutter/neighbor bleed in crop). HERO-GAP (hero prop missing 4 crops). PACK-REF-BROKEN (manifest/beat-sheet path missing in zip). SEAM-DRIFT (visual jump across segment join). MOTION-TIER-BREAK (track motion lock violated: ANIMATION cadence/photoreal drift; LIVE ACTION rig/CGI drift).
```

- (4) Reason: Makes every core-fix code self-contained and unambiguous for fresh-session routing without bloating the lean reference.

## Segment Verdicts

| Segment | Verdict | Summary |
|---|---|---|
| `frame_house_router.md` | **pass** | Clear pipeline, session routing, and Flow Contract; only minor case-sensitivity clarification needed on Track Guard (P2-2). |
| `frame_house_step1_story_bible_beatsheet.md` | **pass** | Tight, executable laws, exact output skeleton, and clear Gate 1; properly enforces style-file lock supply. |
| `frame_house_step2_casting_world_variants.md` | **thin** | Solid variant matrix and manifest schema, but Character JSON omits `no_text_rule` and uses `<casting ground>` instead of `flat_gray_close` (P1-1). |
| `frame_house_step3_chosen_world_sheets.md` | **thin** | Strong skeletons and deterministic crop/plan rules, but fails to resolve `PENDING_TOOL_HASH` before Step 4 (P0-6) and leaves action-sheet cropping and `non_hero_props` format implicit (P1-2). |
| `frame_house_step4_prompt_pack.md` | **pass** | Strong Mechanical Gate and Gate 4; minor script-emission clarity needed for `style-lock.txt` and `motion_cadence_lock.txt` (P2-1). |
| `frame_house_step5_video_prompt_forge.md` | **thin** | Clean packing, handoff, and STEP3-SIDELOOP freeze protocol, but `seg-01` pruning floor is ambiguous (P1-4). |
| `frame_house_reference_core_fix_codes.md` | **thin** | Routing rules are crisp, but 14 of 16 codes lack inline definitions for fresh-session executability (P2-3). |
| `style-2d.md` | **fail** | Missing mandatory `style_lock` template, `cs_slot_tokens`, and `motion_cadence_lock` (hard-stops Step 1, P0-1); carries legacy keyframe/plate terms (P1-3). |
| `style-3d.md` | **fail** | Missing mandatory `style_lock` template, `cs_slot_tokens`, and `motion_cadence_lock` (hard-stops Step 1, P0-2); carries legacy keyframe/plate terms (P1-3). |
| `style-anime.md` | **fail** | Missing `cs_slot_tokens` and `motion_cadence_lock`, and uses legacy `capsule`/`five_axis_verbatim` keys (hard-stops Step 1, P0-3); carries legacy keyframe/plate terms (P1-3). |
| `style-clay-stop-motion.md` | **fail** | Missing mandatory `style_lock` template, `cs_slot_tokens`, and `motion_cadence_lock` (hard-stops Step 1, P0-4); carries legacy keyframe/plate terms (P1-3). |
| `style-other-animation.md` | **fail** | Missing mandatory `style_lock` template, `cs_slot_tokens`, and `motion_cadence_lock` (hard-stops Step 1, P0-5); carries legacy plate terms (P1-3). |
