# Checklists

Run the pre-flight before every generation call (or batch), and the QC on every result before it goes to
the owner. Pipeline QC still applies on top: `narrow-gate-stills` §5, `narrow-gate-hooks` §6,
`narrow-gate-finishing` checklist, `ng-design-lab` §4.

## Pre-flight (before spending)

**Brief and idea**
- [ ] The five-line brief exists: destination, one idea in one sentence, the one-second read,
      references and what each lends, production route.
- [ ] One idea only: one word or two short lines, or one object, or one action.
- [ ] Destination format is set: 4:5 art at 2K, 4:5 site 1600 × 2000, 1:1 listing, 9:16 1080 × 1920
      (composition.md).

**Words and print rules**
- [ ] Every word is in quotes and spelled letter by letter; word spaces named; unwanted punctuation
      banned. Scripture is KJV exact. No claims about the viewer's religion.
- [ ] Ring or curved type, or long lines, will be re-set in code rather than trusted to the model.
- [ ] Garments in photos are generated blank; the real print goes on with `print_fit.py`. Lettered prints
      only with the print panel facing the phone (within 10°; 10–20° only measured with `--turn`), wherever
      the person stands in the frame.
- [ ] The garment reference is the truth sheet, with print size and position from `truth.json`; video
      has an on-body fit image and the fit-only clause.

**References**
- [ ] 2–3 references attached, each with a role ("ONLY for ...") and an exclusion in the same sentence.
- [ ] No reference carries something you don't want (motion blur, a shadowed set, text, a recognisable
      layout). No other people's AI images; no artist names.
- [ ] UGC: the template is a real top-performing phone photo; take the vibe, not the place.

**Material, light, lens (artwork and photos)**
- [ ] Construction is stated (how it is physically built), so letters don't fall back to a stock font.
- [ ] Material reads: chrome has hard bands and a named studio; gloss has broad gradients plus one tight
      hotspot; jelly has a backlight; glass has something to refract and bright rims (materials.md).
- [ ] Light is named by source, size, position and colour, not mood (lighting.md).
- [ ] Lens, height, angle and depth of field are named, with the visible result (lenses-camera.md).
- [ ] The register is right: render words for artwork, capture words for photos; no "8K, cinematic,
      masterpiece, bokeh" on photos of people.

**Photographic factors (photos and clips; photography-factors.md)**
- [ ] Exposure: what must keep detail (white or black garment), and the depth of field.
- [ ] White balance and light colour: neutral for product truth (site, PDP, product); mixed light only on
      purpose (UGC). Social frames: the scene's light may tint the garment; truth is checked later on a
      whole-frame white-balanced copy (owner 11-30).
- [ ] Focus point named (print, near eye).
- [ ] Lighting quality: hard or soft, direction, falloff; shadows agree with the place and weather.
- [ ] **Social frames, scene light** (SKILL.md rule 14; lighting.md "Social frames"): each source is an
      object with side, height and distance; the clause says what it lights on her body, where it falls off
      and its colour; every visible light lands on her (a bright window behind wraps her edge); contact
      shadows written for every hand or foot on a surface; depth layers in metres. No fill "behind the
      phone" or "from the camera", no "white wall bounce fill", no "natural HDR", "evenly lit" or "studio".
- [ ] **Social frames, focus and outline:** phone deep focus, "her outline is not cut out"; no "soft
      backgrounds", "f/2", "bokeh", and no "sharp", "crisp" or "detailed" about the person.
- [ ] Styling: fit; site, PDP and product: garment brand new and freshly steamed (fresh-garment clause);
      social frames: "brand new, worn for an hour: soft drape folds …" (materials.md §8 social variant);
      never the words "creases", "wear" or "natural wrinkles"; drawcords and cuffs; own unbranded
      accessories; hair off the print.
- [ ] Pose and gaze (product pages: `ads/editorial/POSES.md`, checked with `ads/src/pose_check.py`): one action mid-motion; hands specified; gaze rule for talking clips; at most one
      person looking into the lens.
- [ ] Framing: headroom, lead room, crop points not at joints; safe zones for 9:16.
- [ ] **Phone placement** (social stills, frame 0, clips with people; SKILL.md rule 12): the clause names
      what holds the phone, its height in m, its pitch, its angle across the room, the lens, the distance
      and the subject's x as % from the left; the video prompt repeats it word for word and says the frame
      does not re-centre on her. No banned camera word ("centred", "symmetrical", "middle of the frame",
      "square to the lens/camera", "spine down the middle", "parallel to the wall", "level horizon"; full
      list in lenses-camera.md), or the exception is named (direct address, 0.5×, mirror selfie, same-spot
      series). Site and PDP gallery, product, flat and floating shots and artwork are exempt.
- [ ] The batch varies: skits at most 3 in 10 within 45–55%, about 40% touching a side edge, about 1 in 4
      with a soft foreground, a second or partial person in about 1 in 3 (`ANTI-AI-LOOK.md` §12).
- [ ] Place: real and lived-in for UGC and frame 0; no staged arches or courtyards.

**Composition and constraints**
- [ ] Fill asked about ten points below the target, with "generous empty margin"; the ground is one
      flat colour that keys cleanly.
- [ ] Palette has 2–4 named colours; the garment colour is counted; contrast holds at 180 px.
- [ ] A **Keep** line states the wanted end state of usual failures (single sharp layer, rolled rim,
      plain seamless ground).
- [ ] The **Exclude** line, if any, is last, short, concrete, and lists only real risks
      (negative-prompting.md).

**Printability (artwork)**
- [ ] DTG or DTF route chosen per garment colour; no white glows or soft fades for dark garments; no
      strokes under 1 pt at print size; no big dark floods on dark garments; no neon.
- [ ] Puff, foil, rhinestones and embroidery claims match what Printify can make (materials.md §7).

**Spend**
- [ ] Price quoted from `get_price`; count and total stated; within the owner's cap; pilot first.

## Post-generation QC (every result)

**Letters and prints**
- [ ] Every letter read at 100%: spelling, no ghost or blurred copy, no extra letters, no apostrophes,
      counters open, nothing hidden by rings or hands.
- [ ] Garment prints are the real file via `print_fit.py`: right size from the mockup ratios, angle from
      the seams, ink takes the fabric colour, nothing mirrored.
- [ ] Placement passes `ads/src/print_place_check.py check` (ads/editorial/PRINT-PLACEMENT.md): centre on the
      collar or the garment's centre mark (hood point, back-neck tape; `--cue`) within 1 px after angling; turn and tilt
      as measured on the body, not by eye.
- [ ] In video: prints checked at 100% in motion (6 fps crops); no garbled verse mid-stride.

**AI tells** (`research_notes/Hoodie cost and price/product_photos.md` §4.1, house lessons)
- [ ] Fabric looks brand new: visible knit and weight, smooth panels with only soft drape folds; no
      crumples or storage creases (`ads/src/crease_check.py` in the reference range), no plastic sheen.
      Social frames: drape and shape ≥ 0.9 of raw after de-crease (`fabric_check_1029.py`); black garments
      keep shading range ≥ 0.8× raw, never a flat black hole.
- [ ] Skin has pores, flyaways and small asymmetries; no beauty-filter glow or waxy skin.
- [ ] Hands: five fingers each, no fused knuckles, a natural grip.
- [ ] Details consistent: drawcords, eyelets, cuffs, seams, labels, left and right, and across the set.
- [ ] Light and shadows agree in direction and hardness; catchlights match.
- [ ] Background: no gibberish signs, no logos, no stray red objects (empty-plate scan), real clutter.
- [ ] No over-perfect symmetry or stock centred stare; the face matches the cast master.
- [ ] **Position and roll measured** on social frames and frame 0:
      `uv run -q --python 3.11 --with mediapipe==0.10.14 --with opencv-python-headless --with numpy python
      research/reels-proposals-1129/camera-study/check.py --format <skit|outfit|talking> --rig
      <propped|held|selfie|tripod> <files>`. Subject x outside 45–55%, or the exception named in the QC
      note; roll in the rig band, never under 0.3°; in video the subject moves at least 0.10 of the width
      and is not pulled back to the middle. Then the print is still inside the UI-safe area at its new x.
- [ ] **Body proportions** on every person still, measured on a grid at 1:1 (`ANTI-AI-LOOK.md` §13): about
      7–7.5 heads tall, shoulders and leg length within 10% and 5% of the cast master, true scale against
      counters, seats and doors; re-checked on any crop.
- [ ] **Depth and integration** on social stills and frame 0 (`ANTI-AI-LOOK.md` §14, gate 8.18; owner 11-30):
      `/Volumes/OWCEnvoyUltra/GitHub/mlx-audio/env/bin/python -I
      research/reels-proposals-1129/depth-study/depth_study.py qc <still.png> <raw.png>`. FAIL at 2 or more
      integration flags (D1, D2, D4, D5, D6, D10) or 4 or more in all; any flag means looking at the 1:1 edge
      crops. By eye: every hand or foot on a surface has a contact shadow, and every visible light lights the
      person. A flag already in the raw is a prompt fix; one that appears raw → final was made by post.
- [ ] Garment fit and size match the real blank; colour matches the truth-sheet mockup (site, PDP,
      product). Social frames: the truth is checked on a whole-frame white-balanced copy, the published
      frame keeps the scene's tint, and nothing moved the garment's colour alone (owner 11-30).

**Artwork read**
- [ ] The material reads as intended at phone size (chrome is metal, not grey plastic; jelly glows;
      puffer is fabric).
- [ ] No party or toy read: knots, foil, garlands, stackers, eyes, Lego.
- [ ] No outline stroke round chrome; no vignette; no drop shadow; no sparkle or glow.
- [ ] Silhouette true: circles round, doors shaped as doors (not 0, n or a tooth); counts acceptable.
- [ ] Margin and fill measured; plan padding if it overfilled.
- [ ] Holds up next to its references at phone size (make a side-by-side like `COMPARE.jpg`) without
      copying any one of them.

**Then**
- [ ] One concrete fix per edit, written as the wanted state with a keep list (negative-prompting.md);
      stop after 2–3 chained edits; geometry and counts go to code, Blender or retouching.
- [ ] Log prompt, references, task id, cost and verdict next to the image (as in `PROMPTS.md`).
- [ ] Show the owner assets first; nothing is posted, uploaded or ordered without a fresh OK.
