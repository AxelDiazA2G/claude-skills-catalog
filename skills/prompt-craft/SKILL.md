---
name: prompt-craft
description: >
  The prompt-writing layer for every Narrow Gate image, video and 3D generation. Exact vocabulary and
  rules for material (liquid chrome, candy gloss, jelly, glass, puffer, matte silicone, pearl, fleece,
  skin), light, lens and camera, composition, real photo-shoot craft and how to phrase negatives, plus
  fill-in templates, rewrites and pre-flight and QC checklists. Use it whenever you write, review, fix
  or rewrite a prompt or brief for Nano Banana 2.1, Seedance, Kling, MiniMax, GPT Image, HiDream or
  Seedream, or set up a Blender material, light rig or camera; for hoodie-back artwork, glossy 3D type,
  round medallions, product stills on white, model shots for print_fit, UGC phone stills, frame-0 hook
  stills, ad frames and video first frames. Also use it when a result looks plastic, cheap, AI-made,
  cluttered, toy-like or off-brand, even if nobody says the word prompt. The pipeline skills
  (narrow-gate-stills, narrow-gate-hooks, ng-design-lab) still own routing, spend and delivery.
---

# Prompt craft

Round 1 of the design lab (`research_notes/Design lab/designs/2026-10-24-img/CONCEPTS.md`) put a style
block in front of a crowded idea and got sparkles, glow halos and rainbow clutter. Round 2
(`.../2026-10-24-img2/PROMPTS.md`, `COMPARE.jpg`) used the same model at the same price per image and
produced the five pieces the owner liked. The only change was the prompt: one idea, an art director's brief that
names the material, the light and the camera, real references for finish, a plain ground and a short
list of exclusions. This skill turns that into a method anyone can repeat.

Writing and reviewing prompts is free. Generating is not: follow the pipeline skill's price quote and
spend gate. Nothing is posted, ordered, uploaded or published from this skill.

## House rules (they override anything below)

| # | Rule | Why / source |
|---|---|---|
| 1 | Images: MachGen `Nano-Banana-2.1` for everything (2K $0.048). HiDream-O1 only for empty plates with no people and no prints. Video: Seedance (2.5) for any cast speech, Kling v3 for crowds and acting, MiniMax-H3-Turbo for single-subject b-roll. | memory `image-model-nano-banana-2-1`, `cast-speech-seedance-only` |
| 2 | **Prints are never drawn by the model.** Generate the garment blank, then fit the real print file with `ads/src/print_fit.py` (size from the truth kit, angle from the seams, `--ink-mix 0.2`). Lettered prints only on garments whose print panel faces the **phone**: the turn against the line of sight to the lens, within 10° by default, 10–20° only when measured and fitted with `--turn` (social turn budget PENDING owner). Facing the phone is not the same as centred: the person can stand anywhere in the frame (7.4° off-axis at the third line on 1×). | 45 of 58 AI-drawn prints were wrong (`ai-prints-never-drawn`); owner 11-29 `camera-not-centred` |
| 3 | The garment reference is the truth sheet `ads/editorial/product-truth/<handle>/sheet-<colour>.jpg`, never an AI product shot. Spell print size and position from `truth.json`. | `product-truth-kits` |
| 4 | Video fit lock: add an on-body fit image and say length, width and sleeves come only from it. | dress-length hoodie, `seedance-garment-fit-lock` |
| 5 | UGC and frame-0 places look real: clean, tidy rooms (owner 10-30: "No messy rooms!!!"), city outskirts, open grassland. No staged courtyards, stone arches or stairwells. | `real-place-locations` |
| 6 | UGC stills start from a real viral photo as the template plus a replacement sheet. Take the vibe, never the background. Say "unbranded", not "plain, no logos". | `stills-from-real-templates` |
| 7 | Artwork is for women 18–30: liquid chrome and metallics, floating and bubbly 3D, candy gloss, jelly, pearl; popping colour on a calm ground. Never flat vector badges, crests, tickets or signs; psychedelic only as a glossy or chrome variation. | `design-audience-modern-colour`, `.claude/agents/ng-design-lab.md` §3b-2 |
| 8 | Every word is spelled letter by letter in the prompt and checked at 100% on the result. KJV wording exact. No claims about the viewer's religion. | RULES gates 4 and 15 |
| 10 | **Every still that feeds a video is 4K first** (first/last frame, @image references, fit images): Nano Banana 2.1 at height 4096 ($0.089), print_fit at 4K, checked at 100%, then downscaled only if the video model requires it. | owner rule 2026-10-24, memory `video-stills-4k-first` |
| 9 | References lend finish, light and restraint only. Mix at least two, never name an artist, never use other people's AI images (including the atlas.letz.ai demos) as inputs. | `atlas-letz/EVALUATION.md` §3 |
| 11 | **Verify every result at full size against measured lines (RULES gate 20, strict).** Measure placement from the garment's own lines (centre line at its lean from the hem, seams and collar; beanie ribs and cuff; cap centre seam). Read the print angle from its own straight edges (`--tilt` + = top to the viewer's RIGHT). Match size to the approved photos and the mockup. Look at the whole image and a 1:1 zoom with the lines drawn on. No over-editing: fixes reduce processing. Record it with `optionb/verify_gate.py`; the publisher refuses anything unverified. | owner 2026-10-29; RULES gate 20 |
| 12 | **Phone placement, not studio framing** (social stills, frame 0, clips with people). Every prompt says what holds the phone (floor, shelf, counter, tripod, a friend, a selfie arm), its height in metres, its pitch, its angle across the room, the lens (0.5×/1×/2×/front), and where the subject's spine or face sits as a % from the left. Vary it across a batch: skits at most 3 in 10 within 45–55%; outfit about half. Never write "centred", "symmetrical", "middle of the frame", "parallel to the wall", "square to the lens/camera", "spine down the middle" or "level horizon" in a camera or placement line (full list: lenses-camera.md, Phone placements). Centre is allowed for direct address to the lens, 0.5×, mirror selfies and same-spot series. **Site and PDP 4:5 gallery shots, product, flat and floating shots and artwork stay centred on purpose** so a 1:1 crop works (composition.md §2); a site master is never centre-cropped into a social frame. QC with `research/reels-proposals-1129/camera-study/check.py`. | owner 11-29 `camera-not-centred`; `CAMERA-STUDY.md` §4, `ANTI-AI-LOOK.md` §12 |
| 13 | **People keep real proportions.** Before the print fit, measure head count (about 7–7.5 heads), shoulders in head-widths and leg length against the cast master, and scale against props. Oversize fits come from a real on-body fit image, never from widening the garment in an edit. | owner 11-29 `ai-body-proportions`; `ANTI-AI-LOOK.md` §13 |
| 14 | **The person belongs to the scene** (social stills, frame 0, ad frames, clips with people). Name each light as an object in the frame with its side, height and distance, and say what it lights on the body, where it falls off and what colour it puts on skin and fabric; every visible light (lamp, window behind, sparkler, fire) lights the person. Say where the body touches the world and the contact shadow. Give each depth layer a distance in metres. Phone deep focus, and "her outline is not cut out: background light blends a little into the edge of her hair and sleeves". **Never** on these frames: a fill "behind the phone" or "from the camera", "white wall bounce fill", "natural (phone) HDR", "evenly lit", "studio", "soft backgrounds", "sharp/crisp/detailed" about the person, or "freshly steamed … no creases" (write "brand new, worn for an hour: soft drape folds at the elbows, waist and where the arm bends, the fleece's own texture"). Colour: the garment's truth is checked on a whole-frame white-balanced copy, and the scene's light may tint it as real light would; no subject-only colour move (owner 11-30). QC with `depth_study.py qc` (checklist.md). **Site and PDP, product, flat and floating shots and artwork keep studio light, the fresh-garment clause and truth colour as shown.** | owner 11-30; `DEPTH-STUDY.md` §5–7, `ANTI-AI-LOOK.md` §14 |

## The method

1. **Brief before prompt.** Write five lines first: destination (hoodie back on which blank and colour,
   site slot, 9:16 frame 0), the one idea in one sentence, what a viewer must read in one second, which
   references and what each one lends, and the production route (DTG, DTF, print_fit, Blender). If the
   idea doesn't fit in one sentence, don't generate yet.
2. **One idea per image.** One word or two short lines, or one object, or one action. Cut the rest.
   Round 1 crowded door, path, walker, verse and sparkles into one image; round 2's one-idea briefs
   are the ones the owner liked.
3. **Fill the slots in order** (table below). Each slot is a physical description, never an adjective
   like "stunning" or "premium".
4. **Attach references for finish, never to copy.** Give each one a role and an exclusion in the same
   sentence: "@image1 is a mood reference ONLY for the crushed matte latex finish. Do not copy its
   letters, words, colours or layout."
5. **Render, look, fix.** Look at 100% and at phone size next to the references. Fix with one concrete
   edit that describes the wanted state. Retry only strong ideas; drop weak ones after one try; no more
   than 2–3 chained edits from one master.

## Slot order

| # | Slot | What it says | Go deeper |
|---|---|---|---|
| 0 | Purpose + reference roles | what this is and where it goes; each `@imageN` with role and exclusion | templates.md |
| 1 | Subject | exact words spelled letter by letter, or the one object or action; "nothing else" | composition.md |
| 2 | Construction | how it is physically built (squeezed, crushed, quilted, poured). This is what makes letters look authored instead of a stock bubble font | materials.md |
| 3 | Material | the finish plus what it reflects, transmits or scatters | materials.md |
| 4 | Light | named sources: type, size, position, colour, ratio; for social frames each source is an object in the scene, with what it lights on the body, its falloff and the contact shadows (rule 14) | lighting.md |
| 5 | Lens and camera | focal length, height, angle, depth of field; for photos the capture device; for phone frames the placement clause (rule 12), phone deep focus and the uncut outline (rule 14) | lenses-camera.md, photography-factors.md |
| 6 | Composition | fill percentage, margin, placement, safe zone | composition.md |
| 7 | Background | one plain flat colour, seamless, or a real place; for social frames the depth layers in metres (near, her, behind, far) and what the air does to the far one | composition.md, lighting.md |
| 8 | Palette | 2–4 named colours; the garment colour counts | composition.md |
| 9 | Positive constraints | the wanted end state of things that usually go wrong ("one single sharp layer of lettering", "plain solid seamless ground") | negative-prompting.md |
| 10 | Exclusions (optional) | one short line at the end, concrete nouns, only what has actually appeared | negative-prompting.md |

## Two registers: don't mix them

- **Artwork and 3D renders** (type, objects, medallions, product renders): render language works.
  "Cinema 4D and Octane look, raytraced reflections, ambient occlusion", "85 mm lens, straight-on,
  everything in focus", "one large softbox key from the top-left, soft fill, thin rim light".
- **Photographs of people** (cast, UGC, frame 0, model shots): name a capture device and a physical
  light source, and follow `ads/editorial/LOOKBIBLE.md`. Leave out "8K", "hyperrealistic",
  "masterpiece", "cinematic", "beautiful", "perfect", "studio lighting", "bokeh". Portra 400 and golden
  hour are retired as AI signatures. White-seamless product and model shots for the white-canvas site
  are the one studio case: describe the studio physically (lighting.md, "high-key white seamless").

Render words on a person give plastic skin. Phone and film words on a 3D type render make it look dirty.

## Model dialects

- **Nano Banana 2.1** (`generate_image`, `edit_image`): write full sentences, not keyword lists. Up to 14
  references, each with a role. Edits: "keep X, Y and Z exactly; change only ...". It ignores counts,
  subtle geometry (twists, true circles) and size percentages, fills more of the frame than asked, and
  adds a thin white outline to chrome. There is no documented negative field in the Gemini API;
  MachGen's `negative_prompt` exists on `generate_image` only and is unverified for this model, so put
  constraints in the prompt.
- **GPT Image 2**: best at exact text. Quote the words, spell them letter by letter, repeat the
  preserve list on every edit.
- **Seedance 2.5**: `@Image` / `@Video` / `@Audio` roles, each with an exclusion; one unbroken take;
  motion in beats; no negative field. Use `higgsfield-seedance-2-5`, then `ads/src/seedance_dejudder.py`.
- **Kling v3, MiniMax**: one action in three beats (prep, act, settle), one camera behaviour, a keep
  clause for the face and print. Kling has a `negative_prompt` field: keep it to artefacts.
- **Blender** (`designs/2026-10-24-3d/src/ng3d.py`, `glam.py`, `pieces2.py`): the same slots become
  settings (templates.md g).

## Failures we have already paid for

| Symptom | Cause | Fix |
|---|---|---|
| Sparkles, glow halos, rainbow overload | style block + many ideas; "glossy highlights" with no named source | one idea; named light; plain ground; short exclusions |
| Stock bubble font | no construction | force one: squeezed (P10a), crushed (P09b), quilted baffles (P06b), poured stroke (P03c) |
| Party or toy read: balloon knots, foil, garland, ring stacker, cartoon eyes | the word "balloon"; balls in rings; stacked primary rings | say "sculpture" or a garment material; never ball-in-ring constructions |
| Blurred ghost copy of the word | a motion-blurred reference leaked | drop that reference; "one single sharp layer of lettering only" |
| FIND'IT | word space not stated | "two words separated by a clear word space, no punctuation" |
| 4 rings instead of 7, no twist, oval instead of circle | model limitation | don't hang the idea on counts; fix in an edit, in code or in Blender |
| Thin white outline on chrome | model habit | "its edge is a soft rolled chrome rim"; retouch |
| Fills 92% when 74% was asked | model habit | ask for about 10 points less; pad the plain ground later |
| Vignette, drop shadow | product-shot prior | "one flat colour, no gradient, no vignette, no shadow cast on the background" |
| Chrome reads as grey plastic | soft gradients | hard near-black and bright bands, and name the studio it reflects |
| Print wrong on the garment | models redraw graphics | blank garment + print_fit.py |
| Hoodie dress-length in video | fit copied from @video1 | fit image + "fit only from @imageN" |
| UGC looks AI | AI plates, stiff posed scenes | real template, a moment caught mid-action, real light, `ads/src/phone_look.py`; indoors stays clean and tidy |
| Every reel dead-centre, level, eye height, wall square-on (12 of 12 within ±5%) | the print rule written as a camera rule ("centred", "symmetrical", "square to the lens"); site masters centre-cropped into frame 0; no word on where the phone is | rule 12: placement clause with numbers; "her back faces the phone"; roll and x set in the crop (`ANTI-AI-LOOK.md` §12.11) |
| Head too small, shoulders too wide (HP-1 Lena ~8.1 heads, ~3.2 head-widths) | garment widened by edit; model's idealised canon | rule 13; real on-body fit image; regenerate, don't resize the head |
| The person looks "rendered", pasted into the room (owner 11-30; 5 of 9 frames failed the depth QC) | cut-out 1.5–2 px outline from the model; "fill behind the phone", "white wall bounce", "natural phone HDR" (flat front light, no wrap); practicals that light nothing; subject-only colour moves, a black-fabric gain and heavy de-crease in post | rule 14; scene-source light clauses (lighting.md); whole-frame colour; drape ≥ 0.9 of raw; `depth_study.py qc` (`ANTI-AI-LOOK.md` §14) |

## Reference files

| File | Read when |
|---|---|
| `references/materials.md` | any shiny, soft, translucent, fabric or skin surface; DTG/DTF behaviour of each finish |
| `references/lighting.md` | choosing light for artwork, products, models or UGC; scene-source light, contact shadows and depth layers for social frames |
| `references/lenses-camera.md` | focal length, angle, depth of field, phone look, phone placements and the banned camera words, video camera moves |
| `references/photography-factors.md` | any photographic still or clip: exposure, white balance, focus, filters, styling, posing, retouching, output |
| `references/composition.md` | hoodie-back art, site gallery slots, 9:16 ads and safe zones, frame 0, palette limits |
| `references/negative-prompting.md` | keeping anything out of an image, and every edit request |
| `references/templates.md` | starting any prompt: (a) glossy 3D artwork, (b) round composition, (c) model on white for print_fit (site only), (d) floating product, (e) UGC phone still with per-format phone placements, (f) Seedance first frame and motion, (g) Blender |
| `references/checklist.md` | before every generation, and on every result |
| `references/rewrites.md` | three weak round-1 prompts rewritten with this method |

## Related skills (go there for depth; don't copy them here)

- Light with numbers: `lighting-design`. Photo light clauses and film looks:
  `fashion-editorial-direction/references/stills-light-and-film.md`.
- Camera: `camera-operation` (shot sizes, height, lens by purpose), `cinematic-camera` (physical camera
  numbers, depth of field, finishing chain), `higgsfield-camera` (named moves), `cinematic-director`
  (shot lists).
- Prompt dialects: `higgsfield-prompt`, `higgsfield-seedance-2-5`, and the artefact table in
  `~/.claude/skills/shared/negative-constraints.md`.
- People and garments: `fashion-editorial-direction` (garment fidelity, posing, cast consistency).
- Colour and type: `color`, `color-grade`, `typography-and-layout`.
- Narrow Gate pipelines: `narrow-gate-stills`, `narrow-gate-hooks`, `narrow-gate-finishing`, and the
  `ng-design-lab` agent.

## In one line

Weak: `glossy chrome NARROW GATE with sparkles, soft studio lighting, 8k`. Strong: say what the letters
are built from, what the chrome reflects, where the softbox is, which lens, how much of the frame the
word fills, the one flat ground colour and the two or three things that must not appear. Three full
before-and-after rewrites are in `references/rewrites.md`.
