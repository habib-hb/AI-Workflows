# Frame House Animation — Style: Other / Custom / Hybrid

## Purpose / scope
> **Pipeline Term Mapping:** In this workflow, "sheets" = Step 2 1x casting base & Step 3 outfit/action/prop sheets; "plates" = Step 2 1x world plates & Step 3 2x2 location grids; "frames/keyframes" = Step 5 generated video segments. Image generation follows the Router Flow Contract (native 1K, 1024px long edge, x1, no upscaling).

Looks outside dedicated families, and deliberate hybrids (cut-paper over paint, collage, mixed media). Custom ≠ unspecified: declare every axis before sheets or do not start. No studio/series/artist names.

## Render grammar
Declare the look as a recipe, one line per ingredient:
- **Medium per layer:** what cast, props, and background are each made of (paper, paint, render, photograph, fabric, found object) and how layers composite (flat overlay, shadow gap, shared light).
- **Simplification tier:** one tier for every layer; mix media, never tiers — unless contrast is the declared concept with a boundary rule.
- **Light logic:** shared designed light across layers, or declared layer-local light; shadow behaviour at layer joins stated explicitly.
- **Edge logic:** cut edge, torn edge, drawn contour, soft photographic edge — one rule per layer, consistent across frames.

## Anti-AI lived-in rules
Lived-in follows the declared materials: real wear in the medium that claims it.
- Tells: cut-paper fibres and slight misregistration, collage glue sheen, fabric fray, paint impasto, found-object scratches — each only where that material is declared.
- Bans: photoreal bleed into non-photographic layers; undeclared media mid-run; digital smoothness erasing the hand; texture noise hiding silhouettes; hybrid as excuse for inconsistency — every layer difference traces to the recipe.

## 5-axis style lock fields fed
All five fields are mandatory and free-text, but each must be concrete enough to reject against:
- `proportion` — head units / scale ratio per layer, shape language, exaggeration tier.
- `linework_shader_clay_surface` — surface rule per layer: contour, shading bands, material finish, edge type.
- `colour_script` — per-interval dominant hue/value/accent; palette per layer; shadow colour family.
- `texture_tier` — the single tier declaration plus per-layer texture strength within it.
- `motion_language` — timing per layer (holds, stepped, smooth), squash allowance, camera rules, how layers move relative to each other.
Tier discipline: if a choice cannot be written into one of these fields, it is not locked and must not appear in frames.

## Sheet / plate / frame implications
- Sheets: Step 2 dead-on front base and Step 3 outfit/2-panel action/prop sheets in declared medium and tier on flat gray; expressions as shape/piece changes in that medium, not labels.
- Flat-gray close: use Verbatim Locks -> flat_gray_close (verbatim after style lock).
- Plates: background layer alone, geography/horizon/light readable, layer boundary behaviour visible where it matters.
- Frames: BG separation declared (value/edge/shadow gap/focus/temperature) and held every frame. Flat-gray neutrality never leaks in; declared scene light replaces it.

## Acting / timing implications
Acting follows cast medium: line of action, anticipation, settle, material-true secondary motion. Eyes before head, head before torso; asymmetry; reaction delay. Layer timing differences only if written in `motion_language`. Neutral sheet pose in scene = bland.

## Never list
- Undeclared medium, tier, or edge rule appearing mid-run.
- Photoreal bleed into non-photographic layers.
- Tier mixing without a written concept and boundary rule.
- Studio/IP/artist names instead of an execution recipe.
- Proportion, palette, or layer-logic drift; baked subtitles.

## Verbatim Locks (Step 1 Mandatory Supply)
- `style_lock` (Step 1 fills `[brackets]` once; copy verbatim into manifest and every prompt):
  "5-axis style lock (Custom/Hybrid): proportion [head units/scale ratio per layer, shape language, exaggeration tier]; linework/shader/clay surface [declared medium per layer, contour/shading/material finish, edge logic]; colour script [per-beat cs-slot palette, palette per layer, shadow colour family]; texture tier [single declared simplification tier, per-layer texture strength]; motion language [timing per layer, squash allowance, camera rules, inter-layer motion rule]."
- `cs_slot_tokens` (select one per beat in Step 1 Beat Sheet; Step 1 may specialize per declared medium):
  - `cs-warm-day`: warm daylight key across declared layers, cool desaturated shadow family, primary craft accent
  - `cs-cool-dusk`: cool twilight ambient across declared layers, deep shadow-gap contrast, warm practical accent
  - `cs-neutral-overcast`: even diffused midtones across declared layers, soft neutral shadows, muted accent
  - `cs-high-contrast-night`: dark ground layer, crisp isolated key pools, high-contrast rim/edge accent
- `flat_gray_close` (verbatim):
  "Declared custom medium and tier held exactly across all panels, flat shadowless 18% neutral gray field, identical gray in every panel, no floor, no horizon, no cast shadow, no gradient, no undeclared photographic light or texture, zero halo or color bleed onto field, true designed colors unaffected by gray."
- `motion_cadence_lock` (verbatim):
  "Declared hybrid/custom animation cadence holding exact per-layer timing (stepped/held/smooth as locked), material-true secondary motion, and locked camera discipline; zero undeclared medium drift, zero photorealistic bleed into non-photographic layers, zero live-action skin/cloth physics."
