# Consistent cast without Soul ID

## Identity block (frozen per model)
30-50 words, written once, pasted verbatim into every prompt with that person. Include one
checkable landmark used in QC.

> MODEL A, "Eli": a man in his early twenties, slim athletic build, warm medium-brown skin, short
> tight black curls with a faded side, clean-shaven with a faint moustache shadow, dark brown
> eyes, straight nose, a small mole under the left eye (landmark), calm steady expression.

Do not change adjectives between prompts ("medium-brown" becomes "tan" -> new person). Do not
add age numbers when moving to Seedance video (it ages faces; use "early twenties").

## Master and references
1. Generate (or pick) one **master portrait** per model: MCU, neutral light, neutral expression,
   plain background. Approve it with the user.
2. Optional 4-view sheet: front, three-quarter, profile, back of head; plus one strong expression
   (laughing). Helps video models later.
3. Every new frame uses the **master** (not the last good frame) as the identity reference:
   "Image 2 is the person: keep their face, skin tone, hair and build exactly."
4. Chain depth: at most 2-3 edits from the master before re-anchoring. Consistency decays with
   every chained edit.
5. Nano Banana Pro keeps up to ~5 people consistent in one composition; pass one master per
   person and name them ("the man from Image 2 and the woman from Image 3").

## Reference budget per frame (field-tested, Nano Banana Pro)
- 1 person + 1-2 garments (2-3 reference images): likeness and prints hold reliably.
- 2 people + 2 garments (4 references): held in 2/2 frames.
- 4 people + 4 garments (8 references): FAILED: one identity swapped, a logo redrawn, secondary
  text dropped. For groups, generate pairs and compose in a second edit, or composite.

## Wardrobe matrix
Track model x SKU x location x shot in the shoot log so that the same person is not in the same
SKU in every post, and every SKU appears on more than one body type.

## QC
- Landmark present and on the correct side.
- Hairline, skin tone and build match master side by side.
- If drift: re-run from master with the identity block; never "fix" by describing the drift.
