# Frame House LIVE ACTION — Workflow Audit Feedback

> **Antigravity Application Rule:** Preserve all `<!-- SEGMENT: <filename> -->` and `<!-- /SEGMENT: <filename> -->` markers verbatim when applying any replacement or addition below. Do not rename, strip, or merge segment markers.

---

## P0 — Fatal Blockers (Stop-the-Line Breaks)

### P0-1. Missing Verbatim Lock Blocks & Legacy Keyframe Pipeline Contamination (All 4 Style Segments)
- **Segments:** `style-cinematic.md`, `style-iphone.md`, `style-real-life-ad.md`, `style-tv-show.md`
- **Problem:** Step 1 (`frame_house_step1_story_bible_beatsheet.md`) hard-stops unless the style file supplies four exact verbatim artifacts: (1) a `Capture & Look Lock` string, (2) `cs-slot` palette tokens, (3) a `Casting Ground` block, and (4) a verbatim `camera_rig_lock`. None of the four style segments supply these blocks; they only list loose `Capture & Look Lock fields fed` bullets. In addition, all four style segments contain legacy 7-keyframe pipeline language (`seven hero keyframes (t=0,5,10,15,20,25,30)`, `Nano Banana 2.1`, `Mandatory Acting Pose Sheet plus per-frame acting_block`, `previous frame slot_2 continuity only`) that directly contradicts the active 5-step Frame House Live Action workflow (5s beats, Step 2 casting/world variants, Step 3 2x2 grids + `ActionSheet Y`-only action sheets, Step 5 video prompt forge).
- **Reason:** In a fresh session, Step 1 will immediately hard-stop on missing lock blocks, or—if the LLM improvises—downstream steps will drift between the legacy 7-keyframe model and the active 5-step manifest/grid pipeline.

#### Exact Verbatim Replacement/Addition — `style-cinematic.md`
Replace the `## Purpose / scope`, `## Capture & Look Lock fields fed`, `## Sheet / plate / frame implications`, and `## Acting / camera implications` sections with:
```markdown
## Purpose / scope
Feature-film live-action grammar for the 5-step Frame House LIVE ACTION pipeline (5s beats, Step 2 casting/world variants, Step 3 2x2 location/prop grids, Step 5 video prompt forge). Native 1K (1024px long edge), no upscaling. Real-world centimetre scale (`cm` and lead height, never head-units) for people, props, doors, and furniture.

## Capture & Look Lock (Verbatim)
`LIVE ACTION cinematic feature-film capture: full-frame 35mm wide / 50mm singles / 85mm close push, shallow-layered depth of field (subject sharp, background in readable layers, never uniform blur), single motivated key light with natural falloff and visible practical accents, coloured detailed shadows (never crushed black), fine film grain over detail, filmic contrast curve, restrained colour-script saturation, natural skin pores and fabric weave, lived-in asymmetrical wear, real-world cm scale, zero HDR/CGI sheen, zero teal-orange default, zero animation or illustration leak.`

## cs-slot Palette Tokens
- `cs-01`: Warm practical tungsten interior (amber key, muted ochre midtones, deep cool-slate shadow fill)
- `cs-02`: Overcast natural daylight (soft neutral-cool window key, desaturated earth midtones, gentle charcoal shadows)
- `cs-03`: Golden-hour low directional sun (warm raking key, dusty terracotta highlights, long blue-grey shadows)
- `cs-04`: Night practical/sodium exterior (motivated streetlamp/shopfront pools, deep indigo ambient, preserved shadow detail)

## Casting Ground (Verbatim)
`Unretouched live-action casting-tape still on a matte neutral gray cyclorama, soft motivated key light with natural falloff, locked 50mm or 85mm full-frame portrait optics, natural skin micro-texture and pores, real fabric drape, standing straight neutral front-facing, real-world cm height anchor.`

## camera_rig_lock (Verbatim)
`Full-frame cinema camera on tripod, dolly, or weighted shoulder rig; motivated camera movement only (dolly with approach, pan with gaze) or deliberate locked-off frame; intentional headroom; zero unmotivated crane/drone sweeps, zero gimbal-float AI drift, zero handheld phone jitter.`

## Sheet, Grid & Beat Implications
Character/outfit sheets use the Casting Ground block to anchor photoreal identity without mood lighting. Location 2x2 grids and hero furniture/prop sheets lock the chosen world's motivated key-light direction and lived-in tells. ActionSheets are generated only when Step 1 marks `ActionSheet Y` (extreme expression or acrobatic pose); otherwise performance lives in Step 5 timed beat prose (restrained subtext: breath, eye flicks, weight shift, hand tension).
```

#### Exact Verbatim Replacement/Addition — `style-iphone.md`
Replace the `## Purpose / scope`, `## Capture & Look Lock fields fed`, `## Sheet / plate / frame implications`, and `## Acting / camera implications` sections with:
```markdown
## Purpose / scope
Shot-on-phone live-action grammar for the 5-step Frame House LIVE ACTION pipeline (5s beats, Step 2 casting/world variants, Step 3 2x2 location/prop grids, Step 5 video prompt forge). Native 1K (1024px long edge), no upscaling. Real-world centimetre scale (`cm` and lead height, never head-units). No baked subtitles or on-screen text unless explicitly scripted verbatim.

## Capture & Look Lock (Verbatim)
`LIVE ACTION shot-on-iPhone capture: 24-28mm equivalent wide phone main-camera optics, deep front-to-back focus with slight wide-angle edge stretch, available light only with mixed colour temperatures kept raw, phone auto-exposure prioritizing faces with blown windows/sky, computational HDR lifted shadows, visible sharpening halos and low-light sensor noise (zero film grain), saturated everyday phone colour with slightly warm skin, unstyled lived-in clutter, real-world cm scale, zero large-format bokeh, zero studio lighting, zero animation or CGI leak.`

## cs-slot Palette Tokens
- `cs-01`: Mixed indoor tube-light + window daylight (cool-white fluorescent overhead, blue-clipped window, warm everyday skin)
- `cs-02`: Bright outdoor midday phone HDR (high-key sunlit asphalt, saturated everyday colours, flat lifted shadows)
- `cs-03`: Dim evening practical interior (warm tungsten bulb, noisy low-light shadows, slight highlight clipping)
- `cs-04`: Street/night handheld (mixed neon/LED/headlight temperatures, visible sensor noise, raw ungraded contrast)

## Casting Ground (Verbatim)
`Unretouched live-action casting-tape still on a matte neutral gray cyclorama, soft motivated key light, locked 50mm neutral portrait optics for distortion-free identity truth (scene frames revert to 24-28mm phone optics), natural skin micro-texture and pores, real fabric drape, standing straight neutral front-facing, real-world cm height anchor.`

## camera_rig_lock (Verbatim)
`Handheld smartphone main camera (24-28mm equivalent) or propped-phone static angle; natural handheld micro-jitter and candid reframing corrections; imperfect lived-in headroom; zero dolly smoothness, zero gimbal-stabilized arcs, zero cinema crane/drone moves.`

## Sheet, Grid & Beat Implications
Character/outfit sheets use the Casting Ground block to anchor clean photoreal identity; scene locations and Step 5 video prompts apply the full iPhone computational/handheld finish. Location 2x2 grids preserve available light, mixed colour temperatures, and lived-in clutter across all four angles. ActionSheets are generated only when Step 1 marks `ActionSheet Y`; otherwise candid, unposed behaviour is directed in Step 5 beat prose.
```

#### Exact Verbatim Replacement/Addition — `style-real-life-ad.md`
Replace the `## Purpose / scope`, `## Capture & Look Lock fields fed`, `## Sheet / plate / frame implications`, and `## Acting / camera implications` sections with:
```markdown
## Purpose / scope
Commercial live-action grammar inside believable real life for the 5-step Frame House LIVE ACTION pipeline (5s beats, Step 2 casting/world variants, Step 3 2x2 location/prop grids, Step 5 video prompt forge, payoff/packshot on final beat). Native 1K (1024px long edge), no upscaling. Real-world centimetre scale (`cm` and lead height, never head-units), including exact product dimensions.

## Capture & Look Lock (Verbatim)
`LIVE ACTION real-life commercial capture: clean 50mm people / 85mm product close-up optics, moderate-shallow depth of field (subject and hero product tack-sharp, lived-in room readable behind), scene-motivated flattering key light plus clean dedicated product key with shaped highlights, bright tactile finish with high colour separation and exact brand palette (zero brand-colour drift), zero film grain, real skin pores/fabric weave/condensation, authentic inhabited room tells, real-world cm scale including product geometry, zero CGI sheen, zero studio void, zero animation leak.`

## cs-slot Palette Tokens
- `cs-01`: Bright morning kitchen/living daylight (clean crisp window key, warm neutral room tones, true-to-spec brand colour pop)
- `cs-02`: Warm afternoon retail/shopfront (flattering golden-neutral motivated light, rich tactile textures, protected label highlights)
- `cs-03`: Clean indoor practical evening (bright controlled household practicals, warm skin, high colour separation)
- `cs-04`: Hero packshot payoff (motivated table/counter key, crisp shaped packaging speculars, readable lived-in background bokeh)

## Casting Ground (Verbatim)
`Unretouched live-action casting-tape still on a matte neutral gray cyclorama, soft motivated key light, locked 50mm or 85mm commercial portrait optics, natural skin micro-texture and pores, real fabric drape, standing straight neutral front-facing, real-world cm height anchor.`

## camera_rig_lock (Verbatim)
`Precision commercial cinema rig on tripod, slider, or controlled dolly; deliberate push-in to product or scripted orbit only; locked clean framing for final packshot payoff; zero handheld phone jitter, zero unmotivated drone sweeps, zero cinematic gloom.`

## Sheet, Grid & Beat Implications
Hero product/prop 2x2 sheets are the geometry, label, colour, and `cm` truth anchor. Character/outfit sheets use the Casting Ground block with zero glamour retouch. Location 2x2 grids establish the lived-in room at locked light. ActionSheets are generated only when Step 1 marks `ActionSheet Y`; otherwise product-in-use tactics (reaching, pouring, tasting, offering) are directed in Step 5 beat prose.
```

#### Exact Verbatim Replacement/Addition — `style-tv-show.md`
Replace the `## Purpose / scope`, `## Capture & Look Lock fields fed`, `## Sheet / plate / frame implications`, and `## Acting / camera implications` sections with:
```markdown
## Purpose / scope
Broadcast episodic live-action grammar for the 5-step Frame House LIVE ACTION pipeline (5s beats, Step 2 casting/world variants, Step 3 2x2 location/prop grids, Step 5 video prompt forge). Repeatable standing set with consistent coverage. Native 1K (1024px long edge), no upscaling. Real-world centimetre scale (`cm` and lead height, never head-units), including standing-set dimensions.

## Capture & Look Lock (Verbatim)
`LIVE ACTION broadcast TV-show capture: 35-70mm broadcast zoom optics with repeatable coverage angles, moderate depth of field (faces sharp, standing set readable behind), bright even built-in broadcast set lighting (soft key, gentle fill, practicals always on, shallow soft shadows, faces readable from every angle), clean broadcast sensor finish with mild sharpening, zero film grain, consistent broadcast colour and exposure across all beats, television-clean natural skin with pores, inhabited standing-set continuity, real-world cm scale, zero cinematic gloom, zero handheld jitter, zero animation or CGI leak.`

## cs-slot Palette Tokens
- `cs-01`: Daytime standing-set interior (bright even set key, cool daylight window backing, consistent neutral broadcast balance)
- `cs-02`: Evening standing-set interior (warm-balanced even set key, practical lamps always on, dark window backing, no moody shadow crush)
- `cs-03`: Workplace/cafe broadcast interior (high-key overhead practicals, crisp colour separation, flattering even facial exposure)
- `cs-04`: Exterior daytime episodic (bright even daylight fill, clean broadcast contrast, consistent skin tones)

## Casting Ground (Verbatim)
`Unretouched live-action casting-tape still on a matte neutral gray cyclorama, even soft broadcast key and gentle fill, locked 50mm neutral portrait optics, natural television-clean skin with pores, real fabric drape, standing straight neutral front-facing, real-world cm height anchor.`

## camera_rig_lock (Verbatim)
`Multi-camera broadcast pedestal/tripod rig; stable locked framing with declared coverage cuts at beat boundaries (wide, two-shot, over-shoulder single, reaction close-up) and occasional gentle push-in on reaction; broadcast headroom; zero handheld jitter, zero sweeping dolly arcs, zero shallow-focus cinema singles.`

## Sheet, Grid & Beat Implications
Character/outfit sheets use the Casting Ground block and maintain episode wardrobe continuity unless a beat declares a change. Location 2x2 grids are standing-set masters with fixed furniture and persistent dressing. ActionSheets are generated only when Step 1 marks `ActionSheet Y`; otherwise coverage-led reactions and matched eyelines are directed in Step 5 beat prose.
```

---

### P0-2. `PENDING_TOOL_HASH` Deadlock Between Step 2/3 (LLM) and Step 4 (Deterministic Script)
- **Segment:** `frame_house_step4_prompt_pack.md`
- **Problem:** Router states that LLMs without code execution must write `PENDING_TOOL_HASH` for `style_lock_sha256` and never invent hashes. Step 2 Consolidation sets `PENDING_TOOL_HASH`, Step 3 never resolves it, and Step 4 Mechanical Gate #4 hard-stops on `PENDING_TOOL_HASH` (`4 style-lock byte+hash match, camera_rig_lock.txt byte match, PENDING_TOOL_HASH stops`). Because Step 4 is the first deterministic code step, every LLM-run pipeline deadlocks at Gate 4.
- **Exact Replacement Clause (replace Mechanical Gate #4 in `frame_house_step4_prompt_pack.md`):**
  ```markdown
  4 style-lock byte+hash match and camera_rig_lock.txt byte match: if input manifest.style_lock_sha256 is "PENDING_TOOL_HASH", Step 4 deterministic script MUST compute sha256(UTF-8 bytes of manifest.style_lock), write it to manifest.json and verify byte-equality with style-lock.txt; stop if a pre-existing non-placeholder hash mismatches or if "PENDING_TOOL_HASH" remains in the output zip.
  ```
- **Reason:** Resolves the producer/consumer deadlock while preserving the rule that LLMs never hallucinate hashes and the output zip never ships with an unresolved placeholder.

---

### P0-3. 14 of 16 Shared Core-Fix Codes Have No Definitions
- **Segment:** `frame_house_reference_core_fix_codes.md`
- **Problem:** Router designates `frame_house_reference_core_fix_codes.md` as the *only* active shared reference, yet 14 of the 16 codes are bare names with no definitions. In a fresh session, an LLM cannot reliably distinguish `GRAY-FIELD` from the intentional matte-gray casting cyclorama, or `STYLE-TIER-BREAK` from `MOTION-TIER-BREAK`.
- **Exact Replacement Clause (replace the first paragraph of `frame_house_reference_core_fix_codes.md`):**
  ```markdown
  - `FILE-1K`: raw generated asset is not 1024px on the long edge (deterministic 2x2 crops exempt).
  - `STYLE-LOCK-MISSING`: verbatim `style_lock` or `camera_rig_lock` omitted, paraphrased, or truncated.
  - `VAR-BASE-MISSING`: required `slot_1` locked reference sheet missing or swapped.
  - `STYLE-TIER-BREAK`: track/style realism violated (LIVE ACTION: CGI/plastic sheen, HDR halo, animation/illustration leak, or wrong lens/lighting grammar; ANIMATION: photoreal/3D leak).
  - `ID-DRIFT`: character face, age, hair, or body proportions drifted from locked casting sheet.
  - `GRAY-FIELD`: unlit flat gray void leaking into a *scene/location* frame (does not apply to the intentional Step 2/3 casting cyclorama).
  - `PANEL-STATE`: wrong pose, expression, or wardrobe state inside a 2-panel ActionSheet or beat frame.
  - `LABEL-TEXT`: unwanted quadrant labels, borders, gutters, or UI chrome rendered on a grid/sheet.
  - `BG-COMPETE`: background clutter, lighting, or framing competes with the primary subject/action.
  - `TEXT-ONSCREEN`: unscripted subtitles, captions, watermarks, or rendered lettering in frame (`no_text_rule` violation).
  - `WORLD-INCOHERENT`: location architecture, lighting direction, wear tier, or palette breaks chosen world rules.
  - `CROP-BLEED`: 2x2 grid crop shows border/gutter bleed or adjacent-quadrant spillover.
  - `HERO-GAP`: hero prop missing any of its 4 required crops (`01-identity`, `02-detail`, `03-reverse`, `04-scale-hand`).
  - `PACK-REF-BROKEN`: manifest path, beat reference, or zip asset missing, mismatched, or pointing to `archive/`.
  - `SEAM-DRIFT`: visual jump in identity, wardrobe, lighting, or geography across a Step 5 segment boundary.
  - `MOTION-TIER-BREAK`: video motion violates track/rig lock (LIVE ACTION: unmotivated crane/drone, AI float, CGI physics, or wrong rig grammar; ANIMATION: cadence/photoreal drift).
  ```
- **Reason:** Makes the shared reference self-contained and executable in any fresh session, and prevents false-positive `GRAY-FIELD` rejects on casting sheets.

---

## P1 — Cross-Segment Contradictions & Fresh-Session Gaps

### P1-1. Step 2 Character JSON Skeleton Omits `no_text_rule`
- **Segment:** `frame_house_step2_casting_world_variants.md`
- **Problem:** Step 2 Flow Contract scopes `no_text_rule` to `Scene JSON` only, and the Character skeleton omits `no_text_rule`, whereas Step 3 Outfit and Action skeletons both include it. Casting polaroids/tapes frequently hallucinate slate numbers or watermarks without `no_text_rule`.
- **Exact Replacement Clause (in `frame_house_step2_casting_world_variants.md` Flow Contract and Character Skeleton):**
  - Flow Contract: change `Scene JSON no_text_rule verbatim:` to `Every JSON no_text_rule verbatim:`
  - Character Skeleton: add `"no_text_rule":"NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim.",` before `"never"`.
- **Reason:** Closes a text-leak loophole on casting sheets and aligns Step 2 with Step 3.

### P1-2. Step 2 Casting Ground Hardcodes `50mm or 85mm`, Contradicting `style-iphone.md` (24–28mm) and `style-tv-show.md` (35–70mm)
- **Segment:** `frame_house_step2_casting_world_variants.md`
- **Problem:** Variant Axes states `casting ground (... locked 50mm or 85mm per style file ...)`, which conflicts with non-50/85mm scene styles unless explicitly sourced from the style file's `Casting Ground` block.
- **Exact Replacement Clause (in `frame_house_step2_casting_world_variants.md` Variant Axes):**
  Replace `casting ground (unretouched casting-tape/studio polaroid, matte neutral gray cyclorama, soft motivated key, locked 50mm or 85mm per style file, natural skin micro-texture, real drape, height cm)` with:
  ```markdown
  casting ground (verbatim `Casting Ground` block from style file — neutral photoreal identity capture decoupled from scene-frame optics, height in cm)
  ```
- **Reason:** Eliminates cross-segment lens contradiction and makes the style file the single source of truth for casting ground.

### P1-3. Step 3 `manifest.json` Registration Mapping Ambiguity (`furniture`, `outfits`, `non_hero_props`)
- **Segment:** `frame_house_step3_chosen_world_sheets.md`
- **Problem:** Step 3 saves furniture to `location/furn-<slug>-detail.png` and outfits/actions to `character/`, but does not explicitly map which `manifest.json` arrays (`assets.furniture[]`, `assets.characters[]`, `beats[].characters[]`) receive them, nor the exact string format for `beats[].non_hero_props[]`. Step 4's deterministic resolver depends on exact array placement.
- **Exact Addition Clause (append to `## Execution, Crop, Plan, Manifest` in `frame_house_step3_chosen_world_sheets.md`):**
  ```markdown
  Manifest mapping: register `location/loc-<slug>-01..04.png` in `assets.locations[]`; `location/furn-<slug>-detail.png` in `assets.furniture[]` and `beats[].furniture[]`; `character/char-<slug>-outfit-<state>.png` in `assets.characters[]` and `beats[].characters[]`; `character/act-char-<slug>-beat<NN>.png` in `assets.characters[]` and `beats[].action_sheets[]`; `props/prop-<slug>-01..04.png` in `assets.props[]` and `beats[].hero_props[]`; `non-generator-ref/plan-loc-<slug>.png` in `assets.plans[]`; `beats[].non_hero_props[]` stores bare `<prop-slug>` ids (Step 4 renders `"<id> (non-hero, text-only)"`).
  ```
- **Reason:** Guarantees deterministic producer/consumer alignment between Step 3 manifest consolidation and Step 4 prompt pack resolution.

### P1-4. `cs-slot` Token Convention Undefined in Step 1
- **Segment:** `frame_house_step1_story_bible_beatsheet.md`
- **Problem:** Step 1 requires `cs-slot palette tokens` and uses `[cs-slot]` in the Beat Sheet, but never defines the token format (`cs-01`..`cs-04`) or selection rule.
- **Exact Addition Clause (append to `## Laws` in `frame_house_step1_story_bible_beatsheet.md`):**
  ```markdown
  Colour-script slots use exact tokens `cs-01`..`cs-04` supplied by the style file; each beat selects one `cs-slot` and copies its palette verbatim.
  ```
- **Reason:** Prevents fresh-session guesswork on colour-script slot naming.

### P1-5. Step 5 `prompt.txt` Avoid List Misses Style-Specific Never Rules & Packing Folder Ambiguity
- **Segment:** `frame_house_step5_video_prompt_forge.md`
- **Problem:** Step 5 hardcodes generic avoids (`AI gloss, unmotivated crane/drone, plastic skin, teal-orange over-grade`) without pulling the active style's Never list (e.g., no gimbal-smooth dolly in `style-iphone.md`; no handheld jitter in `style-tv-show.md`). Also, `One handoff zip seg-01..NN or root` is ambiguous for deterministic packaging.
- **Exact Replacement Clauses (in `frame_house_step5_video_prompt_forge.md`):**
  - Packing: replace `One handoff zip seg-01..NN or root.` with `One handoff zip with folders seg-01..seg-NN (use root only when total segments == 1).`
  - Segment Files `prompt.txt`: replace `avoid AI gloss, unmotivated crane/drone, plastic skin, teal-orange over-grade;` with `avoid AI gloss, unmotivated crane/drone, plastic skin, teal-orange over-grade, animation/CGI leak, plus all active style Never-list bans;`
- **Reason:** Prevents style-law regressions in video generation and removes packaging ambiguity.

---

## P2 — Live Action Native Laws & Hygiene

### P2-1. Track Header Case Mismatch on All 4 Style Files
- **Segments:** `style-cinematic.md`, `style-iphone.md`, `style-real-life-ad.md`, `style-tv-show.md`
- **Problem:** Router enforces `Step/style/manifest share track LIVE ACTION; opposite-track stops`, but all 4 style files use Title Case `# Frame House Live Action — Style: ...` instead of uppercase `LIVE ACTION`.
- **Exact Replacement Clause (Line 1 of each style file):**
  - `# Frame House LIVE ACTION — Style: Cinematic`
  - `# Frame House LIVE ACTION — Style: iPhone`
  - `# Frame House LIVE ACTION — Style: Real-Life Ad`
  - `# Frame House LIVE ACTION — Style: TV Show`
- **Reason:** Eliminates false-positive track-guard stops in strict fresh-session checks.

### P2-2. Hardcoded Language Rule in Reusable Style File
- **Segment:** `style-iphone.md`
- **Problem:** `Purpose / scope` hardcodes `Dialogue: Bangla with English gloss in the interval sheet/review only; no baked subtitles in frames.` Language belongs in the Story Brief / Step 1, not a reusable visual style file.
- **Exact Replacement Clause:** Already stripped in P0-1's replacement for `style-iphone.md` (`No baked subtitles or on-screen text unless explicitly scripted verbatim.`).
- **Reason:** Keeps style files project-agnostic and reusable across any language.

### P2-3. Missing `cm` Scale Enforcement on Hero Furniture
- **Segments:** `frame_house_step1_story_bible_beatsheet.md`, `frame_house_step3_chosen_world_sheets.md`
- **Problem:** Live Action native law requires real-world `cm` scale for people, props, doors, and furniture, but Step 1 Hero Furniture Inventory (`handle+exact counts`) and Step 3 Furniture skeleton (`"subject":"<handle+counts>"`) omit `cm` dimensions.
- **Exact Replacement Clauses:**
  - `frame_house_step1_story_bible_beatsheet.md` item 7: `7. ## Hero Furniture Inventory if any — furn id|location_id|handle+exact counts+cm dimensions|source_crop.`
  - `frame_house_step3_chosen_world_sheets.md` Furniture skeleton: `"subject":"<handle+counts+cm dimensions>"`
- **Reason:** Closes a scale-drift gap on close-up hero furniture.

---

## Per-Segment Verdict

| Segment | Verdict | Notes |
| :--- | :--- | :--- |
| `frame_house_router.md` | **pass** | Clear routing, flow contract, and track guard; aligns cleanly once style headers use `LIVE ACTION`. |
| `frame_house_step1_story_bible_beatsheet.md` | **thin** | Strong structure and laws, but needs `cs-slot` token definition (P1-4) and furniture `cm` dimensions (P2-3). |
| `frame_house_step2_casting_world_variants.md` | **thin** | Solid variant axes and manifest schema, but Character skeleton lacks `no_text_rule` (P1-1) and casting lens rule contradicts non-50/85mm styles (P1-2). |
| `frame_house_step3_chosen_world_sheets.md` | **thin** | Complete skeletons and filenames, but needs explicit `manifest.json` array mapping (P1-3) and furniture `cm` dimensions (P2-3). |
| `frame_house_step4_prompt_pack.md` | **fail** | Hard-stops on `PENDING_TOOL_HASH` without computing/resolving it, deadlocking every LLM-run Step 2/3 pipeline (P0-2). |
| `frame_house_step5_video_prompt_forge.md` | **thin** | Clean packing/pruning and side-loop freeze, but needs style Never-list carry-through and unambiguous folder rule (P1-5). |
| `frame_house_reference_core_fix_codes.md` | **fail** | Only active shared reference, yet 14 of 16 codes are undefined—unusable in a fresh session (P0-3). |
| `style-cinematic.md` | **fail** | Missing all 4 Step 1 verbatim lock blocks; carries legacy 7-keyframe / Nano Banana / `acting_block` language (P0-1, P2-1). |
| `style-iphone.md` | **fail** | Missing all 4 Step 1 verbatim lock blocks; carries legacy 7-keyframe language and hardcoded Bangla dialogue rule (P0-1, P2-1, P2-2). |
| `style-real-life-ad.md` | **fail** | Missing all 4 Step 1 verbatim lock blocks; carries legacy 7-keyframe / Nano Banana / `acting_block` language (P0-1, P2-1). |
| `style-tv-show.md` | **fail** | Missing all 4 Step 1 verbatim lock blocks; carries legacy 7-keyframe / Nano Banana / `acting_block` language (P0-1, P2-1). |