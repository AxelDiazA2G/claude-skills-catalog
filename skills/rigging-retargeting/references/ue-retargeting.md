# Retargeting in Unreal Engine 5.4-5.8

`[D]` Epic documentation, `[S]` practice, `[V]` verify in your version (names/defaults shift
between releases; 5.6 restructured the retargeter into an op stack).

## 1. Fast path: Retarget Animations dialog `[D]`

Content Browser -> select source animations -> right-click **Retarget Animation Assets**
(or "Retarget Animations"). Options:
- **Auto Generate Retargeter** (on by default): creates IK Rigs + IK Retargeter for source and
  target meshes automatically. Good for Manny <-> MetaHuman <-> other known templates.
- Or assign your own IK Retargeter asset (recommended for production, reproducible).
- Source / target preview mesh, prefix/suffix/search-replace, destination folder, export.

For MetaHuman bodies, Epic recommends the provided `RTG_MH_IKRig`-style retargeter tuned for
the MetaHuman full-body IK; for runtime Manny -> MetaHuman the Game Animation Sample uses
`RTG_UEFN_to_MetaHuman_nrw` with a **Retarget Pose From Mesh** node `[D]`. Names vary by
version and MetaHuman release - search the content for `RTG_` and `IK_` assets first.

## 2. IK Rig setup (per skeleton)

1. Create IK Rig (right-click -> Animation -> Retargeting -> IK Rig), set the preview mesh.
2. **Auto Retarget Chains** (works on recognised templates: Manny, MetaHuman, Mixamo, etc.)
   or define manually:

| Chain | Start -> end (Manny names) | Goal |
|---|---|---|
| Root | root -> root | - |
| Spine | spine_01 -> spine_05 | - |
| Neck | neck_01 -> neck_02 | - |
| Head | head -> head | - |
| LeftClavicle | clavicle_l -> clavicle_l | - |
| LeftArm | upperarm_l -> hand_l | LeftHandIK (optional) |
| LeftThumb | thumb_01_l -> thumb_03_l | - |
| LeftIndexMetacarpal (opt.) | index_metacarpal_l | - |
| LeftIndex | index_01_l -> index_03_l | - |
| LeftMiddle / Ring / Pinky | *_01_l -> *_03_l | - |
| LeftLeg | thigh_l -> ball_l (or foot_l) | LeftFootIK |
| (mirror for Right) | | |

3. **Set Retarget Root** on `pelvis` (right-click bone). Mixamo: `mixamorig:Hips`.
4. **IK**: Auto-create Full Body IK (or add a Full Body IK solver), start bone `pelvis`,
   goals on `foot_l`/`foot_r` (and `hand_l`/`hand_r` if needed), connect goals to the solver,
   assign goals to the leg/arm chains. Bone settings: increase pelvis/spine rotation stiffness
   so feet goals don't bend the spine.
5. Exclude twist bones, IK bones and helper bones from chains.

## 3. IK Retargeter setup

1. Create IK Retargeter; set Source IK Rig + mesh and Target IK Rig + mesh.
2. **5.6+**: click **Add Default Ops** (Pelvis Motion, FK Chains, IK Chains, Run IK Rig,
   Root Motion) `[D]`. Add Pin Bone / Floor Constraint / Speed Planting / Stride Warping /
   Curve Remap as needed. Ops can be reordered, disabled, nested in sub-stacks.
3. **Chain mapping**: Auto-map (Fuzzy / Exact). Fix unmapped or wrong chains. Unmapped target
   chains stay in the retarget pose.
4. **Retarget pose** (Edit Pose mode): Auto Align All (chain-to-chain), then fix by hand:
   - arms: match T vs A (rotate upperarm on the target or create a separate retarget pose
     on whichever side differs);
   - fingers: both flat, thumbs ~45 deg, same curl;
   - spine/neck: same uprightness; clavicles level;
   - feet: forward, flat; **Snap to Ground** for the target.
5. **Pelvis** (Root settings / Pelvis Motion op): translation globally scaled (height ratio);
   scale horizontal/vertical 1.0; offsets 0. Use "blend to source" only for special cases.
6. **FK chain settings**:

| Field | Typical |
|---|---|
| Rotation mode | Interpolated (different joint counts); One to One (same counts, aligned); Match Chain / Match Scaled Chain for special cases; None to leave the chain in retarget pose |
| Rotation alpha | 1.0 |
| Translation mode | None for limbs/spine; Globally Scaled for pelvis/root; Absolute only for same-size skeletons |
| Pole vector matching | Match for arms/legs if knees/elbows twist; alpha 0.5-1.0 |

7. **IK chain settings** (legs): IK enabled, blend to source 0, static offset 0, extension 1.0
   (reduce to 0.95-0.98 to avoid hyper-extended knees on taller targets) `[S]`.
8. **Speed planting**: requires per-foot speed curves on source clips (add with an animation
   modifier); speed threshold ~15, unplant stiffness ~250, critical damping 1 (5.x defaults,
   `[V]`).
9. **Root motion**: Root Motion op; source root -> target root; if source has no root,
   "generate from target pelvis", height source snap-to-ground `[D]`.
10. **Pin Bone op**: copy `foot_l` -> `ik_foot_l`, `foot_r` -> `ik_foot_r`, `hand_*` ->
    `ik_hand_*`, so IK bones are valid in the output (use "rotate only" or full copy per need).
11. **Curve Remap op**: rename curves (e.g. ARKit names -> MetaHuman CTRL names) if the
    target expects different curve names.

## 4. Fingers

- Make the fingers on both retarget poses straight and spread equally; thumb rotated ~45 deg
  from the index (Rokoko's guideline too) `[D]`.
- Map metacarpals as their own chains when both sides have them; otherwise leave the target's
  metacarpal chain unmapped (stays in pose) and start the finger chain at `*_01`.
- Use One to One when joint counts match and poses are aligned; Interpolated otherwise.
- Test on a fist and a spread hand: curl direction and range must match; no finger crossing.
- Optical finger data is noisy - consider retargeting fingers then replacing with a keyed or
  pose-library layer (character-animation skill).

## 5. Scale and proportions

- Height ratio = target pelvis height / source pelvis height. Globally scaled pelvis
  translation multiplies horizontal travel and bob by it; stride stays proportional.
- Leg IK goals keep feet on the floor when leg proportions differ.
- Arm length differences: hands won't meet on claps/folded arms. Options: IK hand goals with
  blend-to-source for contact moments (keyed via override set or a separate retargeter), or a
  Control Rig additive fix pass.
- Wide/heavy target bodies: upper arms penetrate the torso - widen arm angle with a pose
  offset (retarget pose rotate clavicle/upperarm 2-6 deg out) and check.
- Very different proportions (child, giant): expect to polish; motion reads differently at
  different scales (timing scales roughly with sqrt(height) for natural pendular motion).

## 6. Foot locking options (best to simplest)

1. Source clean (contacts already locked in cleanup) + leg IK in retargeter.
2. Speed Planting (curves) for locomotion.
3. Floor Constraint op (5.6+) to stop penetration.
4. Runtime: Foot Placement / Leg IK node or Control Rig in the AnimBP.
5. Sequencer: Layered Control Rig with IK feet pinned for shots.

## 7. Additive vs full-body clips

- Additive clips store deltas; retargeting deltas through chains with different rest poses is
  wrong. Retarget the full (non-additive) source, then mark it additive on the target with the
  equivalent base pose. 5.6+ batch inputs have a `retain_additive_flags` field `[D]`.
- Partial-body clips (upper body only): retarget full, then use them via layered blend per bone.

## 8. Runtime retargeting

- AnimBP node **Retarget Pose From Mesh**: source mesh component (hidden Manny driven by the
  game AnimBP) -> visible target (MetaHuman). Use when many body types share one animation set
  (Game Animation Sample pattern) `[D]`.
- Cost: one extra AnimBP + retarget per character per frame; for many NPCs prefer offline
  retargeted assets.
- MetaHuman face follows via Leader Pose; don't retarget the face skeleton for body clips.

## 9. MetaHuman face retargeting

- Face clips are curves; transfer between MetaHumans directly (same curve set).
- ARKit (52) sources -> `mh_arkit_mapping_pose` / Live Link; or Curve Remap.
- Other face rigs -> remap to `CTRL_expressions_*` names with a mapping table; RigLogic does
  the rest. Don't bake face joints from another rig.
