# Pre-production file templates

Keep every file short. Each one exists to make a decision checkable later.

## BRIEF.md
```
Message (one sentence):
Audience / platform / aspect(s) / length:
Tone (3 adjectives, plus 1 "is not"):
Visual references (named, with links; no "modern" or "clean"):
Period / subject sources (primary first):
Hard constraints (all-code, no images, brand colours, fonts):
Success test (what a viewer can say after one watch):
```

## BEATS.md (the beat sheet; the VO is the timing master)
| # | Time (s) | VO line (exact) | Visual intent (what we see and why) | Shot | On-screen text (never repeats VO) |
|---|---|---|---|---|---|

## Animatic (in code)
- Grey or flat placeholder shapes at final positions.
- The real VO, the real cuts and the real camera moves.
- Render a contact strip every 0.5 s plus a low-res preview.
- **Lock:** write the shot table with exact in/out times. Nothing in later stages may change a length
  without reopening this gate.

## COLOR-SCRIPT.png
- One 160×90 flat panel per beat, 3–4 colours each, no detail.
- Panels in one row per act, read left to right.
- Note under each panel: key light colour and mood word.
- Mark climax panels.

## LOOK-SPEC.md
```
Palette: name #hex role, … (5–8 colours plus 1 accent; roles BG / MG / character / accent / ink)
Value groups: G1 (lightest) … G4/5 with what lives in each (sky = G1, far hills = G2, …)
Key light: direction (e.g. upper right, 35° above horizon), colour #hex; shadow colour rule (base hue shifted toward ambient, −15–25% lightness, never grey/black); highlight rule (+10–15% lightness, warm toward key)
Line: none | one weight | tiers (silhouette X px, interior Y px, detail Z px at final res), colour #hex
Texture: one treatment (e.g. fractal grain 6% over everything) or none
Type: families, sizes per role, case rules
Accent use: only on the focal subject / key information
```

## WORLD-RULES.md
```
Shape families: characters = …, structures = …, nature = … (primary + secondary per class)
Corner radius: r = k × short side, or tiers S/M/L in px
Detail-density gradient: where detail clusters (focal zones) and where shapes stay big and quiet
Simplification parity: the one abstraction level everything shares (describe with an example)
Depth planes: count, what's on each, haze rule per plane (value/saturation shift toward sky colour)
Human-scale cues: what tells the viewer the size of things (railings, lamps, doors, people)
Build rules: separate named parts, pivots at joints, layer order, live text
```

## SHOTLIST.md
| Shot | In–out (s) | Camera (position, target, lens or FOV, move and easing) | Composition (subject zone, quiet zones, caption keep-out) | Depth planes | Transition in/out |
|---|---|---|---|---|---|

## ASSET-LIST.md (to asset-creator)
| id | class | shots | largest / smallest on-screen size (px) | views | states | moving parts + pivots | depth plane | priority |
|---|---|---|---|---|---|---|---|---|

## ACTING-NOTES.md (to animator)
```
Shot S5, 7.4–12.6 s, character: painter
Line under it: "And you? You're the one painting it."
Intent: proud of the job, unaware of danger → turns to the viewer on "you", small proud beat
Key poses: (1) walking in, line of action leaning forward; (2) stop, weight settles on the back foot; (3) turns to the camera, chest open, brush raised a little
Contacts: both feet planted from 8.6 s; brush hand holds the brush
Eyes: on the railing while walking → to the lens on "you"
```
