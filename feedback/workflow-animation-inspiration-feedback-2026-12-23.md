# FEEDBACK — Frame House ANIMATION workflow vs idea-box references

## 0. Verdict
1. **Overall health:** Strong bone structure—the 5-axis style lock, deterministic Step 4 pack, SHA-256 lock verification, and flat-gray discipline already outperform the refs for short-form animation—but File 1 is structurally hard-wired to 4-variant A–D casting/world generation across 11 of 12 segments.
2. **Binding 1x gap:** Multi-variant assumptions leak into Router, Step 1, Step 2, Step 3, Step 4, Core-Fix Codes, and all 5 style files (`-var<A-D>`, `-var<X>`, `-world<A-D>`, `selection_lock`, `cast_variants 4`, `4 variants`, `world matrix`, `archive/variants/`).
3. **Critical ambiguity:** File 1's Gate 2 creative-reject path (`return Step1 revise handle, archive rejected leg`) never defines what stays locked vs. discarded on return to Step 1, and lacks a reject-loop cap.
4. **Biggest win from refs:** Selective micro-adaptations only—Scenecraft's reverse-angle physical light-flip rule + `target` edit locator, Castkit's multi-ref role scoping + orthographic dead-on lock + zero-halo/color-bleed flat-gray clause, and Story-Bible-Builder's drift-ban `never` pairs + compact `motion_voice` acting cue.
5. **Biggest risk:** Importing photoreal capture prose (Scenecraft), multi-station headless turnarounds (Castkit), or long-form series lore (Story-Bible-Builder) would destroy the 5-axis animation lock, break self-contained steps, and triple token burn.
6. **Bloat already in File 1:** Every style file duplicates its entire verbatim `flat_gray_close` paragraph twice (~250 wasted words) and contradicts Step 2/3 by mentioning "front/side/back turnarounds" that the pipeline never builds.
7. **Segment-marker rule:** All 12 `<!-- SEGMENT: ... -->` markers (including `frame_house_step2_casting_world_variants.md` and `frame_house_step3_chosen_world_sheets.md`) MUST keep their exact filenames/order so split-file tooling does not break; only in-segment content changes.
8. **Net size change (P0 + P1 applied):** **~-110 to -140 words (-4% net)**—P0 adds explicit approve/reject + keep/discard + x1 gate enforcement (~+65 words net), while P1 deletes the 5 duplicate `flat_gray_close` blocks and turnaround/model-rule redundancies (~-200 words net).

---

## 1. Binding 1x-variant conversion — exact clauses

> **Load-bearing marker rule:** Do NOT rename `<!-- SEGMENT: frame_house_step2_casting_world_variants.md -->` or `<!-- SEGMENT: frame_house_step3_chosen_world_sheets.md -->`. All edits below are strictly in-segment.

### 1a. Router (`frame_house_router.md`)

1. **Pipeline step labels**
   - **Target:** Replace line under `## Pipeline`:
     `Step 1 Story+Beat Sheet (Gate 1) -> Step 2 Casting+World Variants (Gate 2) -> Step 3 Chosen-World Sheets -> Step 4 Prompt Pack (Gate 4) -> Step 5 Video Prompt Forge.`
   - **Replacement:**
     `Step 1 Story+Beat Sheet (Gate 1) -> Step 2 Casting+World 1x (Gate 2) -> Step 3 Approved-World Sheets -> Step 4 Prompt Pack (Gate 4) -> Step 5 Video Prompt Forge.`

2. **Session routing (remove world-brief matrix chat & variant/selected wording)**
   - **Target:** Replace `- Step 2:` and `- Step 3:` lines under `## File Map & Session Routing`:
     `- Step 2: 1 chat/character, 1 world-brief chat, 1 chat/world variant, 1 Gate 2 consolidation. Packet step+style+Step1 outputs+core-fix codes.`
     `- Step 3: 1 chat/asset group (location grids, furniture, props, outfits, action, plans) + manifest consolidation. Packet step+style+core-fix+manifest+Step1 beat/inventories+selected sheets.`
   - **Replacement:**
     `- Step 2: 1 chat/character (1x), 1 world chat (anchor location first, then remaining locations, 1x each), 1 Gate 2 consolidation. Packet step+style+Step1 outputs+core-fix codes.`
     `- Step 3: 1 chat/asset group (location grids, furniture, props, outfits, action, plans) + manifest consolidation. Packet step+style+core-fix+manifest+Step1 beat/inventories+approved sheets.`

3. **Track Guard x1 + loop-cap rule**
   - **Target:** Replace sentence at end of `## Track Guard`:
     `x1, Habib judges, no rerun loops beyond 4 variants.`
   - **Replacement:**
     `x1 everywhere (1 character, 1 world; zero variant pools/comparisons). Habib approves or rejects; technical defect = max 1 core-fix pass; creative reject discards and returns to Step 1 (hard pause at 3 reject cycles/entity or 5 project-wide).`

4. **Stop condition wording**
   - **Target:** Replace under `## Stop`:
     `Missing inventory/selection/hero sheet, mixed track, dangling reference, attachment failure.`
   - **Replacement:**
     `Missing inventory/Gate 2 approval/hero sheet, mixed track, multi-variant asset or field, dangling reference, attachment failure.`

---

### 1b. Affected Steps

#### Step 1 (`frame_house_step1_story_bible_beatsheet.md`)

1. **Remove `cast_variants 4` column**
   - **Target:** Replace line `4.` under `## Output Skeleton (exact headings)`:
     `4. ## Character Inventory — id|visual_handle|role (exactly one lead)|outfit_states slug:handle|cast_variants 4|scale anchor.`
   - **Replacement:**
     `4. ## Character Inventory — id|visual_handle|role (exactly one lead)|outfit_states slug:handle|scale anchor.`

2. **Fix Gate 1 forecast (`x4` -> `x1`)**
   - **Target:** Replace line under `## Gate 1`:
     `5 lines: duration, beats, forecast N chars x4 M locs x4, hero props, WAIT FOR HABIB GATE 1 APPROVAL.`
   - **Replacement:**
     `5 lines: duration, beats, forecast N chars x1 M locs x1, hero props, WAIT FOR HABIB GATE 1 APPROVAL.`

3. **Add explicit Step 2 Reject -> Step 1 re-entry keep/discard contract**
   - **Ambiguity flag in File 1:** File 1 (`Step 2`) currently states only `return Step1 revise handle, archive rejected leg`, leaving undefined whether `style_lock`, `motion_cadence_lock`, `runtime`, `Beat Sheet`, and already-approved Gate 2 assets survive return to Step 1.
   - **Target:** Insert immediately after the `## Gate 1` line:
   - **Insertion:**
     `## Gate 2 Reject Re-Entry (Delta Mode)`
     `On creative reject from Step 2: KEEP track, project_slug, style_file, style_lock, motion_cadence_lock, runtime, unaffected Beat Sheet rows, and already-approved Step 2 assets; DISCARD only the rejected entity's visual_handle (and dependent non-anchor world plates if the anchor location was rejected). Revise the rejected visual_handle/world rule, re-issue Gate 1 delta summary, and WAIT FOR HABIB GATE 1 APPROVAL before re-entering Step 2.`

#### Step 2 (`frame_house_step2_casting_world_variants.md`)

1. **Title**
   - **Target:** Replace `# Frame House ANIMATION — Step 2: Casting + World Variants (Gate 2)`
   - **Replacement:** `# Frame House ANIMATION — Step 2: Casting + World 1x (Gate 2)`

2. **Message Map (remove A–D sequential & 4-world matrix chat)**
   - **Target:** Replace line under `## Message Map`:
     `Characters 1 chat each, A-D sequential. Worlds: 1 brief chat matrix, then 1 chat/world, anchor first slot1 none, anchor attached remaining locations. Anchor=highest beat count, tie first exterior, then earliest beat. Multi-beat location first-beat light.`
   - **Replacement:**
     `Characters: 1 chat/character, 1x single generation only. World: 1 world chat declaring a single world_spec row at top, then 1x per location—anchor first (slot_1: none), anchor PNG attached as slot_1 for all remaining locations. Anchor=highest beat count, tie first exterior, then earliest beat. Multi-beat location uses first-beat light.`

3. **Variant Axes -> 1x Lock Specs (delete A–D archetypes & matrix non-overlap rule; subordinate `world_spec` palette/lighting to 5-axis `cs-slot`)**
   - **Target:** Replace heading `## Variant Axes` and both following lines:
     `## Variant Axes`
     `Characters fixed pose/distance/expression/base wardrobe/scale/casting ground (exact sub-family flat_gray_close from style file (anime/2D settei shadowless ink+fill; 3D turntable even shader, no PBR upgrade; clay maquette matte plasticine tool-mark tier); head_units lock; readable silhouette); vary face/age/hair mass, archetypes A baseline B sharper C softer D weathered, differ 2+ face/age/hair.`
     `Worlds fixed era/genre/layout/story functions (background line/contrast/detail one tier softer than cast; colour_script slot per beat; no photoreal upgrade); matrix discrete tiers wear pristine|light-use|heavy-patina|decayed, palette warm-muted|warm-saturated|cool-muted|cool-high-contrast, lighting soft-diffused|high-key-crisp|chiaroscuro-hard|atmospheric-haze, craftsmanship mass-produced|vernacular-handmade|bespoke-ornate|improvised-patched; no two share >1 column.`
   - **Replacement:**
     `## 1x Lock Specs`
     `Characters (1x): render the Step 1 visual_handle directly—fixed neutral pose/distance/expression/base wardrobe/scale/casting ground (verbatim flat_gray_close from style file; head_units lock; readable thumbnail silhouette); zero alternate archetypes or A–D sweeps.`
     `World (1x): fixed era/genre/layout/story functions (background line/contrast/detail one tier softer than cast; per-beat colour_script cs-slot overrides world bias; no photoreal upgrade). Lock exactly ONE world_spec tuple: wear (pristine|light-use|heavy-patina|decayed), craftsmanship (mass-produced|vernacular-handmade|bespoke-ornate|improvised-patched), palette_bias (warm-muted|warm-saturated|cool-muted|cool-high-contrast), light_bias (soft-diffused|high-key-crisp|chiaroscuro-hard|atmospheric-haze).`

4. **Character & Location JSON Skeletons (remove `var<A-D>`, `+archetype`, `world<A-D>`, `matrix row`)**
   - **Target:** Replace both lines under `## Skeletons`:
     `Character: {"asset":"char-<slug>-var<A-D>","style_lock":"<verbatim>","subject":"<handle+archetype>","scale_anchor":"<head-units and lead ratios, never cm>","pose_framing":"full-body front dead-on neutral centered","wardrobe":"<base handle>","background":"<verbatim flat_gray_close from style file>","no_text_rule":"NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim.","never":["dynamic pose","angled camera","text","labels","props","extra characters"]}`
     `Location: {"asset":"loc-<slug>-world<A-D>","style_lock":"<verbatim>","reference_slots":{"slot_1":"<none anchor|loc-<anchor>-world<A-D>.png>"},"subject":"<location handle>","world_spec":"<matrix row>","coherence_rule":"background line/contrast/detail one tier softer than cast; colour_script slot per beat; no photoreal upgrade","vantage":"hero establishing wide eye-level","light_air":"<cs-slot+time>","no_text_rule":"NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim.","never":["characters","text","watermarks","grid"]}`
   - **Replacement:**
     `Character: {"asset":"char-<slug>-base","style_lock":"<verbatim>","subject":"<visual_handle>","scale_anchor":"<head-units and lead ratios, never cm>","pose_framing":"full-body front dead-on neutral centered","wardrobe":"<base handle>","background":"<verbatim flat_gray_close from style file>","no_text_rule":"NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim.","never":["dynamic pose","angled camera","text","labels","props","extra characters"]}`
     `Location: {"asset":"loc-<slug>-world","style_lock":"<verbatim>","reference_slots":{"slot_1":"<none anchor|loc-<anchor>-world.png>"},"subject":"<location handle>","world_spec":"<single locked world_spec tuple>","coherence_rule":"background line/contrast/detail one tier softer than cast; colour_script slot per beat; no photoreal upgrade","vantage":"hero establishing wide eye-level","light_air":"<cs-slot+time>","no_text_rule":"NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim.","never":["characters","text","watermarks","grid"]}`

#### Step 3 (`frame_house_step3_chosen_world_sheets.md`)

1. **Title & Input Packet**
   - **Target:** Replace `# Frame House ANIMATION — Step 3: Chosen-World Sheets` and `This file + style + SHARED codes + manifest + Step1 beat/inventories + selected sheets. One chat/group + consolidation.`
   - **Replacement:**
     `# Frame House ANIMATION — Step 3: Approved-World Sheets`
     `This file + style + SHARED codes + manifest + Step1 beat/inventories + approved Gate 2 sheets. One chat/group + consolidation.`

2. **Skeleton reference paths (`var<X>` -> `base`, `selected-world-sources/loc-<slug>-world<X>` -> `approved-world-sources/loc-<slug>-world`)**
   - **Target (Location grid):** `"slot_1":"archive/selected-world-sources/loc-<slug>-world<X>.png"`
   - **Replacement:** `"slot_1":"archive/approved-world-sources/loc-<slug>-world.png"`
   - **Target (Prop grid):** `"slot_1":"character/char-<lead>-var<X>.png"`
   - **Replacement:** `"slot_1":"character/char-<lead>-base.png"`
   - **Target (Outfit):** `"slot_1":"character/char-<slug>-var<X>.png"`
   - **Replacement:** `"slot_1":"character/char-<slug>-base.png"`

#### Step 4 (`frame_house_step4_prompt_pack.md`) — see 1c & 1d below.
#### Step 5 (`frame_house_step5_video_prompt_forge.md`) — no multi-variant paths or fields found in File 1.

---

### 1c. Manifest / State / Output Schema (`frame_house_step2_casting_world_variants.md` & `frame_house_step4_prompt_pack.md`)

1. **Consolidation & Manifest schema (`frame_house_step2_casting_world_variants.md`)**
   - **Target:** Replace line starting `Consolidation chat:` under `## Gate 2, Rejection, Manifest`:
     `Consolidation chat: copy selected char to character/char-<slug>-var<X>.png, unselected archive/variants/, selected worlds archive/selected-world-sources/. Manifest exact: {"track":"ANIMATION","project_slug":"<slug>","style_file":"<file>","style_lock":"<verbatim>","style_lock_sha256":"<code-computed|PENDING_TOOL_HASH>","motion_cadence_lock":"<verbatim>","selection_lock":{"selected_characters":{"char-<slug>":"character/char-<slug>-var<X>.png"},"selected_world":"world<X>","selected_locations_source":{"loc-<slug>":"archive/selected-world-sources/loc-<slug>-world<X>.png"}},"prop_inventory":[{"id":"prop-<slug>","class":"hero|non-hero"}],"assets":{"characters":["character/char-<slug>-var<X>.png"],"locations":[],"furniture":[],"props":[],"plans":[]},"beats":[],"hero_prop_coverage_pass":false}`
   - **Replacement:**
     `Consolidation chat: copy approved character to character/char-<slug>-base.png and approved world plates to archive/approved-world-sources/loc-<slug>-world.png (zero archive/variants/ folder; creative rejects live only in archive/rejected-gate2/). Manifest exact: {"track":"ANIMATION","project_slug":"<slug>","style_file":"<file>","style_lock":"<verbatim>","style_lock_sha256":"<code-computed|PENDING_TOOL_HASH>","motion_cadence_lock":"<verbatim>","approval_lock":{"approved_characters":{"char-<slug>":"character/char-<slug>-base.png"},"world_spec":"<single locked world_spec tuple>","approved_locations_source":{"loc-<slug>":"archive/approved-world-sources/loc-<slug>-world.png"}},"gate2_reject_cycles":0,"prop_inventory":[{"id":"prop-<slug>","class":"hero|non-hero"}],"assets":{"characters":["character/char-<slug>-base.png"],"locations":[],"furniture":[],"props":[],"plans":[]},"beats":[],"hero_prop_coverage_pass":false}`

2. **Schema delta summary (arrays/variants -> scalars/1x):**
   - `selection_lock` -> `approval_lock`
   - `selected_characters` -> `approved_characters` (scalar 1:1 path `character/char-<slug>-base.png`, never array)
   - `selected_world: "world<X>"` -> `world_spec: "<single locked world_spec tuple>"` (scalar string; removes variant ID)
   - `selected_locations_source` -> `approved_locations_source` (`archive/approved-world-sources/loc-<slug>-world.png`)
   - `assets.characters[]` -> contains exactly one `character/char-<slug>-base.png` per character (plus Step 3 outfits/actions)
   - Deleted directory: `archive/variants/` (replaced by `archive/rejected-gate2/` for discarded rejects only)
   - Added scalar: `gate2_reject_cycles` (integer, starts `0`)

---

### 1d. Gates / QA / Validation (`frame_house_step2_casting_world_variants.md`, `frame_house_step4_prompt_pack.md`, `frame_house_reference_core_fix_codes.md`)

1. **Exact Gate 2 Approve/Reject Interaction Clause (`frame_house_step2_casting_world_variants.md`)**
   - **Target:** Replace line under `## Gate 2, Rejection, Manifest`:
     `Present A-D side-by-side, worlds grouped. Criteria silhouette readability thumbnail, style fidelity, emotional fit, world cohesion. WAIT FOR HABIB GATE 2 SELECTION. Technical defect: one x1 core-fix. Reject all 4 creative: stop, return Step1 revise handle, archive rejected leg.`
   - **Replacement:**
     `Present ONLY the single 1x generated image (character base or world location plate) beside its Step 1 visual_handle. Review criteria: silhouette readability at thumbnail scale, 5-axis style fidelity, emotional fit, world cohesion. WAIT FOR HABIB GATE 2 APPROVE/REJECT—never generate alternatives or offer a pick list.`
     `- Approve action: Habib replies "APPROVE <asset-id>" -> asset locks into canonical path and manifest approval_lock.`
     `- Technical defect (only if concept fits but render breaks a SHARED core-fix code): Habib replies "CORE-FIX <asset-id> | <code> | <target> | <one_change> | <protected>" -> max 1 x1 fix pass; defective image moves to archive/rejected-fixes/.`
     `- Reject action (creative failure or failed core-fix): Habib replies "REJECT <asset-id> — <reason>" -> move image to archive/rejected-gate2/<asset-id>-r<N>.png, discard this Step 2 thread with NO salvage or pick-alternative path, increment gate2_reject_cycles, and RETURN TO STEP 1 (Delta Mode). Keep locked style_file/style_lock/motion_cadence_lock/runtime/unaffected beats/already-approved Step 2 assets; discard only the rejected entity's visual_handle (and all non-anchor world plates if the anchor location was rejected).`
     `- Loop-exit safeguard: if an entity hits 3 creative rejects (or 5 project-wide), STOP with HARD PAUSE—do not loop back to Step 1 automatically; re-scope the Story Brief or Style File with Habib first.`

2. **Mechanical Gate 4 update + x1 invariant check (`frame_house_step4_prompt_pack.md`)**
   - **Target:** Replace `3 every assets/beats/selected_characters/beat-sheet path exists in zip, exempt style_file, selected_locations_source, non-hero tags.` and append Check 6 under `## Mechanical Gate`:
   - **Replacement:**
     `3 every assets/beats/approved_characters/beat-sheet path exists in zip, exempt style_file, approved_locations_source, non-hero tags. 4 style-lock byte+hash match, motion_cadence_lock.txt byte match, PENDING_TOOL_HASH stops. 5 track ANIMATION. 6 x1 check: zero -var[A-D]/-world[A-D] filenames or selection_lock keys; exactly 1 character/char-<slug>-base.png per character and 1 approved_locations_source per location.`

3. **Core-Fix Codes residual variant terms (`frame_house_reference_core_fix_codes.md`)**
   - **Target:** Replace `VAR-BASE-MISSING (variant/outfit missing base reference).`
   - **Replacement:** `BASE-REF-MISSING (outfit/action/sheet missing approved base reference).`
   - **Target:** Replace `WORLD-INCOHERENT (location breaks world matrix).`
   - **Replacement:** `WORLD-INCOHERENT (location breaks locked world_spec or anchor coherence).`
   - **Target:** Append to end of `## Routing`:
   - **Insertion:** ` Core-fix handles technical render defects only (max 1 pass); creative rejection is NOT a core-fix and returns to Step 1.`

---

### 1e. Styles / Style Rules / Examples (`style-2d.md`, `style-3d.md`, `style-anime.md`, `style-clay-stop-motion.md`, `style-other-animation.md`)

1. **Pipeline Term Mapping (ALL 5 style segments — identical anchor & replacement)**
   - **Segments:** `style-2d.md`, `style-3d.md`, `style-anime.md`, `style-clay-stop-motion.md`, `style-other-animation.md`
   - **Target:** Replace blockquote under `## Purpose / scope`:
     `> **Pipeline Term Mapping:** In this workflow, "sheets/turnaround" = Step 2 casting variants & Step 3 outfit/action/prop sheets; "plates" = Step 2 world variants & Step 3 2x2 location grids; "frames/keyframes" = Step 5 generated video segments. Image generation follows the Router Flow Contract (native 1K, 1024px long edge, no upscaling).`
   - **Replacement:**
     `> **Pipeline Term Mapping:** In this workflow, "sheets" = Step 2 1x casting base & Step 3 outfit/action/prop sheets; "plates" = Step 2 1x world plates & Step 3 2x2 location grids; "frames/keyframes" = Step 5 generated video segments. Image generation follows the Router Flow Contract (native 1K, 1024px long edge, x1, no upscaling).`

2. **`style-2d.md` sub-style terminology hygiene (P1 — prevents false positives on `variant`)**
   - **Segment:** `style-2d.md`
   - **Target:** Replace all 11 remaining body occurrences of `variant` (meaning `vector|painterly|hand-drawn`) with `sub-style` (`Lock one sub-style per run`, `in any sub-style`, `edge type per sub-style`, `camera move rules per sub-style`, `in the locked sub-style only`, `Locked 2D sub-style held exactly across all panels`, `environment in same sub-style and tier`, `secondary motion per sub-style`, `locked sub-style: vector|painterly|hand-drawn`, `locked sub-style secondary motion`).

---

### 1f. Residual-Risk Sweep (Post-Edit Grep Checklist for Antigravity)

Run case-insensitive regex grep against `workflow-animation-combined.md` after applying edits:

| # | Pattern (case-insensitive) | Expected post-P0 count | Expected post-P1 count | Allowed matches ONLY (any other match = FAIL) |
|---|---|---|---|---|
| 1 | `variant` | 13 | **2** | Post-P0: 2 lines of `<!-- SEGMENT: frame_house_step2_casting_world_variants.md -->` + 11 `style-2d.md` sub-style uses. Post-P1: ONLY the 2 Step 2 segment open/close comment lines. |
| 2 | `var<\|-var\|var-` | **0** | **0** | Zero matches anywhere. |
| 3 | `world<\|world\[A-D\]\|worldA\|worldB` | **0** | **0** | Zero matches anywhere. |
| 4 | `A-D\|side-by-side\|archetype\|all 4\|x4\|cast_variants` | **0** | **0** | Zero matches anywhere. |
| 5 | `4 variants\|beyond 4` | **0** | **0** | Zero matches anywhere. |
| 6 | `matrix` | **0** | **0** | Zero matches anywhere. |
| 7 | `select\|unselected\|selection` | 5 | **5** | ONLY `select one per beat in Step 1 Beat Sheet` inside `cs_slot_tokens` across the 5 style files. Zero in Router/Steps 1–5/Core-Fix. |
| 8 | `chosen` | **2** | **2** | ONLY the 2 Step 3 segment open/close comment lines (`frame_house_step3_chosen_world_sheets.md`). |
| 9 | `option\|choose\|rank\|compare\|shortlist\|pick-from` | **0** | **0** | Zero matches anywhere. |
| 10 | `pick one` | **1** | **1** | ONLY `Shader tiers — pick one, name it in the lock:` in `style-3d.md` (style-lock parameter, not asset variant). |
| 11 | `turnaround` | 10 | **0** | Post-P1: zero matches (replaced by Step 2 single dead-on base / Step 3 2-panel action terminology). |
| 12 | `archive/variants\|selected-world-sources` | **0** | **0** | Zero matches anywhere. |

---

## 2. Reference assessment — inspire / adopt / adapt / reject

### Ref A: `castkit-v1` (`idea-box/castkit-v1/SKILL.md`)

| Ref Idea | Verdict | Target Segment | Why it helps/harms casting, world, or prompt-pack | Bloat Cost | Exact Clause (ADOPT/ADAPT only) |
|---|---|---|---|---|---|
| Multi-reference role scoping ("state what each attached image governs") | **ADAPT** | `frame_house_router.md` & `frame_house_step3_chosen_world_sheets.md` | Prevents model averaging when both `slot_1` and `slot_2` are attached (e.g., Prop Grid attaching lead character + location wide). | Small (1 line each; prevents `ID-DRIFT` / `STYLE-TIER-BREAK`). | **Router** (after `attachment failure stops.` in `## Flow Contract`): ` When slot_1 and slot_2 are both attached, state explicitly in subject/firewall what each slot governs.`<br>**Step 3** (inside Prop grid `subject` value): `"subject":"<handle; slot_1 governs lead hand/scale in head-units and lead ratios (never cm), slot_2 governs world wear/palette>"` |
| Dead-on orthographic orientation lock ("shoulders/hips square, feet parallel, even weight, no 3/4 turn") | **ADAPT** | `frame_house_step2_casting_world_variants.md` & `frame_house_step3_chosen_world_sheets.md` | Casting & outfit bases frequently drift into angled/hip-cocked poses that break silhouette measurement and Step 3 outfit consistency. | Small (+10 words each; prevents `PANEL-STATE` & proportion drift). | **Step 2** (Character `pose_framing`): `"pose_framing":"full-body front dead-on neutral centered, shoulders and hips square, feet parallel, even weight, no 3/4 turn"`<br>**Step 3** (Outfit `pose_framing`): `"pose_framing":"full-body front dead-on neutral, shoulders/hips square, feet parallel, even weight, no 3/4 turn"` |
| Zero halo / zero color bleed / true designed color against 18% gray | **ADAPT** | All 5 style files (`style-2d.md`, `style-3d.md`, `style-anime.md`, `style-clay-stop-motion.md`, `style-other-animation.md`) | File 1's `flat_gray_close` bans shadows/gradients but omits halo/color-spill and gray cooling, causing tone drift between Step 2 base and Step 3 outfits. | **Net negative** (+10w/file offset by deleting ~50w duplicate `flat_gray_close` per file). | Append before closing quote of `flat_gray_close` under `## Verbatim Locks` in all 5 style files: `, zero halo or color bleed onto field, true designed colors unaffected by gray.` |
| Facial expressions written as geometry/muscles, never emotion labels | **ADAPT** | `frame_house_step3_chosen_world_sheets.md` | Style files already enforce this, but Step 3 pasted alone only says `<exact expression>`, risking emotion text or generic faces. | Small (+6 words; preserves self-contained Step 3). | **Step 3** (Action skeleton `panels.right`): `"right":"<facial geometry: brow/eye/mouth shape, no emotion labels>"` |
| Anchor permanent identity markers to fixed anatomical landmarks | **ADAPT** | `frame_house_step1_story_bible_beatsheet.md` | Prevents scars/marks drifting across Step 3 outfits and Step 5 segments without expanding the 12–25w visual handle cap. | Small (+6 words in `## Laws`). | **Step 1** (append to `Visual handle 12-25 words, no proper names.` in `## Laws`): ` Anchor permanent marks to anatomical landmarks.` |
| Verbatim garment/in-world text | **INSPIRE** | None (already in File 1) | File 1's `no_text_rule` already mandates verbatim scripting for physical in-world text; importing Castkit's block adds pure bloat. | Zero. | — |
| Pre-prompt check chat pause | **REJECT** | None — reject | Wastes turns/tokens and breaks Router's standalone JSON Flow Contract; Gates 1/2/4 already provide approval checkpoints. | — | — |
| Photoreal fork, GPT-2 fidelity block, doll-coded photoreal | **REJECT** | None — reject | Violates Router Track Guard (ANIMATION only; LIVE ACTION/photoreal stops). | — | — |
| Soul Cinema face variations | **REJECT** | None — reject | Violates Binding Owner Decisions 1 & 4 (zero variant pools). | — | — |
| 5-station pipeline (chest-up face lock, additions, 3-panel headless ghost-mannequin sheet, invisible mannequin) | **REJECT** | None — reject | Wrong pipeline topology and heavy token bloat; doubles image calls and breaks Step 3/5 single-base asset paths. | — | — |
| Fenced code blocks & "no negative prompt blocks" | **REJECT** | None — reject | Directly contradicts Router Flow Contract (`raw valid JSON, no fences`, `exclusions in never`). | — | — |
| 3 generic animated style locks | **REJECT** | None — reject | Duplicates and weakens File 1's strict 5-axis style lock and 5 dedicated style files. | — | — |

### Ref B: `scenecraft-v1` (`idea-box/scenecraft-v1/SKILL.md`)

| Ref Idea | Verdict | Target Segment | Why it helps/harms casting, world, or prompt-pack | Bloat Cost | Exact Clause (ADOPT/ADAPT only) |
|---|---|---|---|---|---|
| Coverage physical light-flip law (source camera-right on wide is camera-left on reverse) | **ADAPT** | `frame_house_step3_chosen_world_sheets.md` | Step 3's 2x2 location grid never tells the model to flip screen-side lighting across reverse/3-4 quadrants, causing spatial discontinuity in Step 5 cuts. | Small (+11 words; prevents lighting seams in Step 5). | **Step 3** (Location grid `firewall`, replace `ONLY angle changes;` with): `ONLY camera angle changes; light source stays fixed in world space (flipping screen-side on reverse/3-4 angles);` |
| Resolution-aware detail filter ("omit detail unreadable at wide establishing distance") | **ADAPT** | `frame_house_step2_casting_world_variants.md` | Prevents cluttered micro-detail in establishing plates that triggers `BG-COMPETE` against cast silhouettes. | Small (+8 words; prevents `BG-COMPETE`). | **Step 2** (Location `coherence_rule`, append before closing quote): `; omit micro-detail unreadable at wide establishing distance` |
| Plate D explicit `target` locator alongside `one_change` and `protected` | **ADAPT** | `frame_house_reference_core_fix_codes.md` | File 1 already uses `one_change/protected`; adding explicit `target` stops whole-frame drift on 1x core-fix passes. | Tiny (+2 words). | **Core-Fix Codes** (`## Routing`, replace `defect_code/one_change/protected` with `defect_code/target/one_change/protected` and `code+target+one change+protected` already matches!). |
| Light by direction/quality/temp, never fixture names | **INSPIRE** | None | File 1 Step 1 (`cs-slot` + `time+light direction`) and style files already enforce graphic/designed lighting without studio fixtures. | Zero. | — |
| Seedream HEX color anchors | **REJECT** | None — reject | Duplicates/fights `cs-slot` palette tokens and 5-axis `colour_script`; model-specific bloat. | — | — |
| 5-paragraph cinematographer prose, vintage anamorphic finish, bokeh/grain/lifted-blacks/fogless-density doctrine, Registers table | **REJECT** | None — reject | Directly contradicts Track Guard (ANIMATION), Flow Contract (raw JSON), and all 5 style files (explicitly ban optical bokeh, lens blur, photoreal capture). | — | — |
| Silent 6-bucket / X-Y thirds grid | **REJECT** | None — reject | Token bloat; Step 1/5 camera directives already govern framing. | — | — |
| Scenecraft Overlay Line | **REJECT** | None — reject | Redundant; File 1's verbatim `no_text_rule` is tighter and preserves scripted physical in-world text. | — | — |

### Ref C: `story-bible-builder` (`idea-box/story-bible-builder/SKILL.md`)

| Ref Idea | Verdict | Target Segment | Why it helps/harms casting, world, or prompt-pack | Bloat Cost | Exact Clause (ADOPT/ADAPT only) |
|---|---|---|---|---|---|
| Trait-specific drift bans ("locks exclude as much as they include") | **ADAPT** | `frame_house_step2_casting_world_variants.md` | Generic `never` lists stop framing errors but don't stop recurring model drift on specific character traits (e.g., wrong skin/hair/proportion drift). | Tiny (+4 words in skeleton; prevents `ID-DRIFT`). | **Step 2** (Character `never` array, append inside array): `,"<1-2 trait-specific drift bans>"` |
| Copy-paste-ready Character Movement/Stillness/Voice micro-cue for video prompt director | **ADAPT** | `frame_house_step1_story_bible_beatsheet.md` & `frame_house_step5_video_prompt_forge.md` | Reference stills carry look, not acting rhythm or voice; a 5–10w cue per character prevents `SEAM-DRIFT` across Step 5 segments while staying subordinate to 5-axis `motion_cadence_lock`. | Small (+10w Step 1, +6w Step 5; improves Step 5 continuity). | **Step 1** (append to `4. ## Character Inventory` line): `|motion_voice 5-10w acting/stillness/voice cue (within locked cadence)`<br>**Step 5** (in `prompt.txt:` line after `Entry state;`): ` character motion_voice cues (subordinate to motion_cadence_lock);` |
| Anti-invention discipline ("never invent") | **INSPIRE** | None | Good principle, already enforced by File 1 Stop rules. **REJECT** `[TBD]` bracket syntax—directly violates Flow Contract `zero [brackets]`. | Zero. | — |
| 12-section canon bible (thesis, timeline, factions, structural engines, backstory, psychology, ensemble dynamics, Suno music) | **REJECT** | None — reject | Wrong purpose / massive scope creep; Animation workflow targets 30s beat-driven prompt packs, not long-form series lore. | — | — |
| 7-step conversational interview ("one character at a time, never batch") | **REJECT** | None — reject | Breaks Step 1's single-chat Neon High packet and multiplies token burn. | — | — |
| Installable Claude `SKILL.md` output & YAML frontmatter | **REJECT** | None — reject | Wrong artifact contract; Step 4's deterministic zip + `manifest.json` is the canonical portable pack. | — | — |
| Aesthetic Era Differentiation block | **REJECT** | None — reject | Duplicates and risks contradicting the 5-axis `style_lock` + per-beat `cs-slot` colour script. | — | — |

---

## 3. Ranked findings P0 / P1 / P2

> Cross-referenced to Sections 1 & 2 where full clauses live; unique File 1 cuts/fixes include their full literal clauses here.

### P0 — Must Fix (Correctness, Binding 1x, 5-Axis Lock, Self-Containedness)

- **P0-1 | `frame_house_router.md`** — Multi-variant pipeline labels, world-brief matrix chat, `beyond 4 variants` loop rule, and `selection` stop language violate Owner Decisions 1–4. Evidence: `Step 2 Casting+World Variants`, `1 world-brief chat, 1 chat/world variant`, `no rerun loops beyond 4 variants.` -> **Apply Section 1a clauses 1–4.** Effect: Router enforces 1x everywhere and adds reject-loop cap.
- **P0-2 | `frame_house_step1_story_bible_beatsheet.md`** — Requests 4 variants per character/location and lacks Step 2 creative-reject re-entry contract (ambiguous keep vs. discard). Evidence: `cast_variants 4`, `forecast N chars x4 M locs x4`. -> **Apply Section 1b (Step 1) clauses 1–3.** Effect: Eliminates 4x forecast/inventory and defines exact delta re-entry.
- **P0-3 | `frame_house_step2_casting_world_variants.md`** — Entire casting/world step is built around A–D variants, 4-world matrix, side-by-side selection, `archive/variants/`, and `selection_lock` manifest keys; `world_spec` palette/lighting also lacks explicit subordination to 5-axis `cs-slot`. Evidence: `A-D sequential`, `archetypes A baseline B sharper C softer D weathered`, `no two share >1 column`, `char-<slug>-var<A-D>`, `loc-<slug>-world<A-D>`, `Present A-D side-by-side`, `selection_lock`. -> **Apply Section 1b (Step 2) clauses 1–4, Section 1c clause 1, and Section 1d clause 1.** Effect: Full 1x conversion, explicit approve/reject + reject->Step 1 + 3/5 loop cap, clean `approval_lock` manifest, and 5-axis `cs-slot` supremacy.
- **P0-4 | `frame_house_step3_chosen_world_sheets.md`** — References obsolete `-var<X>` and `selected-world-sources/loc-<slug>-world<X>` paths that break Step 2->Step 3 handoff. Evidence: `Chosen-World Sheets`, `selected sheets`, `archive/selected-world-sources/loc-<slug>-world<X>.png`, `char-<lead>-var<X>.png`. -> **Apply Section 1b (Step 3) clauses 1–2.** Effect: Restores unbroken canonical 1x path chain.
- **P0-5 | `frame_house_step4_prompt_pack.md`** — Mechanical Gate 3 checks obsolete `selected_characters` / `selected_locations_source` keys and lacks an automated x1 enforcement check. Evidence: `selected_characters`, `selected_locations_source`. -> **Apply Section 1d clause 2.** Effect: Step 4 script validates new `approval_lock` schema and hard-fails on any leaked multi-variant artifact.
- **P0-6 | `frame_house_reference_core_fix_codes.md`** — Residual variant/matrix terminology (`VAR-BASE-MISSING`, `world matrix`) and missing boundary between technical core-fix and creative Step 1 reject. Evidence: `VAR-BASE-MISSING (variant/outfit missing base reference)`, `WORLD-INCOHERENT (location breaks world matrix)`. -> **Apply Section 1d clause 3.** Effect: Clean 1x error taxonomy with zero confusion between core-fix and reject.
- **P0-7 | All 5 style files (`style-2d.md`, `style-3d.md`, `style-anime.md`, `style-clay-stop-motion.md`, `style-other-animation.md`)** — `Pipeline Term Mapping` explicitly names `Step 2 casting variants` and `Step 2 world variants`. Evidence: `"sheets/turnaround" = Step 2 casting variants`, `"plates" = Step 2 world variants`. -> **Apply Section 1e clause 1.** Effect: Removes multi-variant framing from every style packet.

### P1 — Should Fix (Quality, Self-Containedness, Anti-Bloat Token Savings)

- **P1-1 | All 5 style files** — Every style file duplicates its entire verbatim `flat_gray_close` paragraph (~50 words each, ~250 words total) AND omits zero-halo/zero-color-bleed protection. Evidence: `Flat-gray close (... verbatim after style lock): "..."` under `## Sheet / plate / frame implications` repeats `## Verbatim Locks -> flat_gray_close` word-for-word.
  - **Exact deletion/replacement (in each of the 5 style files under `## Sheet / plate / frame implications`):** Replace the entire `- Flat-gray close (...): "..."` bullet with:
    `- Flat-gray close: use Verbatim Locks -> flat_gray_close (verbatim after style lock).`
  - **Plus apply Section 2 (Castkit) zero-halo/color-bleed clause** to `## Verbatim Locks -> flat_gray_close`.
  - **Effect:** Cuts ~200 words net, eliminates single-source-of-truth drift, and stops gray-halo/color-wash defects.
- **P1-2 | All 5 style files** — `## Sheet / plate / frame implications` calls Step 2/3 sheets "turnarounds" (`front/side/back`), contradicting Step 2's single dead-on front base and Step 3's 2-panel action sheet (risks `PANEL-STATE` failures). Evidence: `Sheets: turnaround and expression panels` (`style-2d.md`), `turnaround renders` (`style-3d.md`), `turnaround plus expression panels` (`style-anime.md`), `front/side/back on flat gray` (`style-clay-stop-motion.md`).
  - **Exact replacement (first bullet `- Sheets:` under `## Sheet / plate / frame implications`):**
    - `style-2d.md`: `- Sheets: Step 2 dead-on front base and Step 3 outfit/2-panel action/prop sheets in the locked sub-style only; expressions as shape changes (brow angle, mouth shape, posture), not labels. Props drawn at cast tier.`
    - `style-3d.md`: `- Sheets: Step 2 dead-on front base and Step 3 outfit/2-panel action/prop sheets at locked shader tier; expressions as sculpted shape changes (brow, mouth, cheek volume), not labels. Props rendered at cast tier, same shader.`
    - `style-anime.md`: `- Sheets are settei: Step 2 dead-on front base and Step 3 outfit/2-panel action/prop sheets on flat gray, head attached, expression peaks drawn as graphic facial geometry, not emotion labels.`
    - `style-clay-stop-motion.md`: `- Sheets: Step 2 dead-on front base and Step 3 outfit/2-panel action/prop sheets on flat gray at locked craft tier; expressions as swapped mouth/eye pieces and re-sculpted brows, not labels. Props as miniature objects at set scale.`
    - `style-other-animation.md`: `- Sheets: Step 2 dead-on front base and Step 3 outfit/2-panel action/prop sheets in declared medium and tier on flat gray; expressions as shape/piece changes in that medium, not labels.`
  - **Effect:** Aligns style guidance with actual Step 2/3 JSON geometry and removes phantom turnaround prompts.
- **P1-3 | `style-2d.md`** — 11 uses of `variant` (meaning 2D sub-style) pollute automated x1 grep checks and risk LLM confusion. Evidence: `Lock one variant per run: **vector**, **painterly**, or **hand-drawn**`. -> **Apply Section 1e clause 2.** Effect: Reduces file-wide `variant` grep hits to strictly the 2 load-bearing Step 2 segment comment lines.
- **P1-4 | `frame_house_step3_chosen_world_sheets.md`** — Location 2x2 grid lacks physical light-flip rule across reverse/3-4 angles, and Outfit/Action skeletons miss self-contained cues when Step 3 is pasted alone. Evidence: `ONLY angle changes;`, `"background":"<casting ground>"`, `"right":"<exact expression>"`.
  - **Apply Section 2 Scenecraft light-flip clause + Castkit facial-geometry clause + Castkit orthographic Outfit pose + Castkit multi-ref Prop Grid clause**, AND replace `"background":"<casting ground>"` in Outfit skeleton with `"background":"<verbatim flat_gray_close from style file>"`.
  - **Effect:** Fixes reverse-angle lighting seams, stabilizes outfit poses/backgrounds, and keeps Step 3 100% self-contained.
- **P1-5 | `frame_house_step2_casting_world_variants.md`** — Character pose lacks anti-3/4-turn lock, `never` lacks trait-specific drift bans, and Location lacks wide-distance resolution filter. Evidence: `"pose_framing":"full-body front dead-on neutral centered"`, `"coherence_rule":"...no photoreal upgrade"`. -> **Apply Section 2 Castkit orthographic Character pose + Story-Bible-Builder trait drift bans + Scenecraft resolution filter.** Effect: Tighter first-try 1x hits (critical when there are no A–D backups).
- **P1-6 | `frame_house_step5_video_prompt_forge.md` & `frame_house_step1_story_bible_beatsheet.md`** — Step 5 pasted alone omits the `no proper names` rule (risking model name-drift from dialogue/beat slugs) and lacks per-character movement/stillness/voice cues. Evidence: `prompt.txt: style-lock verbatim + motion_cadence_lock verbatim...` (no proper-name ban or acting cue).
  - **Apply Section 2 Story-Bible-Builder `motion_voice` clauses (Step 1 + Step 5)**, AND insert in Step 5 `prompt.txt:` immediately after `Reference Index;`: ` no proper names (visual handles + Image N only);`.
  - **Effect:** Keeps Step 5 self-contained and prevents voice/acting seam drift across video segments.
- **P1-7 | `frame_house_router.md` & `frame_house_reference_core_fix_codes.md`** — Missing multi-ref slot scoping in Flow Contract and missing `target` locator in Core-Fix Routing JSON. Evidence: `attachment failure stops.` (Router), `defect_code/one_change/protected` (Core-Fix). -> **Apply Section 2 Castkit multi-ref Router clause + Scenecraft `target` clause.** Effect: Prevents reference averaging and whole-frame core-fix drift.

### P2 — Optional Polish

- **P2-1 | `frame_house_step1_story_bible_beatsheet.md`** — Permanent marks can drift without landmark anchoring. Evidence: `Visual handle 12-25 words, no proper names.` -> **Apply Section 2 Castkit landmark-anchor clause.** Effect: Tighter identity retention on scars/marks.
- **P2-2 | `style-anime.md`** — Stray ambiguous phrase `Dialogue English, sheet only.` could be misread as putting text on a character sheet. Evidence: `Dialogue English, sheet only.` under `## Render grammar`.
  - **Exact replacement:** `Dialogue English in beat sheet only (never rendered in frame).`
  - **Effect:** Removes conflict with `no_text_rule`.
- **P2-3 | All 5 style files** — Repeats `Image rule: Nano Banana 2.1, native 1K, no upscaling.` 5 times, duplicating Router Flow Contract and hard-pinning a model version string in 5 places. Evidence: `Image rule: Nano Banana 2.1, native 1K, no upscaling.` under `## Purpose / scope`.
  - **Exact replacement (all 5 style files):** Delete `Image rule: Nano Banana 2.1, native 1K, no upscaling.` (already stated in the `Pipeline Term Mapping` blockquote two lines above!).
  - **Effect:** Cuts ~45 redundant words and eliminates 5-file version drift.

---

## 4. Application-level: prompt-pack app improvements

Exact implementation spec for Antigravity, grounded strictly in File 1's pipeline and binding 1x rules.

### 4.1 Data Model & Approve/Reject State Machine (**P0**)
- **Single-variant TypeScript/JSON schema (zero variant arrays):**
  ```ts
  type EntityGate2State =
    | 'DRAFT_STEP1'
    | 'FORGED_GATE2'
    | 'CORE_FIX_PENDING'
    | 'APPROVED'
    | 'REJECTED_RETURN_STEP1'
    | 'HARD_PAUSE';

  interface Gate2EntityRecord {
    id: string; // "char-<slug>" | "loc-<slug>"
    kind: 'character' | 'location';
    is_anchor?: boolean; // true for exactly one location
    visual_handle: string;
    state: EntityGate2State;
    active_image_path: string | null; // scalar only: "character/char-<slug>-base.png" | "archive/approved-world-sources/loc-<slug>-world.png"
    core_fix_used: boolean; // max 1x per forge cycle
    reject_cycles: number; // increments only on creative REJECT
    rejected_archive: { cycle: number; path: string; reason: string; ts: string }[];
  }
  ```
- **State transition rules:**
  1. `DRAFT_STEP1 -> FORGED_GATE2`: resets `core_fix_used = false`, stores single 1024px PNG.
  2. `FORGED_GATE2 -> CORE_FIX_PENDING -> FORGED_GATE2`: allowed ONLY if `core_fix_used === false`; moves defective PNG to `archive/rejected-fixes/<asset>-f1.png`, sets `core_fix_used = true`.
  3. `FORGED_GATE2 -> APPROVED`: moves PNG to canonical path, writes entry into `manifest.approval_lock`.
  4. `FORGED_GATE2 -> REJECTED_RETURN_STEP1`: requires non-empty `reason`; moves PNG to `archive/rejected-gate2/<asset>-r<N>.png`; sets `active_image_path = null`; increments `entity.reject_cycles` and `manifest.gate2_reject_cycles`; if `entity.is_anchor === true`, cascades `REJECTED_RETURN_STEP1` to all non-anchor locations; routes directly to Step 1 Delta Editor (no transition to re-forge in Step 2 and no transition from `rejected_archive` back to `APPROVED`).
  5. `REJECTED_RETURN_STEP1 -> HARD_PAUSE`: automatic guard when `entity.reject_cycles >= 3` OR `manifest.gate2_reject_cycles >= 5`.
- **Acceptance criteria:** Schema rejects any payload containing `variants`, `selection_lock`, `selected_characters`, `selected_world`, or `-var[A-D]`/`-world[A-D]` strings.

### 4.2 Screens & Flows (**P0**)
- **Gate 2 Single-Asset Review Screen:**
  - Displays the single 1x 1024px image + toggleable `128px` silhouette-readability thumbnail preview alongside read-only `visual_handle` and 5-axis `style_lock` summary.
  - Exactly 3 action buttons: `APPROVE` | `CORE-FIX (1x)` (disabled when `core_fix_used === true`; opens structured form with `defect_code` enum from `frame_house_reference_core_fix_codes.md`, `target`, `one_change`, `protected`) | `REJECT -> STEP 1` (requires `reason` input).
- **Step 1 Delta Re-Entry Screen:**
  - Triggered automatically on `REJECT -> STEP 1`. Displays reject reason banner + locked read-only chips for preserved state (`style_lock`, `motion_cadence_lock`, `runtime`, already-approved entities). Unlocks edit field ONLY for the rejected entity's `visual_handle` (and `world_spec` if anchor location was rejected). Requires explicit `APPROVE GATE 1 DELTA` click before re-enabling Step 2 forge.
- **Acceptance criteria:** Zero variant pickers, zero multi-image comparison grids, zero "regenerate here" button on Gate 2.

### 4.3 Code-Level Validators & Gates (**P0**)
- **`validateManifestAndPack(zipBuffer, manifest)` (runs in Step 4 deterministic builder):**
  1. `track === "ANIMATION"`; `style_lock_sha256` matches lowercase hex SHA-256 of UTF-8 `style_lock` (no trailing newline); `PENDING_TOOL_HASH` fails build.
  2. `style-lock.txt` and `motion_cadence_lock.txt` are byte-identical to `manifest.json` fields.
  3. 5-axis lock completeness check: `style_lock` contains all 5 axes (`proportion`, `linework/shader/clay surface`, `colour script`, `texture tier`, `motion language`) and matches regex `/\[[^\]]+\]/` with **0 hits** (zero unfilled brackets).
  4. x1 invariant check: zero zip entries under `archive/`; zero paths or manifest keys matching `/-var[A-D0-9]|-world[A-D]|selection_lock|selected_/i`; exact 1:1 count between `CharacterInventory` and `approval_lock.approved_characters`, and between `LocationInventory` and `approval_lock.approved_locations_source`.
  5. Hero prop coverage: every `class === "hero"` prop has all 4 crop files (`01-identity`, `02-detail`, `03-reverse`, `04-scale-hand`) and `hero_prop_coverage_pass === true`.
- **`validateWorkflowSegments(combinedMdText)` (runs on every combined workflow file save/commit):**
  - Parses all `<!-- SEGMENT: <name> -->` and `<!-- /SEGMENT: <name> -->` tags; asserts exact ordered list of 12 expected segment names, balanced open/close pairs, zero nested segments, and zero non-header content outside segment wrappers.
- **Acceptance criteria:** Build/save hard-fails with structured error codes (`PACK-REF-BROKEN`, `HERO-GAP`, `STYLE-LOCK-MISSING`, `X1-VIOLATION`, `SEGMENT-INTEGRITY-FAIL`).

### 4.4 Prompt-Pack Export & Deterministic Grid Cropper (**P1**)
- **Deterministic Step 4 Export:** Writes `<project_slug>-prompt-pack.zip` (containing `manifest.json`, `style-lock.txt`, `motion_cadence_lock.txt`, `beat-sheet.txt`, `character/`, `location/`, `props/`, `non-generator-ref/`) + sibling `index.html` contact sheet (shows single approved base + outfits/action + 4 location crops + 4 prop crops per resolved beat + single ZIP download CTA).
- **2x2 Grid Cropper (Step 3 helper):** Deterministic 50%/50% split of 1024×1024 grids into four 512×512 PNGs via Pillow/Sharp, auto-archiving raw grid to `archive/raw-grids/` and running a 2px border-variance check to flag `CROP-BLEED` before manifest append.

### 4.5 Token & Cost Guardrails (**P1**)
- **Pre-Gate 1 1x Forecast Counter:** Renders live asset count (`N chars × 1` + `M locs × 1` + Step 3 estimated sheets) before Gate 1 approval.
- **Reject-Loop Cap UI:** Amber banner at `reject_cycles === 2` on an entity; blocking `HARD_PAUSE` modal at `3` (entity) or `5` (project) requiring explicit `RE-SCOPE CONFIRMED` action + brief note before unlocking Step 1.
- **Core-Fix 1x Hard Cap:** Server/state-enforced boolean `core_fix_used` prevents repeat image retries on the same asset.

### 4.6 Persistence & Versioning of the Single Approved Asset (**P2**)
- Canonical active paths stay immutable (`character/char-<slug>-base.png`); rejected Gate 2 and failed core-fix images persist append-only under `archive/rejected-gate2/` and `archive/rejected-fixes/` with JSON sidecar metadata (never packed into Step 4 zip).
- Support `STEP3-SIDELOOP` JSON ticket ingestion from Step 5: unlocks only the missing asset slot in Step 3, appends to `manifest.json`, and forces deterministic Step 4 zip rebuild before returning to Step 5.

### 4.7 What NOT to Build (Anti-Bloat List)
- **NO** 4-up variant gallery, A/B slider, comparison table, or star/ranking widget.
- **NO** "Generate another variant" or "Restore rejected variant" salvage button in Gate 2.
- **NO** long-form Story Bible CMS (timelines, factions, lore wikis, character backstories).
- **NO** Live-Action / Photoreal toggle or dual-track UI inside the Animation app.
- **NO** LLM rewriting inside Step 4 (Step 4 remains 100% deterministic code).
- **NO** aspect-ratio text injector into prompt JSONs (ratios live in generator settings only).

---

## 5. Application order for Antigravity

Apply directly to `workflow-animation-combined.md` in three strict phases. Do NOT rename, delete, merge, or reorder any `<!-- SEGMENT: ... -->` marker.

### Phase 1 — Apply all P0 Clauses (Binding 1x + Gate Contracts)
1. **`frame_house_router.md`**: Apply P0-1 (Section 1a clauses 1–4).
2. **`frame_house_step1_story_bible_beatsheet.md`**: Apply P0-2 (Section 1b Step 1 clauses 1–3).
3. **`frame_house_step2_casting_world_variants.md`**: Apply P0-3 (Section 1b Step 2 clauses 1–4, Section 1c clause 1, Section 1d clause 1).
4. **`frame_house_step3_chosen_world_sheets.md`**: Apply P0-4 (Section 1b Step 3 clauses 1–2).
5. **`frame_house_step4_prompt_pack.md`**: Apply P0-5 (Section 1d clause 2).
6. **`frame_house_reference_core_fix_codes.md`**: Apply P0-6 (Section 1d clause 3).
7. **All 5 style files** (`style-2d.md`, `style-3d.md`, `style-anime.md`, `style-clay-stop-motion.md`, `style-other-animation.md`): Apply P0-7 (Section 1e clause 1).

**Phase 1 Verification Check:**
- Run Section 1f grep sweep and confirm every row matches the **Expected post-P0 count** column.
- Run SEGMENT-marker integrity check: verify exact 12 opening + 12 closing markers in original order:
  1. `frame_house_router.md`
  2. `frame_house_step1_story_bible_beatsheet.md`
  3. `frame_house_step2_casting_world_variants.md`
  4. `frame_house_step3_chosen_world_sheets.md`
  5. `frame_house_step4_prompt_pack.md`
  6. `frame_house_step5_video_prompt_forge.md`
  7. `frame_house_reference_core_fix_codes.md`
  8. `style-2d.md`
  9. `style-3d.md`
  10. `style-anime.md`
  11. `style-clay-stop-motion.md`
  12. `style-other-animation.md`
- JSON-parse every inline JSON object in Step 2, Step 3, and Step 5 (must be 100% valid JSON).

### Phase 2 — Apply all P1 Clauses (Bloat Cuts + Ref Adaptations + Self-Containment)
8. **All 5 style files**: Apply P1-1 (delete duplicate `flat_gray_close` + add zero-halo/color-bleed to `## Verbatim Locks`) and P1-2 (fix turnaround contradiction).
9. **`style-2d.md`**: Apply P1-3 (11 `variant` -> `sub-style` replacements).
10. **`frame_house_step3_chosen_world_sheets.md`**: Apply P1-4 (light-flip, facial geometry, orthographic Outfit pose, multi-ref Prop Grid, verbatim casting-ground pointer).
11. **`frame_house_step2_casting_world_variants.md`**: Apply P1-5 (orthographic Character pose, trait drift bans, wide-distance resolution filter).
12. **`frame_house_step1_story_bible_beatsheet.md` & `frame_house_step5_video_prompt_forge.md`**: Apply P1-6 (`motion_voice` cue + Step 5 `no proper names` self-contained rule).
13. **`frame_house_router.md` & `frame_house_reference_core_fix_codes.md`**: Apply P1-7 (multi-ref slot scoping + `target` locator).

**Phase 2 Verification Check:**
- Re-run Section 1f grep sweep and confirm every row matches the **Expected post-P1 count** column (`variant` = 2 marker lines only; `turnaround` = 0).
- Re-run SEGMENT-marker integrity check (12 pairs, identical names & order).
- Smoke-test self-containedness: verify Steps 1–5 each specify their own required rules/paths without hidden cross-step assumptions.

### Phase 3 — Apply P2 Polish
14. **`frame_house_step1_story_bible_beatsheet.md`**: Apply P2-1 (landmark anchoring).
15. **`style-anime.md`**: Apply P2-2 (`Dialogue English in beat sheet only`).
16. **All 5 style files**: Apply P2-3 (delete redundant `Image rule: Nano Banana 2.1...` line).

**Phase 3 Verification Check:**
- Re-run SEGMENT-marker integrity check + JSON validity check + word-count diff vs. original `workflow-animation-combined.md` (confirm net reduction of ~110–140 words).

---

### Final Acceptance Checklist (Antigravity Sign-Off)
- [ ] **x1 everywhere:** Zero multi-variant counts, `-var<A-D>`/`-var<X>`/`-world<A-D>` paths, `world matrix`, `selection_lock`, `archive/variants/`, or A–D comparison instructions remain in File 1.
- [ ] **Approve/Reject single + Reject -> Step 1:** Gate 2 presents 1x image only; `APPROVE` locks canonical path; `CORE-FIX` capped at 1x technical pass; `REJECT` archives to `archive/rejected-gate2/`, discards with no salvage/pick-alternative path, preserves explicit Step 1 locks, and hard-pauses at 3 entity / 5 project cycles.
- [ ] **5-axis style lock intact:** All 5 axes preserved verbatim across all 5 style files and Steps 1–5; `world_spec` explicitly subordinate to per-beat `cs-slot`; `motion_voice` explicitly subordinate to `motion_cadence_lock`.
- [ ] **Steps self-contained:** Steps 1–5 each execute cleanly when pasted alone (Step 3 Outfit background/Action facial geometry explicit; Step 5 `no proper names` explicit).
- [ ] **SEGMENT markers untouched:** All 12 `<!-- SEGMENT: ... -->` / `<!-- /SEGMENT: ... -->` markers preserved identically in spelling, count, and order.
- [ ] **Mechanical Gate 4 enforces x1 & SHA-256:** `approval_lock` keys validated, zero `archive/` in zip, zero `PENDING_TOOL_HASH`, zero multi-variant filenames.
- [ ] **Net size change negative:** Final `workflow-animation-combined.md` is leaner than baseline (~-110 to -140 words net after P0–P2).