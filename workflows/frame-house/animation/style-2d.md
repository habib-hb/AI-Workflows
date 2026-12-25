# Frame House Animation — Style: 2D (non-anime)

## Purpose / scope
> **Pipeline Term Mapping:** In this workflow, "sheets" = Step 2 1x casting base & Step 3 outfit/action/prop sheets; "plates" = Step 2 1x world plates & Step 3 2x2 location grids; "frames/keyframes" = Step 5 generated video segments. Image generation follows the Router Flow Contract (native 1K, 1024px long edge, x1, no upscaling).

Drawn 2D outside the anime idiom. Lock one sub-style per run: **vector**, **painterly**, or **hand-drawn**; never blend. No studio/series/artist names.

## Render grammar
- Vector: closed shapes, uniform/tapered contour, flat fills, shadow as designed graphic shape; gradients only where locked.
- Painterly: brushstroke follows form, broken colour, lost-and-found edges; detail suggested, not outlined.
- Hand-drawn: pressure-varying line, hatching/wash tone, paper grain; slight boil is the finish.
- All: one simplification tier everywhere; silhouette reads at 1K; light is designed shape/colour, not lens blur.

## Anti-AI lived-in rules
Lived-in is drawn specificity: worn edges, repaired objects, clutter with a reason, in the locked hand.
- Vector tells: scuffs as flat notch shapes, taped posters slightly askew, mismatched chairs, a plant leaning to the window.
- Painterly tells: scumbled wall paint, brush-dragged floorboards, colour temperature shifts in shadow, objects half-lost in dusk strokes.
- Hand-drawn tells: erased-and-redrawn contours left faint, uneven hatching density, ink pooling at joins, fingerprints in wash.
- Bans: photoreal bleed in any sub-style — skin pores, individual hair strands, photographic fabric/metal reflections, depth-of-field, rendered gradients modelling faces. Also ban vector sterility (perfect symmetry, clip-art cleanliness) and painterly mush (texture noise hiding form).

## 5-axis style lock fields fed
- `proportion` — head units, limb length, shape language (round/angular/tapered), silhouette exaggeration tier.
- `linework_shader_clay_surface` — here: contour rule (none/uniform/tapered/hand-wobble), line colour, shadow-shape count and edge type per sub-style.
- `colour_script` — per-interval dominant hue/value/accent; limited palette list; shadow colour family.
- `texture_tier` — clean digital vs brush texture vs paper tooth; grain strength; one tier everywhere.
- `motion_language` — hold length, squash/stretch allowance, smear style, camera move rules per sub-style.

## Sheet / plate / frame implications
- Sheets: Step 2 dead-on front base and Step 3 outfit/2-panel action/prop sheets in the locked sub-style only; expressions as shape changes (brow angle, mouth shape, posture), not labels. Props drawn at cast tier.
- Flat-gray close: use Verbatim Locks -> flat_gray_close (verbatim after style lock).
- Plates: environment in same sub-style and tier; geography, horizon, and light direction read without cast; no photographic plate under drawn cast.
- Frames: BG separation by value/edge discipline — cast carries the strongest silhouette and local contrast; BG shapes simplify, soften, or cool behind them. Flat-gray sheet neutrality never leaks in; scene colour and shadow shapes replace it.

## Acting / timing implications
Acting is shape/timing: line of action, anticipation, squash/stretch, overshoot/settle, secondary motion per sub-style (clean arcs / stroke drag / line boil). Eyes before head, head before torso; asymmetry; reaction delay. Holds are performance; neutral sheet pose in scene = bland. Camera only as locked.

## Never list
- Mixing vector, painterly, and hand-drawn rules in one run.
- Photoreal skin, hair, fabric, reflections, or lens effects.
- Clip-art symmetry, stock-icon props, texture noise hiding silhouettes.
- Proportion, contour, or palette drift between keyframes.
- Baked subtitles or a new texture tier mid-run.

## Verbatim Locks (Step 1 Mandatory Supply)
- `style_lock` (Step 1 fills `[brackets]` once; copy verbatim into manifest and every prompt):
  "5-axis style lock (2D): proportion [head units, limb length, shape language, silhouette exaggeration tier]; linework/shader/clay surface [locked sub-style: vector|painterly|hand-drawn, contour rule, line colour, shadow-shape count and edge type]; colour script [per-beat cs-slot palette, limited palette list, shadow colour family]; texture tier [clean digital|brush texture|paper tooth, grain strength, single tier everywhere]; motion language [hold length, squash/stretch allowance, smear style, camera move rules]."
- `cs_slot_tokens` (select one per beat in Step 1 Beat Sheet):
  - `cs-warm-day`: muted warm ochre/cream key, cool slate-blue graphic shadows, terracotta accent
  - `cs-cool-dusk`: desaturated indigo/teal ambient, deep plum shadow shapes, amber practical accent
  - `cs-neutral-overcast`: soft parchment/sage midtones, charcoal-gray shadow shapes, rust accent
  - `cs-high-contrast-night`: deep navy/charcoal ground, crisp warm-yellow key shapes, cyan rim accent
- `flat_gray_close` (verbatim):
  "Locked 2D sub-style held exactly across all panels, flat shadowless 18% neutral gray field, identical gray in every panel, no floor, no horizon, no cast shadow, no gradient, clean silhouette termination, no photographic light or texture, zero halo or color bleed onto field, true designed colors unaffected by gray."
- `motion_cadence_lock` (verbatim):
  "2D drawn animation cadence on 2s/3s stepped timing with deliberate held poses, clean anticipation-action-settle arcs, locked sub-style secondary motion (graphic arcs/stroke drag/subtle line boil), and restrained camera moves; zero 3D interpolation, zero photorealistic motion blur, zero live-action cloth or skin physics."
