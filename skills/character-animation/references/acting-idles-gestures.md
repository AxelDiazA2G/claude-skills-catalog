# Acting, idles, gestures, hands

Labels: `[R]` research, `[S]` studio/text practice, `[H]` heuristic to calibrate.

## 1. Acting method (performance animation)

Sources of method: Ed Hooks (*Acting for Animators*), Thomas & Johnston (*The Illusion of
Life*), Williams (*Animator's Survival Kit*), Pixar/Disney dailies practice `[S]`.

**Per shot, write:**
1. Objective (what the character wants in this moment).
2. Obstacle.
3. The thought change(s) - where the character "gets an idea" or changes tactic.
4. The one physical "golden pose" per thought that sells it.

**Mechanics of a thought change**
- Eyes move first (saccade, 1-2 fr), often with a blink.
- Head follows 2-4 fr later; chest 2-4 fr after the head.
- Brows/face change before the words (face and lip sync: on-camera-performance).
- The gesture prep starts before the word; the stroke apex lands on the stressed syllable.

**Hooks' rules that matter most for CG humans** `[S]`
- Thinking leads to conclusions, emotion leads to action: animate the reason before the move.
- Every action has an objective - no "busy" gestures.
- The audience empathises with emotion, so give each thought a readable pose.
- Play one action at a time; a scene is a negotiation between characters.

**Don'ts**
- Pantomime acting: an iconic gesture for every noun ("I *walked* to the *big* *house*").
  Real speakers gesture on 30-60 % of clauses, mostly beats `[R→H]`.
- Uniform rhythm: vary gesture size and timing between phrases.
- Constant motion: use moving holds; stillness is a choice.

## 2. Eyes and head (body-side summary)

| Behaviour | Numbers |
|---|---|
| Saccade duration | 20-80 ms, scaling with amplitude (~2 ms/deg + 20 ms) `[R]` |
| Fixation duration (conversation) | ~0.2-0.6 s on face features; longer on the listener's eyes `[R]` |
| Gaze shift with head | Shifts > ~15-20 deg recruit head rotation `[R]` |
| Gaze aversion when thinking | Speaker looks away at utterance start, back at the end (Kendon 1967) `[R]` |
| Blink with head turn | Very common on turns > ~30 deg `[R→H]` |

Eye and blink numbers in full: on-camera-performance skill.

## 3. Idle design

### Standing idle stack

| Layer | Implementation (Unreal) | Values |
|---|---|---|
| Base pose | Authored or mocap idle, 20-40 s, contrapposto | Weight 60-80 % on one leg |
| Breathing | Additive on spine_03..05, clavicles, slight neck counter | 3-5 s period, ±15 % random; chest rise 0.5-1.5 cm |
| Sway | Additive on pelvis/root with low-pass noise | 0.1-1 Hz, head 2-10 mm RMS |
| Weight shift | Separate clip pool (L->R, R->L, re-plant foot) triggered by timer | 3-8 s (animated); transition 18-36 fr |
| Fidgets | Montage pool, upper-body slot | Every 6-20 s, no repeat within 3 picks |
| Look-around | Look-at target jitter / Control Rig aim | Every 2-6 s when idle |
| Fingers | Additive curl drift | 2-6 s period, small (2-5 deg) |

### Seated idle stack
Same, plus: pelvis tilt shifts every 8-25 s; leg cross/uncross on takes > 60 s; forearm
resting contact pinned; breathing more visible in shoulders than chest.

### Avoiding loops and robots
- Total loop time >= 20-30 s; layers with non-harmonic periods (e.g. 3.7 / 7.3 / 13.1 s).
- Use smoothed noise (Perlin/Simplex), not sine waves, for sway and breathing amplitude.
- Randomise breath timing but keep inhale shorter than exhale (~40/60).
- Never let all layers peak at once; never let any visible frame be fully still.

### Twins and symmetry
"Twinning" = left and right limbs doing the same thing at the same time/pose `[S]`. Break
it with 2-6 fr time offsets, different angles (5-15 %), one hand doing something different.

## 4. Gesture system

### Types (McNeill 1992) and when to use them `[R]`
- **Beats** dominate natural speech: small, quick, low in gesture space, on stressed words.
- **Deictics** on "this/that/here/there/you/me" and on listing items.
- **Iconics** on concrete descriptions (size, shape, motion).
- **Metaphorics** on abstract ideas: palm-up "offering" (presenting an idea), "container"
  (holding a concept), chopping/slicing (precision, separation), sweeping (all, totality),
  weighing with two hands ("on one hand / on the other").
- **Emblems** sparingly and culture-checked.

### Phrase structure (Kendon 2004) `[R]`
Gesture unit = rest-to-rest excursion; contains one or more gesture phrases. Each phrase:
preparation, stroke (obligatory), optional holds, retraction (may be skipped if another
phrase follows).

Timing defaults (see SKILL.md table): prep 0.2-0.5 s, stroke 0.1-0.4 s, hold 0-1 s,
retraction 0.3-0.8 s. Apex within -80 ms/+50 ms of the stressed syllable `[R]` (Loehr;
Leonard & Cummins).

### Building a talking-body pass (recipe)
1. Transcribe; mark primary stress per phrase, phrase boundaries, pauses > 300 ms.
2. Tag clauses with function: new info (rheme) -> gesture candidate; given info -> none or beat.
3. Assign gesture type per candidate; budget per minute per mode.
4. Place stroke apex on stressed vowel onset; place prep start 5-12 fr before.
5. Chain gestures within a phrase without retracting; retract to rest on long pauses
   (> 0.8-1 s) only.
6. Add head nods on stress (co-occurring with beats), clavicle participation on bigger strokes.
7. Add weight shifts/lean changes on paragraph/topic boundaries.
8. Check variety: no identical clip twice in 20 s; mirror usage is a last resort (mirrored
   clips are recognisable).

### Gesture space (McNeill) `[R]`
Centre-centre (in front of the chest), centre, periphery, extreme periphery. Conversational
gestures mostly centre and centre-periphery; seated and close-up presenters keep strokes
below the chin and inside the shoulder width so they stay in frame.

## 5. Hands and fingers

**Relaxed hand** (rest): fingers slightly flexed in a cascade - index ~10-20 deg per joint,
middle more, ring more, pinky most; thumb relaxed alongside the index, not touching `[H]`.

**Posing rules** `[S]` (Disney/Pixar hand-posing practice, Cooper *Game Anim*)
- Never all fingers at the same curl ("mitten") or all clenched equally ("claw").
- Break the silhouette: index slightly separated, ring and middle grouped.
- Thumb not coplanar with the palm; thumb tip points 30-60 deg away from the index.
- Wrist rarely straight: slight extension (5-20 deg) when resting/gesturing.
- Finger motion overlaps the wrist by 1-3 fr; fingers settle after the hand stops.
- Fingers spread on emphasis (open palm) and relax back on retraction.
- Two hands never mirror.

**Common gesture hand shapes**
| Shape | Use |
|---|---|
| Open palm up, slightly cupped | Offering, explaining, honesty |
| Palm down, flat | Calming, "level", negation |
| Precision grip (thumb to index) | Precise point, detail ("exactly this") |
| Loose fist, thumb on top | Determination, beat on strong stress |
| Index point | Deictic (soften with palm-up point for polite reference to people) |
| Steeple | Confidence, thinking (seated) |

## 6. Shoulders and clavicles

- Clavicles elevate with arm raises above ~60-90 deg (scapulohumeral rhythm ~2:1
  glenohumeral:scapular above 30 deg) `[R]`.
- Shrug: clavicle elevation 5-15 deg, 4-6 fr up, short hold, 8-12 fr down.
- Breathing visibly moves clavicles in seated shots.
- Protracted shoulders (rounded forward) = closed/low status; retracted = open/high status.
- A gesture with zero clavicle motion reads robotic on bigger strokes.

## 7. Presenter posture defaults

**Standing presenter**: feet hip-width, weight shifts every 3-8 s in idles, 10-30 s during
speech (people shift on topic boundaries), slight forward lean 3-8 deg on key points, hands
at a "home" zone near the navel between gestures.

**Seated presenter**: pelvis neutral to slightly forward, back off the chair (engaged) or
back (relaxed), forearms on desk or hands on thighs, gestures originate from elbow/wrist,
forward lean on emphasis, small chair-settle every 20-60 s.

Lean, gesture rate and energy by presenter mode: on-camera-performance skill.
