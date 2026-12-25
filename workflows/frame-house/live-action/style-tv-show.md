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
