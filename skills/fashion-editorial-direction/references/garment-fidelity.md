# Garment and print fidelity

The garment is the product. Image models redraw fabric well and lettering badly. Treat every
visible letter as a defect until checked at full size.

## 1. Reference pack per SKU
- The cleanest product image: flat or ghost-mannequin, even light, print sharp and fully in
  frame, >= 1024 px on the short side, plain background. One image per visible side used
  (front, back).
- A written **preserve list** (paste verbatim in every prompt that shows the garment):
  > The [garment] is exactly the one in the reference image: same [colour name] colour, same
  > fit, same rib cuffs and hem. Its [back/front] print is reproduced exactly: "[TEXT LINE 1]" in
  > [colour] [style, e.g. tall condensed bold capitals], "[TEXT LINE 2]" in [colour] [style],
  > [position, size, e.g. centred across the upper back, about 30 cm wide]. Spell the text
  > exactly. No other graphics, logos or text on the garment.
- Name the reference's role and its exclusion: "Image 1 is only the garment: take its colour,
  print and fit; do not take its grey background or its flat pose."

## 2. Framing choices that protect the print
- Print square to the lens (camera at print height, model's back facing camera). Keystoned or
  folded prints are where models invent letters.
- Print large in frame (MS or closer for back prints) or deliberately small and soft. The
  failure zone is "medium-small and slightly turned".
- Arms down or forward, not crossed behind the back over the print. Hood down for back-print
  heroes (a raised hood covers the top line).

## 3. QC at full size (every frame)
- Spelling letter by letter, including punctuation (colon in "7:13").
- Colours of each line, rule lines, small secondary text.
- Position and size against the reference.
- No extra marks: no logo on the chest that is not on the product, no tag text, no brand names.
- Garment colour (bone vs white vs cream drift).
Log PASS / FIX / FAIL with the reason.

## 4. Fallback ladder when the print is wrong
1. **Targeted edit**: re-run an edit on the frame: "Keep everything exactly the same; only
   correct the text on the back of the hoodie to read exactly '[TEXT]' in [style], matching
   Image 2 (the product)." Pass the product as a second input. Max 2 attempts.
2. **Turn it away**: if the shot does not need the print, re-direct so the print is hidden or
   soft (side profile, hood up, jacket over it) and keep the frame.
3. **Composite**: remove the AI print (inpaint the ink pixels), then place the real print art
   shaded by the fabric's own luminance, with matching grain. Pixel-exact; required for any
   hero/ad frame where the print is the message. Proven script (Narrow Gate project):
   `uv run --with opencv-python-headless --with numpy --with pillow python ads/src/composite_print.py in.png art.png out.png --remove x0,y0,x1,y1 --place cx,cy,width [--tilt deg]`.
   Works best when the print is square to the lens; add a perspective warp for strongly turned backs.
4. **Fail**: drop the frame; never ship a misspelled scripture reference or brand line.

## 5. Colour
- Write colour names and hex in the preserve list, but do not trust the model to hit hex values;
  correct colour in the grade with a LUT matched to the product photo.

## 6. Field notes (Narrow Gate shoot 001, Nano Banana Pro)
- Large primary text came out right in 4/4 frames; small secondary text failed first (lost a
  word space: "FEW FINDIT"). Check every word gap.
- The model drifts toward a brighter, wider red and a different condensed typeface; composite
  when the print is the hero.
- Unprompted footwear and accessories carry real brands: "plain white sneakers" became Nike Air
  Force 1 with a swoosh. QC every shoe, cap and bag for marks. Even "plain unbranded canvas
  plimsolls" came out Vans-like with a tiny side tag (shoot 002); inpaint small tags locally.
- Shoot 002 (20 frames): spelling large prints word by word with their colours, and adding
  "(three separate words)" for small lines, gave 18/19 correct prints with no composite needed.
