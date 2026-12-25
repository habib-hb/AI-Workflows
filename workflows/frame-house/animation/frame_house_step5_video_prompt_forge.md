# Frame House ANIMATION — Step 5: Video Prompt Forge
## Input Packet
This file + SHARED codes + prompt pack zip + explicit generator spec platform/max_ref_images/max_duration_sec/aspect_ratio/ref_syntax. Missing field stops, never guess.
## Packing and Pruning
One handoff zip seg-01..NN or root. Pack floor(max_duration/5) beats/segment, <5 incompatible. Prune priority (highest to lowest): 1. last-frame (seg-02..NN only), 2. action/outfit/base, 3. primary location, 4. hero prop, 5. secondary char, 6. secondary crops. Never drop mandatory floor: tiers 2+3 on seg-01, tiers 1+2 on seg-02..NN; if mandatory floor exceeds max_ref_images, stop. Tie tier2 entry>action>exit, tier4 identity>scale.
## Segment Files
seg-01 01-=Image1. seg-0M 00-last-frame-from-seg-<MM>.png=Image1, 01-=Image2. Reference Index prints prefix+Image N. Assets 01-<basename> upload order.
prompt.txt: style-lock verbatim + motion_cadence_lock verbatim, avoid photorealistic upgrade, glossy 3D, live-action skin/cloth physics; Reference Index; no proper names (visual handles + Image N only); Entry state; character motion_voice cues (subordinate to motion_cadence_lock); timed action actual timestamps/camera/dialogue; Exit state; Avoid including "NO ON-SCREEN TEXT: no subtitles, captions, titles, watermarks, UI, or rendered lettering anywhere in frame. Physical in-world text only where explicitly scripted verbatim.".
readme.md: settings, upload checklist (clean native PNG last frame, rename exact), verification identity/motion/seam, actual duration.
## Freeze
Missing asset emits {"ticket":"STEP3-SIDELOOP","missing_asset":"<path>","beat_id":"beat<NN>","reason":"<why>","firewall_slot_1":"<sheet>"}; Step3 produces, manifest updates, Step4 rebuilds, then resume. No ad-hoc generation.
