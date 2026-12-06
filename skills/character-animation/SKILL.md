---
name: character-animation
description: "Makes CG humans move like real people, using documented methods from feature animation (Pixar, Disney), AAA games (Naughty Dog, Ubisoft, CD Projekt RED, The Coalition, Epic) and VFX/mocap studios (ILM, Weta). Body mechanics with frame counts at 24/30 fps (weight, balance, centre of mass, anticipation, overlap, arcs, timing/spacing, walks, runs, sit/stand), acting (thought process, eye darts, moving holds), idle design (breathing, weight shifts every 3-8 s, sway, no twinning or visible loops), conversational gestures (beat/iconic/metaphoric/deictic, prep-stroke-hold-retraction timed to stress, rest positions, hand and finger posing, clavicle involvement), seated vs standing presenters, the mocap pipeline (capture, solve, filtering, foot-plant locking, re-timing, additive layers, blends 0.15-0.5 s, motion matching, inertialization), Unreal layering (layered Control Rig, Sequencer anim layers, slots, additives, blend spaces, pose warping), and a numeric QC checklist (foot slide, hyper-extension, pops, floatiness, penetration) plus the body uncanny valley. Use when animating, cleaning up or reviewing body motion of a digital human, MetaHuman or game character, or when motion looks floaty, stiff, robotic, jittery, looped or 'AI'. Pairs with rigging-retargeting, on-camera-performance, camera-operation, ue-animation-system, ue-sequencer-cinematics."
user-invocable: true
metadata:
  tags: [character-animation, body-mechanics, acting, idle, gesture, mocap, cleanup, motion-matching, control-rig, sequencer, unreal, metahuman, qc, uncanny-valley]
  version: 1.0.0
  updated: 2026-10-11
---

# Character animation

A body reads as alive when every motion has a **cause** (a thought, a force, a loss of
balance) and an **effect** that travels through the body with delay and settles with weight.
Dead animation fails one of three ways: no cause (random noise, procedural wiggle), no
travel (everything moves at once, no overlap), or no weight (floaty spacing, sliding feet).
This skill gives the professional method in order, with numbers, then a QC gate.

**Evidence labels**
- `[R]` measured research or a standard (biomechanics, gesture studies) - see `references/sources.md`
- `[S]` documented studio / vendor practice (GDC/SIGGRAPH talks, Epic docs, animation texts)
- `[H]` working heuristic from production practice. Calibrate against reference video of a
  real person doing the same action before using it as a hard gate.

**Frame maths**: 24 fps -> 1 frame = 41.7 ms. 30 fps -> 33.3 ms. 60 fps -> 16.7 ms.
Every frame count below is given at 24 fps unless stated; multiply by 1.25 for 30 fps.

## Procedure (do these in order)

1. **Define the shot / state.** Who, what they want, what changes (the "beat"), camera size
   (a close-up hides the feet; a wide shows every foot slide). Write one sentence of intent
   per beat. No intent = no animation yet.
2. **Get reference.** Film yourself or an actor doing it (Pixar, Disney and Naughty Dog
   animators all shoot reference). Count frames on key events: contacts, passing positions,
   gesture apexes, blinks. Reference is data, not a trace target - exaggerate 10-20 % for
   clarity on keyframed work `[S]`.
3. **Choose the source per body part** (table below): mocap body, keyed hands/fingers,
   procedural breathing/look-at, solved face. Mixed sources are normal; mixing *levels of
   realism* is not.
4. **Block poses** (keyed) or **select and trim takes** (mocap). Golden poses first: contact,
   extreme, breakdown. Silhouette must read with the body in solid black.
5. **Weight pass**: centre of mass over the base of support, pelvis height, foot contacts
   locked. Fix all sliding before anything else - nothing downstream survives a sliding foot.
6. **Timing and spacing pass**: frame counts, eases, holds. Use the timing tables.
7. **Overlap pass**: offset chains from root outwards (pelvis -> spine -> chest -> clavicle
   -> arm -> hand -> fingers; head lags chest). Arcs on every extremity.
8. **Life pass**: idles, breath, eye darts, weight shifts, finger micro-motion, asymmetry.
9. **Engine pass** (Unreal): layering, blends, warping, foot IK. See
   `references/unreal-layering.md`.
10. **QC** with the checklist at the end and `references/qc-checklist.md`. Fix in order:
    contacts -> penetration/hyper-extension -> pops -> timing -> overlap -> life.

## Source selection: keyed vs mocap vs procedural

| Need | Best source | Why | Watch for |
|---|---|---|---|
| Realistic human body, dialogue, locomotion | Optical mocap (Vicon, OptiTrack) 120 Hz; inertial (Xsens/Movella, Rokoko) for on-location | Real weight and micro-detail for free `[S]` | Jitter, foot skate, drift (inertial), marker swaps |
| Hands and fingers | Gloves (Manus, StretchSense) or **keyed** | Optical finger data is noisy; many AAA teams key or pose-library fingers `[S]` | Claw hands, all fingers curling in sync |
| Stylised / exaggerated / non-human | Keyframe | Mocap can't exceed physics | Floatiness from slow eases |
| Interactive locomotion (games) | Motion matching on a mocap "dance card" | Responsiveness + mocap fidelity `[S]` (Ubisoft, Naughty Dog) | Database coverage gaps, pose pops |
| Breath, look-at, foot IK, sway | Procedural / additive | Infinite variation, cheap | Sine-wave regularity reads robotic |
| Face | Solved capture (MetaHuman Animator) | See on-camera-performance | Body/face realism mismatch |
| Hero cinematic | Mocap + keyed polish on layers | Naughty Dog / Weta / ILM pattern `[S]` | Polish destroying the actor's timing |

Rule: **mocap gives truth, keyframe gives clarity, procedural gives variation.** Ship the
mocap, key the intent, proceduralise only what must never repeat.

## Body mechanics: core numbers

| Principle | Rule | Numbers |
|---|---|---|
| Balance | COM projects inside the base of support when still; outside only while falling/stepping | Standing: COM ~55-57 % of height above floor `[R]`; on one foot the pelvis shifts 3-6 cm laterally over the stance foot before the other lifts `[H]` |
| Weight | Heavy = longer slow-in at the landing, shorter airtime, deeper compression | Pelvis compression on a step-down 2-6 cm; settle 4-8 frames `[H]` |
| Anticipation | Opposite move before the action, proportional to the action | Small gesture 2-4 fr; reach 4-6 fr; jump/throw 6-12 fr `[H]` |
| Overlap | Each joint down a chain lags its parent | 1-2 fr per joint at 24 fps (pelvis -> chest 1-2, chest -> head 2-3, shoulder -> wrist 2-4, wrist -> fingertips 1-3) `[H]` |
| Follow-through | Extremities overshoot then settle | Overshoot 5-15 % of the move; settle 6-12 fr `[H]` |
| Arcs | Wrists, head, toes trace arcs; straight lines only for mechanical or forced moves | Check with motion trails; a kink in the trail = a pop |
| Slow in / out | Spacing tightens near extremes | Natural gesture: ~1/3 of frames in the first and last 20 % of travel `[H]` |
| Moving hold | Never freeze a body | Hold drift 1-3 % of the previous move's amplitude, or breathing continues `[H]` |
| Contrapposto | Standing weight on one leg: pelvis tilts down on the free side, shoulders counter-tilt | Pelvis tilt 3-8 deg, shoulder line counter 2-5 deg `[H]` |
| Asymmetry | Never mirror left/right in time or pose | Offset 2-6 fr and 5-15 % amplitude between sides `[H]` |

Details, spacing charts and run/jump/lift numbers: `references/body-mechanics.md`.

## Walks, turns and transitions

| Action | Timing at 24 fps | Key facts |
|---|---|---|
| Normal walk | 12 fr per step (on 12s), 24 fr per stride `[S]` Williams | Real cadence 100-120 steps/min = 0.5-0.6 s/step `[R]` |
| Brisk / slow walk | 8 fr / 16 fr per step `[S]` | Stroll 16-20, sneak up to 24 |
| Run | 4-6 fr per step (on 4s/6s) `[S]` | Flight phase replaces double support |
| Pelvis bob, walk | Lowest at contact/down, highest at passing | ~4-5 cm total vertical range for an adult `[R]` (Saunders; gait lit.) |
| Stance / swing | 60-62 % / 38-40 % of the gait cycle `[R]` | Double support ~10 % each side |
| Arm swing | Opposite to legs, peaks ~1-2 fr after leg extreme | Shoulder rotation counter to pelvis |
| Turn on the spot | Eyes -> head -> chest -> pelvis -> feet | Eyes lead head by 2-4 fr, head leads chest 2-4 fr `[H]`; 90 deg turn: 2 steps, 18-30 fr |
| Start / stop | Lean into start; overshoot and settle on stop | Stop settle 6-12 fr, one small compensating step common |
| Sit down | Look/feel for seat, hips back, weight transfer, controlled descent, settle | 1.2-2.0 s total; last 20 % slowest; torso leans forward 20-35 deg `[H]` |
| Stand up | Feet back, lean forward ("nose over toes"), push, extend | 1.0-1.6 s; peak forward lean just before seat-off `[R]` sit-to-stand studies |

## Acting: the thought process

Performance comes from **thought -> eyes -> head -> body -> hands -> words** `[S]`
(Hooks, *Acting for Animators*; Pixar/Disney practice). Make the audience see the thought.

| Element | Rule | Numbers |
|---|---|---|
| Thought change | Eyes move first, often with a blink | Saccade 20-80 ms = 1-2 fr `[R]`; blink 100-400 ms; blink on big head turns |
| Eye darts | Small saccades between face features of the listener / points in space while thinking | 2-4 darts per thought, 1-3 deg each, 0.2-0.8 s fixations `[R→H]` |
| Head-eye coupling | Eyes lead, head follows | Gaze shifts > 15-20 deg recruit the head `[R]`; head arrives 50-150 ms after the eyes |
| Anticipation of a line | The breath and body shift before the word | Inhale + small torso rise 6-12 fr before the phrase `[H]` |
| Listening | Active stillness: micro-nods, blinks, breath, eye darts | No frame of total stillness |
| Moving hold | Hold the idea, not the pose | 8-24 fr hold with drift; longer holds need breath + eyes |
| Subtext | Body contradicts words when the character hides something | e.g. smile + closed posture |
| Status | High status: fewer, slower, larger moves; low status: more fidgets, smaller space | Gesture rate halves at high status `[H]` |

Face, blink rates, gaze while speaking and lip-sync thresholds live in the
**on-camera-performance** skill; do not duplicate them here.

## Idle design (standing / seated)

A living idle is a **stack of independent cycles with incommensurate periods**, never one
looping clip `[S]` (game practice; Cooper, *Game Anim*).

| Layer | Period / amplitude | Notes |
|---|---|---|
| Breathing | 12-20 breaths/min at rest (3-5 s period) `[R]`; chest/clavicle rise 0.5-1.5 cm | Inhale ~40 %, exhale ~60 % of cycle; vary period ±15 % |
| Postural sway | 0.1-1 Hz, 2-10 mm RMS at head `[R→H]` | Never zero; seated sway is smaller (1-4 mm) |
| Weight shift (standing) | Every 3-8 s in an animated idle (real people 4-15 s) `[H]`/`[R]` | Pelvis lateral 2-5 cm, 18-36 fr transition, settle |
| Micro-gesture / fidget | Every 6-20 s | Adjust cuff, touch face, finger tap, shift grip - from a pool of 6-12 |
| Head / eyes | Look-around every 2-6 s when not engaged | Saccade + small head follow |
| Fingers | Never fully straight or fully curled; slow 2-6 s drift | Cascade: index least curled -> pinky most |

Rules: loop length >= 20-30 s or build from 3+ layers with prime-ish periods (e.g. 3.7 s
breath, 7.3 s shift, 13 s fidget) so the combined pattern doesn't repeat for minutes. No
twinning (left/right symmetric pose). Randomise fidget order without immediate repeats.
More: `references/acting-idles-gestures.md`.

## Conversational gestures

Gesture types (McNeill 1992) `[R]`:

| Type | What | Example | Typical hand shape |
|---|---|---|---|
| Beat | Small rhythmic flick on stressed words | "this is *really* important" | Relaxed open or loose precision grip |
| Deictic | Points to a real or abstract location | "over *there*", "*you*" | Index point; open palm for polite pointing |
| Iconic | Depicts concrete shape/action | "a *big* box" | Shape-matching |
| Metaphoric | Depicts an abstract idea as an object | "on the *other* hand", "a *whole* system" | Palm-up offer, cupping, chopping |
| Emblem | Conventional sign | thumbs up, OK | Culture-specific - check market |

**Gesture phrase** (Kendon) `[R]`: rest -> preparation -> (pre-stroke hold) -> **stroke** ->
(post-stroke hold) -> retraction -> rest. Several strokes can chain without retracting.

| Phase | Duration at conversational pace | 24 fps |
|---|---|---|
| Preparation | 0.2-0.5 s | 5-12 fr |
| Stroke | 0.1-0.4 s; apex on the stressed syllable (within about -80/+50 ms) `[R]` | 3-10 fr |
| Post-stroke hold | 0-1.0 s (holds the meaning while the phrase continues) | 0-24 fr |
| Retraction | 0.3-0.8 s; slower than the prep; often only to a partial rest | 7-20 fr |

Placement rules:
- **Apex on the stress**, never after it; a late gesture reads as dubbed. Start the prep
  5-12 fr before the stressed vowel.
- **Gesture space**: most conversation happens in the centre/centre-periphery zone (chest to
  waist, within the shoulders) `[R]` McNeill. Bigger space = more energy/status.
- **Shoulders and clavicles participate**: clavicle lift 2-6 deg on bigger strokes, shoulder
  shrug on uncertainty; an arm moving from a frozen clavicle reads robotic `[H]`.
- **Elbows** stay off the ribs (2-8 cm gap) for open, relaxed reads; elbows tucked = closed.
- **Rest positions**: standing - hands loosely at sides, one hand holding the other wrist,
  hands loosely clasped at waist; seated - hands on thighs, on the desk, fingers loosely
  interlaced. Pick 2-3 rest poses per character and return between gesture units.
- **Budget**: presenter 6-20 gestures/min, animated host 15-40, newsreader 0-6 (see
  on-camera-performance).
- **Fingers**: spread and curl cascade (index straightest, pinky most curled, 5-15 deg
  increments); thumb never coplanar with the palm; asymmetric between hands.

## Seated vs standing presenters

| | Standing | Seated |
|---|---|---|
| Base | Weight shifts, contrapposto, foot adjustments every 10-30 s | Weight on sit bones; shifts are pelvis tilts and leaning (5-15 deg) |
| Gesture origin | Shoulder/elbow, larger space | Elbow/wrist, gestures often from the desk/thigh |
| Idle risk | Sway too regular, locked knees | "Mannequin" torso: no breath, no lean changes |
| Lean | Forward 3-8 deg = engagement | Forward lean on key points, back on reflective lines |
| Lower body | Visible: no knee lock, small foot shuffles | Usually hidden, but legs still cross/uncross on long takes |
| Contact | Feet planted, zero slide | Hips/thighs pinned to seat, forearms to desk: zero drift |

## Mocap pipeline (summary)

Capture -> solve -> cleanup -> retarget -> edit -> layer -> integrate. Detailed steps,
filter settings and contact thresholds: `references/mocap-pipeline.md`.

| Stage | Key numbers / rules |
|---|---|
| Capture | Body 120 Hz (240 Hz for fast action); ~50-60 body markers; T- or A-pose ROM at start of every take; timecode/clap to sync face and audio |
| Gap fill | Spline gaps under ~10 frames; rigid-body / pattern fill for longer; never interpolate through a contact |
| Filter | Zero-lag Butterworth, ~6-12 Hz body, higher for hands/feet impacts; over-filtering = floaty `[R]`/`[S]` |
| Foot plants | Detect contact (foot height + speed), lock with IK, blend lock 2-4 fr in/out `[R]` Kovar 2002 |
| Retime | Time-warp, don't scale keys; protect contacts and gesture apexes |
| Key reduction | Only after cleanup; check arcs still clean |
| Layering | Polish on additive layers over the mocap: never edit raw mocap keys |

## Blending and transitions

| Transition | Duration | Notes |
|---|---|---|
| Locomotion pose to pose (motion matching / inertial) | 0.15-0.3 s | `[S]` Inertialization (Bollo, GDC 2018) |
| Idle variant to idle variant | 0.3-0.6 s | Match foot positions; blend on a weight-shift moment |
| Gesture montage in/out (upper body slot) | In 0.15-0.25 s, out 0.25-0.5 s | Blend out slower than in |
| Posture change (stand -> sit) | Play an authored transition; 0.2-0.3 s blend at each end | Never cross-fade two postures |
| Hit reaction / reactive | 0.05-0.15 s | Inertialize, don't linear-blend |
| Look-at / aim offset weight | 0.3-0.8 s ease | Faster is jerky |

Play-rate or stride adjustments beyond 15-20 % look worse than a small foot slide `[S]`
(Epic, Lyra). Distance-matching play rate clamp default 0.75-1.25 `[S]`.

## Unreal layering (summary)

Build a body from layers, bottom to top `[S]`:
1. **Base**: locomotion (state machine / blend spaces / motion matching) or a mocap clip.
2. **Slots**: upper-body gesture montages via `Layered blend per bone` from `spine_01`/`spine_02`
   with mesh-space rotation blend on.
3. **Additives**: breathing, lean, flinch, look-around as additive sequences (Additive Anim
   Type: Local Space; base pose: reference/first frame of the base).
4. **Procedural**: Aim Offset / Look At / Control Rig (foot IK, spine bend, hand contact).
5. **Warping**: Orientation / Stride / Slope warping and Distance Matching for gameplay.
6. **Post**: inertialization node, then post-process ABP (MetaHuman correctives / RigLogic).

In Sequencer: **Layered Control Rig** tracks (5.4+, rig needs a Backwards Solve) to polish
mocap without baking; **Animation Layers** (5.5+, additive/override with animatable weight);
**FK Control Rig additive** for quick fixes. Exact settings: `references/unreal-layering.md`.

## Uncanny valley for bodies

The body falls into the valley through **inconsistency**, not low fidelity `[R]` (Mori 1970;
Hodgins et al. 2010; Kätsyri et al. 2015). Triggers, in rough order of how fast viewers
notice them:
1. Foot slide / floating contacts (immediate).
2. Total stillness or perfectly periodic motion (looping idle, sine breathing).
3. Realism mismatch: photoreal MetaHuman face on game-style or over-smoothed body motion,
   or solved face with keyed stiff body.
4. Over-filtered "underwater" motion, missing high-frequency detail on impacts.
5. Symmetry and twinning.
6. Interpenetration (hands into thighs/desk, arms into torso).
7. Wrong weight: same timing for heavy and light actions.
8. Hands: claw/mitten fingers, wrists bent beyond ~70 deg extension / ~80 deg flexion.

Fix rule: match the realism of every channel to the most realistic one, or lower the most
realistic one. A stylised but coherent character beats a mismatched photoreal one.

## Studio methods (who does what)

| Studio | Method worth copying `[S]` |
|---|---|
| Pixar / Disney Animation | All keyframe; animators film their own reference, thumbnail, block in stepped poses, then spline; Lasseter's 12 principles |
| Naughty Dog | Full performance capture (body+face+voice on stage); motion matching for TLOU2 locomotion, traversal, melee; heavy hand polish |
| Ubisoft (For Honor, AC) | Motion matching: unstructured mocap "dance cards" (5-10 min of free movement), pose + trajectory search, short blends |
| CD Projekt RED | Witcher 3: 1,463 systemic dialogues generated from actors, cinematic rules and voice-over accent markers; gestures timed to audio accents |
| The Coalition / Microsoft | Inertialization replaces cross-fades; foot-phase matching for transitions |
| Weta FX | Performance capture as the actor's truth; animators preserve intent and add anatomy (muscles, skin) |
| ILM | Facial/body capture solved, then animator-led polish; markerless capture for de-aging work |
| Epic | MetaHuman Animator for faces (iPhone/stereo HMC/mono/audio), Control Rig + Sequencer layering, Motion Matching in Game Animation Sample |

More detail and citations: `references/studio-methods.md`.

## QC checklist (gate before delivery)

Contacts and physics
- [ ] Planted foot moves < 0.5 cm horizontally per contact phase (< 1 cm for wide shots) `[H]`
- [ ] No foot below the floor (> 0.5 cm) and no float above it during contact
- [ ] COM over the base of support whenever the character is static
- [ ] Hands/hips that touch props or seats stay pinned (< 0.5 cm drift)
- [ ] No mesh interpenetration visible on camera (hands-thigh, arm-torso, finger-finger)

Joints
- [ ] No knee or elbow hyper-extension (> ~5 deg past straight) unless intended
- [ ] No knee pop: knee angle velocity has no 1-frame spike near full extension
- [ ] Wrist within ~70 deg extension / ~80 deg flexion / ~20-30 deg radial-ulnar deviation
- [ ] No candy-wrapper twist: forearm twist distributed across twist bones
- [ ] Head turn > 70-80 deg involves the chest

Timing and spacing
- [ ] No pops: no joint angular speed spike > 3x its neighbours on a single frame
- [ ] No frame of total stillness on a visible character
- [ ] Gesture apexes on stressed syllables (within -80/+50 ms)
- [ ] Transitions use the blend table; no visible cross-fade "mush"
- [ ] Heavy and light actions have different timing

Life and appeal
- [ ] Overlap present: chest/head/hands lag the pelvis
- [ ] Arcs clean on wrists and head (motion trails)
- [ ] No twinning; left/right offset in time and amplitude
- [ ] Idle has no visible loop within 30 s; breathing irregular (±15 %)
- [ ] Fingers posed with cascade, never flat mittens or uniform claws
- [ ] Body and face realism match

Automatable metric definitions and thresholds: `references/qc-checklist.md`.

## References

- `references/body-mechanics.md` - weight, balance, spacing charts, walks/runs/jumps, lifts
- `references/acting-idles-gestures.md` - acting beats, idles, gestures, hands, fingers, seated/standing
- `references/mocap-pipeline.md` - capture, solve, cleanup, foot plants, retime, layer, motion matching
- `references/unreal-layering.md` - Control Rig layers, anim layers, slots, additives, blend spaces, warping
- `references/studio-methods.md` - studio pipelines with sources
- `references/qc-checklist.md` - automatable QC spec
- `references/sources.md` - citations and URLs

Related skills: **rigging-retargeting** (skeletons, IK Rig/Retargeter, mocap import),
**on-camera-performance** (face, eyes, blink, lip sync, presenter technique),
**camera-operation** (framing that decides what must be perfect), **ue-animation-system**
(AnimInstance/montage C++), **ue-sequencer-cinematics** (Sequencer tracks and rendering).
