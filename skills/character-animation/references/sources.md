# Sources

"Checked" = the specific claim used here was confirmed against the source page or an
official listing during research on 2026-10-11. Others are standard references cited from
their known content; check page numbers before quoting.

## Animation craft (books and papers)

- Lasseter, J. (1987). Principles of traditional animation applied to 3D computer animation.
  *SIGGRAPH '87 / Computer Graphics* 21(4), 35-44. doi:10.1145/37401.37407. PDF:
  https://www.evl.uic.edu/aej/527/papers/lasseter.pdf (Checked.)
- Thomas, F., and Johnston, O. (1981). *The Illusion of Life: Disney Animation.* Abbeville Press.
- Williams, R. (2001; expanded 2009). *The Animator's Survival Kit.* Faber & Faber. Walk
  timing on 4s/6s/8s/12s/16s; overlap, successive breaking of joints.
- Hooks, E. (2017). *Acting for Animators* (4th ed.). Routledge.
- Cooper, J. (2021). *Game Anim: Video Game Animation Explained* (2nd ed.). CRC Press.
  Idles, twinning, game animation pipelines.
- Menache, A. (2011). *Understanding Motion Capture for Computer Animation* (2nd ed.).
  Morgan Kaufmann.
- Kitagawa, M., and Windsor, B. (2008). *MoCap for Artists.* Focal Press.

## Gesture and conversation

- McNeill, D. (1992). *Hand and Mind.* University of Chicago Press. Gesture types, gesture space.
- Kendon, A. (2004). *Gesture: Visible Action as Utterance.* Cambridge University Press.
  Gesture unit/phrase; preparation, stroke, hold, retraction.
- Kendon, A. (1967). Some functions of gaze-direction in social interaction. *Acta
  Psychologica* 26, 22-63.
- Loehr, D. P. (2012). Temporal, structural, and pragmatic synchrony between intonation and
  gesture. *Laboratory Phonology* 3(1).
- Leonard, T., and Cummins, F. (2011). The temporal relation between beat gestures and
  speech. *Language and Cognitive Processes* 26(10), 1457-1471.
- Cassell, J., Vilhjálmsson, H., and Bickmore, T. (2001). BEAT: the Behavior Expression
  Animation Toolkit. *SIGGRAPH 2001.*
- See also on-camera-performance/references/sources.md for eye, blink, head-motion studies.

## Biomechanics

- Gait cadence, stance/swing split, COM vertical displacement (~5 cm, Saunders et al. 1953
  determinants of gait): AAPM&R "Biomechanics of normal gait"
  https://now.aapmr.org/biomechanics-normal-gait/ ; OUHSC kinematics of gait
  https://ouhsc.edu/bserdac/dthompso/web/gait/KNMATICS/gait.htm (Checked via search summaries.)
- Saunders, J. B., Inman, V. T., and Eberhart, H. D. (1953). The major determinants in normal
  and pathological gait. *J Bone Joint Surg Am* 35(3), 543-558.
- Winter, D. A. (2009). *Biomechanics and Motor Control of Human Movement* (4th ed.). Wiley.
  Filtering of marker data, residual analysis, COM.
- Joint ROM: American Academy of Orthopaedic Surgeons norms (as summarised in standard
  clinical tables); treat as approximate.

## Mocap cleanup

- Kovar, L., Schreiner, J., and Gleicher, M. (2002). Footskate cleanup for motion capture
  editing. *ACM SCA 2002.* https://research.cs.wisc.edu/graphics/Gallery/kovar.vol/Cleanup
  (Checked: blends corrections into neighbouring frames; allows small leg-length change;
  knee popping.)
- Mourot, L., et al. (2022). UnderPressure: deep learning for foot contact detection, ground
  reaction force estimation and footskate cleanup. *Computer Graphics Forum (SCA 2022)*.
  https://diglib.eg.org/handle/10.1111/cgf14635 (Checked.)
- Autodesk MotionBuilder Butterworth filter docs:
  https://download.autodesk.com/global/docs/motionbuilder2014/en-us/files/Filtering_Butterworth_filter_.htm
  (Checked.)
- 6 Hz 4th-order zero-lag Butterworth as biomechanics default: e.g. K2MUSE dataset
  https://arxiv.org/pdf/2504.14602 (Checked.)
- MoCap Online cleanup guide (6-12 Hz body, filter conservatively):
  https://mocaponline.com/blogs/mocap-news/mocap-data-cleanup-workflow (vendor blog; Checked.)

## Game animation tech talks

- Clavet, S. (2016). Motion Matching and The Road to Next-Gen Animation. GDC 2016.
  https://gdcvault.com/play/1023280/Motion-Matching-and-The-Road (Checked.) Write-up:
  https://www.gameanim.com/?p=13538
- Holden, D., Kanoun, O., Perepichka, M., and Popa, T. (2020). Learned Motion Matching.
  *ACM TOG (SIGGRAPH 2020)* 39(4).
- Bollo, D. (2018). Inertialization: High-Performance Animation Transitions in 'Gears of War'.
  GDC 2018. https://www.gdcvault.com/play/1025165/Inertialization (Checked.) SIGGRAPH 2017
  talk PDF: https://history.siggraph.org/wp-content/uploads/2022/09/2017-Talks-Bollo_High-Performance-Animation-in-Gears-of-War-4.pdf
- Mach, M., and Zhuravlov, M. (2021). Motion Matching in The Last of Us Part II. GDC 2021.
  https://www.naughtydog.com/blog/naughty_dog_at_gdc_2021 (Checked.)
- Tomsiński, P. (2016). Behind the Scenes of Cinematic Dialogues in The Witcher 3: Wild Hunt.
  GDC 2016. https://gdcvault.com/play/1022988/Behind-the-Scenes-of-Cinematic (Checked;
  numbers via https://www.tweaktown.com/news/51166/cdpr-reveals-science-behind-witcher-3s-dialogue-animations/index.html)

## Unreal Engine (Epic documentation)

- Pose Warping: https://dev.epicgames.com/documentation/en-us/unreal-engine/pose-warping-in-unreal-engine (Checked.)
- Distance Matching: https://dev.epicgames.com/documentation/en-us/unreal-engine/distance-matching-in-unreal-engine (Checked.)
- Animation in Lyra: https://dev.epicgames.com/documentation/en-us/unreal-engine/animation-in-lyra-sample-game-in-unreal-engine
- Adapting Lyra animation (15-20 % play-rate/stride limit): https://www.unrealengine.com/tech-blog/adapting-lyra-animation-to-your-ue5-game (Checked.)
- Motion Matching: https://dev.epicgames.com/documentation/en-us/unreal-engine/motion-matching-in-unreal-engine
  and FAnimNode_MotionMatching API (BlendTime with inertialization): https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/PoseSearch/FAnimNode_MotionMatching (Checked.)
- Animating with Control Rig in Sequencer (Layered Control Rig, Order starting at 100, Backwards
  Solve requirement): https://dev.epicgames.com/documentation/en-us/unreal-engine/animating-with-control-rig-in-unreal-engine (Checked via summary.)
- FK Control Rig (additive, Edit With FK Control Rig): https://dev.epicgames.com/documentation/en-us/unreal-engine/fk-control-rig-in-unreal-engine (Checked.)
- UE 5.5 release notes (Animation Layers in Sequencer): https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-5-release-notes (Checked via summary.)
- ControlRigSequencerLibrary Python: https://dev.epicgames.com/documentation/en-us/unreal-engine/python-api/class/ControlRigSequencerLibrary
- MetaHuman Animator: https://dev.epicgames.com/documentation/metahuman/metahuman-animator (Checked.)
- MetaHuman 5.6 release (real-time, audio-driven, any Live Link camera): https://metahuman.com/news/metahuman-leaves-early-access-with-a-feature-packed-new-release (Checked.)

## Uncanny valley and perception

- Mori, M. (1970/2012). The uncanny valley (K. F. MacDorman and N. Kageki, trans.).
  *IEEE Robotics & Automation Magazine* 19(2), 98-100.
- Hodgins, J., Jörg, S., O'Sullivan, C., Park, S. I., and Mahler, M. (2010). The saliency of
  anomalies in animated human characters. *ACM Transactions on Applied Perception* 7(4).
- Kätsyri, J., Förger, K., Mäkäräinen, M., and Takala, T. (2015). A review of empirical
  evidence on different uncanny valley hypotheses. *Frontiers in Psychology* 6:390.
- McDonnell, R., Breidt, M., and Bülthoff, H. H. (2012). Render me real? Investigating the
  effect of render style on the perception of animated virtual humans. *ACM TOG (SIGGRAPH
  2012)* 31(4).

## Studio background (secondary)

- Naughty Dog motion matching coverage (Newman quote, Mach reel): https://gamingbolt.com/the-last-of-us-part-2s-new-motion-mapping-technique-provides-incredible-next-gen-leap-in-animations ; https://vimeo.com/433024043
- TLOU2 in-game facial animation (Paciello): https://www.gameanim.com/?p=59355
- MetaHuman Animator launch (iPhone 12+, Technoprops stereo HMC, timecode): https://www.metahuman.com/news/delivering-high-quality-facial-animation-in-minutes-metahuman-animator-is-now-available (Checked.)
- Weta FX APFS, ILM capture pipelines, Hellblade real-time capture: public talks and trade
  press (fxguide, befores & afters); verify specifics before quoting.
