# Frame House Animation — Style: Anime

## Purpose / scope
> **Pipeline Term Mapping:** In this workflow, "sheets" = Step 2 1x casting base & Step 3 outfit/action/prop sheets; "plates" = Step 2 1x world plates & Step 3 2x2 location grids; "frames/keyframes" = Step 5 generated video segments. Image generation follows the Router Flow Contract (native 1K, 1024px long edge, x1, no upscaling).

Runs locked as anime: drawn cel characters over painted backgrounds, described by execution only — never studio, series, or artist names. Carry it verbatim into every prompt.

## Render grammar
- Characters: flat colour-design fills, 1- or 2-tone cel shadow as locked, consistent ink weight, closed silhouettes, exact hair-clump shapes surviving angle changes.
- Backgrounds (haikei): gouache/poster-colour/wash brushwork, architectural perspective, softer and lower-contrast than characters, no heavy black BG outlines.
- Light is graphic, not optical: cel shadow shapes declare direction; painted ambient colour carries time of day. No lens depth-of-field or bokeh.
- Finish: locked grain/paper overlay at one strength, or none. Colour script row per interval governs hue/value/accent; shifts are story, not drift. Dialogue English in beat sheet only (never rendered in frame).

## Anti-AI lived-in rules
Lived-in is specific and used inside the drawing, not photographic dirt pasted on.
- Build in: scuffed shoe toes as flat darker shapes, patched cloth, sticker residue, uneven hand-painted signs, clutter with a reason (bag by the door, kettle steam stain); BG brush drag, dry-brush breaks, slight colour pooling.
- Bans: photoreal skin/pores, individual hair strands, glossy 3D shading on cel bodies, airbrushed gradients replacing cel tones, generic "anime filter" over a photo composition, un-locked sparkle eye highlights. Photoreal bleed — realistic hands, fabric weave, photographic reflections — is a reject, not a detail upgrade.

## 5-axis style lock fields fed
- `proportion` — head units, eye size/placement, limb length, stylisation tier; identical on sheets and frames.
- `linework_shader_clay_surface` — here: ink weight and colour, cel tone count, shadow-edge hardness, hair-clump rule.
- `colour_script` — per-interval dominant hue/value/accent; skin/hair/clothing colour design; shadow colour family.
- `texture_tier` — flat fill vs grain strength, BG paint medium, paper tooth; one tier for cast, props, plates.
- `motion_language` — held frames, 2s/3s stepped action, BG pans, cut-in/pillow-frame rules.

## Sheet / plate / frame implications
- Sheets are settei: Step 2 dead-on front base and Step 3 outfit/2-panel action/prop sheets on flat gray, head attached, expression peaks drawn as graphic facial geometry, not emotion labels.
- Flat-gray close: use Verbatim Locks -> flat_gray_close (verbatim after style lock).
- Plates: painted BG only, character-free unless crowd is locked; geography/horizon/light read without cast.
- Frames: BG separation is law — cast carries stronger line, flatter fill, higher local contrast; BG stays softer. Flat-gray sheet light never leaks in; cel shadow colour and painted ambient replace it.

## Acting / timing implications
Acting is drawn: line of action, held anticipation, expression timing, hair/ear/tail secondary motion, settle frames. Held frames (tome-e), lock-offs, slow BG pans, sharp cut-ins; action on 2s/3s: anticipation → smear/impact → settle. Limited motion is grammar, not apology; do not force continuous camera moves. Eyes before head, head before torso; asymmetry, partner reaction delay. Neutral settei pose in scene = bland.

## Never list
- Studio/IP/artist names as style shorthand.
- Photoreal skin, hair strands, fabric, reflections, or depth-of-field.
- 3D-rendered shading or gradient modelling on cel cast.
- Heavy black BG outlines; line-weight or proportion drift between keyframes.
- Baked subtitles, random dirt, or a new texture tier mid-run.
## Verbatim Locks (Step 1 Mandatory Supply)
- `style_lock` (Step 1 fills `[brackets]` once; copy verbatim into manifest and every prompt):
  "5-axis style lock (Anime): proportion [head units, eye size/placement, limb length, stylisation tier]; linework/shader/clay surface [ink weight/colour, cel tone count, shadow-edge hardness, hair-clump rule]; colour script [per-beat cs-slot palette, skin/hair/clothing colour design, shadow colour family]; texture tier [flat fill, grain/paper-tooth strength, BG paint medium]; motion language [held frames, 2s/3s stepped cadence, BG pan/cut-in rules]."
- `cs_slot_tokens` (select one per beat in Step 1 Beat Sheet):
  - `cs-warm-day`: sunlit cel cream/sky-blue haikei, crisp cool-violet cel shadows, vermilion accent
  - `cs-cool-dusk`: gouache twilight indigo/rose haikei, deep plum cel shadows, warm lantern-gold accent
  - `cs-neutral-overcast`: muted sage/slate wash haikei, cool gray-blue cel shadows, ochre accent
  - `cs-high-contrast-night`: deep navy/black haikei, sharp warm-amber cel highlights, cyan rim accent
- `flat_gray_close` (verbatim):
  "Pure flat colour-design fills with zero cast light, consistent ink weight across all panels, exact hair silhouette clumps with no stray photoreal hairs, clean silhouette termination against a flat shadowless 18% neutral gray field, identical gray in every panel, no floor, no horizon, no shadow of any kind, zero halo or color bleed onto field, true designed colors unaffected by gray."
- `motion_cadence_lock` (verbatim):
  "Limited anime cel cadence on 2s/3s stepped action with held frames (tome-e), anticipation-smear-settle, lock-offs, slow painted BG pans, and sharp cut-ins; zero continuous 3D camera drift, zero glossy 3D cel shading, zero live-action cloth or skin physics."
