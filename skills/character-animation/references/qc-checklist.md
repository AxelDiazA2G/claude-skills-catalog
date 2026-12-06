# Body animation QC spec (automatable)

Run on baked bone transforms (world space, cm, degrees) sampled at the delivery frame rate.
Thresholds are `[H]` defaults: calibrate against a cleaned reference take of a real actor in
the same activity before using them as hard gates. Face/eye/lip-sync checks live in the
on-camera-performance skill (digital-human-spec).

## How to extract data in Unreal (sketch, verify in your version)

```python
# Editor Python: sample world-space bone transforms of a bound skeletal mesh in a level
# sequence by stepping the sequence and reading component transforms.
import unreal
# Simplest robust route: bake the shot to an AnimSequence, export FBX, analyse in Blender
# or Python (e.g. with the fbx SDK or by importing to Blender and reading pose bones).
# In-engine, unreal.AnimationLibrary exposes per-bone sampling, e.g.
#   unreal.AnimationLibrary.get_bone_pose_for_time(anim_seq, "foot_l", t, extract_root_motion=False)
# which returns a local-space Transform; compose up the hierarchy for world space.
```

## Metrics

| ID | Check | Measure | Pass |
|---|---|---|---|
| C1 | Foot slide | During each contact interval (foot height < 3 cm and speed < 15 cm/s), max horizontal displacement of ball/heel | < 0.5 cm close/mid; < 1 cm wide |
| C2 | Floor penetration | Min foot/toe height in contact | >= -0.5 cm |
| C3 | Float | Foot height during detected contact | <= 1 cm above floor |
| C4 | Prop/seat contact drift | Hand/pelvis displacement relative to contact surface during contact | < 0.5 cm |
| C5 | Balance (static) | COM ground projection vs support polygon when both feet planted and pelvis speed < 5 cm/s | Inside, margin >= 2 cm |
| J1 | Knee/elbow hyper-extension | Joint angle past straight | <= 5 deg |
| J2 | Wrist range | Flexion/extension/deviation | <= 80 / 70 / 30 deg |
| J3 | Neck/head yaw without chest | Head yaw relative to chest | <= 70-80 deg |
| J4 | Forearm twist distribution | Twist across lowerarm twist bones vs hand | No single bone > 60 % of total twist |
| P1 | Pops | Per-joint angular speed; spike ratio = frame value / median of +-3 frames | ratio < 3 (except authored impacts) |
| P2 | Root/pelvis discontinuity | Pelvis world position jump between consecutive frames | < 3x running median speed |
| P3 | Blend mush | During transitions, total joint angular speed dip > 50 % below both sides | flag for review |
| L1 | Stillness | Frames where all visible joints move < 0.05 deg and pelvis < 0.5 mm | 0 frames on a visible character |
| L2 | Loop visibility | Autocorrelation of pelvis/chest motion over 30 s window | No peak > 0.9 at lag < 20 s |
| L3 | Breathing | Spine_05/clavicle vertical oscillation | 8-20 cycles/min; period CV >= 0.08 |
| L4 | Twinning | Correlation of left vs right arm joint angles over 2 s windows (mirrored) | < 0.85 except on intended symmetric actions |
| L5 | Overlap | Lag of head and hand angular speed peaks after pelvis/chest peaks in gestures and turns | >= 1 frame average |
| G1 | Gesture-stress sync | Gesture apex (wrist speed minimum after stroke peak) vs nearest stressed vowel | >= 80 % within -80/+50 ms; none later than +200 ms |
| G2 | Gesture rate | Apexes per minute | Matches mode budget (on-camera-performance) |
| G3 | Fingers | Variance of curl across the four fingers per hand | > 0 (not uniform); no bind-pose fingers on screen |
| X1 | Interpenetration | Capsule/mesh overlap tests: hand-thigh, hand-torso, forearm-torso, finger-finger, hand-desk | No visible overlap > 0.5 cm on camera |
| R1 | Realism match | Reviewer check: face fidelity vs body fidelity | Same level |

## Manual review protocol

1. Watch at speed with sound, full frame, twice. Note "first thing that feels off".
2. Watch feet only (crop or isolate). Slides show instantly.
3. Watch muted at 50 % speed: pops, arcs, overlap.
4. Toggle motion trails on head and wrists: kinks = pops, straight lines = mechanical.
5. Flip the image horizontally: fresh eyes catch pose/symmetry problems (animator trick).
6. Silhouette check: render black-on-white; poses must read.
7. Compare side-by-side with the reference video at the same frame rate.

## Fix order

contacts -> penetration/joint limits -> pops -> timing/spacing -> overlap/arcs -> life
(idle/breath/eyes) -> realism match.
