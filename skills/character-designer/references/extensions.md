# Extensions: caricature of real people, crowds and armies, animals, era costume systems

Sources and full notes are in `extensions-research.md`. These sections add gates to the main G0–G6.

## A. Caricature of real public figures (politics and history)

**Gate CA1, references.** Gather 8–15 photos (front, 3/4, profile; neutral and talking; period-correct
age) plus video for habitual expression and head tilt. Note the features that stay constant across
every photo. Ignore wide-angle selfie distortion.

**Gate CA2, the likeness spec**, stored as code parameters (a model sheet per person):
- deltas from a neutral template: eye spacing, T-zone length, jaw width, head aspect, hairline,
  mouth width;
- an `exaggeration` scalar from 0 to 1;
- palette;
- signature props.

**Push rules:**
- exaggerate *relationships*, never invented traits;
- push 1 primary relationship +25–40% and 1–2 secondary ones +10–20%;
- the rest compensates (constant mass);
- never push a feature against its real direction.

Test the 0.6 and 0.9 settings on a cold viewer, and pick the strongest one they still name.

**Gate CA3, the ethics and legal check (all must pass):**
- **What to exaggerate:** the public persona and actions (posture, gestures, signature props, policy
  symbols). **Never** race, ethnicity, religion, disability, gender identity, or weight as an insult.
  Skin tone stays true to the reference.
- **Style:** unmistakably cartoon (flat fills, stylised eyes, no photoreal texture). Nothing that could
  be read as factual footage; invented dialogue is labelled as satire.
- **Content limits:**
  - no sexual content involving real people;
  - no mocking of death or injury of identifiable people (YouTube harassment policy);
  - no voice clones of real people (EU AI Act Art. 50(4); YouTube's synthetic-content label).
- **Even-handedness:** the same exaggeration scalar across parties and leaders on the politics channel.
- **Legal basis:** US *Hustler v. Falwell* (parody that can't reasonably be read as fact is protected),
  ECtHR *Vereinigung Bildender Künstler* (satire is protected; politicians tolerate more). If parodying
  an existing artwork, CJEU *Deckmyn* applies (a discriminatory message lets rightsholders object).

**Cast consistency:** one caricaturist "voice" (one set of shape rules) across the cast, a shared body
and head-ratio system, and only the views the rig supports (Spitting Image 2020; Our Cartoon President).

## B. Crowds and armies

**Gate CR1, the base kit:**
- 3–5 body types × 2–3 action loops;
- variation on the **head and upper torso first** (that is where viewers look);
- 6–10 heads, 5–8 hats or helmets, collars and scarves;
- 4–6 period-dyed muted colours.

**Gate CR2, seeded instancing:**
- `rng(seed+index)` picks the body, head, hat, palette, ±6% scale, ±4° lean, mirror, a phase offset,
  and a speed of ×0.9–1.1;
- **no neighbour twins** (reject when any of the 4 nearest share head + hat + colour);
- deterministic seeds.

**Gate CR3, LOD tiers:**

| Tier | Size on screen | Treatment |
|---|---|---|
| T0 hero | > 25% of frame height | Full rig and the accent |
| T1 | 8–25% | Simplified face, own loop, muted |
| T2 | 3–8% | Single colour plus head and hat shape, a 2-frame bob |
| T3 | < 3% | A **silhouette band**: one merged path of heads, spears and banners, one value lighter, with a slow sine on the edge |

**Values and motion:**
- Crowds get lighter and lower in contrast with distance; the hero is the only accent.
- Cloned **appearance** is spotted far more easily than cloned motion. Three walk cycles with
  offsets are enough.
- **Armies:** a vertical rhythm of spears and standards, broken every 7–12 units by a banner or
  officer. Marching uses one loop per rank with a rank-wise phase wave (drill is synchronised).
  Budget mode: hold the crowd still and animate 10–20% of it.

## C. Animals

- Stylise from basic shapes with the show's shape language (Kurzgesagt birds; Wolfwalkers wolves
  carry each girl's shape language).
- Species must be identifiable from the silhouette: body mass ratio, leg count and joint direction,
  head and ear shape, tail. Keep 2–3 species-defining features and drop the rest.
- Animals go through G1–G6 like people: stock check (image-search "cartoon <animal>"), hook, face
  chart (eye placement differs by predator versus prey), lint.

## D. Costume systems across eras (one recurring character, e.g. "you")

- **Identity lock (never changes):**
  - head shape, face chart, hair-mass outline, eye style, height and proportions;
  - **one accent colour in the same zone every era** (neck or chest: a Roman clavus stripe, an 1859
    cravat, a 1904 tie, a 1940 scarf);
  - a silhouette hook restyled per era but always present.
- **Variable layer:** garments, headwear, footwear, props, period palette. Desaturate the period
  palette around the accent.
- **3–5 signals per era**, in priority order: silhouette volume, then headwear, then one garment line,
  then one prop, then palette. Verify each era against primary sources (Met Costume Institute, V&A,
  Kyoto Costume Institute, Library of Congress photos of *ordinary* people, not only fashion plates).
- **Cliché tests:**
  - Is it the costume-shop version (top hats on everyone in 1859, a trench coat for every 1940 man,
    horned Vikings, togas as everyday wear)?
  - Does it match the class, country and occasion?
  - Are the dyes plausible?
  - Is there one ordinary-life detail (a patch, a worn hem)?

  Use a cliché only when the joke is the cliché.
