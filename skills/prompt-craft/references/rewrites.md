# Rewrites: three weak round-1 prompts, redone with this method

Round 1 (`research_notes/Design lab/designs/2026-10-24-img/CONCEPTS.md`) did not save full prompts. Each
call was "Style B" plus a one-line brief, and CONCEPTS.md logs the brief as a summary. The "before" text
below is that Style B block plus the logged summary, so it is a faithful reconstruction, not a verbatim
copy. The rewrites are **untested** (no generation spend). They reuse phrasing that worked in round 2
(`.../2026-10-24-img2/PROMPTS.md`); pilot one image before any batch.

**Style B (prepended to every round-1 call):**
> Premium modern art print for the back of a streetwear hoodie (full-colour DTG), the kind of graphic a
> top designer charges for. Centred single artwork filling about 85% of the frame, isolated on a plain
> flat pure white background, no garment, no mockup, no scene, no frame. Rich saturated colour, depth,
> soft studio lighting, glossy highlights, smooth gradients allowed, crisp clean silhouette edges.
> Original artwork, no other brand logos, no copyrighted characters. Only the lettering specified,
> spelled exactly.

What Style B gets wrong for every piece: "the kind of graphic a top designer charges for", "rich",
"depth" and "premium" are adjectives the model can't act on; "soft studio lighting, glossy highlights"
names no source, so the model invents glows and sparkles; 85% fill becomes about 95%; pure white is the
worst ground for translucent and white-edged pieces (pale halos when printed).

---

## 1. B02-puffy-few-b: crowded type (on the round-1 board, but everything round 2 removed)

**Before (Style B +):** gigantic puffy "FEW", candy-apple red to tangerine, a door cut into the W with a
tiny figure, bubbles and sparkles; "FEW THERE BE THAT FIND IT".

| Slot | Before | Problem | Fix |
|---|---|---|---|
| Idea | word + door + walker + bubbles + sparkles + verse line | five ideas compete; nothing reads at 180 px | one idea: the only way through the word is a narrow door |
| Construction | "puffy" | stock bubble font | overinflated letters pressed together; door cut cleanly through the W; legibility per letter |
| Material | none | "glossy highlights" → sparkle | inflated PVC: broad gradients + one tight hotspot |
| Light | "soft studio lighting" | no source | softbox key top-left, fill, rim, occlusion where letters press |
| Palette | red to tangerine gradient + extras | gradient plus effects reads clip-art | one colour on one ground |
| Composition | 85% | overfills | about 64% with margin |
| Exclusions | none | sparkles were asked for | short line of real risks |

**After:**
```
Art-direction brief for a premium 3D type render, used as the back graphic of a streetwear hoodie
(IND4000, Bone and Light Pink).
References: @image1 and @image2 are mood references ONLY for glossy inflated letters with soft contact
occlusion and one-colour restraint. Do not copy their letters, words, colours or layout.
Subject: the single word "FEW" (three capital letters F-E-W, spelled exactly), one line, nothing else.
The idea: the only way through the word is one narrow door.
Construction: fat overinflated letters pressed tightly together so they squash where they touch; a tall
narrow arched doorway (flat threshold, straight sides, round top) is cut cleanly through the middle of
the W, its rolled edges showing the plain ground through it; the F has two clear arms, the E three clear
separate arms, and the W still reads as a W around the doorway.
Material: high-gloss inflated PVC with a hard lacquer shine: broad smooth colour gradients, crisp long
softbox highlights and one tight bright hotspot on each curve.
Lighting: one large softbox key from the top-left, soft fill from the right, a thin rim light; soft
ambient occlusion where letters press together and inside the doorway's rolled edge.
Camera: 85 mm lens, straight-on with a very slight high angle, everything in focus.
Render: Cinema 4D and Octane look, raytraced reflections, ambient occlusion.
Composition: the word centred with generous empty margin all around (word width about 64% of the
frame), no frame, no border, nothing else in the image.
Background: plain solid seamless bone white, one flat colour, no gradient, no vignette, no floor line,
no scene, no shadow cast on the background.
Palette: candy-apple red letters, one colour only, on a bone-white ground.
Keep: one single sharp layer of lettering; the doorway reads clearly as a door, not as a letter.
Exclude: figures, path, bubbles, sparkles, stars, glow, halos, lens flare, extra words, logos, watermark.
```
If the verse line is wanted, set "FEW THERE BE THAT FIND IT · MATTHEW 7:14" in code with an OFL font
under the art; don't ask the model for small type.

---

## 2. B11-gummy-keyhole-c: busy, mixed materials (rejected: "busy")

**Before (Style B +):** tangerine and pink gummy keyhole, ripple rings round it, a cobalt bubble "FEW".

| Slot | Before | Problem | Fix |
|---|---|---|---|
| Idea | keyhole + rings + word | three ideas | the keyhole alone |
| Material | "gummy", rings and bubble unspecified | three finishes fight | one jelly, described by how light moves through it |
| Light | "soft studio lighting" | jelly can't glow without light behind it | strong backlight + front key + rim |
| Background | pure white | thin jelly edges refract the white and print as a pale halo | tinted blush ground (`pieces2.studio_jelly` note) |
| Palette | tangerine, pink, cobalt + rings | four colours, no calm ground | tangerine jelly on blush pink |
| Known habit | — | bright sticker-like edge line (P04a) | "the edge glow fades softly into the body"; exclude outline |

**After:**
```
Art-direction brief for a premium 3D render, used as the back graphic of a streetwear hoodie (IND4000,
Light Pink, DTG).
References: @image1 and @image2 are mood references ONLY for translucent candy material, subsurface light
and restraint. Do not copy their shapes, words, colours or layout.
Subject: one object, no text. A single fat, soft keyhole shape (a round top over a tapering slot)
standing upright and facing the camera, like an oversized gummy sweet. Through the slot you see only the
plain background.
Construction: fully rounded edges and slightly bulging faces; the slot cut cleanly through with soft
rolled edges; symmetrical left to right.
Material: translucent tangerine jelly with strong subsurface scattering: light enters from behind, the
thin rolled edges glow a lighter warm orange while the thick body stays deep amber; a wet, glossy skin
with small crisp highlights; perfectly clean inside.
Lighting: strong warm backlight from behind and above for the translucency, a large soft key from the
front-left, a thin rim light; crisp small specular highlights on every curve.
Camera: 85 mm lens, straight-on, everything in focus.
Render: Octane look, physically based subsurface scattering, raytraced refraction, ambient occlusion.
Composition: the keyhole centred with generous empty margin all around (height about 64% of the frame),
no frame, no border, nothing else in the image.
Background: plain solid seamless pale blush pink, one flat colour, no gradient, no vignette, no floor
line, no scene, no shadow or coloured light cast on the background.
Palette: tangerine jelly only, on a pale blush-pink ground.
Keep: the edge glow fades softly into the body; one object only.
Exclude: outline stroke, sugar coating, bubbles, particles, text, sparkles, halo around the object, lens
flare, logos, watermark.
```

---

## 3. B26-saturn-word-a: a ring that hides a letter (rejected: "ring hides the W of NARROW")

**Before (Style B +):** "NARROW" / "GATE" bubble letters with a Saturn ring round them.

| Slot | Before | Problem | Fix |
|---|---|---|---|
| Idea | words + planet ring | the ring has nothing to do with the gate; two ideas | the words alone, made special by material and floating |
| Subject | two words | no letter-by-letter spelling, no layer rule | spell both, same-width lines, single sharp layer |
| Geometry | ring crossing the word | the model can't keep a ring from covering letters | nothing in front of any letter; if a ring is wanted, build it in Blender (`glam.torus`) where occlusion is exact |
| Construction | "bubble letters" | stock bubble font | floating inflated letters, each turned a little; open counters |
| Material | none | default plastic | pearl/opal with a limited two-hue shift (owner-liked finish) |
| Exclusions | none | rainbow is the pearl's typical failure | exclude rainbow, not rings (rings are no longer a risk, so naming them would only prime them) |

**After:**
```
Art-direction brief for a premium 3D type render, used as the back graphic of a streetwear hoodie
(IND4000, Bone and Blue Aqua).
References: @image1 and @image2 are mood references ONLY for pearlescent inflated surfaces, soft studio
light and restraint. Do not copy their letters, words, colours or layout.
Subject: two short lines of capital letters, spelled exactly: "NARROW" (six letters N-A-R-R-O-W) on the
first line and "GATE" (four letters G-A-T-E) on the second, both lines the same width, nothing else. One
single sharp layer of lettering only.
Construction: fat inflated letters with soft rounded edges and a fine pinched seam round each outer edge;
each letter floats on its own, lifted and turned a few degrees differently from its neighbours; every
counter stays open; the W keeps two clear V-shaped notches.
Material: pearlescent opal: a pale blush-pink base under a satin clear coat, shifting softly to lilac
and mint only where the surface turns away from the camera; broad soft highlights.
Lighting: one large softbox from the top, two narrow strip lights left and right for soft rims, a faint
cool bounce from below.
Camera: 85 mm lens, straight-on with a very slight high angle, everything in focus.
Render: Cinema 4D and Octane look, raytraced reflections, ambient occlusion.
Composition: the two-line block centred with generous empty margin all around (block width about 64% of
the frame), no frame, no border, nothing else in the image.
Background: plain solid seamless cobalt blue, one flat colour, no gradient, no vignette, no floor line,
no scene, no shadow cast on the background.
Palette: pearl pink with a lilac and mint shift; cobalt ground.
Keep: every letter fully visible and readable, nothing in front of any letter.
Exclude: rainbow, sparkles, stars, glow, extra words or letters, logos, watermark, drop shadow.
```

---

## The pattern across all three

1. Cut to one idea, and say what it means ("the only way through the word is one narrow door").
2. Give the letters or object a physical construction, with legibility spelled out per letter.
3. Name the material by how light behaves on it, and name the light that makes that happen.
4. Pick one flat ground that suits the material and the print route; ask for less fill than you want.
5. End with a Keep line for the wanted state and a short Exclude line of real risks only.
