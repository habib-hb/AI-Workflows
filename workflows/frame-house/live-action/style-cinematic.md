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
