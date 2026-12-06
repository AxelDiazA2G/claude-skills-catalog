# Retarget verification

Thresholds are working defaults `[H]`; calibrate on one hand-approved clip per project.

## 1. Four-clip test set (run before any batch)

| Clip | What it reveals |
|---|---|
| Walk cycle (or walk start/stop) | Foot slide, stride scale, pelvis bob, knee hyper-extension |
| Long idle | Posture (hunch, shoulder height), spine curve, balance |
| Arm raise + clap / hands together | Clavicle/shoulder alignment, arm length mismatch, hand contact |
| Fist / spread hand (or a gesture clip) | Finger curl direction, thumb, metacarpals |

Add a sit/stand clip for seated presenters and a turn-in-place for root motion.

## 2. Visual checks in the IK Retargeter

1. Source and target side by side (offset the target), play each test clip.
2. Toggle retarget pose view: arms/fingers/spine should match visually.
3. Watch the chain mapping panel for unmapped chains and warnings.
4. Turn on bone display; check IK bones follow the feet/hands.
5. Check ground contact with the floor grid at frame 0 and on contacts.

## 3. Automated checks (Unreal Python sketch, verify API in your version)

```python
import unreal, math

def world_pos(anim, chain, t):
    """Compose local bone transforms from root down a known parent chain.
    chain = ["root","pelvis","thigh_l","calf_l","foot_l","ball_l"] (child last)."""
    xf = None
    for bone in chain:
        local = unreal.AnimationLibrary.get_bone_pose_for_time(anim, bone, t, False)
        xf = local if xf is None else local.multiply(xf)   # child * parent
    return xf.translation

def foot_metrics(anim_path, chain, fps=30, height_cm=3.0, speed_cms=15.0):
    anim = unreal.load_asset(anim_path)
    length = anim.get_play_length()
    n = int(length * fps)
    pts = [world_pos(anim, chain, i / fps) for i in range(n + 1)]
    min_z = min(p.z for p in pts)
    slide, cur = [], []
    for i in range(1, len(pts)):
        dx = math.hypot(pts[i].x - pts[i-1].x, pts[i].y - pts[i-1].y)
        contact = pts[i].z < height_cm and dx * fps < speed_cms
        if contact:
            cur.append(pts[i])
        elif cur:
            slide.append(max(math.hypot(p.x - cur[0].x, p.y - cur[0].y) for p in cur)); cur = []
    return {"min_z_cm": round(min_z, 2), "max_slide_cm": round(max(slide or [0]), 2),
            "contacts": len(slide)}

print(foot_metrics("/Game/Retargeted/Walk_MH",
                   ["root", "pelvis", "thigh_l", "calf_l", "foot_l", "ball_l"]))
```
Notes: run the same function on the source clip with its own chain names and compare.
`get_bone_pose_for_time` returns local (parent-space) transforms; the composition order
(`child.multiply(parent)`) follows UE's FTransform convention - sanity-check against a
known pose (frame 0 foot height ~ ankle height) before trusting numbers. If the clip uses
root motion, include `root` with root motion extraction as appropriate.

## 4. Pass/fail table

| Check | Pass |
|---|---|
| Frame count / length | Identical to source |
| Min foot (ball) height | >= -0.5 cm |
| Foot slide per contact | < 0.5 cm (close/mid shots), < 1 cm wide |
| Root travel ratio | target / source = height ratio ±5 % (globally scaled pelvis) |
| Knee/elbow angle | No new hyper-extension > 5 deg |
| Hand distance on clap frame | Within 2 cm of contact |
| Finger curl | Same sign and ±15 % range vs source on fist frame |
| IK bones | ik_foot_* within 0.1 cm of foot_* (if pinned) |
| Curves | All required curves present; distance/speed curves regenerated |
| Notifies / sync markers | Present and at the same times |
| Additive flag | Matches source intent |

## 5. Sign-off record (keep with assets)

- Source skeleton + version, target skeleton/body type(s)
- IK Rig and Retargeter asset paths and engine version
- Retarget pose name used; chain mapping exceptions; op stack (5.6+) or global settings
- Test clip results (table above)
- Known limitations (e.g., arm-through-body on ovw body types in clip X)
