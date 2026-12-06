---
name: rigging-retargeting
description: "Production rules and reference code for skeletons, rigs and retargeting of CG humans in Unreal Engine 5.4-5.8 and Blender. Covers UE5 Manny and MetaHuman skeletons (bone names, root/pelvis, root motion, ik_foot/ik_hand bones, helper bones), MetaHuman rig structure (MetaHuman_ControlRig, Face_ControlBoard_CtrlRig, CTRL_expressions curves, RigLogic/DNA, LODs, leader pose), IK Rig and IK Retargeter (chains, retarget root, chain mapping, retarget pose alignment, FK/IK settings, the 5.6+ op stack), batch retargeting in Python (IKRetargetBatchOperation, IKRigController, IKRetargeterController), importing BVH/FBX mocap (CMU, Mixamo, Rokoko, Xsens) onto Manny or MetaHumans, Blender pipelines (BVH import, Rokoko retarget, Auto-Rig Pro Remap, FBX export), finger retargeting, scale/proportion differences, foot locking, additive vs full-body clips, and verification. Use when setting up or debugging retargeting (hunched spine, clawed fingers, sliding or floating feet, wrong scale, missing root motion, IK bones at origin, A-pose vs T-pose), moving animation between skeletons, scripting batch retargets, or reviewing rig naming. Pairs with character-animation and ue-animation-system."
user-invocable: true
metadata:
  tags: [rigging, retargeting, ik-rig, ik-retargeter, metahuman, manny, skeleton, mocap-import, bvh, fbx, mixamo, cmu, rokoko, blender, auto-rig-pro, python, unreal]
  version: 1.0.0
  updated: 2026-10-11
  engine: "5.4-5.8 (verify per version)"
---

# Rigging and retargeting

Retargeting transfers **rotations** along matched **chains** between skeletons whose rest
poses have been **aligned**, then fixes **translation** (pelvis/root scale) and **contacts**
(feet/hands IK). Nearly every bad retarget is one of: unaligned retarget pose, wrong chain
map, wrong pelvis translation scale, or no IK on the feet.

**Labels**: `[D]` Epic/vendor documentation (checked, see `references/sources.md`);
`[S]` common production practice; `[V]` code or setting that changes between engine versions:
**verify in your engine version** with `help(unreal.<Class>)` before running.

**Engine boundary**: these are offline asset operations. Run scripts in an editor session you
own; never against a shared render/automation worker (e.g. a service listening on port 8010).

## Procedure

1. **Identify both skeletons.** List bones, rest pose (T or A), units, up-axis, root bone,
   finger joint count, metacarpals, twist bones. Use `references/skeleton-standards.md`.
2. **Fix the source before Unreal** if needed: BVH -> FBX via Blender, add a `root` bone for
   root motion (Mixamo/CMU), apply scale, bind a proxy mesh if the FBX has no mesh.
   See `references/external-mocap-import.md`.
3. **Import** the source character (mesh + skeleton) and its animations at real scale
   (adult ~165-185 cm tall in UE units = cm).
4. **IK Rig per skeleton**: set Retarget Root = pelvis/hips; define chains (auto-generate
   for known templates); add a Full Body IK solver with foot (and optionally hand) goals.
5. **IK Retargeter**: assign source/target rigs and preview meshes; on 5.6+ add default
   ops; auto-map chains; **align retarget poses** (auto-align, then fix fingers, shoulders,
   spine by eye); set pelvis translation scaling; enable IK on legs.
6. **Test on 4 clips**: walk (contacts), idle (posture), arm raise/clap (shoulders, hands
   meeting), fist/open hand (fingers). Fix, re-test.
7. **Batch retarget** in Python (`references/python-recipes.md`), naming/foldering consistently.
8. **Post-fix**: regenerate distance/foot-speed curves, fix IK bones, root motion,
   additive flags.
9. **Verify** with the checklist below; record retarget settings next to the assets.

## Skeleton standards (summary)

| Skeleton | Root | Spine/neck | Fingers | Notes |
|---|---|---|---|---|
| UE5 Manny/Quinn | `root` (ground, at origin) | `pelvis`, `spine_01`-`spine_05`, `neck_01`, `neck_02`, `head` | `*_metacarpal_*` + 3 joints (`index_01_l`..`03`), thumb 3 joints | IK bones `ik_foot_root/l/r`, `ik_hand_root`, `ik_hand_gun`, `ik_hand_l/r`; twist bones on arms/legs `[D]`/`[S]` |
| MetaHuman body (`metahuman_base_skel`) | `root` | Same core names as Manny | Same | Same core hierarchy as Manny + many corrective/helper bones (`clavicle_pec`, `spine_04_latissimus`, `upperarm_correctiveRoot`...) driven by post-process RBF; different rest pose (spine, shoulders, finger curl) and 18 body proportions `[D]` |
| MetaHuman face (`Face_Archetype_Skeleton`) | follows body `neck_01`/`neck_02`/`head` | `FACIAL_C_FacialRoot` and hundreds of `FACIAL_*` joints | n/a | Driven by RigLogic from `CTRL_expressions_*` curves `[D]` |
| UE4 Mannequin | `root` | `spine_01`-`03`, `neck_01` | 3 joints, no metacarpals | Retarget via RTG_UE4Manny_UE5Manny `[D]` |
| Mixamo | none (`mixamorig:Hips` is top) | `Spine`, `Spine1`, `Spine2`, `Neck`, `Head` | 3 joints + end, no metacarpals | `mixamorig:` prefix (sometimes `mixamorig1:`); T-pose; add root for root motion `[S]` |
| CMU (cgspeed BVH) | `Hips` | `LowerBack`, `Spine`, `Spine1`, `Neck`, `Neck1`, `Head` | `LeftHand`, `LeftFingerBase`, `LeftHandIndex1`, `LThumb` (minimal) | 120 fps typical, non-metric units: read the header and measure `[S]` |
| Rokoko / Xsens exports | `Hips` or `Reference` | Vendor names | Full hands with gloves | Built-in Blender/UE presets exist `[D]` |

Full bone lists, MetaHuman rig structure and LODs: `references/skeleton-standards.md`.

## MetaHuman rig structure (summary)

| Part | Asset | Role |
|---|---|---|
| Body skeleton | `metahuman_base_skel` | Body animation target; 18 body types (gender x height srt/med/tal x weight unw/nrw/ovw) |
| Body control rig | `MetaHuman_ControlRig` | Sequencer animation; has backwards solve (bake/layer mocap) |
| Body post-process | Body post-process ABP (RBF correctives, helper bones) | Do not animate helper bones directly |
| Face skeleton | `Face_Archetype_Skeleton` | Face animation target (curves, not bone keys) |
| Face control rig | `Face_ControlBoard_CtrlRig` | Face board; outputs `CTRL_expressions_*` curves |
| Face solver | RigLogic (DNA) in the face post-process ABP | Curves -> joints + blendshapes (+ wrinkle maps); neck RBF with 37 poses -> 18 correctives `[D]` |
| ARKit/Live Link mapping | `mh_arkit_mapping_pose` pose asset | 52 ARKit curves -> MetaHuman controls |
| Attachment | Face/clothes follow body via Leader Pose / Copy Pose From Mesh | Retarget body only; face follows |

## Retargeting in Unreal: 5.4-5.5 vs 5.6+

| Concept | 5.4-5.5 | 5.6+ (op stack) `[D]` |
|---|---|---|
| Pelvis/root | Root settings (Root phase) | **Pelvis Motion** op (custom pelvis per side, no IK Rig needed) |
| FK rotations | Chain settings FK section | **FK Chains** op |
| IK | Chain IK settings + global IK toggle | **IK Chains** op + **Run IK Rig** (IK solve) op |
| Root motion | Root Motion Generator op | **Root Motion** op |
| Stride warping | Global settings warping | **Stride Warping** op |
| Extras | Pin Bone, Curve Remap ops | Pin Bone, Curve Remap, Floor Constraint, Speed Planting, Filter Bone, Scale Source, Offset IK Goals, Align Pole Vector |
| Default stack | n/a | "Add Default Ops": Pelvis Motion, FK Chains, IK Chains, Run IK Rig, Root Motion |
| Overrides | n/a | Override sets (per-asset setting variants) |
| Batch API | `duplicate_and_retarget(...)` | `run_batch_retarget(IKRetargetBatchOperationInputs)`; old function deprecated |
| Profiling | n/a | 5.7: per-op profiling and per-op LOD threshold (third-party docs) |

Step-by-step UI and settings: `references/ue-retargeting.md`.

## Key settings (start here, then tune)

| Setting | Value | Why |
|---|---|---|
| Retarget root | `pelvis` / `Hips` on both rigs | Pelvis carries translation |
| Pelvis translation | Globally scaled (by height ratio); vertical scale 1.0, horizontal 1.0 | Keeps stride proportional to the target's leg length |
| Root bone | Source root -> target root; generate root motion from target pelvis when source has no root | Root motion survives the retarget |
| Spine chain FK | Interpolated rotation, translation None | Different joint counts (3 vs 5) |
| Arms FK | Interpolated (or One-to-One if rest poses match) | |
| Legs | FK + IK enabled, goal at foot (ankle), ball on ground | Locks feet, removes sliding from proportion changes |
| Fingers | One chain per finger (+ metacarpals separate); One-to-One or Interpolated | Joint counts usually match (3) |
| Head/neck | Interpolated | 1 vs 2 neck bones |
| IK "blend to source" | 0 for feet; 0.3-1.0 for hands only when hands must hit the same world spot | Prop contact vs proportional gestures |
| Speed planting | On for locomotion with foot-speed curves | Holds feet when below speed threshold |

## Retarget pose alignment rules `[S]`

- Make both rest poses match **before** retargeting: same arm angle (T vs A), same elbow
  bend, same finger curl, same spine curve. A-pose MetaHuman vs T-pose Mixamo: rotate the
  target's upperarms down to match the source, or create a T-pose retarget pose on the target.
- Use Auto Align (chain-to-chain) first; then manually fix: clavicles, thumbs (~45 deg from
  the index), finger curl to flat, spine straightness, feet pointing forward.
- Snap the target's feet to the ground in the retarget pose; check pelvis height.
- Never edit the skeleton's reference pose to fix a retarget - edit the retarget pose.

## Common problems -> fix

| Symptom | Likely cause | Fix |
|---|---|---|
| Hunched spine / shoulders up | Rest pose mismatch (MetaHuman vs Manny spine/shoulders) | Align spine and clavicles in retarget pose |
| Clawed or broken fingers | Finger curl differs in rest pose; chains start at wrong bone | Flatten both rest poses; map metacarpals separately; thumb 45 deg |
| Feet slide / float | No leg IK; pelvis not scaled; ball not on floor | Enable leg IK goals; globally scaled pelvis; snap feet to floor |
| Character too big/small, moves too far | Unit scale (BVH/Blender) | Fix import scale; check height in cm |
| No root motion | Source has no root (Mixamo/CMU) | Add root in Blender or generate root motion from target pelvis |
| ik_foot/ik_hand bones at origin | IK bones not in source | Pin Bone op (copy foot -> ik_foot) or Copy Bone in AnimBP/Control Rig |
| Arms through body on a wider target | Proportion difference | IK hands with offset, or additive fix layer; pose-space corrective |
| Twisted forearms | Twist bones unmapped or source has none | Leave twist bones out of chains; let post-process/twist corrective drive them |
| Additive clip broken after retarget | Retargeted the delta | Retarget the full pose, re-create additive on target |
| Distance matching broken | Curves not rescaled | Re-run Distance Curve modifier on target clips |

## Verification checklist

Geometry and scale
- [ ] Target height correct (cm) and root at the floor at frame 0
- [ ] Retarget poses visually match (overlay): arms, spine, fingers, feet

Contacts
- [ ] Feet planted: slide < 0.5 cm per contact on walk/idle tests
- [ ] No floor penetration > 0.5 cm, no float in contact
- [ ] Hands meet on a clap/fold test (distance within 2 cm of source intent)

Joints
- [ ] No knee/elbow hyper-extension (> 5 deg) introduced by the retarget
- [ ] Fingers curl in the same direction and range as the source on a fist test
- [ ] Spine/neck have no 1-frame pops; twist bones look natural

Data
- [ ] Frame count and length identical to source
- [ ] Root motion distance = source distance x height ratio (±5 %) when globally scaled
- [ ] Curves present (face, distance, foot speed) and remapped/regenerated
- [ ] Additive flags preserved or rebuilt; IK bones animated
- [ ] Notifies/sync markers carried across (duplicate-based retarget keeps them)

Automated checks and scripts: `references/verification.md`.

## References

- `references/skeleton-standards.md` - bone names, IK bones, root motion, MetaHuman rig/LODs
- `references/ue-retargeting.md` - IK Rig/Retargeter UI steps, chain settings, ops, MetaHuman targets, fingers, foot locking
- `references/python-recipes.md` - Unreal Python: create IK Rigs/Retargeters, batch retarget, import, inspect `[V]`
- `references/external-mocap-import.md` - BVH/FBX from CMU, Mixamo, Rokoko, Xsens; Blender pipelines
- `references/verification.md` - automated verification scripts and review protocol
- `references/sources.md` - citations and URLs

Related skills: **character-animation** (cleanup, layering, motion quality QC),
**on-camera-performance** (face/eyes/lip sync), **ue-animation-system** (runtime AnimBP C++,
root motion, montages), **ue-sequencer-cinematics** (Sequencer, baking, rendering).
