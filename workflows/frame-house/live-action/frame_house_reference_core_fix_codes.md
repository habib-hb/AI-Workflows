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
