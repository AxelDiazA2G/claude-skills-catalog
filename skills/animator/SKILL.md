---
name: animator
description: >
  Animate rigged 2D characters and creatures made in code (SVG parts with joint transforms in
  fframes, HyperFrames/HTML, canvas) so they act instead of wiggle: acting choices from the
  voice-over, pose thumbnails, stepped blocking, breakdowns, spline and polish passes; takes,
  startles, reaches, looks, gestures on stressed syllables, walks with planted IK feet, overlap and
  follow-through, moving holds and layered idles; lip sync from the audio (Rhubarb mouth cues,
  2-frame lead) and blinks; plus automated QC for foot slide, twinning, flapping mouths and dead
  holds. Use this whenever a code-drawn character, mascot, presenter or animal needs to move,
  talk, react or idle, or when someone says the animation looks stiff, floaty, robotic, puppet-like,
  wiggly or lifeless, even if they don't say "animator". Takes the motion-designer's
  ACTING-NOTES and the asset-creator's rig.
---

# Animator: make the puppet act

A code rig makes it easy to rotate every joint a little on every frame. That is exactly what reads as
"wiggling":

- everything moves at once;
- nothing holds;
- feet slide;
- the mouth flaps;
- the eyes never lead.

The studios that look best (Giant Ant, Buck, Kurzgesagt) treat the rig as the start. They key every
acting move by hand, swap drawings for hands, mouths and eyes, and add smears and cel moments where a
rig can't follow. This skill gives the order of work and the numbers. The full research with sources
is in `references/animation-research.md`; read the section for the action you're animating.

## Where this sits in the crew

- **Input:**
  - the motion-designer's `ACTING-NOTES.md` (per beat: line, intent sentence, key poses, contacts, eye
    direction) and the shot timing;
  - the asset-creator's rig (parts, pivots, angle limits, swap sets: `RIG.json`, schema below);
  - the voice files.
- **Output:**
  - per-shot animation data (keys, swaps, cues);
  - a pose contact sheet;
  - a stepped blocking render;
  - the final render;
  - a QC report.
- **Not here:** redesigning the character (send a note to the asset-creator) or changing shot lengths
  (send a note to the motion-designer).
- **Refuse to animate** a character whose design hasn't passed `character-designer`
  (SELF-AUDIT.md with zero FAILs). Animating a stock design only makes the stock look move.

## The passes (do them in order; each has a check)

| Pass | What you make | Director's check |
|---|---|---|
| 1. **Acting choices** | Listen 10+ times. Write the subtext per phrase. Mark 1–3 accents per sentence (stressed vowels) in a cue sheet. One main idea per phrase means one key pose per phrase. | Every pose has a reason in the intent sentence ("acting is doing… a character plays an action until something makes him play a different one", Hooks) |
| 2. **Thumbnails** | 4–8 candidate key poses rendered as stills on one contact sheet | Each pose says one idea, reads as a black silhouette, has a C/S/I line of action, and has contrapposto |
| 3. **Stepped blocking** | Keys only, **held (no interpolation)**, at the planned times. Render it. | Beats land on accents; holds ≥ 6 frames; staging reads to camera; poses pushed; no twinning. Spline blocking "dilutes timing by 50%", so judge stepped. |
| 4. **Breakdowns** | In-betweens that define arcs, overlap and anticipation direction | Arcs, not straight lines; joints break in succession; anticipation goes the opposite way |
| 5. **Spline** | Interpolation with named spacing (below) | No floaty eases, no drift between holds, no pops, no foot slide |
| 6. **Polish** | Lip sync, blinks, eye darts, moving holds, secondary motion on cap, hair, cloth and props, jaw | QC script passes; nothing dead, nothing flapping |

Body first, face later (Hooks). Williams' layering order is hips → legs → arms → head, and "drapery
always comes last."

## Timing (24 fps; ×1.25 for 30 fps)

**Frame rates:**

- Pick one style per film.
- **Mograph-smooth:** on ones.
- **TV-cartoon:** character channels on twos (`f = floor(f/2)*2`). Switch to ones for takes, smears
  and fast moves.
- The **camera and slow drifts always stay on ones**, or they strobe.
- Never mix rates by accident.

**Common actions:**

| Action | Frames |
|---|---|
| Hold (shortest that registers) | **6** |
| Take | anticipation 4 (ease-in about 90%) → accent 7 (linear) → settle 7 (ease-in about 70%) → hold |
| Warner take | anticipation 6 → pop to the accent in 1 → settle 7 |
| Double take | anticipation 4; two head poses 3 apart; accent at 9; settle 7 |
| Blink | close 2, closed 1, open 3 (= 6). Fast 5, long 8–9. Snap blinks have no in-betweens. |
| Eye dart | 1–2 frames, then ease. At most 2–3 per change. |
| Look / head turn | about 8 frames. Eyes lead by about 1 frame; the head follows 3–5 later. Blink on turns over about 20°. |
| Gesture | Preparation starts 4–6 frames before the stressed syllable; the stroke **lands on** the accent; post-stroke hold 8–20; retract to a *new* rest pose |
| Reach | anticipation 3–6, reach 6–10 (wrist drags), overshoot and settle 4–6 |
| Recoil | peak at 3–5, hold 4–8, ease back 8–12 |
| Moving hold | drift ≤ 1–2% of height or ≤ 2–3° over 12–48 frames, continuing the last momentum, always smaller than the moves around it |

**Spacing:** use named charts instead of a generic bezier, so stepped or twos sampling lands on the
intended drawings.

- `halves`: one in-between in the middle.
- `thirds`: even pace.
- `favor_in(n)` / `favor_out(n)`: cushions toward one key.
- `odd_rule`: increments in 1:3:5:7 for a believable slow-in or slow-out.

**Squash and stretch:**

- keep area constant (within about 10%);
- scale about the contact point (feet), not the centre;
- torso 3–8% in dialogue, 10–20% on takes and landings;
- 25%+ only on a 1–2 frame accent.

**Smears:** when a part moves more than about ¼ of its own length in one frame, draw 2–4 multiples at
60/35/15% opacity along the path, or stretch the part along its velocity. Only on 1–2 frames, never
across holds.

## Posing

- **Line of action first** (C, S or I). Hang the masses on it.
- **No twinning:**
  - paired limbs differ by ≥ 8–15° and are offset by 2–4 frames;
  - tilt the head or body ("a tilt automatically breaks symmetric poses");
  - timing twins too, so don't swing both arms together.
- **Contrapposto:** weight on one leg; that hip rises and the shoulder above it drops (hip line 4–8°,
  shoulder line 3–6°, opposite ways).
- **Stage for the lens.** Cheat poses to read from this camera. Keep gesturing hands off the torso and
  face silhouette.
- **Push the pose** 20–40% past reference for cartoony designs and 10–15% for realistic ones, applied
  to the deltas. "Push the pose, but honour the anatomy" (Lango).
- **Balance:** compute a centre-of-gravity proxy (weighted part centroids) every frame. On held,
  non-falling poses it must sit over the base between the feet. Arms out shift it.

## Rig behaviour (what makes it not look like a puppet)

- **Feet are world-space IK targets.**
  - Animate the hips; solve two-bone legs.
  - Lock feet on contact and unlock just before lift-off, keying the chain on the lock and pre-unlock
    frames so nothing pops.
  - Assert planted feet move < 0.5 px.
- **Successive breaking of joints:**
  - each child follows its parent's angle delayed 1–3 frames;
  - overshoot 10–25% of the parent's last change;
  - settle over 6–12 frames;
  - the chain is shoulder → elbow → wrist → fingers, and spine → head.
  - Damped springs are fine for **secondary** parts only: cap, hair, cloth, straps, antennae, a dangling
    pail (ζ ≈ 0.4–0.6). **Never** put spring automation on the acting joints (hips, chest, head, arms);
    key those.
- **Drawing substitution, not deformation, for hands, mouths, eyes and head views.**
  - Swap views during fast motion, a blink or a smear, and "perform into the turn": eyes lead, then a
    1–2 frame dip on the head as the view changes.
  - Never swap during a hold.
- **Clamp joint angles** to `RIG.json` limits (for example, the knee can't bend backward).
- **The jaw moves with dialogue.** Many animators forget it, and the face looks static.
- **Depth order holds in motion** (the anatomy craft rule, in the shot's own camera). A moving part is
  drawn in the slot where it physically sits: an arm crossing in front of the body switches layers on
  the frame it passes, and a part that wraps another is split into back and front halves. Parts never
  sink into each other at any frame. Check 4× crops of joints at the extremes of every move.

## Lip sync

1. **Get the cues.**
   - Rhubarb Lip Sync (offline, MIT):
     `rhubarb -f json -d line.txt line.wav -o line.json` gives `mouthCues [{start,end,value}]` in shapes
     A–F plus G, H, X.
   - Passing the dialogue text with `-d` improves recognition.
   - If Rhubarb isn't installed, ask before downloading it. As a fallback, time shapes by hand from the
     loudness envelope and word timings.
2. **Clean them** with `scripts/rhubarb_post.py line.json --fps 30 --offset <line start s>`. It:
   - shifts cues 2 frames early;
   - merges any cue under 2 frames into its neighbour, keeping closed MBP shapes;
   - forces every M/B/P to a full close for ≥ 2 frames;
   - eases long open vowels toward closed;
   - returns to rest within 4–6 frames of a phrase end.
3. **Map shapes to the mouth bank:** A=MBP, B=etc, C=E, D=AI, E=O, F=U, G=FV, H=L, X=rest. Select the
   emotion variant (neutral, smile or frown) from the beat. Open the jaw with vowel openness.
4. **Rules:**
   - never put a drawing after its sound;
   - closed and puckered shapes go on the sound or 1 frame before;
   - strong accents lead by 6–8 frames;
   - the head and body lead the dialogue by 4–6 frames;
   - don't flap: drop weak sounds and limit mouth-width changes in fast speech.

## Reacting to an event (the ground lurches, a bang, a fall)

Follow the measured startle order (a descending wave):

| Frames | What happens |
|---|---|
| 1–2 | Blink or squint; brows up |
| 2–3 | Head ducks forward and down 3–6° |
| By 3–4 | Shoulders hunch |
| 3–5 | Arms flex in; hips drop, knees bend, base widens (feet stay planted) |
| 6–8 | Eyes dart to the danger (head follows 3–5 frames later); fear take with wide eyes |
| 8–20 | Arm on the tipping side goes out and up; the other lags 2–4 frames and never mirrors; torso counter-leans; maybe a step to widen the base |
| 12–24 | Eyes find a support **before** the hand moves; hand reaches, opens, then grips with a 2–3 frame squash |
| 20–40 | Settle in decaying wobbles (each about 60% of the last, period stretching) |
| After that | A guarded moving hold: knees bent, fast breathing (about 2 s cycle), eye darts every 12–30 frames |

Surprise (non-threatening) keeps the blink and take, but the accent opens up and out instead of
flexing in.

## Idles under narration

A living idle is layered, **non-repeating** additive channels with prime-ish periods. Never one loop.

1. **Breath:**
   - a 3.7 s cycle (±10% jitter), about 2 s when afraid;
   - chest scale Y +1.5%;
   - shoulders up about 0.5–1 px per 100 px of height;
   - arms lag the chest by 3 frames;
   - inhale about 40%, exhale about 60%.
2. **Weight shift:** every 6–11 s (random), hips 1–2% of height toward the support leg over 18–30
   frames, with contrapposto re-tilting and the head lagging 4–6.
3. **Blinks:** every 2–6 s, irregular (±50%), plus one at every thought or gaze change. About 1 in 6 is
   a double blink.
4. **Eye darts:** every 1.5–4 s while thinking, 1–2 frames each, returning to the lens or subject on
   narration accents.
5. **Head micro-drift:** ≤ 2° over 2–5 s, eased.
6. **Gesture beats:** only on stressed words that matter, at most about 1 per sentence.
7. **Stillness budget:** when a key fact lands or on-screen text appears, damp all idle channels to
   30–50% and suppress gestures, so the viewer reads. "If everything is always moving, nothing feels
   important."

## RIG.json (shared with asset-creator)

A Spine-style schema, kept small:

```json
{
  "bones": [{"name": "pelvis", "parent": null, "pivot": [0, -232], "limits": [-25, 25]},
            {"name": "thigh_l", "parent": "pelvis", "pivot": [-26, -232], "length": 116, "limits": [-70, 110]}],
  "ik": [{"name": "leg_l", "bones": ["thigh_l", "shin_l"], "target": "foot_l", "bend": -1}],
  "slots": [{"name": "hand_r", "bone": "wrist_r", "swaps": ["relaxed", "grip", "point", "open", "palm_up"]},
            {"name": "mouth", "bone": "head", "swaps": ["A", "B", "C", "D", "E", "F", "G", "H", "X"], "variants": ["neutral", "smile", "frown"]},
            {"name": "head_view", "bone": "neck", "swaps": ["front", "q_left", "q_right"]}],
  "draw_order": ["arm_far", "leg_far", "torso", "leg_near", "head", "arm_near", "prop"],
  "secondary": [{"bone": "cap_brim", "spring": {"zeta": 0.5, "freq": 3.0}}]
}
```

Per-shot animation is keys on bones (`time`, `angle`, `curve`), swaps on slots (`time`, `drawing`),
and IK targets in world space. The renderer evaluates keys → IK → secondary springs → idle layers,
in that order, every frame.

## QC (automate; fail the render when any of these hold)

Dump a per-frame pose log from the renderer: frame, bone angles, foot world positions, centre of
gravity, slot drawings, mouth cue, blink state. Then run `scripts/anim_qc.py pose_log.jsonl --fps 30`.

- [ ] Planted foot slides > 0.5 px.
- [ ] Joint beyond its limit.
- [ ] Hold under 6 frames between accents.
- [ ] Twinning: paired limbs within 5° and 1 frame for over 12 frames.
- [ ] A mouth shape under 2 frames, or a mouth cue after its audio onset.
- [ ] No blink in 8 s on a visible face.
- [ ] Centre of gravity outside the base on a held, non-falling pose.
- [ ] Squash area drift over 10%.
- [ ] All acting joints moving on the same frames for more than 1 s (the "everything at once" tell).

Then watch it. The preview is the final check, at real speed and with sound.

## Related skills

- `motion-designer` (sends `ACTING-NOTES` and timing)
- `asset-creator` (supplies the rig and swap banks)
- `character-animation` (3D, mocap and Unreal body mechanics; its idle and gesture numbers agree with
  these)
- `on-camera-performance` (presenter eyes, blinks and lip-sync tolerance)
- `fframes-video` and `hyperframes` (renderers)

## Viewer reads and contact (added 2026-10-22, from ClaudeAnimationBase ANIMATION_GUIDE §4/§7 and lemo-opuscar DIRECTOR §9)

- **Model the viewer.** For every shot, list its "reads" (what the viewer must notice) in order, one at a
  time, and count the frames each one gets. A read under 8 frames (0.27 s at 30 fps) is lost; two reads in
  the same frames compete.
- **Props live in hand space.** A prop (brush, pail, bar) is drawn in the hand's local frame so it follows
  the hand. Check contact with a crop that follows the world point.
- **Arms:** rotate the shoulder out to the side before raising the arm forward; no outline where the arm
  overlaps the torso; props sit between the palms; blend poses with keyframes, never switch them with an
  `if`.
- **Step-strip check:** look at key actions in 0.2 s frame strips, not single frames.
