# Sources

"Checked" = confirmed against the page (or an official listing/summary of it) during research
on 2026-10-11. Epic's docs default to the latest engine version (5.8 at time of writing);
switch the version selector for 5.4-5.7.

## Epic: IK Rig, IK Retargeter, Python

- Using Python to create and edit IK Retargeter assets (examples: create_asset with
  IKRetargetFactory, set_ik_rig, set_preview_mesh, auto_map_chains FUZZY, auto_align_all_bones,
  add_retarget_op CurveRemapOp/PinBoneOp/RootMotionGeneratorOp, duplicate_and_retarget):
  https://dev.epicgames.com/documentation/en-us/unreal-engine/using-python-to-create-and-edit-ik-retargeter-assets-in-unreal-engine (Checked.)
- IKRetargeterController Python API (add_default_ops, assign_ik_rig_to_all_ops, op stack
  methods, override sets, retarget poses, snap_bone_to_ground):
  https://dev.epicgames.com/documentation/en-us/unreal-engine/python-api/class/IKRetargeterController (Checked.)
- IKRigController Python API (set_skeletal_mesh, add_retarget_chain, set_retarget_root,
  add_solver, add_new_goal, connect_goal_to_solver, apply_auto_generated_retarget_definition,
  apply_auto_fbik, set_start_bone):
  https://dev.epicgames.com/documentation/en-us/unreal-engine/python-api/class/IKRigController (Checked.)
- IKRetargetBatchOperation (duplicate_and_retarget; deprecated in favour of run_batch_retarget):
  https://dev.epicgames.com/documentation/en-us/unreal-engine/python-api/class/IKRetargetBatchOperation
  and C++ https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/IKRigEditor/UIKRetargetBatchOperation/RunBatchRetarget (Checked.)
- IKRetargetBatchOperationInputs fields (assets_to_retarget, source_mesh, target_mesh,
  ik_retarget_asset, override_set_names, search, replace, prefix, suffix, target_path,
  use_source_path, include_referenced_assets, overwrite_existing_files, retain_additive_flags):
  https://dev.epicgames.com/documentation/en-us/unreal-engine/python-api/class/IKRetargetBatchOperationInputs (Checked.)
- Retargeting Operation Stack (5.6+ ops; default ops Pelvis Motion, FK Chains, IK Chains,
  IK solve, Root Motion; Pelvis Motion replaces Root phase):
  https://dev.epicgames.com/documentation/unreal-engine/retargeting-operation-stack-in-unreal-engine (Checked via API/summary.)
- IK Retargeter class API (deprecated 5.6-refactor fields):
  https://dev.epicgames.com/documentation/en-us/unreal-engine/python-api/class/IKRetargeter (Checked.)
- Auto Retargeting (Retarget Animation Assets dialog, Auto Generate Retargeter):
  https://dev.epicgames.com/documentation/unreal-engine/auto-retargeting-in-unreal-engine (Checked.)
- UNAmedia notes on 5.7 retargeter (per-op profiling, per-op LOD threshold) - third party:
  https://docs.unamedia.com/ue5-mixamo/ue5-runtime-retargeting (Checked.)

## Epic: MetaHuman

- MetaHuman DNA, rig definition and RigLogic (body helper bones list, LODs, expressions):
  https://dev.epicgames.com/documentation/metahuman/metahuman-dna-rig-definition-and-rig-operation (Checked.)
- MetaHuman Standards: control curves (CTRL_expressions_*), MHA-driven curve index:
  https://dev.epicgames.com/documentation/metahuman/mh-standards-docs ;
  https://dev.epicgames.com/documentation/metahuman/mh-standards-docs/mha_index (Checked.)
- Neck RBF (3 inputs, 37 poses, 18 correctives):
  https://dev.epicgames.com/documentation/metahuman/updating-neck-rbf-setup-tool-drivers-for-expression-editor (Checked via summary.)
- The tech behind MetaHuman Creator face rigs / RigLogic white paper:
  https://www.metahuman.com/learning/the-tech-behind-metahuman-creator-face-rigs (Checked.)
- Retarget MetaHuman Creator animation (RTG for body; auto-generate for face):
  https://dev.epicgames.com/documentation/metahuman/retarget-metahuman-creator-animation (Checked, JA version.)
- Runtime retargeting (Retarget Pose From Mesh, RTG_UEFN_to_MetaHuman_nrw):
  https://dev.epicgames.com/documentation/metahuman/runtime-retargeting (Checked.)
- MetaHuman Animator: https://dev.epicgames.com/documentation/metahuman/metahuman-animator (Checked.)
- Mannequins pack ("same skeleton and Control Rig as MetaHumans"):
  https://docs.unrealengine.com/marketplace/en-US/product/mannequins-asset-pack (Checked via summary.)
- Forum: MetaHuman 5.8 vs Manny skeleton (version differences):
  https://forums.unrealengine.com/t/metahuman-5-8-vs-manny-skeleton/2734213
- Poly Hammer DNA/RigLogic terminology (OpenRigLogic, curve setup in UE):
  https://docs.polyhammer.com/character-dna/terminology ; https://docs.polyhammer.com/character-dna/unreal-configuration

## Mocap sources and tools

- CMU Graphics Lab Motion Capture Database: http://mocap.cs.cmu.edu/ ; cgspeed BVH
  conversion mirror and notes: https://github.com/Shriinivas/cmubvh (Checked.)
- Rokoko: Retarget an animation in Blender:
  https://support.rokoko.com/hc/en-us/articles/4410463481489-Retarget-an-animation-in-Blender (Checked.)
- Rokoko: UE 5.4 and prior - retarget a Rokoko animation to a MetaHuman (IK_MetaHuman,
  RTG_UE4Manny_UE5Manny duplicate):
  https://support.rokoko.com/hc/en-us/articles/19390947288465-Unreal-Engine-5-4-and-prior-Retarget-a-Rokoko-animation-to-a-Metahuman (Checked.)
- Auto-Rig Pro Remap docs: https://www.lucky3d.fr/auto-rig-pro/doc/remap_doc.html
- Mixamo Converter (root bone, On Ground/Use Z): https://github.com/enziop/mixamo_converter (Checked.)
- mixamotoue4 (headless root bone script): https://github.com/Dig-Doug/mixamotoue4 (Checked.)
- UNAmedia: Convert a Mixamo animation to a UE5 root motion animation:
  https://www.unamedia.com/ue5-mixamo/docs/mixamo-root-motion-animations (Checked.)
- Forum: Root Motion op "missing source root bone None":
  https://forums.unrealengine.com/t/ik-redirection-is-missing-the-source-root-bone/2765226
- Blender BVH importer operator reference: https://docs.blender.org/api/current/bpy.ops.import_anim.html
- Blender FBX exporter operator reference: https://docs.blender.org/api/current/bpy.ops.export_scene.html

## Research and books

- Gleicher, M. (1998). Retargetting motion to new characters. *SIGGRAPH 98*, 33-42.
- Kovar, L., Schreiner, J., and Gleicher, M. (2002). Footskate cleanup for motion capture
  editing. *ACM SCA*. https://research.cs.wisc.edu/graphics/Gallery/kovar.vol/Cleanup (Checked.)
- O'Hailey, T. (2013). *Rig It Right! Maya Animation Rigging Concepts.* Focal Press.
- Allen, E., and Murdock, K. L. (2008). *Body Language: Advanced 3D Character Rigging.* Sybex.
- Menache, A. (2011). *Understanding Motion Capture for Computer Animation* (2nd ed.).
