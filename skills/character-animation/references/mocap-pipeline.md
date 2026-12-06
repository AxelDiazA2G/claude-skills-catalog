# Mocap pipeline: capture to engine

Labels: `[R]` research, `[S]` studio/vendor practice, `[H]` heuristic to calibrate.

## 1. Capture

| Technology | Typical rate | Strengths | Weaknesses |
|---|---|---|---|
| Optical marker (Vicon, OptiTrack, Qualisys) | 120 Hz body, 240+ Hz fast action | Sub-mm accuracy, the AAA/VFX standard | Occlusion, marker swaps, stage cost |
| Inertial suit (Xsens/Movella, Rokoko) | 60-240 Hz | Anywhere, no occlusion | Positional drift, foot contact errors, magnetic interference |
| Markerless video (Move.ai, Theia, Radical, MH Animator for faces) | Camera rate | Cheap, no suit | Lower fidelity on hands/feet, jitter |
| Gloves (Manus, StretchSense) | 60-120 Hz | Fingers | Calibration drift, needs pose library fallback |
| Face HMC / iPhone | 30-60 fps | Solved face | See on-camera-performance |

**On-stage rules** `[S]` (Menache; Kitagawa & Windsor; studio practice)
- Calibrate every session; ROM (range of motion) take per actor per day.
- T-pose or A-pose at the start and end of every take (retarget anchor and drift check).
- Slate/timecode: genlock body, face and audio; a clap is a backup sync event.
- Props tracked as rigid bodies; same-size proxy props (chairs, tables) for contact truth.
- Capture 5-10 frames of handles before/after each action for blending.
- For game locomotion: "dance cards" - planned paths covering speeds, turns at 45/90/135/180
  deg, starts, stops, plants, strafes. 5-10 min of free movement can cover navigation
  (Clavet, GDC 2016) `[S]`.
- Direct the actor for intent; the stage does not fix bad acting.

## 2. Solve

- Labelling: auto-label, then fix swaps (two markers exchanging identity = a sudden pop).
- Gap fill: spline/cubic for gaps < ~10 frames at 120 Hz; rigid-body or pattern fill
  (neighbour markers on the same segment) for longer gaps; never interpolate through a
  contact or impact `[S]`.
- Skeleton solve (Shogun, Motive, MotionBuilder HumanIK): solve onto an actor-proportioned
  skeleton first, then retarget to the character (rigging-retargeting skill).

## 3. Cleanup

Order matters: **swaps/gaps -> filter -> contacts -> joint limits -> retarget -> polish**.

### Filtering
- Zero-lag (forward-backward) low-pass Butterworth, 4th order. Biomechanics default for gait
  marker data: 6 Hz `[R]`. Animation pipelines: 6-12 Hz body, higher (12-20 Hz) or none on
  hands and feet impacts `[S]`.
- MotionBuilder's Butterworth filter preserves curve extremes better than averaging filters;
  lower cutoff = smoother = more shape change `[S]`.
- Over-filtering is the "underwater/floaty" look. Filter per channel group, and never filter
  through impacts (split the curve at contact frames).
- For inertial data, filter less and fix drift with contact constraints instead.

### Foot contacts (foot-plant fixing)
1. Detect contact frames per foot. Heuristic thresholds `[H]`: ankle/ball height within
   2-5 cm of the floor AND horizontal speed < 10-20 cm/s at 30 fps (tune per actor/shoe);
   heel and ball separately for heel-strike and toe-off. Learned/pressure-based detection
   is more robust `[R]` (UnderPressure, 2022).
2. For each contact interval, compute the plant position (median foot position).
3. Solve leg IK to the plant on every contact frame; allow small leg-length changes
   (Kovar et al. 2002 allow minor bone stretch to avoid knee pops) `[R]`.
4. Blend the IK correction in/out over 2-4 frames (at 30 fps) into neighbouring free frames
   to avoid discontinuities `[R]`.
5. Re-check knees for pops near full extension; soften with a slight pelvis lowering.
6. Toe/ball pivot: lock the ball during heel-off, allow foot rotation around it.

### Other fixes
- Hand contacts on props/desks: same as feet (detect, pin, blend).
- Joint limits: clamp hyper-extension (knees, elbows) after retarget; check wrists.
- Penetration: adjust with additive layers, not by editing raw keys.
- Head/neck jitter: often marker wobble on the headband - filter neck/head harder (5-8 Hz).

## 4. Editing

- **Retime with time-warp curves** (Sequencer Time Warp, MotionBuilder Time Warp), not by
  scaling keys; keep contacts and gesture apexes locked to their beats.
- Speed change limit: ±15-20 % before it looks wrong (Epic Lyra guidance) `[S]`; beyond
  that, recapture or blend another take.
- Splice takes at matching poses: same foot phase, similar velocity; 6-12 fr blend at 30 fps.
- Loop a cycle: pick start/end frames with matching pose and velocity, cross-blend 4-10 fr,
  then fix root drift.
- Key reduction only after cleanup (MotionBuilder/Maya), tolerance ~0.1-0.5 deg; check arcs.

## 5. Layering over mocap

Never edit raw mocap keys. Stack `[S]`:
1. Base: cleaned mocap.
2. Override layer: replace bad sections (e.g. fingers, a bad head turn).
3. Additive layer(s): pose push (more lean, bigger arc, higher hand), timing accents,
   intent (eyes/head targets).
4. Contacts layer: IK pins (feet, hands on desk).
5. Exaggeration layer: 5-20 % push on keyframe-polished hero shots.

In Unreal Sequencer: Layered Control Rig (5.4+) or Animation Layers (5.5+); see
`unreal-layering.md`. In Maya: animation layers; MotionBuilder: story/animation layers.

## 6. Game integration

- **Motion matching** (Ubisoft 2015-16, Naughty Dog TLOU2, UE5 Pose Search) `[S]`: a database
  of mocap frames, a feature vector (current pose of a few bones + future trajectory),
  search each N frames, blend to the best match. "Pose-match a few bones" is enough (Clavet,
  nucl.ai 2016). Learned Motion Matching compresses the database (Holden et al. 2020) `[R]`.
- **Inertialization** (Bollo, GDC 2018) `[S]`: switch instantly to the new pose and decay the
  offset with a polynomial; evaluates only one pose, 60 % cheaper transitions in Gears 4.
  Unreal: Inertialization node (place after the switch; request blends of 0.15-0.3 s).
- **Foot phase matching** on transitions (Gears 4) and Distance Matching on starts/stops.
- **Root motion** for authored moves (sit, turn-in-place, interactions); capsule-driven plus
  warping for responsive locomotion.

## 7. Delivery checklist for a mocap clip

- [ ] Correct frame rate tagged; no resampling artifacts
- [ ] Root/pelvis cleanly separated; root on the ground plane, aligned to the motion direction
- [ ] Contacts locked; foot slide < 0.5 cm per plant
- [ ] No pops (swap remnants), no jitter > 2 mm RMS on a static hand
- [ ] Fingers present (captured or keyed) - never left at bind pose
- [ ] Start/end poses match the neighbouring clip or idle for blending
- [ ] Curves / notifies added (foot contacts, distance curve, gesture apex markers)
