# Frame House — Logs: Run Log

The run log is the workflow-level memory: one entry per run milestone, gate,
and lesson. Per-run detail (candidate scores, fail codes, repairs) lives in
each run's `qa-log.md` and `manifest.md` under
`~/workspace/frame-house/runs/<run-id>/`; this log records what future runs
must not relearn the hard way.

## Log format

```markdown
### YYYY-MM-DD — <run-id or workflow event> — <milestone>
- Medium / ratio / dialogue: <locks, if a run>
- Gate state: Gate 1/2/3 approved/pending, by Habib, date
- Assets: sheets/plates/keyframes locked, counts
- Picks/repairs: winners, fail codes, reruns used
- Lesson / taste note: one line future runs should honour
```

Rules: append, never rewrite history; correct with a new dated entry that
names the correction. Record thinking/writing model per run (Gemini latest available frontier preferred at
High thinking, currently Neon High; fallback another frontier at High, e.g. Hydrogen High; exact model used) and image rule
compliance (Flow + Nano Banana 2.1 native 1K, no upscaling — always; Muse
image generation only for an explicitly requested test; note any `FILE-1K`
incident). Record gate approvals only
when Habib explicitly gave them.

## Anti-repeat / taste notes

Standing notes checked before Step 1 of every run; add to this section as
Habib's picks and rejects teach taste:

- Seven timestamp keyframes (t=0, 5, 10, 15, 20, 25, 30), never grids,
  panel carousels, or cropping: one image per prompt, x4 candidates, each
  next frame written from the action possible in the preceding 5s with the
  previous selected keyframe attached as reference plus character/prop/
  location/scale sheets; camera/action/geography continuity, setup cut
  declared only at an interval boundary; one main verb per interval;
  five-second timing check before generation. Historical grids stay historical.
- Motion cards + readability (Habib, 2026-12-19): seven hero keyframes are
  the spine, six motion cards carry main verb/camera start→end/character,
  prop and animal paths/secondary motion/dialogue-sound/start-turn-land and
  segment reference pack; **no animatic now**. Action readability decides
  shot scale — small subject/action unreadable wide gets closer closing push
  or intermediate insert(s) at flexible action-peak timestamp(s), multiple
  if needed, same scene/light/geography/screen direction/scale with clear
  return to next hero frame. Wide establishes where; closer shows what.
- JSON-hybrid prompts (starter + raw JSON); preview-screen x4, download best
  (two only if too close); one rerun then best-available with defects noted.
- Variant sheets/plates inherit the approved base as strict ingredient;
  text-only variants are unlocked drafts.
- Scale and Proportion Sheet after base refs approve (originals attached):
  shared ground line, true relative heights, anchors, head units, eye-level
  line, written cm/ratios matching image; Gate 2 includes it; keyframes carry
  it as slot or `scale_lock`; QA checks character/animal/prop scale every frame.

- Previous-frame mishap guardrail: next-frame prompts measured from the
  actual selected previous frame, never imagined coordinates; previous frame
  dominant slot_1 edit master, supporting sheets minimal (dilution invites
  scene rebuild); do-not-move landmarks, movement path + end position,
  changed vs identical in every prompt; QA landmark overlay check, geography
  rebuild rejected (`GEO-REBUILD`/`PREV-MEASURE`).
- Prompt-audit anchor fix: fewer measured centre-point anchors (feet/crown,
  furniture corners, rail line, perch, prop start/end, leap landing, one
  horizon), no invented percentage boxes conflicting with scale/depth;
  explicit leap direction toward/away; object-state emptying, duplicate
  object reject; changed/identical priority; prompt-contradiction preflight
  before generation (`PROMPT-CONFLICT`/`OBJ-DUP`).
- Lived-in and specific beats pristine and generic, in every medium.
- Anime: painted haikei behind crisp cel; held frames are grammar, not filler.
- No baked subtitles anywhere; dialogue language locked at intake.
- Thinking/writing vs image route (Habib correction, 2026-12-19): heavy
  thinking/prompt writing goes to Gemini's latest available frontier model at
  High thinking (currently Neon High), writing/thinking only — never image
  generation in Gemini. Muse supplies context and collects/verifies Gemini's
  thought, then transfers approved prompts into Flow. Production images are
  Flow + Nano Banana 2.1 native 1K only; Muse image generation only when
  Habib explicitly requests a test.
- One idea/prompt/QA judgement per Gemini message; never all seven keyframes at once.
- (Add per-run taste steering here: preferred shot sizes, palette leanings,
  character/prop treatments Habib starred or rejected, with run references.)

## Per-run record checklist

When a run starts, open its entry and keep these fields current; close the
entry at Gate 3 or abandonment:

- Run ID, title/logline, format (story/ad), pilot or full run.
- Locks: medium, ratio, dialogue language + gloss, style lock version,
  colour script version.
- Models: Gemini thinking/writing model per stage (latest frontier, High;
  currently Neon High), image route confirmation (Flow + Nano Banana 2.1
  native 1K, no upscaling; Muse image gen only explicit test),
  account/environment.
- Gates: Gate 1 / Gate 2 / Gate 3 dates and Habib's exact decision.
- Assets: sheets, plates, seven timestamp keyframes locked; candidate counts;
  reruns used per unit; fail codes seen.
- Outcome: approved / approved with compromises / parked, archive bundle
  path and shareable link when created.
- Lesson: the one thing the next run should do differently.

## Entries

### 2026-12-18 — Frame House created — Gate 1 pack in production
- Workflow founded to previsualise mostly 30s AI video stories/ads: mini story
  bible + 5s-beat BeatSheet (While = during-state/action, Then = possible next
  scene/action), character/prop/location reference sheets, per-beat seamless
  2x2 storyboard grids cut into 4 editorial sceneshots.
- Architecture synthesised from Gemini Neon High Gate 1 material plus source
  concepts Castkit (character/outfit sheets), Scenecraft (location plates),
  and Story Bible Builder (scaled to a mini bible), adapted to panel reality:
  workflow docs in the MindSlide Editor Panel (Router + Steps + Reference +
  Logs), run material local under `~/workspace/frame-house/`.
- **IMAGE RULE locked by Habib: Nano Banana 2.1 native 1K only, NO upscaling.**
  Nano Banana 3 parked/future, not to be used yet. Stated prominently in
  Router, platform configuration, and every generation step.
- Mediums locked as a set: cinematic, iPhone, TVC, anime, general animation,
  each with anti-AI lived-in grammar; anime adaptation includes style lock,
  painted haikei backgrounds, colour script, cel/line discipline, expression
  sheets, held frames/limited motion. Anime dialogue English; iPhone pilot
  Bangla dialogue with English gloss; dialogue language locked at intake.
- Gates locked: Gate 1 bible/BeatSheet approval, Gate 2 reference sheets
  approval, operator auto-picks grids (x4 candidates), Gate 3 final review.
  One QA rerun, then stop/report. Multi-message Gemini protocol locked: one
  idea/thought/prompt per message, never all six beat prompts in one message,
  one sheet prompt and one QA judgement per message, lock/review before the
  next unit builds on it, max one fenced prompt per message.
- Archive direction: shareable links only, no database/feedback yet; Vercel
  archive app built last via Antigravity; Step 5 prepares only the handoff
  bundle spec.
- **Pilot scope:** Pilots A/B/C at Beat 1 test scope first (prove bible →
  refs → one beat grid → slice per pilot medium) before any full 6-beat run.
- Gate state: workflow Gate 1 pack in production; no pilot run approved yet.

### 2026-12-19 — Frame House workflow — temporal redesign + pending rules folded in
- Habib approved the temporal redesign after Pilot B's grid read as four
  editorial highlights that would force frantic cuts/teleporting action in
  5s: beat = one continuous shot by default, max two setups with declared
  cut (panels pair Q1–Q2/Q3–Q4), four panels = keyframe states along the
  camera/action arc with timing allocation, one main verb per 5s, connective
  motion and geography lock per panel, animatic clock test before generation.
  QA now rejects camera/action teleportation, pose-for-camera display, and
  undeclared setup changes. Editorial-highlight language removed workflow-wide.
- Pending approved rules folded into the docs in the same pass: JSON-hybrid
  prompts (2026-12-18), preview-screen/download-best-or-two-close and
  best-available-after-one-rerun with defects noted (2026-12-18), and
  variant-inherits-approved-base as strict ingredient (2026-12-19).
- Historical note: Pilot A/B/C Beat 1 grids were made under the old editorial
  model; Pilot A prose prompts remain the control sample. Remakes follow the
  temporal model.

### 2026-12-19 — Frame House workflow — Scale and Proportion Sheet added
- Habib approved adding a Scale and Proportion Sheet: after base character/
  prop/location refs are selected/approved, one lineup on a shared ground
  line generated with the originals attached as strict ingredients —
  characters/animals at true relative height, hero props true scale
  (in-hand/against-torso), environment anchors (bench/fence/counter/door)
  as elevation elements, head-unit markers, shared eye-level line, written
  cm/ratios in JSON matching the image exactly. Part of Gate 2; Step 4 uses
  it as a reference slot when free, otherwise as written `scale_lock`; QA
  fail codes `SCALE-SHEET`/`SCALE-REL`; grid QA checks character vs anchor,
  animal vs rail/bench, prop vs fingers/hand. Reason: identity sheets lock
  appearance, nothing locked relative size (oversized keys, growing cat,
  drifting bench/fence heights in pilot grids).

### 2026-12-19 — Frame House workflow — timestamp-keyframe redesign (grids superseded)
- Habib simplified the workflow: instead of 4-image carousel/grid panels cut
  by cropping, a 30s run is **seven timestamp keyframe screenshots at
  t=0, 5, 10, 15, 20, 25, 30**, bounding six 5s intervals that can later
  serve as first/last-frame video segments. One image per prompt (x4
  candidates still, preview-screen/download-best, one rerun then
  best-available). Each next frame is written logically from the action that
  can happen in the preceding 5s, with the **previous selected keyframe
  attached as reference** alongside character/prop/location/scale sheets so
  prompt adherence stays synced and contextualised. Camera/action/geography
  continuity holds across an interval; a cut is declared only at an interval
  boundary. BeatSheet becomes the interval sheet (While/Then, opening/closing
  keyframe states, one main verb, connective motion, animatic clock test);
  archive becomes a seven-frame timeline with interval notes/prompts and
  per-interval first/last-frame fields. Temporal, scale, variant-inherits-
  base, JSON-hybrid, and preview rules carry over adapted. QA codes
  `GRID-OUTPUT`/`PREV-FRAME` replace grid-slice codes. All prior grids
  (Pilot A/B/C Beat 1, temporal and 4x4 tests) are historical only.

### 2026-12-19 — Frame House workflow — previous-frame mishap guardrail
- Pilot C t=5 first attempt broke continuity: cat leaping over the tracks
  instead of from its fence perch over the platform, fence rebuilt behind
  the bench, camera widened, thread tails became long ribbons. Diagnosis
  (Habib, 2026-12-19): prompt coordinates were imagined for a planned t=0
  rather than measured from the actual selected t=0 frame, and seven
  reference ingredients diluted the previous frame into mere inspiration,
  so the model rebuilt the scene instead of continuing it.
- Guardrail added workflow-wide: next-frame prompts are written/measured
  from the actual selected previous frame (subject/landmark positions,
  horizon, camera), never imagined coordinates — actual frame wins over
  plan; previous frame is the dominant slot_1 edit master with supporting
  sheets kept minimal (dilution warning); every next-frame prompt carries
  an explicit do-not-move landmark list, per-subject movement path + end
  position in the frame's real geography, and changed vs identical lists;
  QA runs a landmark overlay check against the previous frame and rejects
  geography rebuilds outright. New fail codes `PREV-MEASURE` and
  `GEO-REBUILD`; `PREV-FRAME` extended to cover dilution.

### 2026-12-19 — Frame House workflow — prompt-audit anchor fix
- Audit of Pilot C t=0/t=5 Gemini prompts (Habib approved fix, 2026-12-19):
  actions/positions were specified in detail but over-specified with
  contradictions — horizon y≈55% from top at t=0 vs y=50% at t=5 while
  claiming identical; cat predicted on platform at t=5 in one place and
  still launching from fence in another, with leap direction ambiguous
  relative to the key; cat/key percentage boxes conflicted with stated cm
  scale ratios and depth; fence summary geometry conflicted with detailed
  receding geometry; ranges everywhere instead of centre-point anchors;
  Muse-gen t=5 duplicated the key (held and still in clover) despite an
  empty-clover changed item.
- Fix added workflow-wide: small measured-from-actual-previous-frame anchor
  set as centre points (subject feet/crown, bench/furniture corners,
  fence/counter rail line, animal perch point, hero-prop start/end points,
  leap end/landing point, one horizon); invented percentage boxes removed
  where they conflict with scale/depth; scale ratios reconciled with screen
  size and depth plane; leap/movement direction explicit toward/away from
  subject; object-state emptying rule with duplicate-object instant reject;
  changed vs identical given explicit priority; mandatory
  prompt-contradiction preflight (horizon, end position, scale box, geometry
  summary, object count) before generation. New fail codes
  `PROMPT-CONFLICT` and `OBJ-DUP`.

### 2026-12-19 — Frame House workflow — motion cards + action-readability inserts

- Habib approved the seven-hero-keyframe spine plus six interval **motion
  cards**: main verb, camera start→end/hold, character/prop/animal paths,
  secondary motion, dialogue/sound cue, three micro-beats in words
  (start / turn / land), and a segment reference pack (first + last +
  intermediates + motion card + previous selected frame + needed locked
  sheets/scale lock).
- **No animatic** is assembled at this stage; the former animatic clock test
  is a text-only five-second timing check, and Step 5 reviews still timeline
  + motion cards unless Habib separately asks for an animatic.
- **Action readability decides shot scale:** small animal/prop/hand/contact
  action that cannot read in a wide/medium-wide frame is not forced there.
  Use a closer closing hero frame via plausible continuous push, or
  intermediate insert frame(s) at flexible relevant timestamp(s)/action
  peak(s) — not fixed at 2.5s — with **multiple intermediates permitted if
  the scene needs them**. Inserts are one image per prompt, x4, chained from
  the previous selected frame, same scene/light/geography/screen
  direction/scale, declared cutaway/push, clear return to next hero frame.
- Archive timeline/run.json now include intermediates and motion cards;
  QA adds `ACTION-READ` and `INSERT-CONT`.

### 2026-12-19 — Frame House workflow — Gemini/Flow route correction
- Correction after Muse used its own image generation for a Pilot C insert
  test without Habib asking for that route in that step: Frame House
  production images are generated **only in Flow with Nano Banana 2.1 native
  1K, no upscaling**. Muse image generation is allowed only when Habib
  explicitly requests a Muse image-generation test, and such output is not a
  locked production asset unless Habib separately approves it.
- Heavy thinking and prompt writing go to **Gemini's latest available
  frontier model at High thinking — currently Neon High** — for writing/
  thinking only. Gemini must not generate Frame House images. Muse gives
  Gemini context, collects and verifies its thought/output, and transfers
  approved prompts into Flow verbatim where required. No silent Muse
  substitution for heavy thinking or production image generation.

### 2026-12-19 — Frame House workflow — Gemini frontier fallback clarification
- Habib clarified model selection: prefer Gemini's latest available frontier
  model at High thinking, currently **Neon High**. If Neon/the latest frontier
  is unavailable, use another available Gemini frontier model at High
  thinking, e.g. **Hydrogen High**, rather than stopping. Future latest
  frontier models become the preferred selection, with the same fallback logic
  applying. Record the exact model and thinking level used per run. This
  corrects the prior stop/report-or-approved-fallback wording.

### 2026-12-19 — Frame House workflow — insert shot-scale contract

- Habib approved: intermediate action inserts must declare subject
  screen-height % target (small-animal close-up approx. 35-45% of frame
  height), exclusions, deliberate camera angle/position change from hero
  wide, cutaway vs push type, motivation element entering at an edge, and
  return state. Close-up prompts must not demand full
  geography/student/bench/track; only continuity cues needed.
- QA rejects inserts still wide/medium-wide or subject below target under
  `ACTION-READ`.
- Diagnosis: Pilot C t=4 insert was only slightly closer than t=0/t=5
  because prompt demanded student/key/cat/bench/fence/platform/track and
  return geography in one frame, pulling camera back wide; QA accepted
  continuity over shot scale. It did not serve cinematic or generation
  purpose as a cat-jump close-up.

### 2026-12-19 — Frame House workflow — motivation-element spatial logic + previous-frame texture lock

- Habib caught two defects in the Pilot C t=4 cat close-up insert:
  (1) the key's blue thread entered frame huge and disconnected beside the
  cat — position, proportion, and distance all illogical, since the student
  holding it is far off-screen in the wide geography; the prompt had
  demanded a thread motivation element at the edge without checking spatial
  logic. (2) The close-up fence rendered white while the t=0 selected
  frame's fence is brown weathered timber — story-document wording
  ("peeling white timber fence") overrode the previous frame's actual
  rendered texture.
- **Motivation-element spatial-logic rule:** an edge motivation element
  (thread/prop/hand/sleeve) appears only if its spatial position,
  proportion, and distance from the subject are logical in the actual
  geography; otherwise omit it and imply it through gaze/body/screen
  direction. Thread/prop scale is judged relative to subject and true
  distance; QA rejects oversized/floating/disconnected elements
  (`MOTIVATION-SCALE`).
- **Previous-frame texture lock:** texture/material/colour/weathering of
  carried elements in the previous selected frame are a strict lock for
  inserts and next frames and win over story-document descriptions.
  Prompt preflight flags doc-vs-frame conflicts and resolves frame-wins;
  QA rejects mismatch (`TEXTURE-LOCK`), e.g. white-vs-brown fence.
- Pilot C t=4 close-up to be regenerated under both rules: no visible
  thread (cat gaze implies it off-screen), brown weathered fence texture
  locked from t=0.

### 2026-12-19 — Permanent general preflight gate (not a one-scene fix)

- Habib clarified the motivation/texture rules above are **permanent
  workflow law for every run**, not a Pilot C patch: Gemini must not be
  able to repeat this class of mismatch. Strengthened accordingly:
  mandatory preflight conflict table on **every** hero frame and insert
  (story doc vs previous selected frame vs reference sheets — texture,
  material, colour, weathering, light, geography, scale, motivation
  spatial logic), previous frame wins every row, unresolved conflict
  **blocks generation**, prompt JSON must carry `texture_lock` +
  `motivation_spatial_check` + resolved `preflight_conflict_table`, and
  Muse verifies Gemini's preflight before Flow submit, rejecting missing
  fields/tables or doc-over-frame wording (`PREFLIGHT-CONFLICT`).
  `MOTIVATION-SCALE` and `TEXTURE-LOCK` are permanent QA codes. Generic
  examples live in Router/Step 4/templates/QA; Pilot C remains only the
  logged example that exposed it. No regeneration was run under this
  entry — workflow change only, pending Habib's resume call.

### 2026-12-19 — Frame House workflow — location-transition / plate-reuse rule

- Habib caught Pilot C t=10 reading as the t=5 background plate redressed:
  same sky/cloud structure, fence, horizon, and platform, with the bench
  swapped for the locker shelter — neither logical nor aesthetic as a
  different place. Cause: previous-frame-as-dominant-edit-master plus
  texture/geography locks overpowered the location change, and no locked
  destination plate governed the new geography.
- **Permanent general rule (every run/medium):** a declared move to a
  different place/sub-location/setup is a location transition. The
  destination needs its own locked Step 3 plate before its first
  keyframe; on the transition frame **slot_1 is the new location plate**
  (dominant geography master) and the previous selected frame is slot_2
  identity/action/prop-state continuity only, never background.
- **Four layers must visibly change:** (1) sky/background plate (cloud
  arrangement, horizon silhouette), (2) midground geography
  (fence/rail/building lines, vanishing, landmarks), (3) foreground
  ground pattern + light/shadow patches, (4) destination set
  dressing/furniture. **Locked:** identity/markings, wardrobe, prop
  form/count/state, relative scale, style/medium, colour-script slot,
  light direction/temperature.
- Prompt JSON carries `location_transition_check` inside the mandatory
  preflight; Muse verifies before Flow submit. Cloned background with
  swapped furniture is QA instant reject `PLATE-REUSE`; best-available
  cannot rescue it. Pilot C t=5→10 to be redone under this rule.

### 2026-12-19 — Frame House workflow — acting system (Acting Pose Sheet + acting_block)

- Habib flagged character acting as weird/bland: bodies placed correctly but
  not living — movements, expressions, and reactions felt unrealistic.
  Diagnosis: prompts described positions, not intention; expression sheets
  covered faces, not body acting.
- Permanent fix, all runs/mediums: Step 1 interval sheet carries an acting
  row per subject (want, obstacle, tactic, body verb, gaze timing, hand/paw
  task, weight shift, partner reaction, settle). **Acting Pose Sheet is
  mandatory at Gate 2** for every hero character/animal, anchored to its
  approved base sheet (six intention poses; species-true animal equivalent).
- Every hero/insert prompt JSON carries mandatory `acting_block` per visible
  subject; missing/generic acting blocks generation
  (`PREFLIGHT-CONFLICT`), Muse verifies pre-Flow. Motion cards and archive
  video packs carry the acting row.
- QA codes `ACT-BLAND01`–`ACT-BLAND09`: mannequin stance, blank/label face,
  idle/display hands, neutral spine, locked gaze/head/body, posed endpoint,
  frozen secondary motion, no partner reaction, species-generic animal.
  Posed/mannequin overall = rerun once before best-available.

## Location plate sequence lock (2026-12-19, supersedes earlier slot rules)

The approved Step 3 location plate for the frame's current place is **slot_1
geography master on every hero keyframe and every intermediate insert** in
that place — including same-location frames, close-ups, cutaways, and the
first frame after a transition. The previous selected frame is never slot_1
when a location plate exists; it is slot_2 (action/identity/prop-state
continuity only) or later. No frame in a known place may be generated from
previous-frame geography alone, and no insert may omit the plate because it
is closer: a close-up inherits the plate's architecture, furniture geometry,
grid counts, placement, materials, and light patches, cropped — never
redesigned.

Every location plate carries a written `geography_fingerprint` locked at
Gate 2/Step 3 and copied verbatim into every frame prompt for that place:
architecture shell (posts, rafters, walls, openings), horizon/sky boundary,
fence/rail/building lines, furniture and storage geometry with exact counts
and grid orientation (e.g. locker 2-wide x 3-tall, never transposed),
placement of each fixed element in frame geography, ground pattern, fixed
light/shadow patches, and forbidden substitutions. Prompt JSON must carry
`geography_fingerprint` plus `location_plate_ref` naming the plate file/ID.

Before Flow submit, the script gate verifies an `attachment_manifest`: ordered list of
slot number, role, and exact filename for every ingredient actually attached,
checked one-by-one against the prompt's `reference_slots`. Slot_1 must be the
current location plate file itself. Any missing plate, wrong plate, slot
order mismatch, prompt naming a slot that was not attached, or attached file
not named in the prompt is a hard block: **do not submit**. Fix the manifest
or the prompt first; never disclose-and-proceed.

QA code `LOC-CONT`: house/shelter structure, locker/furniture geometry or
placement, architecture, or fixed geography differs between frames of the
same place, or the plate was not slot_1, or the attachment manifest did not
match the prompt. Instant reject, best-available cannot rescue, rerun once
with plate slot_1 and fingerprint locked; still broken = stop/report. This
sits beside `PLATE-REUSE` (wrong/old plate cloned across a transition);
`LOC-CONT` is the same place rebuilt differently frame-to-frame.

Log 2026-12-19: Pilot C t9.5 insert locker 3x2 vs plate/t10 2x3 and shelter structure drift exposed plate omission on inserts; permanent plate-slot1 + fingerprint + manifest + LOC-CONT lock added.

## Log 2026-12-21 — Optimization law applied to workflow docs (Habib approved)

Historical note: every mention above this entry of x4 candidates, auto-pick, preview screening,
QA reruns, best-available picks, and Muse QA judgement describes the superseded pre-2026-12-21
workflow and is retained as history only, not operative law.

Operative from 2026-12-21: Prompt Context Files (panel folder after Logs; six PCFs pending Gemini
Neon High authoring after limit reset 18:45 Asia/Dhaka, resume in the same authoring chat) as lean
self-contained operative extracts; fresh Gemini chat per operation attaching ONE PCF + script-assembled
capsule + actual images; exact attachment packet, upload failure stops the leg; plate always slot_1,
previous frame always slot_2; prompt+sidecar persistence gate via `framehouse_plumbing.py`
(one mechanical bounce to Gemini, then stop/report); x1 generation everywhere; Habib-commanded batch
model, frames sent defective or not, Habib judges/root-causes, regeneration only on his order;
deterministic plumbing mandate; panel sync via `savedocumentfromfile` + `documenthash` verification.
Gemini Neon High mechanism brief (Message 1) guided the doc change map; plumbing script tests 8/8.

## Log 2026-12-21 — ANIMATION variant core docs authored (adaptation entry)

Historical note: entries above are the shared pre-split workflow history,
copied verbatim as this variant's inherited log; superseded wording in them
is history, not operative law for Animation runs.

Operative for this variant from 2026-12-21: `workflow-animation/` holds its
own Router, platform configuration, Steps 1–5 (Step 4 renamed keyframe
forge), defect-codes/repair reference, style index, prompt templates, and
this log. Animation only (anime/2D/3D/clay-stop-motion/other-animation),
one named style file per packet with the step file, capsule, and actual
images in a fresh chat per operation/interval. Mandatory verbatim 5-axis
style lock (proportion; linework/shader/clay surface; colour script;
texture tier; motion language); head-unit/ratio scale; Expression Sheet
and Acting Pose Sheet mandatory in Step 2 maps and Gate 2; family
flat-gray closes (settei / 3D turntable / clay maquette), head attached in
all panels; haikei plus 2D/3D/clay background separation; Plate B scoped
to held population architecture; geography_fingerprint in Step 3 map and
every frame prompt; run.json references_used includes acting + expression.
Slot jurisdiction resolved: plate slot_1 wins fixed architecture/geography/
furniture grids, previous frame slot_2 wins carried texture/material/
colour/weathering, blocking, prop/wardrobe state, both override doc/
capsule, sheets govern unshown detail. Nano Banana 2.1 native 1K, x1,
persistence gate one bounce, batch chaining without freeze, Habib judges;
no operator visual QA/selection/regeneration. Not panel-synced by this
authoring pass; panel sync remains a separate Habib-approved step.
