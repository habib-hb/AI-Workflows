# FEEDBACK — Live Action Workflow Identity-Sufficiency Patch Spec

**Target file:** `workflow-live-action-combined.md`  
**Audit assessed:** `live-action-sufficiency-audit-2026-12-25.md` (Muse)  
**Owner binding (non-negotiable):** Every character base sheet (`char-<slug>-var1.png`) has **exact 3 panels** — **left 40% front close-up / center 30% full-body front / right 30% full-body 90-degree side profile**. No extra panels, no extra character sheet types, and no layout deviations.

---

## Ranked Findings (P0 / P1 / P2)

### P0-1 — Step 2 Character Spec Axes & Skeleton: Upgrade to 3-Panel Identity Sheet + Carry `never_drift` and Relative `scale_anchor` *(Coverage A)*

1. **Severity & Title:** **P0** — Step 2 Character Spec Axes & Skeleton: 3-Panel Layout (40/30/30) and Identity Lock Carry-Forward
2. **Location:** Inside `<!-- SEGMENT: frame_house_step2_casting_world_variants.md -->`
   - **Anchor A** (`## Single-Variant Spec Axes (x1)`):
     > `Characters: fixed pose/distance/expression/base wardrobe/scale/casting ground (verbatim `Casting Ground` block from style file — neutral photoreal identity capture decoupled from scene-frame optics, height in cm); generate 1x canonical casting plate directly from Step 1 `visual_handle` (zero A-D archetypes, zero alternatives).`
   - **Anchor B** (`## Skeletons` -> `Character:`):
     > `Character: {"asset":"char-<slug>-var1","style_lock":"<verbatim>","subject":"<handle>","scale_anchor":"<cm and lead height, never head-units>","pose_framing":"full-body front dead-on neutral centered","wardrobe":"<base handle>","background":"<casting ground>; flat shadowless frontal illumination, zero cast shadow or light bleed onto gray field","no_text_rule":"NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim.","never":["dynamic pose","angled camera","directional face shadow","cast floor shadow","text","labels","props","extra characters"]}`
3. **Why it fails / risks identity drift:** A single full-body front plate at 1024px leaves under ~80px for the face, omits side-profile nose/jaw/ear/hair-mass/posture truth, drops Step 1's `never_drift` bans, and actively blocks side profiles via `"angled camera"` in `never`. Its `"flat shadowless"` illumination also contradicts the style files' Casting Ground lighting.
4. **Exact replacement clauses:**

   *Clause A (replaces Anchor A):*
   ```markdown
   Characters: fixed 3-panel horizontal sheet (left 40% front head-and-shoulders close-up, center 30% full-body front head-to-toe, right 30% full-body true 90-degree side profile head-to-toe; edge-to-edge, zero gutters/borders/labels, identical subject/expression/base wardrobe/scale/even neutral-frontal casting illumination across all 3 panels; verbatim `Casting Ground` block from style file — neutral photoreal identity capture decoupled from scene-frame optics); carry Step 1 `visual_handle`, `scale_anchor` (`cm` plus relative delta vs lead), and `never_drift` physical bans verbatim; generate 1x canonical 3-panel casting sheet directly from Step 1 (zero A-D archetypes, zero alternatives).
   ```

   *Clause B (replaces Anchor B):*
   ```text
   Character: {"asset":"char-<slug>-var1","style_lock":"<verbatim>","subject":"<handle>","scale_anchor":"<height in cm; lead or +/-cm delta and eye/shoulder landmark vs lead, never head-units>","never_drift":["<2-4 specific physical drift bans verbatim from Step 1 Character Inventory>"],"layout":"horizontal 3-panel edge-to-edge strip (40% left, 30% center, 30% right), zero borders, zero gutters, zero labels, same subject/wardrobe/hair/lighting/neutral gray cyclorama across all 3 panels","panels":{"left_40":"dead-on front head-and-shoulders close-up, neutral relaxed expression, eye-level, sharp facial geometry, skin pores/marks/freckles/scars, eyebrows, hairline, ears, neck, and collar","center_30":"full-body front head-to-toe uncropped, straight neutral posture, arms relaxed at sides with natural open-fingered hands visible, full silhouette, base wardrobe front, and footwear","right_30":"full-body true 90-degree side profile head-to-toe uncropped, straight neutral posture, arms relaxed at sides, nose bridge/jaw/chin/ear profile, hair mass and back drape, posture, side wardrobe silhouette, and footwear profile"},"wardrobe":"<base handle>","background":"<casting ground>; even soft neutral-frontal illumination across all 3 panels, zero harsh directional face shadow, zero cast floor shadow or colour spill onto gray cyclorama","no_text_rule":"NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim.","never":["different person across panels","three-quarter turn in side panel","dynamic pose","non-neutral expression","hands hidden or melted","cropped head or feet","borders","gutters","panel bleed","beauty filter","harsh directional face shadow","cast floor shadow","text","labels","props","extra characters"]}
   ```

5. **Apply instruction:** Inside `<!-- SEGMENT: frame_house_step2_casting_world_variants.md -->` (keep both opening and closing SEGMENT markers intact), replace Anchor A with Clause A and replace Anchor B with Clause B.

---

### P0-2 — All 4 Style `Casting Ground (Verbatim)` Blocks: Bind 3-Panel Identity Truth & Harmonize Illumination *(Coverage B)*

1. **Severity & Title:** **P0** — Style Casting Ground Blocks: 3-Panel Cross-Panel Identity Binding Across All Four Styles
2. **Location:** `## Casting Ground (Verbatim)` inside four separate segments:
   - `<!-- SEGMENT: style-cinematic.md -->` — Anchor: `` `Unretouched live-action casting-tape still on a matte neutral gray cyclorama, soft motivated key light with natural falloff, locked 50mm or 85mm full-frame portrait optics, natural skin micro-texture and pores, real fabric drape, standing straight neutral front-facing, real-world cm height anchor.` ``
   - `<!-- SEGMENT: style-iphone.md -->` — Anchor: `` `Unretouched live-action casting-tape still on a matte neutral gray cyclorama, soft motivated key light, locked 50mm neutral portrait optics for distortion-free identity truth (scene frames revert to 24-28mm phone optics), natural skin micro-texture and pores, real fabric drape, standing straight neutral front-facing, real-world cm height anchor.` ``
   - `<!-- SEGMENT: style-real-life-ad.md -->` — Anchor: `` `Unretouched live-action casting-tape still on a matte neutral gray cyclorama, soft motivated key light, locked 50mm or 85mm commercial portrait optics, natural skin micro-texture and pores, real fabric drape, standing straight neutral front-facing, real-world cm height anchor.` ``
   - `<!-- SEGMENT: style-tv-show.md -->` — Anchor: `` `Unretouched live-action casting-tape still on a matte neutral gray cyclorama, even soft broadcast key and gentle fill, locked 50mm neutral portrait optics, natural television-clean skin with pores, real fabric drape, standing straight neutral front-facing, real-world cm height anchor.` ``
3. **Why it fails / risks identity drift:** All four style blocks prescribe a singular `"still"` and `"standing straight neutral front-facing"`, directly contradicting Step 2's 3-panel sheet and inviting the image generator to collapse back to one front view or morph the actor between panels. Three of the four also permit directional `"soft motivated key light"` falloff that obscures facial symmetry and clashes with neutral casting illumination.
4. **Exact replacement clauses:**

   *Inside `<!-- SEGMENT: style-cinematic.md -->`:*
   ```markdown
   `Unretouched live-action 3-panel horizontal casting sheet (left 40% front close-up, center 30% full-body front, right 30% full-body true 90-degree side profile; edge-to-edge, zero borders/gutters/labels) on a uniform matte neutral gray cyclorama, even soft neutral-frontal casting illumination with zero harsh directional face shadow or floor cast shadow, locked 50mm or 85mm full-frame portrait optics, identical person across all 3 panels (locked facial bone structure, age, skin micro-texture/pores/marks, hairline, hair mass, ear/nose/jaw profile, posture, and base fabric drape), zero beauty retouch, real-world cm height anchor.`
   ```

   *Inside `<!-- SEGMENT: style-iphone.md -->`:*
   ```markdown
   `Unretouched live-action 3-panel horizontal casting sheet (left 40% front close-up, center 30% full-body front, right 30% full-body true 90-degree side profile; edge-to-edge, zero borders/gutters/labels) on a uniform matte neutral gray cyclorama, even soft neutral-frontal casting illumination with zero harsh directional face shadow or floor cast shadow, locked 50mm neutral portrait optics for distortion-free identity truth (scene frames revert to 24-28mm phone optics), identical person across all 3 panels (locked facial bone structure, age, skin micro-texture/pores/marks, hairline, hair mass, ear/nose/jaw profile, posture, and base fabric drape), zero beauty retouch, real-world cm height anchor.`
   ```

   *Inside `<!-- SEGMENT: style-real-life-ad.md -->`:*
   ```markdown
   `Unretouched live-action 3-panel horizontal casting sheet (left 40% front close-up, center 30% full-body front, right 30% full-body true 90-degree side profile; edge-to-edge, zero borders/gutters/labels) on a uniform matte neutral gray cyclorama, even soft neutral-frontal casting illumination with zero harsh directional face shadow or floor cast shadow, locked 50mm or 85mm commercial portrait optics, identical person across all 3 panels (locked facial bone structure, age, skin micro-texture/pores/marks, hairline, hair mass, ear/nose/jaw profile, posture, and base fabric drape), zero glamour or beauty retouch, real-world cm height anchor.`
   ```

   *Inside `<!-- SEGMENT: style-tv-show.md -->`:*
   ```markdown
   `Unretouched live-action 3-panel horizontal casting sheet (left 40% front close-up, center 30% full-body front, right 30% full-body true 90-degree side profile; edge-to-edge, zero borders/gutters/labels) on a uniform matte neutral gray cyclorama, even soft broadcast frontal key and gentle fill with zero harsh directional face shadow or floor cast shadow, locked 50mm neutral portrait optics, identical person across all 3 panels (locked facial bone structure, age, television-clean skin with pores/marks, hairline, hair mass, ear/nose/jaw profile, posture, and base fabric drape), zero beauty retouch, real-world cm height anchor.`
   ```

5. **Apply instruction:** Replace the single backticked `Casting Ground (Verbatim)` line inside each of the four segments (`style-cinematic.md`, `style-iphone.md`, `style-real-life-ad.md`, `style-tv-show.md`) with its corresponding clause above, keeping all four pairs of SEGMENT markers intact.

---

### P0-3 — Gate 2 Identity Verification: Replace Subjective Criteria with Exact 5-Check Pass/Fail Gate *(Coverage C)*

1. **Severity & Title:** **P0** — Gate 2 Exact Pass/Fail Identity Criteria & Defect Routing
2. **Location:** Inside `<!-- SEGMENT: frame_house_step2_casting_world_variants.md -->`, `## Gate 2, Rejection, Manifest`
   - **Anchor:**
     > `Present each character (`var1`) and the single world (`world1`) individually for approve/reject. Criteria: unretouched photoreal/skin authenticity and casting likeness, style fidelity, emotional fit, world cohesion. WAIT FOR HABIB GATE 2 APPROVAL.`
     > `- Technical defect only: one x1 core-fix pass (never a new creative variant).`
     > `- Creative reject (any character or world): STOP immediately, archive rejected asset to `archive/rejected/`, and return to Step 1 to revise the handle or world brief. Never generate a second variant, shortlist, comparison set, or fallback set.`
3. **Why it fails / risks identity drift:** Current Gate 2 criteria are purely qualitative and do not verify 3-panel geometry, cross-panel same-person identity, true 90-degree profile truth, hand anatomy, or Step 1 `never_drift` compliance—letting drifted or broken casting sheets pass silently into Steps 3–5.
4. **Exact replacement clause:**
   ```markdown
   Present each character (`var1`) and the single world (`world1`) individually for approve/reject. Every character `var1` MUST pass all five Gate 2 checks before approval (any single FAIL blocks approval):
   1. **3-Panel Geometry & Cleanliness (PASS/FAIL):** exact 3 edge-to-edge horizontal panels (left 40% front head-and-shoulders close-up, center 30% full-body front head-to-toe uncropped, right 30% full-body true 90-degree side profile head-to-toe uncropped), native 1024px long edge, zero borders/gutters/labels/text, zero panel bleed, uniform matte neutral gray cyclorama and even frontal light across all 3 panels (FAIL -> `PANEL-LAYOUT`, `LABEL-TEXT`, `FILE-1K`, or `BG-COMPETE`).
   2. **Cross-Panel Identity Lock (PASS/FAIL):** all 3 panels depict the unmistakably identical person — matching face bone structure, age, skin tone/pores/marks, eyebrow/eye/nose/lip geometry, hairline/hair mass, ear shape, body build, and base wardrobe across close-up, front, and side (FAIL -> `ID-DRIFT`).
   3. **Profile, Pose & Hand Truth (PASS/FAIL):** right panel is a true 90-degree side profile (not 3/4), nose/chin/jawline/posture/rear hair drape reconcile physically with front and close-up panels, posture is straight/neutral, and visible hands have natural unmelted anatomy (FAIL -> `PANEL-STATE` or `STYLE-TIER-BREAK`).
   4. **Never-Drift, Scale & Realism Lock (PASS/FAIL):** all Step 1 `never_drift` traits are visibly honoured, body proportions match declared `cm` `scale_anchor` (and relative height vs lead), and skin/fabric are unretouched photoreal with zero beauty filter, CGI sheen, or mood shadow (FAIL -> `ID-DRIFT` or `STYLE-TIER-BREAK`).
   5. **World & Creative Fit (PASS/FAIL):** casting likeness and emotional fit match Step 1 Story Bible; `world1` holds chosen tier axes, style fidelity, and lived-in realism (world technical FAIL -> `WORLD-INCOHERENT` or `STYLE-TIER-BREAK`).
   WAIT FOR HABIB GATE 2 APPROVAL.
   - Technical defect only (fails checks 1–4 or world execution while creative casting/world direction is approved): one x1 core-fix pass using the exact defect code (never a new creative variant).
   - Creative reject (wrong casting archetype/emotional fit or wrong world direction): STOP immediately, archive rejected asset to `archive/rejected/`, and return to Step 1 to revise the handle or world brief. Never generate a second variant, shortlist, comparison set, or fallback set.
   ```
5. **Apply instruction:** Inside `<!-- SEGMENT: frame_house_step2_casting_world_variants.md -->` (preserve SEGMENT markers), replace the three-line Anchor block under `## Gate 2, Rejection, Manifest` with the clause above; leave the `Consolidation chat ...` paragraph below it untouched.

---

### P0-4 — Step 3 Outfit & Action Anchoring + Step 4 `var1` Propagation: Never Detach Identity from the 3-Panel Master *(Coverage D)*

1. **Severity & Title:** **P0** — Step 3 Outfit/Action 3-Panel Anchoring & Manifest/Step 4 `var1` Master Retention
2. **Location:**
   - Inside `<!-- SEGMENT: frame_house_step3_chosen_world_sheets.md -->`
     - **Anchor A** (`## Skeletons` -> `Outfit:` and `Action:` lines):
       > `Outfit: {"asset":"char-<slug>-outfit-<state>","style_lock":"<verbatim>","reference_slots":{"slot_1":"character/char-<slug>-var1.png"},"firewall":"face/hair/proportions/tier locked; ONLY wardrobe","pose_framing":"full-body front neutral","wardrobe":"<handle>","background":"<casting ground>","no_text_rule":"NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim.","never":["face change","dynamic pose","text"]}`
       > `Action: {"asset":"act-char-<slug>-beat<NN>","style_lock":"<verbatim>","reference_slots":{"slot_1":"<base|outfit path>"},"firewall":"identity locked; ONLY pose/expression","wardrobe":"<matching handle>","layout":"2-panel 50/50 zero gutter/labels","panels":{"left":"<exact pose>","right":"<exact expression>"},"no_text_rule":"NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim.","never":["gutters","labels","text","extra characters"]}`
     - **Anchor B** (`## Execution, Crop, Plan, Manifest` -> `Manifest mapping:`):
       > `` `character/char-<slug>-outfit-<state>.png` in `assets.characters[]` and `beats[].characters[]`; ``
   - Inside `<!-- SEGMENT: frame_house_step4_prompt_pack.md -->`
     - **Anchor C** (`## Pack` -> `Resolution:`):
       > `Resolution: loc->location_crops+furniture; char base->characters base; char state->outfit+action; hero prop->hero_props; non-hero->"<id> (non-hero, text-only)".`
3. **Why it fails / risks identity drift:** Putting `<base|outfit path>` in Action `slot_1` and resolving `char state->outfit+action` drops the 3-panel `var1` identity master on every non-base outfit beat, forcing extreme expressions and Step 5 video shots to copy a tiny full-front outfit face with zero side profile. Additionally, Outfit's `"background":"<casting ground>"` conflicts with the 3-panel Casting Ground (P0-2), and both skeletons omit `scale_anchor`, `never_drift`, and panel-specific `slot_roles`.
4. **Exact replacement clauses:**

   *Clause A (replaces Anchor A inside `frame_house_step3_chosen_world_sheets.md`):*
   ```text
   Outfit: {"asset":"char-<slug>-outfit-<state>","style_lock":"<verbatim>","reference_slots":{"slot_1":"character/char-<slug>-var1.png"},"slot_roles":"slot_1 is the 3-panel identity master: lock face geometry/skin marks/hairline to left close-up panel, front proportions/height/posture to center panel, and hair mass/build to right side panel; output a single full-body front plate changing ONLY wardrobe","scale_anchor":"<verbatim from Step 1/Step 2>","never_drift":["<verbatim from Step 1 Character Inventory>"],"firewall":"face/age/skin marks/hair/build/height/tier locked to slot_1; ONLY wardrobe changes","pose_framing":"single full-body front head-to-toe uncropped neutral straight standing, arms relaxed at sides with natural open-fingered hands visible","wardrobe":"<handle>","background":"uniform matte neutral gray cyclorama and even soft neutral-frontal casting illumination matching slot_1 optics (single full-body front frame only; do not repeat 3-panel layout)","no_text_rule":"NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim.","never":["face change","age or body shift","hair change","3-panel split","dynamic pose","cropped head or feet","cast floor shadow","text","labels"]}
   Action: {"asset":"act-char-<slug>-beat<NN>","style_lock":"<verbatim>","reference_slots":{"slot_1":"character/char-<slug>-var1.png","slot_2":"<character/char-<slug>-outfit-<state>.png|none>"},"slot_roles":"slot_1 (3-panel identity master) locks face geometry, skin marks, hair mass, and body proportions from close-up, front, and side panels; slot_2 (when present) locks non-base wardrobe only","scale_anchor":"<verbatim from Step 1/Step 2>","never_drift":["<verbatim from Step 1 Character Inventory>"],"firewall":"identity locked to slot_1 and wardrobe locked to slot_2 (or slot_1 base when slot_2 is none); ONLY pose and expression change","wardrobe":"<matching handle>","layout":"2-panel 50% left / 50% right edge-to-edge zero borders/gutters/labels","panels":{"left":"<exact extreme full/medium pose preserving slot_1 body proportions and side/front silhouette>","right":"<exact extreme close-up expression preserving slot_1 left-panel facial geometry, skin pores, marks, and hairline>"},"background":"uniform matte neutral gray cyclorama and even soft neutral-frontal casting illumination matching slot_1 (zero scene background or mood relighting)","no_text_rule":"NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim.","never":["face change","wardrobe drift","scene background","mood lighting","borders","gutters","labels","text","extra characters"]}
   ```

   *Clause B (replaces Anchor B inside `frame_house_step3_chosen_world_sheets.md`):*
   ```markdown
   `character/char-<slug>-var1.png` first in `beats[].characters[]` for every on-screen character (always retained even on non-base outfit beats); `character/char-<slug>-outfit-<state>.png` in `assets.characters[]` and appended after `var1` in `beats[].characters[]`;
   ```

   *Clause C (replaces Anchor C inside `frame_house_step4_prompt_pack.md`):*
   ```markdown
   Resolution: loc->location_crops+furniture; char base->characters base (`var1`); char state->base (`var1`)+outfit+action; hero prop->hero_props; non-hero->"<id> (non-hero, text-only)".
   ```

5. **Apply instruction:** Inside `<!-- SEGMENT: frame_house_step3_chosen_world_sheets.md -->`, replace Anchor A with Clause A and replace Anchor B with Clause B. Inside `<!-- SEGMENT: frame_house_step4_prompt_pack.md -->`, replace Anchor C with Clause C. Preserve all SEGMENT markers intact.

---

### P0-5 — Step 5 Panel-to-Shot Binding, Anti-Collage Guard & Exact Tiered Pruning Rules *(Coverage E)*

1. **Severity & Title:** **P0** — Step 5 3-Panel Reference Usage, Anti-Split-Screen Guard & Unambiguous Pruning Tiers
2. **Location:** Inside `<!-- SEGMENT: frame_house_step5_video_prompt_forge.md -->`
   - **Anchor A** (`## Packing and Pruning`):
     > `One handoff zip with folders seg-01..seg-NN (use root only when total segments == 1). Pack floor(max_duration/5) beats/segment, <5 incompatible. Prune priority last-frame, action/outfit/base, primary location, hero prop, secondary char, secondary crops; never drop first two, exceed stops. Tie tier2 entry>action>exit, tier4 identity>scale.`
   - **Anchor B** (`## Segment Files`, line 1):
     > `seg-01 01-=Image1. seg-0M 00-last-frame-from-seg-<MM>.png=Image1, 01-=Image2. Reference Index prints prefix+Image N. Assets 01-<basename> upload order.`
   - **Anchor C** (`## Segment Files`, `prompt.txt:` tail):
     > `Exit state; Avoid including "NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim.".`
3. **Why it fails / risks identity drift:** Without panel-level routing in the Reference Index, video generators either ignore the right side-profile / left close-up panel or copy the 3-panel split-screen and gray cyclorama into live shots. Lumping `action/outfit/base` into one flat Tier 2 also allows tight `max_ref_images` budgets to drop `var1` in favour of an outfit/action sheet or halt unnecessarily.
4. **Exact replacement clauses:**

   *Clause A (replaces Anchor A):*
   ```markdown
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
   ```

   *Clause B (replaces Anchor B):*
   ```markdown
   seg-01 01-=Image1. seg-0M 00-last-frame-from-seg-<MM>.png=Image1, 01-=Image2. Assets 01-<basename> upload order. Reference Index prints prefix + Image N + explicit usage role; for every attached 3-panel character sheet (`char-<slug>-var1.png`), Reference Index MUST bind panel usage verbatim:
   - `Left panel (40% close-up)` -> governs face geometry, age, skin pores/marks, hairline, eyes, neck, and collar on close-up, medium-close, reaction, and dialogue shots (and facial truth on all wider shots).
   - `Center panel (30% full-body front)` -> governs full-body silhouette, proportions, height (`scale_anchor`), front posture, and base front wardrobe on medium, two-shot, full-body front, and approach shots.
   - `Right panel (30% full-body side)` -> governs nose/jaw/ear profile, posture, rear hair mass/drape, and side garment silhouette on profile, over-shoulder, side-tracking, walk-past, and back-3/4 shots.
   - `Single-frame rule`: render one continuous live-action camera frame only; never copy the 3-panel split layout or neutral gray casting cyclorama into the scene.
   ```

   *Clause C (replaces Anchor C):*
   ```markdown
   Exit state; Avoid including 3-panel split-screen/collage layout, neutral gray casting cyclorama leak, and "NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim.".
   ```

5. **Apply instruction:** Inside `<!-- SEGMENT: frame_house_step5_video_prompt_forge.md -->` (preserve SEGMENT markers), replace Anchor A with Clause A, Anchor B with Clause B, and Anchor C with Clause C.

---

### P0-6 — Core-Fix Codes & Routing: Repair 3-Panel Identity Codes, Add `PANEL-LAYOUT`, and Fix Step 2 vs Step 3 `slot_1` Restoration Routing *(Coverage F)*

1. **Severity & Title:** **P0** — Core-Fix Codes Audit & Repair (`PANEL-LAYOUT`, Intra-Sheet `ID-DRIFT`, 3-Panel `PANEL-STATE`, and `slot_1` Restoration Routing)
2. **Location:** Inside `<!-- SEGMENT: frame_house_reference_core_fix_codes.md -->`
   - **Anchor A** (6 existing bullets to tighten):
     > `- `VAR-BASE-MISSING`: required `slot_1` locked reference sheet missing or swapped.`
     > `- `STYLE-TIER-BREAK`: track/style realism violated (LIVE ACTION: CGI/plastic sheen, HDR halo, animation/illustration leak, or wrong lens/lighting grammar; ANIMATION: photoreal/3D leak).`
     > `- `ID-DRIFT`: character face, age, hair, or body proportions drifted from locked casting sheet.`
     > `- `GRAY-FIELD`: unlit flat gray void leaking into a *scene/location* frame (does not apply to the intentional Step 2/3 casting cyclorama).`
     > `- `PANEL-STATE`: wrong pose, expression, or wardrobe state inside a 2-panel ActionSheet or beat frame.`
     > `- `BG-COMPETE`: background clutter, lighting, or framing competes with the primary subject/action.`
   - **Anchor B** (`## Routing` section):
     > `## Routing`
     > `Image codes: original full JSON preserved + defect_code/one_change/protected, slot1 locked reference; approved fix saved canonical filename, defective archive/rejected-fixes/. Deterministic FILE-1K/CROP-BLEED/HERO-GAP/PACK-REF-BROKEN: script/manifest/side-loop, never image regen. Video SEAM/MOTION/BG-COMPETE/TEXT-ONSCREEN: patch Step5 prompt, x1 Habib approval. Habib names code+target+one change+protected; one pass, no loops.`
3. **Why it fails / risks identity drift:** Existing `ID-DRIFT` and `PANEL-STATE` ignore intra-sheet 3-panel mismatches (e.g., 3/4 turn instead of true 90-degree side, or mismatched faces across panels), and no existing code routes uncropped 3-panel split/bleed errors (`CROP-BLEED` is locked to deterministic non-regen scripts, creating a deadlock—justifying the single new code `PANEL-LAYOUT`). Critically, `## Routing` does not distinguish Step 2 (where attaching the defective candidate in `slot_1` with `protected` panels is required to preserve the passing face) from Step 3 (where `slot_1` must stay the approved Step 2 master), causing core-fixes to either replace the actor or bake in drift.
4. **Exact replacement/insertion clauses:**

   *Clause A (replaces the 6 bullets in Anchor A and inserts `PANEL-LAYOUT` between `GRAY-FIELD` and `PANEL-STATE`; keep `FILE-1K`, `STYLE-LOCK-MISSING`, `LABEL-TEXT`, `TEXT-ONSCREEN`, `WORLD-INCOHERENT`, `CROP-BLEED`, `HERO-GAP`, `PACK-REF-BROKEN`, `SEAM-DRIFT`, `MOTION-TIER-BREAK` intact):*
   ```markdown
   - `VAR-BASE-MISSING`: required locked reference sheet missing or swapped (including missing 3-panel `var1` master in `slot_1` for Step 3 outfit/action/prop sheets, or missing outfit in `slot_2` on non-base ActionSheets).
   - `STYLE-TIER-BREAK`: track/style realism violated (LIVE ACTION: CGI/plastic sheen, beauty-filter skin smoothing, anatomical distortion such as melted fingers/ears, HDR halo, animation/illustration leak, or wrong lens/lighting grammar; ANIMATION: photoreal/3D leak).
   - `ID-DRIFT`: character face, age, skin marks, hair mass, body proportions, relative `cm` scale, or Step 1 `never_drift` traits drifted — either across panels within a Step 2 3-panel sheet (intra-sheet mismatch between close-up, front, and side) or away from the locked `var1` master in Step 3/5.
   - `GRAY-FIELD`: neutral gray casting cyclorama or 3-panel split-screen collage leaking into a scene, location, or Step 5 video frame (does not apply to the intentional Step 2/3 casting cyclorama).
   - `PANEL-LAYOUT`: wrong panel count, broken split proportions (character sheet not 3-panel 40% close-up / 30% full-front / 30% full-side, or ActionSheet not 2-panel 50% / 50%), inter-panel bleed/overlap, or cropped head/feet on an uncropped multi-panel sheet (Image fix only, never deterministic crop).
   - `PANEL-STATE`: wrong camera angle (e.g., 3/4 turn instead of true 90-degree side profile), non-neutral or wrong pose/expression, occluded/unnatural hand posture, or wardrobe state mismatch inside a Step 2 3-panel character sheet, Step 3 2-panel ActionSheet, or Step 5 beat frame.
   - `BG-COMPETE`: background clutter, scene spill, harsh directional face shadow, or cast floor shadow contaminating a Step 2/3 casting cyclorama, or scene background clutter/lighting/framing competing with the primary subject/action.
   ```

   *Clause B (replaces Anchor B):*
   ```markdown
   ## Routing
   Image codes (`STYLE-LOCK-MISSING`, `VAR-BASE-MISSING`, `STYLE-TIER-BREAK`, `ID-DRIFT`, `PANEL-LAYOUT`, `PANEL-STATE`, `LABEL-TEXT`, `BG-COMPETE`, `TEXT-ONSCREEN`, `WORLD-INCOHERENT`): preserve full original JSON + add `defect_code`, `one_change`, and `protected`; approved fix overwrites canonical filename, defective copy moves to `archive/rejected-fixes/`.
   - Step 2 character/world core-fix `slot_1` rule: attach the defective Step 2 candidate in `slot_1` and list passing panels/elements in `protected` (e.g., `"left close-up face identity"`) so the single pass repairs only `one_change` without replacing the approved casting face.
   - Step 3 core-fix `slot_1` rule: ALWAYS keep the Gate 2 approved master (`char-<slug>-var1.png` or `loc-<slug>-world1.png`) in `slot_1` (and approved outfit in `slot_2` for non-base ActionSheets); NEVER attach the defective Step 3 output as `slot_1`.
   Deterministic codes (`FILE-1K`, `CROP-BLEED`, `HERO-GAP`, `PACK-REF-BROKEN`): fix via script, manifest, or `STEP3-SIDELOOP`, never image regen.
   Video codes (`SEAM-DRIFT`, `MOTION-TIER-BREAK`, `GRAY-FIELD`, `BG-COMPETE`, `TEXT-ONSCREEN`, `ID-DRIFT`, `PANEL-STATE`): patch Step 5 `prompt.txt` (verify Reference Index panel bindings and Avoid list), x1 Habib approval. Habib names code + target + one change + protected; one pass, no loops.
   ```

5. **Apply instruction:** Inside `<!-- SEGMENT: frame_house_reference_core_fix_codes.md -->` (preserve SEGMENT markers), replace each of the 6 matching bullets (`VAR-BASE-MISSING`, `STYLE-TIER-BREAK`, `ID-DRIFT`, `GRAY-FIELD`, `PANEL-STATE`, `BG-COMPETE`) with its updated line in Clause A, insert `- \`PANEL-LAYOUT\`: ...` immediately after `- \`GRAY-FIELD\`: ...`, and replace `## Routing` (Anchor B) with Clause B.

---

### P1-1 — Style `Sheet, Grid & Beat Implications`: Sync 3-Panel Base vs Single-Front Outfit Rule *(Coverage B)*

1. **Severity & Title:** **P1** — Style `Sheet, Grid & Beat Implications`: Eliminate Implicit 3-Panel vs Outfit Clash
2. **Location:** `## Sheet, Grid & Beat Implications` inside four style segments:
   - `<!-- SEGMENT: style-cinematic.md -->` — Anchor: `Character/outfit sheets use the Casting Ground block to anchor photoreal identity without mood lighting.`
   - `<!-- SEGMENT: style-iphone.md -->` — Anchor: `Character/outfit sheets use the Casting Ground block to anchor clean photoreal identity; scene locations and Step 5 video prompts apply the full iPhone computational/handheld finish.`
   - `<!-- SEGMENT: style-real-life-ad.md -->` — Anchor: `Character/outfit sheets use the Casting Ground block with zero glamour retouch.`
   - `<!-- SEGMENT: style-tv-show.md -->` — Anchor: `Character/outfit sheets use the Casting Ground block and maintain episode wardrobe continuity unless a beat declares a change.`
3. **Why it fails / risks identity drift:** Once the Casting Ground block specifies the 3-panel sheet (P0-2), stating `"Character/outfit sheets use the Casting Ground block"` implies outfit sheets should also render 3 panels, conflicting with P0-4's single full-body front outfit skeleton.
4. **Exact replacement clauses:**

   *Inside `<!-- SEGMENT: style-cinematic.md -->`:*
   ```markdown
   Base character sheets use the 3-panel Casting Ground block to lock photoreal identity without mood lighting; Step 3 outfit sheets use a single full-body front frame on the matching neutral gray ground anchored to the 3-panel base.
   ```

   *Inside `<!-- SEGMENT: style-iphone.md -->`:*
   ```markdown
   Base character sheets use the 3-panel Casting Ground block to lock distortion-free photoreal identity; Step 3 outfit sheets use a single full-body front frame on the matching neutral gray ground anchored to the 3-panel base; scene locations and Step 5 video prompts apply the full iPhone computational/handheld finish.
   ```

   *Inside `<!-- SEGMENT: style-real-life-ad.md -->`:*
   ```markdown
   Base character sheets use the 3-panel Casting Ground block with zero glamour retouch; Step 3 outfit sheets use a single full-body front frame on the matching neutral gray ground anchored to the 3-panel base.
   ```

   *Inside `<!-- SEGMENT: style-tv-show.md -->`:*
   ```markdown
   Base character sheets use the 3-panel Casting Ground block, while Step 3 outfit sheets use a single full-body front frame on the matching neutral gray ground anchored to the 3-panel base, maintaining episode wardrobe continuity unless a beat declares a change.
   ```

5. **Apply instruction:** Replace the matching first sentence of `## Sheet, Grid & Beat Implications` inside each of the four style segments (`style-cinematic.md`, `style-iphone.md`, `style-real-life-ad.md`, `style-tv-show.md`), preserving all SEGMENT markers and leaving the remaining sentences of each paragraph untouched.

---

### P1-2 — Step 3 Prop Grid `04-scale-hand`: Anchor Hand Skin, Age & Scale to Handling Character's `var1` *(Audit Adaptation: Hands)*

1. **Severity & Title:** **P1** — Step 3 Prop Grid `slot_1`: Bind Handling Character Hand Skin, Age & Scale into `04-scale-hand`
2. **Location:** Inside `<!-- SEGMENT: frame_house_step3_chosen_world_sheets.md -->`, `## Skeletons` -> `Prop grid:`
   - **Anchor:**
     > `Prop grid: {"asset":"prop-<slug>-grid","style_lock":"<verbatim>","reference_slots":{"slot_1":"character/char-<lead>-var1.png","slot_2":"<loc wide|none>"},"slot_roles":"slot_1 governs hand/body scale only; slot_2 governs ambient light/palette only","subject":"<handle scale cm and lead height, never head-units wear>","grid_layout":"exact 2x2 zero borders/gutters/labels","quadrants":{"TL":"identity","TR":"detail","BL":"reverse","BR":"scale-in-hand"},"no_text_rule":"NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim.","never":["borders","gutters","labels","text"]}`
3. **Why it fails / risks identity drift:** Because hands remain at full-body scale on the 3-panel `var1` sheet (and must not be posed into the 40% face close-up), close-up hand/ring/prop shots rely on `04-scale-hand.png`; hardcoding `slot_1` to `lead` for scale-only lets supporting-character hands or skin-tone/age/knuckle details drift in close-up interaction beats.
4. **Exact replacement clause:**
   ```text
   Prop grid: {"asset":"prop-<slug>-grid","style_lock":"<verbatim>","reference_slots":{"slot_1":"character/char-<handler-or-lead>-var1.png","slot_2":"<loc wide|none>"},"slot_roles":"slot_1 (handling character 3-panel var1, default lead) governs hand skin tone, age, knuckles/nails realism, and cm body/hand scale for BR scale-in-hand; slot_2 governs ambient light/palette only","subject":"<handle scale cm and handler/lead height, never head-units, plus wear>","grid_layout":"exact 2x2 zero borders/gutters/labels","quadrants":{"TL":"identity","TR":"detail","BL":"reverse","BR":"scale-in-hand with natural unmelted fingers and wrist matching slot_1 skin/age"},"no_text_rule":"NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim.","never":["borders","gutters","labels","text","melted fingers","mismatched hand skin tone"]}
   ```
5. **Apply instruction:** Inside `<!-- SEGMENT: frame_house_step3_chosen_world_sheets.md -->` (preserve SEGMENT markers), replace the `Prop grid:` line under `## Skeletons` with the clause above.

---

### P1-3 — Step 1 `scale anchor` & Step 5 Multi-Character `Entry state`: Enforce Relative Height Deltas Without a Scale Sheet *(Audit Adaptation: Scale)*

1. **Severity & Title:** **P1** — Relative Height Delta & Anatomical Landmark Lock in Step 1 and Step 5
2. **Location:**
   - Inside `<!-- SEGMENT: frame_house_step1_story_bible_beatsheet.md -->`, `## Output Skeleton (exact headings)` item 4:
     - **Anchor A:** `4. ## Character Inventory — id|visual_handle|role (exactly one lead)|outfit_states slug:handle|cast_variants 1|scale anchor|never_drift (2-4 specific physical drift bans).`
   - Inside `<!-- SEGMENT: frame_house_step5_video_prompt_forge.md -->`, `## Segment Files` -> `prompt.txt:`
     - **Anchor B:** `Reference Index; Entry state;`
3. **Why it fails / risks identity drift:** Standalone `cm` heights without an explicit relative delta and visual landmark (e.g., eye/shoulder level vs lead) cause video generators to equalize two characters' heights in two-shots and over-shoulders even when both `var1` sheets are attached.
4. **Exact replacement clauses:**

   *Clause A (replaces Anchor A inside `frame_house_step1_story_bible_beatsheet.md`):*
   ```markdown
   4. ## Character Inventory — id|visual_handle|role (exactly one lead)|outfit_states slug:handle|cast_variants 1|scale anchor (`<N> cm (lead)` or `<N> cm (+/-<D> cm vs lead, eye/shoulder landmark)`)|never_drift (2-4 specific physical drift bans).
   ```

   *Clause B (replaces Anchor B inside `frame_house_step5_video_prompt_forge.md`):*
   ```markdown
   Reference Index; Entry state (for any 2+ character segment, state each character's `cm` height and exact relative height delta/anatomical landmark vs lead from Step 1 `scale anchor`, anchored to their `var1` center/right full-body panels);
   ```

5. **Apply instruction:** Inside `<!-- SEGMENT: frame_house_step1_story_bible_beatsheet.md -->`, replace Anchor A with Clause A. Inside `<!-- SEGMENT: frame_house_step5_video_prompt_forge.md -->`, replace Anchor B (`Reference Index; Entry state;`) on the `prompt.txt:` line with Clause B. Preserve all SEGMENT markers intact.

---

### P2-1 — Step 4 Mechanical Gate: Enforce Deterministic `var1` Identity-Master Retention on Every Character Beat *(Coverage D)*

1. **Severity & Title:** **P2** — Step 4 Mechanical Gate Item 7: Block Any Outfit or Action Beat Missing Its `var1` Master
2. **Location:** Inside `<!-- SEGMENT: frame_house_step4_prompt_pack.md -->`, `## Mechanical Gate`
   - **Anchor (insert after):**
     > `6 x1 enforcement: `manifest.approval_lock.variant_count == 1`, `manifest.approval_lock.gate2_status == "APPROVED"`, and zero filenames matching `-var[A-D]` or `-world[A-D]` exist in manifest or zip.`
3. **Why it fails / risks identity drift:** Nothing in Step 4's current deterministic gate catches a manifest bug where a non-base outfit or ActionSheet beat omits `char-<slug>-var1.png`, allowing an unanchored beat pack to reach Gate 4 and Step 5. *(Justifies adding Gate check 7: checks 1–6 only validate archive hygiene, hero props, path existence, hash/track, and x1 naming.)*
4. **Exact insertion clause:**
   ```markdown
   7 identity-master retention: for every beat in `manifest.beats[]`, every character appearing in `beats[].characters[]` (via an outfit path) or `beats[].action_sheets[]` MUST also have its corresponding 3-panel base sheet `character/char-<slug>-var1.png` listed first in `beats[].characters[]` and present in the zip; stop if any outfit or action beat lacks its `var1` master.
   ```
5. **Apply instruction:** Inside `<!-- SEGMENT: frame_house_step4_prompt_pack.md -->` (preserve SEGMENT markers), insert the clause above immediately after item 6 of `## Mechanical Gate` (on the same paragraph or next line before `## Gate 4`).

---

### P2-2 — Step 5 `readme.md`: Explicit 3-Panel Identity, Profile & Scale Verification Checklist *(Coverage E)*

1. **Severity & Title:** **P2** — Step 5 `readme.md`: Specific 3-Panel Identity & Collage-Leak Verification Check
2. **Location:** Inside `<!-- SEGMENT: frame_house_step5_video_prompt_forge.md -->`, `## Segment Files`
   - **Anchor:**
     > `readme.md: settings, upload checklist (clean native PNG last frame, rename exact), verification identity/motion/seam, actual duration.`
3. **Why it fails / risks identity drift:** Generic `verification identity/motion/seam` fails to prompt Habib to inspect panel-specific drift (profile mismatch, 3-panel/gray-cyclorama leak, or height equalization) before exporting the clean last frame that propagates into the next segment.
4. **Exact replacement clause:**
   ```markdown
   readme.md: settings, upload checklist (clean native PNG last frame, rename exact), verification checklist (face/marks match `var1` left close-up, front silhouette/wardrobe match center panel or active outfit, profile/hair-mass match right side panel, multi-char height delta held, zero 3-panel/gray-cyclorama leak, motion/rig lock, seam continuity), actual duration.
   ```
5. **Apply instruction:** Inside `<!-- SEGMENT: frame_house_step5_video_prompt_forge.md -->` (preserve SEGMENT markers), replace the `readme.md:` line under `## Segment Files` with the clause above.

---

## Audit Assessment — File 2 P1/P2 Items (Expression, Hands, Scale)

| File 2 Item | Topic & Proposal in Audit | Verdict | One-Line Reason | Cross-Reference |
| :--- | :--- | :--- | :--- | :--- |
| **Item 3 (P1)** | **Expression:** Neutral close panel only; assess adding a lead-only expression strip. | **REJECT** | Adding an expression strip bloats asset count, taxes scarce Step 5 `max_ref_images` slots, conflicts with the lean 3-panel binding, and duplicates the 40% neutral close-up + Step 1 `ActionSheet Y` (now anchored to `var1`) + Step 5 timed beat prose. | Extreme expressions secured via **P0-4** (`Action` anchored to `var1` left panel). |
| **Item 4 (P1)** | **Hands:** Hands small on character sheet; assess putting hands in close panel or relying on prop `scale-hand`. | **ADAPT** | Rejects posing hands in the 40% close-up face panel (unnatural and occludes jaw/neck/collar), and instead locks relaxed visible hands in the full-front/side panels while upgrading Step 3 Prop grid `04-scale-hand` to bind the handling character's `var1` hand skin, age, and scale. | Exact clauses in **P0-1** (full-front/side hands), **P0-5** (Tier 6 `04-scale-hand` elevation on hand beats), and **P1-2** (Prop grid handler binding). |
| **Item 7 (P2)** | **Scale:** `cm` anchor is text-only; assess adding a visual scale sheet for two-character height differences. | **ADAPT** | Rejects adding a separate scale/lineup sheet (workflow bloat + extra ref slot) and instead enforces explicit `cm` height plus relative delta and anatomical eye/shoulder landmark vs lead across Step 1, Step 2, Step 3, and Step 5 multi-character `Entry state`. | Exact clauses in **P0-1**, **P0-4**, **P1-3**, and **P2-2**. |

*No-bloat disposition of remaining File 2 P1/P2 items:* **Item 5 (P1 Location)** and **Item 6 (P1 Props)** already pass via existing Step 1 close-up/touched hero triggers and Step 3 2x2 grids (with `04-scale-hand` upgraded in **P1-2**); **Item 8 (P2 Wardrobe side drape / back hair mass)** is solved directly by the 30% full-body side profile panel in **P0-1** and **P0-2** with zero extra sheets.

---

## Explicit Conflict Resolution (File 1 vs File 2 vs Owner Binding)

1. **Character sheet layout (1-panel front vs 3-panel close/front/side):** File 1 Step 2 (`full-body front dead-on`, `never: ["angled camera"]`) and all 4 Style Casting Grounds (`still`, `standing straight neutral front-facing`) conflict with File 2 (Items 1–2) and the Owner Binding. **Winner: Owner Binding + File 2 (P0-1, P0-2)** — mandatory non-negotiable binding; single full-body front starves face pixels and drops profile truth.
2. **Casting Ground illumination (internal File 1 clash vs File 2 uniform light):** File 1 Style blocks specify `"soft motivated key light"` (with falloff in Cinematic), whereas File 1 Step 2 specifies `"flat shadowless frontal illumination"`. **Winner: Harmonized `"even soft neutral-frontal casting illumination with zero harsh directional face shadow or floor cast shadow"` (P0-1, P0-2)** — keeps facial structure/pores readable across all 3 panels without shadow asymmetry or contradiction.
3. **Lead expression strip (File 2 Item 3 vs File 1 & Owner Binding):** File 2 floats a lead expression strip; File 1 restricts extra performance sheets to `ActionSheet Y` (extreme expression/pose) and Owner Binding caps character sheets at 3 panels. **Winner: File 1 + Owner Binding (REJECT expression strip)** — avoids ref-slot bloat and preserves neutral-base identity.
4. **Outfit sheet layout vs 3-panel Casting Ground (File 2 Item 1 vs File 1 Step 3/4):** File 2 keeps outfits as single full-body front, but File 1 Step 3 Outfit reused `<casting ground>` (now 3-panel) and Step 3/4 dropped `var1` on outfit beats. **Winner: Hybrid adaptation (P0-4, P1-1, P2-1)** — keep Outfit as a single full-body front frame on matching neutral gray ground (no bloat, max wardrobe detail) while mandating `var1` retention in `slot_1`, `beats[].characters[]`, Step 4 resolution/gate, and Step 5 Tier 2.

---

## Apply-Order Checklist for Antigravity (P0 First)

- [ ] **1. P0-1** — Update `## Single-Variant Spec Axes (x1)` and `Character:` skeleton in `frame_house_step2_casting_world_variants.md` (3-panel 40/30/30 layout, `never_drift`, relative `scale_anchor`, harmonized illumination).
- [ ] **2. P0-2** — Update `## Casting Ground (Verbatim)` in all four style segments (`style-cinematic.md`, `style-iphone.md`, `style-real-life-ad.md`, `style-tv-show.md`).
- [ ] **3. P0-3** — Replace Gate 2 criteria and technical/creative routing in `frame_house_step2_casting_world_variants.md` with the 5-check PASS/FAIL gate.
- [ ] **4. P0-4** — Update Step 3 `Outfit:` and `Action:` skeletons, Step 3 `Manifest mapping:` (`var1` first on all character beats), and Step 4 `Resolution:` (`base (var1)+outfit+action`).
- [ ] **5. P0-5** — Replace Step 5 `## Packing and Pruning` (7-tier rules, Tier 2 `var1` non-droppable), `Reference Index` 3-panel usage bindings + single-frame rule, and `prompt.txt` Avoid anti-collage clause.
- [ ] **6. P0-6** — Tighten the 6 core-fix codes, insert `PANEL-LAYOUT`, and replace `## Routing` (Step 2 vs Step 3 `slot_1` restoration rules) in `frame_house_reference_core_fix_codes.md`.
- [ ] **7. P1-1** — Sync `## Sheet, Grid & Beat Implications` first sentence across all four style segments (3-panel base vs single-front outfit).
- [ ] **8. P1-2** — Upgrade Step 3 `Prop grid:` `slot_1` and `BR` quadrant for handling-character hand skin/age/scale continuity.
- [ ] **9. P1-3** — Update Step 1 Character Inventory `scale anchor` syntax and Step 5 `Entry state` multi-character height-delta requirement.
- [ ] **10. P2-1** — Insert Mechanical Gate item 7 (`identity-master retention`) in `frame_house_step4_prompt_pack.md`.
- [ ] **11. P2-2** — Replace Step 5 `readme.md:` verification checklist line in `frame_house_step5_video_prompt_forge.md`.

**Segment marker confirmation:** All 11 existing `<!-- SEGMENT: ... -->` / `<!-- /SEGMENT: ... -->` markers across `workflow-live-action-combined.md` are preserved verbatim — zero markers renamed, renumbered, merged, or deleted.