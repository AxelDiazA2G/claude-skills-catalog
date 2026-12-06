# Body mechanics: detail

Labels: `[R]` research/biomechanics, `[S]` studio/text practice, `[H]` heuristic to calibrate.
Frame counts at 24 fps unless stated. 30 fps = x1.25; 60 fps = x2.5.

## 1. Weight and balance

**Centre of mass (COM)**
- Standing adult COM is at roughly 55-57 % of body height, just in front of S2 `[R]`.
- Static balance: the COM's ground projection stays inside the base of support (the polygon
  around the feet). Animate the pelvis first; the COM roughly follows the pelvis plus the
  chest mass.
- Moving balance: walking is controlled falling. The COM leaves the base during single
  support and is "caught" by the next contact.
- One-foot balance: before lifting a foot the pelvis shifts over the stance foot. Typical
  3-6 cm lateral shift, taking 6-12 fr `[H]`. Skipping this shift is the #1 tell of a weightless step.

**Reading weight**
| Cue | Light object / light character | Heavy |
|---|---|---|
| Anticipation | Short (2-4 fr) | Long (8-16 fr), visible bracing |
| Compression on landing | Small, fast recovery (4-6 fr) | Deep, slow recovery (8-16 fr) |
| Spine | Upright | Leans away from the load as a counterweight |
| Speed when moving the load | Fast | Slow start, momentum carries it, hard to stop |
| Feet | Normal stance | Wider stance, bent knees |

**Lifting** (heavy box): feet wide, squat, back mostly straight, a first failed pull or a
test pull (8-12 fr), hips rise before the shoulders on a bad lift (realistic), arms straight
(the legs lift), settle with the load against the body. Total 1.5-3 s `[H]`.

**Pushing/pulling**: the body leans 15-30 deg into the force; feet push from behind the COM.

## 2. Timing and spacing

Timing = number of frames. Spacing = distance between frames. Weight lives in spacing.

**Spacing charts (fraction of total travel per frame, 8-frame move)** `[H]`

| Ease type | Frames 1..8 cumulative %, approx |
|---|---|
| Linear (mechanical) | 12, 25, 37, 50, 62, 75, 87, 100 |
| Ease in & out (natural gesture) | 3, 10, 22, 40, 60, 78, 91, 100 |
| Slow out, fast in (a hit or throw) | 2, 6, 13, 24, 40, 62, 85, 100 |
| Fast out, slow in (a settle, a placing move) | 22, 42, 60, 74, 85, 93, 98, 100 |

Gravity: anything in free fall follows d = ½gt². At 24 fps, a ball dropped from rest falls
about 0.85 cm in frame 1, 3.4 cm by frame 2, 7.7 cm by frame 3, 13.6 cm by frame 4, 0.21 m by frame 5
(g = 9.81 m/s²) `[R]`. Use this to check jumps and drops: floaty jumps hang too long at apex.

**Jump** (standing vertical jump, 30-40 cm): anticipation squat 8-12 fr, push-off 3-5 fr,
airtime for h = 0.35 m is 2√(2h/g) = 0.53 s = ~13 fr, landing compression 3-5 fr, recovery 6-12 fr.

**Gesture timing defaults** `[H]`

| Action | Frames at 24 fps |
|---|---|
| Blink | 3-6 (see on-camera-performance) |
| Head nod (single) | 6-10 down-up |
| Head turn 45 deg | 6-10 |
| Head turn 90 deg | 10-16 (eyes first, blink often) |
| Hand to face | 10-16 |
| Point at something | prep 6-8, stroke 3-5, hold 6-18 |
| Shrug | up 4-6, hold 2-6, down 8-12 |
| Look down at watch | 12-18 total |
| Pick up a cup | reach 10-14, grasp 3-4, lift 8-12 |

## 3. Overlap, follow-through, drag

- Offset rotation channels down the chain: pelvis -> spine_01..05 -> neck -> head;
  clavicle -> upperarm -> lowerarm -> hand -> fingers. 1-2 fr per joint is a starting point;
  long, loose chains (arms swinging, hair, cloth) up to 3-4 fr `[H]`.
- Successive breaking of joints: when an arm swings down, the wrist trails (drag), then
  snaps through and overshoots.
- Follow-through amplitude scales with speed and looseness: 5-15 % overshoot for natural
  moves, 20-40 % for cartoony.
- Don't offset everything by the same frames - vary per chain to avoid "jelly" motion.

## 4. Arcs

- Head, wrists, fingertips and toes move on arcs. Turn on motion trails for these bones.
- A sharp corner in a trail is a pop unless it's an impact.
- Head bob in a walk traces a figure-of-eight/flattened sine viewed from the front.

## 5. Walk mechanics (keyframe recipe)

Key poses per step: **contact -> down (recoil) -> passing -> up (high point) -> contact**.

| Pose | Pelvis height | Notes |
|---|---|---|
| Contact | Mid | Front heel touches; back toe on ground; arms at max swing |
| Down | Lowest | Front knee bends to absorb; weight goes onto the front leg |
| Passing | Mid-high | Swing leg passes stance leg; foot clears ground by 1-3 cm |
| Up | Highest | Stance leg extends, heel lifts, push off |

Real-gait numbers `[R]`: cadence 100-120 steps/min, stride ~1.4 m at ~1.3-1.4 m/s,
stance ~62 %, swing ~38 %, COM vertical range ~4-5 cm, lateral COM sway ~2-4 cm, pelvis
rotation ~±4-6 deg transverse, pelvic drop ~5 deg on the swing side, foot clearance ~1-2 cm.

Williams timing `[S]`: steps on 4s (very fast), 6s (fast/run), 8s (brisk), 12s (natural),
16s (strolling), 20-24 (old/very slow).

Personality levers: stride length, bob amplitude, arm swing (0 = stiff/held, 30-45 deg
natural), head lead, chest vs pelvis lead (chest-led = confident, pelvis-led = sexy/sloppy,
head-led = eager/old), knee flexion at contact.

**Runs**: flight phase, no double support; COM lowest at mid-stance; trunk leans forward
5-15 deg; arms bent ~90 deg. Jog 150-170 steps/min, sprint 180-200+ `[R]`.

## 6. Turns and direction changes

- Order: eyes -> head -> chest -> pelvis -> feet (top-down lead) for a looked-at turn.
- For a pivot turn (> 90 deg) people step with the inside foot first or do a spin step on the
  ball of the foot; the stance foot rotates on the ball, not the heel `[H]`.
- Planted foot pivot: allow foot rotation about the ball; translation must stay ~0.
- Lean into curved paths: body tilts toward the centre, ~tan⁻¹(v²/(g·r)) (1.5 m/s on a 2 m
  radius = ~6 deg) `[R]`.

## 7. Sit and stand

**Sit-to-stand** `[R]` (clinical STS literature): flexion-momentum phase (trunk leans
forward), momentum-transfer (seat-off), extension, stabilisation. Healthy adults 1-2 s; trunk
flexion peaks ~30-45 deg at seat-off. Feet pulled back under the knees before rising.

**Stand-to-sit**: look/feel for the seat (often a glance back or a hand reaching back),
controlled lowering with eccentric quad load, last 5-10 cm faster (a small "drop"), settle
with a buttock adjustment and a breath out. 1.2-2.0 s.

## 8. Contact and hands on props

- Pin contacts in world space with IK; animate the body around the pin.
- A hand resting on a desk takes weight: shoulder rises 0.5-2 cm, wrist extends.
- Fingers wrap around objects with each finger touching at a different time (1-2 fr apart).

## 9. Joint limits for QC (active ROM, adults) `[R]`

| Joint | Range (approx.) |
|---|---|
| Neck rotation | ±70-80 deg |
| Neck flexion / extension | 45-50 / 60-70 deg |
| Shoulder flexion | 0-180 deg (above 90 deg needs clavicle/scapula elevation) |
| Elbow | 0-145 deg flexion; > 5 deg hyper-extension is visibly wrong for most people |
| Forearm pronation / supination | ~80 / ~80 deg |
| Wrist flexion / extension | ~80 / ~70 deg |
| Wrist radial / ulnar deviation | ~20 / ~30 deg |
| Hip flexion | ~120 deg (knee bent) |
| Knee | 0-135 deg; no hyper-extension in normal stance |
| Ankle dorsi / plantar | ~20 / ~50 deg |
| Spine rotation (thoracolumbar total) | ~±40-45 deg |

Use these as rig limits in Control Rig or as QC thresholds; stunt/dance motion can exceed them.
