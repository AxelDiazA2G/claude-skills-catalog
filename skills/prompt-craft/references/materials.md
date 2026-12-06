# Materials library

How to make each surface read right in a prompt, what it fails as, and whether it survives DTG or DTF
printing. Phrases marked **(proven)** come from round-2 briefs that produced owner-liked results
(`research_notes/Design lab/designs/2026-10-24-img2/PROMPTS.md`). The rest are untested phrasing built
from the same rules: test on one image before a batch.

Sources: atlas.letz.ai study, `research_notes/Design lab/atlas-letz/EVALUATION.md` (rules paraphrased,
pages re-read 2026-10-24: Bevel and Chrome, Phong Shading, Subsurface Scattering, Liquid Glass, Frutiger
Aero, Neumorphism, Airbrush, WordArt, Op Art, Psychedelic Poster); taste notes
`research_notes/Design lab/inspiration/2026-10-24/STYLE-NOTES.md`; Blender recipes
`research_notes/Design lab/designs/2026-10-24-3d/src/ng3d.py`, `glam.py`, `pieces2.py`.

## Contents
1. Rules for every material
2. Metals: liquid chrome · polished chrome · brushed metal
3. Shifting colour: iridescent / pearl / opal · holographic
4. Plastics and rubbers: candy gloss PVC · hard glossy plastic · matte silicone and latex · balloon film and mylar · puffer nylon
5. Translucent: jelly and gummy · clear glass · frosted glass · liquid glass and Frutiger Aero
6. Crafted finishes: enamel · ceramic · airbrush
7. Garment decoration: puff print · embroidery · rhinestones (printed look)
8. Real-world surfaces: fleece and cotton · skin

---

## 1. Rules for every material

1. **Separate shape from material.** Construction (bevel, inflation, crushing, stitching) makes the
   shape; reflections, highlights and scattering make the material. Write them in separate slots. To
   test a finish, keep the shape fixed and change only the material (atlas, Bevel and Chrome).
2. **Shiny things need something to reflect.** Name the world: "one large white softbox, a cobalt card
   and a tangerine card", or "pale sky above a crisp white horizon over a dark floor". Default grey
   chrome looks cheap because it reflects nothing designed (STYLE-NOTES C; atlas, Image-Based Lighting).
3. **Metal = hard bands. Plastic = soft gradients plus one tight hotspot.** Chrome needs sharp
   alternation of near-black and bright reflections; a smooth grey gradient reads as plastic. Candy
   gloss is the opposite: broad smooth colour gradients with one small, bright, crisp specular highlight
   that follows the curve (atlas, Bevel and Chrome; Phong Shading).
4. **Translucency is light travelling inside.** Light enters, scatters and exits elsewhere: thin edges
   glow, thick parts stay deep (atlas, Subsurface Scattering).
5. **Glass is defined by what's behind it.** Refraction that bends the background, plus bright rims.
   Physical accuracy isn't needed; transparency alone looks like a flat see-through layer (atlas, Liquid
   Glass).
6. **Silhouette first.** The finish must not fill counters or eat letter edges; a strong outline keeps
   metallic type legible (atlas, Bevel and Chrome).
7. **Iridescence and rainbow are accents.** One oil-slick shift on a mostly silver form reads
   expensive; a full rainbow reads like a toy (STYLE-NOTES C).
8. **Physics sells "real object".** Seams, wrinkles, dents, squash where shapes press together and
   contact occlusion beat a drop shadow (STYLE-NOTES A).

**Print facts that apply to everything** (STYLE-NOTES, ng-design-lab §2): DTG prints gradients and
photo renders best on light or mid garments; on black, soft glows and fades turn grey and hazy from the
white underbase. DTF gives saturated colour on any garment with crisp edges, but fades into nothing come
out as halftone dots. Neither makes real puff texture. True neon is out of gamut. Keep strokes ≥ 1 pt
at final print size, and avoid large dark floods on dark garments (heavy hand). A print has no
transparency: whatever shows "through" a material must be baked into the artwork.

---

## 2. Metals

### Liquid chrome (poured, organic)
- **Reads right:** hard alternation of near-black and bright bands that flow with the form; crisp white
  highlights on the tightest curves; uneven poured thickness that swells and thins; contact occlusion
  where strokes overlap.
- **Prompt (proven, P03c):** "polished liquid chrome, perfect mirror, reflecting a studio of one large
  white softbox, a hot-pink card and a cobalt card, so the chrome carries clean bands of pink and cobalt
  between bright white highlights ... a thin bright rim on the outer edges so the chrome separates from
  the ground." Construction: "one thick stroke of poured liquid metal ... swells on the downstrokes and
  thins on the joins, terminals end in soft round blobs."
- **Name the world:** one white softbox + one or two coloured cards (the ground colour, or its
  complement). For front-on chrome add a horizon: "dark band under a crisp white horizon, pale sky
  above". Iridescence only as "a thin oil-slick sheen along the inner rim only" (R04a).
- **Fails as → fix:** grey plastic → ask for hard bands; dark blue mush losing the silver (P03b) → keep
  the white softbox dominant; thin white outline (P10b, R09) → "its edge is a soft rolled chrome rim"
  plus retouch; drips and droplets everywhere → "one drip at most" or exclude drips and puddles.
- **Print:** DTG is strong on light and mid garments. On black use DTF and keep bright highlights and a
  light rim, or the dark bands sink into the fabric. The model's white outline prints as a halo ring.
- **Blender:** `glam.mat_chrome` (metallic 1, roughness 0.03–0.06 via noise) inside
  `pieces2.studio_chrome`: a world gradient of floor colour, dark band, crisp white horizon and sky,
  with dark side strips that draw the vertical definition lines, plus softbox cards visible only in
  reflections.

### Polished chrome (hard surface, bevelled)
- **Reads right:** a bevel or chamfer catches a bright edge line; flat faces mirror large reflected
  planes; strong silhouette; counters stay open.
- **Prompt:** "hard-surface polished chrome letters with a 45-degree bevel on every edge; the flat faces
  mirror a dark floor, a crisp white horizon and a pale sky; a bright highlight runs along each bevel;
  counters stay open."
- **Fails as → fix:** flat letters with no edge light → name the bevel highlights; tangled Y2K spikes
  (B08a) → limit spikes to the stroke ends; texture overpowering the letters → A/B the same word in matte.
- **Print:** as liquid chrome.

### Brushed metal
- **Reads right:** fine parallel brushing lines; highlights stretched across the brushing direction;
  satin, lower contrast than chrome.
- **Prompt:** "brushed aluminium, fine straight brushing lines running horizontally, long soft streaks
  of highlight stretched across the brushing, satin rather than mirror."
- **Fails as → fix:** dirty grey noise → name the direction and "satin"; reads as grey plastic → add a
  cool coloured reflection or an anodised tint.
- **Print:** lines under 1 pt vanish or moiré on fleece; make the brushing coarse at print scale and
  check at 180 px, where it can read as flat grey.
- **Blender:** metallic 1, roughness 0.25–0.35, anisotropy about 0.7 with the tangent along the brushing.

---

## 3. Shifting colour

### Iridescent, pearl, opal
- **Reads right:** a pale base whose colour shifts with angle (thin film), for example pink to lilac to
  mint where the surface turns away; a satin coat; soft broad sheen.
- **Prompt:** "pearlescent opal finish: a pale blush-pink base under a satin clear coat, the colour
  shifting softly to lilac and mint only where the surface turns away from the camera; broad soft
  highlights."
- **Fails as → fix:** party-store foil (P07, B02a) or rainbow toy → limit the shift to two hues at the
  edges and say "pearl", not "holographic"; chalky and flat → add the satin coat highlight.
- **Print:** subtle shifts flatten to pastel on DTG; pastel on dark garments needs DTF; pearl on a Light
  Pink blank loses contrast, so pick a contrasting ground or garment.
- **Blender:** `glam.mat_pearl` (metallic 0.45, roughness 0.16, coat 0.8, lilac sheen 0.4, thin film
  280–640 nm driven by noise); `ng3d.mat_iridescent` for a soap-bubble sheen.

### Holographic
- **Reads right:** crisp rainbow diffraction stripes on a silver base, changing with angle.
- **Prompt:** "holographic silver foil, mostly silver, with crisp narrow rainbow diffraction stripes
  running diagonally."
- **Fails as → fix:** the whole piece turns into unicorn rainbow → keep it to a rim, one band or one
  small object.
- **Print:** DTG and DTF have no foil, so a printed hologram reads as a gradient. Real foil needs a
  screen printer (not Printify). Accent only.

---

## 4. Plastics and rubbers

### Candy gloss PVC (inflated)
- **Reads right:** broad smooth colour gradients, long softbox reflections, one tight bright hotspot per
  curve, a clear-coat double highlight, faint saturated glow at thin edges, soft occlusion where shapes
  press together.
- **Prompt (proven, P10a):** "high-gloss inflated PVC with a hard lacquer shine, crisp long vertical
  highlights from the softbox on every letter ... soft ambient occlusion where letters press together."
- **Fails as → fix:** stock bubble font (P05b, P08a) → force a construction; air mattress or pool float
  (P06c, R05) → fewer highlights or switch to a matte or fabric finish; "balloon" adds knots (P02) →
  say "inflated vinyl sculpture".
- **Print:** prints well with DTG on light garments; keep highlights inside the silhouette and avoid
  white glows; DTF on dark garments.
- **Blender:** `glam.mat_candy` (roughness 0.16–0.28, coat 1.0 at coat roughness 0.015–0.025, subsurface
  0.12–0.15) with `pieces2.studio_candy` (top area light, two rim strips, a weak warm bounce from below).

### Hard glossy plastic (injection-moulded)
- **Reads right:** firm, not inflated; small rounded edges; tight crisp highlights; a faint mould
  parting line.
- **Prompt:** "hard glossy injection-moulded plastic, small rounded edges, crisp tight highlights, a
  faint mould parting line."
- **Fails as → fix:** toy (R01 rainbow stacker, R07 Lego tiles, R12 ring stacker) → don't combine
  primary colours, stacked rings and balls; use it for small accents only.

### Matte silicone and latex
- **Reads right:** no gloss; broad soft highlights; velvety, chalky surface; deep soft occlusion in
  creases; crushing, dimples and seams; latex glows faintly at thin seams.
- **Prompt (proven, P09b):** "matte soft-touch silicone with a velvety, chalky finish and only a faint
  sheen on the tightest curves; no gloss", with construction "overinflated letters pushed together so
  they deform where they press, with deep soft creases, dimples and crushed folds". Latex variant (P02):
  "matte latex balloon rubber with a faint satin sheen, very slightly translucent along the thin seams".
- **Fails as → fix:** mushy letters (P09a E) → spell out legibility per letter ("the E has three clear
  separate arms"); vignette on the ground → "no vignette"; knots (P02) → never "balloon".
- **Print:** excellent with DTG; creases are low contrast, so check at 180 px.
- **Blender:** `ng3d.mat_matte` (roughness 0.5, subsurface 0.35, sheen 0.25), optional pale-to-colour
  gradient.

### Balloon film and mylar
- **Reads right:** a heat-welded pinched seam around the edge, stretch wrinkles at corners and counters,
  slightly puckered tips; mylar adds crinkled mirror reflections.
- **Prompt:** "two flat sheets welded together, a soft pinched seam around the outer edge, gentle
  stretch wrinkles at the corners" (P02 construction), finished in latex, silicone or nylon.
- **Fails as → fix:** party-store balloon (P07, B02a: "too literal") → keep the seams and wrinkles but
  drop foil, knots, ribbons and strings.

### Puffer, quilted nylon
- **Reads right:** stitched baffle channels puffed between tight pinched stitch lines, a ripstop grid up
  close, satin sheen along the top of each baffle, occlusion in every stitch line, natural creasing on
  bends; one colour.
- **Prompt (proven, P06b, PICK 1):** "every letter is built like a puffer jacket: stitched horizontal
  baffle channels filled with down, each channel puffed and rounded, tight pinched stitch lines between
  channels ... the stitching follows the letter shapes", material "ripstop nylon shell with a soft
  satin sheen, fine ripstop grid texture visible up close".
- **Fails as → fix:** wet-look gloss baffles read as an air mattress (P06c) → keep satin ripstop; zips
  and labels sneak in → exclude them.
- **Print:** DTG/DTF print the look only. Stitch lines are thin dark lines: keep them ≥ 1 pt at print size.

---

## 5. Translucent

### Jelly and gummy (subsurface)
- **Reads right:** light from behind passes through: thin edges glow lighter and warmer, thick centres
  stay deep; wet glossy skin with small crisp highlights; clean inside.
- **Prompt (proven, P04):** "translucent cherry-red jelly with strong subsurface scattering: light
  enters from behind and the thin edges glow a lighter warm red while the thick centres are deep ruby; a
  wet, glossy skin with crisp small highlights; perfectly clean inside, no bubbles, no particles",
  lighting "strong backlight from behind and above for the translucency".
- **Fails as → fix:** a bright edge line looks like a sticker (P04a) → "the edge glow fades into the
  body"; sugar coating, bubbles or particles → exclude; too much scattering looks waxy; clear glass with
  absorption looks grey and dull.
- **Print:** no real transparency. Bake a tinted "through" colour. Never let a white floor show through
  thin edges: it prints as a pale halo round every letter (`pieces2.studio_jelly` note). Best with DTG
  on light garments; on dark garments the glow turns to grey haze.
- **Blender:** `ng3d.mat_jelly` (subsurface 1.0 with radius from the colour, transmission 0.5–0.55, IOR
  1.42, coat 1.0), `studio_jelly` with a large area light behind, `film_transparent_glass = False`.

### Clear glass
- **Reads right:** refraction bends what's behind; bright rims at the edges; dark lines inside thick
  parts where it reflects dark surroundings.
- **Prompt:** "clear thick glass with rounded edges, bending the cobalt and pink stripes of the
  background behind it, bright white rims along every edge, dark refracted lines inside the thickest
  parts."
- **Fails as → fix:** invisible or grey → give it a pattern or coloured shapes behind to refract.
- **Print:** a transparent print has nothing behind it. Bake the refracted pattern inside the object;
  DTG on light garments.

### Frosted glass
- **Reads right:** everything behind it is softly blurred and lightened, with a soft bright edge and a
  satin surface highlight; no sharp refraction.
- **Prompt:** "frosted acid-etched glass: the colours behind it softly blurred and lightened, a soft
  bright edge, a satin highlight on the surface."
- **Fails as → fix:** a white milky blob → name the colours behind it.
- **Print:** the blur becomes gradients; white haze on dark garments.

### Liquid glass and Frutiger Aero
- **Liquid glass reads right:** rounded translucent forms that refract and blur what's behind, bright
  edge highlights, a light tint taken from what's underneath, a subtle shadow below.
- **Frutiger Aero reads right:** glossy aqua bubbles, translucent glass panels, grass green and sky blue,
  pale oval white highlights, optimistic and clean.
- **Prompts:** "a thick rounded liquid-glass lozenge floating over cobalt and pink shapes, which it bends
  and softly blurs; bright white rims tracing its edges; a faint pink tint picked up from below." /
  "Frutiger Aero look: glossy aqua glass bubble with a pale oval highlight at the top-left, grass green
  and clear sky blue, clean and polished."
- **Fails as → fix:** transparency alone looks like a flat see-through layer → add refraction, blur and
  rims; screensaver kitsch → one object, plain ground; gritty textures break the look.
- **Print and demand:** the aqua and green palette leaves the women-first pink palette, and the atlas has
  no trend data. Check search demand before a run (EVALUATION §2d). White highlights must be solid
  shapes to print on dark garments.

---

## 6. Crafted finishes

### Enamel
- **Reads right:** flat glossy colour fields recessed between raised polished metal walls; a clean white
  sheen across the enamel.
- **Prompt:** "hard enamel: glossy fields of cobalt and candy-pink enamel set between raised polished
  chrome walls, a clean white softbox sheen across the enamel." (B15 chrome flower direction)
- **Fails as → fix:** reads as a badge or pin, which the owner rejected → use enamel as the material of a
  round 3D object, not a flat badge; hubcap feel (R06) → fewer, bolder cells.
- **Print:** crisp and strong. Gold rims go mustard on DTG: ask for bright polished gold and check.

### Ceramic
- **Reads right:** a thick glossy glaze that pools darker in recesses, a soft broad highlight, a slightly
  uneven hand-made surface; bisque is chalky.
- **Prompt:** "glazed ceramic, thick glossy glaze pooling darker in the recesses, a soft broad highlight,
  slightly uneven hand-made surface."
- **Fails as → fix:** reads as plastic → add glaze pooling and irregularity.

### Airbrush
- **Reads right:** smooth gradients built in sprayed passes, crisp masked edges next to soft overspray,
  chrome painted as hard white bands beside soft stippled shadow (atlas, Airbrush).
- **Prompt:** "airbrushed illustration: smooth sprayed gradients, crisp hard masked edges on the main
  shapes, soft overspray only at the free edges, painted chrome highlights as hard white bands."
- **Fails as → fix:** generic digital gradient → name the masks and the overspray.
- **Print:** airbrush chrome on a washed tee is a DTG-native premium look (STYLE-NOTES D, refs 50–51).
  Overspray on dark garments becomes grey haze: keep it inside shapes or use light blanks.

---

## 7. Garment decoration

### Puff print (real or rendered)
- **Real puff** is raised, rounded, slightly matte ink with tiny cracks where the fabric flexes. On
  Printify only Gildan 18500 and Comfort Colors 1717 via Fulfill Engine, back max about 10.9 × 11.5 in.
  Photo prompt: "raised puff-print ink, soft rounded relief about 1 mm high, light catching the top
  edges, tiny cracks where the fabric flexes."
- **Rendered puff on DTG/DTF** is tone-on-tone soft extrusion (atlas, Neumorphism): the same colour as
  the ground, a soft highlight top-left and a soft shadow bottom-right, blurred edges. Contrast is low by
  nature, so legibility is the risk: check at 180 px on every colourway. Don't add drop shadows that make
  it look like a separate sticker.

### Embroidery
- **Reads right (photo):** satin stitches with a directional sheen, stitch direction changing per area,
  visible thread thickness, slight puckering of the fabric around the edge.
- **Prompt:** "dense satin-stitch embroidery in glossy polyester thread, the stitch direction catching
  the light, slight puckering of the fleece around the edges."
- **Production:** flat colours only, at most 6 thread colours, no gradients, text at least about 0.25 in
  tall, midweight blanks only (ng-design-lab §2). Never generate embroidery art with gradients.

### Rhinestones (printed look)
- **Reads right:** small round faceted stones evenly spaced along a contour, each with one tiny sharp
  white highlight and a dark facet.
- **Prompt:** "a contour of small round faceted rhinestones set evenly along the letter edges, each stone
  with one tiny sharp white highlight."
- **Fails as → fix:** star glints and sparkles everywhere (the round-1 cliché) → glints only on the
  stones; exclude stars and lens flare.
- **Print:** real rhinestones are not a Printify option. Printed stones must be large enough to stay
  round at print size: check at 100% on fleece, where tiny highlights close up.

---

## 8. Real-world surfaces

### Fleece and cotton (how garments must read in photos)
- **Reads right:** brand new and freshly steamed. The panels are smooth, with no creases, crumples,
  packing fold lines or wear. The fine matte knit is visible. Heavy fleece hangs in a few large, soft,
  rounded drape folds from its own weight, only where the body bends (inside the elbows, just above the
  waistband). Never sharp paper folds or small crumpled wrinkles. Ribbed cuffs and hem lie straight.
  Drawcords and eyelets match left and right. Pocket and seam stitching shows. Tees show jersey knit,
  collar rib and a boxy hang on heavyweights. Garment-dyed pieces show mottling.
- **Prompt (fresh-garment clause, 2026-10-26):** "The garment is brand new and freshly steamed, as on a
  professional product shoot: the panels hang smooth with no creases, crumples, crinkles, packing fold
  lines or wear; the only folds are a few large soft drape folds from the heavy fleece's own weight
  inside the elbows and just above the ribbed waistband. Heavyweight cotton fleece with a visible fine
  matte knit, ribbed cuffs and waistband lying straight, flat drawcords with nickel eyelets" (details
  from the product's `truth.json`). Never write "creases", "wear", "natural wrinkles" or "never smooth":
  the model reads any of them as crumpled fabric. This clause is for **site, PDP, product, flat and
  floating shots**.
- **Social variant (owner 11-30, SKILL.md rule 14):** social stills, frame 0 and ad frames drop "freshly
  steamed … no creases". The garment is still new (no crumples, storage creases or packing lines), but it
  moves with a body: "The garment is brand new, worn for an hour: soft drape folds at the elbows, the waist
  and where the arm bends, the heavy fleece's own matte knit texture; ribbed cuffs and waistband lying
  straight" (details from `truth.json`). Then de-crease only to drape and shape ≥ 0.9 of raw, or skip it
  on a moment frame (`ANTI-AI-LOOK.md` §14.7). Why: smooth panels plus front light read as paper; our raws
  start at subject local contrast 1.92 against 3.42 in real photos, and de-crease took 20–35% more of the
  drape (`DEPTH-STUDY.md` §4). Draft wording: pilot one take; if the fleece crumples, drop "worn for an
  hour" and keep the rest.
- **Black fleece:** "the black fleece keeps its knit and fold shading, darkest only in the folds". Never
  darken a black garment with one gain on the whole garment (RC2 lost 40% of its shading); a needed
  darkening goes on a low-pass with the high-pass kept.
- **Fails as → fix:**
  - Wrinkle-free plastic sheen, vacuum-smooth panels, wrong colour, wrong size (the shopper-reported AI
    tells, `research_notes/Hoodie cost and price/product_photos.md` §4.1) → truth sheet + fit image +
    the visible matte knit. Knit texture and real drape keep it from looking plastic; wrinkles don't.
  - Crumpled, storage-creased fabric across the panels (shoot 039 test S1, 2026-10-26: we had asked for
    "soft natural folds" and "never smooth") → the fresh-garment clause, then `ads/src/fabric_decrease.py`
    on the blank. The clause alone took the S1 retake only from 2.45 to 1.88 (limit 1.0); the pass took it to
    0.94. Nano Banana has a strong crumpled-fleece habit, so both are needed. Owner: "if it looks creased already, what would the user expect".
- **Print interplay:** real ink takes on the fabric colour; `print_fit.py --ink-mix 0.2 --fabric-hex`
  handles it. Don't ask the model to draw ink.

### Skin
- **Reads right:** pores, fine vellus hair, small asymmetries, flyaway hairs, colour variation (redness
  at the nose and knuckles), a little T-zone sheen; a warm glow only at ears, nostrils and fingers when
  backlit (atlas, Subsurface Scattering).
- **Prompt:** the look bible closing line: "Natural skin texture with visible pores and a few flyaway
  hairs; clothes show real wear."
- **Fails as → fix:** airbrushed beauty-filter glow, waxy skin (too much scattering), plastic faces in
  motion, perfect symmetry. "8K", "hyperrealistic" and "flawless" make it worse. Never use Real-ESRGAN on
  faces (memory `seedance-ugc-method`). Retouching never blurs texture (photography-factors.md, post).
  After generation, `ads/src/skin_realism.py` takes out the broad AI shine and adds pores, relief and redness
  (house step for stills; it can't rescue a face the prompt made plastic, so regenerate those).
