# FEEDBACK — Frame House Live Action workflow vs reference inspiration

## 1. Verdict in brief
- **Overall verdict: 0 ADOPT verbatim / 9 surgical ADAPT / 20 REJECT.** File 1 (`workflow-live-action-combined.md`) is already substantially more disciplined, deterministic, and production-hardened than the three inspiration references, and already incorporates most of their high-value concepts (neutral-gray decoupled casting ground, explicit multi-reference role scoping, identity firewalls, resolution filtering, physical light reversal across coverage angles, target/change/protected surgical edits, verbatim `no_text_rule`, `#HEX` brand pairing, and `never_drift` physical bans).
- **Highest-value adaptations (9 compact clauses, ~247 net words across 4 existing segments):**
  1. **Step 5 scene re-grounding** (floor/surface contact, world-geometry `cm` scale, and scene light-side/temperature overriding flat casting illumination) so shadowless `var1`/`outfit` sheets do not read as pasted-in cutouts.
  2. **Canonical non-visual `performance_lock`** (voice register/cadence + movement/stillness habit) defined in Step 1 `Character Inventory` and bound verbatim into Step 5 `prompt.txt` and `readme.md` seam verification — closing the major gap that static reference images cannot carry audio or physical cadence across video segments.
  3. **Flat color-field & cross-panel skin-value lock** in Step 2 Character JSON (eliminating cyclorama floor seams/gradients/ambient occlusion and gray-induced skin cool-shift or darkened full-body/side panels).
  4. **Verbatim physical in-world text syntax** in Step 1 `## Laws` (closing the gap between `no_text_rule`'s "explicitly scripted verbatim" exception and actual generator legibility for signage, product labels, and garment prints).
  5. **Dead-on orthographic squareness** on Step 2 `left_40` and `center_30` (preventing 15–30° hip-cock/contrapposto turns and head tilt on front panels).
  6. **Anatomical-landmark anchoring** for permanent marks/scars/piercings/tattoos in Step 1 `Character Inventory`.
  7. **Muscle-geometry expression direction** on Step 3 `ActionSheet` close-ups (preventing emotion-label caricature and `ID-DRIFT`).
  8. **Physical lighting notation** (direction, quality, temperature, falloff; zero studio fixture names; sourced colour accents) in Step 1 `## Laws`.
- **What must NOT be imported:** Castkit's headless 3-panel or 6-panel layouts, 5-station workflow, tool/render forks, flattering/beauty ceiling, and age-blind ban; Scenecraft's 5-paragraph prose format, default vintage anamorphic/heavy-grain film look, anti-haze/anti-shaft ban, theatrical-night-only doctrine, and universal thirds/foreground-mass framing; Story Bible Builder's single-file interactive `SKILL.md` interview, series-scale worldbuilding (factions, multi-era timelines, structural engines, Suno voice), and standalone ensemble essays.
- **3-Panel Character-Sheet Law Confirmation:** Preserved **100% unchanged**. No panel is replaced, expanded, reduced, renamed, or reinterpreted (left 40% front head-and-shoulders close-up, center 30% full-body front head-to-toe, right 30% full-body true 90-degree side profile head-to-toe; edge-to-edge, zero gutters/borders/labels). Ranks 4 and 6 strictly strengthen compliance with the existing 3-panel law without altering it.

## 2. Already included — excluded from recommendations

| Reference idea | Where File 1 already covers it (exact SEGMENT marker / heading) | Why no new clause is needed |
|---|---|---|
| Flat neutral-gray shadowless casting ground decoupled from scene optics (`castkit-v1`) | `<!-- SEGMENT: frame_house_step2_casting_world_variants.md -->` (`## Single-Variant Spec Axes (x1)`, `## Skeletons` Character `background`), `<!-- SEGMENT: frame_house_step3_chosen_world_sheets.md -->` (Outfit & Action `background`), all 4 `style-*.md` segments (`## Casting Ground (Verbatim)`), `<!-- SEGMENT: frame_house_reference_core_fix_codes.md -->` (`BG-COMPETE`, `GRAY-FIELD`) | Core concept and defect routing already exist; only the narrow flat-field seam/skin-value edge case is adapted in Rank 4. |
| Explicit multi-reference role scoping ("state what each attached image governs") (`castkit-v1`, `scenecraft-v1`) | `<!-- SEGMENT: frame_house_step3_chosen_world_sheets.md -->` (`slot_roles` in Prop grid, Outfit, Action), `<!-- SEGMENT: frame_house_step5_video_prompt_forge.md -->` (`## Segment Files` -> `Reference Index`) | Every multi-slot Step 3 skeleton and Step 5 Reference Index already enforces explicit per-image governance. |
| Identity firewall ("only X changes; everything else locked") (`castkit-v1`) | `<!-- SEGMENT: frame_house_step3_chosen_world_sheets.md -->` (`firewall` in Location grid, Outfit, Action) | Already inline verbatim in every Step 3 derivative skeleton. |
| Resolution-aware detail filter (distance / motion / light) (`scenecraft-v1`) | `<!-- SEGMENT: frame_house_step5_video_prompt_forge.md -->` (`## Segment Files` -> `prompt.txt`) | Verbatim rule already governs Step 5 timed action prose. |
| Physical light reversal across coverage angles (camera-right wide -> camera-left reverse) (`scenecraft-v1` Plate C) | `<!-- SEGMENT: frame_house_step3_chosen_world_sheets.md -->` (`## Skeletons` -> `Location grid` `firewall`) | Exact camera-right-to-camera-left reversal rule is already verbatim in Location grid. |
| Master location generated first and attached to secondary locations/coverage (`scenecraft-v1` Plate C) | `<!-- SEGMENT: frame_house_step2_casting_world_variants.md -->` (`## Message Map` anchor-first rule), `<!-- SEGMENT: frame_house_step3_chosen_world_sheets.md -->` (`Location grid` `slot_1`) | Anchor-first inheritance and 2x2 grid master attachment are already enforced. |
| Target / Change / Protected surgical edit pattern (`scenecraft-v1` Plate D) | `<!-- SEGMENT: frame_house_reference_core_fix_codes.md -->` (`## Routing`: `defect_code`, `one_change`, `protected`) | File 1 already uses this exact three-part surgical edit structure plus strict `slot_1` routing. |
| Verbatim `NO ON-SCREEN TEXT` overlay ban (`scenecraft-v1`) | `<!-- SEGMENT: frame_house_step2_casting_world_variants.md -->`, `<!-- SEGMENT: frame_house_step3_chosen_world_sheets.md -->`, `<!-- SEGMENT: frame_house_step5_video_prompt_forge.md -->` (`no_text_rule`), `<!-- SEGMENT: frame_house_reference_core_fix_codes.md -->` (`TEXT-ONSCREEN`) | Already mandatory verbatim across Steps 2, 3, and 5; only the scripted physical-text format is adapted in Rank 5. |
| Exact `#HEX` paired with plain colour name on critical surfaces (`scenecraft-v1`) | `<!-- SEGMENT: style-real-life-ad.md -->` (`## Sheet, Grid & Beat Implications`) | Already implemented where brand-colour fidelity is load-bearing. |
| Visual handles, zero proper names, zero aspect-ratio strings, standalone prompts (`castkit-v1`, `scenecraft-v1`, `story-bible-builder`) | `<!-- SEGMENT: frame_house_router.md -->` (`## Flow Contract`), `<!-- SEGMENT: frame_house_step1_story_bible_beatsheet.md -->` (`## Laws`), `<!-- SEGMENT: frame_house_step2_casting_world_variants.md -->` (`## Flow Contract`), `<!-- SEGMENT: frame_house_step3_chosen_world_sheets.md -->` (`## Flow Contract`) | Foundational laws of File 1 Flow Contract. |
| Explicit physical drift exclusions ("locks exclude as much as they include") (`story-bible-builder`) | `<!-- SEGMENT: frame_house_step1_story_bible_beatsheet.md -->` (`4. ## Character Inventory` `never_drift`), carried verbatim in Step 2, Step 3, Step 5, and `ID-DRIFT` | `never_drift` (2–4 specific physical bans) already enforces negative identity locking end-to-end. |
| Palette/lighting differentiation tokens per scene/beat (`story-bible-builder`) | `<!-- SEGMENT: frame_house_step1_story_bible_beatsheet.md -->` (`## Laws` `cs-01`..`cs-04`), all 4 `style-*.md` segments (`## cs-slot Palette Tokens`) | Colour-script slot tokens already govern scene-to-scene grade and light consistency. |
| Fixed 3-panel pixel-budget constraint at native 1K (`castkit-v1`) | `<!-- SEGMENT: frame_house_step2_casting_world_variants.md -->` (`## Single-Variant Spec Axes (x1)`), `<!-- SEGMENT: frame_house_router.md -->` (`native 1K 1024px long edge`) | File 1 already locks 3 panels at 1024px (and preserves its superior 40/30/30 close-up/front/side law). |
| Default closed-lip neutral expression / no teeth-showing smile (`castkit-v1`, `scenecraft-v1`) | `<!-- SEGMENT: frame_house_step2_casting_world_variants.md -->` (`left_40`: `neutral relaxed expression`, `never`: `non-neutral expression`) | Already locked in Step 2 casting skeleton and Gate 2 Check 3. |

## 3. Ranked decision table

| Rank | Candidate | Source REF | Verdict (ADOPT / ADAPT / REJECT) | Target SEGMENT in File 1 | Net size effect | App-level? |
|---|---|---|---|---|---|---|
| 1 | Scene re-grounding for neutral-gray character sheets (contact, world `cm` scale, scene light-side) | `scenecraft-v1` | ADAPT | `<!-- SEGMENT: frame_house_step5_video_prompt_forge.md -->` | +44 words (+1 line) | No |
| 2 | Canonical non-visual `performance_lock` (voice + movement/stillness) in Character Inventory | `story-bible-builder` | ADAPT | `<!-- SEGMENT: frame_house_step1_story_bible_beatsheet.md -->` | +18 words (0 lines; inline field) | Yes (Step 1 parser/schema) |
| 3 | Step 5 `performance_lock` verbatim injection & vocal/mannerism seam check (consumer of Rank 2) | `story-bible-builder` | ADAPT | `<!-- SEGMENT: frame_house_step5_video_prompt_forge.md -->` | +31 words (+1 line) | Yes (Step 5 prompt assembly) |
| 4 | Flat 18% color-field (no seam/gradient/AO) & cross-panel skin-value/warmth parity | `castkit-v1` | ADAPT | `<!-- SEGMENT: frame_house_step2_casting_world_variants.md -->` | +33 words (0 lines; inline merge) | Template-only (if JSON stored in code) |
| 5 | Verbatim specification format for physical in-world text & garment/prop graphics | `castkit-v1`, `scenecraft-v1` | ADAPT | `<!-- SEGMENT: frame_house_step1_story_bible_beatsheet.md -->` | +35 words (+1 line) | No |
| 6 | Dead-on orthographic squareness lock (anti-contrapposto / anti-turn) on `left_40` & `center_30` | `castkit-v1` | ADAPT | `<!-- SEGMENT: frame_house_step2_casting_world_variants.md -->` | +28 words (0 lines; inline merge) | Template-only (if JSON stored in code) |
| 7 | Fixed anatomical-landmark, side, and size anchoring for permanent identity markers | `castkit-v1` | ADAPT | `<!-- SEGMENT: frame_house_step1_story_bible_beatsheet.md -->` | +16 words (0 lines; inline merge) | No |
| 8 | Muscle-geometry expression direction (no emotion labels) on Step 3 ActionSheets | `castkit-v1` | ADAPT | `<!-- SEGMENT: frame_house_step3_chosen_world_sheets.md -->` | +15 words (0 lines; inline replace) | No |
| 9 | Physical lighting notation (direction, quality, temp, falloff; zero fixture names; sourced colour) | `scenecraft-v1` | ADAPT | `<!-- SEGMENT: frame_house_step1_story_bible_beatsheet.md -->` | +27 words (+1 line) | No |
| 10 | Ensemble dynamics block for 2+ character scenes | `story-bible-builder` | REJECT | — (`step1` Story Bible) | 0 (rejected) | No |
| 11 | Universal thirds placement, foreground mass & anti-row staging rule | `scenecraft-v1` | REJECT | — (`step5` prompt.txt) | 0 (rejected) | No |
| 12 | Full-frame atmosphere ban on haze / fog / volumetric light shafts | `scenecraft-v1` | REJECT | — (`style-cinematic.md`, `step2`) | 0 (rejected) | No |
| 13 | Flattering ceiling ("no blemishes / rough pores") on photoreal faces | `castkit-v1` | REJECT | — (`step2`, `style-*.md`) | 0 (rejected) | No |
| 14 | Age-blind character description rule | `castkit-v1`, `scenecraft-v1` | REJECT | — (`step1`, `step2`, `step3`) | 0 (rejected) | No |
| 15 | Castkit headless 3-panel / 6-panel character sheet layouts | `castkit-v1` | REJECT | — (`step2` 3-panel law) | 0 (rejected) | No |

## 4. Ranked adopt/adapt items — ONE SEGMENT PER ITEM

---

Target marker: `<!-- SEGMENT: frame_house_step5_video_prompt_forge.md -->`

### Rank 1 — Scene Re-Grounding for Neutral-Gray Character Sheets (Contact, World Scale & Scene Light-Side) — ADAPT

- **Source:** `scenecraft-v1` (Plate B — People in Scene + Repair Pass: "People look pasted in -> Contact, scale, and light-side on the person are missing — add all three").
- **Gap in File 1:** In `<!-- SEGMENT: frame_house_step5_video_prompt_forge.md -->` (`## Segment Files` -> `prompt.txt`), Step 5 attaches shadowless neutral-gray casting sheets (`var1`/`outfit`) alongside lit location plates (`loc-...`). Currently `prompt.txt` mandates multi-character height deltas (only when 2+ characters appear) and bans 3-panel/gray-cyclorama leaks, but never instructs the prompt to re-ground each character physically into the location via floor/surface contact, world-geometry scale (essential on 1-character shots too), and directional scene lighting overriding the flat casting illumination.
- **Why it earns its place:** Eliminates the single most common visual artifact created by decoupled neutral-gray casting workflows: characters appearing pasted-in, floating without contact shadows, wrongly scaled against doors/tables on solo shots, or carrying flat studio brightness inside a dark/directional room.
- **Insertion point:** `<!-- SEGMENT: frame_house_step5_video_prompt_forge.md -->`, under `## Segment Files`, **insert-after** the `prompt.txt:` paragraph (before `readme.md:`).
- **EXACT CLAUSE FOR ANTIGRAVITY TO APPLY:**
```markdown
Scene re-grounding (mandatory in `prompt.txt` Entry state for every on-screen character): state physical floor/surface contact with weight and contact shadow, world-geometry height anchor against a visible set landmark in `cm` (including 1-character segments), and the scene's directional light-side, quality, and colour temperature landing on face and wardrobe (explicitly overriding the flat neutral-gray casting illumination of `var1`/`outfit`).
```
- **De-duplication / bloat control:** Does not replace any existing clause; complements (without repeating) the 2+ character relative height-delta rule in `Entry state` and the `Single-frame rule` in `Reference Index`. Net added size: +1 line / +44 words.
- **App-level:** none — workflow text only.
- **Risk / conflict check:** Aligns with all 4 style files because it references "the scene's directional light-side, quality, and colour temperature" rather than imposing cinematic contrast on `style-tv-show.md` or `style-iphone.md`. **3-panel impact:** none (reinforces `Single-frame rule` by ensuring flat 3-panel casting light never bleeds into scene video frames).
- **Acceptance check:** Inspect any generated Step 5 `prompt.txt` on a 1-character beat and verify its `Entry state` explicitly specifies (1) foot/hand contact shadow & weight, (2) a `cm` landmark scale anchor against the set, and (3) which side/temperature of scene light hits the character.

---

Target marker: `<!-- SEGMENT: frame_house_step1_story_bible_beatsheet.md -->`

### Rank 2 — Canonical Non-Visual `performance_lock` (Voice + Movement/Stillness) in Step 1 Character Inventory — ADAPT

- **Source:** `story-bible-builder` (Mode 2 + Step 3 Character section: static reference images cannot convey vocal timbre/cadence or movement/stillness physicality, so the canon document must lock copy-paste-ready voice, movement, and stillness descriptors per character).
- **Gap in File 1:** `<!-- SEGMENT: frame_house_step1_story_bible_beatsheet.md -->` (`## Output Skeleton` -> `4. ## Character Inventory`) locks static visual appearance (`visual_handle`, `outfit_states`, `scale anchor`, `never_drift`), while `3. ## Beat Sheet` includes `Dialogue/Audio` and `Action while/then`. Nothing in Step 1 locks each character's canonical vocal register/cadence or baseline movement/stillness physicality across beats.
- **Why it earns its place:** Native-audio video generators (e.g., Veo, Seedance, Kling) regenerate voice and body language independently per segment; without a canonical Step 1 descriptor, a character's voice pitch/accent and movement tempo drift noticeably across `seg-01..seg-NN`.
- **Insertion point:** `<!-- SEGMENT: frame_house_step1_story_bible_beatsheet.md -->`, under `## Output Skeleton (exact headings)`, **merge-into** item `4. ## Character Inventory` by appending the pipe field immediately before the trailing period (exact replacement of the trailing substring `|never_drift (2-4 specific physical drift bans).` — if applying Rank 7 in the same pass, apply Rank 2 first then Rank 7).
- **EXACT CLAUSE FOR ANTIGRAVITY TO APPLY:**
```markdown
|never_drift (2-4 specific physical drift bans)|performance_lock (10-20 word prompt-ready voice timbre/cadence — or `silent` — plus movement/stillness habit).
```
- **De-duplication / bloat control:** Merges into existing pipe-delimited `4. ## Character Inventory` schema rather than adding a new section. Zero overlap with `visual_handle` or `never_drift` (both visual-only). Net added size: 0 lines / +18 words.
- **App-level:** If the Frame House app parses Step 1's pipe-delimited `Character Inventory` into structured character records, add a required string field `performance_lock` (10–20 words, allowing `silent` for non-speaking roles) and preserve it in Step 1 output / Step 4 `beat-sheet.txt` context passed to Step 5. No `manifest.json` schema change is required.
- **Risk / conflict check:** Does not touch Step 2/3 image prompts (Step 2/3 remain pure visual/JSON). **3-panel impact:** none.
- **Acceptance check:** Run Step 1 on a 2-character brief (one speaking, one silent) and verify `## Character Inventory` outputs a populated 10–20 word `performance_lock` pipe column for every character without leaking into Step 2 image JSON.

---

Target marker: `<!-- SEGMENT: frame_house_step5_video_prompt_forge.md -->`

### Rank 3 — Step 5 `performance_lock` Verbatim Injection & Vocal/Mannerism Seam Check — ADAPT

- **Source:** `story-bible-builder` (Mode 2: paired video director pulls character voice descriptors verbatim into audio/dialogue direction and movement/stillness descriptors verbatim into subject direction across every scene).
- **Gap in File 1:** `<!-- SEGMENT: frame_house_step5_video_prompt_forge.md -->` (`## Segment Files` -> `prompt.txt` and `readme.md`) operates as a split production step file that does not read Step 1's instruction file. Without an explicit Step 5 consumer rule, Step 1's `performance_lock` (Rank 2) will not be carried verbatim into each segment's `prompt.txt` or audited in `readme.md`'s seam verification checklist.
- **Why it earns its place:** Completes the producer-to-consumer wire from Step 1 to Step 5 so multi-segment video generations hold identical vocal timbre/cadence and physical mannerisms across `seg-01..seg-NN` boundaries.
- **Insertion point:** `<!-- SEGMENT: frame_house_step5_video_prompt_forge.md -->`, under `## Segment Files`, **insert-after** the `readme.md:` line (before `## Freeze`).
- **EXACT CLAUSE FOR ANTIGRAVITY TO APPLY:**
```markdown
Performance lock binding: for every on-screen or speaking character in a segment, copy their Step 1 `performance_lock` verbatim into `prompt.txt` (movement/stillness in Entry state, vocal descriptor on dialogue timestamps) and verify vocal/mannerism continuity in `readme.md`'s verification checklist.
```
- **De-duplication / bloat control:** Placed as one self-contained line after `readme.md:` so it neither duplicates Rank 1 nor collides with `prompt.txt:` string edits. Distinct consumer role from Rank 2 (split step-file requirement). Net added size: +1 line / +31 words.
- **App-level:** If the Frame House app auto-assembles Step 5 `prompt.txt` and `readme.md` templates per segment, inject each active character's `performance_lock` string into the segment's Entry state / dialogue block and append "vocal/mannerism continuity" to the `readme.md` verification checklist.
- **Risk / conflict check:** Depends on Rank 2 being applied in Step 1. Adds zero image-reference weight (text-only; does not affect Tier 1–7 pruning). **3-panel impact:** none.
- **Acceptance check:** Generate a 2-segment Step 5 pack and verify identical verbatim `performance_lock` phrasing appears in both `seg-01/prompt.txt` and `seg-02/prompt.txt`, and that `readme.md` lists vocal/mannerism continuity under its verification checklist.

---

Target marker: `<!-- SEGMENT: frame_house_step2_casting_world_variants.md -->`

### Rank 4 — Flat 18% Color-Field (No Seam/Gradient/AO) & Cross-Panel Skin-Value/Warmth Parity — ADAPT

- **Source:** `castkit-v1` (The Flat Gray Field + Photoreal Flat Close + 3-Panel Skin-Tone Consistency Line + Repair Pass: "color field, not a backdrop — no floor, wall, corner, horizon, gradient, vignette, or ambient occlusion"; "true natural skin tone identical in value and hue across all panels, never cool-shifted or darker in secondary panels").
- **Gap in File 1:** In `<!-- SEGMENT: frame_house_step2_casting_world_variants.md -->` (`## Skeletons` -> Character JSON `background` and `never`), calling the backdrop `"gray cyclorama"` invites image generators to render a physical curved studio cove with floor-to-wall horizon seams, vignette gradients, and ambient occlusion beneath shoes. It also omits explicit cross-panel skin luminance/hue parity, leaving `center_30` and `right_30` prone to rendering darker or cool-shifted relative to `left_40`.
- **Why it earns its place:** Prevents recurring Gate 2 `BG-COMPETE` and `ID-DRIFT` rejections across all four styles via a single edit to the Step 2 Character JSON skeleton (no edits needed across the 4 style files).
- **Insertion point:** `<!-- SEGMENT: frame_house_step2_casting_world_variants.md -->`, under `## Skeletons` -> `Character:` JSON, **replace** the `"background"` key-value pair and **merge-into** the end of `"never"` (replace `"background":"<casting ground>; even soft neutral-frontal illumination across all 3 panels, zero harsh directional face shadow, zero cast floor shadow or colour spill onto gray cyclorama"` and append the three flat-field/skin-parity items before `"props","extra characters"]`).
- **EXACT CLAUSE FOR ANTIGRAVITY TO APPLY:**
```json
"background":"<casting ground>; flat uniform 18% neutral gray color field corner-to-corner (no floor seam, wall corner, horizon, gradient, vignette, or under-foot ambient occlusion), even shadowless neutral-frontal illumination across all 3 panels, true natural skin warmth and identical skin luminance/hue across close-up, front, and side panels (never cool-shifted, washed out, or darker on full-body panels), zero harsh directional face shadow, zero cast floor shadow or colour spill onto gray field"
```
And replace the closing tail of `"never"` (`"cast floor shadow","text","labels","props","extra characters"]`) with:
```json
"cast floor shadow","backdrop seam or horizon","gradient or vignette","cool-shifted or uneven skin tone across panels","text","labels","props","extra characters"]
```
- **De-duplication / bloat control:** Replaces existing `background` string in-place and adds 3 concise exclusion tokens to `never` instead of importing Castkit's 5-paragraph Photoreal Flat Close. Net added size: 0 lines / +33 words.
- **App-level:** Template-only if Step 2 Character JSON is stored in application code/prompts; otherwise none — workflow text only.
- **Risk / conflict check:** Keeps `<casting ground>` verbatim prefix so all 4 style files' `Casting Ground (Verbatim)` blocks remain authoritative without modification. **3-panel impact:** none (strengthens Gate 2 Checks 1 and 2 while keeping the exact 40/30/30 3-panel law untouched).
- **Acceptance check:** Inspect Step 2 Character JSON in `frame_house_step2_casting_world_variants.md` and verify `"background"` explicitly bans floor seam/horizon/gradient/vignette/AO and locks identical skin warmth/luminance across all 3 panels, and `"never"` includes the 3 new ban tokens.

---

Target marker: `<!-- SEGMENT: frame_house_step1_story_bible_beatsheet.md -->`

### Rank 5 — Verbatim Specification Format for Physical In-World Text & Garment/Prop Graphics — ADAPT

- **Source:** `castkit-v1` (Reading References: Text and graphics on garments — exact words in quotes plus shape, color, size, and placement) and `scenecraft-v1` (Writing rules: In-world text is a physical object described with exact words in quotes, language when non-English, material, color, and placement — never written as an exception inside the overlay line).
- **Gap in File 1:** Steps 2, 3, and 5 carry `no_text_rule` verbatim (`"Physical in-world text only where explicitly scripted verbatim"`), and `style-real-life-ad.md` strictly forbids distorted or invented label copy, yet File 1 never specifies how scripted physical text must be formatted in Step 1 handles/beats. Paraphrased descriptions ("a sign reading exit" or "logo on chest") cause AI gibberish or tempt writers to alter the verbatim `no_text_rule` string.
- **Why it earns its place:** Ensures physical signage, product packaging labels (`style-real-life-ad.md`), and garment prints survive cleanly from Step 1 through Steps 2, 3, and 5 without garbled glyphs or broken `no_text_rule` compliance.
- **Insertion point:** `<!-- SEGMENT: frame_house_step1_story_bible_beatsheet.md -->`, under `## Laws`, **insert-after** the final line (`Colour-script slots use exact tokens ... copies its palette verbatim.`).
- **EXACT CLAUSE FOR ANTIGRAVITY TO APPLY:**
```markdown
Physical in-world text (signage, packaging labels, garment prints) must be scripted inside the relevant handle or beat prose as exact words in `"double quotes"` with language (if non-English), material/colour, size, and physical placement — never paraphrased and never inserted as an exception inside verbatim `no_text_rule`.
```
- **De-duplication / bloat control:** Does not duplicate `no_text_rule`; defines the missing upstream syntax that `no_text_rule`'s `"explicitly scripted verbatim"` clause already points to. Net added size: +1 line / +35 words.
- **App-level:** none — workflow text only.
- **Risk / conflict check:** Reinforces byte-verbatim `no_text_rule` protection across Steps 2, 3, and 5 and `style-real-life-ad.md` label fidelity. **3-panel impact:** none.
- **Acceptance check:** Run Step 1 on a `style-real-life-ad.md` brief with a labelled product prop and verify the prop handle contains `"exact label string"` + language/material/colour/size/placement while `no_text_rule` remains byte-identical in Steps 2–5.

---

Target marker: `<!-- SEGMENT: frame_house_step2_casting_world_variants.md -->`

### Rank 6 — Dead-On Orthographic Squareness Lock (Anti-Contrapposto / Anti-Turn) on Step 2 `left_40` & `center_30` — ADAPT

- **Source:** `castkit-v1` (Station 4 — Orientation lock: shoulders and hips squared and level to lens, feet parallel, even weight across both feet, both ears equally visible on face close-up; explicit ban on 3/4 turn, torso twist, contrapposto, hip-shift, or head tilt).
- **Gap in File 1:** In `<!-- SEGMENT: frame_house_step2_casting_world_variants.md -->` (`## Skeletons` -> Character JSON), `center_30` only specifies `"straight neutral posture"` and `never` only bans `"three-quarter turn in side panel"`. Photoreal generators routinely default to a flattering 15–30° angled contrapposto stance in `center_30` and slight head tilt in `left_40`, foreshortening shoulder width, hiding one side of base wardrobe, and causing `PANEL-STATE` Gate 2 failures.
- **Why it earns its place:** Directly closes a frequent orthographic failure mode on full-body front and face close-up panels, making `var1` a truer proportion/wardrobe anchor for Step 3 Outfit sheets and Step 5 shots.
- **Insertion point:** `<!-- SEGMENT: frame_house_step2_casting_world_variants.md -->`, under `## Skeletons` -> `Character:` JSON, **replace** `"left_40"` and `"center_30"` strings inside `"panels"`, and **replace** `"three-quarter turn in side panel"` inside `"never"` (disjoint from Rank 4's `"never"` tail edit).
- **EXACT CLAUSE FOR ANTIGRAVITY TO APPLY:**
```json
"left_40":"dead-on front head-and-shoulders close-up, head squared and level with both ears equally visible and zero tilt or turn, neutral relaxed expression, eye-level, sharp facial geometry, skin pores/marks/freckles/scars, eyebrows, hairline, ears, neck, and collar","center_30":"full-body front head-to-toe uncropped, dead-on orthographic stance with shoulders and hips squared level to camera, feet parallel with even weight on both feet, arms relaxed at sides with natural open-fingered hands visible, full silhouette, base wardrobe front, and footwear"
```
And replace `"three-quarter turn in side panel"` inside `"never"` with:
```json
"three-quarter turn in any panel","head tilt or rotation","contrapposto or hip-shifted stance"
```
- **De-duplication / bloat control:** Tightens existing `left_40`, `center_30`, and `never` tokens in-place; Step 3 Outfit automatically inherits squared posture because its `slot_roles` already locks front posture to `slot_1`'s center panel. Net added size: 0 lines / +28 words.
- **App-level:** Template-only if Step 2 Character JSON is stored in application code/prompts; otherwise none — workflow text only.
- **Risk / conflict check:** Leaves `right_30` (true 90-degree side profile) completely intact and preserves every existing panel proportion and rule. **3-panel impact:** none (strictly strengthens Gate 2 Check 1 & Check 3 compliance without modifying the 3-panel law).
- **Acceptance check:** Inspect Step 2 Character JSON and verify `left_40` specifies squared level head with equal ears, `center_30` specifies squared level shoulders/hips and even-weight parallel feet, `right_30` is unchanged, and `"never"` bans `"three-quarter turn in any panel"` plus contrapposto/head tilt.

---

Target marker: `<!-- SEGMENT: frame_house_step1_story_bible_beatsheet.md -->`

### Rank 7 — Fixed Anatomical-Landmark, Side, and Size Anchoring for Permanent Identity Markers — ADAPT

- **Source:** `castkit-v1` (Station 0/1 & Repair Pass: "Every identity marker with exact placement against a fixed anatomical landmark — placement, size, orientation, color, finish"; "Marker in the wrong place -> Not anchored to a fixed anatomical landmark").
- **Gap in File 1:** `<!-- SEGMENT: frame_house_step1_story_bible_beatsheet.md -->` (`## Output Skeleton` -> `4. ## Character Inventory`) specifies `never_drift (2-4 specific physical drift bans)`, and Step 2 checks matching marks across all 3 panels, but Step 1 does not require scars, moles, piercings, tattoos, or birthmarks to be anchored to a fixed anatomical landmark, left/right side, and `cm`/`mm` size. Unanchored marks frequently mirror left-to-right or drop out between `left_40` front close-up and `right_30` 90-degree side profile.
- **Why it earns its place:** Gives Step 2, Step 3, and Step 5 unambiguous coordinate truth for permanent marks, directly reducing cross-panel and cross-step `ID-DRIFT`.
- **Insertion point:** `<!-- SEGMENT: frame_house_step1_story_bible_beatsheet.md -->`, under `## Output Skeleton (exact headings)` -> `4. ## Character Inventory`, **replace** the parenthetical `(2-4 specific physical drift bans)` immediately after `never_drift` (disjoint from Rank 2's appended field).
- **EXACT CLAUSE FOR ANTIGRAVITY TO APPLY:**
```markdown
(2-4 specific physical drift bans; anchor any permanent scar, mole, piercing, or tattoo to a fixed anatomical landmark, left/right side, and cm/mm size)
```
- **De-duplication / bloat control:** Inline expansion of existing `never_drift` parenthetical; zero new columns or sections. Net added size: 0 lines / +16 words.
- **App-level:** none — workflow text only.
- **Risk / conflict check:** Uses File 1's existing metric (`cm`/`mm`) convention and feeds Step 2/3/5 verbatim `never_drift` pass-through seamlessly. **3-panel impact:** none (improves cross-panel mark reconciliation on `left_40` vs `right_30`).
- **Acceptance check:** Run Step 1 for a character with a facial scar or piercing and verify `never_drift` cites exact anatomical landmark, left/right side, and metric size (e.g., `15 mm pale scar above left eyebrow arch`).

---

Target marker: `<!-- SEGMENT: frame_house_step3_chosen_world_sheets.md -->`

### Rank 8 — Muscle-Geometry Expression Direction (No Emotion Labels) on Step 3 ActionSheets — ADAPT

- **Source:** `castkit-v1` (Station 1 — Expression sets: "Describe muscles, never the emotion word: 'brows drawn together and down at the inner ends, upper lids lowered a fraction, mouth corners pressed level, jaw set'").
- **Gap in File 1:** In `<!-- SEGMENT: frame_house_step3_chosen_world_sheets.md -->` (`## Skeletons` -> `Action` JSON), `panels.right` currently reads `"<exact extreme close-up expression preserving slot_1 left-panel facial geometry, skin pores, marks, and hairline>"`. Prompting extreme expressions with abstract emotion words ("furious", "terrified", "devastated") regularly pushes image models into caricatured bone-structure distortion and `ID-DRIFT`.
- **Why it earns its place:** `ActionSheet Y` exists specifically for extreme expressions, where identity drift risk is highest; observable facial-muscle cues deliver intense emotion while keeping locked skull/jaw/eye geometry intact.
- **Insertion point:** `<!-- SEGMENT: frame_house_step3_chosen_world_sheets.md -->`, under `## Skeletons` -> `Action:` JSON, **replace** the `"right"` value inside `"panels"`.
- **EXACT CLAUSE FOR ANTIGRAVITY TO APPLY:**
```json
"right":"<extreme close-up expression written as observable facial muscle positions (brows, eyelids, nostrils, jaw, mouth corners — never abstract emotion words) preserving slot_1 left-panel facial geometry, skin pores, marks, and hairline>"
```
- **De-duplication / bloat control:** Single inline replacement inside existing Step 3 `Action` JSON; zero new fields or lines. Net added size: 0 lines / +15 words.
- **App-level:** none — workflow text only.
- **Risk / conflict check:** Zero conflict with Step 3 `Action` 2-panel 50/50 law or `slot_1` firewall. **3-panel impact:** none (preserves `var1` left-panel facial lock on downstream ActionSheets).
- **Acceptance check:** Generate a Step 3 `Action` JSON for an `ActionSheet Y` beat and verify `panels.right` describes concrete brow/eyelid/jaw/mouth muscle geometry with zero abstract emotion adjectives.

---

Target marker: `<!-- SEGMENT: frame_house_step1_story_bible_beatsheet.md -->`

### Rank 9 — Physical Lighting Notation (Direction, Quality, Temperature, Falloff; Zero Fixture Jargon) — ADAPT

- **Source:** `scenecraft-v1` (Light: write light strictly by direction relative to camera, quality, temperature, and falloff — never studio/cinema equipment fixture names; every colour accent must trace to an in-frame surface or physical light source).
- **Gap in File 1:** `<!-- SEGMENT: frame_house_step1_story_bible_beatsheet.md -->` (`## Output Skeleton` -> `3. ## Beat Sheet`) asks only for `Colour/Light [cs-slot]: palette | time+light direction`, and Step 2 Location carries `light_air: "<cs-slot+time>"`. Neither forbids cinema/studio equipment names ("softbox", "HMI", "Kino Flo", "LED panel") nor specifies quality/temperature/falloff, which can cause literal studio rigs to hallucinate into frame (`BG-COMPETE`/`STYLE-TIER-BREAK`) or cause inconsistent light quality across consecutive beats.
- **Why it earns its place:** Standardises lighting prose upstream in Step 1 so Step 2 locations, Step 3 2x2 grids, and Step 5 video prompts receive concrete, physically renderable light cues with zero studio-gear leakage.
- **Insertion point:** `<!-- SEGMENT: frame_house_step1_story_bible_beatsheet.md -->`, under `## Laws`, **insert-after** the Rank 5 in-world text line (or directly after the `Colour-script slots use exact tokens ...` line if applied independently).
- **EXACT CLAUSE FOR ANTIGRAVITY TO APPLY:**
```markdown
Beat lighting specifies direction relative to camera, quality (hard/soft/raking), temperature, and falloff — never studio or cinema fixture names; tie every colour accent to a visible surface or physical light source.
```
- **De-duplication / bloat control:** Complements `cs-slot` palette selection without repeating style-specific looks from `style-*.md`. Net added size: +1 line / +27 words.
- **App-level:** none — workflow text only.
- **Risk / conflict check:** Compatible with all 4 styles (including `style-tv-show.md` even set light and `style-iphone.md` available mixed light, since it governs *how* light is described rather than mandating moody contrast). **3-panel impact:** none (applies to scene beat lighting only, never neutral-gray casting grounds).
- **Acceptance check:** Inspect any Step 1 Beat Sheet `Colour/Light` column and verify each beat states direction, quality, temperature, and falloff with zero studio lighting fixture names.

## 5. Reject log

| Candidate | Source REF | Reason |
|---|---|---|
| Headless 3-panel layout (headless front / full rear / tight face) & Variant A/B headless cuts | `castkit-v1` | Conflicts with File 1 3-panel character-sheet law (40% front close-up / 30% full front / 30% true 90-degree side profile). |
| 6-panel character sheet option (3x2 grid) | `castkit-v1` | Conflicts with File 1 3-panel law and native 1K (1024px) pixel budget. |
| 5-station sequential character build & versioned re-locks (`lock-01`, `lock-02`) | `castkit-v1` | Conflicts with File 1 x1 single-pass Step 2 + Step 3 architecture; bloat. |
| Render fork (Photoreal vs Animated) & animated style locks | `castkit-v1` | Wrong medium / track — File 1 Track Guard enforces `LIVE ACTION` only and stops on mixed track. |
| Tool fork (Nano Banana Pro / GPT-2 / Soul Cinema exploratory test pass) | `castkit-v1` | Conflicts with File 1 x1 single-variant law (zero exploratory variant pools) and model-agnostic Flow Contract. |
| Flattering ceiling / doll-coded photoreal ("no blemishes, acne, or rough pores") | `castkit-v1` | Conflicts with File 1 unretouched photoreal & lived-in realism rules (`style-cinematic.md`, `style-iphone.md`). |
| Age-blind character rule (banning age words/numbers) | `castkit-v1`, `scenecraft-v1` | Conflicts with File 1 — Gate 2, Step 3 Prop/Outfit sheets, and `ID-DRIFT` explicitly lock and verify character/hand `age`. |
| Invisible mannequin plate repair pass | `castkit-v1` | Bloat; conflicts with Step 3 canonical asset set and Core-Fix `one_change` routing. |
| Chat-first Pre-prompt check, text-only outfit proposal, fenced prompt blocks, no-negative-block rule | `castkit-v1`, `scenecraft-v1` | Conflicts with File 1 Flow Contract (raw valid JSON, zero fences, explicit `never` array, Gate 1–4 approvals). |
| Material override rule for third-party garment reference swaps | `castkit-v1` | Wrong workflow model — Step 3 attaches locked project sheets via `slot_roles`, not external garment swaps. |
| General "prompt economy" prose rule (don't re-describe reference contents) | `castkit-v1`, `scenecraft-v1` | Already covered by 12–25 word handles + risks weakening File 1's mandatory verbatim `never_drift` repetition. |
| 5-paragraph unlabeled cinematographer prose structure | `scenecraft-v1` | Conflicts with File 1 JSON skeletons in Steps 2–3 and structured `prompt.txt` sections in Step 5. |
| Vintage anamorphic default lens, heavy film grain & low-macro/high-micro film finish | `scenecraft-v1` | Conflicts with File 1 multi-style architecture (would break `style-iphone.md`, `style-real-life-ad.md`, and `style-tv-show.md`). |
| Full-frame atmosphere ban on fog, haze, and volumetric light shafts | `scenecraft-v1` | Conflicts with File 1 (`style-cinematic.md` explicitly allows "dust in the key-light shaft"; Step 2 world axis includes `atmospheric-haze`). |
| Theatrical night doctrine (near-black exterior, hard practicals only, no ambient lift) | `scenecraft-v1` | Conflicts with `style-tv-show.md` (bright even broadcast evening) and `style-iphone.md` (computational lifted HDR shadows). |
| 7 scene Registers & Nano Banana / Seedream model-specific prompt routing | `scenecraft-v1` | Conflicts with File 1 style-file locks and Step 5 explicit 5-field generator spec. |
| Universal 0–100% thirds grid, mandatory foreground mass & anti-row figure staging | `scenecraft-v1` | Marginal bloat; conflicts with broadcast TV two-shots (`style-tv-show.md`) and candid handheld framing (`style-iphone.md`). |
| Single-file installable `SKILL.md` output, interactive multi-step interview & `[TBD]` stops | `story-bible-builder` | Conflicts with File 1 split production step files and single-chat Step 1 -> Gate 1 execution. |
| Series-scale worldbuilding (Factions, multi-era Timelines, Structural Engines, Backstory essays, Suno voice) | `story-bible-builder` | Bloat / wrong scope for File 1's default 30s live-action beat-sheet production pipeline. |
| Standalone Ensemble Dynamics section in Story Bible | `story-bible-builder` | Marginal bloat for 30s default runtime; beat-level interaction already lives in Beat Sheet `Action` and `Dialogue/Audio`. |

## 6. Application order for Antigravity

Apply the 9 clauses in this exact sequence to avoid substring collisions and satisfy producer-before-consumer dependencies:

1. **`<!-- SEGMENT: frame_house_step1_story_bible_beatsheet.md -->` — Apply Rank 2** (`4. ## Character Inventory`: append `|performance_lock (...)`). *Prerequisite for Rank 3.*
2. **`<!-- SEGMENT: frame_house_step1_story_bible_beatsheet.md -->` — Apply Rank 7** (`4. ## Character Inventory`: expand `never_drift` parenthetical with anatomical-landmark/side/size rule). *Apply after Rank 2 on the same line (disjoint substrings).*
3. **`<!-- SEGMENT: frame_house_step1_story_bible_beatsheet.md -->` — Apply Rank 5** (`## Laws`: insert physical in-world text syntax sentence after the `cs-slot` law).
4. **`<!-- SEGMENT: frame_house_step1_story_bible_beatsheet.md -->` — Apply Rank 9** (`## Laws`: insert physical lighting notation sentence immediately after Rank 5).
5. **`<!-- SEGMENT: frame_house_step2_casting_world_variants.md -->` — Apply Rank 4** (`## Skeletons` -> `Character:` JSON: replace `"background"` and append 3 flat-field/skin-parity tokens to `"never"`).
6. **`<!-- SEGMENT: frame_house_step2_casting_world_variants.md -->` — Apply Rank 6** (`## Skeletons` -> `Character:` JSON: update `"left_40"`, `"center_30"`, and replace `"three-quarter turn in side panel"` in `"never"`). *Apply after Rank 4 on the same JSON block (disjoint substrings).*
7. **`<!-- SEGMENT: frame_house_step3_chosen_world_sheets.md -->` — Apply Rank 8** (`## Skeletons` -> `Action:` JSON: replace `panels.right` value with muscle-geometry wording).
8. **`<!-- SEGMENT: frame_house_step5_video_prompt_forge.md -->` — Apply Rank 1** (`## Segment Files`: insert `Scene re-grounding` line immediately after `prompt.txt:`).
9. **`<!-- SEGMENT: frame_house_step5_video_prompt_forge.md -->` — Apply Rank 3** (`## Segment Files`: insert `Performance lock binding` line immediately after `readme.md:`). *Depends on Step 1 (Rank 2) being applied first.*

### Final verification checklist after applying all 9 clauses
- **SEGMENT markers preserved:** All 10 existing `<!-- SEGMENT: ... -->` / `<!-- /SEGMENT: ... -->` pairs remain byte-identical; zero new segments added; `frame_house_router.md`, `frame_house_step4_prompt_pack.md`, `frame_house_reference_core_fix_codes.md`, and all 4 `style-*.md` segments remain completely untouched.
- **3-panel character-sheet law untouched:** Left 40% front head-and-shoulders close-up, center 30% full-body front head-to-toe, right 30% full-body true 90-degree side profile head-to-toe; edge-to-edge, zero gutters/borders/labels, `Casting Ground (Verbatim)` intact, Gate 2 Checks 1–5 intact, and Step 4/5 `var1` retention untouched.
- **No duplicate clauses introduced:** Every clause maps 1:1 to a verified gap absent from Section 2; JSON validity verified on Step 2 `Character:` and Step 3 `Action:` skeletons.
- **Total net size change:** **+4 lines / +247 words** across the entire combined workflow (Step 1: +2 lines / +96 words; Step 2: 0 lines / +61 words; Step 3: 0 lines / +15 words; Step 5: +2 lines / +75 words).