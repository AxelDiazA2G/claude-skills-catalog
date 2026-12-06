# Skeleton standards

Bone names are as shipped in UE 5.x samples and MetaHuman exports at the time of writing.
Always confirm in the Skeleton Editor tree of *your* asset; MetaHuman releases (5.6+
in-engine Creator, parametric bodies) can add helper bones. `[D]` documented, `[S]` practice.

## 1. UE5 Manny / Quinn (and MetaHuman core)

```
root
├── pelvis
│   ├── spine_01 ─ spine_02 ─ spine_03 ─ spine_04 ─ spine_05
│   │       ├── neck_01 ─ neck_02 ─ head
│   │       ├── clavicle_l ─ upperarm_l ─ lowerarm_l ─ hand_l
│   │       │       upperarm_twist_01_l, upperarm_twist_02_l
│   │       │       lowerarm_twist_01_l, lowerarm_twist_02_l
│   │       │       hand_l:
│   │       │         thumb_01_l ─ thumb_02_l ─ thumb_03_l
│   │       │         index_metacarpal_l ─ index_01_l ─ index_02_l ─ index_03_l
│   │       │         middle_metacarpal_l ─ middle_01_l ─ middle_02_l ─ middle_03_l
│   │       │         ring_metacarpal_l ─ ring_01_l ─ ring_02_l ─ ring_03_l
│   │       │         pinky_metacarpal_l ─ pinky_01_l ─ pinky_02_l ─ pinky_03_l
│   │       └── clavicle_r ... (mirror, _r)
│   ├── thigh_l ─ calf_l ─ foot_l ─ ball_l
│   │       thigh_twist_01_l, thigh_twist_02_l, calf_twist_01_l, calf_twist_02_l
│   └── thigh_r ... (mirror)
├── ik_foot_root ─ ik_foot_l, ik_foot_r
└── ik_hand_root ─ ik_hand_gun ─ ik_hand_l, ik_hand_r
(+ helper bones such as interaction / center_of_mass in some versions)
```

Conventions:
- `root` sits at the floor between the feet, no rotation in the reference pose; it carries
  root motion (forward = +Y in UE5 Manny's mesh space; character faces +Y in the skeletal
  mesh, rotated -90 deg yaw in the Character blueprint) `[S]`.
- `pelvis` carries the body's world translation in non-root-motion clips.
- IK bones are not skinned. They mirror the FK feet/hands for IK systems (foot placement,
  two-handed weapons). Retargeted or imported clips often leave them at the origin; fix with
  a Pin Bone op, Copy Bone node or Control Rig.
- Twist bones are usually driven procedurally/post-process; exclude them from retarget chains.

## 2. MetaHuman

**Body** `[D]`
- Skeleton `metahuman_base_skel`, same core hierarchy and names as Manny ("same skeleton and
  Control Rig as MetaHumans" - Epic Mannequins pack), plus deformation helpers:
  `clavicle_pec_l/r`, `spine_04_latissimus_l/r`, `clavicle_out_l`, `clavicle_scap_l`,
  `upperarm_correctiveRoot_l`, `upperarm_out_l`, `upperarm_fwd_l`, `upperarm_in_l`,
  `upperarm_bck_l`, and similar on elbows, wrists, thighs, knees. Driven by RBF/pose drivers
  in the post-process ABP. Never key or retarget them.
- Rest pose differs from Manny in spine, shoulders and default finger curl - align in the
  retarget pose or you get hunched shoulders and clawed fingers `[S]`.
- Body types: `{m,f}_{srt,med,tal}_{unw,nrw,ovw}` (e.g. `m_med_nrw_body`) = 18 proportions.
  Retarget once per body type used, or retarget at runtime from a common source.
- Skeleton option "Bone Translation Retargeting" set to Animation Scaled / Skeleton for
  non-root bones when sharing clips between proportions; wrong settings cause floating joints
  and stretched torsos `[S]`.
- Body LODs: typically 4 (LOD0-3).

**Face** `[D]`
- Separate skeletal mesh on `Face_Archetype_Skeleton`; the face's neck/head joints follow
  the body (`neck_01`, `neck_02`, `head`) via Leader Pose or Copy Pose From Mesh; facial root
  `FACIAL_C_FacialRoot`, plus `FACIAL_C_Neck1Root`, `FACIAL_C_Neck2Root`, and hundreds of
  `FACIAL_*` joints.
- Animation = curves. `Face_ControlBoard_CtrlRig` controls output `CTRL_expressions_*`
  curves (e.g. `CTRL_expressions_jawOpen`, `CTRL_expressions_eyeBlinkL`, `browRaiseInL`...);
  MetaHuman Animator writes the same curves. The MetaHuman Standards docs list each curve and
  which FACS AU it represents.
- RigLogic reads the DNA (rig definition, joints, blendshapes, animated maps) and converts
  the high-level controls to joint transforms, blendshape weights and wrinkle-map masks.
  Expressions = joint animation + per-vertex blendshape detail (LOD0). Neck: one RBF solver
  with 3 inputs (`neck_01`, `neck_02`, `head`), 37 poses driving 18 correctives.
- New heads need curve names copied from `Face_Archetype_Skeleton` (material + morph target
  curves) for RigLogic to work.
- Face LODs: typically 8 (LOD0-7); blendshapes and wrinkle maps only at the top LODs. Force
  LOD0 for close-up renders.
- ARKit/Live Link Face: 52 ARKit blendshape curves mapped via `mh_arkit_mapping_pose`.

**Control rigs**
- Body: `MetaHuman_ControlRig` (FK/IK, foot roll, spine, fingers) with a Backwards Solve so
  clips can be baked to or layered over the rig.
- Face: `Face_ControlBoard_CtrlRig` (2D board UI) and side face controls in Sequencer.

## 3. Root motion rules

| Case | Rule |
|---|---|
| Locomotion for games | Either in-place + capsule movement + warping, or root motion clips; don't mix inside one state |
| Cinematic / Sequencer | Root motion optional; pelvis-driven world motion is fine |
| Source without root (Mixamo, CMU) | Add a `root` bone at the floor and transfer the hips' horizontal translation and yaw to it (Blender), or generate root motion from target pelvis in the retargeter (Root Motion op, "generate from target pelvis", height source snap-to-ground) |
| Root orientation | Root yaw follows the travel direction smoothly; no pitch/roll |
| Root height | Usually 0 (flat ground); jumps keep root on the floor unless gameplay needs vertical root motion |

## 4. Other common skeletons

**Mixamo** (`mixamorig:` prefix; sometimes `mixamorig1:`, `mixamorig2:`) `[S]`
`Hips`, `Spine`, `Spine1`, `Spine2`, `Neck`, `Head`, `HeadTop_End`,
`LeftShoulder`, `LeftArm`, `LeftForeArm`, `LeftHand`,
`LeftHandThumb1-4`, `LeftHandIndex1-4`, `LeftHandMiddle1-4`, `LeftHandRing1-4`, `LeftHandPinky1-4`,
`LeftUpLeg`, `LeftLeg`, `LeftFoot`, `LeftToeBase`, `LeftToe_End` (+ Right mirror).
T-pose; no root; no twist bones; no metacarpals. `*4` / `_End` are leaf bones - exclude.

**CMU (cgspeed BVH conversion)** `[S]`
`Hips`, `LHipJoint`, `LeftUpLeg`, `LeftLeg`, `LeftFoot`, `LeftToeBase`, (`RHipJoint`... mirror),
`LowerBack`, `Spine`, `Spine1`, `Neck`, `Neck1`, `Head`, `LeftShoulder`, `LeftArm`,
`LeftForeArm`, `LeftHand`, `LeftFingerBase`, `LeftHandIndex1`, `LThumb` (+ Right mirror).
Many files 120 fps; read `Frame Time` in each header. Units are not metres: measure the
skeleton and scale to ~1.7 m. Later subject folders may use a different armature layout - test
before mixing.

**UE4 Mannequin** `[D]`: `spine_01-03`, `neck_01`, no metacarpals. Epic ships
`RTG_UE4Manny_UE5Manny` in the UE5 templates.

**Rokoko Studio / Smartsuit** exports: `Hips`-rooted, with optional finger data from gloves;
the Rokoko Blender plugin and UE Live Link plugin contain bone-mapping presets for Mixamo,
UE4 Mannequin and UE5 Manny `[D]`.

**Xsens/Movella MVN**: `Pelvis`, `L5`, `L3`, `T12`, `T8`, `Neck`, `Head`, `RightShoulder`,
`RightUpperArm`, `RightForeArm`, `RightHand`, `RightUpperLeg`, `RightLowerLeg`, `RightFoot`,
`RightToe`... (verify against your MVN export profile; MVN can also export to a
"UE5 Manny"-compatible naming).

## 5. Naming and rig-building conventions (for custom rigs)

- Suffix sides `_l`/`_r` (UE convention) consistently; never mix `Left`/`_l`.
- Keep one `root` at the origin with identity rotation; pelvis as its child.
- Joint orientation: consistent primary axis down the bone (UE Manny uses X down the bone
  for most limbs in its own convention); never leave unfrozen/odd local axes from DCC.
- Separate deform bones from controls; export only deform bones.
- Twist bones: 2 per upperarm/forearm/thigh/calf for clean skinning (Allen & Murdock; O'Hailey).
- Rest pose: A-pose (arms ~45 deg down) skins shoulders better; T-pose retargets more
  predictably. Store both as retarget poses.
