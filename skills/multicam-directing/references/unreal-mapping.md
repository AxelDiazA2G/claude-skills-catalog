# Unreal Engine 5 multicam and code-renderer mapping

Camera property details (filmback, focus, rigs) are in **camera-operation** `references/unreal-mapping.md`. Sequencer depth: **ue-sequencer-cinematics**.

## 1. Build the studio

| Real | UE5 |
|---|---|
| Camera plot | CineCameraActors named `CAM_01_Ped_AnchorB`, `CAM_J_Jib`, etc., placed per `camera-plots.md`; draw lines of action with spline actors or debug lines (editor only) |
| Broadcast pedestal (2/3") | CineCamera with filmback 9.59 × 5.39 mm (2/3" 16:9) *or* full-frame filmback with FF-equivalent focal (×2.7); lens range per camera card |
| Jib/crane | `CameraRig_Crane` (Crane Pitch/Yaw/Arm Length) |
| Dolly / track | `CameraRig_Rail` |
| Steadicam / RF handheld | camera on a spline or attached to a follow actor with lag + Camera Shake track (Perlin) |
| Robotic presets | stored transforms/focal values; interpolate between them with eased keys |
| Tally | per-camera material/light component toggled by the active camera cut (useful for in-world prompters/tallies in virtual sets) |

Filmback note: UE's default "16:9 DSLR" is 36 × 20.25 mm; "Super 35mm" preset 24.89 × 18.66 mm (often quoted 18.67). Choose one per show; keep all cameras on it so focal numbers compare.

## 2. One performance, many cameras

1. Animate/record the performance once (mocap, Take Recorder, or keyframes) in one Level Sequence.
2. Bind every camera in the same sequence; animate each "operator": reframes only while that camera is *not* in the cut, slight lag on follows, zoom/focus tracks on `Current Focal Length` and `Manual Focus Distance`.
3. **Line cut**: Camera Cuts track sections = switcher takes. Apply section 6 of SKILL.md for cut points (line, reaction, action, turn, downbeat). Snap cut points to frames on the dialogue waveform or music beat markers.
4. **ISO renders**: duplicate the sequence per camera with a single camera cut each (or a Movie Render Queue job per camera), output ProRes/EXR with timecode burn or embedded TC; edit as multicam in the NLE.
5. **Takes / subsequences**: keep the performance in a subsequence shared by all camera sequences, so performance changes propagate to every ISO.

## 3. Live/real-time switching

- Blueprint: `Set View Target with Blend` (blend time 0 = cut; 0.5-1 s = mix) driven by key presses or an OSC/MIDI controller as a switcher.
- Broadcast output: Media Output (SDI/NDI via plugins) for program; render additional viewports for multiviewer previews if needed.

## 4. Code renderer

```
cameras = { 1: {pos, target, f_mm, S_mm:36, height}, 2: {...}, J: {...} }
edl     = [ {t_in:0.00, cam:2}, {t_in:4.20, cam:3}, {t_in:6.10, cam:1, trans:"mix", dur:0.5} ]
frame(t): cam = active(edl, t); render(scene(t), cameras[cam](t))
```
- Projection, FOV, DoF and shutter maths: **cinematic-camera**.
- Validate automatically: no two consecutive EDL entries with the same camera and size; all cameras on the declared side of the active line (sign of cross product of line vector with camera position); cut points within ±2 frames of dialogue onsets or beat markers.
