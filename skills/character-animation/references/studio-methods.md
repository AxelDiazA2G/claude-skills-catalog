# Studio methods

What each studio publicly documented, and what to copy. Citations in `sources.md`.
Items marked "(write-up)" come from press/secondary coverage of a talk rather than the slides.

## Pixar / Walt Disney Animation (keyframe)

- Principles: Lasseter (SIGGRAPH 1987) translated Disney's 12 principles to 3D: squash and
  stretch, timing, anticipation, staging, follow-through/overlap, straight-ahead vs
  pose-to-pose, slow in/out, arcs, exaggeration, secondary action, appeal.
- Workflow: animators shoot their own video reference, thumbnail key poses, block in
  stepped mode (golden poses -> extremes -> breakdowns), then spline and polish.
  No mocap on feature characters; realism comes from observation, clarity from exaggeration.
- Reviews ("dailies"): the director reads silhouette, thought and timing before polish.
- Copy: block stepped first; one clear pose per thought; review silhouettes.

## Naughty Dog (Uncharted 4, The Last of Us Part II)

- Full performance capture: actors' body, face and voice captured together on stage for
  cinematics, then animator polish.
- TLOU2 switched locomotion to **motion matching** ("Motion Matching in The Last of Us Part
  II", Mach & Zhuravlov, GDC 2021): used for locomotion, traversal, melee and cover; reliable
  foot matching into traversal; minimal blending "with every foot plant, every turn"
  (Anthony Newman, 2019 write-up).
- NPC allies ("Bringing Allies to Life", GDC 2021) and an in-game facial system combining
  ~15,000 facial poses with idles (write-up, Keith Paciello).
- Copy: capture body+face+voice together for dialogue; motion matching for traversal;
  invest in NPC idle and ambient variety.

## Ubisoft (For Honor, Assassin's Creed, motion matching origin)

- Michael Büttner (nucl.ai 2015) first public motion matching account; Simon Clavet "Motion
  Matching and The Road to Next-Gen Animation" (GDC 2016); Kristjan Zadziuk on motion
  matching from the animation side (GDC 2016).
- Method: long unstructured mocap takes plus sparse markup instead of many small clips;
  runtime search for the frame that best matches current pose and desired trajectory, short
  blend; "pose-match a few bones".
- Copy: capture dance cards; let search do transitions; markup intent only where it can't
  be inferred.

## CD Projekt RED (The Witcher 3)

- "Behind the Scenes of Cinematic Dialogues in The Witcher 3" (Tomsiński, GDC 2016):
  35 h of dialogue content, only 2.5 h of cutscenes, 1,463 systemic dialogues.
- A generator built camera, facial, body animation and look-ats from actor data, cinematic
  instructions and voice-over accent markers; designers regenerated until happy, then
  hand-edited on a timeline.
- Copy: for long talking content, generate a first pass from audio accents (gesture
  apexes, nods, look changes), then hand-direct the key moments.

## The Coalition / Microsoft (Gears of War 4)

- Inertialization replaces cross-fade transitions with a post-process offset decay (Bollo,
  GDC 2018; SIGGRAPH 2017 talk): ~60 % cheaper transitions; foot-phase matching between
  locomotion clips; warp-point driven traversal.
- Copy: inertialize transitions; match foot phase when switching clips.

## Weta FX

- Performance capture as the actor's truth (Gollum, Caesar, Avatar Na'vi); animators keep
  the actor's intent and timing and add anatomy and creature translation.
- Avatar: The Way of Water used a new anatomically based facial system (APFS) and
  underwater capture (write-ups / Weta talks).
- Copy: protect the actor's timing; fix contacts and anatomy, don't re-act the performance.

## ILM

- Long history of capture-plus-keyframe hybrids; facial capture/solve pipelines (e.g. Medusa
  from Disney Research used on features) and markerless facial capture for de-aging work
  (write-ups). Technoprops, ILM's hardware division, makes the vertical stereo HMCs that
  MetaHuman Animator supports.
- Copy: solve first, then animator-led refinement; review in shot lighting.

## Ninja Theory (Hellblade)

- Real-time performance capture into Unreal for Senua (GDC 2016 / SIGGRAPH Real-Time Live!
  2016 with Epic, 3Lateral, Cubic Motion).
- Copy: in-engine review of capture on the day catches problems before cleanup.

## Epic Games

- **MetaHuman Animator**: facial animation from iPhone TrueDepth/stereo HMC depth (offline),
  mono video and audio, real-time from Live Link sources since MetaHuman 5.6; audio-driven
  animation with emotion inference; timecode to align with body mocap.
- **Game Animation Sample**: motion matching reference project with 500+ mocap clips.
- **Lyra**: distance matching + stride/orientation warping; keep adjustments within 15-20 %.
- **Control Rig + Sequencer**: Layered Control Rig (5.4), Animation Layers (5.5).
- Copy: build the face with MetaHuman Animator, the body from mocap, polish on layers in
  Sequencer.

## Common pattern across all of them

1. Capture or observe real behaviour (mocap or video reference).
2. Keep that truth on the base layer.
3. Add intent and clarity on top with layers/keys.
4. Use systemic generation (motion matching, dialogue generators) for volume, hand-crafting
   for the moments that matter.
5. Review in context: final camera, lighting, sound.
