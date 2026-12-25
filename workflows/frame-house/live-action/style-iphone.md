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
