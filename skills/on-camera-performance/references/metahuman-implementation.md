# Unreal MetaHuman implementation

Target: UE 5.6 or later with the MetaHuman and MetaHuman Animator plugins. Names of rig controls
and Python APIs move between engine versions. Every name below was checked against Epic's
MetaHuman docs where possible; anything marked **(verify)** should be confirmed in your editor
before scripting against it. Engine-wide Anim BP, retargeting and Control Rig detail lives in
`ue-animation-system`; Sequencer, camera cuts and rendering in `ue-sequencer-cinematics`.

## 0. Pipeline overview

```
script markup ─► audio (VO record or TTS, 48 kHz)
               ─► transcript + word/phoneme times + F0 + pauses   (analysis.json)
               ─► face: MetaHuman Animator (performance capture  OR  audio-driven solve)
               ─► Sequencer: face solve  +  Face Board additive fixes
                             body idle  +  gesture clips  +  additive nods  +  breathing
                             eye/head look-at keyed to the active camera
               ─► render ─► automated QC (digital-human-spec.md) ─► human review
```

One `analysis.json` drives every procedural layer, so nods, gestures, blinks and breaths all
agree on the same stress and pause map.

## 1. Face source: choose in this order

| Rank | Source | Gives you | Notes |
|---|---|---|---|
| 1 | Performance capture of a real person (iPhone with depth via **Live Link Face**, a stereo head-mounted camera, or mono video in UE 5.6+) solved with MetaHuman Animator | Real eyes, brows, timing, asymmetry | Best result. The performer should deliver to a lens with the same eyeline as the final shot |
| 2 | **Audio-driven solve** (MetaHuman Animator, offline, UE 5.6+) | Lips, jaw, tongue, plus optional head movement, blinks and mood | Good lip sync. Eyes and brows are inferred, so they need the additive layers below |
| 3 | Real-time audio (MetaHuman Audio Live Link source) | Live lip sync | For live use only; lower quality, no head movement |

### Audio-driven solve settings (UE 5.6+)

Create: Content Browser, right-click, **MetaHuman Animator > MetaHuman Performance**, Input Type
**Audio**, assign the SoundWave. Solve parameters, from Epic's audio-driven animation docs:

| Setting | Recommended | Why |
|---|---|---|
| Head Movement | **On** for presenters (then reduce the procedural nod layer to 30-50% weight). **Off** if you drive the head entirely from your own nod and look-at layers | Avoids double head motion |
| Realtime Audio | Off | The realtime solver disables head movement and the other options |
| Generate Blinks | On as a base; then audit with E5-E8 and retime the blinks that land in the middle of stressed words | |
| Process Mask | **Full face** by default. **Mouth only** when the face comes from another source (capture or hand keys) and only the lips should come from audio | |
| Solve Overrides: Mood | Auto-detect first. For news: Neutral, or a calm mood at low intensity. For hosts: a happy mood at moderate intensity | High intensity on a close-up over-acts, as VO prosody does |
| Frames to Process | The whole line plus 10 frames of handles | |

Export as an **Animation Sequence** (for re-use and the Anim BP) or a **Level Sequence** (fast
path into Sequencer). In Python, `unreal.MetaHumanPerformance` exposes `audio` and
`audio_channel_index`; the C++ `FSpeech2Face` class has `SetMood` / `SetMoodIntensity`.

## 2. Face Board fixes (additive over the solve)

In Sequencer the MetaHuman has a Body track (`MetaHuman_ControlRig`) and a Face track
(`Face_ControlBoard_CtrlRig`, the Face Board). Add an **additive** section on the Face Board
control rig track and key corrections there, leaving the solve untouched.

Curves (full name `CTRL_expressions_<name>`; list at Epic's `mh-standards-docs` index):

| Need | Curves | Notes |
|---|---|---|
| Jaw opening / stress | `jawOpen`, `jawOpenExtreme` | `jawOpen` is FACS AU27. Boost on stressed vowels until M4 passes |
| Bilabial closure with the jaw open | `mouthLipsTogetherUL/UR/DL/DR` | Keeps the lips closed while the jaw is open; only valid together with jawOpen |
| Lip press | `mouthPressUL/UR/DL/DR` (verify) | /p b/ build-up |
| Sticky lips | `mouthStickyUC/DC` etc. | Experimental; use with at most 25% jawOpen |
| Blinks | `eyeBlinkL`, `eyeBlinkR` | Offset L/R by 0-1 frame and 2-5% amplitude (S1) |
| Eye direction | `eyeLookUpL/R`, `eyeLookDownL/R`, `eyeLookLeftL/R`, `eyeLookRightL/R` | AU61-64. Prefer the aim control (section 3) for looking at a camera |
| Lid follows gaze | `eyeLookDown*` with a small `eyeBlink*` / squint offset | E12 |
| Cheeks / midface | `eyeCheekRaiseL/R`, `mouthCheekBlowL/R`, nose / nasolabial curves | M7 |

**Bilabial fix procedure**: for each /p b m/ interval from the phoneme alignment, key
`mouthLipsTogether*` to 1.0 across the closure frames (at least 2 at 25-30 fps), with a 1-frame
ease in and out, and check that the release frame shows the lips parting before the vowel.

## 3. Eyes and head to the active camera

### Eyes

1. On the Face Board, key **`CTRL_lookAtSwitch`** on. This shows the **`CTRL_C_eyesAim`**
   handle (per Epic's MetaHuman rig; the switch exists in the MetaHuman for Maya rig and the
   Unreal Face Board).
2. Create an empty actor `LookTarget_Active` in the level and add it to the sequence.
3. Drive `LookTarget_Active` so that on every frame it sits at the **lens position of the
   current Camera Cut camera** (constant interpolation between cuts). Script it from the Camera
   Cut track (sketch below).
4. Constrain `CTRL_C_eyesAim` to `LookTarget_Active` with Sequencer's animation constraints
   (Position or Parent constraint), then **bake** the constraint if you need editable keys.
5. Planned look-aways: key an offset on the aim control (or a second target) per the
   look-away plan: 8-20 degrees down or to the side, 0.3-1.5 s, at thought starts.
6. Saccades and microsaccades: add a small additive noise layer on top of the aim: steps of
   0.2-1 degree held 300-800 ms with 30-60 ms transitions, plus, every 2-6 s, a larger 1-3 degree
   saccade between the "eyes" and "mouth" zone of the imagined viewer. Never smooth noise
   (smooth noise reads as floaty eyes).

```python
# Sketch: snap LookTarget_Active to each camera-cut camera (verify API names for your version)
import unreal
seq = unreal.load_asset("/Game/Sequences/SEQ_Anchor")
target_binding = ...  # binding for LookTarget_Active (seq.find_binding_by_name / add_possessable)
cut_track = seq.find_tracks_by_type(unreal.MovieSceneCameraCutTrack)[0]
xform_track = target_binding.find_tracks_by_type(unreal.MovieScene3DTransformTrack)[0]
section = xform_track.get_sections()[0]
chans = section.get_all_channels()  # Location.X/Y/Z, Rotation..., Scale...
for cut in cut_track.get_sections():
    cam_actor = ...  # resolve cut.get_camera_binding_id() to the CineCameraActor
    loc = cam_actor.get_actor_location()
    f = cut.get_start_frame()
    for i, v in enumerate((loc.x, loc.y, loc.z)):
        chans[i].add_key(unreal.FrameNumber(f), v,
                         interpolation=unreal.MovieSceneKeyInterpolation.CONSTANT)
```

If a camera moves during its cut, key the target every frame (or attach the target to the
camera with an Attach track section per cut) so vergence (E4) stays correct.

### Head

- Aim the head at the same target with **less gain and more lag** than the eyes: head yaw/pitch
  at about 30-60% of the eye angle for shifts under 15 degrees, larger for bigger shifts; head
  motion starts 20-80 ms after the eyes and settles over 200-400 ms.
- Implement either in the Anim BP (a post-process Control Rig or Look At node on `neck_01`,
  `neck_02`, `head`, weighted roughly 20/30/50) or in Sequencer on the body control rig
  (`head_ctrl` / `neck_*_ctrl`, verify names) as an additive section.
- On a multicam cut (H5): key the head turn to start on the phrase boundary before the new
  camera's first line; the eyes arrive first.

## 4. Additive nods from words and pitch

1. From `analysis.json`, take primary stressed syllables whose word has an F0 peak above the
   speaker's phrase median plus ~1.5 semitones (pitch accent candidates).
2. Keep 40-80% of them (H3), favouring the operative word of each phrase; drop accents closer
   than 600 ms to the previous nod.
3. For each, key an additive head pitch curve: start 200 ms before the stressed vowel, apex
   (2-5 degrees down for an anchor, 3-8 for a host) at -50 to 0 ms, return over 200-350 ms with
   a 10-20% overshoot on about half the nods (Graf et al.'s "nod with overshoot" pattern).
4. Add small roll and yaw (20-40% of the pitch amplitude, random sign) so nods are not pure
   pitch.
5. Phrase-final falls: a slow 1-2 degree downward drift across a phrase that ends a statement;
   a slight lift on questions.
6. Apply as an additive section on the head/neck controls. If the audio solve's Head Movement is
   on, scale this layer to 30-50%.

## 5. Breathing additive

- From the pause map: an inhale at each pause over 250 ms before a new phrase (B1), lasting
  0.3-0.6 s; between phrases with no pause, no inhale; the exhale spans the phrase.
- Amplitude (B2): clavicles up 0.5-1.5 cm, `spine_04`/`spine_05` slight extension (0.5-1.5
  degrees), and a small chest scale if the rig supports it. Shoulders rise more on emotional
  lines.
- During silence longer than 3 s (listening, outro), fall back to a resting cycle of 12-16
  breaths per minute with ±15% jitter.
- The audible breath in the audio and the visible inhale must coincide within 2 frames.

## 6. Body idle and gestures

### Layering (Anim BP or Sequencer)

```
Base:   seated or standing idle loop (long, 20 s or more; no visible loop point)
+ Gesture slots: upper-body gesture clips, blended on the spine_03-and-up mask
+ Additive: breathing, sway, weight shifts
+ Additive: head nods; look-at (post-process)
+ Face: solve + Face Board additive
```

- **Idle**: use a long idle with micro-motion. A short loop repeats visibly (S3). Add a slow
  additive sway (2-10 mm at the head, B4) and, standing, weight shifts every 4-15 s on phrase
  boundaries (B5).
- **Gestures**: cut a library of short clips (beat, two-hand beat, open palm, deictic left /
  right / to camera, counting, rising, weighing). For each planned gesture, place the clip so its
  **apex frame** lands 80 ms before to 50 ms after the stressed vowel onset (G1), with a blend-in
  of 150-250 ms and a blend-out into the hand home pose.
- **Retargeting** onto MetaHumans: use the IK Retargeter (Epic's MetaHuman retargeting docs
  recommend the `RTG_MH_IKRig` set-up for MetaHuman bodies) or runtime retargeting. Note: from
  UE 5.6 MetaHumans no longer have the +2 cm skeleton offset relative to the floor that earlier
  versions had; retarget older animation to the new skeleton.
- **Contact**: for seated anchors, lock the forearms or hands to the desk surface with IK when at
  home; gestures lift off and return to the same contact points.
- **Fingers**: never leave the fingers locked flat. A relaxed curl with a slight cascade (index
  least curled, little finger most).

## 7. Legal motion sources (honest notes)

Always re-read each licence before commercial use; terms change.

| Source | Cost / access | Licence summary | Good for |
|---|---|---|---|
| **Your own capture** (Live Link Face on iPhone, MetaHuman Animator, mono video in UE 5.6+, or a suit) | Free to cheap; needs a device | You own it | Best option for presenter gestures and face |
| **CMU Graphics Lab Motion Capture Database** (mocap.cs.cmu.edu) | Free, no login | Free to use, including in commercial products; do not resell the raw data | Conversational and miscellaneous body motion; dated, needs cleanup |
| **Mixamo** | Free; Adobe ID login required | Royalty-free in personal and commercial projects; raw files may not be redistributed | Idles, talking, sitting-talking clips; quality varies |
| **Epic Game Animation Sample** (Fab) | Free; Epic account | UE-only licence (use only in Unreal-based products); retargeting to your characters allowed | Mostly locomotion and traversal, with some idles; few presenter gestures |
| **Fab marketplace packs** (conversation / gesture packs) | Paid or periodic free; Epic account | Per-listing licence (many are UE-only) | Gesture libraries |
| **Rokoko motion library / ActorCore** | Some free clips; account required | Per-asset licence | Gestures and idles |
| **BEAT / BEAT2** (PantoMatrix; speech, gesture and face data) | Free download | Research dataset: check the LICENSE in the repo; treat as non-commercial unless it says otherwise | Training or analysing gesture-speech timing |
| **AMASS** | Registration required | Non-commercial research licence | Analysis and reference only |
| **Bandai Namco Research motion dataset** (GitHub) | Free | CC BY-NC 4.0 (verify) | Style reference; non-commercial only |

Do not scrape motion from broadcast footage or YouTube for commercial work: performances are
protected, and the person's likeness may be too.

## 8. Render and QC

1. Render with Movie Render Queue (see `ue-sequencer-cinematics`) with audio, at the delivery
   frame rate.
2. Export curves and bone transforms for the same frame range (Python, AnimSequence / Level
   Sequence evaluation) to feed the QC.
3. Run `digital-human-spec.md` and fix in the order M (mouth), E (eyes), H (head), B (body),
   G (gesture).
4. Final review: once muted, once audio only, once at full speed on the target device.

## 9. AI-video equivalent

When the avatar is generated (Higgsfield, Seedance) rather than rigged:
- Write the eye task, look-aways, nod-on-stress and hand-home behaviour into the performance
  paragraph (`higgsfield-acting`) and ask for jaw and cheek involvement with AU codes
  (`higgsfield-facs`: AU26/27 jaw, AU25 lips part, AU45 blink, AU61-64 eye turns).
- Check the output with the MediaPipe version of the QC; regenerate shots that fail M1, M2, E5 or
  B3. These four are the most visible failures.
