# TV shot sheets, camera cards and timing tables

Per-camera framing rules (headroom, look room, lens psychology) are in **camera-operation** `references/shot-size-tables.md`. This file covers multicam paperwork and timing.

## 1. Shot abbreviations used on camera cards (BBC/Millerson/US)

| Abbr | Meaning |
|---|---|
| EWS / VWS | extreme / very wide shot |
| WS / LS | wide / long shot |
| MLS / 3/4 | knee shot |
| MS | mid shot (waist) |
| MCU | medium close-up (chest) |
| CU | close-up |
| BCU | big close-up |
| 2S / 3S / G | two-shot / three-shot / group |
| OS / O/S / OTS | over-shoulder |
| X / XS | cross-shot (cross-shooting single) |
| F/G, B/G | foreground, background |
| ZI / ZO | zoom in / zoom out |
| PL / PR | pan left / pan right |
| TU / TD | tilt up / tilt down |
| DI / DO (TI/TO) | dolly/track in / out |
| CR L / CR R | crab (truck) left / right |
| PED UP / DN | pedestal up / down |
| JIB UP / DN, SWING L/R | jib moves |
| HOLD | stay on shot while others cut |
| FREE | camera free to offer shots |

## 2. Broadcast default sizes per segment

| Segment | Size | Lens behaviour |
|---|---|---|
| News direct address | MCU, centred or slightly off-centre for OTS graphic | locked |
| News 2-shot | MS 2S | locked |
| Interview single | MCU→CU, look room toward partner | locked; slow zoom-in on emotional answers only if planned |
| Panel single | MCU | locked |
| Talk host monologue | MS→MCU | slow push on punchlines optional |
| Audience | WS / group | jib/handheld |
| Music lead vocal | MCU→CU | slow moves; tights on long lenses |
| Music wide | WS stage | jib/crane moves |
| Sport live play | WS tactical | follow ball |
| Sport reaction | CU | after event, replays |

## 3. Camera card template

```
CAMERA 3   (Ped, 22x, op: ____)          SHOW: ______   SEG: 2 Interview
Primary: Anchor single (cross)     Secondary: 2-shot if Cam 2 down
SHOT  CUE                         SIZE / SUBJECT        MOVE
 21   "Good evening…"             MCU anchor            HOLD
 24   Guest answer 1              CU anchor reaction    —
 27   Anchor Q2                   MCU anchor            HOLD
 30   "We'll be right back"       MS 2S                 ZO to WS on fade
```

Shot sheet (director/PA master): one line per numbered shot: shot #, camera, cue (script line / bar), size, subject, transition (cut/mix), duration.

## 4. Music timing

| Tempo (bpm) | 1 bar (4/4) | 4 bars | 8 bars |
|---|---|---|---|
| 70 | 3.43 s | 13.7 s | 27.4 s |
| 90 | 2.67 s | 10.7 s | 21.3 s |
| 100 | 2.40 s | 9.6 s | 19.2 s |
| 120 | 2.00 s | 8.0 s | 16.0 s |
| 128 | 1.88 s | 7.5 s | 15.0 s |
| 140 | 1.71 s | 6.9 s | 13.7 s |

bar seconds = 60 × 4 / bpm. Cut on the downbeat (beat 1) of a bar; at phrase changes (every 4/8 bars) in verses; up to every bar in choruses. Ready the next camera one bar before the take. Dissolve lengths on ballads: 1-2 beats (0.5-1.7 s at 70 bpm).

## 5. Shot-length guidance (average, live)

| Content | Typical shot length |
|---|---|
| News single (read) | 5-15 s, often the whole story intro |
| Interview Q/A | 4-10 s, reactions 1.5-3 s |
| Talk/panel banter | 3-8 s |
| Music verse | 4-8 s (phrase) |
| Music chorus / dance | 1-4 s |
| Sport live play | 10-60 s on main camera |
| Replays | 3-8 s per angle |

## 6. Transition defaults

| Transition | Duration | Use |
|---|---|---|
| Cut | 0 | default |
| Mix / dissolve | 15-30 frames (0.5-1 s) | time passage, ballads, into/out of VT |
| Slow mix | 2-3 s | music endings, montages |
| Fade to/from black | 0.5-1.5 s | programme open/close, breaks |
| Wipe/stinger | per graphics package | sport replays in/out |

## 7. Lens equivalents for broadcast cameras

2/3" B4 lenses: crop ≈ 2.7x vs full frame (diag. 11 mm vs 43.3 mm). Studio zoom 9-198 mm (22x) ≈ 24-535 mm FF. Sports box lens up to 1000+ mm ≈ 2700 mm FF. Use this when emulating broadcast perspective in virtual cameras: TV singles are usually shot long (eq. 85-200 mm FF) from 3-6 m, which flattens faces and keeps cameras out of shot.
