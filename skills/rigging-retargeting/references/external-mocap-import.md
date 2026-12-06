# Importing external mocap (BVH/FBX) and Blender pipelines

`[D]` documented by the vendor, `[S]` practice, `[V]` verify in your version.

## 1. Decision table

| Source | Format | Root? | Units / fps | Route into UE |
|---|---|---|---|---|
| CMU (cgspeed BVH) | BVH | No (Hips) | Non-metric; many at 120 fps | Blender: import BVH, scale, add root, proxy mesh -> FBX -> UE import -> IK retarget |
| Mixamo | FBX (with/without skin) | No (mixamorig:Hips) | cm, 30 fps | Download "with skin" once for the skeleton; anims "without skin"; add root in Blender for root motion -> UE retarget |
| Rokoko Studio | FBX/BVH, Live Link | Hips | cm/m per export | Rokoko presets (Blender plugin or UE Live Link plugin) -> retarget |
| Xsens/Movella MVN | FBX/BVH, Live Link | Pelvis | per export | Export with a UE-compatible profile when available; else retarget |
| Optical studio (Vicon/OptiTrack) | FBX from Shogun/Motive/MotionBuilder | yes | cm, 120 Hz | Solve to actor skeleton, export FBX with mesh/proxy, retarget in UE |
| Game Animation Sample / Epic packs | uasset (Manny) | yes | - | Direct retarget Manny -> MetaHuman |

Licensing: CMU places no restrictions on its database and the cgspeed BVH conversion adds
none `[D]`; Mixamo has its own Adobe terms; research datasets (AMASS, BEAT) often restrict
commercial use - check before shipping.

## 2. BVH facts

- Header `HIERARCHY` (joint offsets in file units, channel order per joint, often
  `Zrotation Xrotation Yrotation`) + `MOTION` (`Frames:` and `Frame Time:`; 0.008333 = 120 fps,
  0.033333 = 30 fps).
- No mesh, no units declaration, no rest pose other than the zero-rotation pose implied by
  offsets (often a T-pose; check).
- Unreal does not natively import BVH in most versions `[V]`; convert via Blender (or
  MotionBuilder) to FBX.

## 3. Blender: BVH -> UE-ready FBX (headless script)

Run: `blender -b -P bvh_to_fbx.py -- input.bvh output.fbx 0.056 30`
(arguments: scale, target fps). Scale: measure first - target ~1.7-1.8 m tall.

```python
# bvh_to_fbx.py  (Blender 3.6-4.x; verify operator args in your version)
import bpy, sys, math
argv = sys.argv[sys.argv.index("--") + 1:]
src, dst, scale, fps = argv[0], argv[1], float(argv[2]), int(argv[3])

bpy.ops.wm.read_factory_settings(use_empty=True)
scn = bpy.context.scene
scn.unit_settings.system = 'METRIC'
scn.unit_settings.scale_length = 1.0
scn.render.fps = fps

bpy.ops.import_anim.bvh(filepath=src, global_scale=scale, rotate_mode='NATIVE',
                        axis_forward='-Z', axis_up='Y',
                        use_fps_scale=True,           # retime 120 fps data to scene fps
                        update_scene_fps=False, update_scene_duration=True)
arm = [o for o in scn.objects if o.type == 'ARMATURE'][0]
arm.name = "SK_Mocap"            # NOT "Armature": UE strips an object named "Armature";
                                 # any other name becomes an extra top bone in UE
arm.data.name = "SK_Mocap"

# Report height so you can correct the scale
bpy.context.view_layer.update()
zs = [ (arm.matrix_world @ b.head_local).z for b in arm.data.bones ]
print("Skeleton height (m):", round(max(zs) - min(zs), 3))

# Proxy mesh skinned to the hips so UE can create a Skeleton from the FBX
bpy.ops.mesh.primitive_cube_add(size=0.05, location=(0, 0, 0))
proxy = bpy.context.active_object
proxy.name = "SM_Proxy"
hips = arm.data.bones[0].name
vg = proxy.vertex_groups.new(name=hips)
vg.add([v.index for v in proxy.data.vertices], 1.0, 'REPLACE')
mod = proxy.modifiers.new("Armature", 'ARMATURE')
mod.object = arm
proxy.parent = arm

bpy.ops.object.select_all(action='DESELECT')
arm.select_set(True); proxy.select_set(True)
bpy.context.view_layer.objects.active = arm
bpy.ops.export_scene.fbx(filepath=dst, use_selection=True,
                         object_types={'ARMATURE', 'MESH'},
                         apply_unit_scale=True, apply_scale_options='FBX_SCALE_ALL',
                         add_leaf_bones=False,
                         primary_bone_axis='Y', secondary_bone_axis='X',
                         bake_anim=True, bake_anim_use_all_actions=False,
                         bake_anim_use_nla_strips=False,
                         bake_anim_simplify_factor=0.0,    # keep every key; reduce later
                         axis_forward='-Z', axis_up='Y')
print("Exported", dst)
```

### Adding a root bone for root motion (Blender, per clip)
1. Edit mode: add bone `root` at (0,0,0), make the hips' parent `root` (keep offset).
2. For each frame: root.location.xy = hips world xy (optionally smoothed), root yaw = hips
   yaw (smoothed, 0.3-0.5 s window); hips keep their local offset so the world motion is
   unchanged.
3. Keep root z = 0 for ground locomotion.
4. Tools that automate this: Mixamo Converter (Blender add-on; "Use Z" + "On Ground"
   recommended), mixamotoue4 (headless batch) `[D]`.

## 4. Mixamo specifics

- Download one FBX **with skin** at T-pose as the skeleton source; animations **without
  skin** at 30 fps; "In Place" versions for locomotion if you don't want root motion.
- Prefix `mixamorig:` (sometimes `mixamorig1:`): tools that hard-code names break; rename
  or use a prefix variable.
- No root bone -> root motion needs a Blender fix, a plugin, or retargeter "generate root
  motion from target pelvis".
- Set Retarget Root to `mixamorig:Hips` in the IK Rig `[D]`.
- If the Root Motion op warns "missing source root bone None", set source/target root
  bones explicitly or add a root first `[D]`.
- Fingers: 3 joints + end leaf, no metacarpals.

## 5. Blender retarget alternatives (when you want to finish in Blender)

**Rokoko Studio Live plugin (free; needs a free Rokoko account)** `[D]`
1. Import FBX with Automatic Bone Orientation on.
2. Retargeting panel: source armature (animated), target armature, **Build Bone List**.
3. Fix any wrong/missing mappings; presets exist for Mixamo, UE4 Mannequin, UE5 Manny.
4. **Auto Scale** if sizes differ.
5. Both armatures in the same pose ("Use Pose": rest/current); fingers straight, thumb ~45 deg.
6. **Retarget Animation**, then bake/cleanup and export FBX.

**Auto-Rig Pro Remap (paid)** `[D]`
1. Import BVH/FBX (scale ~0.01 for cm-based BVH into a metre scene; match scene fps).
2. Remap tab: source + target armatures, Build Bones List, fix mapping, save a `.bmap` preset.
3. Rest pose mismatch (T vs A): **Redefine Rest Pose** on the source.
4. Enable IK for feet/hands where contacts matter; interactive offset for proportions.
5. Retarget (bakes onto the target), then export via ARP's Unreal/game-engine exporter.

## 6. FBX export to Unreal (Blender) checklist

- [ ] Scene units metric, scale 1.0; character 1.6-1.9 m tall
- [ ] Armature object not named "Armature" unless you want UE to drop it as the top node
- [ ] Add Leaf Bones off
- [ ] Bake animation on; simplify 0 (reduce keys in UE if needed)
- [ ] Only deform bones exported (no control bones)
- [ ] One action per FBX for batch import, or NLA strips named per clip
- [ ] Mesh included (proxy) if UE must create a new Skeleton
- [ ] Frame rate matches the intended clip rate

## 7. In Unreal after import

1. Import the source skeletal mesh (creates `SK_` + `_Skeleton`), then its animations onto
   that Skeleton.
2. Open a clip, check scale (character ~170-180 cm) and forward axis.
3. Create IK Rig (manual chains for CMU/Mixamo; see python-recipes 2b) and IK Retargeter to
   Manny or MetaHuman.
4. Align retarget pose (T-pose source vs A-pose MetaHuman), test 4 clips, batch retarget.
5. Clean up contacts and layer polish (character-animation skill).
