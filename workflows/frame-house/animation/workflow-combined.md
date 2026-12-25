# WORKFLOW COMBINED — workflow-animation
<!-- Authoring/audit surface. Production uses split step files. Segment markers are load-bearing. -->

<!-- SEGMENT: frame_house_router.md -->
# Frame House ANIMATION — Router
Purpose: give an AI video generator the visual context it needs and Habib the feel of the piece: identity, place, beats, deterministic prompt pack.
## Pipeline
Step 1 Story+Beat Sheet (Gate 1) -> Step 2 Casting+World 1x (Gate 2) -> Step 3 Approved-World Sheets -> Step 4 Prompt Pack (Gate 4) -> Step 5 Video Prompt Forge.
## File Map & Session Routing
- Step 1: 1 chat Neon High. Packet step+style+story brief.
- Step 2: 1 chat/character (1x), 1 world chat (anchor location first, then remaining locations, 1x each), 1 Gate 2 consolidation. Packet step+style+Step1 outputs+core-fix codes.
- Step 3: 1 chat/asset group (location grids, furniture, props, outfits, action, plans) + manifest consolidation. Packet step+style+core-fix+manifest+Step1 beat/inventories+approved sheets.
- Step 4: deterministic script/code execution, no generative rewriting. Packet manifest+Step1 beat sheet+registered files+core-fix.
- Step 5: 1 sequential Neon/Helium High chat. Packet step+core-fix+prompt pack zip+explicit 5-field generator spec.
- Core-fix codes (SHARED) is only active reference; clauses/skeletons inline in steps; logs history never packet.
## Flow Contract
Standalone prompt/message. Starter exact: "FORGE <asset-id> | ANIMATION | attach: <slot_1 or none>, <slot_2 or none>" then raw valid JSON, no fences, no ratio strings, visual handles, exclusions in never, native 1K 1024px long edge, x1, zero [brackets], attachment failure stops. When slot_1 and slot_2 are both attached, state explicitly in subject/firewall what each slot governs. Hashes computed by code/shell only; LLM without code sets PENDING_TOOL_HASH, never invents.
## Track Guard
Step/style/manifest share track ANIMATION (case-insensitive match on style file title header); shared references header SHARED; opposite-track (LIVE ACTION) stops. Style lock verbatim: verbatim 5-axis style lock (proportion, linework/shader/clay surface, colour script, texture tier, motion language). Scale: head-units and lead ratios, never cm. x1 everywhere (1 character, 1 world; zero variant pools/comparisons). Habib approves or rejects; technical defect = max 1 core-fix pass; creative reject discards and returns to Step 1 (hard pause at 3 reject cycles/entity or 5 project-wide).
## Stop
Missing inventory/Gate 2 approval/hero sheet, mixed track, multi-variant asset or field, dangling reference, attachment failure.
<!-- /SEGMENT: frame_house_router.md -->

<!-- SEGMENT: frame_house_step1_story_bible_beatsheet.md -->
# Frame House ANIMATION — Step 1: Story + Beat Sheet (Gate 1)
## Input Packet
This file + style file + story brief + optional runtime (default 30s, multiple of 5, round up). One Neon High chat. Style file must supply 5-axis lock string, cs-slot palette tokens, flat_gray_close block, verbatim motion_cadence_lock; missing stops.
## Laws
Beats 5s. Visual handle 12-25 words, no proper names. Anchor permanent marks to anatomical landmarks. Beat action "<ongoing> WHILE <action>; THEN <turn>". Scale head-units and lead ratios, never cm. Outfit slugs lowercase, index0 base, each slug: 8-20 word handle. story_identity Y only logline/plot-changing. hero_furniture yes only close-up/key-detail beat. ActionSheet Y only extreme expression/acrobatic pose. Every named object in prop inventory; hero if touched/close_up/recurring/story_identity any Y.
## Output Skeleton (exact headings)
1. ## Style Lock & motion_cadence_lock (Verbatim)
2. ## Story Bible — logline, tone, visual world rules, runtime, visual traits.
3. ## Beat Sheet — Beat <NN> (00s-05s) | Location [loc-slug] primary_crop 01-wide|02-reverse|03-left34|04-right34 | Furniture [furn-slug|none] | Cast [char-slug (outfit)] | ActionSheet Y/N | Props [prop-slug crops 01,04|01-04|none] | Action while/then | Camera | Dialogue/Audio | Continuity In/Out | Colour/Light [cs-slot]: palette | time+light direction.
4. ## Character Inventory — id|visual_handle|role (exactly one lead)|outfit_states slug:handle|scale anchor|motion_voice 5-10w acting/stillness/voice cue (within locked cadence).
5. ## Location Inventory — id|EXT/INT|visual_handle|shared_world_links loc ids|none|hero_furniture yes/no+furn-slug.
6. ## Prop Inventory — id|visual_handle|touched|close_up|recurring|story_identity|class auto|sheet auto.
7. ## Hero Furniture Inventory if any — furn id|location_id|handle+exact counts|source_crop.
## Gate 1
5 lines: duration, beats, forecast N chars x1 M locs x1, hero props, WAIT FOR HABIB GATE 1 APPROVAL.
## Gate 2 Reject Re-Entry (Delta Mode)
On creative reject from Step 2: KEEP track, project_slug, style_file, style_lock, motion_cadence_lock, runtime, unaffected Beat Sheet rows, and already-approved Step 2 assets; DISCARD only the rejected entity's visual_handle (and dependent non-anchor world plates if the anchor location was rejected). Revise the rejected visual_handle/world rule, re-issue Gate 1 delta summary, and WAIT FOR HABIB GATE 1 APPROVAL before re-entering Step 2.
<!-- /SEGMENT: frame_house_step1_story_bible_beatsheet.md -->

<!-- SEGMENT: frame_house_step2_casting_world_variants.md -->
# Frame House ANIMATION — Step 2: Casting + World 1x (Gate 2)
## Input Packet
This file + style + Step1 outputs + SHARED core-fix codes.
## Flow Contract
Starter "FORGE <asset> | ANIMATION | attach: <slot1|none>, <slot2|none>" + raw JSON, no fences/ratio/proper names, never exclusions, native 1K, x1, zero brackets. Scene JSON no_text_rule verbatim: "NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim."
## Message Map
Characters: 1 chat/character, 1x single generation only. World: 1 world chat declaring a single world_spec row at top, then 1x per location—anchor first (slot_1: none), anchor PNG attached as slot_1 for all remaining locations. Anchor=highest beat count, tie first exterior, then earliest beat. Multi-beat location uses first-beat light.
## 1x Lock Specs
Characters (1x): render the Step 1 visual_handle directly—fixed neutral pose/distance/expression/base wardrobe/scale/casting ground (verbatim flat_gray_close from style file; head_units lock; readable thumbnail silhouette); zero alternate archetypes or A–D sweeps.
World (1x): fixed era/genre/layout/story functions (background line/contrast/detail one tier softer than cast; per-beat colour_script cs-slot overrides world bias; no photoreal upgrade). Lock exactly ONE world_spec tuple: wear (pristine|light-use|heavy-patina|decayed), craftsmanship (mass-produced|vernacular-handmade|bespoke-ornate|improvised-patched), palette_bias (warm-muted|warm-saturated|cool-muted|cool-high-contrast), light_bias (soft-diffused|high-key-crisp|chiaroscuro-hard|atmospheric-haze).
## Skeletons
Character: {"asset":"char-<slug>-base","style_lock":"<verbatim>","subject":"<visual_handle>","scale_anchor":"<head-units and lead ratios, never cm>","pose_framing":"full-body front dead-on neutral centered, shoulders and hips square, feet parallel, even weight, no 3/4 turn","wardrobe":"<base handle>","background":"<verbatim flat_gray_close from style file>","no_text_rule":"NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim.","never":["dynamic pose","angled camera","text","labels","props","extra characters","<1-2 trait-specific drift bans>"]}
Location: {"asset":"loc-<slug>-world","style_lock":"<verbatim>","reference_slots":{"slot_1":"<none anchor|loc-<anchor>-world.png>"},"subject":"<location handle>","world_spec":"<single locked world_spec tuple>","coherence_rule":"background line/contrast/detail one tier softer than cast; colour_script slot per beat; no photoreal upgrade; omit micro-detail unreadable at wide establishing distance","vantage":"hero establishing wide eye-level","light_air":"<cs-slot+time>","no_text_rule":"NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim.","never":["characters","text","watermarks","grid"]}
## Gate 2, Rejection, Manifest
Present ONLY the single 1x generated image (character base or world location plate) beside its Step 1 visual_handle. Review criteria: silhouette readability at thumbnail scale, 5-axis style fidelity, emotional fit, world cohesion. WAIT FOR HABIB GATE 2 APPROVE/REJECT—never generate alternatives or offer a pick list.
- Approve action: Habib replies "APPROVE <asset-id>" -> asset locks into canonical path and manifest approval_lock.
- Technical defect (only if concept fits but render breaks a SHARED core-fix code): Habib replies "CORE-FIX <asset-id> | <code> | <target> | <one_change> | <protected>" -> max 1 x1 fix pass; defective image moves to archive/rejected-fixes/.
- Reject action (creative failure or failed core-fix): Habib replies "REJECT <asset-id> — <reason>" -> move image to archive/rejected-gate2/<asset-id>-r<N>.png, discard this Step 2 thread with NO salvage or pick-alternative path, increment gate2_reject_cycles, and RETURN TO STEP 1 (Delta Mode). Keep locked style_file/style_lock/motion_cadence_lock/runtime/unaffected beats/already-approved Step 2 assets; discard only the rejected entity's visual_handle (and all non-anchor world plates if the anchor location was rejected).
- Loop-exit safeguard: if an entity hits 3 creative rejects (or 5 project-wide), STOP with HARD PAUSE—do not loop back to Step 1 automatically; re-scope the Story Brief or Style File with Habib first.
Consolidation chat: copy approved character to character/char-<slug>-base.png and approved world plates to archive/approved-world-sources/loc-<slug>-world.png (zero archive/variants/ folder; creative rejects live only in archive/rejected-gate2/). Manifest exact: {"track":"ANIMATION","project_slug":"<slug>","style_file":"<file>","style_lock":"<verbatim>","style_lock_sha256":"<code-computed|PENDING_TOOL_HASH>","motion_cadence_lock":"<verbatim>","approval_lock":{"approved_characters":{"char-<slug>":"character/char-<slug>-base.png"},"world_spec":"<single locked world_spec tuple>","approved_locations_source":{"loc-<slug>":"archive/approved-world-sources/loc-<slug>-world.png"}},"gate2_reject_cycles":0,"prop_inventory":[{"id":"prop-<slug>","class":"hero|non-hero"}],"assets":{"characters":["character/char-<slug>-base.png"],"locations":[],"furniture":[],"props":[],"plans":[]},"beats":[],"hero_prop_coverage_pass":false}
<!-- /SEGMENT: frame_house_step2_casting_world_variants.md -->

<!-- SEGMENT: frame_house_step3_chosen_world_sheets.md -->
# Frame House ANIMATION — Step 3: Approved-World Sheets
## Input Packet
This file + style + SHARED codes + manifest + Step1 beat/inventories + approved Gate 2 sheets. One chat/group + consolidation.
## Flow Contract
Starter "FORGE <asset> | ANIMATION | attach: <slot1|none>, <slot2|none>" + raw JSON, no fences/ratio/proper names, never exclusions, native 1K, x1. Every skeleton no_text_rule verbatim.
## Skeletons
Location grid: {"asset":"loc-<slug>-grid","style_lock":"<verbatim>","reference_slots":{"slot_1":"archive/approved-world-sources/loc-<slug>-world.png"},"subject":"<handle>","light_air":"<cs-slot>","firewall":"preserve architecture/materials/palette/lighting; ONLY camera angle changes; light source stays fixed in world space (flipping screen-side on reverse/3-4 angles); background line/contrast/detail one tier softer than cast; colour_script slot per beat; no photoreal upgrade","grid_layout":"exact 2x2 edge-to-edge zero borders/gutters/labels 50% splits","quadrants":{"TL":"hero wide","TR":"reverse","BL":"left 3/4","BR":"right 3/4"},"no_text_rule":"NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim.","never":["borders","gutters","labels","characters","text"]}
Furniture: {"asset":"furn-<slug>-detail","style_lock":"<verbatim>","reference_slots":{"slot_1":"location/loc-<slug>-01-wide.png"},"subject":"<handle+counts>","vantage":"straight-on full-frame elevation","no_text_rule":"NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim.","never":["characters","text","cropped edges"]}
Prop grid: {"asset":"prop-<slug>-grid","style_lock":"<verbatim>","reference_slots":{"slot_1":"character/char-<lead>-base.png","slot_2":"<loc wide|none>"},"subject":"<handle; slot_1 governs lead hand/scale in head-units and lead ratios (never cm), slot_2 governs world wear/palette>","grid_layout":"exact 2x2 zero borders/gutters/labels","quadrants":{"TL":"identity","TR":"detail","BL":"reverse","BR":"scale-in-hand"},"no_text_rule":"NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim.","never":["borders","gutters","labels","text"]}
Outfit: {"asset":"char-<slug>-outfit-<state>","style_lock":"<verbatim>","reference_slots":{"slot_1":"character/char-<slug>-base.png"},"firewall":"face/hair/proportions/tier locked; ONLY wardrobe","pose_framing":"full-body front dead-on neutral, shoulders/hips square, feet parallel, even weight, no 3/4 turn","wardrobe":"<handle>","background":"<verbatim flat_gray_close from style file>","no_text_rule":"NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim.","never":["face change","dynamic pose","text"]}
Action: {"asset":"act-char-<slug>-beat<NN>","style_lock":"<verbatim>","reference_slots":{"slot_1":"<base|outfit path>"},"firewall":"identity locked; ONLY pose/expression","wardrobe":"<matching handle>","layout":"2-panel 50/50 zero gutter/labels","panels":{"left":"<exact pose>","right":"<facial geometry: brow/eye/mouth shape, no emotion labels>"},"no_text_rule":"NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim.","never":["gutters","labels","text","extra characters"]}
## Execution, Crop, Plan, Manifest
Order location grids, furniture, props, outfits beyond base, action only ActionSheet Y, plans. Crop 2x2 location and prop grids deterministically via Pillow/ImageMagick exact halves, archive raw grids to archive/raw-grids/, seam inspect, crops exempt FILE-1K. Do NOT crop 2-panel action sheets (`act-char-<slug>-beat<NN>.png`); keep them as single 1K reference images. Record `beats[].non_hero_props` as bare prop IDs (`["prop-<slug>"]`) for Step 4 text-only tag resolution. Plan programmatic SVG/PNG 1024 canvas walls/doors/furniture/FOV cones, non-generator-ref/plan-loc-<slug>.png, never generator.
Filenames location/loc-<slug>-01-wide/-02-reverse/-03-left34/-04-right34.png, location/furn-<slug>-detail.png, props/prop-<slug>-01-identity/-02-detail/-03-reverse/-04-scale-hand.png, character/char-<slug>-outfit-<state>.png, character/act-char-<slug>-beat<NN>.png.
Sequential manifest append assets; consolidation beats[] objects {"beat_id":"beat<NN>","time_range":"00s-05s","location_crops":[],"furniture":[],"characters":[],"action_sheets":[],"hero_props":[],"non_hero_props":[]}; coverage true only all hero 4 crops. During deterministic crop/consolidation script execution, compute `style_lock_sha256` as the lowercase hex SHA-256 of the UTF-8 `style_lock` string (no trailing newline) and replace `PENDING_TOOL_HASH` in `manifest.json` before handing off to Step 4.
<!-- /SEGMENT: frame_house_step3_chosen_world_sheets.md -->

<!-- SEGMENT: frame_house_step4_prompt_pack.md -->
# Frame House ANIMATION — Step 4: Prompt Pack
## Input Packet
Manifest + Step1 beat sheet + registered character/location/props/non-generator-ref files + SHARED codes. Deterministic script/code only.
## Pack
index.html beside <project_slug>-prompt-pack.zip. Paths/locks/coverage from manifest, beat prose Step1. Zip manifest.json, style-lock.txt, motion_cadence_lock.txt, beat-sheet.txt resolved from beats[], character/, location/, props/, non-generator-ref/. Script writes `style-lock.txt` and `motion_cadence_lock.txt` directly from `manifest.json` fields `style_lock` and `motion_cadence_lock` (UTF-8, no trailing newline) before running Mechanical Gate #4.
Resolution: loc->location_crops+furniture; char base->characters base; char state->outfit+action; hero prop->hero_props; non-hero->"<id> (non-hero, text-only)".
## Mechanical Gate
1 zero archive/ in zip. 2 every hero prop 4 crops, coverage true. 3 every assets/beats/approved_characters/beat-sheet path exists in zip, exempt style_file, approved_locations_source, non-hero tags. 4 style-lock byte+hash match, motion_cadence_lock.txt byte match, PENDING_TOOL_HASH stops. 5 track ANIMATION. 6 x1 check: zero -var[A-D]/-world[A-D] filenames or selection_lock keys; exactly 1 character/char-<slug>-base.png per character and 1 approved_locations_source per location.
## Gate 4
Render index.html contact sheets beside resolved beats, Download CTA links zip. WAIT FOR HABIB GATE 4 APPROVAL before Step5.
<!-- /SEGMENT: frame_house_step4_prompt_pack.md -->

<!-- SEGMENT: frame_house_step5_video_prompt_forge.md -->
# Frame House ANIMATION — Step 5: Video Prompt Forge
## Input Packet
This file + SHARED codes + prompt pack zip + explicit generator spec platform/max_ref_images/max_duration_sec/aspect_ratio/ref_syntax. Missing field stops, never guess.
## Packing and Pruning
One handoff zip seg-01..NN or root. Pack floor(max_duration/5) beats/segment, <5 incompatible. Prune priority (highest to lowest): 1. last-frame (seg-02..NN only), 2. action/outfit/base, 3. primary location, 4. hero prop, 5. secondary char, 6. secondary crops. Never drop mandatory floor: tiers 2+3 on seg-01, tiers 1+2 on seg-02..NN; if mandatory floor exceeds max_ref_images, stop. Tie tier2 entry>action>exit, tier4 identity>scale.
## Segment Files
seg-01 01-=Image1. seg-0M 00-last-frame-from-seg-<MM>.png=Image1, 01-=Image2. Reference Index prints prefix+Image N. Assets 01-<basename> upload order.
prompt.txt: style-lock verbatim + motion_cadence_lock verbatim, avoid photorealistic upgrade, glossy 3D, live-action skin/cloth physics; Reference Index; no proper names (visual handles + Image N only); Entry state; character motion_voice cues (subordinate to motion_cadence_lock); timed action actual timestamps/camera/dialogue; Exit state; Avoid including "NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim.".
readme.md: settings, upload checklist (clean native PNG last frame, rename exact), verification identity/motion/seam, actual duration.
## Freeze
Missing asset emits {"ticket":"STEP3-SIDELOOP","missing_asset":"<path>","beat_id":"beat<NN>","reason":"<why>","firewall_slot_1":"<sheet>"}; Step3 produces, manifest updates, Step4 rebuilds, then resume. No ad-hoc generation.
<!-- /SEGMENT: frame_house_step5_video_prompt_forge.md -->

<!-- SEGMENT: frame_house_reference_core_fix_codes.md -->
# Frame House SHARED — Core-Fix Codes (lean)
FILE-1K (raw asset not 1024px long edge; crops exempt). STYLE-LOCK-MISSING (verbatim style_lock omitted/altered). BASE-REF-MISSING (outfit/action/sheet missing approved base reference). STYLE-TIER-BREAK (render/photoreal tier drift). ID-DRIFT (face/hair/silhouette mismatch). GRAY-FIELD (non-flat/shaded casting ground). PANEL-STATE (wrong pose/expression in panel). LABEL-TEXT (grid/sheet labels or borders). BG-COMPETE (background contrast/line competes with cast). TEXT-ONSCREEN (unscripted text/watermarks). WORLD-INCOHERENT (location breaks locked world_spec or anchor coherence). CROP-BLEED (gutter/neighbor bleed in crop). HERO-GAP (hero prop missing 4 crops). PACK-REF-BROKEN (manifest/beat-sheet path missing in zip). SEAM-DRIFT (visual jump across segment join). MOTION-TIER-BREAK (track motion lock violated: ANIMATION cadence/photoreal drift; LIVE ACTION rig/CGI drift).
## Routing
Image codes: original full JSON preserved + defect_code/target/one_change/protected, slot1 locked reference; approved fix saved canonical filename, defective archive/rejected-fixes/. Deterministic FILE-1K/CROP-BLEED/HERO-GAP/PACK-REF-BROKEN: script/manifest/side-loop, never image regen. Video SEAM/MOTION/BG-COMPETE/TEXT-ONSCREEN: patch Step5 prompt, x1 Habib approval. Habib names code+target+one change+protected; one pass, no loops. Core-fix handles technical render defects only (max 1 pass); creative rejection is NOT a core-fix and returns to Step 1.
<!-- /SEGMENT: frame_house_reference_core_fix_codes.md -->

<!-- SEGMENT: style-2d.md -->
# Frame House Animation — Style: 2D (non-anime)

## Purpose / scope
> **Pipeline Term Mapping:** In this workflow, "sheets" = Step 2 1x casting base & Step 3 outfit/action/prop sheets; "plates" = Step 2 1x world plates & Step 3 2x2 location grids; "frames/keyframes" = Step 5 generated video segments. Image generation follows the Router Flow Contract (native 1K, 1024px long edge, x1, no upscaling).

Drawn 2D outside the anime idiom. Lock one sub-style per run: **vector**, **painterly**, or **hand-drawn**; never blend. No studio/series/artist names.

## Render grammar
- Vector: closed shapes, uniform/tapered contour, flat fills, shadow as designed graphic shape; gradients only where locked.
- Painterly: brushstroke follows form, broken colour, lost-and-found edges; detail suggested, not outlined.
- Hand-drawn: pressure-varying line, hatching/wash tone, paper grain; slight boil is the finish.
- All: one simplification tier everywhere; silhouette reads at 1K; light is designed shape/colour, not lens blur.

## Anti-AI lived-in rules
Lived-in is drawn specificity: worn edges, repaired objects, clutter with a reason, in the locked hand.
- Vector tells: scuffs as flat notch shapes, taped posters slightly askew, mismatched chairs, a plant leaning to the window.
- Painterly tells: scumbled wall paint, brush-dragged floorboards, colour temperature shifts in shadow, objects half-lost in dusk strokes.
- Hand-drawn tells: erased-and-redrawn contours left faint, uneven hatching density, ink pooling at joins, fingerprints in wash.
- Bans: photoreal bleed in any sub-style — skin pores, individual hair strands, photographic fabric/metal reflections, depth-of-field, rendered gradients modelling faces. Also ban vector sterility (perfect symmetry, clip-art cleanliness) and painterly mush (texture noise hiding form).

## 5-axis style lock fields fed
- `proportion` — head units, limb length, shape language (round/angular/tapered), silhouette exaggeration tier.
- `linework_shader_clay_surface` — here: contour rule (none/uniform/tapered/hand-wobble), line colour, shadow-shape count and edge type per sub-style.
- `colour_script` — per-interval dominant hue/value/accent; limited palette list; shadow colour family.
- `texture_tier` — clean digital vs brush texture vs paper tooth; grain strength; one tier everywhere.
- `motion_language` — hold length, squash/stretch allowance, smear style, camera move rules per sub-style.

## Sheet / plate / frame implications
- Sheets: Step 2 dead-on front base and Step 3 outfit/2-panel action/prop sheets in the locked sub-style only; expressions as shape changes (brow angle, mouth shape, posture), not labels. Props drawn at cast tier.
- Flat-gray close: use Verbatim Locks -> flat_gray_close (verbatim after style lock).
- Plates: environment in same sub-style and tier; geography, horizon, and light direction read without cast; no photographic plate under drawn cast.
- Frames: BG separation by value/edge discipline — cast carries the strongest silhouette and local contrast; BG shapes simplify, soften, or cool behind them. Flat-gray sheet neutrality never leaks in; scene colour and shadow shapes replace it.

## Acting / timing implications
Acting is shape/timing: line of action, anticipation, squash/stretch, overshoot/settle, secondary motion per sub-style (clean arcs / stroke drag / line boil). Eyes before head, head before torso; asymmetry; reaction delay. Holds are performance; neutral sheet pose in scene = bland. Camera only as locked.

## Never list
- Mixing vector, painterly, and hand-drawn rules in one run.
- Photoreal skin, hair, fabric, reflections, or lens effects.
- Clip-art symmetry, stock-icon props, texture noise hiding silhouettes.
- Proportion, contour, or palette drift between keyframes.
- Baked subtitles or a new texture tier mid-run.

## Verbatim Locks (Step 1 Mandatory Supply)
- `style_lock` (Step 1 fills `[brackets]` once; copy verbatim into manifest and every prompt):
  "5-axis style lock (2D): proportion [head units, limb length, shape language, silhouette exaggeration tier]; linework/shader/clay surface [locked sub-style: vector|painterly|hand-drawn, contour rule, line colour, shadow-shape count and edge type]; colour script [per-beat cs-slot palette, limited palette list, shadow colour family]; texture tier [clean digital|brush texture|paper tooth, grain strength, single tier everywhere]; motion language [hold length, squash/stretch allowance, smear style, camera move rules]."
- `cs_slot_tokens` (select one per beat in Step 1 Beat Sheet):
  - `cs-warm-day`: muted warm ochre/cream key, cool slate-blue graphic shadows, terracotta accent
  - `cs-cool-dusk`: desaturated indigo/teal ambient, deep plum shadow shapes, amber practical accent
  - `cs-neutral-overcast`: soft parchment/sage midtones, charcoal-gray shadow shapes, rust accent
  - `cs-high-contrast-night`: deep navy/charcoal ground, crisp warm-yellow key shapes, cyan rim accent
- `flat_gray_close` (verbatim):
  "Locked 2D sub-style held exactly across all panels, flat shadowless 18% neutral gray field, identical gray in every panel, no floor, no horizon, no cast shadow, no gradient, clean silhouette termination, no photographic light or texture, zero halo or color bleed onto field, true designed colors unaffected by gray."
- `motion_cadence_lock` (verbatim):
  "2D drawn animation cadence on 2s/3s stepped timing with deliberate held poses, clean anticipation-action-settle arcs, locked sub-style secondary motion (graphic arcs/stroke drag/subtle line boil), and restrained camera moves; zero 3D interpolation, zero photorealistic motion blur, zero live-action cloth or skin physics."
<!-- /SEGMENT: style-2d.md -->

<!-- SEGMENT: style-3d.md -->
# Frame House Animation — Style: Stylized 3D

## Purpose / scope
> **Pipeline Term Mapping:** In this workflow, "sheets" = Step 2 1x casting base & Step 3 outfit/action/prop sheets; "plates" = Step 2 1x world plates & Step 3 2x2 location grids; "frames/keyframes" = Step 5 generated video segments. Image generation follows the Router Flow Contract (native 1K, 1024px long edge, x1, no upscaling).

Designed, simplified rendered 3D. Lock one shader tier; hold it everywhere. No studio/series names.

## Render grammar
Shader tiers — pick one, name it in the lock:
- **Tier A, flat/toon shade:** 2–3 hard-edged light bands, flat albedo, graphic shadow shapes, optional rim band; no specular except locked accents.
- **Tier B, soft stylized:** smooth diffuse modelling, broad soft shadows, matte surfaces, gentle bounce, restrained specular shapes.
- **Tier C, textured stylized:** Tier B plus painted texture/sculpted detail, simplified forms.
All tiers: clean silhouettes, no pore-level detail, designed key/fill/rim and shadow shapes. No default bloom/depth-of-field unless locked.

## Anti-AI lived-in rules
Lived-in is modelled specificity at tier: worn edges, repaired props, clutter with a reason, slight asymmetry in sets and wardrobe.
- Tells: scuffed paint on chair legs, a mug ring as flat decal shape, sagging cushion forms, mismatched books, dust as matte value shift on ledges, hand-placed props slightly off-grid.
- Bans: generic CGI sheen — glossy plastic skin, uniform clearcoat, waxy subsurface glow, mirror reflections on everything; photoreal bleed — PBR realism, skin pores, individual hair strands, photographic fabric weave, ray-traced clutter detail. PBR only if written as the locked tier before sheets; never per-asset creep. Ban default "3D cartoon" gloss and texture noise hiding form.

## 5-axis style lock fields fed
- `proportion` — head units, limb/hand size, sculpt exaggeration, silhouette shape language.
- `linework_shader_clay_surface` — here: shader tier (A/B/C), light-band count, shadow softness, specular/rim rule, edge treatment.
- `colour_script` — per-interval dominant hue/value/accent; albedo palette; shadow and bounce colour family.
- `texture_tier` — flat albedo vs painted texture vs sculpted detail; texture scale; one tier everywhere.
- `motion_language` — squash/stretch allowance, hold/stepped timing vs smooth, camera move rules.

## Sheet / plate / frame implications
- Sheets: Step 2 dead-on front base and Step 3 outfit/2-panel action/prop sheets at locked shader tier; expressions as sculpted shape changes (brow, mouth, cheek volume), not labels. Props rendered at cast tier, same shader.
- Flat-gray close: use Verbatim Locks -> flat_gray_close (verbatim after style lock).
- Plates: environment modelled/rendered at same tier; geography, horizon, and light direction read without cast; no photographic backdrop behind rendered cast.
- Frames: BG separation by value, saturation, and detail density — cast carries strongest silhouette and local contrast; BG simplifies and cools. Flat-gray neutrality never leaks in; scene key/fill/rim and contact shadow replace it, still at locked tier.

## Acting / timing implications
Acting is posed volume: line of action, weight shift, anticipation, locked squash/stretch, overshoot/settle, secondary motion as simplified masses. Eyes before head, head before torso; asymmetry; reaction delay; hands act, never display-hold. Holds/stepped timing valid if locked. Neutral sheet pose in scene = bland.

## Never list
- Generic CGI sheen, glossy plastic skin, uniform clearcoat.
- Photoreal PBR, pores, hair strands, photographic reflections — unless PBR was the written locked tier.
- Mixed tiers: realistic prop beside stylized cast, photographic plate.
- Proportion, shader, or palette drift between keyframes.
- Baked subtitles, bloom/depth-of-field by default, new texture tier mid-run.

## Verbatim Locks (Step 1 Mandatory Supply)
- `style_lock` (Step 1 fills `[brackets]` once; copy verbatim into manifest and every prompt):
  "5-axis style lock (Stylized 3D): proportion [head units, limb/hand scale, sculpt exaggeration, silhouette shape language]; linework/shader/clay surface [shader tier A/B/C, light-band count, shadow softness, specular/rim rule, edge treatment]; colour script [per-beat cs-slot palette, albedo palette, shadow/bounce colour family]; texture tier [flat albedo|painted texture|sculpted detail, texture scale, single tier everywhere]; motion language [squash/stretch allowance, stepped vs smooth timing, camera move rules]."
- `cs_slot_tokens` (select one per beat in Step 1 Beat Sheet):
  - `cs-warm-day`: warm sandstone/cream diffuse key, soft violet-blue bounce shadows, coral accent
  - `cs-cool-dusk`: slate-blue ambient diffuse, deep indigo contact shadows, warm tungsten accent
  - `cs-neutral-overcast`: balanced matte gray-green/ochre albedo, soft neutral-blue shadows, ochre accent
  - `cs-high-contrast-night`: deep charcoal-blue key falloff, crisp warm practical pools, cool teal rim accent
- `flat_gray_close` (verbatim):
  "Locked stylized 3D shader tier held exactly across all panels, flat shadowless 18% neutral gray field, identical gray in every panel, no floor, no horizon, no cast shadow, no gradient, no environment reflections, no photographic light, zero halo or color bleed onto field, true designed colors unaffected by gray."
- `motion_cadence_lock` (verbatim):
  "Stylized 3D posed-volume animation with clear line of action, weight shift, anticipation-overshoot-settle, and locked stepped or restrained-smooth timing; simplified secondary mass motion only; zero photorealistic PBR sheen, zero live-action mocap jitter, zero optical depth-of-field or bloom drift."
<!-- /SEGMENT: style-3d.md -->

<!-- SEGMENT: style-anime.md -->
# Frame House Animation — Style: Anime

## Purpose / scope
> **Pipeline Term Mapping:** In this workflow, "sheets" = Step 2 1x casting base & Step 3 outfit/action/prop sheets; "plates" = Step 2 1x world plates & Step 3 2x2 location grids; "frames/keyframes" = Step 5 generated video segments. Image generation follows the Router Flow Contract (native 1K, 1024px long edge, x1, no upscaling).

Runs locked as anime: drawn cel characters over painted backgrounds, described by execution only — never studio, series, or artist names. Carry it verbatim into every prompt.

## Render grammar
- Characters: flat colour-design fills, 1- or 2-tone cel shadow as locked, consistent ink weight, closed silhouettes, exact hair-clump shapes surviving angle changes.
- Backgrounds (haikei): gouache/poster-colour/wash brushwork, architectural perspective, softer and lower-contrast than characters, no heavy black BG outlines.
- Light is graphic, not optical: cel shadow shapes declare direction; painted ambient colour carries time of day. No lens depth-of-field or bokeh.
- Finish: locked grain/paper overlay at one strength, or none. Colour script row per interval governs hue/value/accent; shifts are story, not drift. Dialogue English in beat sheet only (never rendered in frame).

## Anti-AI lived-in rules
Lived-in is specific and used inside the drawing, not photographic dirt pasted on.
- Build in: scuffed shoe toes as flat darker shapes, patched cloth, sticker residue, uneven hand-painted signs, clutter with a reason (bag by the door, kettle steam stain); BG brush drag, dry-brush breaks, slight colour pooling.
- Bans: photoreal skin/pores, individual hair strands, glossy 3D shading on cel bodies, airbrushed gradients replacing cel tones, generic "anime filter" over a photo composition, un-locked sparkle eye highlights. Photoreal bleed — realistic hands, fabric weave, photographic reflections — is a reject, not a detail upgrade.

## 5-axis style lock fields fed
- `proportion` — head units, eye size/placement, limb length, stylisation tier; identical on sheets and frames.
- `linework_shader_clay_surface` — here: ink weight and colour, cel tone count, shadow-edge hardness, hair-clump rule.
- `colour_script` — per-interval dominant hue/value/accent; skin/hair/clothing colour design; shadow colour family.
- `texture_tier` — flat fill vs grain strength, BG paint medium, paper tooth; one tier for cast, props, plates.
- `motion_language` — held frames, 2s/3s stepped action, BG pans, cut-in/pillow-frame rules.

## Sheet / plate / frame implications
- Sheets are settei: Step 2 dead-on front base and Step 3 outfit/2-panel action/prop sheets on flat gray, head attached, expression peaks drawn as graphic facial geometry, not emotion labels.
- Flat-gray close: use Verbatim Locks -> flat_gray_close (verbatim after style lock).
- Plates: painted BG only, character-free unless crowd is locked; geography/horizon/light read without cast.
- Frames: BG separation is law — cast carries stronger line, flatter fill, higher local contrast; BG stays softer. Flat-gray sheet light never leaks in; cel shadow colour and painted ambient replace it.

## Acting / timing implications
Acting is drawn: line of action, held anticipation, expression timing, hair/ear/tail secondary motion, settle frames. Held frames (tome-e), lock-offs, slow BG pans, sharp cut-ins; action on 2s/3s: anticipation → smear/impact → settle. Limited motion is grammar, not apology; do not force continuous camera moves. Eyes before head, head before torso; asymmetry, partner reaction delay. Neutral settei pose in scene = bland.

## Never list
- Studio/IP/artist names as style shorthand.
- Photoreal skin, hair strands, fabric, reflections, or depth-of-field.
- 3D-rendered shading or gradient modelling on cel cast.
- Heavy black BG outlines; line-weight or proportion drift between keyframes.
- Baked subtitles, random dirt, or a new texture tier mid-run.
## Verbatim Locks (Step 1 Mandatory Supply)
- `style_lock` (Step 1 fills `[brackets]` once; copy verbatim into manifest and every prompt):
  "5-axis style lock (Anime): proportion [head units, eye size/placement, limb length, stylisation tier]; linework/shader/clay surface [ink weight/colour, cel tone count, shadow-edge hardness, hair-clump rule]; colour script [per-beat cs-slot palette, skin/hair/clothing colour design, shadow colour family]; texture tier [flat fill, grain/paper-tooth strength, BG paint medium]; motion language [held frames, 2s/3s stepped cadence, BG pan/cut-in rules]."
- `cs_slot_tokens` (select one per beat in Step 1 Beat Sheet):
  - `cs-warm-day`: sunlit cel cream/sky-blue haikei, crisp cool-violet cel shadows, vermilion accent
  - `cs-cool-dusk`: gouache twilight indigo/rose haikei, deep plum cel shadows, warm lantern-gold accent
  - `cs-neutral-overcast`: muted sage/slate wash haikei, cool gray-blue cel shadows, ochre accent
  - `cs-high-contrast-night`: deep navy/black haikei, sharp warm-amber cel highlights, cyan rim accent
- `flat_gray_close` (verbatim):
  "Pure flat colour-design fills with zero cast light, consistent ink weight across all panels, exact hair silhouette clumps with no stray photoreal hairs, clean silhouette termination against a flat shadowless 18% neutral gray field, identical gray in every panel, no floor, no horizon, no shadow of any kind, zero halo or color bleed onto field, true designed colors unaffected by gray."
- `motion_cadence_lock` (verbatim):
  "Limited anime cel cadence on 2s/3s stepped action with held frames (tome-e), anticipation-smear-settle, lock-offs, slow painted BG pans, and sharp cut-ins; zero continuous 3D camera drift, zero glossy 3D cel shading, zero live-action cloth or skin physics."
<!-- /SEGMENT: style-anime.md -->

<!-- SEGMENT: style-clay-stop-motion.md -->
# Frame House Animation — Style: Clay / Stop-Motion

## Purpose / scope
> **Pipeline Term Mapping:** In this workflow, "sheets" = Step 2 1x casting base & Step 3 outfit/action/prop sheets; "plates" = Step 2 1x world plates & Step 3 2x2 location grids; "frames/keyframes" = Step 5 generated video segments. Image generation follows the Router Flow Contract (native 1K, 1024px long edge, x1, no upscaling).

Modelled clay figures, miniature sets, photographed frame by frame: everything made, lit, moved by hand. No studio/series names.

## Render grammar
- Figures: hand-sculpted volumes, visible tool marks and fingerprint texture in the clay surface, slightly imperfect symmetry, seams where limbs/heads attach, replaceable mouth/eye pieces where locked.
- Sets: miniature foam/card/wood/fabric/wire; painted backdrops, practical props at consistent scale, real material edges.
- Light: small-scale practical key, falloff over centimetres, real contact shadows; miniature depth of field only as locked.
- Finish: photographed craft, not rendered smoothness; slight frame-to-frame surface variation is the medium's pulse.

## Anti-AI lived-in rules
Lived-in is the maker's hand, visible everywhere.
- Tells: fingerprints pressed into cheeks and props, tool-drag lines, clay colour marbling where colours were kneaded, repaired cracks, dust on miniature ledges, glue seams, slightly crooked handmade furniture, worn paint on set edges.
- Bans: photoreal bleed — real human skin, hair strands, full-size photographic rooms/props; digital smoothness — perfect symmetry, airbrushed clay, glossy CGI sheen, rendered gradients; fake craft — uniform noise texture pretending to be fingerprints, pristine miniature showroom sets. Clay never becomes plastic toy or 3D render; sets never become full-scale locations.

## 5-axis style lock fields fed
- `proportion` — head units, limb thickness, figure-to-set scale ratio, sculpt exaggeration.
- `linework_shader_clay_surface` — here: clay finish (matte/slight sheen), fingerprint/tool-mark visibility, seam rule, eye/mouth construction.
- `colour_script` — per-interval dominant hue/value/accent; clay colour palette; painted backdrop family.
- `texture_tier` — fingerprint strength, set material mix, backdrop paint texture; one craft tier everywhere.
- `motion_language` — stepped frame rate feel, hold length, squash by re-sculpting, camera move limits.

## Sheet / plate / frame implications
- Sheets: Step 2 dead-on front base and Step 3 outfit/2-panel action/prop sheets on flat gray at locked craft tier; expressions as swapped mouth/eye pieces and re-sculpted brows, not labels. Props as miniature objects at set scale.
- Flat-gray close: use Verbatim Locks -> flat_gray_close (verbatim after style lock).
- Plates: miniature set without figures; geography, horizon (painted backdrop edge where locked), and practical light direction read empty; scale cues consistent.
- Frames: BG separation by focus, value, and craft density — figures carry strongest silhouette and clay detail; backdrop stays painted and simpler. Flat-gray neutrality never leaks in; miniature practical light and contact shadows replace it.

## Acting / timing implications
Acting is re-sculpted pose: line of action, held anticipation, stepped increments, squash by reshaping, settle with surface shift. Eyes before head, head before torso; asymmetry; reaction delay. Secondary motion handmade, in steps. Smooth interpolation betrays the medium; neutral sheet pose in set = bland.

## Never list
- Digital smoothness, perfect symmetry, CGI sheen, rendered clay.
- Photoreal skin/hair, full-size rooms, photographic props.
- Uniform fake fingerprint noise; pristine showroom miniatures.
- Proportion, scale-ratio, or clay-colour drift between keyframes.
- Baked subtitles or a new craft/texture tier mid-run.

## Verbatim Locks (Step 1 Mandatory Supply)
- `style_lock` (Step 1 fills `[brackets]` once; copy verbatim into manifest and every prompt):
  "5-axis style lock (Clay/Stop-Motion): proportion [head units, limb thickness, figure-to-set scale ratio, sculpt exaggeration]; linework/shader/clay surface [clay finish matte/slight sheen, fingerprint/tool-mark visibility, seam rule, eye/mouth construction]; colour script [per-beat cs-slot palette, clay colour palette, painted backdrop family]; texture tier [fingerprint strength, miniature set material mix, backdrop paint texture, single craft tier]; motion language [stepped frame-rate feel, hold length, squash by re-sculpting, camera move limits]."
- `cs_slot_tokens` (select one per beat in Step 1 Beat Sheet):
  - `cs-warm-day`: warm miniature tungsten-daylight key, soft earthy-brown contact shadows, ochre clay accent
  - `cs-cool-dusk`: cool painted-backdrop blue ambient, deep umber practical shadows, warm lamp-amber accent
  - `cs-neutral-overcast`: diffused studio-softbox miniature light, muted slate-gray shadows, muted brick accent
  - `cs-high-contrast-night`: tight practical miniature key pool, deep charcoal falloff, cool moonlight rim accent
- `flat_gray_close` (verbatim):
  "Hand-modelled clay figure with visible fingerprint and tool marks, flat shadowless 18% neutral gray field, identical gray in every panel, no floor, no horizon, no cast shadow, no gradient, no photographic room or full-size props, zero halo or color bleed onto field, true designed colors unaffected by gray."
- `motion_cadence_lock` (verbatim):
  "Stop-motion stepped frame-by-frame cadence with subtle frame-to-frame clay surface pulse, re-sculpted squash/anticipation/settle, handmade stepped secondary motion, and locked miniature camera moves; zero smooth digital interpolation, zero CGI plastic sheen, zero full-scale live-action physics."
<!-- /SEGMENT: style-clay-stop-motion.md -->

<!-- SEGMENT: style-other-animation.md -->
# Frame House Animation — Style: Other / Custom / Hybrid

## Purpose / scope
> **Pipeline Term Mapping:** In this workflow, "sheets" = Step 2 1x casting base & Step 3 outfit/action/prop sheets; "plates" = Step 2 1x world plates & Step 3 2x2 location grids; "frames/keyframes" = Step 5 generated video segments. Image generation follows the Router Flow Contract (native 1K, 1024px long edge, x1, no upscaling).

Looks outside dedicated families, and deliberate hybrids (cut-paper over paint, collage, mixed media). Custom ≠ unspecified: declare every axis before sheets or do not start. No studio/series/artist names.

## Render grammar
Declare the look as a recipe, one line per ingredient:
- **Medium per layer:** what cast, props, and background are each made of (paper, paint, render, photograph, fabric, found object) and how layers composite (flat overlay, shadow gap, shared light).
- **Simplification tier:** one tier for every layer; mix media, never tiers — unless contrast is the declared concept with a boundary rule.
- **Light logic:** shared designed light across layers, or declared layer-local light; shadow behaviour at layer joins stated explicitly.
- **Edge logic:** cut edge, torn edge, drawn contour, soft photographic edge — one rule per layer, consistent across frames.

## Anti-AI lived-in rules
Lived-in follows the declared materials: real wear in the medium that claims it.
- Tells: cut-paper fibres and slight misregistration, collage glue sheen, fabric fray, paint impasto, found-object scratches — each only where that material is declared.
- Bans: photoreal bleed into non-photographic layers; undeclared media mid-run; digital smoothness erasing the hand; texture noise hiding silhouettes; hybrid as excuse for inconsistency — every layer difference traces to the recipe.

## 5-axis style lock fields fed
All five fields are mandatory and free-text, but each must be concrete enough to reject against:
- `proportion` — head units / scale ratio per layer, shape language, exaggeration tier.
- `linework_shader_clay_surface` — surface rule per layer: contour, shading bands, material finish, edge type.
- `colour_script` — per-interval dominant hue/value/accent; palette per layer; shadow colour family.
- `texture_tier` — the single tier declaration plus per-layer texture strength within it.
- `motion_language` — timing per layer (holds, stepped, smooth), squash allowance, camera rules, how layers move relative to each other.
Tier discipline: if a choice cannot be written into one of these fields, it is not locked and must not appear in frames.

## Sheet / plate / frame implications
- Sheets: Step 2 dead-on front base and Step 3 outfit/2-panel action/prop sheets in declared medium and tier on flat gray; expressions as shape/piece changes in that medium, not labels.
- Flat-gray close: use Verbatim Locks -> flat_gray_close (verbatim after style lock).
- Plates: background layer alone, geography/horizon/light readable, layer boundary behaviour visible where it matters.
- Frames: BG separation declared (value/edge/shadow gap/focus/temperature) and held every frame. Flat-gray neutrality never leaks in; declared scene light replaces it.

## Acting / timing implications
Acting follows cast medium: line of action, anticipation, settle, material-true secondary motion. Eyes before head, head before torso; asymmetry; reaction delay. Layer timing differences only if written in `motion_language`. Neutral sheet pose in scene = bland.

## Never list
- Undeclared medium, tier, or edge rule appearing mid-run.
- Photoreal bleed into non-photographic layers.
- Tier mixing without a written concept and boundary rule.
- Studio/IP/artist names instead of an execution recipe.
- Proportion, palette, or layer-logic drift; baked subtitles.

## Verbatim Locks (Step 1 Mandatory Supply)
- `style_lock` (Step 1 fills `[brackets]` once; copy verbatim into manifest and every prompt):
  "5-axis style lock (Custom/Hybrid): proportion [head units/scale ratio per layer, shape language, exaggeration tier]; linework/shader/clay surface [declared medium per layer, contour/shading/material finish, edge logic]; colour script [per-beat cs-slot palette, palette per layer, shadow colour family]; texture tier [single declared simplification tier, per-layer texture strength]; motion language [timing per layer, squash allowance, camera rules, inter-layer motion rule]."
- `cs_slot_tokens` (select one per beat in Step 1 Beat Sheet; Step 1 may specialize per declared medium):
  - `cs-warm-day`: warm daylight key across declared layers, cool desaturated shadow family, primary craft accent
  - `cs-cool-dusk`: cool twilight ambient across declared layers, deep shadow-gap contrast, warm practical accent
  - `cs-neutral-overcast`: even diffused midtones across declared layers, soft neutral shadows, muted accent
  - `cs-high-contrast-night`: dark ground layer, crisp isolated key pools, high-contrast rim/edge accent
- `flat_gray_close` (verbatim):
  "Declared custom medium and tier held exactly across all panels, flat shadowless 18% neutral gray field, identical gray in every panel, no floor, no horizon, no cast shadow, no gradient, no undeclared photographic light or texture, zero halo or color bleed onto field, true designed colors unaffected by gray."
- `motion_cadence_lock` (verbatim):
  "Declared hybrid/custom animation cadence holding exact per-layer timing (stepped/held/smooth as locked), material-true secondary motion, and locked camera discipline; zero undeclared medium drift, zero photorealistic bleed into non-photographic layers, zero live-action skin/cloth physics."
<!-- /SEGMENT: style-other-animation.md -->
