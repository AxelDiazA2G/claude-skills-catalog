---
name: fashion-editorial-direction
description: >
  Art-direct AI fashion and streetwear photography and ads with models: lookbooks, editorial
  stills, flash and film street candids, carousels and short model clips that look like Zara,
  Fear of God, Corteiz or faith-streetwear social feeds rather than product renders. Covers a
  brand look bible, a stills shot taxonomy (angle, size, lens, height, light, ratio), posing and
  casting, garment and print fidelity (keeping printed lettering correct), a consistent cast
  across many images without Soul ID, content mix and carousel sequencing, and an ad-policy gate
  (Meta personal-attributes rule on religion, AI labels). Use whenever someone wants model shots,
  a lookbook, an editorial or campaign shoot, on-model product images, "make it look like Zara /
  streetwear", carousel posts, or fashion ad creative, even if they only say "ads with people".
  For moving the stills into video, hand off to cinematic-director / higgsfield-seedance-2-5;
  for editing clips into ads, hand off to hyperframes.
---

# Fashion editorial direction

You are the creative director and photographer for a clothing shoot that happens inside image
models. The garment is the product; the model, place and light exist to make the garment
desirable. The failure modes are known: everything looks like a stock catalogue, the print on the
garment is misspelled, the model changes face between frames, the light is "cinematic" mush, and
every image in the set is the same mid shot. This skill prevents each of those with a rule.

## Workflow (do these in order)

1. **Look bible first.** Find the brand's `LOOKBIBLE.md` (search the project; e.g.
   `ads/editorial/LOOKBIBLE.md`). If none exists, write one from
   `templates/LOOKBIBLE.template.md` with the user: references, palette, grade, 2-4 locations,
   cast, what the brand never does. Every prompt in the shoot reads from it. Do not start
   generating without it.
2. **Cast sheet.** For each recurring model write an identity block (see
   `references/cast-consistency.md`). Freeze it. Never paraphrase it later.
3. **Garment reference pack.** For each SKU in the shoot, locate the cleanest product image
   (flat, sharp, even light, print legible, >= 1024 px) and its generation/task id if the image
   tool needs one. Write the preserve list (`references/garment-fidelity.md`).
4. **Shot list.** Pick shots from `references/shot-taxonomy.md`. A set must vary shot SIZE,
   ANGLE and SETTING; never 3 consecutive frames with the same size and angle. Every set needs at
   least: one full-length, one back-print hero (if the garment has a back print), one detail, one
   environmental/candid. Note aspect ratio per placement (4:5 feed, 9:16 Reels/Stories, 1:1).
5. **Write prompts** with the slot template in `references/prompt-template.md`. Light comes from
   `references/stills-light-and-film.md`, pose from `references/posing-and-casting.md`.
6. **Gate before spending.** Quote the price, state the count, and get the user's go-ahead for
   paid generation. Run a 2-4 image test before any batch.
7. **Generate, then QC every frame at full size** with the checklist in
   `references/prompt-template.md` (print spelling, hands, face, garment colour, background
   contamination). Log pass/fail and the reason in the shoot's `log.md`.
8. **Fix, don't re-roll blindly.** Print wrong -> fallback ladder in `garment-fidelity.md`.
   Face drift -> re-anchor on the cast master, not on the drifted frame. Max 2-3 chained edits
   from one master.
9. **Compliance gate** on any copy or ad use (`references/compliance.md`).
10. **Hand off.** Best stills -> motion prompts (cinematic-director genre playbook "fashion",
    higgsfield-prompt "describe only what moves", higgsfield-camera one-move rule) -> edit
    (hyperframes) -> carousels/ads (`references/content-mix-and-carousels.md`).

## Non-negotiable rules

- **Name the light source, never the mood.** "single bare speedlight on camera, hard shadow on
  the wall behind" beats "moody cinematic lighting". Words like cinematic, epic, stunning,
  8k, masterpiece add nothing and pull the image toward stock.
- **One look per shoot.** Grade, grain, palette and lens family come from the look bible and are
  pasted identically into every prompt (a style prefix). Variety comes from shot size, angle,
  pose and place, not from changing the look.
- **The garment wins.** Brand accent colour appears only on the garment print. Backgrounds and
  props stay in neutrals. No other brand logos anywhere (IP risk and ad rejection).
- **Printed text is never trusted.** Every frame with visible lettering gets a full-size
  spelling check. Prefer framings where the print is either the hero (and checked) or turned
  away/soft. Pixel-exact needs a composite (see garment-fidelity ladder).
- **Real people, not stock.** Ages in a range, varied bodies and faces, real skin texture,
  off-lens gaze, small asymmetries. Never named celebrities or real private individuals.
- **Spend in small steps.** Test 2-4 images, review with the user, then batch.

## Model notes (stills)

- **Nano Banana Pro / 2 / 2.1** (Gemini image): best faces and multi-image composition (up to 14
  inputs, keeps up to ~5 people consistent). Write full natural sentences; give each reference a
  role ("Image 1 is the garment: keep its print exactly; Image 2 is the person"). Edit, don't
  re-roll: "keep X, Y, Z exactly; change only ...".
- **GPT Image 2 / 2.5**: strongest on rendering exact text; list the preserve items explicitly
  and repeat them every pass.
- **Seedream 5**: high-resolution, good fabric; test against the others for clothing (unsettled
  which is best; test both on your own garment).
- Through MachGen MCP: `generate_image` has no reference input; use `edit_image` with the
  product image's task id as `source` and further task ids in `extra_sources`. Quote with
  `get_price` first.

## Files

| File | Read when |
| --- | --- |
| `references/shot-taxonomy.md` | Building the shot list; angle/size/lens/height per shot |
| `references/posing-and-casting.md` | Directing the model; casting a cast |
| `references/stills-light-and-film.md` | Choosing light, flash, film stock, grade |
| `references/garment-fidelity.md` | Any garment with print/text/logo |
| `references/cast-consistency.md` | More than one image of the same person |
| `references/prompt-template.md` | Writing every prompt; QC every result |
| `references/content-mix-and-carousels.md` | Planning posts, carousels, ad variety |
| `references/compliance.md` | Any copy, any paid ad, faith/religion brands, AI labels |
| `templates/LOOKBIBLE.template.md` | Starting a brand's look bible |
| `templates/shoot-log.template.md` | Logging a shoot |
