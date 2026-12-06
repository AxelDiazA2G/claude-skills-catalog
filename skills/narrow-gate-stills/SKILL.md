---
name: narrow-gate-stills
description: Make Narrow Gate brand stills and site plates end to end: cast shots of Eli, Mara, Noa and Caleb in Drop 001 garments through MachGen, empty 4K background plates, QC, WebP conversion and theme placement. Use whenever asked to generate, redo or place product, lookbook, hero or background images for the Narrow Gate store or its ads.
---

# Narrow Gate stills

This skill turns the Drop 001 shoot process into a repeatable pipeline. It builds on the look bible, the cast blocks and the garment preserve lists in `ads/editorial/`. Follow it in order.

## 0. Read these first (every time)

- `ads/editorial/LOOKBIBLE.md`: one line, palette, four locations with lighting clauses, the style prefix (paste verbatim), and the never-list.
- `ads/editorial/cast.md`: frozen identity blocks plus master task ids. Paste identity blocks verbatim. Never paraphrase them.
- `ads/editorial/garments.md`: print and embroidery preserve lists. Spell every word exactly.
- `ads/editorial/shoots/002-lookbook/log.md`: what passed, what drifted, lessons.
- `ads/editorial/shoots/004-site-4k/log.md`: the latest 4K run, task ids and site placements.
- `research/niche-brand-direction.md`: the tone for the site (no stock smiles, no church-merch cues, no scarcity copy).

## 1. Budget and tools

- Image tools: MachGen (`generate_image`, `edit_image`, `get_task`, `check_balance`, `get_price`). Price check first: `get_price` needs `height`, plus `aspect_ratio`.
- Prices seen 2026-10-16: Nano-Banana-Pro 4096 px I2I $0.142. Seedream-5.0-lite 4096×2304 T2I $0.038. Nano-Banana-Pro 2K about $0.079.
- Check `check_balance` before a batch. Quote the total to the user before spending more than $1.
- Owner decision 2026-10-22: use **Nano-Banana-2.1** ($0.048 at 2K) for all image work, including people and printed text. It replaces Nano-Banana-Pro. For empty plates with no people, HiDream-O1-Image ($0.006) or Seedream is fine.

## 2. Shot rules

- **Max 2 people and 2 garments per frame.** Eight references made the model drop an identity and redraw a logo (shoot 002, L13). Build group shots in two steps.
- **Never more than one person looking into the lens.**
- **Site vs social framing** (owner 2026-11-29, memory `camera-not-centred`). Site and PDP 4:5 gallery frames, product, flat and floating shots stay centred on purpose so a 1:1 crop works (prompt-craft composition.md §2, R11). Frames for reels, stories, ads and video frame 0 are placed like a phone (prompt-craft SKILL.md rule 12, templates.md e2; `research/reels-proposals-1129/ANTI-AI-LOOK.md` §12): say what holds the phone, its height, pitch and angle across the room, and the subject's x as a % from the left. They never reuse a site master's straight centre crop; set x and roll with the placement crop of ANTI-AI-LOOK §12.11 instead. In social camera lines, never write "centred", "symmetrical", "middle of the frame", "square to the camera" or "spine down the middle"; for the print write "her back faces the phone squarely".
- **Real proportions** (owner 2026-11-29, memory `ai-body-proportions`): about 7–7.5 heads tall, shoulders and legs matching the cast master. Make oversize fits from a real on-body fit image, never by widening the garment in an edit.
- **Depth and integration on social frames** (owner 2026-11-30; prompt-craft SKILL.md rule 14, `research/reels-proposals-1129/ANTI-AI-LOOK.md` §14). The owner said a frame looked "like the girl was rendered". The depth was there; the integration was not.
  - **Light:** name each source as an object in the scene with its side, height and distance, what it lights on the body, where it falls off and its colour; every visible light (lamp, window behind, sparkler, fire) lights the person. Write the contact shadow under every hand or foot on a surface. Never a fill "behind the phone" or "from the camera", "white wall bounce fill", "natural (phone) HDR", "evenly lit" or "studio".
  - **Depth:** give each layer a distance in metres (near thing, her, behind her, far) and say the far one is a little lower in contrast. Phone deep focus; "her outline is not cut out: background light blends a little into the edge of her hair and sleeves". Never "soft backgrounds" or "sharp/crisp" about the person.
  - **Garment:** "brand new, worn for an hour: soft drape folds at the elbows, waist and where the arm bends, the fleece's own texture", not "freshly steamed … no creases" (prompt-craft materials.md §8, social variant).
  - **Colour (owner decision 11-30):** the garment's true colour is checked under neutral light (a whole-frame white-balanced copy), but the scene's light may tint it as real light would. No colour move on the person or garment alone.
  - **Site and PDP gallery, product, flat and floating shots keep** studio light, the fresh-garment clause and truth colour as shown (dE ≤ 3).
- **Identity:** pass the cast master as `extra_sources`. Use the garment product photo as `source`. Use the task id, not a later frame.
- **Garment text:** spell it out, one word per line, with the colour of each line, as in shoot 002 lesson 4. Check the back print at full size.
- **Footwear:** plain, unbranded, no logos. Scan every shoe at full size. Real-brand traits leak in (AF1, Vans tag).
- **No religion-led claims in copy or image.** No crosses, Bible props or preaching poses. Scripture only as citation (for example "MT 7:13").
- **No AI-identity drift:** if the face or hair differs from the master, reject the frame. Do not caption it as a named cast member.
- Keep the style prefix verbatim at the end of every prompt.

## 3. Prompt template (cast shot)

```
Image 1 is only the <garment>: take its colour, fit and exact print; ignore its backdrop and presentation.
Image 2 is the person <Name>: keep their face, skin tone, hair and build exactly, not their clothes or backdrop.
<Aspect> photograph. <Camera: site/PDP 4:5 → shot type, lens, height | social, frame 0, ads → what holds the phone, its height in m, pitch, angle across the room, lens, distance>. <Name> (<identity block, verbatim>) <action>. <Garment wording, print spelled out>. <Composition: site/PDP → where the person sits (centred for the 1:1 crop) | social → spine or face about N% from the left, look room on the side they face, what the frame edge cuts (between joints, never the print), what is soft in the foreground>; <what stays open for a headline>.
Location: <location and lighting clause from LOOKBIBLE>.
<Social, frame 0, ads only → Light: each source as an object (side, height, distance), what it lights on <Name>'s body, where it falls off, its colour; every visible light lands on <Name>; <contact shadow under the hand or feet>. Layers: <near> <d> m from the phone; <Name> <d> m; <behind> <d> m; <far> <d> m and beyond, a little lower in contrast. Everything in focus as on a phone's main camera; phone exposure, the shadow side stays dark; <Name>'s outline is not cut out: background light blends a little into the edge of the hair and sleeves. The garment brand new, worn for an hour: soft drape folds at the elbows, waist and where the arm bends.>
Spell every printed and embroidered word exactly as given; no other graphics on any garment.
<STYLE PREFIX from LOOKBIBLE, verbatim>
```

For empty plates (no people): do NOT use the look bible's style prefix. Its clause "the only red in the image is the garment print" makes the model invent a stray red garment in the scene (every 2026-10-16 plate had one). Use this ending instead: "Completely empty: no people, no clothing, no objects on the ground or walls, no red anywhere. Shot on 35mm Kodak Portra 400, muted palette of bone, stone grey, concrete and black. No text, signs, logos or graphics anywhere in the image." After download, scan each plate for red pixels (r > 120 and r > 2g and r > 2b) and regenerate any hit; inpainting only works on plain walls, not on whole garments.

## 4. Generate

1. `edit_image` for cast shots (`model: Nano-Banana-2.1`, `height: 4096`, `aspect_ratio` as needed). `generate_image` for plates (`model: Seedream-5.0-lite`, `width: 4096`, `height: 2304`, `aspect_ratio: 16:9`).
2. Run calls in parallel, then `get_task` with `wait_secs: 120`, `include_image: false`.
3. Download each result: the `download_url` from `get_task` is a token URL. `curl -sS -o <name>.png "<download_url>"`. Save to `ads/editorial/shoots/<NNN>-<name>/masters/` (cast) or `plates/` (empty).
4. Log every task in the shoot's `tasks.tsv` and `log.md` with spend.

## 5. QC (every cast frame, at full size)

**Gate 20, strict (owner 2026-10-29: "The extreme closeup zooms and matching we are doing to verify that everything is aligned, is a strict rule").** Every generated or edited image with a print, logo, embroidery or garment edit is verified before anyone sees it:
- **Placement** is measured from the garment's own lines: the centre line at the garment's lean (from the hem, seams and collar; ribs and cuff on beanies; the centre seam on caps), never from the body pose.
- **The print's angle** is read from its own straight edges or stems (`print_fit --tilt` + = top to the viewer's RIGHT).
- **Size and offset** match the approved photos of the same product and the Printify mockup.
- **The whole image and a 1:1 zoom** are viewed with the measured lines drawn on.
- **No over-editing:** check with `fabric_check_1029.py`; skin keeps its pores; no halos or pushed colour. Fixes reduce processing, never add.

Record it with `ads/posts/bold-2026-10/optionb/verify_gate.py` (`qc/verify/F.json`, tied to the file's sha1). The publisher refuses anything without one. Full text: RULES.md gate 20.

- [ ] Garment print or embroidery spelled correctly and fully legible.
- [ ] Fitted print placed by `ads/editorial/PRINT-PLACEMENT.md` and `ads/src/print_place_check.py check` passes: centred on the collar (front) or on the garment's own centre mark (back: hood point or back-neck tape, `--cue`), turn and shoulder-seam tilt as measured, centre re-checked after angling.
- [ ] Product shots (flat lay, folded, hanging): `ads/src/flat_place_check.py measure` gave the tilt and keystone (hem, or side folds when folded). `check` passes (≤ 8 px, ≤ 1°), and its overlay was reviewed. **Never eyeball** a position or angle (owner 2026-10-26). Chest prints follow the left-chest norm (about 4 in from centre, 4–5 in below the collar); flag a Printify placement that doesn't.
- [ ] **Garment looks brand new** (owner 2026-10-26: "if it looks creased already, what would the user expect"). `ads/src/fabric_decrease.py` ran on the blank (see §6) and its log says `pass`: panel crease score ≤ 0.40 standing, ≤ 0.85 for posed moves (`--posed`), ≤ 0.45 flat, folded or hanging (`--flat`). These limits come from real brand photos on the same scale: Represent standing 0.21–0.36, Edikted and Princess Polly posed 0.31–0.84, Stüssy Bone flat lay 0.39. A `FAIL` after 3 passes means regenerate with the fresh-garment clause (prompt-craft materials.md §8). At 100%, knit and stitching are still there and no fold left a tinted patch. **Social frames (owner 11-30):** still no crumples or storage creases, but the de-crease stops at drape ≥ 0.9 and shape ≥ 0.9 of raw (`ads/posts/bold-2026-10/optionb/fabric_check_1029.py`; relax there instead of 0.8/0.85), or is skipped on a moment frame. Black garments keep shading range ≥ 0.8× raw: any darkening goes on a low-pass, never one gain on the whole garment (RC2 lost 40%).
- [ ] Arch icon, where it appears, is the correct solid or outlined form.
- [ ] Face, hair, skin and build match the master (compare the master side by side).
- [ ] **Pose with attitude, like the boldest real brands** (owner 2026-10-26: "i dont want a boring brand"; `ads/editorial/POSES.md`).
  - At least three different moves per hero set: hip pop, over-shoulder look, hood frame, low sit, hair push, shrug, walk, lean-in.
  - The lead has eye contact and attitude, plus one statement accessory.
  - Run `ads/src/pose_check.py <frames>`. The set fails if every frame is front-facing with a neutral closed mouth, under 3° of shoulder and hip tilt, and no raised or hip hands.
  - The print side stays open and faces the phone within the turn budget (10° by default; 10–20° only measured and fitted with `print_fit.py --turn`; PENDING owner), so `print_place_check` can measure it. This is the garment's angle to the lens, not the person's place in the frame.
- [ ] Footwear plain, unbranded, no logos. Scan the sole and midsole too: S6 of the 2026-10-26 Bone test had an embossed "AIR" there. Remove a small trait with `site-concepts/2026-10-24-white-canvas-v2/source-tests/FULL-TEST-mt713-bone-2026-10-26/retouch_logo.py`; regenerate if the whole shoe reads as a real model.
- [ ] **Skin pass run** (house step since 2026-10-26, see §6). Open `<name>-skin-qc.jpg` (before | after at 100%) and check:
  - only skin changed: no garment, hair, teeth, eyes or brows;
  - no dark or red dots at skin edges, and no grey patches;
  - texture reads as skin, not as dirt or speckle;
  - a little sheen is left on the forehead and nose.
  If a mask is wrong, look at `--debug` (green = skin) and fix the tool, never the picture by hand.
- [ ] No text, signs, logos or extra graphics anywhere else.
- [ ] Two people and two garments at most; one person looking at the lens at most.
- [ ] **Social frames and frame 0: position and roll measured** with `research/reels-proposals-1129/camera-study/check.py --format <skit|outfit|talking> --rig <propped|held|selfie|tripod> <files>` (command in prompt-craft checklist.md). Subject centroid outside 45–55% of the width unless an exception is named (direct address, 0.5×, mirror selfie, same-spot series); roll in the rig band, never under 0.3°; across a skit batch at most 3 in 10 centred. The print is still inside the UI-safe area at its new position. Site and PDP gallery frames are exempt.
- [ ] **Body proportions measured** on a grid at 1:1 before the print fit (ANTI-AI-LOOK §13): about 7–7.5 heads tall, shoulders and leg length within 10% and 5% of the cast master, true scale against counters, seats and doors; re-checked on any crop.
- [ ] **Social frames and frame 0: depth and integration measured** (ANTI-AI-LOOK §14, gate 8.18) on the finished 4K still and its raw:
  `/Volumes/OWCEnvoyUltra/GitHub/mlx-audio/env/bin/python -I research/reels-proposals-1129/depth-study/depth_study.py qc <final.png> <raw.png>`
  - FAIL at 2 or more integration flags (D1 cut-out edge, D2 subject sharper than its depth, D4/D5 white balance, D6 no light wrap, D10 outline under 2 px) or 4 or more flags in all. Any flag: look at the 1:1 edge crops.
  - A flag already in the raw is a prompt fix (light, outline, focus, layers); one that appears raw → final was made by post (colour, dark-fabric gain, de-crease).
  - By eye: a contact shadow under every hand or foot on a surface; every visible light lights the person.
  - Colour: the garment's dE to truth was read on a whole-frame white-balanced copy; nothing moved the garment's colour alone (owner 11-30).
  - Site and PDP gallery frames are exempt.
- [ ] Composition leaves the required open space for headline or type.
- [ ] Reject and keep the file in `masters/` with `REJECT` in the name if it fails.

## 6. Convert and place

- **De-crease the blank first** (house step since 2026-10-26), so prints are fitted on clean fabric:
  ```bash
  uv run -q --with rembg --with onnxruntime --with opencv-python-headless --with numpy --with pillow \
    python ads/src/fabric_decrease.py <blank.png> <fresh.png> [--flat] --log <shoot>/fresh/crease-qc.tsv
  ```
  It is the retoucher's garment cleanup done by measurement: inside the fabric only, it lowers the line-like crease band and keeps the knit, the drape, seams, ribbing and stitching. Passes repeat until the frame reaches the reference limit (`--flat` for flat lays, folded and hanging). `ads/src/crease_check.py <images> --overlay <dir>` scores any photo on the same scale, references included.
- **Social frames: integration steps after the skin pass** (owner 11-30; narrow-gate-finishing "Social stills: integration"). The order is: blank → `fabric_decrease` (relaxed to ≥ 0.9 of raw) → `print_fit` → skin pass → whole-frame colour → outline and light wrap → placement crop (ANTI-AI-LOOK §12.11) → `depth_study.py qc` → gate 20 → convert. The outline and wrap step is a prototype: show the owner a side-by-side before it runs on a batch.
- **Skin pass on the full-size finished still.** The order is: blank → `fabric_decrease` → `print_fit` → backdrop (`white_seamless` or the grey studio backdrop) → skin pass → convert. The command:
  ```bash
  uv run -q --python 3.11 --with mediapipe==0.10.14 --with opencv-python-headless --with numpy \
    python ads/src/skin_realism.py <in.png|in_dir> <out.png|out_dir> --sheet <qc_dir> [--debug <dir>]
  ```
  - **What it does:** it lowers the broad AI shine (taking out the white light and keeping the skin's colour), and adds pore and relief texture, mottling and redness at the nose, knuckles and ears. It also adds fine lines to the lip ring.
  - **Where it works:** faces (face mesh) plus hands, necks, ears and unmapped heads (pose and hand models), each judged against that person's own skin. Everything outside the skin is byte-identical.
  - **Limits:** stills only. Per-frame texture would shimmer in video, and first and last frames for Seedance are untested.
  - **Settings:** `--strength 1` is the tuned default. Don't raise it to "fix" a waxy face; regenerate with the skin wording from prompt-craft instead.
- Convert with `ads/src/web_assets.py`, for example:
  `python3 ads/src/web_assets.py theme/assets hero-eli=<master.png>:3840x2160:82`
  Keep names stable. Lookbook 4:5 frames at 2000×2500 (q84). Plates at 3840×2160 (q78).
- Also convert the shoot 002 masters that the site uses (see the 004 log table).
- Theme refs use `{{ A }}<name>.webp`. Backgrounds use the `.plate` class with `style="--plate:url({{ A }}plate-x.webp)"`.
- Do not leave a reference to a file that is not in `theme/assets/`.

## 7. Ship the theme (follow `theme/THEME-POLICY.md`)

- The store is live and public. All theme work happens in `/Volumes/OWCEnvoyUltra/Store/theme/` (a git repo, the only local theme). Read `theme/THEME-POLICY.md` first; it has the current LIVE and STAGING ids.
- **Never create a new theme.** No `--unpublished`, no `--theme "<new name>"`. Shopify has 20 slots and per-change themes filled them all once. Push only to the STAGING theme by id.
- Before any push, pull the CURRENT live theme into `theme/` and commit it (`shopify theme pull --store 4xkbq0-pr.myshopify.com --theme <LIVE id> --path theme`). Other sessions and the theme editor change live; the pull + `git diff` shows it.
- Commit your edits, then push the whole tree to STAGING: `shopify theme push --store 4xkbq0-pr.myshopify.com --theme <STAGING id> --path theme`.
- Check it with `shopify theme check --path theme`. Baseline 2026-10-20: 0 errors, 51 warnings. Do not add errors.
- Preview at `https://4xkbq0-pr.myshopify.com?preview_theme_id=<STAGING id>`.
- Publishing STAGING needs the owner's approval for that change. After a publish, swap the names (old LIVE becomes "Narrow Gate — STAGING"), update the ids table in THEME-POLICY.md, and tag the commit `live-YYYYMMDD-HHMM`.
- The static design previews are in `theme-previews/` (launch config `theme-preview`, port 8765). They are a frozen pre-launch mirror, not the live theme.

## 8. Known pitfalls

- `theme-previews/preview.html` is a frozen pre-launch mirror of `ng-home.liquid`; it no longer tracks the live theme. Check real layout on the STAGING preview link, not on it.
- Hero object-position matters: on desktop the cast sits on the right third, so the headline stacks on the left. On phones use `74% 45%`.
- Keep `hero-eli.webp` in the `NG_ASSETS` and `og:image` paths. Those read the hero name.
- The Shopify `theme push` default deletes remote files that are absent locally. That is wanted for STAGING (it mirrors `theme/`), so always pull live into `theme/` first.
- Never reorder homepage sections with CSS `order` or a flex wrapper per breakpoint. GSAP pins and scroll timelines assume DOM order, so this blanks the spotlight and splits desktop and phone into two different pages. Move the blocks in the HTML instead, so every screen shares one order (currently: hero, the line, spotlight, lookbook, drop, manifesto, calendar, ladder, shop, church).
- Other sessions publish this store too. Right before every push, list themes, pull the CURRENT live theme into `theme/`, and resolve any changes it has that your branch lacks with git (commit live on a branch, then merge). Never publish from a stale copy.
- `preview-product.html` is generated: run `python3 theme-previews/build-preview-product.py` after editing `sections/ng-product.liquid` or the `ng-header`/`ng-pdp`/`ng-drawers` snippets. Never edit files with `open(path, "w").write(... open(path).read() ...)`: the write truncates the file before the read.
- The line section is a pinned gallery (ng.js `pin`): vertical scroll moves the rail, the page settles on each piece, arrows and sideways swipes step one piece. Test it with Playwright (`scratchpad` walk/pin scripts pattern) because the hidden browser pane pauses animation.
- `ads/src/greenkey.py` keys green plates. A green-dominance key keeps black shoes solid; the ffmpeg chromakey filter does not.
