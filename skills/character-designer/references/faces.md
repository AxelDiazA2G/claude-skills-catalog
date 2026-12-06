# Face design system (the cure for the one-template face)

The default code face is a circle, two ovals in the middle, a nose bump, a U-smile, blush and
freckles. That is the single biggest "stock" tell after the costume. A face is a set of **decisions**.
Make each one explicitly and write them in `FACE-CHART.md`.

## The chart fields

Measure in fractions of the head's width (W) and height (H).

| Field | Options and range | Notes |
|---|---|---|
| Head shape | Circle, egg, pear (wide jaw), inverted egg (wide crown), bean, square, triangle, long rectangle | Pick from the shape language and personality. Circle is the default to avoid unless it *is* the hook. |
| Cranium vs face mass | Big cranium (young, curious) / big jaw (strong, stubborn) / even | Push it. Even is the stock default. |
| Feature cluster height | Centre of the eyes at 0.45–0.80 of H from the top | Low clusters (0.65–0.8) read young and cute (Dipper). High clusters read mature or odd. |
| Feature cluster spread | Eye spacing (centre to centre) 0.18–0.60 W | Touching eyes (Dipper) about 0.2–0.25; wide-set (Hilda) about 0.45–0.55. Avoid the stock 0.35–0.40. |
| Eye type | Dot; dot with lid; oval with pupil; half-moon; slit; big round with highlight; closed arcs | Choose one per character; the eye type is a signature |
| Eye size | 0.04–0.25 W | Small eyes plus a big head = deadpan; big eyes = expressive |
| Brow type | None; dot; thick bar; thin arc; tilted wedge; unibrow; mass of hair | Brows carry most expressions; choose a type that can act |
| Nose type | None; dot; button; bump in profile; long wedge; bulb; hook | Asymmetric 3/4 placement in the main view |
| Mouth type | Line; small dot; wide flat; offset to one side; pout; big jaw mouth | Plan its 10 expressions and visemes |
| Ears | None; small C; big; hidden under hair or hat | |
| Cheeks and marks | **Default none.** Freckles, blush, scars, moles or stubble only if they are in the detail budget and mean something | Blush plus freckles together = stock |
| Asymmetry | Required: one brow higher, mouth off-centre in 3/4, a hair part, a crooked hat | Perfect symmetry reads dead |

## Rules
1. **No two characters, and no two concepts,** share eye type + brow type + nose type + mouth type.
   They must differ in at least 2 of those.
2. **Shift eye spacing or cluster height by ≥ 15%** between concepts.
3. **Design the face in 3/4 first.** Features wrap around the head: the far eye is narrower and closer
   to the edge, and the nose breaks the far cheek contour.
4. **Expressions change the head shape** (squash on a laugh, stretch on a scream), not just the
   features.
5. **At the smallest use size,** the face reduces to 2–3 marks that still say the emotion. Test it.

## Template: FACE-CHART.md
```
character / concept:
head shape:                 cranium vs face:
cluster height (0–1 of H):  eye spacing (fraction of W):
eye type:        eye size:          brow type:
nose type:       mouth type:        ears:
marks (in detail budget?):
asymmetry decisions:
why this face fits the person (one line):
```
