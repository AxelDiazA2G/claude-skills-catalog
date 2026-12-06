---
name: multicam-directing
description: Direct and switch multi-camera coverage the way live and as-live TV crews and multi-camera film units actually work. Covers camera plots and numbering (pedestals, jib, robotic PTZ, Steadicam/RF handhelds, reverse angles), standard positions around a news desk, talk show, panel, interview, sports field and music stage, cross-shooting and which camera is "on" when talent turns, tally lights, director/PA/vision-mixer (TD) call grammar ("standby", "ready 2… take 2", "ready to dissolve", "roll VT", "cue talent"), camera cards and shot sheets, when to cut (on the line, reaction, action, downbeat and 4/8-bar phrase), two-shots and reaction shots, continuity and axis across multiple cameras, ISO recording and how prerecorded multicam is edited (line cut + ISOs, multicam clips, timecode sync). Also film multicam: sitcom 3/4-camera (A/B/C/X), concert films, Fincher/Nolan A/B cross-coverage, and documentary two-camera interviews. Includes UE5 mapping (several CineCameraActors on one performance, Camera Cuts track, ISO renders). Use when planning or simulating a studio show, live event, podcast/video-podcast, panel, sitcom, concert or interview with more than one camera, writing a camera plot or shot sheet, cutting a multicam edit, or rendering one virtual performance from multiple cameras. For per-camera framing, lenses and movement use camera-operation.
---

# Multicam directing

In multicam, every camera shoots continuously and the director *edits in real time* (live) or the editor edits later from synchronised ISOs (as-live). The craft is: place cameras so every useful angle exists without cameras seeing each other, give each operator a clear job, and cut on motivation, never on a timer.

Sibling skills: **camera-operation** (framing, lenses, heights, 180°/30°, moves), **cinematic-director** (blocking, beats), **cinematic-camera** (renderer maths), **lighting-design** (multicam needs light that works from every camera), **set-design** (desk/riser/sightlines), **on-camera-performance** (talent turning to tally, eyelines), **ue-sequencer-cinematics**, **higgsfield-camera**.

References:
- `references/camera-plots.md` text plots for news desk, talk show, panel, interview, dialogue, sitcom, sports, music
- `references/shot-size-tables.md` TV shot-sheet abbreviations, camera-card format, broadcast lens/size defaults, cut-timing tables
- `references/director-methods.md` documented multicam practice (Desilu/Freund, Burrows, Scorsese Last Waltz, Demme, Fincher, Nolan, live sports and news)
- `references/unreal-mapping.md` UE5 multicam setup and code-renderer mapping
- `references/sources.md`

---

## 1. Procedure

1. **Rundown first.** List segments (open, intro, interview, VT/package, music, close) with durations and who speaks to whom.
2. **Find the lines of action** for each segment: anchor↔camera (direct address), host↔guest, panel pairs, stage↔audience. All cameras for a segment live on one side of its line.
3. **Draw the camera plot** (sec. 3, `references/camera-plots.md`): numbered cameras, mount type, lens range, height, each camera's *primary job* and *secondary job*.
4. **Check sightlines**: no camera in another's shot; jib swing clear; Steadicam path clear of cables; light and set work from every angle.
5. **Write camera cards / shot sheets** (`shot-size-tables.md` §3): per camera, numbered shots in order, size, subject, move.
6. **Rehearse**: camera blocking ("stagger-through"), then dress rehearsal at speed. The director calls every shot; the PA times; floor manager rehearses talent turns.
7. **Record**: program (line cut) + ISO of every camera + clean feed, all locked to common timecode/genlock.
8. **Show**: call shots (sec. 5), cut on motivation (sec. 6), keep continuity (sec. 7).
9. **Post** (as-live): editor conforms line cut, replaces wrong/late cuts from ISOs (sec. 9).
10. **QC** (sec. 12).

---

## 2. Roles

| Role (US / UK) | Does |
|---|---|
| Director | calls every shot and event; owns the edit live |
| Technical Director (TD) / Vision Mixer | presses the buttons on the switcher; in UK the vision mixer may cut on their own on fast music/sport |
| AD / PA (Production Assistant, UK) | timing, counts into/out of VTs and breaks, calls shot numbers from the shot sheet |
| Floor Manager / Stage Manager | the director's voice on the floor; cues talent, hand signals, gives counts |
| Camera operators | find the next shot before being called; offer shots; never move while on-air unless asked |
| Jib/crane op + tracker | jib moves on cue |
| Shader / Vision Engineer (CCU/RCP) | matches exposure, colour, black levels across cameras |
| Replay / EVS operator | sports replays, slow-mo ISOs |
| Graphics / CG | lower thirds, scores, "supers" |
| Audio / Sound supervisor | mic levels, talkback, IFB to talent |

---

## 3. Camera types and numbering

| Type | Typical lens (2/3" broadcast) | Moves | Job |
|---|---|---|---|
| Studio pedestal | 20-22x studio box/ENG zoom | smooth crab, track, height 0.9-1.8 m | anchors, singles, two-shots |
| Robotic PTZ / robotic ped | 20x zoom | presets, slow programmed moves | news singles, cost-saving, repeatable |
| Jib / crane (remote head) | wide zoom | arcs, boom, opens/closes | establish, audience, music energy |
| Steadicam / RF handheld | 14-20x ENG zoom | roaming | music, entrances, sports celebrations, audience |
| Hard camera (tripod, long lens) | 70-100x box lens | pan/tilt/zoom only | sports main, concert long tights |
| POV / mini cams | fixed | none | goal cams, drum cams, presenter-desk cams |
| Cable cam / Spidercam | wide-medium | 3D flights | sports, stadium shows |

2/3" sensor ≈ 2.7x full-frame crop: a 10 mm broadcast focal ≈ 27 mm FF; 50 mm ≈ 135 mm FF.

**Numbering conventions** (confirm on every plot):
- Cameras usually numbered left to right as seen from behind the cameras looking at the set (from the control-room view of the studio).
- Camera 1 is often the main wide or the left-most pedestal; sports: Camera 1 = main play camera on the halfway line.
- Name the job too: "Cam 3, anchor B single". Calls use numbers only.

---

## 4. Standard positions

### 4.1 Two-anchor news desk (3 peds + jib)

```
           backdrop / video wall
        Anchor A          Anchor B
             \   desk     /
   [1] cross on B   [2] centre 2-shot   [3] cross on A
                      [J] jib, high wide / opens
```
- **Cross-shooting**: camera on the left shoots the anchor on the right and vice versa, so each anchor gets a near-frontal angle while looking slightly across the desk, and the cameras don't see each other.
- [2] = two-shot and the "safe" shot; anchors address [2] for shared lines.
- Each anchor has a "home" single for direct address: A to [3], B to [1]. Write it on the script.
- **Which camera when talent turns**: the camera they turn *to* is the next one on air. Scripted turns: the PA/script marks "(cam 3)"; the director readies 3 during the last line and **takes 3 as the head starts to turn**, so the turn completes on the new lens. Unscripted: cut first; the presenter finds the red tally. Never leave a presenter talking to an unlit camera.
- Robotic studios: same plot, presets per shot (e.g. "Cam 1 preset 4 = B MCU").

### 4.2 Talk show (host desk + couch)

```
   band            host desk      couch (guest 1, guest 2)
                     H  -> <-  G1  G2
   [1] wide / monologue  [2] guest CU (cross)  [3] host CU (cross)  [4] 2-shot / audience
   [J] jib over audience           [HH] handheld audience / band
```
- Host single from a camera beside guest's eyeline (cross-shoot); guest single from a camera on the host's side.
- A wide 2-shot or 3-shot always available on [1] or [J].
- Monologue: host direct-to-lens on centre camera, cutaways to audience on [HH].

### 4.3 Panel / podcast (3-5 people)

- One wide master, one camera per person or per pair, cross-shooting across the table. Video-podcast with fixed cams: lock-off each single (MCU, eye height, 50-85 mm FF eq.) plus one wide; cut in post from ISOs.

### 4.4 Interview (two-camera)

- Live TV: [1] interviewee single (cross-shot from interviewer's side), [2] interviewer single (cross-shot from interviewee's side), [3] 2-shot. Documentary: A frontal 35-50 FF, B 85-135 at 30-45° *on the same side of the eyeline*. Plots: `camera-plots.md`.

### 4.5 Sports (football/soccer example)

- Cam 1 main wide, elevated on halfway line (play camera, 70-100x). Cam 2 tight follow beside it. 16-m/18-yard-line high cameras each side. Low pitch-side and behind-goal cams, RF Steadicams for players/benches, reverse angle across the pitch (break axis only in replays or labelled "reverse angle"), Spidercam.
- Live play stays mostly on Cam 1/2 (geography); close-ups, replays and reverse angles in stoppages.

### 4.6 Music stage

- Front-of-house long lens tights (lead vocal, solos), side stage wides, jib/crane over crowd, Steadicam on stage, POV mini-cams (drum kit), audience handheld.

---

## 5. Call grammar

**Pattern: READY (standby) → ACTION.** Always say "ready" first so the TD and operator prepare; take on the action word.

| Call (US) | UK/BBC equivalent | Meaning |
|---|---|---|
| "Standby" | "Stand by" | all positions prepare, show is about to start |
| "Ready camera 2" | "Coming to 2" / "Stand by 2" | TD pre-selects 2 on preview; op 2 holds steady |
| "Take 2" | "Cut to 2" / "2" | cut to camera 2 |
| "Ready to dissolve to 3 … dissolve" | "Mix to 3" | dissolve (mix), default 15-30 frames |
| "Ready to roll VT/clip 4 … roll VT" | "Run VT" | start playback (preroll if needed) |
| "Ready to cue talent … cue" | "Cue Anna" | floor manager signals start |
| "Ready to key/super lower third … key" | "Super" / "Caption up" | graphic on |
| "Lose the super" / "Out graphic" | "Caption out" | graphic off |
| "Ready to fade to black … fade" | "Fade" | end |
| "Camera 3, tighten / loosen / pan left" | same | operator instruction while *not* on air |
| "Shot 24 on 1" (PA, scripted shows) | "Shot 24, cam 1" | call by shot-sheet number |

PA counts: "30 seconds to air", "10 seconds … 5, 4, 3, 2, 1, on air"; out of VTs: "VT out in 10 … 5, 4, 3 …" (the last numbers silently by the floor manager's hand).

Rules:
- Call camera **number**, not operator name.
- Never "take" a camera that hasn't been readied; never call a camera to move while it's on air (tally red) unless the move is planned.
- Ready the next camera as soon as you take the current one ("Take 2, ready 3").
- In fast music/sport, the director may just call numbers ("2… 3… 1") and the vision mixer cuts on the beat.

---

## 6. When to cut

| Situation | Cut | Notes |
|---|---|---|
| New speaker (scripted) | on the first word, or a few frames before (pre-lap) | anticipate from script |
| New speaker (unscripted) | 0.5-1 s after they start, at a breath or phrase break | don't chase; use a 2-shot/wide when unsure |
| Reaction | when the listener's reaction is the story (laugh, shock, disagreement) | hold ≥ 1.5-2 s; return to speaker on a phrase |
| Action / movement | on the action (stand, turn, enter) at its midpoint | match action across cameras |
| Talent turns to camera | as the head starts the turn | finish the turn on the new lens |
| Music (verse) | on the downbeat at phrase boundaries: every 4 or 8 bars | 4 bars at 120 bpm = 8 s |
| Music (chorus/energy) | every 1-2 bars; on accents | still on downbeats |
| Ballad | dissolves of 1-2 beats; slower shots, jib moves | |
| Solo/instrument feature | ready the camera before the solo starts (from shot sheet) | late solo = missed |
| Sports live play | stay wide while ball is in play | tights on stoppage, replay after |
| Moving camera | take it once the move is established and smooth, not at its start/stop | or start the move on-air on a planned call |

Never cut:
- between two shots of the same size and angle on the same subject (jump);
- to a camera that is reframing, zooming to find focus, or seeing another camera;
- across the line without a reason (reverse angle must be labelled in sport);
- just for variety: average shot length should follow the content (talk 4-8 s, news singles 5-15 s, music 1-4 s, sport live play long).

---

## 7. Continuity across cameras

- **Axis**: all cameras on one side of the active line per segment; when the active line changes (host now talks to guest 2), re-establish with a wide or two-shot.
- **Matching**: singles of each person at matching size, height and look room (ops agree "MCU, eyes on top third, 5 % headroom"); the shader matches exposure and colour.
- **Eyelines**: cross-shooting gives each person a consistent screen direction: host looks screen-right, guest screen-left, in every camera.
- **Two-shots**: favoured 2-shot from the side camera of the speaker gives depth; 50/50 profile from the centre is the safe neutral.
- **Reaction and listening shots** keep the same framing as that person's speaking single so the audience reads them as the same "seat".
- **Direct address**: only to the camera with tally; talent should never look at a camera that isn't on air.

---

## 8. Tally and talent

- Red tally = on program (on air). Many systems show green/yellow = preview (readied).
- Talent turns to the red light; the floor manager points to the new camera on scripted turns and gives counts by hand.
- Camera op: don't move while red unless the move is planned; offer the next shot when not on air.
- Talent IFB (earpiece) carries director talkback/countdown; teleprompter on each direct-address camera (or on robotic peds).

---

## 9. Prerecorded (as-live) multicam editing

1. Record each camera as an ISO, plus program (line cut) and clean feed, all with jam-synced timecode (or genlock + TC). Audio multitrack on its own recorder.
2. In the NLE (Avid MultiCam, Premiere Multi-Camera Source Sequence, Resolve Multicam, FCP Multicam Clip): sync by timecode (fallback: audio waveform).
3. Start from the director's line cut (import the switcher EDL if available), then:
   - fix late cuts (move cut point to the line or to the reaction),
   - replace a shot where the op was reframing,
   - add reaction shots missed live,
   - tighten pauses (cut away to a listener or wide to hide the jump).
4. Sitcom/concerts: editor treats ISOs as coverage; music cuts land on the downbeats.
5. Deliver with the same axis/continuity checks as live.

---

## 10. Film multicam

- **Sitcom (3-4 camera, live audience)**: from Desilu's *I Love Lucy* (1951, three 35 mm cameras, DP Karl Freund, flat high-key light that works for every angle) to modern "multicam" comedy (director James Burrows). Commonly A, B, C, plus X (or D): outside cameras cross-shoot singles, inside cameras hold 2-shots/wides; X roams for extra singles or inserts. Light must work from all angles (wider, flatter key).
- **Concert films**: The Last Waltz (Scorsese; multiple 35 mm cameras with a shooting script keyed to the lyrics), Stop Making Sense (Demme; multiple performances with different camera positions combined in the edit). Plan per song: which camera owns verse, chorus, solo.
- **Single-camera drama with A/B**: Fincher often runs two cameras on dialogue for simultaneous cross-coverage so overlapping lines and performance match; Nolan uses multiple cameras primarily on one-off practical stunts. Rules: B camera on the same side of the axis, different size (not just angle), lighting compromise kept minimal; never let B see A.
- **Documentary two-camera interview**: A frontal medium, B tighter at 30-45° on the same side of the eyeline; B lets the editor cut interviews invisibly.

---

## 11. Virtual multicam (UE5 / code / AI)

- UE5: place CineCameraActors exactly as a camera plot (numbered, heights, lens ranges), animate one performance once, animate each "operator" independently (slight lag, reframes only when not on air), cut with the Camera Cuts track, and render ISOs for editorial. Live switching: Blueprint `Set View Target with Blend` or Composure/broadcast output plugins. See `references/unreal-mapping.md`.
- Code renderers: one scene state, N camera definitions, an EDL array `{t_in, camId}` drives which camera renders; projection maths in **cinematic-camera**.
- AI video: generate the same performance per angle is unreliable; keep per-shot prompts tied to the plot (camera number → lens, height, side of axis) and verify eyelines (**higgsfield-camera**).

---

## 12. QC checklist

Plot
- [ ] Every camera numbered, with mount, lens range, height and primary/secondary job.
- [ ] Lines of action per segment drawn; every camera on the correct side.
- [ ] No camera sees another; jib/Steadicam paths clear; light works from all angles.
- [ ] Each direct-address presenter has a home camera with prompter.

Calls and cutting
- [ ] Every take preceded by a ready; next camera readied immediately after a take.
- [ ] Cuts motivated (line, reaction, action, turn, downbeat); none on reframes.
- [ ] Talent turns land on the new camera; no talking to an unlit lens.
- [ ] No jump cuts between same-size, same-angle shots; 30° rule across cameras.
- [ ] Music cuts on downbeats at phrase boundaries; solos readied from shot sheet.
- [ ] Shot lengths fit genre (talk 4-8 s, music 1-4 s, sport live long).

Continuity
- [ ] Singles matched (size, height, look room, exposure, colour).
- [ ] Screen direction consistent per person across cameras; reverse angles labelled.
- [ ] Re-establish (wide/2-shot) when the active line changes.

Recording/post
- [ ] Program + ISOs + clean feed, common timecode; multitrack audio.
- [ ] Line cut EDL preserved; post fixes: late cuts, missed reactions, reframes.
