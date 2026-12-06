# Composition

Where things sit, how big, and how much empty space is left, per destination. The model follows
"centred with generous empty margin" well, but it ignores exact percentages and usually fills more of
the frame than asked (P06b asked 74% width and filled about 92%; R09b grew to 95%). Ask for about ten
points less than you want and pad the plain ground afterwards. Layout theory: `typography-and-layout`
(`references/composition.md`), colour systems: `color`.

## 1. Hoodie-back graphics

- **Print canvas:** IND4000 back placeholder 4500 × 5100 px (15 × 17 in at 300 dpi), transparent PNG,
  sRGB (`ng-design-lab` §2, `brand/printify/variants.json`). Back print max width 15.0 in at L+ but 12.4 in
  on S, so the art must still read when Printify scales it down. Other blanks: Shaka 16.0 in, AS 5080 tee
  14.0 in, zip 12.0 in, crews 12.0 in, crop 10.0 in.
- **Generation format:** 4:5 portrait at 2K (1856 × 2304 px out). Upscale route: regenerate the chosen
  piece at 4K, or upscale and pad to 4500 × 5100 (CONCEPTS.md "Notes for production").
- **Placement:** centred, the art's top well below the collar (the Blender pipeline puts the word top at
  1150 px on the 5100 px canvas: `ng3d.TOP_PX`).
- **Fill:** one object or one word block at about 65–75% of the frame width with an even margin; say
  "centred with generous empty margin all around (word width about 70% of the frame)".
- **Readability:** the main word must read at 180 px and 390 px wide (feed and phone) on every
  colourway; check letters at 100% (ng-design-lab process step 4).
- **Ground:** one plain flat colour, "no gradient, no vignette, no floor line, no scene, no shadow cast
  on the background", so the background can be removed with a matte. Pick a ground that contrasts with
  the art's edge colour so the matte is clean.
- **Round objects:** ask for "a perfect circle, not an oval, with no flat bottom" and still expect an
  oval (R08). Don't make the idea depend on counts (4 rings came back for 7). Fix geometry in an edit, in
  code or in Blender.

## 2. Product and model shots for the website (and listings)

From `research_notes/Hoodie cost and price/product_photos.md` §6:
- **Format:** 4:5 at 1600 × 2000, subject centred so a 1:1 centre crop still works for feeds (R11).
  **Site and PDP only, centred on purpose.** Never use a straight centre crop of a site master as a video
  frame 0 or a social frame: reframe it by §3b (owner 11-29, memory `camera-not-centred`).
- **Slot 1:** the print the product is named for, big enough to read at 390 px. Back-print products:
  back on model, waist-up or 3/4 body, print ≥ 45% of image width. Chest prints: front waist-up, print
  ≥ 25% of width (R2).
- **Mobile crop:** keep the print inside the central 80% of the width and between 15% and 75% of the
  height; nothing important in the bottom 8% or top 6% (R14).
- **Background:** bright natural daylight in a real place, or white / light-grey studio. No stone arches,
  church steps or night shutters (R10). The white-canvas concept stands everything on one white studio
  floor and takes colour only from the artwork (`site-concepts/2026-10-24-white-canvas/DIRECTION.md`).
- **No text, badges or graphics** on site gallery images (R12).
- **TikTok Shop main image:** 1:1, 1600 × 1600, pure white background, front physical view, product about
  85% of the frame, no text or borders (§6.3).
- **Two-sided designs** in one square: two people (back + front) or front and back flats side by side.

## 3. 9:16 ad frames and safe zones

- **Size:** 1080 × 1920. Meta feed copy: 4:5 at 1080 × 1350 with its own layout when a crop would cut
  something (`narrow-gate-finishing`).
- **Text safe area:** x 120–960, y 285–1400. TikTok's caption and username cover y ≥ about 1436; its
  button column sits at x > about 860 from y 845 down; IG Stories covers the bottom 250 px. Text 44 px
  minimum, titles 80 px (`narrow-gate-finishing`).
- **Faces and prints:** out of the top 14% and bottom 35% (look bible). In practice: face and print
  between about 15% and 65% of the height, text in the band just above them.
- **Frame-0 composition clause** (`narrow-gate-hooks` §2): "the subject fills at least half the frame
  height; the print is sharp at a third to 40% of frame width; the top quarter is open for text; nothing
  important in the bottom fifth." Add the horizontal placement from §3b: those bands say nothing about x,
  and with nothing said the model puts the subject in the middle of the middle band.

## 3b. Phone-native placement in 9:16 (social frames, frame 0, clips)

Measured on 116 real staged skits, 265 outfit videos and 37 locked winners
(`research/reels-proposals-1129/CAMERA-STUDY.md` §4); full rules in `ANTI-AI-LOOK.md` §12.
- **Subject x as a %** of the width from the left. Skits: 30–40% or 60–70% typical, at most 3 in 10 within
  45–55%, all inside 20–72%. Outfit: about half within ±5%, the rest 3–10% off. 45–55% otherwise only for
  the exceptions in SKILL.md rule 12, named in QC.
- **Look and lead room** on the side the subject faces or walks; never short-side by accident.
- **UI zones at the new x:** a print below y 845 keeps its right edge at x ≤ 860 (TikTok buttons); a
  subject on the right third keeps the print in the upper half; the left third is safer for low prints.
- **Edges:** the frame edge may cut a far arm, shoulder, bag or second person between joints in about 40%
  of skits; never the print (≥ 4% of the width between print and edge).
- **Foreground:** about 1 in 4 skits has a soft near edge (a table, cup, stool, shoulder) in the bottom
  15–25% or at one side, for three depth layers. Never over the print or face.
- **Symmetric rooms:** subject on a third and the vanishing point at about 40% or 60%; never a dead-on wall
  plus a centred subject.
- **Placement crop:** x and roll can be set by cropping the 4K still off-centre after rotating it by the
  target roll (zoom cos θ + (16/9)·sin θ), then re-run gate 20 and `print_place_check` (`ANTI-AI-LOOK.md`
  §12.11).

## 4. Frame-0 hook composition

From `research_notes/Hook investigation/2026-10-24/ANY-CATEGORY-HOOKS.md` §1, §4–5 and
`OUR-VIDEOS-FRAME-ANALYSIS.md`:
- **One focal point.** One subject, one line of text, high contrast, the rest soft. Shared gaze across
  viewers predicted staying (Teixeira, Wedel & Pieters 2010). 15 of 36 winners built frame 0 round one
  hero object.
- **A face, large.** 26 of 36 any-category winners open on a face; 0 of our 8 posts did. Face ≥ ⅓ of the
  frame, eyes in the upper third.
- **Motion already happening at 0.0 s, toward the lens.** Approaching subjects capture attention;
  receding ones don't (Franconeri & Simons 2003). Our best hold (01 bone reveal) started mid-step.
- **Text that says what this is.** "the hoodie that preaches from the back" beat "Seven thirteen."
- **Not:** a tiny figure in a doorframe, an aerial crowd with no subject, a still object card.

## 5. Negative space, odds and scale

- **Negative space is the luxury signal.** Pair one saturated field with one object and keep everything
  else empty (STYLE-NOTES C). Every round-2 pick had a plain ground and a margin.
- **Too empty also loses** (attention is U-shaped, Hook research §5): one object should be big.
- **Rule of odds:** if there must be several elements, use one or three, never two equal rivals. Since
  the model miscounts, prefer one strong element.
- **Scale cues:** artwork floats without a scale cue. Product and model shots need one: a person, a known
  object, the model's height and size in the caption.
- **Type around a circle** suits a phrase circling a central motif (STYLE-NOTES B). Re-set ring type in
  code: the model garbled B12b's ring text.

## 6. Colour contrast and palette limits

- **2–4 named colours per piece**, never more than three or four hues (STYLE-NOTES A). Round-2 picks:
  safety orange on bone; tomato red on bone; chrome + hot pink + cobalt on bubblegum pink; butter on
  cobalt; cobalt on chartreuse.
- **The garment colour is part of the palette.** Propose at least two bold colourways the blank really
  offers (Light Pink, Light Yellow, Blue Aqua, Bone, Dusty Pink, Black in the Blender finaliser), and
  check the word at 180 px on each.
- **Many hues can read as one object** when value and saturation stay even (STYLE-NOTES B). Unequal
  values turn it into rainbow clip art.
- **Vibrating complementaries** (orange/blue, magenta/green at equal lightness) shimmer because the
  lightness edge is weak (atlas, Psychedelic Poster; Op Art). Good for rings and backgrounds, bad for
  lettering. Keep op-art lines ≥ 2 pt at print size or they moiré on knit (STYLE-NOTES B).
- **Neon is out of gamut.** Use saturated in-gamut colours: candy red, cobalt, magenta, lime.
- **Photography palette** (look bible): bone, stone grey, concrete and black, with blood red `#B3121B`
  only on the print. The white-canvas site takes extra colour only from the artwork: puffer orange
  `#F2601F`, cobalt `#1D3FB4`, candy pink `#F49DC4`, butter `#F4D27A`, chartreuse `#D3DD2F`.
