# Digital human performance spec (automatable QC)

Every threshold is labelled `[R]` (from research or a standard), `[H]` (production heuristic:
calibrate against 2-3 minutes of real reference footage in the same mode and adjust the band),
or `[R→H]` (research-based, with a band chosen for production).

## 0. Inputs the QC needs

| Input | How to get it |
|---|---|
| Final audio (48 kHz WAV) | The render's audio track |
| Word timestamps | Whisper (word-level), ElevenLabs Scribe, or WhisperX |
| Phoneme timestamps | Montreal Forced Aligner, or WhisperX + a phonemizer (needed for the bilabial check) |
| Stressed syllables / pitch accents | Lexical stress from the CMU dictionary + prominence = local F0 peak and energy peak per word (Praat / parselmouth, librosa `pyin`) |
| Pauses | Gaps over 150 ms between words |
| Per-frame face curves | Unreal: export the animation curves (CSV via Python on the AnimSequence / Level Sequence). AI video: MediaPipe Face Landmarker (blendshapes plus 478 landmarks) |
| Per-frame head and eye pose | Unreal: bone transforms for `head` and the `FACIAL_L_Eye` / `FACIAL_R_Eye` joints, or the eye look curves. AI video: MediaPipe facial transformation matrix + iris landmarks |
| Per-frame body pose | Unreal: bone transforms. AI video: MediaPipe Pose / a hand landmarker |
| Camera positions per frame | Unreal: the Camera Cut track (active camera per frame) |

Frame rate: run the analysis at the render rate (25 / 30 / 50 / 60 fps). Thresholds below are
in milliseconds; convert with `frames = ms * fps / 1000`.

## 1. Lip sync and mouth

| ID | Check | Method | Pass | Label |
|---|---|---|---|---|
| M1 | A/V offset | Cross-correlate the audio energy envelope (or onset times of /p b m/ releases) with the mouth-opening curve; take the lag at the peak | Sound early 0-20 ms, late 0-40 ms. **Fail** if sound is early by 45 ms or more, or late by 125 ms or more (BT.1359 detectability) | `[R→H]` |
| M2 | Bilabial closure | For each /p/ /b/ /m/ phoneme interval ±1 frame: lip gap (upper-lip-inner to lower-lip-inner distance divided by the mouth width) reaches the closed threshold, or the rig closure curves (`mouthLipsTogether*` / `mouthPress*` with jawOpen) show contact | 100% have at least 1 closed frame; 95% or more have 2 or more closed frames at 25-30 fps | `[R→H]` |
| M3 | Labiodental | /f/ /v/: lower lip raised toward the upper teeth (lower lip up, `mouthLowerDown` near 0, upper-teeth showing) | 90% or more show contact | `[H]` |
| M4 | Jaw on stress | Peak `jawOpen` in each stressed vowel vs the median peak in unstressed vowels of the same clip | Ratio of 1.15 or more on 75% or more of primary stresses | `[R→H]` |
| M5 | Jaw range | p95 of `jawOpen` (0-1) during speech | 0.25-0.65 for normal speech; up to 0.85 for shouting or singing | `[H]` |
| M6 | Jaw involvement | Correlation between the lip-opening curve and `jawOpen` during speech | r of 0.5 or more (lips moving alone is a tell) | `[H]` |
| M7 | Cheek / midface involvement | Some of `mouthCheekBlow`, `cheekRaise`, `noseWrinkle` / nasolabial curves or landmark motion in the cheek region during speech | Cheek-landmark motion RMS at least 10% of the lip-corner motion RMS | `[H]` |
| M8 | Mouth at rest | During pauses over 400 ms, the lips are closed or slightly parted (jawOpen under 0.12) | 90% or more of pauses | `[H]` |

## 2. Eyes

| ID | Check | Method | Pass | Label |
|---|---|---|---|---|
| E1 | Eye contact with the lens (to-lens modes) | Angle between each eye's gaze ray and the ray to the active camera's lens centre; contact if under 3 degrees | Anchor 85-95%; presenter 75-90%; interview to-lens 65-85% of speaking frames | `[H]` |
| E2 | Off-lens eyeline (documentary off-lens) | Same angle, to the virtual interviewer target | 85% or more within 3 degrees of the target; the target itself 5-15 degrees off the lens | `[H]` |
| E3 | Planned look-aways | Gaze off-target over 8 degrees for 0.3-1.5 s | 1-3 per 30 s of speech for to-lens modes; at least 70% start within 500 ms of a sentence or thought start | `[R→H]` |
| E4 | Vergence | The two gaze rays intersect within ±25% of the actual camera distance | Pass in 95% or more of frames | `[H]` |
| E5 | Blink rate | Count of `eyeBlink` peaks over 0.8 (or eye-aspect-ratio closures) per minute | Prompter / anchor 8-22; presenter 10-24; conversation / interview 12-30; film close-up as directed, never 0 over 20 s | `[R→H]` |
| E6 | Blink duration | Closure onset to full reopening | 100-400 ms each; median 150-250 ms; the closing phase shorter than the opening | `[R]` |
| E7 | Blink placement | Share of blinks starting within 300 ms of a pause, phrase end, or gaze shift | 50% or more; no blink peak inside a primary stressed vowel | `[R→H]` |
| E8 | Blink regularity | Coefficient of variation of inter-blink intervals | CV of 0.4 or more (a fixed timer has CV near 0) | `[H]` |
| E9 | Saccades / microsaccades | Count eye-direction changes over 0.3 degrees completing in 80 ms or less | At least 1 every 2 s during any fixation; no window over 2.5 s with eye rotation velocity under 0.2 deg/s | `[R→H]` |
| E10 | Eye-head order | For each head turn over 10 degrees, compare the eye-movement onset with the head-movement onset | Eyes lead by 0-80 ms in 80% or more | `[R→H]` |
| E11 | Gaze lock through nods (VOR) | During nods with the target fixed, the gaze angle to the target stays under 2 degrees | 95% or more of nod frames | `[R→H]` |
| E12 | Lid-gaze coupling | Upper lid follows gaze: when looking down, the lid lowers (`eyeLookDown` should co-occur with some lid drop) | Present | `[R→H]` |

## 3. Head

| ID | Check | Method | Pass | Label |
|---|---|---|---|---|
| H1 | Head rotation RMS while speaking | High-pass the head rotation at 0.2 Hz (removes slow posture), compute RMS per axis (pitch, yaw, roll) | Anchor 1-3 degrees; presenter 1.5-4; host 2-6; film close-up 0.5-2. **Fail** below 0.5 on all axes | `[H]` |
| H2 | Head-prosody coupling | Correlation between head pitch velocity magnitude and F0 / energy envelope (0-200 ms lag search) | Peak r of 0.2 or more | `[R→H]` (Yehia 2002 shows strong coupling; the band is production) |
| H3 | Nods on stress | Share of primary stresses with a head pitch accent (local peak of downward pitch over 1 degree) whose apex falls 150 ms before to 100 ms after the stressed vowel onset | 40-80% (100% reads as robotic bobbing) | `[R→H]` |
| H4 | Repetition | Autocorrelation of the head pitch curve at lags of 1-10 s | No peak over 0.6 (catches looped head motion) | `[H]` |
| H5 | Camera turn timing (multicam) | Time from the Camera Cut change to the eyes on the new camera within 3 degrees | Head turn starts on a phrase boundary, and the eyes arrive within 600 ms of the turn start | `[H]` |

## 4. Breath, body, stillness

| ID | Check | Method | Pass | Label |
|---|---|---|---|---|
| B1 | Breathing while speaking | Inhale events (clavicle / spine_05 rise) per minute | 8-20 per minute; 70% or more of pauses over 400 ms contain an inhale onset | `[R→H]` |
| B2 | Breath amplitude | Clavicle vertical travel on an inhale | 0.5-1.5 cm in a seated mid shot; under 0.3 cm is invisible, over 2.5 cm reads as panting | `[H]` |
| B3 | Max stillness | Sliding window: combined motion energy of head, eyes, chest and shoulders below epsilon (head under 0.05 deg/frame, eyes under 0.05 deg/frame, chest under 0.2 mm/frame) | No window over 0.5 s | `[H]` |
| B4 | Postural sway, standing | Pelvis / head horizontal sway, 0.1-1 Hz band | 2-10 mm RMS at the head | `[R→H]` |
| B5 | Weight shifts, standing | Pelvis lateral shift over 2 cm | One every 4-15 s, on phrase boundaries | `[H]` |
| B6 | Body / hand energy band | RMS of wrist speed while speaking, normalised by shoulder width per second | Anchor 0.02-0.15; presenter 0.1-0.4; host 0.3-0.9 (shoulder widths per second) | `[H]` |
| B7 | Hand home | Share of non-gesture time with the hands in the home zone (desk or a resting zone) | 80% or more | `[H]` |

## 5. Gesture

| ID | Check | Method | Pass | Label |
|---|---|---|---|---|
| G1 | Gesture-stress alignment | Detect gesture apexes (wrist speed local minimum after a stroke peak, or maximum extension). For each, the nearest primary stress | 80% or more of beat apexes within -80 ms to +50 ms of the stressed vowel onset; **0** apexes later than +200 ms | `[R→H]` (Loehr ~17 ms; Leonard and Cummins) |
| G2 | Stroke onset | Stroke start relative to the affiliated word onset | 100-350 ms before, or simultaneous; never after the word ends | `[R→H]` (McNeill) |
| G3 | Gesture rate | Gesture apexes per minute | Anchor 0-6; presenter 6-20; host 15-40 | `[H]` |
| G4 | Gesture space | Wrist position in the frame | Inside the frame, below the chin, for 95% or more of gesture frames (tight shots) | `[B→H]` |
| G5 | Left/right asymmetry | Two-handed gestures: amplitude and timing difference between the hands | 5-20% amplitude and 1-3 frames timing offset; exactly 0 fails | `[H]` |

## 6. Symmetry and variation

| ID | Check | Pass | Label |
|---|---|---|---|
| S1 | Left/right blink offset | Not all blinks perfectly synchronous: at least 30% have a 1-frame or larger lag, or 5% or more amplitude difference | `[H]` |
| S2 | Brow and smile asymmetry | Mean absolute L-R difference of brow and lip-corner curves over 0.03 | `[H]` |
| S3 | No pure loops | No body or face segment over 2 s repeats exactly (frame-for-frame curve match) | `[H]` |

## 7. Report format

Emit one JSON per render, so jobs can gate on it:

```json
{
  "clip": "jobs/<job-id>/render.mp4",
  "mode": "anchor_prompter",
  "fps": 25,
  "checks": {
    "M1_av_offset_ms": {"value": 12, "pass": true},
    "M2_bilabial_closed_pct": {"value": 100, "pass": true},
    "E1_lens_contact_pct": {"value": 89.4, "pass": true},
    "E5_blinks_per_min": {"value": 14.2, "pass": true},
    "B3_max_still_s": {"value": 0.32, "pass": true},
    "G1_apex_in_window_pct": {"value": 84, "pass": true}
  },
  "fail_order": ["M", "E", "H", "B", "G"],
  "notes": "Fix in order: sync, eyes, head, breath, hands."
}
```

## 8. Calibration routine

1. Pick 2-3 minutes of a real presenter in the target mode (licensed or your own footage).
2. Run the same AI-video pipeline (MediaPipe landmarks, transcript, F0) on it.
3. Set each `[H]` band to roughly the reference's 10th-90th percentile, widened by 20%.
4. Store the per-mode bands in the job or template config, not in the brand kit (see
   `A2G-Growth/studio/STANDARD.md`: layers never contain each other's decisions).

## 9. Limits of automated QC

- Passing every number does not guarantee a living performance; it only removes the known tells.
  Always finish with a human viewing: once muted, once listening only.
- MediaPipe landmark noise is roughly 0.5-1 degree for gaze and head; do not apply the E9 and E11
  thresholds to AI video at under ~720p face height. Use rig data where available.
