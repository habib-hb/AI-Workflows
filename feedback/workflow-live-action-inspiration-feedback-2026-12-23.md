# FEEDBACK — Frame House Live Action workflow

## P0 — must apply

### P0-01 — Router: Enforce x1 single-variant pipeline, session map, and reject-to-Step-1 rule
- **ID and short title**: `P0-01` — Router: Enforce x1 single-variant pipeline, session map, and reject-to-Step-1 rule
- **Verdict**: ADOPT
- **Source**: owner decision
- **Target segment**: `<!-- SEGMENT: frame_house_router.md -->`
- **Problem or opportunity in File 1**: The router currently encodes 4-variant terminology and rerun loops in four places: `Step 2 Casting+World Variants (Gate 2) -> Step 3 Chosen-World Sheets`, `1 chat/world variant`, `no rerun loops beyond 4 variants`, and `Missing inventory/selection/hero sheet`. Leaving these unchanged contradicts the binding x1 single-variant and reject-to-Step-1 rules.
- **Exact clause**:
```markdown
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
```
- **Apply instruction**: REPLACE from `## Pipeline` through `Missing inventory/selection/hero sheet, mixed track, dangling reference, attachment failure.` inside `<!-- SEGMENT: frame_house_router.md -->`.
- **Token/complexity effect**: saves — eliminates 3/4 of Step 2 world chats and prevents multi-variant rerun loops at the router level.
- **Gate/verification**: Grep `frame_house_router.md` for `Variants`, `Chosen-World`, `beyond 4`, `chat/world variant`, and `selection` returns zero matches; `x1` and `returns to Step 1` are present.

---

### P0-02 — Step 1: Change character inventory count and Gate 1 forecast from x4 to x1
- **ID and short title**: `P0-02` — Step 1: Change character inventory count and Gate 1 forecast from x4 to x1
- **Verdict**: ADOPT
- **Source**: owner decision
- **Target segment**: `<!-- SEGMENT: frame_house_step1_story_bible_beatsheet.md -->`
- **Problem or opportunity in File 1**: Step 1 currently hardcodes `cast_variants 4` in `## Character Inventory` and `forecast N chars x4 M locs x4` in `## Gate 1`.
- **Exact clause**:
```markdown
4. ## Character Inventory — id|visual_handle|role (exactly one lead)|outfit_states slug:handle|cast_variants 1|scale anchor.
```
and for Gate 1:
```markdown
## Gate 1
5 lines: duration, beats, forecast N chars x1 M locs x1, hero props, WAIT FOR HABIB GATE 1 APPROVAL.
```
- **Apply instruction**:
  1. REPLACE `4. ## Character Inventory — id|visual_handle|role (exactly one lead)|outfit_states slug:handle|cast_variants 4|scale anchor.` with the first exact clause above.
  2. REPLACE `## Gate 1\n5 lines: duration, beats, forecast N chars x4 M locs x4, hero props, WAIT FOR HABIB GATE 1 APPROVAL.` with the second exact clause above.
- **Token/complexity effect**: saves — immediately sets the budget forecast to 1x per character and 1x per location before any image generation begins.
- **Gate/verification**: Grep `frame_house_step1_story_bible_beatsheet.md` for `cast_variants 4` and `x4` returns zero matches; `cast_variants 1` and `N chars x1 M locs x1` are present.

---

### P0-03 — Step 2: Convert character generation, world generation, skeletons, Gate 2 review, rejection loop, and manifest to x1 approve/reject-single
- **ID and short title**: `P0-03` — Step 2: Convert character generation, world generation, skeletons, Gate 2 review, rejection loop, and manifest to x1 approve/reject-single
- **Verdict**: ADOPT
- **Source**: owner decision
- **Target segment**: `<!-- SEGMENT: frame_house_step2_casting_world_variants.md -->`
- **Problem or opportunity in File 1**: Step 2 is built around 4 variants (`A-D sequential`, `archetypes A baseline B sharper C softer D weathered`, `no two share >1 column`, `char-<slug>-var<A-D>`, `loc-<slug>-world<A-D>`, `Present A-D side-by-side`, `WAIT FOR HABIB GATE 2 SELECTION`, `Reject all 4 creative`, `unselected archive/variants/`, and `selection_lock` with `var<X>`/`world<X>`). Every one of these violates the x1 single-variant and reject-to-Step-1 rules. (Note: the segment marker `<!-- SEGMENT: frame_house_step2_casting_world_variants.md -->` is preserved verbatim.)
- **Exact clause**:
```markdown
# Frame House LIVE ACTION — Step 2: Casting + World Single-Pass x1 (Gate 2)
## Input Packet
This file + style + Step1 outputs + SHARED core-fix codes.
## Flow Contract
Starter "FORGE <asset> | LIVE ACTION | attach: <slot1|none>, <slot2|none>" + raw JSON, no fences/ratio/proper names, never exclusions, native 1K, x1, zero brackets. Every JSON no_text_rule verbatim: "NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim."
## Message Map
Characters: 1 chat each, x1 single variant (`var1`). World: 1 brief chat (single world spec, no A-D matrix), then 1 world chat (`world1`), anchor first `slot_1` none, anchor attached to remaining locations. Anchor=highest beat count, tie first exterior, then earliest beat. Multi-beat location uses first-beat light.
## Single-Variant Spec Axes (x1)
Characters: fixed pose/distance/expression/base wardrobe/scale/casting ground (verbatim `Casting Ground` block from style file — neutral photoreal identity capture decoupled from scene-frame optics, height in cm); generate 1x canonical casting plate directly from Step 1 `visual_handle` (zero A-D archetypes, zero alternatives).
World: fixed era/genre/layout/story functions (shared lens/DoF, motivated practical light, lived-in asymmetrical wear, zero HDR/CGI symmetry); pick exactly ONE discrete tier per axis for `world1`: wear `pristine|light-use|heavy-patina|decayed`, palette `warm-muted|warm-saturated|cool-muted|cool-high-contrast`, lighting `soft-diffused|high-key-crisp|chiaroscuro-hard|atmospheric-haze`, craftsmanship `mass-produced|vernacular-handmade|bespoke-ornate|improvised-patched`.
## Skeletons
Character: {"asset":"char-<slug>-var1","style_lock":"<verbatim>","subject":"<handle>","scale_anchor":"<cm and lead height, never head-units>","pose_framing":"full-body front dead-on neutral centered","wardrobe":"<base handle>","background":"<casting ground>","no_text_rule":"NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim.","never":["dynamic pose","angled camera","text","labels","props","extra characters"]}
Location: {"asset":"loc-<slug>-world1","style_lock":"<verbatim>","reference_slots":{"slot_1":"<none anchor|loc-<anchor>-world1.png>"},"subject":"<location handle>","world_spec":"<single tier spec>","coherence_rule":"shared lens/DoF, motivated practical light, lived-in asymmetrical wear, zero HDR/CGI symmetry","vantage":"hero establishing wide eye-level","light_air":"<cs-slot+time>","no_text_rule":"NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim.","never":["characters","text","watermarks","grid"]}
## Gate 2, Rejection, Manifest
Present each character (`var1`) and the single world (`world1`) individually for approve/reject. Criteria: unretouched photoreal/skin authenticity and casting likeness, style fidelity, emotional fit, world cohesion. WAIT FOR HABIB GATE 2 APPROVAL.
- Technical defect only: one x1 core-fix pass (never a new creative variant).
- Creative reject (any character or world): STOP immediately, archive rejected asset to `archive/rejected/`, and return to Step 1 to revise the handle or world brief. Never generate a second variant, shortlist, comparison set, or fallback set.
Consolidation chat (only after all x1 assets are APPROVED): copy approved characters to `character/char-<slug>-var1.png` and approved world sources to `archive/approved-world-sources/loc-<slug>-world1.png` (zero `archive/variants/` spare pool). Manifest exact: {"track":"LIVE ACTION","project_slug":"<slug>","style_file":"<file>","style_lock":"<verbatim>","style_lock_sha256":"<code-computed|PENDING_TOOL_HASH>","camera_rig_lock":"<verbatim>","approval_lock":{"variant_count":1,"gate2_status":"APPROVED","approved_characters":{"char-<slug>":"character/char-<slug>-var1.png"},"approved_world":"world1","approved_locations_source":{"loc-<slug>":"archive/approved-world-sources/loc-<slug>-world1.png"}},"prop_inventory":[{"id":"prop-<slug>","class":"hero|non-hero"}],"assets":{"characters":["character/char-<slug>-var1.png"],"locations":[],"furniture":[],"props":[],"plans":[]},"beats":[],"hero_prop_coverage_pass":false}
```
- **Apply instruction**: REPLACE the entire body of `<!-- SEGMENT: frame_house_step2_casting_world_variants.md -->` (from `# Frame House LIVE ACTION — Step 2:` through the closing `}` of the Manifest JSON), preserving the opening and closing SEGMENT markers verbatim.
- **Token/complexity effect**: saves — cuts Step 2 image generation and chat volume by ~75% (from 4x to 1x per character and per location) and removes all A-D matrix comparison overhead.
- **Gate/verification**: Grep `frame_house_step2_casting_world_variants.md` for `A-D`, `var<X>`, `world<X>`, `side-by-side`, `SELECTION`, `all 4`, `archive/variants`, and `selection_lock` returns zero matches; `var1`, `world1`, `variant_count":1`, `gate2_status":"APPROVED"`, and `return to Step 1` are present.

---

### P0-04 — Step 3: Update approved-world title, input packet, and slot_1 references from `var<X>`/`world<X>`/`selected` to `var1`/`world1`/`approved`
- **ID and short title**: `P0-04` — Step 3: Update approved-world title, input packet, and slot_1 references from `var<X>`/`world<X>`/`selected` to `var1`/`world1`/`approved`
- **Verdict**: ADOPT
- **Source**: owner decision
- **Target segment**: `<!-- SEGMENT: frame_house_step3_chosen_world_sheets.md -->`
- **Problem or opportunity in File 1**: Step 3 references `Chosen-World Sheets`, `selected sheets`, `archive/selected-world-sources/loc-<slug>-world<X>.png`, `character/char-<lead>-var<X>.png`, and `character/char-<slug>-var<X>.png`. These paths would dangle against the updated x1 Step 2 manifest and preserve multi-variant selection language. (Segment marker `<!-- SEGMENT: frame_house_step3_chosen_world_sheets.md -->` is preserved verbatim.)
- **Exact clause**:
```markdown
# Frame House LIVE ACTION — Step 3: Approved-World Sheets
## Input Packet
This file + style + SHARED codes + manifest + Step1 beat/inventories + approved x1 sheets. One chat/group + consolidation.
```
And in `## Skeletons`:
- Location grid `slot_1`: `"slot_1":"archive/approved-world-sources/loc-<slug>-world1.png"`
- Prop grid `slot_1`: `"slot_1":"character/char-<lead>-var1.png"`
- Outfit `slot_1`: `"slot_1":"character/char-<slug>-var1.png"`
- **Apply instruction**:
  1. REPLACE `# Frame House LIVE ACTION — Step 3: Chosen-World Sheets\n## Input Packet\nThis file + style + SHARED codes + manifest + Step1 beat/inventories + selected sheets. One chat/group + consolidation.` with the header/Input Packet block above.
  2. REPLACE `archive/selected-world-sources/loc-<slug>-world<X>.png` with `archive/approved-world-sources/loc-<slug>-world1.png`.
  3. REPLACE `character/char-<lead>-var<X>.png` with `character/char-<lead>-var1.png`.
  4. REPLACE `character/char-<slug>-var<X>.png` with `character/char-<slug>-var1.png`.
- **Token/complexity effect**: neutral — 1:1 path and label alignment; prevents broken `slot_1` references.
- **Gate/verification**: Grep `frame_house_step3_chosen_world_sheets.md` for `Chosen-World`, `selected`, `var<X>`, and `world<X>` returns zero matches; `var1`, `world1`, and `approved-world-sources` are present.

---

### P0-05 — Step 4: Enforce x1 manifest schema, `approval_lock`, and zero-multi-variant check in Mechanical Gate
- **ID and short title**: `P0-05` — Step 4: Enforce x1 manifest schema, `approval_lock`, and zero-multi-variant check in Mechanical Gate
- **Verdict**: ADOPT
- **Source**: owner decision
- **Target segment**: `<!-- SEGMENT: frame_house_step4_prompt_pack.md -->`
- **Problem or opportunity in File 1**: Step 4 Mechanical Gate item 3 checks `selected_characters` and exempts `selected_locations_source`, which breaks when Step 2 switches to `approval_lock` (`approved_characters` / `approved_locations_source`), and it does not verify `variant_count == 1` or reject leftover `-var[A-D]`/`-world[A-D]` filenames.
- **Exact clause**:
```markdown
## Mechanical Gate
1 zero `archive/` in zip. 2 every hero prop 4 crops, coverage true. 3 every `assets`/`beats`/`approval_lock.approved_characters`/`beat-sheet` path exists in zip, exempt `style_file`, `approval_lock.approved_locations_source`, non-hero tags. 4 `style-lock` byte+hash match and `camera_rig_lock.txt` byte match: if input `manifest.style_lock_sha256` is `"PENDING_TOOL_HASH"`, Step 4 deterministic script MUST compute `sha256(UTF-8 bytes of manifest.style_lock)`, write it to `manifest.json` and verify byte-equality with `style-lock.txt`; stop if a pre-existing non-placeholder hash mismatches or if `"PENDING_TOOL_HASH"` remains in the output zip. 5 track `LIVE ACTION`. 6 x1 enforcement: `manifest.approval_lock.variant_count == 1`, `manifest.approval_lock.gate2_status == "APPROVED"`, and zero filenames matching `-var[A-D]` or `-world[A-D]` exist in manifest or zip.
```
- **Apply instruction**: REPLACE the entire `## Mechanical Gate` section in `<!-- SEGMENT: frame_house_step4_prompt_pack.md -->` with the exact clause above.
- **Token/complexity effect**: neutral — deterministic script check only, zero LLM token cost, prevents invalid multi-variant packs from reaching Step 5.
- **Gate/verification**: Grep `frame_house_step4_prompt_pack.md` for `selected_characters` and `selected_locations_source` returns zero matches; `variant_count == 1` and `gate2_status == "APPROVED"` are present.

---

### P0-06 — Step 5: Explicit x1 handoff note (no separate summary/handoff segment exists in File 1)
- **ID and short title**: `P0-06` — Step 5: Explicit x1 handoff note (no separate summary/handoff segment exists in File 1)
- **Verdict**: ADOPT
- **Source**: owner decision
- **Target segment**: `<!-- SEGMENT: frame_house_step5_video_prompt_forge.md -->`
- **Problem or opportunity in File 1**: File 1 has no separate summary/handoff segment; Step 5 is the terminal handoff step. Step 5 does not currently enumerate variants, so it needs a 1-line guard confirming it consumes only the Gate 4 approved x1 prompt pack and never requests variant comparisons or alternate castings.
- **Exact clause**:
```markdown
## Input Packet
This file + SHARED codes + Gate 4 approved x1 prompt pack zip + explicit generator spec platform/max_ref_images/max_duration_sec/aspect_ratio/ref_syntax. Missing field stops, never guess. Never request alternate character/world variants; missing assets emit `STEP3-SIDELOOP` only.
```
- **Apply instruction**: REPLACE the `## Input Packet` section in `<!-- SEGMENT: frame_house_step5_video_prompt_forge.md -->` with the exact clause above.
- **Token/complexity effect**: neutral — adds one concise guard sentence; prevents Step 5 from drifting into multi-variant requests.
- **Gate/verification**: Grep `frame_house_step5_video_prompt_forge.md` for `approved x1 prompt pack` and `Never request alternate` returns matches.

---

### P0-07 — Style Cinematic: Remove leftover plural `variants` language in Purpose/scope
- **ID and short title**: `P0-07` — Style Cinematic: Remove leftover plural `variants` language in Purpose/scope
- **Verdict**: ADOPT
- **Source**: owner decision
- **Target segment**: `<!-- SEGMENT: style-cinematic.md -->`
- **Problem or opportunity in File 1**: `## Purpose / scope` states `Step 2 casting/world variants`, which contradicts the x1 single-variant rule.
- **Exact clause**:
```markdown
Feature-film live-action grammar for the 5-step Frame House LIVE ACTION pipeline (5s beats, Step 2 x1 casting/world single-pass, Step 3 2x2 location/prop grids, Step 5 video prompt forge).
```
- **Apply instruction**: REPLACE `Feature-film live-action grammar for the 5-step Frame House LIVE ACTION pipeline (5s beats, Step 2 casting/world variants, Step 3 2x2 location/prop grids, Step 5 video prompt forge).` in `<!-- SEGMENT: style-cinematic.md -->`.
- **Token/complexity effect**: neutral — 1:1 wording fix.
- **Gate/verification**: Grep `style-cinematic.md` for `variants` returns zero matches.

---

### P0-08 — Style iPhone: Remove leftover plural `variants` language in Purpose/scope
- **ID and short title**: `P0-08` — Style iPhone: Remove leftover plural `variants` language in Purpose/scope
- **Verdict**: ADOPT
- **Source**: owner decision
- **Target segment**: `<!-- SEGMENT: style-iphone.md -->`
- **Problem or opportunity in File 1**: `## Purpose / scope` states `Step 2 casting/world variants`, which contradicts the x1 single-variant rule.
- **Exact clause**:
```markdown
Shot-on-phone live-action grammar for the 5-step Frame House LIVE ACTION pipeline (5s beats, Step 2 x1 casting/world single-pass, Step 3 2x2 location/prop grids, Step 5 video prompt forge).
```
- **Apply instruction**: REPLACE `Shot-on-phone live-action grammar for the 5-step Frame House LIVE ACTION pipeline (5s beats, Step 2 casting/world variants, Step 3 2x2 location/prop grids, Step 5 video prompt forge).` in `<!-- SEGMENT: style-iphone.md -->`.
- **Token/complexity effect**: neutral — 1:1 wording fix.
- **Gate/verification**: Grep `style-iphone.md` for `variants` returns zero matches.

---

### P0-09 — Style Real-Life Ad: Remove leftover plural `variants` language in Purpose/scope
- **ID and short title**: `P0-09` — Style Real-Life Ad: Remove leftover plural `variants` language in Purpose/scope
- **Verdict**: ADOPT
- **Source**: owner decision
- **Target segment**: `<!-- SEGMENT: style-real-life-ad.md -->`
- **Problem or opportunity in File 1**: `## Purpose / scope` states `Step 2 casting/world variants`, which contradicts the x1 single-variant rule.
- **Exact clause**:
```markdown
Commercial live-action grammar inside believable real life for the 5-step Frame House LIVE ACTION pipeline (5s beats, Step 2 x1 casting/world single-pass, Step 3 2x2 location/prop grids, Step 5 video prompt forge, payoff/packshot on final beat).
```
- **Apply instruction**: REPLACE `Commercial live-action grammar inside believable real life for the 5-step Frame House LIVE ACTION pipeline (5s beats, Step 2 casting/world variants, Step 3 2x2 location/prop grids, Step 5 video prompt forge, payoff/packshot on final beat).` in `<!-- SEGMENT: style-real-life-ad.md -->`.
- **Token/complexity effect**: neutral — 1:1 wording fix.
- **Gate/verification**: Grep `style-real-life-ad.md` for `variants` returns zero matches.

---

### P0-10 — Style TV Show: Remove leftover plural `variants` language in Purpose/scope
- **ID and short title**: `P0-10` — Style TV Show: Remove leftover plural `variants` language in Purpose/scope
- **Verdict**: ADOPT
- **Source**: owner decision
- **Target segment**: `<!-- SEGMENT: style-tv-show.md -->`
- **Problem or opportunity in File 1**: `## Purpose / scope` states `Step 2 casting/world variants`, which contradicts the x1 single-variant rule.
- **Exact clause**:
```markdown
Broadcast episodic live-action grammar for the 5-step Frame House LIVE ACTION pipeline (5s beats, Step 2 x1 casting/world single-pass, Step 3 2x2 location/prop grids, Step 5 video prompt forge).
```
- **Apply instruction**: REPLACE `Broadcast episodic live-action grammar for the 5-step Frame House LIVE ACTION pipeline (5s beats, Step 2 casting/world variants, Step 3 2x2 location/prop grids, Step 5 video prompt forge).` in `<!-- SEGMENT: style-tv-show.md -->`.
- **Token/complexity effect**: neutral — 1:1 wording fix.
- **Gate/verification**: Grep `style-tv-show.md` for `variants` returns zero matches.

---

## P1 — should apply

### P1-01 — Step 1: Add `never_drift` anti-drift exclusion to Character Inventory
- **ID and short title**: `P1-01` — Step 1: Add `never_drift` anti-drift exclusion to Character Inventory
- **Verdict**: ADAPT
- **Source**: story-bible-builder
- **Target segment**: `<!-- SEGMENT: frame_house_step1_story_bible_beatsheet.md -->`
- **Problem or opportunity in File 1**: With x1 single-variant casting, there is no A-D safety net if the model drifts on a load-bearing physical trait (e.g., skin tone, hair texture, build). `story-bible-builder` House Principle 4 notes that locks exclude as much as they include. Adding a concise `never_drift` column to Character Inventory feeds directly into Step 2's `never` array.
- **Exact clause**:
```markdown
4. ## Character Inventory — id|visual_handle|role (exactly one lead)|outfit_states slug:handle|cast_variants 1|scale anchor|never_drift (2-4 specific physical drift bans).
```
- **Apply instruction**: REPLACE `4. ## Character Inventory — id|visual_handle|role (exactly one lead)|outfit_states slug:handle|cast_variants 1|scale anchor.` (after applying `P0-02`) in `<!-- SEGMENT: frame_house_step1_story_bible_beatsheet.md -->`.
- **Token/complexity effect**: costs (minimal: ~8 words per character) — justified because preventing identity drift on a 1x casting pass avoids a full Gate 2 reject-to-Step-1 cycle.
- **Gate/verification**: Step 1 Character Inventory table includes a non-empty `never_drift` column for every character.

---

### P1-02 — Step 2: Strip directional key light from Casting Ground rule to prevent lighting bake-in
- **ID and short title**: `P1-02` — Step 2: Strip directional key light from Casting Ground rule to prevent lighting bake-in
- **Verdict**: ADAPT
- **Source**: castkit
- **Target segment**: `<!-- SEGMENT: frame_house_step2_casting_world_variants.md -->`
- **Problem or opportunity in File 1**: File 1's style files currently put `soft motivated key light with natural falloff` in `Casting Ground`. `castkit` demonstrates that directional key light and falloff on a casting plate bake shadows into the face and silhouette, fighting scene lighting in Step 3 outfits and Step 5 video. Adding a flat-illumination, zero-cast-shadow enforcement line in Step 2's Character skeleton protects downstream relighting without bloating the prompt with castkit's 5-paragraph close.
- **Exact clause**:
```markdown
Character: {"asset":"char-<slug>-var1","style_lock":"<verbatim>","subject":"<handle>","scale_anchor":"<cm and lead height, never head-units>","pose_framing":"full-body front dead-on neutral centered","wardrobe":"<base handle>","background":"<casting ground>; flat shadowless frontal illumination, zero cast shadow or light bleed onto gray field","no_text_rule":"NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim.","never":["dynamic pose","angled camera","directional face shadow","cast floor shadow","text","labels","props","extra characters"]}
```
- **Apply instruction**: REPLACE the `Character: {...}` line in `## Skeletons` of `<!-- SEGMENT: frame_house_step2_casting_world_variants.md -->` (after applying `P0-03`).
- **Token/complexity effect**: costs (minimal: ~18 words) — justified because unbaked flat casting plates prevent `ID-DRIFT` and lighting-clash defects across Step 3 and Step 5.
- **Gate/verification**: Grep `frame_house_step2_casting_world_variants.md` for `flat shadowless frontal illumination` and `cast floor shadow` returns matches.

---

### P1-03 — Step 3: Add explicit multi-reference role scoping and physical light-direction flip on Location 2x2 grids
- **ID and short title**: `P1-03` — Step 3: Add explicit multi-reference role scoping and physical light-direction flip on Location 2x2 grids
- **Verdict**: ADAPT
- **Source**: castkit / scenecraft
- **Target segment**: `<!-- SEGMENT: frame_house_step3_chosen_world_sheets.md -->`
- **Problem or opportunity in File 1**: (1) In `Prop grid`, two references are attached (`slot_1` lead character, `slot_2` location wide) without stating what each governs, which `castkit` flags as a cause of model reference-averaging. (2) In `Location grid`, `firewall` says `preserve architecture/materials/palette/lighting; ONLY angle changes`, but does not state that light direction must flip physically on the reverse/3/4 angles (`scenecraft` Plate C), causing models to paste the same screen-side key light onto opposite angles.
- **Exact clause**:
```markdown
Location grid: {"asset":"loc-<slug>-grid","style_lock":"<verbatim>","reference_slots":{"slot_1":"archive/approved-world-sources/loc-<slug>-world1.png"},"subject":"<handle>","light_air":"<cs-slot>","firewall":"preserve architecture/materials/palette/lighting; ONLY angle changes; hold light physically across angles (key camera-right in wide is camera-left in reverse); shared lens/DoF, motivated practical light, lived-in asymmetrical wear, zero HDR/CGI symmetry","grid_layout":"exact 2x2 edge-to-edge zero borders/gutters/labels 50% splits","quadrants":{"TL":"hero wide","TR":"reverse","BL":"left 3/4","BR":"right 3/4"},"no_text_rule":"NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim.","never":["borders","gutters","labels","characters","text"]}
```
and for Prop grid:
```markdown
Prop grid: {"asset":"prop-<slug>-grid","style_lock":"<verbatim>","reference_slots":{"slot_1":"character/char-<lead>-var1.png","slot_2":"<loc wide|none>"},"slot_roles":"slot_1 governs hand/body scale only; slot_2 governs ambient light/palette only","subject":"<handle scale cm and lead height, never head-units wear>","grid_layout":"exact 2x2 zero borders/gutters/labels","quadrants":{"TL":"identity","TR":"detail","BL":"reverse","BR":"scale-in-hand"},"no_text_rule":"NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim.","never":["borders","gutters","labels","text"]}
```
- **Apply instruction**:
  1. REPLACE the `Location grid: {...}` line in `<!-- SEGMENT: frame_house_step3_chosen_world_sheets.md -->` with the first exact clause above.
  2. REPLACE the `Prop grid: {...}` line in `<!-- SEGMENT: frame_house_step3_chosen_world_sheets.md -->` with the second exact clause above.
- **Token/complexity effect**: costs (minimal: ~25 words total) — justified because it prevents `WORLD-INCOHERENT` lighting flips on reverse crops and prevents character/location averaging on prop sheets.
- **Gate/verification**: Grep `frame_house_step3_chosen_world_sheets.md` for `hold light physically` and `slot_roles` returns matches.

---

### P1-04 — Step 5: Add 1-line resolution-aware detail filter to `prompt.txt` rules
- **ID and short title**: `P1-04` — Step 5: Add 1-line resolution-aware detail filter to `prompt.txt` rules
- **Verdict**: ADAPT
- **Source**: scenecraft
- **Target segment**: `<!-- SEGMENT: frame_house_step5_video_prompt_forge.md -->`
- **Problem or opportunity in File 1**: Step 5's `prompt.txt` does not filter micro-details by camera distance or motion. `scenecraft` shows that prompting pores, jewelry, or small text on distant or fast-moving subjects forces AI video models to hallucinate melted detail and wastes prompt tokens.
- **Exact clause**:
```markdown
prompt.txt: style-lock verbatim + camera_rig_lock verbatim, avoid AI gloss, unmotivated crane/drone, plastic skin, teal-orange over-grade, animation/CGI leak, plus all active style Never-list bans; Reference Index; Entry state; timed action actual timestamps/camera/dialogue (resolution filter: describe only details physically resolvable at the shot's distance, motion, and light — omit micro-texture/jewelry/small text on wide or fast-moving subjects); Exit state; Avoid including "NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim.".
```
- **Apply instruction**: REPLACE the `prompt.txt: ...` paragraph in `<!-- SEGMENT: frame_house_step5_video_prompt_forge.md -->` with the exact clause above.
- **Token/complexity effect**: saves — trims wasted micro-detail prose in generated Step 5 prompts and reduces AI artifact retries.
- **Gate/verification**: Grep `frame_house_step5_video_prompt_forge.md` for `resolution filter:` returns a match.

---

## P2 — optional / reject unless a stated trigger occurs

### P2-01 — Style Real-Life Ad: Optional HEX color anchoring for brand-critical packaging
- **ID and short title**: `P2-01` — Style Real-Life Ad: Optional HEX color anchoring for brand-critical packaging
- **Verdict**: INSPIRE-ONLY
- **Source**: scenecraft
- **Target segment**: `<!-- SEGMENT: style-real-life-ad.md -->`
- **Problem or opportunity in File 1**: `style-real-life-ad.md` requires `exact brand palette (zero brand-colour drift)` but relies on color words alone. `scenecraft` notes that pairing a plain color description with a `#HEX` value improves color lock on compatible models (e.g., Seedream). Trigger: apply only when a commercial brief supplies an official brand hex code that drifts under text-only naming.
- **Exact clause**:
```markdown
Hero product/prop 2x2 sheets are the geometry, label, colour, and `cm` truth anchor (when a client brief supplies an exact brand `#HEX`, pair it with a plain colour name on the hero product surface).
```
- **Apply instruction**: REPLACE `Hero product/prop 2x2 sheets are the geometry, label, colour, and \`cm\` truth anchor.` in `<!-- SEGMENT: style-real-life-ad.md -->` (only if triggered).
- **Token/complexity effect**: neutral — 1 parenthetical clause, zero structural overhead.
- **Gate/verification**: Visual inspection of `props/prop-<slug>-01-identity.png` against client hex swatch when triggered.

---

### P2-02 — Reject Castkit 5-station pipeline and headless 3-panel character sheets
- **ID and short title**: `P2-02` — Reject Castkit 5-station pipeline and headless 3-panel character sheets
- **Verdict**: REJECT
- **Source**: castkit
- **Target segment**: `<!-- SEGMENT: frame_house_step3_chosen_world_sheets.md -->`
- **Problem or opportunity in File 1**: `castkit` uses a 5-station workflow (face lock, additions, outfit build, outfit replacement, headless 3-panel/6-panel turnaround sheets) plus invisible-mannequin repair plates. Importing this into File 1 would bloat Step 2/3, duplicate File 1's `char-<slug>-var1` + `outfit` + `ActionSheet` pipeline, and add multi-pass token waste that does not serve 30s live-action video prompt packs.
- **Exact clause**:
```markdown
NO CHANGE — do not import Castkit's 5-station pipeline, headless mannequin cuts, or 3-panel/6-panel turnaround sheets into Step 3.
```
- **Apply instruction**: NONE (explicit rejection).
- **Token/complexity effect**: saves — avoids 3-5x extra character-prep generations per cast member.
- **Gate/verification**: Confirm Step 3 retains only `Location grid`, `Furniture`, `Prop grid`, `Outfit`, and `Action` skeletons.

---

### P2-03 — Reject Scenecraft 5-paragraph prose format and vintage anamorphic default
- **ID and short title**: `P2-03` — Reject Scenecraft 5-paragraph prose format and vintage anamorphic default
- **Verdict**: REJECT
- **Source**: scenecraft
- **Target segment**: `<!-- SEGMENT: frame_house_step2_casting_world_variants.md -->`
- **Problem or opportunity in File 1**: `scenecraft` mandates unlabeled 5-paragraph prose with a hardcoded vintage anamorphic finish. Adopting it would break File 1's raw-JSON `Flow Contract` and override File 1's four distinct style files (`style-cinematic`, `style-iphone`, `style-real-life-ad`, `style-tv-show`).
- **Exact clause**:
```markdown
NO CHANGE — retain File 1's raw JSON Flow Contract and style-file-driven `Capture & Look Lock`.
```
- **Apply instruction**: NONE (explicit rejection).
- **Token/complexity effect**: saves — prevents prose bloat and preserves deterministic JSON parsing.
- **Gate/verification**: Confirm Step 2 and Step 3 skeletons remain strict raw JSON with zero fenced prose blocks.

---

### P2-04 — Reject Story Bible Builder 12-section interview and installable SKILL.md packaging
- **ID and short title**: `P2-04` — Reject Story Bible Builder 12-section interview and installable SKILL.md packaging
- **Verdict**: REJECT
- **Source**: story-bible-builder
- **Target segment**: `<!-- SEGMENT: frame_house_step1_story_bible_beatsheet.md -->`
- **Problem or opportunity in File 1**: `story-bible-builder` is an interview-driven 12-section universe-building tool designed to output a persistent Claude `SKILL.md`. Importing factions, timelines, structural engines, or multi-turn character interviews into Step 1 would bloat a lean 30s/5s-beat production step and weaken step self-containment.
- **Exact clause**:
```markdown
NO CHANGE — retain Step 1's 7-heading lean output skeleton.
```
- **Apply instruction**: NONE (explicit rejection).
- **Token/complexity effect**: saves — keeps Step 1 to a single Neon High chat.
- **Gate/verification**: Confirm Step 1 retains its exact 7 output headings.

---

## Application-level improvements — prompt-pack app build spec

### APP-P0-1 — x1 Variant Lock & Approve/Reject-Single Review Gate
- **Priority**: P0
- **User problem**: If the app UI still allows generating or uploading A-D variants, ranking them, or retrying a rejected character/world in Step 2, users will waste tokens on weak concepts and produce manifests that violate the x1 rule.
- **Exact UI/flow behavior**:
  - In Step 2 review view, render exactly one asset card per character (`char-<slug>-var1.png`) and one world group (`world1` anchor + locations).
  - Hide/remove all A-D tabs, side-by-side comparison grids, star ratings, and "Generate another variant" buttons.
  - Provide exactly three actions per asset/world:
    1. **Approve** (locks asset as `APPROVED`).
    2. **Technical Core-Fix (x1)** (opens a 1-pass defect modal requiring `defect_code`, `one_change`, `protected`; moves defective file to `archive/rejected-fixes/`).
    3. **Reject (Creative -> Return to Step 1)** (opens a confirmation modal: *"Rejecting archives this asset and returns the project to Step 1 to revise the handle/world brief. No alternative variant will be generated."* On confirm, moves asset to `archive/rejected/`, sets project phase to `STEP_1_REVISION`, and unlocks Step 1 editor).
- **Data fields/state changes**:
  - `project.variant_mode`: hardcoded literal `"x1"` (immutable).
  - `manifest.approval_lock`: `{ variant_count: 1, gate2_status: "PENDING" | "APPROVED" | "REJECTED_TO_STEP1", approved_characters: Record<string, string>, approved_world: "world1", approved_locations_source: Record<string, string> }`.
  - `asset.status`: `"DRAFT" | "APPROVED" | "CORE_FIX_USED" | "REJECTED_ARCHIVED"`.
- **Validation and gate rules**:
  - Block Step 3 entry unless `gate2_status === "APPROVED"` and every character/location in Step 1 inventory has exactly 1 `APPROVED` asset (`var1` / `world1`).
  - Block any upload or generation whose filename matches `/-var[A-D]\b/` or `/-world[A-D]\b/`.
  - Allow at most 1 technical core-fix per asset (`CORE_FIX_USED` disables further fix retries).
- **Manifest/export impact**: Writes `approval_lock` instead of `selection_lock`; never creates `archive/variants/`.
- **Acceptance test**:
  1. Upload `char-lead-varA.png` -> rejected with validation error `"x1 mode: only -var1 allowed"`.
  2. Click **Reject (Creative)** on `char-lead-var1.png` -> file moves to `archive/rejected/`, `gate2_status` becomes `"REJECTED_TO_STEP1"`, Step 3 tab is locked, and no "Generate var2" button exists.
  3. Approve all `var1`/`world1` assets -> `gate2_status` becomes `"APPROVED"` and Step 3 unlocks.

---

### APP-P0-2 — Deterministic Gate 4 Mechanical Validator & SHA-256 Lock Engine
- **Priority**: P0
- **User problem**: Manual zip assembly risks leaking `archive/` files, shipping `PENDING_TOOL_HASH`, or missing hero-prop 4-crop coverage.
- **Exact UI/flow behavior**:
  - In Step 4, a single **Build & Verify Prompt Pack** button runs the deterministic validator and displays a 6-item pass/fail checklist before enabling **Download `<project_slug>-prompt-pack.zip`** and **Approve Gate 4**.
- **Data fields/state changes**:
  - `gate4_checks`: `{ no_archive_in_zip: boolean, hero_prop_4crops: boolean, all_paths_exist: boolean, style_lock_sha256_valid: boolean, track_is_live_action: boolean, x1_enforced: boolean }`.
- **Validation and gate rules**:
  - Automatically computes `sha256(UTF-8(manifest.style_lock))` if `style_lock_sha256 === "PENDING_TOOL_HASH"` and writes it to `manifest.json`; fails if a non-placeholder hash mismatches.
  - Fails if any zip entry starts with `archive/` or matches `/-var[A-D]|-world[A-D]/`.
  - Fails if `manifest.approval_lock.variant_count !== 1` or `gate2_status !== "APPROVED"`.
- **Manifest/export impact**: Outputs verified `manifest.json`, `style-lock.txt`, `camera_rig_lock.txt`, `beat-sheet.txt`, `index.html`, and `<project_slug>-prompt-pack.zip`.
- **Acceptance test**:
  1. Attempt build with `style_lock_sha256: "PENDING_TOOL_HASH"` -> app computes hash, updates `manifest.json`, passes check 4.
  2. Attempt build with a hero prop missing `04-scale-hand.png` -> check 2 fails, Download CTA and Gate 4 Approval remain disabled.

---

### APP-P1-1 — Split-Pane Contact Sheet + Beat Review with One-Click Core-Fix / Side-Loop Ticket
- **Priority**: P1
- **User problem**: Reviewing `index.html` contact sheets against 5s beat prose and manually formatting `STEP3-SIDELOOP` or core-fix JSON tickets is slow and error-prone.
- **Exact UI/flow behavior**:
  - Render Step 4 `index.html` in a split-pane view: left pane shows resolved beat prose (`Beat 01`..`NN`), right pane shows thumbnail contact sheets for that beat's bound assets (`location_crops`, `furniture`, `characters`, `action_sheets`, `hero_props`).
  - Clicking any missing or defective thumbnail opens a **Emit Ticket** drawer that pre-fills either a `STEP3-SIDELOOP` JSON (`ticket`, `missing_asset`, `beat_id`, `reason`, `firewall_slot_1`) or a Core-Fix payload (`defect_code` dropdown from `frame_house_reference_core_fix_codes.md`, `one_change`, `protected`).
- **Data fields/state changes**:
  - `tickets[]`: array of structured core-fix or `STEP3-SIDELOOP` JSON objects stored in local project state (never written into the final zip).
- **Validation and gate rules**:
  - `defect_code` must be one of the 16 canonical codes in `frame_house_reference_core_fix_codes.md`.
  - `one_change` and `protected` are required non-empty strings.
- **Manifest/export impact**: Zero impact on zip schema; tickets are copy-to-clipboard / side-loop triggers only.
- **Acceptance test**: Click a broken/missing prop slot on `beat03` -> drawer pre-fills `{"ticket":"STEP3-SIDELOOP","missing_asset":"...","beat_id":"beat03",...}` with valid `firewall_slot_1`.

---

### APP-P2-1 — Optional Brand HEX Swatch Field (Real-Life Ad style only)
- **Priority**: P2
- **User problem**: Commercial ad runs occasionally need to verify packaging color against a client hex code.
- **Exact UI/flow behavior**: When `style_file === "style-real-life-ad.md"`, show an optional `#HEX` input on hero props in Step 1/3 and render a 24px color swatch beside the prop crop in Step 4 review. Hidden for all other styles.
- **Data fields/state changes**: Optional `brand_hex?: string` on `prop_inventory` items.
- **Validation and gate rules**: Regex `/^#[0-9A-Fa-f]{6}$/` if non-empty.
- **Manifest/export impact**: Optional metadata field; ignored by non-ad styles.
- **Acceptance test**: Select `style-cinematic.md` -> HEX input hidden. Select `style-real-life-ad.md` -> enter `#4A0E0E` -> swatch renders beside hero prop in Step 4.

---

### Rejected app ideas from references (bloat)
- **A/B/C/D variant carousel, comparison matrix, or ranking UI** — directly violates the binding x1 single-variant decision and encourages token waste.
- **Interactive 12-section Story Bible interview wizard** (`story-bible-builder`) — builds a different product (long-form universe lore) and bloats Step 1.
- **Multi-model tool-fork selector (Nano Banana / GPT-2 / Soul Cinema)** (`castkit` / `scenecraft`) — breaks File 1's generator-agnostic `Flow Contract` and adds unnecessary branching.
- **Headless mannequin / 6-panel turnaround sheet builder** (`castkit`) — adds multi-step character-prep bloat unnecessary for live-action prompt packs.
- **Installable `.skill` exporter** (`story-bible-builder`) — serves Claude memory packaging, not Frame House's `<project_slug>-prompt-pack.zip` handoff.

---

## Application checklist for Antigravity

### Ordered apply steps
1. **Apply P0-01** to `<!-- SEGMENT: frame_house_router.md -->`.
2. **Apply P0-02** to `<!-- SEGMENT: frame_house_step1_story_bible_beatsheet.md -->`.
3. **Apply P0-03** to `<!-- SEGMENT: frame_house_step2_casting_world_variants.md -->`.
4. **Apply P0-04** to `<!-- SEGMENT: frame_house_step3_chosen_world_sheets.md -->`.
5. **Apply P0-05** to `<!-- SEGMENT: frame_house_step4_prompt_pack.md -->`.
6. **Apply P0-06** to `<!-- SEGMENT: frame_house_step5_video_prompt_forge.md -->`.
7. **Apply P0-07** to `<!-- SEGMENT: style-cinematic.md -->`.
8. **Apply P0-08** to `<!-- SEGMENT: style-iphone.md -->`.
9. **Apply P0-09** to `<!-- SEGMENT: style-real-life-ad.md -->`.
10. **Apply P0-10** to `<!-- SEGMENT: style-tv-show.md -->`.
11. **Apply P1-01** to `<!-- SEGMENT: frame_house_step1_story_bible_beatsheet.md -->`.
12. **Apply P1-02** to `<!-- SEGMENT: frame_house_step2_casting_world_variants.md -->`.
13. **Apply P1-03** to `<!-- SEGMENT: frame_house_step3_chosen_world_sheets.md -->`.
14. **Apply P1-04** to `<!-- SEGMENT: frame_house_step5_video_prompt_forge.md -->`.
15. *(Optional, only if triggered)* **Apply P2-01** to `<!-- SEGMENT: style-real-life-ad.md -->`.

### Verification greps and checks
Run against the amended `workflow-live-action-combined.md`:

1. **Zero surviving 4-variant / A-D / multi-variant selection language (MUST return 0 matches):**
```bash
grep -E -n "var<A-D>|world<A-D>|var<X>|world<X>|cast_variants 4|x4|all 4|beyond 4|A-D|side-by-side|archive/variants|selection_lock|selected_world|selected_characters|selected_locations_source|Chosen-World|casting/world variants|chat/world variant|GATE 2 SELECTION" workflow-live-action-combined.md
```
2. **Positive x1, approve/reject-single, and reject-to-Step-1 consistency checks (MUST return matches in the expected segments):**
```bash
grep -E -n "cast_variants 1|N chars x1 M locs x1|char-<slug>-var1|loc-<slug>-world1|approval_lock|variant_count\":1|gate2_status\":\"APPROVED\"|return to Step 1|approved-world-sources" workflow-live-action-combined.md
```
3. **Segment marker integrity check (MUST return exactly 11 opening and 11 closing markers, unchanged):**
```bash
grep -c "<!-- SEGMENT:" workflow-live-action-combined.md
grep -c "<!-- /SEGMENT:" workflow-live-action-combined.md
```