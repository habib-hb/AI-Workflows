# Frame House LIVE ACTION — Step 1: Story + Beat Sheet (Gate 1)
## Input Packet
This file + style file + story brief + optional runtime (default 30s, multiple of 5, round up). One Neon High chat. Style file must supply Capture & Look Lock string, cs-slot palette tokens, casting ground block, verbatim camera_rig_lock; missing stops.
## Laws
Beats 5s. Visual handle 12-25 words, no proper names. Beat action "<ongoing> WHILE <action>; THEN <turn>". Scale cm and lead height, never head-units. Outfit slugs lowercase, index0 base, each slug: 8-20 word handle. story_identity Y only logline/plot-changing. hero_furniture yes only close-up/key-detail beat. ActionSheet Y only extreme expression/acrobatic pose. Every named object in prop inventory; hero if touched/close_up/recurring/story_identity any Y.
Colour-script slots use exact tokens `cs-01`..`cs-04` supplied by the style file; each beat selects one `cs-slot` and copies its palette verbatim.
Physical in-world text (signage, packaging labels, garment prints) must be scripted inside the relevant handle or beat prose as exact words in `"double quotes"` with language (if non-English), material/colour, size, and physical placement — never paraphrased and never inserted as an exception inside verbatim `no_text_rule`.
Beat lighting specifies direction relative to camera, quality (hard/soft/raking), temperature, and falloff — never studio or cinema fixture names; tie every colour accent to a visible surface or physical light source.
## Output Skeleton (exact headings)
1. ## Style Lock & camera_rig_lock (Verbatim)
2. ## Story Bible — logline, tone, visual world rules, runtime, visual traits.
3. ## Beat Sheet — Beat <NN> (00s-05s) | Location [loc-slug] primary_crop 01-wide|02-reverse|03-left34|04-right34 | Furniture [furn-slug|none] | Cast [char-slug (outfit)] | ActionSheet Y/N | Props [prop-slug crops 01,04|01-04|none] | Action while/then | Camera | Dialogue/Audio | Continuity In/Out | Colour/Light [cs-slot]: palette | time+light direction.
4. ## Character Inventory — id|visual_handle|role (exactly one lead)|outfit_states slug:handle|cast_variants 1|scale anchor (`<N> cm (lead)` or `<N> cm (+/-<D> cm vs lead, eye/shoulder landmark)`)|never_drift (2-4 specific physical drift bans; anchor any permanent scar, mole, piercing, or tattoo to a fixed anatomical landmark, left/right side, and cm/mm size)|performance_lock (10-20 word prompt-ready voice timbre/cadence — or `silent` — plus movement/stillness habit).
5. ## Location Inventory — id|EXT/INT|visual_handle|shared_world_links loc ids|none|hero_furniture yes/no+furn-slug.
6. ## Prop Inventory — id|visual_handle|touched|close_up|recurring|story_identity|class auto|sheet auto.
7. ## Hero Furniture Inventory if any — furn id|location_id|handle+exact counts+cm dimensions|source_crop.
## Gate 1
5 lines: duration, beats, forecast N chars x1 M locs x1, hero props, WAIT FOR HABIB GATE 1 APPROVAL.
