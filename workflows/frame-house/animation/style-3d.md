# Frame House Animation — Style: Stylized 3D

## Purpose / scope
> **Pipeline Term Mapping:** In this workflow, "sheets" = Step 2 1x casting base & Step 3 outfit/action/prop sheets; "plates" = Step 2 1x world plates & Step 3 2x2 location grids; "frames/keyframes" = Step 5 generated video segments. Image generation follows the Router Flow Contract (native 1K, 1024px long edge, x1, no upscaling).

Designed, simplified rendered 3D. Lock one shader tier; hold it everywhere. No studio/series names.

## Render grammar
Shader tiers — pick one, name it in the lock:
- **Tier A, flat/toon shade:** 2–3 hard-edged light bands, flat albedo, graphic shadow shapes, optional rim band; no specular except locked accents.
- **Tier B, soft stylized:** smooth diffuse modelling, broad soft shadows, matte surfaces, gentle bounce, restrained specular shapes.
- **Tier C, textured stylized:** Tier B plus painted texture/sculpted detail, simplified forms.
All tiers: clean silhouettes, no pore-level detail, designed key/fill/rim and shadow shapes. No default bloom/depth-of-field unless locked.

## Anti-AI lived-in rules
Lived-in is modelled specificity at tier: worn edges, repaired props, clutter with a reason, slight asymmetry in sets and wardrobe.
- Tells: scuffed paint on chair legs, a mug ring as flat decal shape, sagging cushion forms, mismatched books, dust as matte value shift on ledges, hand-placed props slightly off-grid.
- Bans: generic CGI sheen — glossy plastic skin, uniform clearcoat, waxy subsurface glow, mirror reflections on everything; photoreal bleed — PBR realism, skin pores, individual hair strands, photographic fabric weave, ray-traced clutter detail. PBR only if written as the locked tier before sheets; never per-asset creep. Ban default "3D cartoon" gloss and texture noise hiding form.

## 5-axis style lock fields fed
- `proportion` — head units, limb/hand size, sculpt exaggeration, silhouette shape language.
- `linework_shader_clay_surface` — here: shader tier (A/B/C), light-band count, shadow softness, specular/rim rule, edge treatment.
- `colour_script` — per-interval dominant hue/value/accent; albedo palette; shadow and bounce colour family.
- `texture_tier` — flat albedo vs painted texture vs sculpted detail; texture scale; one tier everywhere.
- `motion_language` — squash/stretch allowance, hold/stepped timing vs smooth, camera move rules.

## Sheet / plate / frame implications
- Sheets: Step 2 dead-on front base and Step 3 outfit/2-panel action/prop sheets at locked shader tier; expressions as sculpted shape changes (brow, mouth, cheek volume), not labels. Props rendered at cast tier, same shader.
- Flat-gray close: use Verbatim Locks -> flat_gray_close (verbatim after style lock).
- Plates: environment modelled/rendered at same tier; geography, horizon, and light direction read without cast; no photographic backdrop behind rendered cast.
- Frames: BG separation by value, saturation, and detail density — cast carries strongest silhouette and local contrast; BG simplifies and cools. Flat-gray neutrality never leaks in; scene key/fill/rim and contact shadow replace it, still at locked tier.

## Acting / timing implications
Acting is posed volume: line of action, weight shift, anticipation, locked squash/stretch, overshoot/settle, secondary motion as simplified masses. Eyes before head, head before torso; asymmetry; reaction delay; hands act, never display-hold. Holds/stepped timing valid if locked. Neutral sheet pose in scene = bland.

## Never list
- Generic CGI sheen, glossy plastic skin, uniform clearcoat.
- Photoreal PBR, pores, hair strands, photographic reflections — unless PBR was the written locked tier.
- Mixed tiers: realistic prop beside stylized cast, photographic plate.
- Proportion, shader, or palette drift between keyframes.
- Baked subtitles, bloom/depth-of-field by default, new texture tier mid-run.

## Verbatim Locks (Step 1 Mandatory Supply)
- `style_lock` (Step 1 fills `[brackets]` once; copy verbatim into manifest and every prompt):
  "5-axis style lock (Stylized 3D): proportion [head units, limb/hand scale, sculpt exaggeration, silhouette shape language]; linework/shader/clay surface [shader tier A/B/C, light-band count, shadow softness, specular/rim rule, edge treatment]; colour script [per-beat cs-slot palette, albedo palette, shadow/bounce colour family]; texture tier [flat albedo|painted texture|sculpted detail, texture scale, single tier everywhere]; motion language [squash/stretch allowance, stepped vs smooth timing, camera move rules]."
- `cs_slot_tokens` (select one per beat in Step 1 Beat Sheet):
  - `cs-warm-day`: warm sandstone/cream diffuse key, soft violet-blue bounce shadows, coral accent
  - `cs-cool-dusk`: slate-blue ambient diffuse, deep indigo contact shadows, warm tungsten accent
  - `cs-neutral-overcast`: balanced matte gray-green/ochre albedo, soft neutral-blue shadows, ochre accent
  - `cs-high-contrast-night`: deep charcoal-blue key falloff, crisp warm practical pools, cool teal rim accent
- `flat_gray_close` (verbatim):
  "Locked stylized 3D shader tier held exactly across all panels, flat shadowless 18% neutral gray field, identical gray in every panel, no floor, no horizon, no cast shadow, no gradient, no environment reflections, no photographic light, zero halo or color bleed onto field, true designed colors unaffected by gray."
- `motion_cadence_lock` (verbatim):
  "Stylized 3D posed-volume animation with clear line of action, weight shift, anticipation-overshoot-settle, and locked stepped or restrained-smooth timing; simplified secondary mass motion only; zero photorealistic PBR sheen, zero live-action mocap jitter, zero optical depth-of-field or bloom drift."
