# Frame House ANIMATION — Step 4: Prompt Pack
## Input Packet
Manifest + Step1 beat sheet + registered character/location/props/non-generator-ref files + SHARED codes. Deterministic script/code only.
## Pack
index.html beside <project_slug>-prompt-pack.zip. Paths/locks/coverage from manifest, beat prose Step1. Zip manifest.json, style-lock.txt, motion_cadence_lock.txt, beat-sheet.txt resolved from beats[], character/, location/, props/, non-generator-ref/. Script writes `style-lock.txt` and `motion_cadence_lock.txt` directly from `manifest.json` fields `style_lock` and `motion_cadence_lock` (UTF-8, no trailing newline) before running Mechanical Gate #4.
Resolution: loc->location_crops+furniture; char base->characters base; char state->outfit+action; hero prop->hero_props; non-hero->"<id> (non-hero, text-only)".
## Mechanical Gate
1 zero archive/ in zip. 2 every hero prop 4 crops, coverage true. 3 every assets/beats/approved_characters/beat-sheet path exists in zip, exempt style_file, approved_locations_source, non-hero tags. 4 style-lock byte+hash match, motion_cadence_lock.txt byte match, PENDING_TOOL_HASH stops. 5 track ANIMATION. 6 x1 check: zero -var[A-D]/-world[A-D] filenames or selection_lock keys; exactly 1 character/char-<slug>-base.png per character and 1 approved_locations_source per location.
## Gate 4
Render index.html contact sheets beside resolved beats, Download CTA links zip. WAIT FOR HABIB GATE 4 APPROVAL before Step5.
