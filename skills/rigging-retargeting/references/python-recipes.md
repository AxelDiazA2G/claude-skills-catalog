# Unreal Python recipes (reference code)

**Verify in your engine version.** Every function below exists in Epic's Python API docs for
recent 5.x releases, but signatures and class names change (5.6 rebuilt the retargeter into
an op stack; `duplicate_and_retarget` is deprecated in favour of `run_batch_retarget`).
Before running, check with `help(unreal.IKRetargeterController)`,
`help(unreal.IKRigController)`, `help(unreal.IKRetargetBatchOperation)` in the editor's
Python console (Output Log -> Python). Run in your own editor session, on a copy of the
project or under source control. Do not point these at shared automation workers.

Enable plugins: **IK Rig** (default on in UE5), **Python Editor Script Plugin**,
**Editor Scripting Utilities**.

## 0. Helpers

```python
import unreal

asset_tools = unreal.AssetToolsHelpers.get_asset_tools()
eas = unreal.get_editor_subsystem(unreal.EditorAssetSubsystem)
registry = unreal.AssetRegistryHelpers.get_asset_registry()

def load(path):
    a = unreal.load_asset(path)
    if a is None:
        raise RuntimeError(f"Asset not found: {path}")
    return a

def asset_datas(paths):
    """AssetData list for the batch API."""
    return [eas.find_asset_data(p) for p in paths]

def anims_in_folder(folder, recursive=True):
    """All AnimSequence assets under a content folder."""
    flt = unreal.ARFilter(package_paths=[folder], recursive_paths=recursive,
                          class_paths=[unreal.TopLevelAssetPath("/Script/Engine", "AnimSequence")])
    return list(registry.get_assets(flt))   # class_paths is 5.1+; older: class_names=["AnimSequence"]
```

## 1. List a skeletal mesh's bones `[V]`

```python
def list_bones(mesh_path):
    mesh = load(mesh_path)
    comp = unreal.SkeletalMeshComponent()            # transient component, not spawned
    comp.set_skeletal_mesh_asset(mesh)               # older: comp.set_skeletal_mesh(mesh)
    names = [str(comp.get_bone_name(i)) for i in range(comp.get_num_bones())]
    parents = {n: str(comp.get_parent_bone(n)) for n in names}
    return names, parents

names, parents = list_bones("/Game/Characters/Mannequins/Meshes/SKM_Manny_Simple")
print(len(names), names[:12])
```
If the transient component returns 0 bones in your version, open the IK Rig editor instead
or spawn a SkeletalMeshActor in a scratch level.

## 2. Create an IK Rig (auto chains + auto FBIK)

```python
def make_ik_rig(name, folder, mesh_path, pelvis="pelvis"):
    rig = asset_tools.create_asset(name, folder, unreal.IKRigDefinition,
                                   unreal.IKRigDefinitionFactory())
    c = unreal.IKRigController.get_controller(rig)
    c.set_skeletal_mesh(load(mesh_path))
    ok_chains = c.apply_auto_generated_retarget_definition()   # known templates only
    ok_ik = c.apply_auto_fbik()                                  # known templates only
    if not ok_chains:
        c.set_retarget_root(pelvis)
    eas.save_loaded_asset(rig)
    return rig, ok_chains, ok_ik

rig, auto_ok, ik_ok = make_ik_rig("IK_Source", "/Game/Retarget",
                                  "/Game/Mocap/Source/SK_Source")
print("auto chains:", auto_ok, "auto FBIK:", ik_ok)
```

### 2b. Manual chains (e.g. Mixamo) `[V]`

```python
MIXAMO = "mixamorig:"
CHAINS = [  # (chain, start, end, goal)
    ("Spine", "Spine", "Spine2", ""),
    ("Neck", "Neck", "Neck", ""),
    ("Head", "Head", "Head", ""),
    ("LeftClavicle", "LeftShoulder", "LeftShoulder", ""),
    ("LeftArm", "LeftArm", "LeftHand", ""),
    ("LeftThumb", "LeftHandThumb1", "LeftHandThumb3", ""),
    ("LeftIndex", "LeftHandIndex1", "LeftHandIndex3", ""),
    ("LeftMiddle", "LeftHandMiddle1", "LeftHandMiddle3", ""),
    ("LeftRing", "LeftHandRing1", "LeftHandRing3", ""),
    ("LeftPinky", "LeftHandPinky1", "LeftHandPinky3", ""),
    ("LeftLeg", "LeftUpLeg", "LeftToeBase", "LeftFootIK"),
]
CHAINS += [(n.replace("Left", "Right"), s.replace("Left", "Right"),
            e.replace("Left", "Right"), g.replace("Left", "Right")) for n, s, e, g in CHAINS
           if "Left" in n]

def build_manual_rig(rig, prefix=MIXAMO, pelvis="Hips"):
    c = unreal.IKRigController.get_controller(rig)
    c.set_retarget_root(prefix + pelvis)
    # Goals for legs (solver added in 2c)
    c.add_new_goal("LeftFootIK", prefix + "LeftFoot")
    c.add_new_goal("RightFootIK", prefix + "RightFoot")
    for name, start, end, goal in CHAINS:
        c.add_retarget_chain(name, prefix + start, prefix + end, goal)
    eas.save_loaded_asset(rig)
```

### 2c. Add a Full Body IK solver manually `[V]`

Solver types changed in 5.6 (struct-based solvers). Prefer `apply_auto_fbik()`; otherwise:
```python
c = unreal.IKRigController.get_controller(rig)
# 5.4-5.5: solver UObject class; 5.6+: check help(unreal.IKRigController.add_solver)
idx = c.add_solver(unreal.IKRigFBIKSolver)          # class name varies; verify
c.set_start_bone("mixamorig:Hips", idx)              # older: set_root_bone (deprecated)
for g in ("LeftFootIK", "RightFootIK"):
    c.connect_goal_to_solver(g, idx)
```

## 3. Create an IK Retargeter

```python
def make_retargeter(name, folder, src_rig, tgt_rig, src_mesh_path, tgt_mesh_path):
    rtg = asset_tools.create_asset(name, folder, unreal.IKRetargeter,
                                   unreal.IKRetargetFactory())
    c = unreal.IKRetargeterController.get_controller(rtg)
    S, T = unreal.RetargetSourceOrTarget.SOURCE, unreal.RetargetSourceOrTarget.TARGET
    c.set_ik_rig(S, src_rig)
    c.set_ik_rig(T, tgt_rig)
    c.set_preview_mesh(S, load(src_mesh_path))
    c.set_preview_mesh(T, load(tgt_mesh_path))

    if hasattr(c, "add_default_ops"):                 # 5.6+ op stack
        c.add_default_ops()                           # Pelvis, FK, IK, Run IK Rig, Root Motion
        c.assign_ik_rig_to_all_ops(S, src_rig)
        c.assign_ik_rig_to_all_ops(T, tgt_rig)

    c.auto_map_chains(unreal.AutoMapChainType.FUZZY, True)   # force remap
    c.auto_align_all_bones(T)                                 # align target retarget pose
    eas.save_loaded_asset(rtg)
    return rtg

rtg = make_retargeter("RTG_Source_to_MH", "/Game/Retarget",
                      load("/Game/Retarget/IK_Source"),
                      load("/Game/MetaHumans/Common/Common/IK_MetaHuman"),   # path varies
                      "/Game/Mocap/Source/SK_Source",
                      "/Game/MetaHumans/Common/Male/Medium/NormalWeight/Body/m_med_nrw_body")
```

### 3b. Inspect / fix mapping and ops

```python
c = unreal.IKRetargeterController.get_controller(rtg)
for tgt_chain in ["Spine", "LeftArm", "LeftIndex", "LeftLeg"]:
    print(tgt_chain, "<-", c.get_source_chain(tgt_chain))
c.set_source_chain("LeftIndex", "LeftIndex")        # (source_chain, target_chain)

if hasattr(c, "get_num_retarget_ops"):
    for i in range(c.get_num_retarget_ops()):
        print(i, c.get_op_name(i), c.get_retarget_op_enabled(i))
```

### 3c. Root motion and IK bone ops (5.4-5.5 style shown in Epic's guide) `[V]`

```python
idx = c.add_retarget_op(unreal.RootMotionGeneratorOp)   # 5.6+: Root Motion op is a default op
idx = c.add_retarget_op(unreal.PinBoneOp)               # copy foot -> ik_foot etc.
idx = c.add_retarget_op(unreal.CurveRemapOp)
# Configure op properties in the editor, or via the op object/controller:
#   5.4-5.5: c.get_retarget_op_at_index(idx).set_editor_property(...)
#   5.6+:    c.get_op_controller(idx) -> typed op controller (inspect with help())
```

### 3d. Retarget pose tweaks

```python
T = unreal.RetargetSourceOrTarget.TARGET
c.create_retarget_pose("TPose_fix", T)
c.set_current_retarget_pose("TPose_fix", T)
# rotate target upper arms down/up to match a T- or A-pose source (degrees -> quat)
rot = unreal.Rotator(roll=0.0, pitch=0.0, yaw=0.0)
c.set_rotation_offset_for_retarget_pose_bone("upperarm_l", rot.quaternion(), T)
c.snap_bone_to_ground("ball_l", T)            # 5.x API name; verify
eas.save_loaded_asset(rtg)
```
Work out the needed offset in the editor first (Edit Pose mode), then script it for the batch.

## 4. Batch retarget (version-aware)

```python
def batch_retarget(anim_paths, src_mesh_path, tgt_mesh_path, rtg_path,
                   target_folder="/Game/Retargeted", prefix="", suffix="_MH"):
    assets = asset_datas(anim_paths)
    src, tgt, rtg = load(src_mesh_path), load(tgt_mesh_path), load(rtg_path)
    B = unreal.IKRetargetBatchOperation

    if hasattr(B, "run_batch_retarget"):                      # newer API (struct inputs)
        inp = unreal.IKRetargetBatchOperationInputs()
        inp.set_editor_property("assets_to_retarget", assets)
        inp.set_editor_property("source_mesh", src)
        inp.set_editor_property("target_mesh", tgt)
        inp.set_editor_property("ik_retarget_asset", rtg)
        inp.set_editor_property("prefix", prefix)
        inp.set_editor_property("suffix", suffix)
        inp.set_editor_property("target_path", target_folder)
        inp.set_editor_property("use_source_path", False)
        inp.set_editor_property("include_referenced_assets", True)
        inp.set_editor_property("overwrite_existing_files", False)
        inp.set_editor_property("retain_additive_flags", True)
        return B.run_batch_retarget(inp)

    # 5.4-5.5: positional core args + keywords (newer builds add target_path etc.)
    try:
        return B.duplicate_and_retarget(assets, src, tgt, rtg,
                                        search="", replace="", prefix=prefix, suffix=suffix,
                                        target_path=target_folder, use_source_path=False,
                                        include_referenced_assets=True,
                                        overwrite_existing_files=False)
    except TypeError:   # older signature without target_path/overwrite
        return B.duplicate_and_retarget(assets, src, tgt, rtg, "", "", prefix, suffix, True)

new_assets = batch_retarget(
    [str(a.package_name) for a in anims_in_folder("/Game/Mocap/Raw")],
    "/Game/Mocap/Source/SK_Source",
    "/Game/MetaHumans/Common/Male/Medium/NormalWeight/Body/m_med_nrw_body",
    "/Game/Retarget/RTG_Source_to_MH")
print(len(new_assets), "retargeted")
```
Note: in the older signature, new assets are created next to the source (search/replace,
prefix/suffix rename them); move them afterwards with `eas.rename_asset(old, new)`.

## 5. Import FBX animation (pre-Interchange path) `[V]`

UE 5.5+ routes FBX through **Interchange** by default; `FbxImportUI` options may be ignored.
Either use the Interchange pipeline asset settings, or (testing only) disable Interchange FBX
import (`Interchange.FeatureFlags.Import.FBX 0` console variable) - verify in your version.

```python
def import_fbx_anim(fbx_path, dest, skeleton_path, scale=1.0):
    task = unreal.AssetImportTask()
    task.filename = fbx_path
    task.destination_path = dest
    task.automated = True
    task.replace_existing = True
    task.save = True

    ui = unreal.FbxImportUI()
    ui.import_mesh = False
    ui.import_animations = True
    ui.import_as_skeletal = True
    ui.mesh_type_to_import = unreal.FBXImportType.FBXIT_ANIMATION
    ui.skeleton = load(skeleton_path)
    ad = ui.anim_sequence_import_data
    ad.set_editor_property("import_uniform_scale", scale)
    ad.set_editor_property("animation_length",
                           unreal.FBXAnimationLengthImportType.FBXALIT_EXPORTED_TIME)
    ad.set_editor_property("remove_redundant_keys", False)
    task.options = ui
    asset_tools.import_asset_tasks([task])
    return task.get_editor_property("imported_object_paths")
```
To import the **source character** first, set `import_mesh=True`,
`mesh_type_to_import=FBXIT_SKELETAL_MESH`, `skeleton=None` (creates a new Skeleton). An FBX
with only joints and no mesh will not create a Skeleton: bind a proxy mesh in Blender first
(`external-mocap-import.md`).

## 6. Post-retarget fixes

```python
# new_assets from batch_retarget() is a list of AssetData (check type in your version)
new_paths = [str(a.package_name) if hasattr(a, "package_name") else a.get_path_name()
             for a in new_assets]

# Enable root motion on clips that have a moving root
for p in new_paths:
    seq = load(p)
    seq.set_editor_property("enable_root_motion", True)
    seq.set_editor_property("root_motion_root_lock", unreal.RootMotionRootLock.REF_POSE)
    eas.save_loaded_asset(seq)

# Re-apply animation modifiers (Distance Curve, foot-speed curves) after retargeting:
# stride and speed change with proportions, so curves copied from the source are wrong.
# Content Browser: select clips -> Animation Modifiers -> Add/Apply. Scripted application
# exists via the AnimationModifier API but differs by version: inspect
# help(unreal.AnimationModifier) before automating.
```

## 7. Runtime: MetaHuman driven from Manny (setup notes)

1. Hidden Manny skeletal mesh component runs the game AnimBP.
2. MetaHuman body AnimBP uses **Retarget Pose From Mesh** with the IK Retargeter
   (Manny -> MetaHuman body type) and source = the hidden Manny component.
3. Face and clothing follow the body via Leader Pose.
This is the Game Animation Sample pattern; check its blueprints for current asset names.
