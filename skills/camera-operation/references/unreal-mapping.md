# Unreal Engine 5 and code-renderer mapping

Applies the crew rules in SKILL.md to UE 5.x virtual production. Property names are as exposed on `CineCameraComponent` (check your engine version's details panel; names have been stable since 4.2x). Sequencer tooling depth: see **ue-sequencer-cinematics**.

## 1. CineCameraActor setup

| Crew concept | UE5 property | Values |
|---|---|---|
| Sensor / filmback | `Filmback > Sensor Width / Height` (presets) | default "16:9 DSLR" 36 × 20.25 mm; "Super 35mm" 24.89 × 18.66 mm (often quoted 18.67); "65mm IMAX" 70.41 × 52.63; set to match the real camera you emulate |
| Aspect | `Sensor Aspect Ratio` (derived) + output resolution | 16:9 = 1.778; letterbox via filmback crop or `Constrain Aspect Ratio` |
| Lens | `Current Focal Length` | 14-200; keep scene lens family (e.g. 32/50/85) |
| Lens limits | `Lens Settings > Min/Max Focal Length`, `Min/Max FStop`, `Diaphragm Blade Count` | prime: min = max focal; blades 7-11 |
| Aperture (T-stop) | `Current Aperture` | 1.4-2.8 shallow, 5.6-11 deep |
| Focus | `Focus Settings > Focus Method` | `Manual` (Manual Focus Distance, cm), `Tracking` (Actor to Track + offset), `Disable`, `Do Not Override` |
| Focus pull smoothing | `Smooth Focus Changes`, `Focus Smoothing Interp Speed` | prefer keyframed `Manual Focus Distance` with ease for authored racks |
| Focus aid | `Draw Debug Focus Plane` | on while blocking, off for renders |
| Shutter / motion blur | Post Process `Motion Blur Amount` | 0.5 ≈ 180°; 0.25 ≈ 90°; `Motion Blur Max` up to 100 for whip pans |
| Frame rate | Level Sequence display/tick rate | 24 fps (23.976 for broadcast), 25 PAL, 29.97/59.94 NTSC |
| Exposure | Post Process `Exposure > Metering Mode = Manual`, `Exposure Compensation`, or Physical camera ISO/shutter | lock exposure: auto-exposure reads as a camcorder |

Distance in UE is centimetres. Use the distance table in `shot-size-tables.md` (metres × 100).

## 2. Rigs

| Real rig | UE5 equivalent | Operating notes |
|---|---|---|
| Dolly on track | `CameraRig_Rail` actor: spline + `Current Position on Rail` (0-1) keyframed; `Lock Orientation to Rail` off for free aim | ease curves on the position key (auto/user tangents), never linear |
| Crane / jib | `CameraRig_Crane`: `Crane Pitch`, `Crane Yaw`, `Crane Arm Length`; `Lock Mount Pitch/Yaw` keeps camera level | animate pitch for booms; arm length for Technocrane telescoping |
| Remote head / geared head | keyframe camera rotation on the attached CineCamera with eased curves | Fincher-precision: keys aligned to actor motion keys |
| Steadicam | attach camera to a spline or a following actor, add lag (spring arm with Camera Lag / Rotation Lag) + low-frequency bob | lag 2-5 frames; bob 5-15 mm at ~1.9 Hz |
| Handheld | Camera Shake asset with `Perlin Noise Camera Shake Pattern` (or Wave Oscillator) on the camera in Sequencer (Camera Shake track) | use values in `shot-size-tables.md` §8; scale down on holds |
| Live handheld operation | Virtual Camera (VCam) plugin + Live Link VCAM iOS app / tracked rig, recorded with Take Recorder | gives real operator anticipation |
| Motion control | keyframed transform, duplicated for passes | |

## 3. Sequencer: coverage and cutting

- One **Level Sequence per scene**; character animation lives once (master performance), multiple CineCameraActors are bound in the same sequence.
- **Camera Cuts track**: each section binds a camera; this is your "edit". Lock viewport to Camera Cuts to watch the cut.
- **Coverage workflow (one performance, many cameras)**:
  1. Record or animate the full performance once.
  2. Place cameras as a real crew would: master, OTS pair, CU pair, inserts. Respect the 180° line in world space; draw it with a spline or debug line.
  3. Animate each camera for the full duration (as if all were rolling).
  4. Cut in the Camera Cuts track; adjust cut points on dialogue/look beats (`multicam-directing` cutting grammar).
  5. Render either the edited sequence, or ISO renders of each camera (duplicate sequence with a single camera cut each, or use Movie Render Queue jobs per camera) for edit in an NLE.
- **Shots track / subsequences** let one master animation feed multiple shot sequences with per-shot camera tweaks (UE "Shots" + "Takes").
- **Movie Render Queue / Movie Render Graph**: set temporal samples ≥ 8 and spatial samples for clean motion blur; use the sequence frame rate; output EXR/ProRes per camera for multicam editing.

## 4. Applying crew rules in UE

- Set camera Z to actor eye height (standing ≈ 155-170 cm; seated ≈ 110-125 cm) unless angle is intended.
- Reverses: copy-mirror camera transforms across the line so focal, distance and height match.
- Push-in: rail position keyed with ease, starting ≥ 0.5 s before the line, landing on the key word.
- Racks: keyframe `Manual Focus Distance` from actor A to B over 12-36 frames with ease-in-out; begin on the head turn.
- Avoid infinite-precision feel: add tiny focus breathing or operator float only where a real rig would have it (handheld/Steadicam), not on dolly/geared work.

## 5. Code-renderer mapping (fframes, Three.js, HyperFrames)

Use **cinematic-camera** for the maths:
- projection `k = f / S × Wpx`, `x_px = W/2 + (X − camX)·k/(Z − camZ)`;
- HFOV `2·atan(S / 2f)` (36 mm: 24 mm ≈ 74°, 35 ≈ 54°, 50 ≈ 40°, 85 ≈ 24°);
- CoC/depth of field and rack focus;
- shutter blur from sub-frames at 180°.

This skill supplies the *choices*: which focal length (§4), which height (§5), which size and headroom (§2), what move and how fast (§7, tables §7), handheld noise profiles (tables §8). Three.js `PerspectiveCamera.fov` is *vertical* FOV: vFOV = 2·atan(sensorHeight / 2f) with sensorHeight 20.25 for 16:9 full-frame.
