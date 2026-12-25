# WORKFLOW COMBINED — workflow-live-action
<!-- Authoring/audit surface. Production uses split step files. Segment markers are load-bearing. -->

<!-- SEGMENT: frame_house_router.md -->
# Frame House LIVE ACTION — Router
Purpose: give an AI video generator the visual context it needs and Habib the feel of the piece: identity, place, beats, deterministic prompt pack.
## Pipeline
Step 1 Story+Beat Sheet (Gate 1) -> Step 2 Casting+World Single-Pass x1 (Gate 2) -> Step 3 Approved-World Sheets -> Step 4 Prompt Pack (Gate 4) -> Step 5 Video Prompt Forge.
## File Map & Session Routing
- Step 1: 1 chat Neon High. Packet step+style+story brief.
- Step 2: 1 chat/character (x1), 1 world-brief chat (x1), 1 world chat (x1, anchor first then remaining locations), 1 Gate 2 consolidation. Packet step+style+Step1 outputs+core-fix codes.
- Step 3: 1 chat/asset group (location grids, furniture, props, outfits, action, plans) + manifest consolidation. Packet step+style+core-fix+manifest+Step1 beat/inventories+approved x1 sheets.
- Step 4: deterministic script/code execution, no generative rewriting. Packet manifest+Step1 beat sheet+registered files+core-fix.
- Step 5: 1 sequential Neon/Helium High chat. Packet step+core-fix+prompt pack zip+explicit 5-field generator spec.
- Core-fix codes (SHARED) is only active reference; clauses/skeletons inline in steps; logs history never packet.
## Flow Contract
Standalone prompt/message. Starter exact: "FORGE <asset-id> | LIVE ACTION | attach: <slot_1 or none>, <slot_2 or none>" then raw valid JSON, no fences, no ratio strings, visual handles, exclusions in never, native 1K 1024px long edge, x1, zero [brackets], attachment failure stops. Hashes computed by code/shell only; LLM without code sets PENDING_TOOL_HASH, never invents.
## Track Guard
Step/style/manifest share track LIVE ACTION; shared references header SHARED; opposite-track stops. Style lock verbatim: Capture & Look Lock (optics, practical light, sensor/grain, lived-in realism, cm scale). Scale: cm and lead height, never head-units. x1 single variant per character and per location/world; Habib approves or rejects the single variant; creative reject returns to Step 1 (zero alternative variants, shortlists, comparisons, or fallback loops).
## Stop
Missing inventory/approval/hero sheet, mixed track, dangling reference, attachment failure, or any multi-variant generation (>1 variant).
<!-- /SEGMENT: frame_house_router.md -->

<!-- SEGMENT: frame_house_step1_story_bible_beatsheet.md -->
# Frame House LIVE ACTION — Step 1: Story + Beat Sheet (Gate 1)
## Input Packet
This file + style file + story brief + optional runtime (default 30s, multiple of 5, round up). One Neon High chat. Style file must supply Capture & Look Lock string, cs-slot palette tokens, casting ground block, verbatim camera_rig_lock; missing stops.
## Laws
Beats 5s. Visual handle 12-25 words, no proper names. Beat action "<ongoing> WHILE <action>; THEN <turn>". Scale cm and lead height, never head-units. Outfit slugs lowercase, index0 base, each slug: 8-20 word handle. story_identity Y only logline/plot-changing. hero_furniture yes only close-up/key-detail beat. ActionSheet Y only extreme expression/acrobatic pose. Every named object in prop inventory; hero if touched/close_up/recurring/story_identity any Y.
Colour-script slots use exact tokens `cs-01`..`cs-04` supplied by the style file; each beat selects one `cs-slot` and copies its palette verbatim.
Physical in-world text (signage, packaging labels, garment prints) must be scripted inside the relevant handle or beat prose as exact words in `"double quotes"` with language (if non-English), material/colour, size, and physical placement — never paraphrased and never inserted as an exception inside verbatim `no_text_rule`.
Beat lighting specifies direction relative to camera, quality (hard/soft/raking), temperature, and falloff — never studio or cinema fixture names; tie every colour accent to a visible surface or physical light source.
## Output Skeleton (exact headings)
1. ## Style Lock & camera_rig_lock (Verbatim)
2. ## Story Bible — logline, tone, visual world rules, runtime, visual traits.
3. ## Beat Sheet — Beat <NN> (00s-05s) | Location [loc-slug] primary_crop 01-wide|02-reverse|03-left34|04-right34 | Furniture [furn-slug|none] | Cast [char-slug (outfit)] | ActionSheet Y/N | Props [prop-slug crops 01,04|01-04|none] | Action while/then | Camera | Dialogue/Audio | Continuity In/Out | Colour/Light [cs-slot]: palette | time+light direction.
4. ## Character Inventory — id|visual_handle|role (exactly one lead)|outfit_states slug:handle|cast_variants 1|scale anchor (`<N> cm (lead)` or `<N> cm (+/-<D> cm vs lead, eye/shoulder landmark)`)|never_drift (2-4 specific physical drift bans; anchor any permanent scar, mole, piercing, or tattoo to a fixed anatomical landmark, left/right side, and cm/mm size)|performance_lock (10-20 word prompt-ready voice timbre/cadence — or `silent` — plus movement/stillness habit).
5. ## Location Inventory — id|EXT/INT|visual_handle|shared_world_links loc ids|none|hero_furniture yes/no+furn-slug.
6. ## Prop Inventory — id|visual_handle|touched|close_up|recurring|story_identity|class auto|sheet auto.
7. ## Hero Furniture Inventory if any — furn id|location_id|handle+exact counts+cm dimensions|source_crop.
## Gate 1
5 lines: duration, beats, forecast N chars x1 M locs x1, hero props, WAIT FOR HABIB GATE 1 APPROVAL.
<!-- /SEGMENT: frame_house_step1_story_bible_beatsheet.md -->

<!-- SEGMENT: frame_house_step2_casting_world_variants.md -->
# Frame House LIVE ACTION — Step 2: Casting + World Single-Pass x1 (Gate 2)
## Input Packet
This file + style + Step1 outputs + SHARED core-fix codes.
## Flow Contract
Starter "FORGE <asset> | LIVE ACTION | attach: <slot1|none>, <slot2|none>" + raw JSON, no fences/ratio/proper names, never exclusions, native 1K, x1, zero brackets. Every JSON no_text_rule verbatim: "NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim."
## Message Map
Characters: 1 chat each, x1 single variant (`var1`). World: 1 brief chat (single world spec, no A-D matrix), then 1 world chat (`world1`), anchor first `slot_1` none, anchor attached to remaining locations. Anchor=highest beat count, tie first exterior, then earliest beat. Multi-beat location uses first-beat light.
## Single-Variant Spec Axes (x1)
Characters: fixed 3-panel horizontal sheet (left 40% front head-and-shoulders close-up, center 30% full-body front head-to-toe, right 30% full-body true 90-degree side profile head-to-toe; edge-to-edge, zero gutters/borders/labels, identical subject/expression/base wardrobe/scale/even neutral-frontal casting illumination across all 3 panels; verbatim `Casting Ground` block from style file — neutral photoreal identity capture decoupled from scene-frame optics); carry Step 1 `visual_handle`, `scale_anchor` (`cm` plus relative delta vs lead), and `never_drift` physical bans verbatim; generate 1x canonical 3-panel casting sheet directly from Step 1 (zero A-D archetypes, zero alternatives).
World: fixed era/genre/layout/story functions (shared lens/DoF, motivated practical light, lived-in asymmetrical wear, zero HDR/CGI symmetry); pick exactly ONE discrete tier per axis for `world1`: wear `pristine|light-use|heavy-patina|decayed`, palette `warm-muted|warm-saturated|cool-muted|cool-high-contrast`, lighting `soft-diffused|high-key-crisp|chiaroscuro-hard|atmospheric-haze`, craftsmanship `mass-produced|vernacular-handmade|bespoke-ornate|improvised-patched`.
## Skeletons
Character: {"asset":"char-<slug>-var1","style_lock":"<verbatim>","subject":"<handle>","scale_anchor":"<height in cm; lead or +/-cm delta and eye/shoulder landmark vs lead, never head-units>","never_drift":["<2-4 specific physical drift bans verbatim from Step 1 Character Inventory>"],"layout":"horizontal 3-panel edge-to-edge strip (40% left, 30% center, 30% right), zero borders, zero gutters, zero labels, same subject/wardrobe/hair/lighting/neutral gray cyclorama across all 3 panels","panels":{"left_40":"dead-on front head-and-shoulders close-up, head squared and level with both ears equally visible and zero tilt or turn, neutral relaxed expression, eye-level, sharp facial geometry, skin pores/marks/freckles/scars, eyebrows, hairline, ears, neck, and collar","center_30":"full-body front head-to-toe uncropped, dead-on orthographic stance with shoulders and hips squared level to camera, feet parallel with even weight on both feet, arms relaxed at sides with natural open-fingered hands visible, full silhouette, base wardrobe front, and footwear","right_30":"full-body true 90-degree side profile head-to-toe uncropped, straight neutral posture, arms relaxed at sides, nose bridge/jaw/chin/ear profile, hair mass and back drape, posture, side wardrobe silhouette, and footwear profile"},"wardrobe":"<base handle>","background":"<casting ground>; flat uniform 18% neutral gray color field corner-to-corner (no floor seam, wall corner, horizon, gradient, vignette, or under-foot ambient occlusion), even shadowless neutral-frontal illumination across all 3 panels, true natural skin warmth and identical skin luminance/hue across close-up, front, and side panels (never cool-shifted, washed out, or darker on full-body panels), zero harsh directional face shadow, zero cast floor shadow or colour spill onto gray field","no_text_rule":"NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim.","never":["different person across panels","three-quarter turn in any panel","head tilt or rotation","contrapposto or hip-shifted stance","dynamic pose","non-neutral expression","hands hidden or melted","cropped head or feet","borders","gutters","panel bleed","beauty filter","harsh directional face shadow","cast floor shadow","backdrop seam or horizon","gradient or vignette","cool-shifted or uneven skin tone across panels","text","labels","props","extra characters"]}
Location: {"asset":"loc-<slug>-world1","style_lock":"<verbatim>","reference_slots":{"slot_1":"<none anchor|loc-<anchor>-world1.png>"},"subject":"<location handle>","world_spec":"<single tier spec>","coherence_rule":"shared lens/DoF, motivated practical light, lived-in asymmetrical wear, zero HDR/CGI symmetry","vantage":"hero establishing wide eye-level","light_air":"<cs-slot+time>","no_text_rule":"NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim.","never":["characters","text","watermarks","grid"]}
## Gate 2, Rejection, Manifest
Present each character (`var1`) and the single world (`world1`) individually for approve/reject. Every character `var1` MUST pass all five Gate 2 checks before approval (any single FAIL blocks approval):
1. **3-Panel Geometry & Cleanliness (PASS/FAIL):** exact 3 edge-to-edge horizontal panels (left 40% front head-and-shoulders close-up, center 30% full-body front head-to-toe uncropped, right 30% full-body true 90-degree side profile head-to-toe uncropped), native 1024px long edge, zero borders/gutters/labels/text, zero panel bleed, uniform matte neutral gray cyclorama and even frontal light across all 3 panels (FAIL -> `PANEL-LAYOUT`, `LABEL-TEXT`, `FILE-1K`, or `BG-COMPETE`).
2. **Cross-Panel Identity Lock (PASS/FAIL):** all 3 panels depict the unmistakably identical person — matching face bone structure, age, skin tone/pores/marks, eyebrow/eye/nose/lip geometry, hairline/hair mass, ear shape, body build, and base wardrobe across close-up, front, and side (FAIL -> `ID-DRIFT`).
3. **Profile, Pose & Hand Truth (PASS/FAIL):** right panel is a true 90-degree side profile (not 3/4), nose/chin/jawline/posture/rear hair drape reconcile physically with front and close-up panels, posture is straight/neutral, and visible hands have natural unmelted anatomy (FAIL -> `PANEL-STATE` or `STYLE-TIER-BREAK`).
4. **Never-Drift, Scale & Realism Lock (PASS/FAIL):** all Step 1 `never_drift` traits are visibly honoured, body proportions match declared `cm` `scale_anchor` (and relative height vs lead), and skin/fabric are unretouched photoreal with zero beauty filter, CGI sheen, or mood shadow (FAIL -> `ID-DRIFT` or `STYLE-TIER-BREAK`).
5. **World & Creative Fit (PASS/FAIL):** casting likeness and emotional fit match Step 1 Story Bible; `world1` holds chosen tier axes, style fidelity, and lived-in realism (world technical FAIL -> `WORLD-INCOHERENT` or `STYLE-TIER-BREAK`).
WAIT FOR HABIB GATE 2 APPROVAL.
- Technical defect only (fails checks 1–4 or world execution while creative casting/world direction is approved): one x1 core-fix pass using the exact defect code (never a new creative variant).
- Creative reject (wrong casting archetype/emotional fit or wrong world direction): STOP immediately, archive rejected asset to `archive/rejected/`, and return to Step 1 to revise the handle or world brief. Never generate a second variant, shortlist, comparison set, or fallback set.
Consolidation chat (only after all x1 assets are APPROVED): copy approved characters to `character/char-<slug>-var1.png` and approved world sources to `archive/approved-world-sources/loc-<slug>-world1.png` (zero `archive/variants/` spare pool). Manifest exact: {"track":"LIVE ACTION","project_slug":"<slug>","style_file":"<file>","style_lock":"<verbatim>","style_lock_sha256":"<code-computed|PENDING_TOOL_HASH>","camera_rig_lock":"<verbatim>","approval_lock":{"variant_count":1,"gate2_status":"APPROVED","approved_characters":{"char-<slug>":"character/char-<slug>-var1.png"},"approved_world":"world1","approved_locations_source":{"loc-<slug>":"archive/approved-world-sources/loc-<slug>-world1.png"}},"prop_inventory":[{"id":"prop-<slug>","class":"hero|non-hero"}],"assets":{"characters":["character/char-<slug>-var1.png"],"locations":[],"furniture":[],"props":[],"plans":[]},"beats":[],"hero_prop_coverage_pass":false}
<!-- /SEGMENT: frame_house_step2_casting_world_variants.md -->

<!-- SEGMENT: frame_house_step3_chosen_world_sheets.md -->
# Frame House LIVE ACTION — Step 3: Approved-World Sheets
## Input Packet
This file + style + SHARED codes + manifest + Step1 beat/inventories + approved x1 sheets. One chat/group + consolidation.
## Flow Contract
Starter "FORGE <asset> | LIVE ACTION | attach: <slot1|none>, <slot2|none>" + raw JSON, no fences/ratio/proper names, never exclusions, native 1K, x1. Every skeleton no_text_rule verbatim.
## Skeletons
Location grid: {"asset":"loc-<slug>-grid","style_lock":"<verbatim>","reference_slots":{"slot_1":"archive/approved-world-sources/loc-<slug>-world1.png"},"subject":"<handle>","light_air":"<cs-slot>","firewall":"preserve architecture/materials/palette/lighting; ONLY angle changes; hold light physically across angles (key camera-right in wide is camera-left in reverse); shared lens/DoF, motivated practical light, lived-in asymmetrical wear, zero HDR/CGI symmetry","grid_layout":"exact 2x2 edge-to-edge zero borders/gutters/labels 50% splits","quadrants":{"TL":"hero wide","TR":"reverse","BL":"left 3/4","BR":"right 3/4"},"no_text_rule":"NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim.","never":["borders","gutters","labels","characters","text"]}
Furniture: {"asset":"furn-<slug>-detail","style_lock":"<verbatim>","reference_slots":{"slot_1":"location/loc-<slug>-01-wide.png"},"subject":"<handle+counts+cm dimensions>","vantage":"straight-on full-frame elevation","no_text_rule":"NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim.","never":["characters","text","cropped edges"]}
Prop grid: {"asset":"prop-<slug>-grid","style_lock":"<verbatim>","reference_slots":{"slot_1":"character/char-<handler-or-lead>-var1.png","slot_2":"<loc wide|none>"},"slot_roles":"slot_1 (handling character 3-panel var1, default lead) governs hand skin tone, age, knuckles/nails realism, and cm body/hand scale for BR scale-in-hand; slot_2 governs ambient light/palette only","subject":"<handle scale cm and handler/lead height, never head-units, plus wear>","grid_layout":"exact 2x2 zero borders/gutters/labels","quadrants":{"TL":"identity","TR":"detail","BL":"reverse","BR":"scale-in-hand with natural unmelted fingers and wrist matching slot_1 skin/age"},"no_text_rule":"NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim.","never":["borders","gutters","labels","text","melted fingers","mismatched hand skin tone"]}
Outfit: {"asset":"char-<slug>-outfit-<state>","style_lock":"<verbatim>","reference_slots":{"slot_1":"character/char-<slug>-var1.png"},"slot_roles":"slot_1 is the 3-panel identity master: lock face geometry/skin marks/hairline to left close-up panel, front proportions/height/posture to center panel, and hair mass/build to right side panel; output a single full-body front plate changing ONLY wardrobe","scale_anchor":"<verbatim from Step 1/Step 2>","never_drift":["<verbatim from Step 1 Character Inventory>"],"firewall":"face/age/skin marks/hair/build/height/tier locked to slot_1; ONLY wardrobe changes","pose_framing":"single full-body front head-to-toe uncropped neutral straight standing, arms relaxed at sides with natural open-fingered hands visible","wardrobe":"<handle>","background":"uniform matte neutral gray cyclorama and even soft neutral-frontal casting illumination matching slot_1 optics (single full-body front frame only; do not repeat 3-panel layout)","no_text_rule":"NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim.","never":["face change","age or body shift","hair change","3-panel split","dynamic pose","cropped head or feet","cast floor shadow","text","labels"]}
Action: {"asset":"act-char-<slug>-beat<NN>","style_lock":"<verbatim>","reference_slots":{"slot_1":"character/char-<slug>-var1.png","slot_2":"<character/char-<slug>-outfit-<state>.png|none>"},"slot_roles":"slot_1 (3-panel identity master) locks face geometry, skin marks, hair mass, and body proportions from close-up, front, and side panels; slot_2 (when present) locks non-base wardrobe only","scale_anchor":"<verbatim from Step 1/Step 2>","never_drift":["<verbatim from Step 1 Character Inventory>"],"firewall":"identity locked to slot_1 and wardrobe locked to slot_2 (or slot_1 base when slot_2 is none); ONLY pose and expression change","wardrobe":"<matching handle>","layout":"2-panel 50% left / 50% right edge-to-edge zero borders/gutters/labels","panels":{"left":"<exact extreme full/medium pose preserving slot_1 body proportions and side/front silhouette>","right":"<extreme close-up expression written as observable facial muscle positions (brows, eyelids, nostrils, jaw, mouth corners — never abstract emotion words) preserving slot_1 left-panel facial geometry, skin pores, marks, and hairline>"},"background":"uniform matte neutral gray cyclorama and even soft neutral-frontal casting illumination matching slot_1 (zero scene background or mood relighting)","no_text_rule":"NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim.","never":["face change","wardrobe drift","scene background","mood lighting","borders","gutters","labels","text","extra characters"]}
## Execution, Crop, Plan, Manifest
Order location grids, furniture, props, outfits beyond base, action only ActionSheet Y, plans. Crop deterministic Pillow/ImageMagick exact halves, raw archive/raw-grids/, seam inspect, crops exempt FILE-1K. Plan programmatic SVG/PNG 1024 canvas walls/doors/furniture/FOV cones, non-generator-ref/plan-loc-<slug>.png, never generator.
Filenames location/loc-<slug>-01-wide/-02-reverse/-03-left34/-04-right34.png, location/furn-<slug>-detail.png, props/prop-<slug>-01-identity/-02-detail/-03-reverse/-04-scale-hand.png, character/char-<slug>-outfit-<state>.png, character/act-char-<slug>-beat<NN>.png.
Sequential manifest append assets; consolidation beats[] objects {"beat_id":"beat<NN>","time_range":"00s-05s","location_crops":[],"furniture":[],"characters":[],"action_sheets":[],"hero_props":[],"non_hero_props":[]}; coverage true only all hero 4 crops.
Manifest mapping: register `location/loc-<slug>-01..04.png` in `assets.locations[]`; `location/furn-<slug>-detail.png` in `assets.furniture[]` and `beats[].furniture[]`; `character/char-<slug>-var1.png` first in `beats[].characters[]` for every on-screen character (always retained even on non-base outfit beats); `character/char-<slug>-outfit-<state>.png` in `assets.characters[]` and appended after `var1` in `beats[].characters[]`; `character/act-char-<slug>-beat<NN>.png` in `assets.characters[]` and `beats[].action_sheets[]`; `props/prop-<slug>-01..04.png` in `assets.props[]` and `beats[].hero_props[]`; `non-generator-ref/plan-loc-<slug>.png` in `assets.plans[]`; `beats[].non_hero_props[]` stores bare `<prop-slug>` ids (Step 4 renders `"<id> (non-hero, text-only)"`).
<!-- /SEGMENT: frame_house_step3_chosen_world_sheets.md -->

<!-- SEGMENT: frame_house_step4_prompt_pack.md -->
# Frame House LIVE ACTION — Step 4: Prompt Pack
## Input Packet
Manifest + Step1 beat sheet + registered character/location/props/non-generator-ref files + SHARED codes. Deterministic script/code only.
## Pack
index.html beside <project_slug>-prompt-pack.zip. Paths/locks/coverage from manifest, beat prose Step1. Zip manifest.json, style-lock.txt, camera_rig_lock.txt, beat-sheet.txt resolved from beats[], character/, location/, props/, non-generator-ref/.
Resolution: loc->location_crops+furniture; char base->characters base (`var1`); char state->base (`var1`)+outfit+action; hero prop->hero_props; non-hero->"<id> (non-hero, text-only)".
## Mechanical Gate
1 zero `archive/` in zip. 2 every hero prop 4 crops, coverage true. 3 every `assets`/`beats`/`approval_lock.approved_characters`/`beat-sheet` path exists in zip, exempt `style_file`, `approval_lock.approved_locations_source`, non-hero tags. 4 `style-lock` byte+hash match and `camera_rig_lock.txt` byte match: if input `manifest.style_lock_sha256` is `"PENDING_TOOL_HASH"`, Step 4 deterministic script MUST compute `sha256(UTF-8 bytes of manifest.style_lock)`, write it to `manifest.json` and verify byte-equality with `style-lock.txt`; stop if a pre-existing non-placeholder hash mismatches or if `"PENDING_TOOL_HASH"` remains in the output zip. 5 track `LIVE ACTION`. 6 x1 enforcement: `manifest.approval_lock.variant_count == 1`, `manifest.approval_lock.gate2_status == "APPROVED"`, and zero filenames matching `-var[A-D]` or `-world[A-D]` exist in manifest or zip. 7 identity-master retention: for every beat in `manifest.beats[]`, every character appearing in `beats[].characters[]` (via an outfit path) or `beats[].action_sheets[]` MUST also have its corresponding 3-panel base sheet `character/char-<slug>-var1.png` listed first in `beats[].characters[]` and present in the zip; stop if any outfit or action beat lacks its `var1` master.
## Gate 4
Render index.html contact sheets beside resolved beats, Download CTA links zip. WAIT FOR HABIB GATE 4 APPROVAL before Step5.
<!-- /SEGMENT: frame_house_step4_prompt_pack.md -->

<!-- SEGMENT: frame_house_step5_video_prompt_forge.md -->
# Frame House LIVE ACTION — Step 5: Video Prompt Forge
## Input Packet
This file + SHARED codes + Gate 4 approved x1 prompt pack zip + explicit generator spec platform/max_ref_images/max_duration_sec/aspect_ratio/ref_syntax. Missing field stops, never guess. Never request alternate character/world variants; missing assets emit `STEP3-SIDELOOP` only.
## Packing and Pruning
One handoff zip with folders seg-01..seg-NN (use root only when total segments == 1). Pack floor(max_duration/5) beats/segment, <5 incompatible.
Prune strictly from lowest tier (Tier 7) upward until attached images <= `max_ref_images`:
- Tier 1 (NEVER DROP): `00-last-frame-from-seg-<MM>.png` (for `seg-02+`).
- Tier 2 (NEVER DROP): primary on-screen character's 3-panel base identity sheet (`char-<slug>-var1.png`) — mandatory even on non-base outfit or ActionSheet beats.
- Tier 3 (prunable only after Tiers 4–7 are empty; fold any dropped outfit/action spec verbatim into timed prose): primary character's active `outfit` sheet (`char-<slug>-outfit-<state>.png`) or `ActionSheet` (`act-char-<slug>-beat<NN>.png`); tie-break: active non-base `outfit` > `ActionSheet`, and across beats in one segment: entry > mid > exit.
- Tier 4 (prunable only after Tiers 5–7 are empty; log warning in `readme.md`): primary location crop (`loc-<slug>-01..04.png` matching beat `primary_crop`).
- Tier 5: secondary on-screen character's 3-panel base identity sheet (`char-<secondary>-var1.png`); if dropped, carry secondary character's `visual_handle`, `scale_anchor`, and `never_drift` verbatim in prompt prose.
- Tier 6: hero prop crops — default tie-break `01-identity` > `04-scale-hand` > `02-detail` > `03-reverse` (on close-up hand-interaction beats, elevate `04-scale-hand` above `01-identity`).
- Tier 7 (drop first): secondary location crops, hero furniture detail (unless beat is a hero-furniture close-up, where it ties Tier 6), and secondary character outfit/action sheets.
If mandatory non-droppable assets (Tier 1 + Tier 2) exceed `max_ref_images`, STOP (incompatible generator spec). Never drop `var1` to keep an outfit or action sheet.
## Segment Files
seg-01 01-=Image1. seg-0M 00-last-frame-from-seg-<MM>.png=Image1, 01-=Image2. Assets 01-<basename> upload order. Reference Index prints prefix + Image N + explicit usage role; for every attached 3-panel character sheet (`char-<slug>-var1.png`), Reference Index MUST bind panel usage verbatim:
- `Left panel (40% close-up)` -> governs face geometry, age, skin pores/marks, hairline, eyes, neck, and collar on close-up, medium-close, reaction, and dialogue shots (and facial truth on all wider shots).
- `Center panel (30% full-body front)` -> governs full-body silhouette, proportions, height (`scale_anchor`), front posture, and base front wardrobe on medium, two-shot, full-body front, and approach shots.
- `Right panel (30% full-body side)` -> governs nose/jaw/ear profile, posture, rear hair mass/drape, and side garment silhouette on profile, over-shoulder, side-tracking, walk-past, and back-3/4 shots.
- `Single-frame rule`: render one continuous live-action camera frame only; never copy the 3-panel split layout or neutral gray casting cyclorama into the scene.
prompt.txt: style-lock verbatim + camera_rig_lock verbatim, avoid AI gloss, unmotivated crane/drone, plastic skin, teal-orange over-grade, animation/CGI leak, plus all active style Never-list bans; Reference Index; Entry state (for any 2+ character segment, state each character's `cm` height and exact relative height delta/anatomical landmark vs lead from Step 1 `scale anchor`, anchored to their `var1` center/right full-body panels); timed action actual timestamps/camera/dialogue (resolution filter: describe only details physically resolvable at the shot's distance, motion, and light — omit micro-texture/jewelry/small text on wide or fast-moving subjects); Exit state; Avoid including 3-panel split-screen/collage layout, neutral gray casting cyclorama leak, and "NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim.".
Scene re-grounding (mandatory in `prompt.txt` Entry state for every on-screen character): state physical floor/surface contact with weight and contact shadow, world-geometry height anchor against a visible set landmark in `cm` (including 1-character segments), and the scene's directional light-side, quality, and colour temperature landing on face and wardrobe (explicitly overriding the flat neutral-gray casting illumination of `var1`/`outfit`).
readme.md: settings, upload checklist (clean native PNG last frame, rename exact), verification checklist (face/marks match `var1` left close-up, front silhouette/wardrobe match center panel or active outfit, profile/hair-mass match right side panel, multi-char height delta held, zero 3-panel/gray-cyclorama leak, motion/rig lock, seam continuity), actual duration.
Performance lock binding: for every on-screen or speaking character in a segment, copy their Step 1 `performance_lock` verbatim into `prompt.txt` (movement/stillness in Entry state, vocal descriptor on dialogue timestamps) and verify vocal/mannerism continuity in `readme.md`'s verification checklist.
## Freeze
Missing asset emits {"ticket":"STEP3-SIDELOOP","missing_asset":"<path>","beat_id":"beat<NN>","reason":"<why>","firewall_slot_1":"<sheet>"}; Step3 produces, manifest updates, Step4 rebuilds, then resume. No ad-hoc generation.
<!-- /SEGMENT: frame_house_step5_video_prompt_forge.md -->

<!-- SEGMENT: frame_house_reference_core_fix_codes.md -->
# Frame House SHARED — Core-Fix Codes (lean)
- `FILE-1K`: raw generated asset is not 1024px on the long edge (deterministic 2x2 crops exempt).
- `STYLE-LOCK-MISSING`: verbatim `style_lock` or `camera_rig_lock` omitted, paraphrased, or truncated.
- `VAR-BASE-MISSING`: required locked reference sheet missing or swapped (including missing 3-panel `var1` master in `slot_1` for Step 3 outfit/action/prop sheets, or missing outfit in `slot_2` on non-base ActionSheets).
- `STYLE-TIER-BREAK`: track/style realism violated (LIVE ACTION: CGI/plastic sheen, beauty-filter skin smoothing, anatomical distortion such as melted fingers/ears, HDR halo, animation/illustration leak, or wrong lens/lighting grammar; ANIMATION: photoreal/3D leak).
- `ID-DRIFT`: character face, age, skin marks, hair mass, body proportions, relative `cm` scale, or Step 1 `never_drift` traits drifted — either across panels within a Step 2 3-panel sheet (intra-sheet mismatch between close-up, front, and side) or away from the locked `var1` master in Step 3/5.
- `GRAY-FIELD`: neutral gray casting cyclorama or 3-panel split-screen collage leaking into a scene, location, or Step 5 video frame (does not apply to the intentional Step 2/3 casting cyclorama).
- `PANEL-LAYOUT`: wrong panel count, broken split proportions (character sheet not 3-panel 40% close-up / 30% full-front / 30% full-side, or ActionSheet not 2-panel 50% / 50%), inter-panel bleed/overlap, or cropped head/feet on an uncropped multi-panel sheet (Image fix only, never deterministic crop).
- `PANEL-STATE`: wrong camera angle (e.g., 3/4 turn instead of true 90-degree side profile), non-neutral or wrong pose/expression, occluded/unnatural hand posture, or wardrobe state mismatch inside a Step 2 3-panel character sheet, Step 3 2-panel ActionSheet, or Step 5 beat frame.
- `LABEL-TEXT`: unwanted quadrant labels, borders, gutters, or UI chrome rendered on a grid/sheet.
- `BG-COMPETE`: background clutter, scene spill, harsh directional face shadow, or cast floor shadow contaminating a Step 2/3 casting cyclorama, or scene background clutter/lighting/framing competing with the primary subject/action.
- `TEXT-ONSCREEN`: unscripted subtitles, captions, watermarks, or rendered lettering in frame (`no_text_rule` violation).
- `WORLD-INCOHERENT`: location architecture, lighting direction, wear tier, or palette breaks chosen world rules.
- `CROP-BLEED`: 2x2 grid crop shows border/gutter bleed or adjacent-quadrant spillover.
- `HERO-GAP`: hero prop missing any of its 4 required crops (`01-identity`, `02-detail`, `03-reverse`, `04-scale-hand`).
- `PACK-REF-BROKEN`: manifest path, beat reference, or zip asset missing, mismatched, or pointing to `archive/`.
- `SEAM-DRIFT`: visual jump in identity, wardrobe, lighting, or geography across a Step 5 segment boundary.
- `MOTION-TIER-BREAK`: video motion violates track/rig lock (LIVE ACTION: unmotivated crane/drone, AI float, CGI physics, or wrong rig grammar; ANIMATION: cadence/photoreal drift).
## Routing
Image codes (`STYLE-LOCK-MISSING`, `VAR-BASE-MISSING`, `STYLE-TIER-BREAK`, `ID-DRIFT`, `PANEL-LAYOUT`, `PANEL-STATE`, `LABEL-TEXT`, `BG-COMPETE`, `TEXT-ONSCREEN`, `WORLD-INCOHERENT`): preserve full original JSON + add `defect_code`, `one_change`, and `protected`; approved fix overwrites canonical filename, defective copy moves to `archive/rejected-fixes/`.
- Step 2 character/world core-fix `slot_1` rule: attach the defective Step 2 candidate in `slot_1` and list passing panels/elements in `protected` (e.g., `"left close-up face identity"`) so the single pass repairs only `one_change` without replacing the approved casting face.
- Step 3 core-fix `slot_1` rule: ALWAYS keep the Gate 2 approved master (`char-<slug>-var1.png` or `loc-<slug>-world1.png`) in `slot_1` (and approved outfit in `slot_2` for non-base ActionSheets); NEVER attach the defective Step 3 output as `slot_1`.
Deterministic codes (`FILE-1K`, `CROP-BLEED`, `HERO-GAP`, `PACK-REF-BROKEN`): fix via script, manifest, or `STEP3-SIDELOOP`, never image regen.
Video codes (`SEAM-DRIFT`, `MOTION-TIER-BREAK`, `GRAY-FIELD`, `BG-COMPETE`, `TEXT-ONSCREEN`, `ID-DRIFT`, `PANEL-STATE`): patch Step 5 `prompt.txt` (verify Reference Index panel bindings and Avoid list), x1 Habib approval. Habib names code + target + one change + protected; one pass, no loops.
<!-- /SEGMENT: frame_house_reference_core_fix_codes.md -->

<!-- SEGMENT: style-cinematic.md -->
# Frame House LIVE ACTION — Style: Cinematic

## Purpose / scope
Feature-film live-action grammar for the 5-step Frame House LIVE ACTION pipeline (5s beats, Step 2 x1 casting/world single-pass, Step 3 2x2 location/prop grids, Step 5 video prompt forge). Native 1K (1024px long edge), no upscaling. Real-world centimetre scale (`cm` and lead height, never head-units) for people, props, doors, and furniture.

## Capture grammar
- **Lens/optics:** full-frame stills character. 35mm for geography/two-shots,
  50mm for singles, 85mm only for a declared close push. Shallow depth with
  intent: subject plane sharp, background falls off in readable layers —
  never uniform blur, never everything tack-sharp.
- **Light:** one motivated key with direction and falloff (window, doorway,
  practical lamp, streetlight). Practicals visible in frame motivate accents.
  Shadows keep colour and detail; never crushed to pure black by default,
  never symmetrical studio fill in a real room.
- **Sensor/grain/finish:** fine film grain in the finish, laid over detail,
  not noise smeared through it. Filmic contrast curve, restrained saturation,
  palette governed by the run colour script. No teal-orange default, no HDR
  halos, no beauty-filter smoothing. Skin shows pores and uneven tone;
  fabric shows weave; reflections have a visible source.

## Anti-AI lived-in rules
Positive tells, at least two per frame, story-motivated: scuffed floor edge
where feet actually pass, dust in the key-light shaft, a chair left slightly
askew, condensation or fingerprint on glass, creased clothing at joints,
uneven wall paint, a cable taped along a skirting board, objects mid-use
(open book face-down, half-drunk tea). Wear follows use, never random dirt.
Bans: plastic/waxy skin, symmetrical faces, pristine showroom sets, bokeh
balls everywhere, melted fingers/ears/jewellery in close shots, floating
props without contact shadow, reflections with no visible source.

## Capture & Look Lock (Verbatim)
`LIVE ACTION cinematic feature-film capture: full-frame 35mm wide / 50mm singles / 85mm close push, shallow-layered depth of field (subject sharp, background in readable layers, never uniform blur), single motivated key light with natural falloff and visible practical accents, coloured detailed shadows (never crushed black), fine film grain over detail, filmic contrast curve, restrained colour-script saturation, natural skin pores and fabric weave, lived-in asymmetrical wear, real-world cm scale, zero HDR/CGI sheen, zero teal-orange default, zero animation or illustration leak.`

## cs-slot Palette Tokens
- `cs-01`: Warm practical tungsten interior (amber key, muted ochre midtones, deep cool-slate shadow fill)
- `cs-02`: Overcast natural daylight (soft neutral-cool window key, desaturated earth midtones, gentle charcoal shadows)
- `cs-03`: Golden-hour low directional sun (warm raking key, dusty terracotta highlights, long blue-grey shadows)
- `cs-04`: Night practical/sodium exterior (motivated streetlamp/shopfront pools, deep indigo ambient, preserved shadow detail)

## Casting Ground (Verbatim)
`Unretouched live-action 3-panel horizontal casting sheet (left 40% front close-up, center 30% full-body front, right 30% full-body true 90-degree side profile; edge-to-edge, zero borders/gutters/labels) on a uniform matte neutral gray cyclorama, even soft neutral-frontal casting illumination with zero harsh directional face shadow or floor cast shadow, locked 50mm or 85mm full-frame portrait optics, identical person across all 3 panels (locked facial bone structure, age, skin micro-texture/pores/marks, hairline, hair mass, ear/nose/jaw profile, posture, and base fabric drape), zero beauty retouch, real-world cm height anchor.`

## camera_rig_lock (Verbatim)
`Full-frame cinema camera on tripod, dolly, or weighted shoulder rig; motivated camera movement only (dolly with approach, pan with gaze) or deliberate locked-off frame; intentional headroom; zero unmotivated crane/drone sweeps, zero gimbal-float AI drift, zero handheld phone jitter.`

## Sheet, Grid & Beat Implications
Base character sheets use the 3-panel Casting Ground block to lock photoreal identity without mood lighting; Step 3 outfit sheets use a single full-body front frame on the matching neutral gray ground anchored to the 3-panel base. Location 2x2 grids and hero furniture/prop sheets lock the chosen world's motivated key-light direction and lived-in tells. ActionSheets are generated only when Step 1 marks `ActionSheet Y` (extreme expression or acrobatic pose); otherwise performance lives in Step 5 timed beat prose (restrained subtext: breath, eye flicks, weight shift, hand tension).

## Never list
Never: phone deep-focus/HDR look, studio three-point light, beauty filter,
uniform background blur, crushed black shadows, stock-render anywhere-rooms,
camera/action teleportation between intervals, baked subtitles, model or
resolution change justified by style.
<!-- /SEGMENT: style-cinematic.md -->

<!-- SEGMENT: style-iphone.md -->
# Frame House LIVE ACTION — Style: iPhone

## Purpose / scope
Shot-on-phone live-action grammar for the 5-step Frame House LIVE ACTION pipeline (5s beats, Step 2 x1 casting/world single-pass, Step 3 2x2 location/prop grids, Step 5 video prompt forge). Native 1K (1024px long edge), no upscaling. Real-world centimetre scale (`cm` and lead height, never head-units). No baked subtitles or on-screen text unless explicitly scripted verbatim.

## Capture grammar
- **Lens/optics:** phone computational look — wide main-camera character
  (24–28mm equivalent), deep focus front to back, aggressive sharpening with
  visible edge halos on high-contrast borders. Slight wide-angle stretch at
  frame edges is correct; large-format bokeh is a reject.
- **Light:** available light only. Auto-exposure behaviour: face brightens,
  window/sky behind blows out; HDR tone mapping lifts shadows flat. Mixed
  colour temperatures stay mixed — warm tube light against blue daylight is
  kept, never colour-corrected into one clean temperature.
- **Sensor/grain/finish:** sensor noise in low light, sharpening halos,
  slight highlight clipping. Phone colour science: slightly warm skin,
  saturated everyday colours. No film grain, no cinematic grade, no filmic
  contrast curve.

## Anti-AI lived-in rules
Positive tells, at least two per frame, unstyled and specific: charging
cable on the floor, plastic chair beside a good one, wall calendar or
sticker, scuffed paint by the door handle, fan or tube-light in frame,
everyday clutter with an owner (bag on chair, slippers by the door, steel
glass on the table), imperfect headroom, propped-phone angle where the story
says someone filmed it. Clutter is lived, never art-directed
minimalism and never random mess. Bans: styled/propped minimalism, perfect
skin, symmetrical composition, studio lighting, shallow depth, "shot on
phone" claims over a large-format image.

## Capture & Look Lock (Verbatim)
`LIVE ACTION shot-on-iPhone capture: 24-28mm equivalent wide phone main-camera optics, deep front-to-back focus with slight wide-angle edge stretch, available light only with mixed colour temperatures kept raw, phone auto-exposure prioritizing faces with blown windows/sky, computational HDR lifted shadows, visible sharpening halos and low-light sensor noise (zero film grain), saturated everyday phone colour with slightly warm skin, unstyled lived-in clutter, real-world cm scale, zero large-format bokeh, zero studio lighting, zero animation or CGI leak.`

## cs-slot Palette Tokens
- `cs-01`: Mixed indoor tube-light + window daylight (cool-white fluorescent overhead, blue-clipped window, warm everyday skin)
- `cs-02`: Bright outdoor midday phone HDR (high-key sunlit asphalt, saturated everyday colours, flat lifted shadows)
- `cs-03`: Dim evening practical interior (warm tungsten bulb, noisy low-light shadows, slight highlight clipping)
- `cs-04`: Street/night handheld (mixed neon/LED/headlight temperatures, visible sensor noise, raw ungraded contrast)

## Casting Ground (Verbatim)
`Unretouched live-action 3-panel horizontal casting sheet (left 40% front close-up, center 30% full-body front, right 30% full-body true 90-degree side profile; edge-to-edge, zero borders/gutters/labels) on a uniform matte neutral gray cyclorama, even soft neutral-frontal casting illumination with zero harsh directional face shadow or floor cast shadow, locked 50mm neutral portrait optics for distortion-free identity truth (scene frames revert to 24-28mm phone optics), identical person across all 3 panels (locked facial bone structure, age, skin micro-texture/pores/marks, hairline, hair mass, ear/nose/jaw profile, posture, and base fabric drape), zero beauty retouch, real-world cm height anchor.`

## camera_rig_lock (Verbatim)
`Handheld smartphone main camera (24-28mm equivalent) or propped-phone static angle; natural handheld micro-jitter and candid reframing corrections; imperfect lived-in headroom; zero dolly smoothness, zero gimbal-stabilized arcs, zero cinema crane/drone moves.`

## Sheet, Grid & Beat Implications
Base character sheets use the 3-panel Casting Ground block to lock distortion-free photoreal identity; Step 3 outfit sheets use a single full-body front frame on the matching neutral gray ground anchored to the 3-panel base; scene locations and Step 5 video prompts apply the full iPhone computational/handheld finish. Location 2x2 grids preserve available light, mixed colour temperatures, and lived-in clutter across all four angles. ActionSheets are generated only when Step 1 marks `ActionSheet Y`; otherwise candid, unposed behaviour is directed in Step 5 beat prose.

## Never list
Never: cinematic shallow depth, film grain, filmic grade, studio light,
styled minimalism, perfect skin, colour-corrected single temperature,
gimbal-smooth camera, baked subtitles, model or resolution change justified
by style.
<!-- /SEGMENT: style-iphone.md -->

<!-- SEGMENT: style-real-life-ad.md -->
# Frame House LIVE ACTION — Style: Real-Life Ad

## Purpose / scope
Commercial live-action grammar inside believable real life for the 5-step Frame House LIVE ACTION pipeline (5s beats, Step 2 x1 casting/world single-pass, Step 3 2x2 location/prop grids, Step 5 video prompt forge, payoff/packshot on final beat). Native 1K (1024px long edge), no upscaling. Real-world centimetre scale (`cm` and lead height, never head-units), including exact product dimensions.

## Capture grammar
- **Lens/optics:** clean commercial capture, 50mm character for people,
  85mm-equivalent product close-ups. Moderate-shallow depth: subject and
  product sharp, real room readable behind — never a studio void, never
  phone deep-focus flatness.
- **Light:** controlled and flattering but motivated by the scene (window,
  kitchen light, shopfront). Product gets its own clean key so label and
  colour read true, without turning the room into a set. Highlights on
  packaging are shaped, not blown; skin stays real under the flattery.
- **Sensor/grain/finish:** polished yet tactile — condensation, crumb,
  fabric weave, skin texture all real. Bright finish, high colour
  separation, brand colour exact and identical across every interval;
  colour script still governs interval-to-interval progression. No muddy
  grade, no film grain, no CGI sheen.

## Anti-AI lived-in rules
Positive tells around the product, at least two per frame: a used mug beside
the hero pack, creased shirt, real kitchen clutter pushed naturally aside
(not vanished), scuffed table edge, steam or condensation behaving
physically, hands with real nails/knuckles holding the product with weight
and contact shadow. The room is someone's, the product is the guest of
honour. Bans: distorted packaging or label, invented label copy, floating
product, plastic food/skin, over-polished CGI surfaces, brand-colour drift,
showroom room with one product in it, hands displaying the pack to camera
like a catalogue.

## Capture & Look Lock (Verbatim)
`LIVE ACTION real-life commercial capture: clean 50mm people / 85mm product close-up optics, moderate-shallow depth of field (subject and hero product tack-sharp, lived-in room readable behind), scene-motivated flattering key light plus clean dedicated product key with shaped highlights, bright tactile finish with high colour separation and exact brand palette (zero brand-colour drift), zero film grain, real skin pores/fabric weave/condensation, authentic inhabited room tells, real-world cm scale including product geometry, zero CGI sheen, zero studio void, zero animation leak.`

## cs-slot Palette Tokens
- `cs-01`: Bright morning kitchen/living daylight (clean crisp window key, warm neutral room tones, true-to-spec brand colour pop)
- `cs-02`: Warm afternoon retail/shopfront (flattering golden-neutral motivated light, rich tactile textures, protected label highlights)
- `cs-03`: Clean indoor practical evening (bright controlled household practicals, warm skin, high colour separation)
- `cs-04`: Hero packshot payoff (motivated table/counter key, crisp shaped packaging speculars, readable lived-in background bokeh)

## Casting Ground (Verbatim)
`Unretouched live-action 3-panel horizontal casting sheet (left 40% front close-up, center 30% full-body front, right 30% full-body true 90-degree side profile; edge-to-edge, zero borders/gutters/labels) on a uniform matte neutral gray cyclorama, even soft neutral-frontal casting illumination with zero harsh directional face shadow or floor cast shadow, locked 50mm or 85mm commercial portrait optics, identical person across all 3 panels (locked facial bone structure, age, skin micro-texture/pores/marks, hairline, hair mass, ear/nose/jaw profile, posture, and base fabric drape), zero glamour or beauty retouch, real-world cm height anchor.`

## camera_rig_lock (Verbatim)
`Precision commercial cinema rig on tripod, slider, or controlled dolly; deliberate push-in to product or scripted orbit only; locked clean framing for final packshot payoff; zero handheld phone jitter, zero unmotivated drone sweeps, zero cinematic gloom.`

## Sheet, Grid & Beat Implications
Hero product/prop 2x2 sheets are the geometry, label, colour, and `cm` truth anchor (when a client brief supplies an exact brand `#HEX`, pair it with a plain colour name on the hero product surface). Base character sheets use the 3-panel Casting Ground block with zero glamour retouch; Step 3 outfit sheets use a single full-body front frame on the matching neutral gray ground anchored to the 3-panel base. Location 2x2 grids establish the lived-in room at locked light. ActionSheets are generated only when Step 1 marks `ActionSheet Y`; otherwise product-in-use tactics (reaching, pouring, tasting, offering) are directed in Step 5 beat prose.

## Never list
Never: invented/distorted label copy, brand-colour drift, floating product,
studio-void background, plastic skin/food, CGI sheen, catalogue display
hold, tidied-away real room, baked subtitles or price text, model or
resolution change justified by style.
<!-- /SEGMENT: style-real-life-ad.md -->

<!-- SEGMENT: style-tv-show.md -->
# Frame House LIVE ACTION — Style: TV Show

## Purpose / scope
Broadcast episodic live-action grammar for the 5-step Frame House LIVE ACTION pipeline (5s beats, Step 2 x1 casting/world single-pass, Step 3 2x2 location/prop grids, Step 5 video prompt forge). Repeatable standing set with consistent coverage. Native 1K (1024px long edge), no upscaling. Real-world centimetre scale (`cm` and lead height, never head-units), including standing-set dimensions.

## Capture grammar
- **Lens/optics:** broadcast zoom character, roughly 35–70mm equivalent,
  moderate depth of field — faces sharp, set behind readable but softer.
  Coverage set per scene: establishing wide, medium two-shot, over-shoulder
  singles, reaction close-up. Angles repeat across intervals and episodes;
  a new angle must be declared, not improvised.
- **Light:** broadcast lighting — bright, even, flattering, built into the
  set (soft key, gentle fill, practicals always on). Faces readable from
  every coverage angle; shadows soft/shallow, never moody darkness. Time of
  day is suggested by window backing, not relighting the room.
- **Sensor/grain/finish:** clean broadcast capture, mild sharpening, no film
  grain or heavy grade. Colour/exposure consistent across beats — drift
  reads as a broken episode, not mood. Skin television-clean: pores present,
  no waxy smoothing, no gritty push.

## Anti-AI lived-in rules
Lived-in means inhabited standing set, not dirt: sofa cushions compressed
where people always sit, photo wall that never moves, counter kettle/jar/
spice row in fixed spots, same jackets on the coat hook, rug edge curled at
the same corner, remotes/books left where the last scene dropped them.
Personal objects accumulate by episode logic and stay put. Bans: showroom sets,
furniture migrating between beats, new props appearing without a story
beat, cinematic darkness, single-source motivated gloom, pristine walls with
no pictures/hooks/marks of habitation, random clutter sprinkled for realism.

## Capture & Look Lock (Verbatim)
`LIVE ACTION broadcast TV-show capture: 35-70mm broadcast zoom optics with repeatable coverage angles, moderate depth of field (faces sharp, standing set readable behind), bright even built-in broadcast set lighting (soft key, gentle fill, practicals always on, shallow soft shadows, faces readable from every angle), clean broadcast sensor finish with mild sharpening, zero film grain, consistent broadcast colour and exposure across all beats, television-clean natural skin with pores, inhabited standing-set continuity, real-world cm scale, zero cinematic gloom, zero handheld jitter, zero animation or CGI leak.`

## cs-slot Palette Tokens
- `cs-01`: Daytime standing-set interior (bright even set key, cool daylight window backing, consistent neutral broadcast balance)
- `cs-02`: Evening standing-set interior (warm-balanced even set key, practical lamps always on, dark window backing, no moody shadow crush)
- `cs-03`: Workplace/cafe broadcast interior (high-key overhead practicals, crisp colour separation, flattering even facial exposure)
- `cs-04`: Exterior daytime episodic (bright even daylight fill, clean broadcast contrast, consistent skin tones)

## Casting Ground (Verbatim)
`Unretouched live-action 3-panel horizontal casting sheet (left 40% front close-up, center 30% full-body front, right 30% full-body true 90-degree side profile; edge-to-edge, zero borders/gutters/labels) on a uniform matte neutral gray cyclorama, even soft broadcast frontal key and gentle fill with zero harsh directional face shadow or floor cast shadow, locked 50mm neutral portrait optics, identical person across all 3 panels (locked facial bone structure, age, television-clean skin with pores/marks, hairline, hair mass, ear/nose/jaw profile, posture, and base fabric drape), zero beauty retouch, real-world cm height anchor.`

## camera_rig_lock (Verbatim)
`Multi-camera broadcast pedestal/tripod rig; stable locked framing with declared coverage cuts at beat boundaries (wide, two-shot, over-shoulder single, reaction close-up) and occasional gentle push-in on reaction; broadcast headroom; zero handheld jitter, zero sweeping dolly arcs, zero shallow-focus cinema singles.`

## Sheet, Grid & Beat Implications
Base character sheets use the 3-panel Casting Ground block, while Step 3 outfit sheets use a single full-body front frame on the matching neutral gray ground anchored to the 3-panel base, maintaining episode wardrobe continuity unless a beat declares a change. Location 2x2 grids are standing-set masters with fixed furniture and persistent dressing. ActionSheets are generated only when Step 1 marks `ActionSheet Y`; otherwise coverage-led reactions and matched eyelines are directed in Step 5 beat prose.

## Never list
Never: cinematic gloom, film grain, handheld/phone look, set redressing or
furniture drift, undeclared angles, exposure/colour drift, wardrobe change
without a beat, baked subtitles, model/resolution change for style.
<!-- /SEGMENT: style-tv-show.md -->
