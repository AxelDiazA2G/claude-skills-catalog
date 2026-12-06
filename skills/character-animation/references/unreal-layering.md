# Unreal Engine animation layering (5.4-5.8)

Verify menu names and defaults in your engine version; Epic renames features between
releases. For AnimInstance C++ see **ue-animation-system**; for Sequencer tracks and Movie
Render Queue see **ue-sequencer-cinematics**; for skeletons/retargeting see
**rigging-retargeting**.

## 1. Two worlds: runtime (AnimBP) vs cinematic (Sequencer)

| Goal | Use |
|---|---|
| Interactive character / live avatar | Animation Blueprint: state machines, blend spaces, motion matching, slots, additives, Control Rig node, warping |
| Pre-rendered shot / video | Sequencer: Skeletal Animation tracks, Layered Control Rig, Animation Layers, FK Control Rig, bake to sequence |
| Both (an avatar rendered to video) | AnimBP drives the body in Sequencer ("Use Animation Blueprint"), plus Sequencer slot tracks for authored gestures |

## 2. AnimBP layer order (top of graph = last applied)

```
Base locomotion / idle (state machine, blend space, or Motion Matching)
  -> Slot 'DefaultSlot' full body (montages: sit, interact)
  -> Layered blend per bone (spine_01 or spine_02 up) <- Slot 'UpperBody' (gestures)
  -> Apply Additive (breathing, lean, flinch, look-around)
  -> Aim Offset / Look At
  -> Control Rig node (foot IK, hand contacts, spine bend)
  -> Orientation / Stride / Slope Warping (gameplay locomotion)
  -> Inertialization
  -> Output (then post-process ABP: MetaHuman correctives/RigLogic)
```

### Slots and montages
- Montage default blend in/out is about 0.25 s `[S]`; for gestures use in 0.15-0.25 s, out
  0.25-0.5 s; use a blend profile so fingers/hands blend faster than the spine.
- Layered blend per bone: branch filter `spine_01` (whole torso) or `spine_03` (chest-up
  only); enable **Mesh Space Rotation Blend** so the upper body keeps world orientation
  when the pelvis turns; blend depth 2-3 for a soft spine ramp.
- Use separate slot groups for upper-body gestures and full-body actions so they don't
  cancel each other.

### Additive animations
- Asset setting: Additive Anim Type = **Local Space** (most) or Mesh Space (aim/lean that must
  stay world-relative). Base Pose Type = Reference Pose, Selected Animation Frame (frame 0
  of the idle), or Selected Animation Scaled.
- Breathing additive: 4 s loop authored as delta on spine_03..05, clavicles, slight neck
  counter-rotation; drive weight/play rate from a curve or variable with ±15 % randomness.
- Keep additive amplitude modest (alpha 0.5-1.0); stacking 3+ additives on the same bones
  multiplies errors.

### Blend spaces
- 1D for speed, 2D for speed x direction. Sample points at the actual root-motion speeds of
  the clips (measure them), e.g. walk 150, jog 350, run 600 cm/s.
- Axis smoothing ("Smoothing Time" / weight speed) 0.1-0.3 s to avoid pops when input jitters.
- Sync markers (foot down L/R) on all locomotion clips so phases align.

### Pose warping and distance matching `[S]` (Epic docs, Lyra)
- Plugins: Animation Warping; Animation Locomotion Library.
- **Orientation Warping**: rotates the lower body to the movement direction and counter-twists
  the spine; Location Angle Delta Threshold default 90 deg.
- **Stride Warping**: scales stride to capsule speed; needs foot definitions (IK foot, FK
  foot, thigh) and pelvis bone.
- **Distance Matching**: drive start/stop/pivot clips by distance curves (Distance Curve
  modifier, can batch-apply); play-rate clamp default 0.75-1.25.
- Keep combined play-rate/stride adjustment within 15-20 %; beyond that a slight slide is
  better than a stretched pose (Epic, *Adapting Lyra animation*).

### Motion Matching (Pose Search plugin, 5.4+)
- Assets: Pose Search Schema (channels: pose of a few bones such as feet and pelvis, velocity,
  trajectory), Pose Search Database (clips), Motion Matching node in the AnimBP, Chooser for
  database selection.
- Blend time on the node: 0.15-0.3 s with an Inertialization node after it (the node uses
  inertial blending when an Inertialization node follows, or its internal blend stack when
  Max Active Blends > 0) `[S]`.
- The **Game Animation Sample** project is Epic's reference setup (500+ mocap animations,
  Manny/Quinn; retargets at runtime to MetaHumans).

### Inertialization
- Add one Inertialization node near the end; request transitions with a blend time instead
  of cross-fading two evaluated poses. 0.15-0.3 s for locomotion; 0.05-0.15 for reactions.

## 3. Sequencer layering (cinematic)

### Layered Control Rig (5.4+) `[S]`
- Add track: (+) on the Skeletal Mesh track -> Control Rig -> enable **Layered**; or right-click
  an existing Control Rig track -> Convert To Layered.
- The rig must have a working **Backwards Solve** graph (MetaHuman_ControlRig and the Manny
  CR_Mannequin_Body have one). The animation clip is pushed through the backward solve so
  you key offsets on top without baking.
- Multiple layered rigs: set each track's **Order** (starts at 100; higher evaluated first).
- Typical stack for a mocap'd presenter: base mocap clip -> Layered MetaHuman_ControlRig
  (posture/arc polish, hand pins) -> Layered small rig for fingers -> face board track.

### Animation Layers panel (5.5+) `[S]`
- Window -> Editor Modes / Animation Layers tab. "+" creates Base + a new layer.
- Each layer: Additive or Override, Mute, Lock, animatable Weight (default 1.0), Merge
  Selected, Duplicate. Use override for replacing a bad section, additive for pushes.
- Python: `unreal.ControlRigSequencerLibrary` has functions to add/collapse anim layers
  (e.g. `collapse_control_rig_anim_layers`) - verify names with `help()` in your version.

### FK Control Rig
- Right-click Skeletal Mesh track -> **Edit With FK Control Rig** bakes the clip to FK
  controls (destructive, good for fixing pops/bad curves).
- Set an FK Control Rig track to **Additive** to layer bone offsets on the clip without baking.

### Bake back to a sequence
- Right-click the Skeletal Mesh track -> Bake Animation Sequence (with curves) when the shot
  is approved, to reuse in AnimBPs or export.

### Animation Mixer (5.8)
Third-party write-ups describe a new Animation Mixer in 5.8 Sequencer for clip-based layered
editing; check Epic's 5.8 release notes before relying on it.

## 4. Control Rig tips for body polish

- Use the MetaHuman/Manny body control rig (FK/IK switch, foot roll, hand IK, spine controls).
- Pin feet and hands with IK during polish; switch to FK for arcs on gestures.
- Use **Full Body IK** (FBIK) in a Control Rig node for reach/contacts at runtime; keep
  root/pelvis stiffness higher than spine so contacts don't drag the whole body.
- Add joint limits in the rig to stop hyper-extension rather than fixing it shot by shot.

## 5. Settings cheat sheet

| Setting | Value |
|---|---|
| Sequencer frame rate | Match delivery (24/25/30); capture data resampled once, not twice |
| Montage blend in / out | 0.15-0.25 / 0.25-0.5 s |
| Inertialization requests | 0.15-0.3 s locomotion, 0.05-0.15 reactions |
| Layered blend per bone | spine_01 or spine_03, mesh-space rotation on, depth 2-3 |
| Blend space smoothing | 0.1-0.3 s |
| Distance matching play-rate clamp | 0.75-1.25 |
| Stride/play-rate total adjustment | <= 15-20 % |
| Look-at interpolation | 0.3-0.8 s; clamp head yaw ±70 deg, pitch ±30 deg |
