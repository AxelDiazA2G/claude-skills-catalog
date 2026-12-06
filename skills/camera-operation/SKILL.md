---
name: camera-operation
description: How real camera crews operate a single camera on film, TV drama, documentary and commercials, turned into rules with numbers an agent can apply to any shot, virtual camera or AI-video prompt. Covers shot sizes ECU→EWS with headroom, lead/nose room and eyeline line, camera height psychology, lens choice by purpose and genre, the 180° and 30° rules, matched coverage (same lens/height family), motivated movement (with/against subject, reveal, push on realisation), move speeds, ease and pan-judder limits, rig behaviour (sticks, dolly, slider, jib, crane, Technocrane, Steadicam, gimbal, handheld amplitude/frequency), 1st AC focus pulling (rack timing, follow focus on dialogue, split diopter), shutter angle and frame rates, verité/documentary operating, interview framing (off-lens vs to-lens/Interrotron), operator–director vocabulary, and documented methods of Spielberg, Fincher, Kubrick, Wes Anderson, Villeneuve/Deakins, Cuarón/Lubezki, Nolan/van Hoytema, Greengrass, Maysles, Errol Morris and Netflix-doc style. Includes Unreal Engine 5 CineCameraActor/rig/Sequencer mapping. Use when framing or moving a camera, writing a shot list with lenses and moves, checking coverage, operating a virtual camera in UE5/Three.js/code, or when shots "feel amateur", "floaty", "wrong lens", "jumpy cut" or "don't match". For multi-camera live/as-live switching use multicam-directing.
---

# Camera operation

A camera operator's job is to make the frame *answer the story question of this moment* while staying invisible: the audience should feel the frame, not notice it. Every decision below is a default with a reason. Break one only when you can name what the break communicates.

Sibling skills: **cinematic-director** (beats, blocking, shot list), **multicam-directing** (switching several cameras), **cinematic-camera** (projection, CoC/DoF and motion-blur maths for code renderers), **lighting-design**, **set-design**, **on-camera-performance** (eyelines, hitting marks), **ue-sequencer-cinematics** (Sequencer tooling), **higgsfield-camera** (AI-video camera prompts).

References (load on demand):
- `references/shot-size-tables.md` full framing tables, headroom/lead room, lens/height/angle matrices, move-speed tables
- `references/director-methods.md` documented working methods of named directors/DPs/operators
- `references/camera-plots.md` text floor plans: dialogue coverage, interviews, walk-and-talk, car
- `references/unreal-mapping.md` UE5 CineCameraActor, rigs, Sequencer, plus code-renderer mapping
- `references/sources.md` books, ASC/SOC/BBC sources

---

## 1. Procedure (run per scene, then per shot)

1. **Read the beat.** Who holds power, what changes, where is the turn (realisation, decision, reveal)? The turn is where the camera is allowed to move or tighten. (Mascelli's "Five C's": Camera angles, Continuity, Cutting, Close-ups, Composition.)
2. **Watch a blocking rehearsal before placing the camera.** Blocking first, camera second; marks get tape, then the operator finds frames on the move ("marking rehearsal").
3. **Draw the line of action** (180° axis) between the two strongest eyelines; note where it must legally move (character crosses, camera moves across on screen, cut to a neutral on-axis shot).
4. **Choose the lens family and camera height for the scene**, not per shot (sec. 4, 5). Write it down: e.g. "Scene 12: 32/40/65 mm, eye height of seated actors, 1.15 m".
5. **Design the master / oner first**, then decide what coverage the edit actually needs (Spielberg/Deakins habit: shoot what you will use).
6. **Coverage order**: master wide, then the side with the hardest performance or light, turn around, then inserts. Keep lens and distance mirrored across the turnaround.
7. **Per shot, set**: size, lens, height, angle, subject position (thirds/centre), headroom, look room, focus plan (marks, racks), move (start frame, end frame, speed, motivation), shutter/frame rate.
8. **Rehearse the move with the actor**, cue points tied to dialogue or action ("I start the push on 'You knew'").
9. **Operate**: frame for the edit (clean in/out, hold 1-2 s before action and after the cut point), call your own fouls ("bump at the end, go again").
10. **QC** against sec. 14 before calling the shot good.

---

## 2. Shot sizes (human subject, 1.85:1 / 16:9)

| Size | Abbr | Bottom frame edge | Typical use |
|---|---|---|---|
| Extreme wide | EWS/ELS | figure < 1/10 frame height | geography, isolation, scale |
| Wide / long | WS/LS | full figure, ample air | establish, action, blocking |
| Full | FS | head to feet, tight | costume, body language, walk |
| Medium long / cowboy | MLS | mid-thigh / knee | westerns, group dialogue |
| Medium | MS | waist | conversation, gesture |
| Medium close-up | MCU | mid-chest / breast pocket | dialogue default, news anchor |
| Close-up | CU | shirt collar / top of shoulders | emotion, key lines |
| Big close-up / choker | BCU | chin, forehead cropped | intensity, interrogation |
| Extreme close-up | ECU | eyes only / detail | revelation, tic, object |

Cut points: never frame exactly at a joint (neck, elbow, waist, knee, ankle). Cut between joints. (BBC Academy, Millerson.)

**Headroom** (gap from top of head to frame top), at 16:9:
- WS/FS 8-12 % of frame height; MS 5-8 %; MCU 3-5 %; CU 0-3 % (top of hair may touch or crop); BCU/ECU crop the forehead, never the chin.
- **Eye line rule**: eyes sit on or near the upper-third line (≈ 33-38 % down from top) for MS→CU. The eyeline stays almost constant across MS, MCU, CU; tightening crops the head, not lowering the eyes. Too much headroom is the commonest amateur error.

**Look / nose / lead room**: the space in the direction the subject faces or moves.
- Profile or 3/4 face: subject placed on the opposite third; ~60-66 % of frame width in front of the face.
- Moving subject: 2/3 lead in front; the faster the move, the more lead.
- Deliberate *short-siding* (looking toward the near edge, empty space behind) = unease, being cornered, being watched. Use it for a reason.
- Full-face to lens (news, presenter): centred.

Full tables (two-shots, OTS, aspect-ratio variants): `references/shot-size-tables.md`.

---

## 3. The axis: 180° and 30° rules

- **180°**: keep all cameras on one side of the line between the two eyelines so A looks screen-right and B screen-left in every shot. For a moving subject, the line follows the direction of travel: keep screen direction constant within a sequence.
- **Crossing legally**: (a) the camera visibly moves across the line inside the shot, (b) the subject crosses the line on screen, (c) cut to a neutral (on-axis, head-on or tail-away) and continue, (d) a big new establishing wide re-sets geography.
- **Groups**: a table of 4+ people has several lines; pick the line between the two people who matter in the current beat and re-establish when the dominant pair changes.
- **30° rule**: between two consecutive shots of the same subject, change angle by ≥ 30° *or* size by at least one full step (MS→CU). Less = jump cut. Cutting straight in on axis needs ≥ 2 sizes (WS→MCU) to read as intentional.
- **Eyeline match**: in singles, the off-screen partner's position is beside the lens on the correct side; the closer to lens, the more intimate. Keep the same side and the same lateral distance for both reverses.

---

## 4. Lens choice

Full-frame equivalents (36 mm wide sensor). Super 35 (~24.9 mm) multiply by ~0.7 to get the same field of view: FF 50 mm ≈ S35 35 mm.

| FF focal | S35 equiv. | HFOV (FF) | Character | Use |
|---|---|---|---|---|
| 14-18 mm | 10-12 mm | 100-90° | stretched edges, dynamic | Lubezki/Revenant intimacy-in-space, POV, tight interiors |
| 21-28 mm | 14-20 mm | 81-65° | space reads, near is big | Spielberg/Kubrick masters, handheld close-to-actor |
| 32-40 mm | 21-28 mm | 59-48° | "neutral room" | Deakins default (~32 mm S35), walk-and-talk, MS |
| 50 mm | 35 mm | 40° | eye-like perspective | MS/MCU dialogue |
| 65-85 mm | 45-60 mm | 31-24° | flattering faces, separation | CU, interviews (A cam ≈ 50-85 FF) |
| 100-135 mm | 70-90 mm | 20-15° | compressed, isolated | B-cam interview, eavesdrop, longing |
| 200 mm + | 135 mm + | < 10° | heavy compression, heat haze | Greengrass/Mann surveillance feel, sports, crowds |

Rules:
- **Perspective comes from distance, not focal length.** A close-up on a 25 mm from 0.6 m distorts the nose and pulls the viewer into the actor's space; a CU on 85 mm from 2 m is respectful and detached. Choose the distance (emotional proximity), then the lens that gives the size.
- **Pick a lens family per scene** (2-3 focal lengths) and keep reverses on the *same focal length, same distance, same height*. Mismatched lenses across a shot/reverse-shot pair is the #1 coverage error.
- **Genre defaults**: comedy wider and brighter, deeper focus (gags need space); horror wide lenses close for distortion, long lenses for being watched; thriller long lenses + slow push-ins; romance 50-85 mm shallow; action wide for geography + long for impact; commercials/product 85-100 mm macro for hero, 24-35 for lifestyle.
- **Anamorphic** (2x squeeze): oval bokeh, horizontal flares, focus falloff at edges, minimum focus often ≥ 0.9 m; close-ups on 40-75 mm anamorphic feel like 20-37 mm spherical in width but keep facial proportion.
- **Zoom**: a zoom move draws attention (70s style, Ackroyd/Greengrass "searching"); a dolly-in feels like entering. Use zoom-in-shot deliberately; use zooms as variable primes otherwise.

---

## 5. Camera height and angle

| Height | Lens height | Reads as |
|---|---|---|
| Eye level | at the subject's eye (standing ≈ 1.55-1.70 m, seated ≈ 1.10-1.25 m) | neutral, equal |
| Slightly low (5-15°) | chest height | strength, heroism, authority (Welles, Spielberg heroes) |
| Low (> 20°) | waist/knee | dominance, threat, monumentality; reveals ceilings |
| Slightly high (5-15°) | 20-40 cm above eye | vulnerability, being observed |
| High / overhead | > 1 m above, or 90° top-down | God's view, fate, map (Anderson inserts, Fincher overheads) |
| Dutch (5-25° roll) | any | instability; use sparingly, commit to it |
| Ozu low | ~0.6-0.9 m, seated on tatami | quiet observation at the floor-sitter's eye |

- **Match height across reverses** (same height relative to each actor's eye). When actors differ in height, shoot each at their own eye height for neutrality, or keep the lens at one height to encode the power difference on purpose.
- Children/pets: go to their eye level (Spielberg's E.T. at child height, adults cropped at waist).
- Tilt the camera, not the subject: avoid converging verticals in architecture unless intended; for symmetry (Kubrick/Anderson) keep the sensor plane parallel to the back wall and level both axes.

---

## 6. Composition essentials

- Thirds by default; **centre framing** for confrontation, direct address, symmetry and stasis (Kubrick, Anderson, Fincher's Interrotron-style interrogations, Morris).
- **Depth staging**: foreground element (frame edge, shoulder, door), subject midground, background telling place. Three planes minimum in a master.
- **OTS (over-the-shoulder)**: foreground shoulder/back of head occupies 1/4-1/3 of the frame width, soft; the subject's eyes on the upper third, their face on the opposite third. Keep the "dirty" shoulder the same size in both reverses.
- **Clean single vs dirty single**: dirty (shoulder in frame) keeps the relationship; clean isolates.
- Frame lines: watch for tangents (heads touching frame edges, lamp poles out of heads), and for "loose" balance in the opposite third.
- **Aspect ratio**: 2.39:1 favours horizontal relationships and two-shots; 1.85/16:9 favours singles and verticality; 1.33-1.43 (IMAX/Academy) favours faces and height. Frame for every delivery ratio (protect for 9:16 and 4:5 centre-cut when commercials require it: keep the subject and key product inside the centre 56 % of 16:9 width).

---

## 7. Motivated movement

The camera moves only when something motivates it: a character moves, attention shifts, information is revealed, or the emotion changes.

| Move | Motivation | Rule of thumb |
|---|---|---|
| Pan/tilt follow | subject moves | lead the subject, keep look room constant; settle *with* them |
| Track with (parallel dolly/Steadicam) | walk-and-talk | match walking speed 1.2-1.4 m/s; keep size constant |
| Move against (counter) | conflict, reveal of space | subject crosses camera's path; parallax doubled |
| Push-in (dolly in) | realisation, decision, rising pressure | start on the line *before* the turn, land at the turn; 0.05-0.3 m/s |
| Pull-out | isolation, consequence, ending | start after the beat lands; slower than the push |
| Reveal (truck/crane past foreground) | withhold → show | foreground wipes 1/3 to 1/2 frame; reveal lands on a beat |
| Crane up/down | arrival, departure, fate | crane-up at scene end = leaving the characters |
| Arc / orbit | union, disorientation, hero moment | ≤ 90°/4 s for narrative; 360° only as a statement |
| Whip pan | comic timing, linking spaces | 0.2-0.4 s, motion-blurred, can hide a cut |
| Handheld drift | instability, subjectivity, verité | see sec. 8 |

Speeds and limits (more in `shot-size-tables.md`):
- **Ease every start and stop**: grips feather 0.5-1.5 s acceleration on a dolly; the move should "land" before the line that matters. A linear start in a CG camera reads as robotic.
- **Pan judder (24 fps, 180° shutter)**: an object should take ≥ 5-7 s to cross the full frame width on a fast pan (ASC Manual panning-speed guidance). Faster pans need: a subject to follow (eye locks on it), more motion blur, or a whip.
- Hold 1-2 s static at the head and tail of a moving shot for the editor.
- Moves go *with the beat or the music*, not on a timer. Commercials: land the end frame on the product or super at a precise frame count.
- **Fincher test**: if the subject doesn't move, does the camera need to? Precision beats agitation.

---

## 8. Rig characteristics

| Rig | Motion signature | Typical numbers | Use |
|---|---|---|---|
| Sticks (tripod) + fluid head | locked; smooth pans with head drag | pan dampening set so a 90° pan takes ≥ 2 s | observation, symmetry, interviews |
| Geared head | mechanical, precise, no float | handwheel moves, often ≤ 15°/s | Fincher/Kubrick precision, frames that "lock" |
| Slider | short linear parallax | 0.6-1.5 m travel | product, inserts, subtle life in statics |
| Dolly on track | straight/curved, heavy, stable | 0.05-1.5 m/s; column (boom) lift ~1 m | push-ins, tracking, oners |
| Jib | arc up/down/side, 1 operator | arm 2-6 m, remote head | music, events, low→high reveals |
| Crane (ride-on) | large vertical arcs | 6-15 m | establishing, scale |
| Technocrane | telescoping arm while moving; remote head | 15-50 ft (4.5-15 m) telescope | impossible-feeling smooth moves, track + extend |
| Steadicam | floats, lags 2-5 frames behind turns, small vertical bob at step frequency (~1.8-2 Hz walking) | horizon held; best on wide/normal lenses (< 50 mm FF) | follow through doors/stairs, The Shining, oners |
| Gimbal (3-axis) | stabilised rotation, *not* translation: up/down footsteps remain unless an operator "ninja walks" or uses a Z-axis arm | | car rigs, run-and-gun, FPV-like |
| Handheld (shoulder) | breathing sway ~0.2-0.5 Hz, footstep bounce ~1.8-2 Hz, micro-jitter 4-8 Hz; rotation 0.3-1.5° calm, 2-5° agitated | wider lenses hide shake, long lenses amplify it | verité, Greengrass, intimacy |
| Car mount / process trailer | road vibration, fixed relation to car | | driving dialogue |
| Remote head (Libra, Scorpio) | operator on wheels; very precise pan/tilt | | cranes, tracking vehicles, Fincher |
| Motion control (MoCo) | frame-exact repeatable path | | VFX passes, multiple exposures |

Handheld craft: the operator *anticipates* (pans slightly before the line), breathes out on the hold, uses wide lenses close (21-40 mm FF) and moves the body rather than the wrists. Agitated handheld still settles on the key frame; random shake with no settling reads as fake.

---

## 9. Focus pulling (1st AC)

- **Marks**: the 1st AC measures (tape/laser/LiDAR) and marks the follow-focus ring for each actor mark during the blocking rehearsal; the operator never touches focus on a feature set.
- **Focus on the near eye** in CU/MCU; in a two-shot split the difference or carry the speaking actor, decided with the DP.
- **Rack timing**: start the rack as the attention cue begins (the head turn, the first syllable), complete it in 0.5-1.5 s for dialogue (0.3 s snap = reveal/shock; 2-3 s = dreamy). Pull *with* the eye: the audience looks first, focus follows a beat later; arriving early telegraphs, arriving late reads as buzz.
- **Follow focus on dialogue**: carry focus on whoever is speaking unless the scene is about the listener; on overlapping lines favour the emotional subject.
- **Depth of field**: shallow (T1.4-T2.8 at 85 mm) isolates; deep (T5.6-T11 at 25-32 mm) holds a relationship in one frame (Welles/Toland deep focus, Spielberg's foreground/background oners). DoF maths: see **cinematic-camera**.
- **Split diopter**: half-lens close-up dioptre holds a near and a far subject sharp with a visible blur seam (De Palma, Spielberg's Jaws, Tarantino). Hide the seam on a vertical line in the set.
- **Buzz** (missed focus) is the 1st AC's call; "buzzed at the end" means another take even if performance was good, unless director accepts.
- Wide-open on fast-moving action requires focus aids (Cine RT / LiDAR) or a stop more depth.

---

## 10. Shutter angle and frame rate

| Setting | Effect | Use |
|---|---|---|
| 180° (1/48 at 24 fps, 1/50 at 25) | natural motion blur | default for everything |
| 45-90° | crisp staccato action, debris sharp | Saving Private Ryan landing, Gladiator battles, music video energy |
| 270-360° | smeared, dreamlike | intoxication, night streaks, low light gain |
| 172.8° / 1/50 at 24 fps | flicker-safe under 50 Hz lights | PAL-mains locations |
| 24 / 23.976 fps | cinema cadence | film, drama, commercials |
| 25 fps | PAL broadcast | UK/EU TV |
| 29.97 / 59.94 | NTSC broadcast, sports, news | US TV, live |
| 48-60 fps for 24 timeline | 2-2.5x slow motion | emotional slow, hair, liquid |
| 120-240 fps | 5-10x | impact, product pours |
| 1000 fps + (Phantom) | extreme | splash, ballistics |

Motion-blur maths for renderers: blur length = speed × (shutter°/360) / fps; see **cinematic-camera**.

---

## 11. Documentary and verité operating

- **Anticipate, don't react**: listen to the conversation and pan to the *next* speaker on the breath before they speak (Maysles: shooting is listening). Pan *on* the look: when a character looks off, follow their eyeline to what they see.
- **Wander with intention**: if nothing happens, find hands, objects, the listener. Every move should end in a usable frame for ≥ 2 s.
- **Two-hand rule**: one hand on the camera, the other for zoom/focus; wide 24-35 mm FF for rooms, keep close, use your feet as zoom.
- **Shoot sequences, not moments**: wide establishing, medium action, close detail, reaction, cutaway, so an editor can compress time (BBC "sequence" teaching: WS-MS-CU-cutaway of the same action).
- **Consent and safety**: never pull the subject into the lens; let them ignore you.

### Interview framing

| Style | Eyeline | Frame | Notes |
|---|---|---|---|
| Classic off-lens | subject looks at interviewer sitting beside the lens, 10-30 cm off axis | MCU/CU, eyes upper third, look room toward interviewer | the further off-axis, the more "observed"; keep interviewer's head at lens height |
| Two-camera off-lens | A cam 35-50 mm FF frontal; B cam 85-135 mm at 30-45° on the same side of the eyeline | A loose MCU, B tight CU or profile-ish | B cuts hide edits; both cameras on the same side of the line |
| To-lens (Interrotron) | subject sees interviewer's face *in the lens* via teleprompter | centred, direct address | Errol Morris; also Eye Direct; intimacy and confrontation |
| Walk-and-talk | interviewer next to lens, camera backwards | 28-40 mm, Steadicam or handheld | spot the route; safety walker behind operator |

Netflix-style doc interview: 2 cameras (A and B at different focal lengths), high-end codec, shallow DoF (T1.5-T2.8), motivated practicals behind, subject off-centre with deep negative space, slow slider or remote-head drift on B for life. Mic and boom out of frame; lav hidden.

---

## 12. Operator–director communication

Standard calls on a single-camera set (US/UK):
- "Picture's up" / "Rolling" / "Speed" / "Mark it" / "Set" / "Action" / "Cut".
- "Checking the gate" (film) / "Back to one" (reset to first marks) / "Going again" / "New deal" (new set-up).
- Operator reports after each take: "Good for camera", "Bumped the head at the end", "Soft on the turn" (1st AC), "Boom in", "Flare on the window".
- Size calls: "Give me a clean single", "Tighten to a choker", "Loosen to a cowboy", "Favour Anna", "Cheat your look closer to lens", "Lose the lamp".
- Movement calls: "Push in on the line 'It was you'", "Feather the start", "Land on the hero", "Hold for the exit".
- The director describes *intention*, the operator offers *frames*; video village sees the frame but the operator owns the edges. Fincher and Nolan both work close to the frame; Deakins operated his own camera for most of his career.

---

## 13. Applying to virtual/AI cameras

- **UE5**: CineCameraActor with real filmback, lens, focus, CameraRig_Rail/Crane, Sequencer camera cuts. See `references/unreal-mapping.md`.
- **Code renderers** (fframes, Three.js, HyperFrames): use **cinematic-camera** for projection `k = f/S × W`, CoC DoF and shutter blur; use the tables here for *which* focal length, height, size and move speed.
- **AI video** (Higgsfield/Seedance/etc.): phrase camera as the crew would: "85 mm MCU, eye level, slow dolly-in over 4 s ending on her eyes, shallow depth, 180° shutter motion blur"; see **higgsfield-camera**. Avoid stacking more than one camera move per generation.

---

## 14. QC checklist

Framing
- [ ] Shot size named; frame bottom between joints.
- [ ] Eyes on the upper-third line (MS-CU); headroom inside table range.
- [ ] Look/lead room toward eyeline/motion (or deliberate short-side noted).
- [ ] No tangents, no poles from heads, horizon level unless Dutch is intended.
- [ ] Protected for delivery ratios (centre-safe for vertical cuts if required).

Coverage
- [ ] Line of action drawn; all set-ups on one side or a legal crossing noted.
- [ ] Consecutive shots of one subject differ ≥ 30° or ≥ 1 size step.
- [ ] Reverses share focal length, distance, height, OTS shoulder size.
- [ ] Eyelines on the correct side of lens, matching distance off axis.
- [ ] Master + needed coverage + inserts + cutaways; head and tail handles 1-2 s.

Lens/height
- [ ] Lens family for the scene documented; distance chosen for emotional proximity.
- [ ] Camera height matches intent and is consistent across reverses.

Movement
- [ ] Each move has a named motivation and a start/end frame.
- [ ] Ease-in/out present (no linear starts); land before the key line.
- [ ] Pan speed within judder limits or covered by subject-follow/whip.
- [ ] Handheld/Steadicam signature fits the rig (settles on key frames).

Focus/exposure
- [ ] Focus on near eye; rack begins on attention cue and completes in 0.5-1.5 s.
- [ ] Shutter 180° unless a deliberate effect; frame rate matches delivery/slow-mo plan.
- [ ] Flicker-safe shutter for mains lighting (50/60 Hz).

Documentary/interview
- [ ] Interviewer at lens height; eyeline side consistent across A/B; B ≥ 30° off A.
- [ ] Sequences shot (WS/MS/CU/cutaway) for each action.
