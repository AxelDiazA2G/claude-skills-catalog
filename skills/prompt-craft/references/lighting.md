# Lighting

Name the source, never the mood. "One large softbox key from the top-left" changes the image;
"soft studio lighting" and "moody cinematic lighting" pull it toward stock (fashion-editorial-direction
non-negotiables; round 1's style block said "soft studio lighting, glossy highlights", and many of its
results carried glows and sparkles).
For numbers (ratios, placement angles, source size vs distance, gels in mireds) use the `lighting-design`
skill. For photo light clauses and film looks use
`~/.claude/skills/fashion-editorial-direction/references/stills-light-and-film.md`. This file holds the
Narrow Gate setups and what each one does to our materials.

## How to describe any light in a prompt

Say five things: **type** (softbox, strip, bare flash, sun, window), **size** (large, small, strip),
**position** (top-left, behind, from the right at eye level), **colour** (neutral, warm, a named gel),
and **what it does** (broad soft highlight, thin rim on the outer edge, hard short shadow).

- **Softness comes from apparent size.** A source as large as its distance from the subject wraps and
  is very soft; a source a tenth of the distance or smaller is hard (sun, bare flash). Moving a soft
  source closer makes it softer and darkens the background by falloff (`lighting-design` §2.3).
- **Ratio in words** (key + fill : fill): "soft, low contrast (2:1)" for catalogue and the site;
  "medium contrast (4:1)" for editorial; "high contrast, deep shadows (8:1)" for drama. Commercial
  product and beauty sits at 2:1–3:1.
- **One light family per image.** Mixed sources only where they are the point (UGC realism).

## Social frames: light that belongs to the scene (owner 11-30, house rule 14)

The owner said a reel frame looked like "the girl was rendered". The depth study measured why
(`research/reels-proposals-1129/DEPTH-STUDY.md` §4–5; `ANTI-AI-LOOK.md` §14): flat front light (HP-3 torso
modelling 0.006, real median 0.61), no light wrap from bright backgrounds, practicals that light nothing
(Caleb's sparkler and fire pit), a floating hand with no contact shadow. Our own prompts asked for it:
"fill … behind the phone", "a white wall bounce about one stop darker", "natural phone HDR". This
section applies to social stills, frame 0, ad frames and clips with people. Site, PDP, product and artwork
setups below are unchanged.

Write four things, in this order:
1. **Each source as an object in the frame**, with side, height and distance from her: "the brass porch
   lantern on the wall 1 m above and right of her head". Never a fill "behind the phone" or "from the
   camera"; the phone adds no light unless it is the flash.
2. **What it does to the body:** which side is brightest, where it falls off, the colour it puts on skin and
   fabric: "her right cheek, right shoulder and the right side of the sweatshirt are brightest, falling off
   across her chest; her left side is in the lantern's shadow, lit only by the faint cool blue of the street
   behind her". Every visible light in the frame (lamp, window behind, sparkler, fire, bulb string) lands on
   her somewhere; a bright window behind her wraps round the near edge of her hood or hair in a thin rim.
3. **Contact shadows:** where the body touches the world and the shadow that makes: "a soft grey shadow
   under her palm and fingertips from the pendant above"; "a dark line of shadow where his soles meet the
   concrete".
4. **Depth layers in metres** and what the air does to the far one: "Near: the corner of the island 0.6 m
   from the phone. Her: 1.5 m. The friend at the back counter: 3.5 m. The kitchen window and the dark
   garden: 5 m and beyond, a little lower in contrast."

- **Exposure, not HDR:** replace "natural (phone) HDR" with "phone exposure: highlights in the lamp
  clipped, the shadow side of her stays dark". Models read HDR as shadowless.
- **Banned on social frames:** "evenly lit", "soft flattering light", "studio", "natural HDR", a camera-axis
  fill, and a bounce written as a fill line. A wall may bounce a named source back only from the side it
  really sits on.
- **Colour:** say the colour each source puts on her (warm lantern, blue street). The garment's truth is
  checked afterwards on a whole-frame white-balanced copy; the scene's tint stays (owner 11-30). Don't ask
  for "true garment colour" under a warm practical.

**Clauses to paste** (drafts from DEPTH-STUDY §5, untested: pilot one take before a batch):
- *Kitchen pendant:* "The pendant lamp hangs 60 cm in front of her and 50 cm above her head: the top of
  her head, her cheekbones, nose and the top of her shoulders catch its warm light, the light falls off
  down her body so her hips are a stop darker than her shoulders, and a soft shadow from her chin falls on
  her neck. Her face is lit from above, not from the phone."
- *Practicals in hand:* "The lit sparkler 20 cm from his right hip throws hard warm orange light up onto his
  right hand, wrist and the lower right of the sweatshirt, with flickering sharp shadows of his fingers; the
  fire pit 2 m to his right warms the right side of his trousers and sleeve; the rest of him is lit only by
  the bulb string above and behind him, which rims the top of his beanie and shoulders."
- *Backlit window:* "The big front windows behind and to his left are brighter than anything else: their
  light wraps round the left edge of his hood and shoulder in a thin bright rim, and the back of the hoodie
  facing the phone is half a stop darker than the window-lit counter top."

QC: `depth_study.py qc` (checklist.md): D6 light wrap, D7 torso modelling, D4/D5 white balance; contact
shadows by eye.

## What light does to each material

| Material | It needs | Without it |
|---|---|---|
| Chrome, mirror metal | things to reflect: large softboxes, strip lights, coloured cards, a horizon line, dark gaps between them | grey plastic or a black blob |
| Candy gloss, hard plastic | one large soft key for the broad gradient plus a small bright source for the tight hotspot; a thin rim | flat colour or a wet blob |
| Matte silicone, latex, puffer | a broad soft key, plus a lower raking light to carve creases and stitch lines | flat, pillow-like, mushy letters |
| Jelly, gummy, skin SSS | backlight or a strong rim so light passes through thin parts | grey, dull, opaque |
| Glass | a background with contrast to refract, plus edge light for bright rims | invisible or grey |
| Fabric (fleece, cotton) | a side light at a low angle to show knit and folds; soft enough to keep true colour | smooth plastic, the AI tell |
| Skin | a large soft frontal key, gentle fill, catchlights in the eyes | airbrushed or harsh |

## Setups

### 1. Softbox key + fill + rim (default for 3D artwork)
- **Prompt (proven, round 2):** "one large softbox key from the top-left, soft fill from the right, a
  thin rim light separating the object from the background; crisp specular highlights following every
  curve; soft ambient occlusion where shapes touch."
- **Variants:** for matte, "broad soft highlights, no hard hotspots"; for puffer, "soft sheen highlights
  running along the top of each baffle"; for jelly, add "strong backlight from behind and above for the
  translucency".
- **Ratio:** about 3:1. Reads premium and calm. Our five picks all used it.
- **Blender:** `ng3d.rig_studio` (big key upper-left-front, top strip for top-edge rims, left strip for a
  side rim, cool kicker lower-right, broad frontal fill, warm floor bounce).

### 2. Reflection cards and strip lights for chrome
- **Prompt:** "reflecting a studio of one large white softbox, a cobalt-blue card and a warm tangerine
  card, so the chrome carries clean bands of cobalt and tangerine between near-black gaps and bright
  white highlights; two tall strip lights left and right draw thin vertical highlight lines."
- **Why:** chrome shows the studio, not the light. Cards set the colour, strips set the definition
  lines, dark gaps make it read as metal (atlas, Bevel and Chrome; Image-Based Lighting).
- **Blender:** `pieces2.studio_chrome` worlds (`pastel`, `pink`, `door`): floor colour → dark band →
  crisp white horizon → sky, `x_strips` for dark vertical bands, plus `glam.softbox` cards seen only in
  reflections.

### 3. High-key white seamless (white-canvas site, TikTok Shop main image)
- **Use:** the white-canvas site concept puts the cast and pieces on one white studio floor
  (`site-concepts/2026-10-24-white-canvas/DIRECTION.md`). The TikTok Shop main image must be pure white
  (`research_notes/Hoodie cost and price/product_photos.md` §6.3).
- **Prompt:** "high-key studio on a white paper seamless: two large softboxes at 45 degrees either side
  of the camera, feathered so they overlap evenly across the garment; the background lit separately to
  pure white; a soft contact shadow only directly under the feet; neutral daylight colour, true garment
  colour."
- **Practice:** light the background about 1 to 1.5 stops brighter than the subject so it goes to pure
  white; more than that wraps light round the edges and eats the outline of light garments.
- **Owner rule (2026-10-25):** the backdrop must be pure #FFFFFF in the image itself, with the photo's
  own natural contact or floor shadow kept, so the shot sits straight on the white site. No cutouts with
  added shadows, no CSS/painted shadows. Prompt for "the background overexposed to pure white #FFFFFF
  edge to edge, no grey, no gradient, no vignette; only the natural soft contact shadow under the feet",
  then run `ads/src/white_seamless.py` (backdrop to 255, real shadows kept) and check the edge is
  invisible on a white page. Memory `white-shots-pure-white-natural-shadow`. Nano Banana 2.1 still
  returns a light grey (~#E6E4E4) backdrop, so the script step is required.
- **Watch:** Bone and white garments vanish into white. Keep a slightly darker edge on the shadow side
  of the garment and the natural shadow under the feet; never a grey floor gradient (it breaks the
  pure-white rule).
- **Ratio:** 1.5:1–2:1. Clean, honest, catalogue.

### 4. Clamshell beauty
- **Prompt:** "clamshell beauty light: a large soft beauty dish above the lens angled down and a white
  reflector below the chin, even soft light on the face, two catchlights in the eyes, gentle shadow
  under the cheekbones."
- **Use:** face close-ups of cast in campaign stills. Not for UGC (too polished).
- **Ratio:** about 2:1.

### 5. Hard sun
- **Prompt:** "hard midday sun from high on the left, short crisp black shadows under the brow and chin,
  bright concrete, neutral colour."
- **Use:** graphic streetwear energy, strong colour, outdoor lifestyle. Squinting faces and blown
  white garments are the risk: turn the subject so the sun is at the side, and check that the white
  garment keeps texture.
- **Ratio:** 4:1–8:1.

### 6. Golden hour (use only when asked)
- **Prompt:** "low late-afternoon sun from the left at about 10 degrees, long shadows, warm but not
  orange."
- **Note:** the look bible retired golden hour as an AI signature. Always add "not orange".

### 7. Overcast and open shade (true colour)
- **Prompt:** "flat overcast daylight, soft shadowless light, slightly cool" or "in open shade beside a
  building on a bright day, soft even skylight, no direct sun on the people."
- **Use:** lifestyle in real places, lookbook, any shot where the garment colour must match the truth
  sheet. Ratio about 2:1.

### 8. Window light
- **Prompt:** "a large window to the right, soft directional daylight, the far side of the face falling
  into gentle shadow; a white wall bouncing a little light back."
- **Use:** indoor UGC and fit checks in clean, tidy rooms; detail and fabric shots. Ratio 3:1–4:1.
- **Social frames:** drop the white-wall bounce line (it flattened HP-3). Name the window's side, height and
  distance, what it lights and where it falls off, as in "Social frames" above: "a tall window 1.5 m to her
  right: the right side of her face, shoulder and hoodie bright, falling off into shadow toward her left
  side; the far end of the room a stop darker".

### 9. Coloured gels (artwork and ad frames)
- **Prompt:** "two coloured lights: a cobalt-blue gel from the left and a magenta gel from the right,
  the colours meeting softly across the object; a neutral white key from the front keeps the true
  colour of the garment."
- **Use:** glossy artwork, chrome, night ad frames.
- **Watch:** gels tint the garment. Keep a neutral key on the product, and keep the truth-sheet colour
  (check the garment against its mockup).

### 10. Studio product light (floating cutouts)
- **Prompt:** "two large softboxes at 45 degrees at chest height of the garment, evenly overlapping, a
  soft overhead strip for the shoulders and hood, white seamless background, no visible light stands,
  no hotspot on the fabric."
- **Use:** ghost-mannequin or floating product images (templates.md d). Flat, even, true colour.

### 11. Phone-native ambient (UGC)
- **Prompt (pick one real mix):** "car dome light at night with the phone screen glow", "the room's
  overhead tungsten bulb mixed with blue daylight from the window", "direct phone flash at night,
  background falling to dark, hard flash shadow on the wall".
- **Use:** UGC stills and frame-0 hooks. The owner rejected tidy posed scenes; what fixed them was
  candid camera-roll moments with mixed or harsh light and real mess (memory
  `stills-from-real-templates`; indoors stays clean and tidy, owner 10-30). Grade afterwards with
  `ads/src/phone_look.py`.
- **Then say what each source does to her** and where her contact shadows fall ("Social frames" above): a
  named mix with no body falloff still came back front-lit.

### 12. Backlight for translucency
- **Prompt:** "a strong warm backlight from behind and slightly above, so light passes through the thin
  edges; a soft front fill keeps the face of the object readable."
- **Use:** jelly and gummy, frosted glass, hair rim, skin glow at the ears in portraits. Keep the
  background behind thin edges tinted, never white (prints as a halo).

## Mood by setup

| Setup | Ratio | Mood | Best for |
|---|---|---|---|
| Softbox + fill + rim | 3:1 | premium, calm, designed | 3D artwork, type, objects |
| Reflection cards | n/a | luxurious, metallic | chrome, pearl |
| High-key white | 1.5–2:1 | honest, clean, bright | site, TikTok Shop, white-canvas |
| Clamshell | 2:1 | polished beauty | campaign close-ups |
| Hard sun | 4–8:1 | bold, graphic, summer | outdoor lifestyle |
| Overcast / open shade | 2:1 | calm, true colour | lookbook, real places |
| Window | 3–4:1 | intimate, real | indoor UGC, details |
| Gels | n/a | night, pop | ad frames, artwork |
| Phone ambient | mixed | candid, native | UGC, hooks |
| Scene sources (social) | set by the named sources | belongs to the room | social stills, frame 0, ad frames |
| Backlight | n/a | glowing, soft | jelly, rims, hair |
