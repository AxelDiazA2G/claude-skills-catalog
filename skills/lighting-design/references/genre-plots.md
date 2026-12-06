# Genre lighting plots

These are plan-view diagrams (bird's-eye) with numbers. Legend:

```
S = subject        C1/C2/C3 = cameras (arrow = lens direction)
K = key            F = fill        B = back/hair     KK = kicker   R = rim
NF = negative fill (black floppy/solid)              BG = background light
P = practical      W = window      BL = book light   T = top light
```

Angles are measured from the camera-to-subject axis. Heights are relative to the subject's eyes. Ratios are (key+fill):fill, as in SKILL.md section 2.1.

---

## 1. News desk, two anchors, three cameras

**Constraints.** C1 is a centre wide/two-shot. C2 and C3 are singles from the sides, and each anchor turns between the centre camera and their single. Every camera must cut without changes in face shape. Wide shots can push keys back 6-10 m; past about 6 m soft sources can't deliver the level, so use profile spots with frost (NewscastStudio). Modern targets are 45-80 fc (≈ 500-860 lux) on talent, a ratio of 1.5:1-2:1, and TLCI ≥ 90.

```
                         BG wall / LED video wall (−1 stop vs faces, flagged from keys)
        ┌────────────────────────────────────────────────────────────────┐
        │   BG1 (wash)                BG2 (accent/gradient)        BG3     │
        └────────────────────────────────────────────────────────────────┘
                 B_A (60° high)                    B_B (60° high)
                    ↓                                 ↓
               [Anchor A]  ←— 1.2–1.5 m —→       [Anchor B]
             ═════════════════ DESK (matte, mid-grey/wood) ═════════════
                    ↑   ↖                       ↗   ↑
                    │      ↖ K_A(x)        K_B(x)↗  │      x = cross-keys
                    │        ↖               ↗      │
              K_A(own)          F (broad soft)        K_B(own)
                 C3 ↗               C1 ↑ (wide/2-shot)          ↖ C2
        (single on B)                                 (single on A)
```

**Plot**

| Unit | What | Where | Level |
|---|---|---|---|
| K_A | soft LED panel (e.g. 1x2 ft with grid) or Fresnel with ¼ grid cloth | between C1 and C2 (the cameras that see Anchor A), 15-25° off A's C1 axis, 30-40° high, 3-5 m | reference = 100% (≈ 600-800 lux) |
| K_B | same | between C1 and C3 for Anchor B | 100% |
| Cross-keys (optional) | A keyed from right of centre and B from left | gives each single the short-side feel without breaking C1 | 70-100% |
| F | large soft front fill (soft-box row or bounce) on the C1 axis, at lens height to +15° | covers both | 50% (gives 2:1) |
| B_A / B_B | Fresnel backlight, 180° behind, 45-60° (up to 70°) elevation | flagged so it doesn't flare C1 | 75-150% of key depending on hair |
| Desk | shallow downlights, or rely on spill; matte finish | desk front ≈ −1 stop | |
| BG | separate battens / pixel tape / LED wall content | −0.5 to −1.5 stops | colour by brand |

**Rules specific to news**

- Each anchor's key sits *between* the cameras that shoot that anchor, so the nose shadow falls toward the far camera on every angle. Check A on C1 and C2, and B on C1 and C3.
- Desk reflectance should be ≤ 50% and matte, otherwise it bounces under-light into chins (a "monster" look) and clips on camera.
- LED wall behind the anchors: drive the content so that the wall's brightest areas sit around face level or below. Flag the keys off the wall. Keep anchors ≥ 1.5-2 m in front of the wall so they don't pick up its colour and to avoid moiré.
- Standing presenter or weather (chroma): the walking zone needs an even key across it (±⅓ stop), which favours more distant, bigger sources or two overlapping keys.
- Glasses: raise the key to 40-50° or shift it wider.
- Glass-walled studios (for example BBC *Morning Live*): daylight is part of the ambient, so run keys at daylight CCT and at high output. The LED Fresnels there run up to 18,000 lm to compete with sun through the glass.

---

## 2. Talk show (host desk + couch + audience)

```
           Band / BG cyc (saturated colour, −1 to −2 stops; pixel-mapped)
     ┌──────────────────────────────────────────────────────────────┐
         B1        B2          B3             B4          B5
       [Host]            [Guest1] [Guest2]  (couch)
        desk
          ↖ K_H        K_G1 ↗ ↖ K_G2      (cross-keyed from front-of-house truss, 30–40° high)
                     F (soft front wash from FOH truss)
     C-host      C-wide (centre)      C-guest      C-jib
  ════════════ stage edge ═════════════════════════════════════════
     Audience: soft wash from overhead, −1 to −2 stops vs talent, warm/neutral
```

- Host 2:1. Guests 2:1-3:1, keyed from the front-of-house truss so they work for both the host-reverse camera and the centre wide.
- Strong backlights (1-1.5x key) on everyone, because the set is busy and colourful.
- Audience reaction shots need their own soft overhead wash at −1 to −2 stops. That way they read on cutaways without competing with the talent.
- Background colour can be saturated (blue/magenta). Keep faces neutral and correct any green from the LEDs.

---

## 3. Two-camera interview (documentary / corporate), short-side key

The subject looks at the interviewer, who sits just camera-left of the A-cam lens. A-cam is about 15-30° off the eyeline axis and B-cam a further 30-45° round on the same side of the line (tighter, or a profile). The key goes on the **far side** of the eyeline (the short side), so the shadow side faces both cameras.

```
                    BG: practical lamp P (+½ CTO, dimmed), BG ≈ −1.5 to −2 stops
                    distance subject→BG 2–4 m for defocus
          KK (kicker, 130–150°, shadow side, ¼ of key)        B (hair, opt.)
                                \                          /
                                 \                        /
                                  [S]  ← looking toward interviewer (I)
                     NF (black 4x4, 0.5–1 m, camera side)   ↘
                        ║                                     K: 4x4 frame / 1.2 m octa
                        ║                                        45–60° from S's nose,
      B-cam ↗           ║        (I) interviewer                  20–35° high, 1.2–1.8 m
     (+30–45°)              A-cam ↑ (15–30° off eyeline)          ← shadow side faces cameras
```

| Unit | Spec |
|---|---|
| Key | 4x4 ft diffusion (½-full grid cloth) or a 120 cm octa; source size ≈ distance (very soft) |
| Fill | **none**. Negative fill on the camera side. Ambient bounce sets 3:1-4:1 |
| Kicker | 130-150°, shadow side, small soft (gridded), at about ¼-½ of key |
| Eye light | small on-axis LED at 5-10% if the eyes go dead |
| BG | practicals and a cookie slash on the wall; ≥ 1.5 stops under the face |
| Colour | key at the WB (e.g. 5,600 or 4,300K), practicals ½-full CTO warm, optional cool spill from a window |

Check: on B-cam the key may become front-light. If so, move the key wider still (toward 75°) or accept B as the "flatter" angle.

**Corporate variant:** 2:1-3:1, white bounce in place of negative fill, brighter background (−1 stop) and brand colour on the back wall.

---

## 4. Drama dialogue scene (day interior, window-motivated)

Two actors sit at a table, with a window on camera-left of the master. Coverage: master, OTS A, OTS B, singles.

```
         W (window: 18K HMI or 1,200 W LED through 12x12 full grid, outside, 5,600K)
         ║║║║║║║║║║║║║║║║   ← ND 0.6 on glass if the exterior is in shot
              ↘        ↘
          [Actor A]  table  [Actor B]
              ↖                  ↗
        BL (book light: 1,200 W into 8x8 ultrabounce → through 8x8 ½ grid)  for close-ups
                                   NF on the room side (solid 8x8) for B's single
   Master C ↑ (from the room side, looking toward the window = shooting into the shadow side)
```

- Shoot **toward the window** wherever possible. Faces are then short-side lit by the window, and the master looks naturally contrasty (4:1-6:1).
- For each single, keep the window direction. If needed, cheat a book light or 4x4 on the window side and add negative fill on the room side.
- Keep the window level constant across the day. Real daylight changes, so the 18K/large LED outside *is* the window.
- Practicals on the set (lamps) read +1 to +2 stops on the shades but don't key the faces.
- **Book light:** a lamp fires into a bounce (ultrabounce or muslin), and the bounce is then shot through a diffusion frame. It's very soft and directional with almost no hot spot. It loses about 2-3 stops versus the direct lamp. Common sizes are 4x4 to 12x12.

---

## 5. Noir / thriller (night interior)

```
      Venetian blinds / cookie ─── hard source (Fresnel 2K/5K or LED Fresnel, spotted)
                       ║ ║ ║ ║     from outside, 60–70° side, 30–50° high → slatted pattern
                         ↘
                      [S]  ← hard key; NO fill (8:1–16:1)
      R (rim, 160°, hard, cool ½ CTB) ↗            P (desk lamp, warm, in frame)
      haze (light smoke) to make beams visible
      C ↑ (low angle 10–20° below the eyes optional)
```

- One hard key with no fill, or fill only from ambient bounce. The ratio is 8:1-16:1+.
- Use pattern (cookie, blinds) to break the light up. Top light or high side light hides the eyes (Willis-style) when menace is wanted.
- Add a separating rim on hair and shoulders so the silhouette reads against a black background.
- Haze gives the light volume. Keep blacks clean in the grade (see color-grade). Shadows hold no detail by design.
- Black-and-white noir: separation depends entirely on brightness, so build tonal differences of 1-2 stops between face, wardrobe and background.

---

## 6. Documentary / run-and-gun

- **One-light philosophy:** one large soft source (LED + 120 cm dome) high and wide, plus a black floppy/negative fill. Then use what the location already has.
- **Available light:** put the subject 45-90° to the window, add negative fill on the room side, and turn off overheads (top-light green cast). Add a practical in the background.
- **Vérité:** don't light the people, light the room. Bounce off the ceiling (a 1,200 W LED into a white ceiling gives an even ambient level), swap practical bulbs to high-CRI ones of the right CCT, and keep fixtures out of the 360° shooting area. Deakins describes his approach as still basically what he learned shooting documentaries.
- Ratios 3:1-4:1. Accept mixed colour if it's motivated, but correct green-spiking fluorescents with minus green or by changing tubes.

---

## 7. Day interior: window as key (general recipe)

1. Meter outside and inside. Natural exteriors sit 2-4 stops over the interior key.
2. Keep the window: ND 0.6-0.9 on the glass, or **push** the inside level with a large source matched to the window direction.
3. Put the subject 45-90° to the window and shoot into the shadow side.
4. Lift the room with bounce at very low level (top light off).
5. Replace the "sun" with a hard source through the window (an 18K HMI on a condor or a large LED Fresnel) when a sun slash is wanted. Keep its angle consistent with the time of day.

---

## 8. Night exterior

- **Moon:** a high, hard source (an HMI or a large LED Fresnel in a condor 15-40 m up) as a backlight. CCT 4,000-4,300K white balance with tungsten practicals, or ½ CTB on the moon. Keep the ratio high (8:1+).
- **Wet down** the street so practicals and the moon reflect. Most of the "light" in a night city shot is reflections.
- **Practicals:** streetlights (sodium ~2,000K with a green spike, LED streetlights ~4,000K, mercury blue-green), car headlights, shop windows. Use them as motivation for edge and fill.
- **Faces:** a small soft source motivated by the nearest practical, at 1-2 stops under day-interior levels. Keep detail in the eyes.
- **Background in pools:** dark areas between pools of light give depth. Avoid a uniform wash.
- Expose so the darkest important detail sits around 5-15% on the waveform. Night is a low key, not underexposure noise.

---

## 9. Commercial / product tabletop

From *Light: Science and Magic* (Hunter, Biver, Fuqua): light the **family of angles**. A reflective surface shows only the sources placed at angles that reflect into the lens.

```
             T (overhead 4x6 soft box, 1–1.5 m above, feathered to a gradient)
     Strip L (1x4, 130–160°)          Strip R (1x4, 130–160°)  ← edge definition on glass/bottles
                         [PRODUCT]
         white card (front fill)       black card (to add a defining dark edge)
                         C ↑ (macro/table-top, often 50–100 mm)
          BG: sweep with a gradient (back light on the sweep, falling off upward)
```

- **Glass, liquids:** bright-field (a backlit white panel behind, with black cards defining the edges) or dark-field (black background, strip lights behind/side, giving bright edges).
- **Metal/chrome:** large, graded soft sources reflected in the surfaces. Black flags make the "lines" that describe the form.
- **Matte objects:** a direction-and-shape key (soft, 45° top-side) plus a fill card. Ratio 2:1-4:1.
- **Food:** back/side light at 120-160° for texture and steam, with white cards in front.
- Use high-CRI/TLCI sources (≥ 95) because brand colours must match.
