# Frame House Animation — Style: Clay / Stop-Motion

## Purpose / scope
> **Pipeline Term Mapping:** In this workflow, "sheets" = Step 2 1x casting base & Step 3 outfit/action/prop sheets; "plates" = Step 2 1x world plates & Step 3 2x2 location grids; "frames/keyframes" = Step 5 generated video segments. Image generation follows the Router Flow Contract (native 1K, 1024px long edge, x1, no upscaling).

Modelled clay figures, miniature sets, photographed frame by frame: everything made, lit, moved by hand. No studio/series names.

## Render grammar
- Figures: hand-sculpted volumes, visible tool marks and fingerprint texture in the clay surface, slightly imperfect symmetry, seams where limbs/heads attach, replaceable mouth/eye pieces where locked.
- Sets: miniature foam/card/wood/fabric/wire; painted backdrops, practical props at consistent scale, real material edges.
- Light: small-scale practical key, falloff over centimetres, real contact shadows; miniature depth of field only as locked.
- Finish: photographed craft, not rendered smoothness; slight frame-to-frame surface variation is the medium's pulse.

## Anti-AI lived-in rules
Lived-in is the maker's hand, visible everywhere.
- Tells: fingerprints pressed into cheeks and props, tool-drag lines, clay colour marbling where colours were kneaded, repaired cracks, dust on miniature ledges, glue seams, slightly crooked handmade furniture, worn paint on set edges.
- Bans: photoreal bleed — real human skin, hair strands, full-size photographic rooms/props; digital smoothness — perfect symmetry, airbrushed clay, glossy CGI sheen, rendered gradients; fake craft — uniform noise texture pretending to be fingerprints, pristine miniature showroom sets. Clay never becomes plastic toy or 3D render; sets never become full-scale locations.

## 5-axis style lock fields fed
- `proportion` — head units, limb thickness, figure-to-set scale ratio, sculpt exaggeration.
- `linework_shader_clay_surface` — here: clay finish (matte/slight sheen), fingerprint/tool-mark visibility, seam rule, eye/mouth construction.
- `colour_script` — per-interval dominant hue/value/accent; clay colour palette; painted backdrop family.
- `texture_tier` — fingerprint strength, set material mix, backdrop paint texture; one craft tier everywhere.
- `motion_language` — stepped frame rate feel, hold length, squash by re-sculpting, camera move limits.

## Sheet / plate / frame implications
- Sheets: Step 2 dead-on front base and Step 3 outfit/2-panel action/prop sheets on flat gray at locked craft tier; expressions as swapped mouth/eye pieces and re-sculpted brows, not labels. Props as miniature objects at set scale.
- Flat-gray close: use Verbatim Locks -> flat_gray_close (verbatim after style lock).
- Plates: miniature set without figures; geography, horizon (painted backdrop edge where locked), and practical light direction read empty; scale cues consistent.
- Frames: BG separation by focus, value, and craft density — figures carry strongest silhouette and clay detail; backdrop stays painted and simpler. Flat-gray neutrality never leaks in; miniature practical light and contact shadows replace it.

## Acting / timing implications
Acting is re-sculpted pose: line of action, held anticipation, stepped increments, squash by reshaping, settle with surface shift. Eyes before head, head before torso; asymmetry; reaction delay. Secondary motion handmade, in steps. Smooth interpolation betrays the medium; neutral sheet pose in set = bland.

## Never list
- Digital smoothness, perfect symmetry, CGI sheen, rendered clay.
- Photoreal skin/hair, full-size rooms, photographic props.
- Uniform fake fingerprint noise; pristine showroom miniatures.
- Proportion, scale-ratio, or clay-colour drift between keyframes.
- Baked subtitles or a new craft/texture tier mid-run.

## Verbatim Locks (Step 1 Mandatory Supply)
- `style_lock` (Step 1 fills `[brackets]` once; copy verbatim into manifest and every prompt):
  "5-axis style lock (Clay/Stop-Motion): proportion [head units, limb thickness, figure-to-set scale ratio, sculpt exaggeration]; linework/shader/clay surface [clay finish matte/slight sheen, fingerprint/tool-mark visibility, seam rule, eye/mouth construction]; colour script [per-beat cs-slot palette, clay colour palette, painted backdrop family]; texture tier [fingerprint strength, miniature set material mix, backdrop paint texture, single craft tier]; motion language [stepped frame-rate feel, hold length, squash by re-sculpting, camera move limits]."
- `cs_slot_tokens` (select one per beat in Step 1 Beat Sheet):
  - `cs-warm-day`: warm miniature tungsten-daylight key, soft earthy-brown contact shadows, ochre clay accent
  - `cs-cool-dusk`: cool painted-backdrop blue ambient, deep umber practical shadows, warm lamp-amber accent
  - `cs-neutral-overcast`: diffused studio-softbox miniature light, muted slate-gray shadows, muted brick accent
  - `cs-high-contrast-night`: tight practical miniature key pool, deep charcoal falloff, cool moonlight rim accent
- `flat_gray_close` (verbatim):
  "Hand-modelled clay figure with visible fingerprint and tool marks, flat shadowless 18% neutral gray field, identical gray in every panel, no floor, no horizon, no cast shadow, no gradient, no photographic room or full-size props, zero halo or color bleed onto field, true designed colors unaffected by gray."
- `motion_cadence_lock` (verbatim):
  "Stop-motion stepped frame-by-frame cadence with subtle frame-to-frame clay surface pulse, re-sculpted squash/anticipation/settle, handmade stepped secondary motion, and locked miniature camera moves; zero smooth digital interpolation, zero CGI plastic sheen, zero full-scale live-action physics."
