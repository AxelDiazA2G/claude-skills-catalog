---
name: on-camera-performance
description: "Directs and QCs how a human or digital human performs to camera, based on real broadcast, film, and documentary practice plus measured behaviour research. Covers news anchors and presenters (lens eye contact through a prompter, reading cadence of 150-180 wpm, turning to the live camera on a cut, posture, hands on the desk, beat/deictic/iconic gestures timed to stressed syllables), talk-show hosts, film screen acting (stillness, eyes, thought before the line, listening), documentary interviews (eyeline just off the lens, Interrotron to the lens), and voice-over versus on-camera energy. Gives numbers: blink rate and duration, saccades and microsaccades, gaze aversion while thinking, head motion tied to pitch, breathing, lip-sync tolerance (ITU-R BT.1359), bilabial closure, idle micro-motion, and uncanny-valley triggers. Includes an automatable digital-human QC spec and Unreal MetaHuman implementation steps (Animator audio solve, face control rig curves, look-at to the active camera, additive nods and breathing, body idles, legal mocap sources). Use when directing a presenter, anchor, host, interviewee, or actor on camera; when building or reviewing a MetaHuman, avatar, AI presenter, or talking head; when someone says a digital human looks dead-eyed, robotic, stiff, floaty, or 'AI'; when lip sync or eyeline feels off; or when writing performance notes or QC thresholds for avatar video."
user-invocable: true
metadata:
  tags: [performance, presenter, news-anchor, talk-show, screen-acting, documentary, interview, eyeline, prompter, gesture, prosody, blink, gaze, lip-sync, digital-human, metahuman, avatar, qc, unreal]
  version: 1.0.0
  updated: 2026-10-11
---

# On-camera performance

Real people on camera are never still and never random. Their eyes, head, hands and breath
all lock to the speech: the stressed syllable, the phrase boundary, the thought before the
line. A digital human looks "AI" when that coupling breaks. This skill gives the human
technique first, then turns it into numbers you can direct with and QC with.

**Evidence labels used throughout**
- `[R]` measured in peer-reviewed research or a standard (see `references/sources.md`)
- `[B]` broadcast or acting practice (BBC Academy, trade training, Caine)
- `[H]` production heuristic from this skill. Calibrate it against reference footage of a real
  presenter in the same format before treating it as a hard gate.

## Procedure

1. **Name the performance mode** (table below). Mode sets eyeline, energy, gesture budget and
   blink window. Most failures come from mixing modes, such as a newsreader eyeline with a
   talk-show gesture budget.
2. **Mark up the script** before any take or solve:
   - stressed / prominent word in each phrase (one primary, at most one secondary),
   - phrase boundaries and breath points (`/` short, `//` full breath),
   - thought starts: where a new idea begins, which is where a look-away goes,
   - camera changes, if multicam: which camera is live on which line.
3. **Plan the eyeline** per line: lens, partner, off-lens to interviewer, or planned
   look-away (where and how long).
4. **Plan the body**: seated or standing, hand home position, gesture budget per minute,
   which stressed words get a beat gesture and which get a deictic or iconic one.
5. **Perform or generate.** Human: rehearse with the markup and record. Digital human: run the
   build in `references/metahuman-implementation.md`.
6. **QC** with the checklist at the end. For digital humans, run the automated thresholds in
   `references/digital-human-spec.md`, then watch it once at full speed with the sound on and
   once muted.
7. **Fix in order**: sync, then eyes, then head, then breath, then hands. Bad sync or dead eyes
   make every later fix invisible.

## Performance modes

| Mode | Eyeline | Energy vs conversation | Gesture budget | Notes |
|---|---|---|---|---|
| News anchor, prompter | Lens, 85-95% of speaking time `[H]` | Slightly raised, controlled | Low: hands rest on the desk, small beats | Read on the lens, not on the words `[B]` |
| Presenter / explainer, standing | Lens, 75-90% `[H]` | Raised, warm | Medium: beats + deictic to graphics | Walk-and-talk: stop before key lines |
| Talk-show host, monologue | Lens + audience sweeps | High, rhythmic | High: big beats, iconic, punch on the joke word | The pause before the punchline is part of the joke |
| Talk-show host, interview | Guest 60-80% while listening `[H]` | Matches the guest, then lifts | Medium | Reactions are shot too: listen visibly |
| Film screen acting | Partner, never the lens unless motivated | Below conversational. The lens magnifies | Minimal, motivated | Thought precedes the line. Stillness is chosen, not frozen `[B]` |
| Documentary, interviewer beside the lens | Just off-lens, toward the interviewer's eyes | Natural conversation | Natural | Interviewer's head as close to the lens as possible `[B]` |
| Documentary, Interrotron / to-lens | Lens (the interviewer's face is on a teleprompter-style screen) | Natural, intimate | Natural | Errol Morris's Interrotron `[B]` |
| Voice-over (no picture) | n/a | Energy goes into the voice: more pitch range, slower | n/a | Do not reuse VO audio for an on-camera solve without re-performing; VO prosody is too "big" for a close face `[H]` |

Details: `references/presenter-technique.md`, `references/screen-acting.md`,
`references/documentary-interviews.md`.

## Core behaviour numbers

### Eyes

| Behaviour | Value | Source |
|---|---|---|
| Spontaneous blink rate, rest | ~17/min (log-normal spread; many people 10-20) | `[R]` Bentivoglio 1997 |
| Blink rate, conversation | ~26/min | `[R]` Bentivoglio 1997 |
| Blink rate, reading | ~4.5/min | `[R]` Bentivoglio 1997 |
| Prompter reading to lens (target window) | 8-22/min. Fewer than reading on paper, because the reader is also "talking" | `[H]` |
| Blink duration (full close + reopen) | ~100-400 ms. Typical spontaneous blink 150-250 ms. Closing is faster than opening | `[R]` |
| Blink placement | Clusters at phrase boundaries, at the end of a look-away, and on cuts in thought. Rarely in the middle of a stressed word | `[R]` + `[H]` |
| Saccade duration | ~20-80 ms for conversational amplitudes (main sequence: about 2-3 ms per degree + ~20 ms) | `[R]` |
| Microsaccades during fixation | ~1-2 per second, amplitude under ~1 degree | `[R]` |
| Gaze shifts over ~15-20 degrees | Eyes lead and the head follows; the eyes arrive first | `[R]` |
| Head moves while eyes hold the lens | Eyes counter-rotate (vestibulo-ocular reflex), so the gaze stays locked | `[R]` |
| Gaze aversion when thinking | Speakers look away at the start of a long or hard utterance and look back near its end | `[R]` Kendon 1967; Glenberg 1998 |
| Gaze at partner in dialogue | Speakers ~40% of their speaking time; listeners ~75% | `[R]` Argyle and Cook 1976 |

### Head, body, breath

| Behaviour | Value | Source |
|---|---|---|
| Head motion timing | Locked to prosody: the largest movements fall on pitch accents and phrase boundaries | `[R]` Graf et al. 2002; Yehia et al. 2002 |
| Head motion and F0 | Head motion correlates with F0 (pitch) contour | `[R]` Yehia et al. 2002; Munhall et al. 2004 |
| Read text vs spontaneous | Head motion is smaller when reading than when greeting or talking freely | `[R]` Graf et al. 2002 |
| Nod on a stressed word, presenter | 2-5 degrees pitch, 250-500 ms, apex on the stressed vowel | `[H]` |
| Head rotation RMS while speaking, anchor | ~1-3 degrees per axis | `[H]` |
| Breathing at rest | 12-20 breaths/min | `[R]` |
| Breathing while speaking | Quick inhale (~0.3-0.6 s) at phrase boundaries, long controlled exhale through the phrase | `[R]` |
| Visible breath, seated mid shot | Shoulder / clavicle rise ~0.5-1.5 cm on a full inhale | `[H]` |
| Weight shift, standing | Every ~4-15 s; postural sway never stops | `[R]` (postural sway) + `[H]` |
| Max time with no visible motion anywhere | 0 frames. Something always moves (breath, eyes, sway) | `[H]` |

### Speech and mouth

| Behaviour | Value | Source |
|---|---|---|
| News reading rate | ~150-180 wpm (UK and US broadcast norm; varies by bulletin style) | `[B]` |
| Conversational rate | ~140-170 wpm, with more variance | `[R]` |
| Bilabial closure (/p/ /b/ /m/) | Lips fully touch every time. Closure lasts ~60-120 ms, so 2-3 frames at 25 fps | `[R]` phonetics + `[H]` frame count |
| Labiodental (/f/ /v/) | Lower lip touches the upper teeth | `[R]` |
| Stressed vs unstressed vowels | The jaw opens wider and longer on stressed syllables | `[R]` (jaw lowering under stress) |
| Lip-sync detectability | Sound early by more than ~45 ms, or late by more than ~125 ms, is detectable | `[R]` ITU-R BT.1359 |
| Lip-sync acceptability | Sound early by up to ~90 ms, or late by up to ~185 ms | `[R]` ITU-R BT.1359 |
| Production target | Keep within sound early 0 to 20 ms / late 0 to 40 ms. Sound early is the worst error | `[H]` (inside EBU R37 and ATSC IS-191 limits) |

Sign convention for BT.1359: **+ means sound ahead of the picture**. Viewers forgive late sound
far more than early sound, because in real life sound always arrives after light.

## Gesture: types and timing

| Type (McNeill) | What it does | Presenter example | Timing |
|---|---|---|---|
| Beat | Small rhythmic flick or tap that marks emphasis. No meaning of its own | Hand drops or taps on "*record* profits" | Stroke apex on the stressed syllable `[R]` |
| Deictic | Points: at a graphic, the camera, a person | "Look at *this* chart" toward the screen | Apex on the deictic word or its stressed syllable `[R]` |
| Iconic | Draws the shape or action of the content | Hands rise for "prices *climbed*" | Stroke starts just before the word and lands on it `[R]` |
| Metaphoric | Gives an abstract idea a shape | Two hands weigh "on *one* hand... on the *other*" | As iconic |
| Emblem | Conventional sign (thumbs up, count on fingers) | Counting "*three* reasons" on the fingers | On the word |

**Timing law** `[R]`: a gesture has preparation, stroke, (hold), retraction. The stroke
starts before or with the word it goes with and almost never after it (McNeill 1992; Kendon
2004). The apex lands on the pitch-accented syllable: in conversation pitch accents and gesture
apexes are about 17 ms apart (Loehr 2004/2012), and in read speech the apex is closest to the
pitch peak of the stressed syllable (Leonard and Cummins 2011).

**Directing window** `[H]`: stroke onset 100-350 ms before the stressed vowel onset; apex
between 80 ms before and 50 ms after it. A gesture that peaks after the word reads as an
afterthought or as bad sync.

**Gesture space**: anchors and seated presenters gesture in the centre / centre-periphery zone
in front of the torso, inside the frame, and below the chin. Hands that enter the face zone or
leave the frame on a tight shot read as nervous `[B]`.

## Presenter technique: the essentials

- **Talk to one person through the lens**, not to "the audience". The prompter puts the words
  over the lens so the eyes read on the lens axis `[B]`.
- **Read ahead**: the eyes take in a phrase, then deliver it. Prompter speed follows the
  presenter, not the other way round.
- **Stress one word per phrase.** Monotone "every word stressed" newsreading is the classic
  amateur sound `[B]`.
- **Cut to another camera**: the floor manager or a tally light cues the change. Finish the
  thought, then turn the head and eyes together to the new lens on a phrase boundary. The eyes
  arrive first. Never turn in the middle of a stressed word. On a planned turn the director cuts
  on the turn or just after it (see `multicam-directing`).
- **Posture**: seated tall, both feet grounded, slight lean in (5-10 degrees), shoulders down.
  Sitting on the tail of the jacket keeps the shoulders clean `[B]`.
- **Hands on the desk**: resting, loosely stacked or fingertips touching, with papers as a prop.
  Gestures rise from that home position and return to it.
- **Energy**: the lens takes energy away. Presenters run about 10-20% above conversation in
  pitch range and articulation, never in volume `[B]`.

Full detail: `references/presenter-technique.md`.

## Screen acting: the essentials

- **The lens reads thought.** The close-up shows the thought arriving before the line: the eyes
  change, then the breath, then the words (Caine, *Acting in Film*) `[B]`.
- **Stillness is a choice**, held by an active inner task. A held look still has microsaccades,
  breath, and blinks placed on thought changes.
- **Eyes**: in a close two-shot, keep the eyeline on the partner's eye nearest the lens. Fewer,
  deliberate blinks on key beats read as strength. Caine's "don't blink" is a close-up beat tool,
  not a rule for a 3-minute take `[B]`.
- **Listening is acting**: reactions start before the partner finishes. Take in, process,
  decide.
- **Scale down for the frame**: the closer the shot, the smaller the motion.

Full detail: `references/screen-acting.md`.

## Documentary: the essentials

- **Off-lens eyeline**: the interviewer sits with their eyes as close to the lens as possible,
  on the side the subject favours. The subject's eyeline then sits a few degrees off the lens,
  which reads as a conversation the viewer overhears `[B]`.
- **Interrotron / Eyedirect**: the interviewer's face is shown on a screen over the lens, so the
  subject looks straight at the viewer. Use it for testimony and confession.
- **Never give the subject the questions to rehearse.** The look-away before an answer, the
  search for words, is the authenticity.

Full detail: `references/documentary-interviews.md`.

## Uncanny-valley triggers (avoid every one)

| Trigger | Why it reads as fake | Fix |
|---|---|---|
| Dead eyes: no saccades or microsaccades, flat fixation | Real eyes never stop moving | Add saccades and microsaccade jitter; see the spec |
| Blinks on a fixed timer | Real blinks cluster on thought and phrase boundaries | Place blinks from the transcript plus random jitter |
| Eyes and head move together as one rigid unit | Real eyes lead, and counter-rotate during nods | Eyes lead by 20-50 ms; keep VOR lock on the target |
| Mouth moves with no jaw or cheek involvement | Real speech moves the jaw, cheeks and nasolabial area | Drive jaw and cheek curves, not lips only |
| Missing bilabial closure | /p b m/ without contact is the first thing viewers notice | Force a closure frame |
| Perfectly symmetric face or motion | Faces and gestures are asymmetric | 5-15% left/right offset in amplitude and timing `[H]` |
| Total stillness (a "statue frame") | Living bodies always breathe and sway | Breath and sway additives always on |
| Head motion not tied to speech | Random motion reads as a screensaver | Drive nods from stress and pitch |
| Gesture after the word | Reads as a dub or an afterthought | Stroke apex inside the stress window |
| Even, steady energy | Real delivery rises and falls in phrases | Vary by phrase: lift at the start, settle at the end |
| Eyeline at the wrong distance (no vergence) | The eyes converge on infinity, not on the lens | Aim the look-at target at the camera's real position |

## Digital humans

The performance rules above apply in full. The spec turns them into QC thresholds and the build
guide turns them into Unreal steps.

**QC thresholds (summary, full spec in `references/digital-human-spec.md`):**

| Check | Pass band |
|---|---|
| A/V offset | sound early 0-20 ms, late 0-40 ms (detect: +45/-125 ms) |
| Bilabial closure | 100% of /p b m/ have lip contact for at least 1 frame (target 2) |
| Jaw on stressed vowels | stressed-vowel jaw peak at least 1.15x the median unstressed peak |
| Jaw range | jawOpen p95 between 0.25 and 0.65 for normal speech |
| Eye contact to lens (to-lens modes) | 80-95% of speaking time, with planned look-aways |
| Planned look-away | 1-3 per 30 s of speech, each 0.3-1.5 s, at thought starts |
| Blink rate | in the mode's window (prompter 8-22/min, conversation 12-30/min) |
| Blink duration | 100-400 ms, median 150-250 ms |
| Saccades / microsaccades | at least 1 eye movement over 0.3 degrees every 2 s while fixating |
| Head rotation RMS (speech) | anchor 1-3 degrees; host 2-6 degrees; never under 0.5 degrees |
| Max stillness | no frame window over 0.5 s where head, eyes, chest and shoulders are all still |
| Gesture-stress alignment | at least 80% of beat apexes within -80 ms to +50 ms of the stressed vowel |
| Gesture budget | anchor 0-6 per minute; presenter 6-20 per minute; host 15-40 per minute |
| Breathing | visible inhale at at least 70% of pauses over 400 ms; 8-20 per minute while speaking |
| Symmetry | left/right blink and brow offset present (not exactly 0) |

**Unreal MetaHuman build (summary, full guide in `references/metahuman-implementation.md`):**

1. Record or generate final audio first (48 kHz). Get word timestamps and phonemes (Whisper /
   ElevenLabs Scribe / a forced aligner) and F0 (Praat / parselmouth / pyin).
2. MetaHuman Animator **audio-driven solve** (UE 5.6+): a MetaHuman Performance asset with Audio
   input. Set **Head Movement** on or off, **Generate Blinks**, **Process Mask** (full face or
   mouth only), and the **Mood** override and intensity. Export an Animation Sequence or a Level
   Sequence.
3. Better source when you can: an iPhone or stereo-camera **performance capture** of a real
   person delivering the line (Live Link Face + MetaHuman Animator). Real performance beats
   audio-only inference for eyes and brows.
4. In Sequencer, layer the **face control rig** (Face Board) as an additive section over the
   solve: jaw (`CTRL_expressions_jawOpen`), bilabial fixes (`mouthLipsTogether*`), blinks
   (`eyeBlinkL/R`), and eye look curves (`eyeLookUp/Down/Left/Right L/R`).
5. **Look at the active camera**: switch the Face Board to aim mode (`CTRL_lookAtSwitch`) and
   constrain `CTRL_C_eyesAim` to a target that snaps to the current Camera Cut camera on every
   cut. Rotate the head toward it with a lagging, smaller-amplitude aim on neck and head.
6. **Additive nods** from the stress / F0 markup; **breathing** additive on the spine and
   clavicles from the pause map; **body idle** loop plus **gesture clips** retargeted from legal
   sources and keyed so the apex lands on the stressed vowel.
7. Render, then run the automated QC; fix in the order sync, eyes, head, breath, hands.

**Legal motion sources, honestly**: self-capture (best, you own it), CMU Graphics Lab mocap
(free, no login, commercial use allowed, may not resell the raw data), Mixamo (free, Adobe ID
login, royalty-free in projects), Epic Game Animation Sample (free on Fab, Epic account,
UE-only licence, mostly locomotion and idles), BEAT / BEAT2 and AMASS (research datasets: check
the licence, usually non-commercial). Details in the build guide.

## AI video (Higgsfield / Seedance)

Generated video has no rig to key, so the same behaviour has to be written into the prompt and
checked in the output:
- Use `higgsfield-acting` for the performance paragraph: objective, eye task, listening, and
  "eye life". This skill supplies the numbers that paragraph should imply (blink clustering,
  look-away on thought starts, nods on stressed words, hands at home position).
- Use `higgsfield-facs` for muscle-level face direction (AU25/26/27 jaw and lips, AU45 blink,
  AU61-64 eye direction), so prompts ask for jaw and cheek involvement rather than "talking".
- Run the same QC checklist on the generated clip. The automated checks need landmarks
  (MediaPipe Face Mesh / face landmarker) in place of rig curves; see the spec.

## Related skills

`camera-operation` (lens height, eye-level framing, prompter placement) ·
`multicam-directing` (calling cuts on phrase boundaries, live-camera tally) ·
`lighting-design` (catchlights, eye light; dead eyes are often a lighting problem) ·
`cinematic-director` (blocking, coverage, subtext) · `higgsfield-acting` · `higgsfield-facs` ·
`ue-animation-system` (Anim BP, retargeting, Control Rig, look-at) ·
`ue-sequencer-cinematics` (camera cuts, control rig tracks, additive sections, render).

## QC checklist

**Eyes**
- [ ] Eyeline matches the mode (lens, partner, off-lens) and converges at the right distance
- [ ] Look-aways sit on thought starts and return before the stressed word
- [ ] Blink rate is in the mode's window; blinks cluster on phrase boundaries, none mid-stress
- [ ] Saccades and microsaccades present; eyes lead head turns; gaze stays locked through nods
- [ ] Catchlight visible in close-ups

**Mouth and sync**
- [ ] A/V offset inside sound early 20 ms / late 40 ms
- [ ] Every /p b m/ closes; /f v/ shows lip-to-teeth contact
- [ ] Jaw and cheeks move with the lips; stressed vowels open wider

**Head and body**
- [ ] Nods and head accents fall on stressed words; head RMS inside the mode band
- [ ] On multicam cuts, the turn to the new camera lands on a phrase boundary
- [ ] Breath is visible at pauses; no frame of total stillness
- [ ] Posture fits the mode; hands rest at a home position between gestures

**Gesture**
- [ ] Gesture apexes land on the stressed syllable, never after it
- [ ] Gesture type fits the words (beat for emphasis, deictic for "this/here", iconic for shape)
- [ ] Gesture rate inside the mode budget; gestures stay inside the frame and below the chin

**Overall**
- [ ] Watched once muted (does the body alone read as speaking with meaning?)
- [ ] Watched once with eyes closed (does the voice energy match the picture's energy?)
- [ ] No item from the uncanny-valley table is present
