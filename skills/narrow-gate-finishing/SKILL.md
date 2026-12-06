---
name: narrow-gate-finishing
description: Finish every Narrow Gate video, carousel, Story and still for TikTok, Instagram and Facebook with the house standard, so it survives platform compression and looks real and consistent on a phone. Covers Apple frame interpolation, motion blur, shimmer filter and super resolution, the house colour grade with garment protection, the voice/music audio chain, burned-in text rules and safe zones, export specs, upload files and delivery previews. Use whenever content is finished, re-exported, packaged or scheduled, or when someone says a post looks bad, blurry, saturated, choppy, muffled or unreadable on the phone. RULES.md gate 18.
---

# Narrow Gate finishing (RULES.md gate 18)

Nothing gets packaged or scheduled until it has gone through this standard. It is built from
`reports/Phone ready AI content finishing.md` (research, 2026-10-22) and owner-approved tests (2026-10-22/23,
`ads/posts/catalog-2026-11/quality-test/`).

**Why it exists:**
- **TikTok delivery is tiny.** It served our video at 720p, about 1 Mbps (its 1080p HEVC version is about 0.5–1.5 Mbps), and audio as HE-AAC v2 at 32–64 kbps with no loudness normalisation.
- **Meta starts every new post on a cheap H.264 encode.**
- **The design rule follows:** give the encoder clean pixels, strong luma edges, big high-contrast type, neutral colour and clear mono voice. Anything that spends bits without surviving (per-frame grain, starved uploads, upscaler micro-detail) makes the post look worse.

## The tools (all local, free, on the M4)

| Tool | What it does |
|---|---|
| `ads/src/ng_finish.py` | The standard. `video` / `preview` CLI, `master()` + `deliver()` for batches, `finished()` for already-edited films, and the stills API (`grade_set`, `apply_cube`, `text`, `export_slide`) |
| `ads/src/seedance_dejudder.py` | Removes Seedance's 4-frame lurch, then **Apple frame-rate conversion** to 30 fps (`src/vtfrc/vtfrc`); `--engine mci` is the old ffmpeg path |
| `ads/src/vtfrc/vtfx` | Apple **temporal noise filter** (`denoise 0.5`, AI shimmer) and Apple **motion blur** (`blur 30`) |
| `ads/src/vtfrc/vtsr` | Apple **super resolution** x4 (video max 1920x1080 input, so portrait is transposed first) |
| `ads/src/vtfrc/subjectmask` | Apple Vision subject mask (people and products) for the grade |
| `ads/src/house_grade.py` | Background-measured correction + the fixed look `ng-look-v1`, as one .cube; `--calibrate` sets targets |
| `ads/src/fabric_decrease.py`, `crease_check.py` | Garment de-crease for stills (house step since 2026-10-26): runs on the blank before `print_fit`; lowers creases and crumples, keeps knit, drape and seams; passes to the reference limit (panel score 0.40 standing, 0.85 posed, 0.45 flat) |
| `ads/src/skin_realism.py` | Skin pass for stills with people (house step since 2026-10-26): less AI shine, pore/relief texture, tone, on faces, hands, necks and ears only; `--sheet` writes the 100% before/after QC sheet |
| `ads/posts/catalog-2026-11/finish_catalog.py` | Worked example: a manifest of edit decisions (cuts, ends, captions, songs) → every deliverable |
| `research/reels-proposals-1129/depth-study/depth_study.py` | Depth and integration QC for social stills and frame 0 (`qc`, flags D1–D11 against 102 real phone photos, `qc-thresholds.json`), and the outline + light-wrap prototype (`integrate()`, `proto`). Runs in `/Volumes/OWCEnvoyUltra/GitHub/mlx-audio/env/bin/python -I` (the system python has no numpy) |

Rebuild the Apple tools after an OS/SDK update (build lines are at the top of each `.m`).

## Video: what the standard does, in order

1. **Dejudder + Apple frame interpolation to 30 fps.** 4 of 5 output frames are invented; Apple's ML flow keeps hands and legs clean where ffmpeg mci smeared them.
2. **Apple shimmer filter 0.5, then Apple motion blur 30**, both at source size.
   - Blur 15 and 30 look the same; 50 smears.
   - Shimmer 0.75 costs about 20% of moving detail.
3. **House grade** (`--product`, garments guarded to dE2000 ≤ 2).
4. **Light spatial denoise** (`hqdn3d 1.5:1:2:2`).
5. **Upscale to 1080x1920:**
   - **480p sources:** one Apple SR pass, then sharpen `unsharp 3:3:0.3` (SR adds a faint 1–2 px halo on red print edges; never stack more sharpening). About 12 min per 15 s clip.
   - **720p sources:** lanczos, then `unsharp 5:5:0.4:3:3:0`. That radius survives TikTok's 720p downscale, and chroma is never sharpened.
6. **Encode:** x264 High 4.1, CRF 16, maxrate 20M, GOP 2 s, `tune film`, BT.709 tv with `setparams` (without it ffmpeg tags "unknown"), faststart.
7. **Audio:** two-pass linear loudnorm to **-14 LUFS, -2 dBTP**, AAC 256k, 48 kHz.
   - **voiced:** high-pass 90, -3 dB at 250 Hz, +2.5 dB at 3.5 kHz, de-ess, 3:1 compression, light afftdn, low-pass 16 kHz, **mono voice** (normalised after the upmix: dual-mono reads +3 LU).
   - **music:** stereo, 0.4 s fade.
   - **silent reveals:** silent track (the sound is added in-app on TikTok).
8. **Upload copy:** `-10mb.mp4` written whenever the master is over 10 MB (the browser upload tool's limit). It is 1080p if that leaves ≥ 4.4 Mbps, else 720p. **Upload the full master whenever the route allows.**

Commands:
```bash
python3 ads/src/ng_finish.py video raw.mp4 out.mp4 --audio voiced      # or music --song track.mp3 / silent
python3 ads/src/ng_finish.py preview out.mp4    # TikTok web gear, app HEVC gear, 32 kbps audio: judge on a phone
```
- **One render, many deliverables** (TikTok trim, Meta full, PDP, 8 s Story, captions, songs): `master()` once, then `deliver()` per variant. Copy `finish_catalog.py`.
- **Already-edited films** (VO films, hooks): `finished()` from the high-bitrate master, never from an upload copy. It applies shimmer + grade + encode + audio, with no re-timing or blur.

## Stills, carousels, Stories

- **Grade:** one LUT per carousel, fitted on its photo tiles (`grade_set`), applied to tiles before composing. Never grade flat brand backgrounds.
- **Text** (`text()`):
  - TikTok Sans Bold (`brand/print-files/fonts/tiktok-sans/`). Title 80 px, sub 54 px, **44 px minimum**. That is about 4.5% of frame height, the BBC vertical standard; the old 28–44 px Regular was a third of it.
  - White with a black stroke of 7% of the size plus a soft shadow over photos. Use a box on busy areas, and plain only for dark text on flat light backgrounds.
  - **Safe area: x 120–960, y 285–1400.** TikTok's caption/username covers y ≥ about 1436, its button column sits at x > about 860 from y 845 down, and IG Stories covers the bottom 250 px.
- **Video captions:** `render_overlay.py` style **NG** (72 px TikTok Sans Bold, stroke 5, y 0.16), never the old style A (50 px).
- **Build from raw, then soften:** build from the RAW generation (`raw/`), never from `graded/`.
  - `phone_look.py` sharpened and noised the old tiles: 2.3x real-photo fine detail, 5x edge ringing, 4x noise, the "extra crispy" defect.
  - **Skin pass first, on the full-size photo, if it shows people:** `skin_realism.py` (command in narrow-gate-stills §6). It runs before any resize, because the texture is scaled to the face and is meant for 4K.
  - Order per tile: skin pass → fit to the slot → `apply_cube` → `unsharpen()`. That softens to the real-photo level, fine/mid about 0.11, measured on 161 TikTok-served photos.
  - Never sharpen a still. Facebook sharpens again on its side, and pre-sharpened images get double-sharpened.
  - No added grain (real served photos measure less noise than AI ones). The skin pass is not grain: it adds relief only inside skin masks (about ±2%) and leaves every other pixel byte-identical.
- **Export** (`export_slide`):
  - 1080x1920 sRGB JPEG q90, profile embedded, about 0.3–1.5 MB (TikTok photo mode, Stories). All three apps re-encode to JPEG/WebP q70–85 at 4:2:0 and strip metadata and profiles. PNG and 4:4:4 gain nothing on their side; 4:4:4 is kept only so our own pass doesn't smear coloured text.
  - Plus a **4:5 1080x1350** copy for Meta carousels (9:16 is not a feed ratio and gets cropped). Compose a dedicated 4:5 layout when a crop would cut tiles.

## Social stills: integration (owner 2026-11-30)

For social stills, video frame 0 and ad frames with people. The owner said a frame looked "like the girl was rendered". `research/reels-proposals-1129/DEPTH-STUDY.md` measured why against 102 real phone photos: a cut-out outline from the model, light that doesn't belong to the room, and three subject-only post steps. Full rules: `ANTI-AI-LOOK.md` §14. **Site and PDP gallery, product, flat and floating shots are not touched by this section.**

Run on the 4K master, after the skin pass and before the placement crop, in this order:

1. **Whole-frame colour (owner decision 11-30).** The garment's true colour is checked under neutral light, but the scene's light may tint it as real light would.
   - Make one whole-frame white-balanced copy from a neutral background patch at the subject's depth (as `research/reels-proposals-1129/stills/_src/wb_neutral.py` does), and read the garment's dE to its truth hex on that copy.
   - Publish the frame with the scene's illuminant kept. If the garment is off truth on the copy, correct the **whole frame** or regenerate with the real hex in the prompt.
   - **Never on social frames:** `ab_shift`, `dark_fabric`'s chroma pull (both in `research/reels-proposals-1129/stills/_src/`), the darks-weighted `shadow_cast`, `garment_truth_colour.py` on one garment, or any other colour move on the person or garment alone. They put HP-1, PC-2, RC2 and IG-02 2.5–6.8 b* away from their rooms.
   - Gate: subject − scene neutral |Δb*| ≤ 8.9 and |Δa*| ≤ 3.3 (real p90), and never worse than the raw's own.
2. **Black garments keep their texture.** If one must go darker, put the gain on a low-pass and keep the high-pass. Shading range stays ≥ 0.8× raw and subject local contrast ≥ 1.44 (RC2's single 0.42 gain cut it by 40%).
3. **Outline softness (prototype).** Soften only the silhouette band (±3 px at 1080) to the scene's own edge width at that depth: subject ÷ background edge width ≥ 0.46, aim 0.75, never above 1.0; outline never under 2.0 px.
   - Tool: `depth_study.py` `integrate()` (run with `proto`). Set the blur per frame: one σ of 1.0 px overshot Lena to 1.43.
   - It needs a real matte: BiRefNet once per frame (memory `pipeline-memory-budget`) or `ads/src/vtfrc/subjectmask`. `u2net` upsampled is coarse at hair.
4. **Light wrap (prototype).** Where the background is brighter than the subject, blur the background (masked, σ 12 px at 1080) and screen it into the subject's inner 8 px at strength **0.12–0.15** (0.25 overshot). Target wrap ≥ 0.011, real median 0.06.
5. **Print edge.** `soften_ink` sigma from the garment's sharpest native edges (seams, ribs) at 1080: the print's 10–90 edge within ±30% of those (sticker at 2.5 px on 6.5 px fleece; decal at 10.5 px on 8.5 px).
6. **No grain by default.** Only on a D3 flag: one static luma grain over the whole frame, last, matched to the background's residual.
7. **Measure:** `/Volumes/OWCEnvoyUltra/GitHub/mlx-audio/env/bin/python -I research/reels-proposals-1129/depth-study/depth_study.py qc <final.png> <raw.png>`. FAIL at 2 or more integration flags (D1, D2, D4, D5, D6, D10) or 4 or more in all. Then gate 20 and the print checks re-run on the result.

Steps 3–4 are a $0 prototype that cleared the edge flags on IG-02, Lena and PC-2 with no halo at 2×. Show the owner a side-by-side before they run on a batch (memory `edit-before-retake`). The fix goes on the still, never on the clip: the video model copies the still's edge, so a fixed still needs a new clip, and that spend needs the owner's OK.

## Garment prints: the model never draws them (2026-10-23 audit: 45 of 58 AI-drawn prints failed)

Image models redraw prints from memory: letters 1.5–2.5x too tall, the wrong weight, coral red, mirrored, misspelt ("PSALM A13"). Prompting doesn't fix this; Google lists text fidelity as a limitation. Every real file we pasted passed. So for any garment showing a print:
1. **Blank** it with Nano Banana 2.1 ($0.048): "remove the print … plain fabric, same folds and light, everything else identical". Check the blank at 100% for leftover letter stubs, and clean them with a tiny inpaint.
2. **Fit the real print file** with `ads/src/print_fit.py`:
   - **Size and position** come from the truth kit's Printify mockups, as ratios:
     - MT 7:13 back: about 0.50 of the back width, top about 0.11 of neckline-to-hem below the hood seam.
     - Set Apart front: about 0.68 of the visible torso width, top about 0.20 below the collar.
   - **Angle comes from the garment** (shoulder seams, collar, side seams), never from the AI print: on Priya the AI baseline read +20° where her torso tilts +10°. Use `--tilt`, `--yaw`, `--keystone`, `--wrap` (35–45° on a worn chest or back, about 10° flat), `--arc`.
   - **Ink:** `--fabric-hex` (the garment colour from its mockup) and `--ink-mix 0.2`. Ink takes on the fabric's colour, as Printify's mockups show (file black 16 → about 50 on fabric). Pure-black ink reads too bold.
   - **Occluders:** `--protect-dark` keeps hair, straps and hands in front, and removes letter slivers beside them.
2b. **Position by hand, measured, never guessed (owner QA 2026-10-23: prints off-centre, mis-angled, letters behind straps):**
   - Run `038-print-fix/grid.py` to get a coordinate grid of the blank. Read off three things into `measurements.json`:
     - the collar point: the front neckline bottom centre, the back collar centre, or the hood tip for hoodies;
     - the side seams at armpit level (W);
     - the garment's tilt.
   - `measure.py` turns these into placement using the Printify flat-mockup ratios. Width ÷ W and top-below-collar ÷ W:

     | Print | Width ÷ W | Top below collar ÷ W |
     |---|---|---|
     | Set Apart | 0.63 | 0.29 |
     | MT 7:13 | 0.58 | 0.066 (from hood tip) |
     | Few Find It | 0.65 | 0.30 |
     | Narrow Road | 0.68 | 0.37 |
     | NR Heavyweight | 0.19 | 0.35 |
     | Gate Zip | 0.32 | 0.14 (from hood tip) |

   - **Centre and angle follow [PRINT-PLACEMENT.md](../../../ads/editorial/PRINT-PLACEMENT.md) (owner 2026-10-25), which replaces "centred on the collar point" for back views.** Front: collar-opening centre. Back: the garment's own centre mark first (hood point = bottom of the hood's centre seam, back-neck tape or half-moon), cross-checked by the neck rule (nape contour − ~43 px at 4K); if they differ by more than 60 px the garment mark wins (hero #04, 2026-10-26: the neck rule alone left it 130 px off). Never the neck midpoint or the silhouette centre. Turned torsos get `--turn`; the tilt comes from the shoulder seam and hem. `ads/src/print_place_check.py measure` prints the settings.
   - Apple Vision pose anchoring was tried and rejected: it misreads leaning poses and arms.
   - Leaning, turned or unusual poses: set the placement by hand (`"hand": true`) and record why.
   - **Occluders:** if a jacket, coat, strap or hair would hide letters at true size, don't shrink or move the print. Edit the blank first with Nano Banana ("open the jacket wider", "hair behind her shoulder / in a bun") and re-measure on the new blank. The owner reads hidden letters as a defect.
   - **Front vs back:** check which side of the garment the photo shows (front neckline dip, inside label = front). Never put a back print on a front view.
   - **QA:** `qa_sheet.py` crops every garment with the collar line marked. Check each one for centring, angle, full letters and size against the garment.
3. **Mirror selfies:** prints read correctly (fit the true art unmirrored).
4. **Only straight-on garments carry lettered prints (owner 2026-10-23).** Any 3/4, turned, leaning or seated-angle shot showing letters (SET APART, MT 7:13, NARROW ROAD, FEW FIND IT, THE NARROW GATE) looks weak: drop or swap the tile, don't fit it. Logo-only shots (arch, small chest marks, beanie/sock embroidery) are fine at any angle. Removed on 10-23: 03a title, 09 noa/eli, 13 worn-bone (= B3/B2 T1), 21 b3-diner (title 6 → 5 ideas), 22 burnt cookies (→ 06-cookies).
5. **Product cut-outs:** only from the real Printify mockups, never AI renders.
6. **Register** the fixed tile in `ads/editorial/shoots/038-print-fix/fixed.json`; the `carousel_v2_common` builds use it automatically.
7. **QA:** the words, mirroring, the size ratio within ±10% of the mockup, height ÷ width against the file, colour, and at 100% no remnants or halos. Then `ads/src/print_place_check.py check` must pass: centre within 1 px of the centre line after angling, turn and tilt as measured, depth within 3%, ink edges no crisper than the photo.

## QC before packaging (all of it)

**Gate 20, strict (owner 2026-10-29: "The extreme closeup zooms and matching we are doing to verify that everything is aligned, is a strict rule").** Every generated or edited image with a print, logo, embroidery or garment edit is verified before anyone sees it:
- **Placement** is measured from the garment's own lines: the centre line at the garment's lean (from the hem, seams and collar; ribs and cuff on beanies; the centre seam on caps), never from the body pose.
- **The print's angle** is read from its own straight edges or stems (`print_fit --tilt` + = top to the viewer's RIGHT).
- **Size and offset** match the approved photos of the same product and the Printify mockup.
- **The whole image and a 1:1 zoom** are viewed with the measured lines drawn on.
- **No over-editing:** check with `fabric_check_1029.py`; skin keeps its pores; no halos or pushed colour. Fixes reduce processing, never add.

Record it with `ads/posts/bold-2026-10/optionb/verify_gate.py` (`qc/verify/F.json`, tied to the file's sha1). The publisher refuses anything without one. Full text: RULES.md gate 20.

- [ ] `ffprobe`: 1080x1920 (or the -10mb 720p), 30 fps CFR, bt709 tags, AAC 48 kHz.
- [ ] `ebur128`: I = -14 ±0.5 LUFS, peak ≤ -2 dBTP.
- [ ] The grade log shows subject dE ≤ 2 (video) / ≤ 3 (stills). If the product guard scaled the correction a lot (as for carousel 26), the source itself is off: regenerate it with neutral light ("5600K daylight, overcast diffused light, no colour grading, no golden hour, no orange or teal tint"). Don't push the grade. **Social frames (owner 11-30):** the dE is read on a whole-frame white-balanced copy, and the published frame keeps the scene's tint; regenerate with the scene's light named and the real hex, not with neutral light, and never fix the garment alone ("Social stills: integration").
- [ ] **Physical QA sheet (added 2026-10-23 after the socks video 14 shipped with a morph):** `ffmpeg -vf "fps=5,scale=270:-1,tile=8x3"` over EVERY span where hands touch the product (dressing, pulling on, zipping, folding) plus a 2 fps sheet of the whole clip. Look for:
  - one garment wrapping two limbs
  - garments finishing themselves with no hand
  - prints sliding, rotating or mirroring
  - the camera dropping into a dark blur

  A 1x watch at speed missed all of these. Any hit = cut or regenerate the span, never ship it. AI handles dressing actions badly: prefer "already wearing it" shots.
- [ ] Print and verse correct at 100% in motion (gate 4); no SR halo stronger than 1–2 px.
- [ ] Every fitted still or first/last frame has a passing `print_place_check.py check` (`<take>-placement.json` + overlay), per [PRINT-PLACEMENT.md](../../../ads/editorial/PRINT-PLACEMENT.md).
- [ ] Watch `preview` outputs on the phone (not QuickTime, which shows BT.709 lighter), audio on the phone speaker.
- [ ] Text inside the safe area at phone size; 4:5 copy cuts nothing important.
- [ ] Stills: `ng_finish.detail()` on the photo area reads fine/mid ≤ 0.12 and ringing ≤ 0.07 (real served photos: 0.11 / 0.06).
- [ ] Stills with garments: `fabric_decrease.py` logged `pass` (garment reads brand new; owner 2026-10-26). Social frames: drape and shape ≥ 0.9 of raw after it (owner 11-30), and black garments keep shading ≥ 0.8× raw.
- [ ] Social stills and frame 0: `depth_study.py qc` passes on the final 4K (fewer than 2 integration flags, fewer than 4 in all), with a contact shadow under every hand or foot on a surface ("Social stills: integration"). A clip's frame 0 sits within about ±0.1 of its still.
- [ ] Stills with people: the skin pass ran, and its `<name>-skin-qc.jpg` was checked at 100%:
  - only skin changed;
  - no dots at skin edges and no grey patches;
  - no texture on teeth, garment or hair;
  - some sheen left.
  The checklist is in narrow-gate-stills §5. Video: not applied.
- [ ] Round trip once per new format: post privately, download what the platform serves, and measure it against the real set. The real set was platform-processed too, so compare served to served.
- [ ] AI label toggled ON by hand on every post. Re-encoding may drop C2PA metadata, though SynthID stays in the pixels. A correct label doesn't cut reach; content that looks AI does (audience backlash data, report §AI images).

## Tested and rejected (don't redo without new evidence)

| Idea | Why it's out |
|---|---|
| Per-frame grain (`noise allf=t`) | 12x bigger master, no gain after a 1 Mbps encode |
| ffmpeg deflicker | Doubled the measured flicker |
| Stabilisation | Jitter already < 0.1 px |
| 60 fps | 9 of 10 frames invented, half the bits per frame, gaming/"soap" look; phones shoot 30 |
| A second SR pass or 4K masters | Apple SR is 4x-only with a 1920x1080 input cap; platforms cap at 1080p; halos grow |
| Paid upscaling (Topaz etc.) by default | Only for a hero/paid clip that wins a private A/B after upload |
| `-map_metadata -1` | Never strip AI markers. The platform AI label stays ON (gate 15) |

## Generation habits that make finishing easier

- Seedance: slower continuous moves, no whip pans (24 fps AI judders most in fast motion); generate at 720p when prints are small.
- Neutral-light prompts (above) for site, PDP and product stills. A warm first frame passes its warmth into the clip. Social stills and first frames name the scene's own sources instead, with what each one lights on the body; the scene's tint is allowed and the garment's truth is checked on a whole-frame white-balanced copy (owner 11-30; prompt-craft rule 14).
- Avoid "excessive perfection", the main tell now that skin is fixed:
  - Phone frames keep phone deep focus (real phone photos measure it; `DEPTH-STUDY.md` §2): never ask for "soft backgrounds" or "natural depth of field" on a social frame. Shallow depth is for campaign and site portraits only.
  - Ask for uneven real light from named sources in the scene, with contact shadows, and a real place that is clean and tidy (owner 10-30: "No messy rooms!!!").
  - No perfectly symmetric posing, no candy colour.
  - The subject is no sharper than the scene at its own depth (a pasted-in tell); her outline is not cut out. On phone frames detail falls off with distance and haze, not with lens blur.
- Keep the print large in frame. No post step can fix a print the model got wrong.

## Still open (settle with private "Only me" posts + `yt-dlp -F`, report tests 1–9)

- Which upload path earns TikTok's 1080p HEVC gear (app + Upload HD vs Studio desktop vs scheduled).
- Whether Business Suite keeps 3:4 carousels.
- Native 24 fps vs our 30.
