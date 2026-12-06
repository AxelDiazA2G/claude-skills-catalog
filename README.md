# Claude skills catalog

Every skill we used with Claude Code while building a streetwear brand, a video studio and a few side projects, in one place. **128 skills are in this repo**, each with its original licence. The rest are listed with a link to where they live.

A skill is a folder with a `SKILL.md` file. Claude reads it when a task matches the description, then follows the instructions inside.

## Install one

```bash
git clone https://github.com/AxelDiazA2G/claude-skills-catalog
```

```bash
cp -R claude-skills-catalog/skills/critique ~/.claude/skills/
```

Restart Claude Code and the skill shows up. To put one in a single project instead, copy it into that project's `.claude/skills/` folder. The `higgsfield-*` prompting skills also need `skills/shared/` next to them. The agent in `agents/` goes in `~/.claude/agents/`.

## Most used

Counted from Claude Code session history on our machine (about the last three months, 1695 skill loads in all). "Sessions" is how many separate conversations used it.

| # | Skill | Loads | Sessions | What it does |
|---|---|---:|---:|---|
| 1 | [critique](skills/critique) | 256 | 178 | A structured design-critique protocol that turns "looks off" into ranked, concrete changes with exact values (px, ms, curves, colors) — never vibes. |
| 2 | [typography-and-layout](skills/typography-and-layout) | 185 | 113 | Typography with intent and composition with rhythm — type pairing, modular scale systems, grids (and when to break them), negative space, and visual hierarchy. |
| 3 | [design-direction](skills/design-direction) | 133 | 91 | Establish a deliberate aesthetic point of view before building anything visual. |
| 4 | artifact-design | 98 | 65 | Design pass and runtime features for published Artifact pages. |
| 5 | [design-taste-frontend](skills/design-taste-frontend) | 95 | 56 | Anti-slop web design: art direction, real photos, one system, and a checker that reviews the page in a real browser before it ships. |
| 6 | built-in-browser | 94 | 82 | Driving the browser pane inside the Claude desktop app. |
| 7 | chrome-browser | 93 | 70 | Driving your real Chrome through the Claude in Chrome extension. |
| 8 | [color](skills/color) | 92 | 59 | Build perceptually coherent color systems in OKLCH — palettes, ramps, semantic tokens, dark/light theme families, and contrast discipline. |
| 9 | [motion-design](skills/motion-design) | 79 | 50 | Applies motion design principles to create emotionally-driven, technically sound animations and transitions. |
| 10 | [frontend-design](skills/frontend-design) | 55 | 39 | Create distinctive, production-grade frontend interfaces with high design quality. |
| 11 | [motion](skills/motion) | 48 | 35 | Build animation that feels alive — and watch it before shipping. |
| 12 | treg (held back, see below) | 48 | 33 | Reach for this first for external or live data. |
| 13 | [prompt-craft](skills/prompt-craft) | 36 | 31 | The prompt-writing layer for every Narrow Gate image, video and 3D generation. |
| 14 | dataviz | 34 | 19 | Data visualisation and dashboards (ECharts). |
| 15 | [narrow-gate-stills](skills/narrow-gate-stills) | 32 | 23 | Make Narrow Gate brand stills and site plates end to end: cast shots of Eli, Mara, Noa and Caleb in Drop 001 garments through MachGen, empty 4K background plates, QC,… |
| 16 | [illustrate](skills/illustrate) | 25 | 19 | Produce brand and visual assets — logos, wordmarks, favicons, icon sets, illustration, and marketing graphics — with a render-and-inspect loop so nothing ships unseen. |
| 17 | deep-research | 22 | 16 | Multi-source research reports with sub-agents. |
| 18 | [narrow-gate-hooks](skills/narrow-gate-hooks) | 17 | 12 | Make Narrow Gate short-form videos (TikTok, Reels, Shorts) that hook in the first 2 seconds, built from proven top niche videos rather than taste. |
| 19 | [data-storytelling](skills/data-storytelling) | 17 | 9 | Transform data into compelling narratives using visualization, context, and persuasive structure. |
| 20 | [fashion-editorial-direction](skills/fashion-editorial-direction) | 13 | 10 | Art-direct AI fashion and streetwear photography and ads with models: lookbooks, editorial stills, flash and film street candids, carousels and short model clips that… |

## Everything, by area

"Loads" is the same count as above; `·` means installed but not loaded in the history we still have. "Source: ours" means we wrote it in our own sessions.

### Design and front end

Art direction, type, colour, critique and web UI. The ones we reach for on every visual job.

| Skill | What it does | Loads | Source |
|---|---|---:|---|
| [critique](skills/critique) | A structured design-critique protocol that turns "looks off" into ranked, concrete changes with exact values (px, ms, curves, colors) — never vibes. | 256 | [Atelier (jangles-byte)](https://github.com/jangles-byte/atelier), MIT |
| [typography-and-layout](skills/typography-and-layout) | Typography with intent and composition with rhythm — type pairing, modular scale systems, grids (and when to break them), negative space, and visual hierarchy. | 185 | [Atelier (jangles-byte)](https://github.com/jangles-byte/atelier), MIT |
| [design-direction](skills/design-direction) | Establish a deliberate aesthetic point of view before building anything visual. | 133 | [Atelier (jangles-byte)](https://github.com/jangles-byte/atelier), MIT |
| [design-taste-frontend](skills/design-taste-frontend) | Anti-slop web design: art direction, real photos, one system, and a checker that reviews the page in a real browser before it ships. | 95 | [taste-skill (Leonxlnx)](https://github.com/Leonxlnx/taste-skill), MIT |
| [color](skills/color) | Build perceptually coherent color systems in OKLCH — palettes, ramps, semantic tokens, dark/light theme families, and contrast discipline. | 92 | [Atelier (jangles-byte)](https://github.com/jangles-byte/atelier), MIT |
| [motion-design](skills/motion-design) | Applies motion design principles to create emotionally-driven, technically sound animations and transitions. | 79 | LottieFiles, MIT |
| [frontend-design](skills/frontend-design) | Create distinctive, production-grade frontend interfaces with high design quality. | 55 | [Anthropic, frontend-design plugin](https://github.com/anthropics/claude-code/tree/main/plugins/frontend-design), Apache-2.0 |
| [motion](skills/motion) | Build animation that feels alive — and watch it before shipping. | 48 | [Atelier (jangles-byte)](https://github.com/jangles-byte/atelier), MIT |
| [illustrate](skills/illustrate) | Produce brand and visual assets — logos, wordmarks, favicons, icon sets, illustration, and marketing graphics — with a render-and-inspect loop so nothing ships unseen. | 25 | Will Curran (Code Katz), MIT |
| [data-storytelling](skills/data-storytelling) | Transform data into compelling narratives using visualization, context, and persuasive structure. | 17 | [wshobson/agents](https://github.com/wshobson/agents), MIT |
| [performance-craft](skills/performance-craft) | Design that holds its frame rate — because janky motion is failed design, not a separate engineering concern. | 11 | [Atelier (jangles-byte)](https://github.com/jangles-byte/atelier), MIT |
| [anatomy](skills/anatomy) | Build crafted, highly detailed, interactive isometric SVG figures that explain a technical idea as a real physical object (a test rig, a dial gauge, a cabinet of… | 11 | [wheresryan22](https://github.com/wheresryan22/anatomy), MIT |
| [ui-sound-design](skills/ui-sound-design) | Programmatic UI sound design using Web Audio API and Tone.js. | 4 | dannyjpwilliams, MIT |
| [style-atlas](skills/style-atlas) | Real-world art, drawing, print, design and lettering styles for inspiration beyond our own taste. | · | ours |
| [generative-motion](skills/generative-motion) | Make beautiful algorithmic animation — flow fields, particle systems with trails, strange attractors, slime-mold and boid simulations, reaction-diffusion, domain-warped… | · | [Atelier (jangles-byte)](https://github.com/jangles-byte/atelier), MIT |
| [logo-design](skills/logo-design) | Professional logo and brand-mark design, from brief to production files. | · | kaankiziltug, MIT |
| [algorithmic-art](skills/algorithmic-art) | Creating algorithmic art using p5.js with seeded randomness and interactive parameter exploration. | · | [Anthropic example skills](https://github.com/anthropics/skills), Apache-2.0 |
| [canvas-design](skills/canvas-design) | Create beautiful visual art in .png and .pdf documents using design philosophy. | · | [Anthropic example skills](https://github.com/anthropics/skills), Apache-2.0 |
| [motion-dev-animations](skills/motion-dev-animations) | Creates 120fps GPU-accelerated animations with Motion.dev (Framer Motion successor) for React, Next.js, Svelte, and Astro projects. | · | [199-biotechnologies](https://github.com/199-biotechnologies/motion-dev-animations-skill), MIT |
| [figma](skills/figma) | Bring Figma into a HyperFrames video - rendered assets, brand tokens, components, storyboard frames as reconstructed motion (frames read as states, not slides), shaders… | · | [HyperFrames (HeyGen)](https://github.com/heygen-com/hyperframes), Apache-2.0 |
| [refero-design-direction](skills/refero-design-direction) | Select and adapt live Refero Styles references (styles.refero.design, 2,000+ design systems taken from real product websites, each as a DESIGN.md) into a… | · | ours |

### Film craft and directing

Real camera, lighting, set and performance rules, written for an AI and Unreal studio.

| Skill | What it does | Loads | Source |
|---|---|---:|---|
| [cinematic-camera](skills/cinematic-camera) | Make code-rendered video look shot on a real camera rather than animated. | 8 | ours |
| [photoreal-rendering](skills/photoreal-rendering) | Make Unreal Engine 5.8 / MetaHuman (and any real-time or offline CG) renders read as photographed footage instead of "Unreal", "game-looking", "CG" or "plastic". | 6 | ours |
| [cinematic-director](skills/cinematic-director) | Acts as a director and previs supervisor for film, video, and AI filmmaking. | 4 | [DirectorSKILL](https://github.com/wuwangzhang1216/DirectorSKILL), MIT |
| [lighting-design](skills/lighting-design) | Design and QC real-world production lighting with numbers, the way gaffers and DPs actually do it, then carry it into Unreal Engine 5 and 2.5D compositing. | 3 | ours |
| [camera-operation](skills/camera-operation) | How real camera crews operate a single camera on film, TV drama, documentary and commercials, turned into rules with numbers an agent can apply to any shot, virtual… | 3 | ours |
| [set-design](skills/set-design) | Design and build sets the way real production designers and broadcast scenic firms do, with numbers. | 3 | ours |
| [on-camera-performance](skills/on-camera-performance) | Directs and QCs how a human or digital human performs to camera, based on real broadcast, film, and documentary practice plus measured behaviour research. | 3 | ours |
| [character-animation](skills/character-animation) | Makes CG humans move like real people, using documented methods from feature animation (Pixar, Disney), AAA games (Naughty Dog, Ubisoft, CD Projekt RED, The Coalition,… | 2 | ours |
| [rigging-retargeting](skills/rigging-retargeting) | Production rules and reference code for skeletons, rigs and retargeting of CG humans in Unreal Engine 5.4-5.8 and Blender. | 1 | ours |
| [multicam-directing](skills/multicam-directing) | Direct and switch multi-camera coverage the way live and as-live TV crews and multi-camera film units actually work. | · | ours |
| [ue-project-context](skills/ue-project-context) | Use when creating, refreshing or repairing `.agents/ue-project-context.md`, the project document every other UE skill reads first. | · | [quodsoler, adapted by us for UE 5.8](https://github.com/quodsoler/unreal-engine-skills), MIT |
| [ue-sequencer-cinematics](skills/ue-sequencer-cinematics) | Use when playing Level Sequences from C++, building cutscenes or in-game camera moments, binding actors to sequence tracks at runtime, wiring Sequencer event tracks, or… | · | [quodsoler, adapted by us for UE 5.8](https://github.com/quodsoler/unreal-engine-skills), MIT |
| [ue-animation-system](skills/ue-animation-system) | Use when writing or debugging Unreal Engine animation C++: AnimInstance subclasses, thread-safe update, FAnimInstanceProxy, montage playback and delegates, anim… | · | [quodsoler, adapted by us for UE 5.8](https://github.com/quodsoler/unreal-engine-skills), MIT |
| [ue-materials-rendering](skills/ue-materials-rendering) | Use when writing C++ for materials or rendering — dynamic material instances, material parameter collections, render targets, scene capture, post process, decals,… | · | [quodsoler, adapted by us for UE 5.8](https://github.com/quodsoler/unreal-engine-skills), MIT |
| [ue-editor-tools](skills/ue-editor-tools) | Use when extending the Unreal Editor from C++ with detail customizations, editor utility widgets, menus, editor modes, asset definitions or editor subsystems. | · | [quodsoler, adapted by us for UE 5.8](https://github.com/quodsoler/unreal-engine-skills), MIT |

### Video editing with HyperFrames

HTML-to-video by HeyGen: cuts, captions, overlays and finished renders from footage or from scratch.

| Skill | What it does | Loads | Source |
|---|---|---:|---|
| [hyperframes](skills/hyperframes) | Read first to make, edit, animate or render any video with HyperFrames (HTML rendered to video), including launch films, explainers, music videos, charts, maps, vertical… | 11 | [HyperFrames (HeyGen)](https://github.com/heygen-com/hyperframes), Apache-2.0 |
| [media-use](skills/media-use) | Get or make any media for a HyperFrames video - music, sound effects, images, icons, logos, voiceover, avatar and generated video, transcripts, cutouts, colour grades… | 2 | [HyperFrames (HeyGen)](https://github.com/heygen-com/hyperframes), Apache-2.0 |
| [talking-head-recut](skills/talking-head-recut) | Package an existing talking-head / interview / podcast video with timed, designed GRAPHIC OVERLAY cards — kinetic titles, lower-thirds, data callouts, quotes, side… | 2 | [HyperFrames (HeyGen)](https://github.com/heygen-com/hyperframes), Apache-2.0 |
| [hyperframes-core](skills/hyperframes-core) | The HyperFrames composition contract — build one renderable project. | 1 | [HyperFrames (HeyGen)](https://github.com/heygen-com/hyperframes), Apache-2.0 |
| [hyperframes-cli](skills/hyperframes-cli) | The HyperFrames CLI by job - scaffold, check, look at frames, edit the timeline, preview, render locally or in the cloud, publish, project history - plus reading its… | · | [HyperFrames (HeyGen)](https://github.com/heygen-com/hyperframes), Apache-2.0 |
| [hyperframes-animation](skills/hyperframes-animation) | All animation knowledge for HyperFrames — atomic motion rules, multi-phase scene blueprints, scene transitions, broader motion-design techniques, AND the seven runtime… | · | [HyperFrames (HeyGen)](https://github.com/heygen-com/hyperframes), Apache-2.0 |
| [hyperframes-creative](skills/hyperframes-creative) | Non-animation creative direction for HyperFrames videos. | · | [HyperFrames (HeyGen)](https://github.com/heygen-com/hyperframes), Apache-2.0 |
| [hyperframes-audio](skills/hyperframes-audio) | Use when audio already placed in a HyperFrames composition needs to be mixed: fade-in/fade-out, crossfade, track gain or volume, volume automation, ducking, a music bed… | · | [HyperFrames (HeyGen)](https://github.com/heygen-com/hyperframes), Apache-2.0 |
| [hyperframes-keyframes](skills/hyperframes-keyframes) | Use when a HyperFrames composition needs a punch-in, punch-out, zoom, reframe, Ken Burns treatment, camera move, visual match/whip handoff, or other seek-safe 2D/3D… | · | [HyperFrames (HeyGen)](https://github.com/heygen-com/hyperframes), Apache-2.0 |
| [hyperframes-registry](skills/hyperframes-registry) | About 450 ready-made HyperFrames blocks and components installed as editable source - transitions, overlays, titles, kinetic type, captions, charts, map overlays, 3D,… | · | [HyperFrames (HeyGen)](https://github.com/heygen-com/hyperframes), Apache-2.0 |
| [hyperframes-studio](skills/hyperframes-studio) | Use when working with a person on a HyperFrames project in Studio: first, whether their message asks for a change at all (questions, loose ideas and "don't change… | · | [HyperFrames (HeyGen)](https://github.com/heygen-com/hyperframes), Apache-2.0 |
| [embedded-captions](skills/embedded-captions) | Add captions or subtitles to an existing single-subject talking-head video without editing the footage. | · | [HyperFrames (HeyGen)](https://github.com/heygen-com/hyperframes), Apache-2.0 |
| [general-video](skills/general-video) | Author or edit a custom HyperFrames composition when no specialized workflow fits, or when BRIEF.md sets flow: companion. | · | [HyperFrames (HeyGen)](https://github.com/heygen-com/hyperframes), Apache-2.0 |
| [music-to-video](skills/music-to-video) | Turn a music track (an audio file, a video to pull audio from, or a track generated from a mood brief) into a beat-synced video — lyric video, slideshow, or kinetic… | · | [HyperFrames (HeyGen)](https://github.com/heygen-com/hyperframes), Apache-2.0 |
| [motion-graphics](skills/motion-graphics) | A short, design-led motion graphic where motion is the message — kinetic typography, stat count-up, chart/data-viz hit, logo sting / brand lockup, lower-third / callout… | · | [HyperFrames (HeyGen)](https://github.com/heygen-com/hyperframes), Apache-2.0 |
| [faceless-explainer](skills/faceless-explainer) | Turn arbitrary text — an article, notes, a topic, a brief — into a faceless explainer video: there is no site or footage to capture, so the visuals are invented per… | · | [HyperFrames (HeyGen)](https://github.com/heygen-com/hyperframes), Apache-2.0 |
| [product-launch-video](skills/product-launch-video) | Turn a product or marketing URL, pasted script, or brief into a product launch / promo video — SaaS promos, feature reveals, product demos, app and company launches. | · | [HyperFrames (HeyGen)](https://github.com/heygen-com/hyperframes), Apache-2.0 |
| [slideshow](skills/slideshow) | Build a HyperFrames slideshow to present live - slides, fragment reveals, branching hotspots and presenter mode with speaker notes, served by `hyperframes present` - or… | · | [HyperFrames (HeyGen)](https://github.com/heygen-com/hyperframes), Apache-2.0 |

### Code-rendered motion

Motion graphics drawn in code: fframes (Rust), GSAP, Three.js, plus our designer roles.

| Skill | What it does | Loads | Source |
|---|---|---:|---|
| [fframes-video](skills/fframes-video) | DEFAULT engine for videos made FROM SCRATCH in code, with no existing footage to edit: motion graphics, explainers, promos, launch films, title cards, kinetic… | 11 | [fframes](https://github.com/dmtrKovalenko/fframes), MIT |
| [color-grade](skills/color-grade) | Generate .cube 3D LUTs for color correction in DaVinci Resolve and Adobe Premiere Pro. | 9 | Isaac Rowntree, MIT |
| [launch-film](skills/launch-film) | Make a studio-grade 2D launch film (product launch video, app promo, feature reveal, keynote-style reel) entirely in code. | 3 | ours |
| [animator](skills/animator) | Animate rigged 2D characters and creatures made in code (SVG parts with joint transforms in fframes, HyperFrames/HTML, canvas) so they act instead of wiggle: acting… | 2 | ours |
| [character-designer](skills/character-designer) | MANDATORY before drawing any character, mascot, presenter, creature or person in code (SVG, fframes, canvas, HTML, Three.js), and before showing any character concept to… | 2 | ours |
| [gsap-performance](skills/gsap-performance) | Official GSAP skill for performance — prefer transforms, avoid layout thrashing, will-change, batching. | 2 | [GreenSock](https://github.com/greensock/gsap-skills), MIT |
| [motion-designer](skills/motion-designer) | Direct an animated video the way a motion-design studio does before anything is drawn: brief, beat sheet, animatic at real timing, colour script, 2–3 style frames, a… | 1 | ours |
| [fx-animator](skills/fx-animator) | MANDATORY before animating any effect in a video drawn in code (SVG/fframes/canvas): smoke, gunsmoke, volcanic plumes, fire, explosions, impact dust, debris, sparks,… | · | ours |
| [asset-creator](skills/asset-creator) | Design and build animation-ready assets in code (hand-authored vector: SVG, or fframes `svgr`, canvas or HTML): characters with model sheets (silhouette exploration,… | · | ours |
| [background-designer](skills/background-designer) | MANDATORY before drawing any background, environment, set, landscape, sky, water, interior or city in code (SVG, fframes, canvas, HTML, Three.js), and before showing any… | · | ours |
| [graphics-package-designer](skills/graphics-package-designer) | MANDATORY before putting any text or graphic device on screen in a video made in code: captions, hook text, date, place and name labels, notes, lower thirds, title and… | · | ours |
| [infographic-designer](skills/infographic-designer) | MANDATORY before drawing any explanatory graphic inside a video made in code: counters, odometers, clocks, charts, live traces, rulers for scale, timelines, Isotype… | · | ours |
| [map-designer](skills/map-designer) | MANDATORY before drawing any map, route, border, campaign or locator in a video made in code (SVG/fframes/canvas/HTML, drawn from offline vector geodata, no live tiles). | · | ours |
| [auto-subtitles](skills/auto-subtitles) | Auto-generate styled hardcoded subtitles from speech for any video. | · | sketch-man, MIT |
| [storyboard](skills/storyboard) | Use when a video idea, outline, or script needs a printable storyboard: crude sketched frames, six to a landscape page, with the shot, the audio, and the on-screen text… | · | [Sam Gutentag](https://github.com/samgutentag/storyboard-skill), MIT |
| [gsap-core](skills/gsap-core) | Official GSAP skill for the core API — gsap.to(), from(), fromTo(), easing, duration, stagger, defaults, gsap.matchMedia() (responsive, prefers-reduced-motion). | · | [GreenSock](https://github.com/greensock/gsap-skills), MIT |
| [gsap-timeline](skills/gsap-timeline) | Official GSAP skill for timelines — gsap.timeline(), position parameter, nesting, playback. | · | [GreenSock](https://github.com/greensock/gsap-skills), MIT |
| [gsap-plugins](skills/gsap-plugins) | Official GSAP skill for GSAP plugins — registration, ScrollToPlugin, ScrollSmoother, Flip, Draggable, Inertia, Observer, SplitText, ScrambleText, SVG and physics… | · | [GreenSock](https://github.com/greensock/gsap-skills), MIT |
| [gsap-scrolltrigger](skills/gsap-scrolltrigger) | Official GSAP skill for ScrollTrigger — scroll-linked animations, pinning, scrub, triggers. | · | [GreenSock](https://github.com/greensock/gsap-skills), MIT |
| [gsap-utils](skills/gsap-utils) | Official GSAP skill for gsap.utils — clamp, mapRange, normalize, interpolate, random, snap, toArray, wrap, pipe. | · | [GreenSock](https://github.com/greensock/gsap-skills), MIT |
| [gsap-react](skills/gsap-react) | Official GSAP skill for React — useGSAP hook, refs, gsap.context(), cleanup. | · | [GreenSock](https://github.com/greensock/gsap-skills), MIT |
| [gsap-frameworks](skills/gsap-frameworks) | Official GSAP skill for Vue, Svelte, and other non-React frameworks — lifecycle, scoping selectors, cleanup on unmount. | · | [GreenSock](https://github.com/greensock/gsap-skills), MIT |
| [threejs-fundamentals](skills/threejs-fundamentals) | Three.js scene setup, cameras, renderer, Object3D hierarchy, coordinate systems. | · | [CloudAI-X](https://github.com/CloudAI-X/threejs-skills), MIT |
| [threejs-geometry](skills/threejs-geometry) | Three.js geometry creation - built-in shapes, BufferGeometry, custom geometry, instancing. | · | [CloudAI-X](https://github.com/CloudAI-X/threejs-skills), MIT |
| [threejs-materials](skills/threejs-materials) | Three.js materials - PBR, basic, phong, shader materials, material properties. | · | [CloudAI-X](https://github.com/CloudAI-X/threejs-skills), MIT |
| [threejs-lighting](skills/threejs-lighting) | Three.js lighting - light types, shadows, environment lighting. | · | [CloudAI-X](https://github.com/CloudAI-X/threejs-skills), MIT |
| [threejs-textures](skills/threejs-textures) | Three.js textures - texture types, UV mapping, environment maps, texture settings. | · | [CloudAI-X](https://github.com/CloudAI-X/threejs-skills), MIT |
| [threejs-shaders](skills/threejs-shaders) | Three.js shaders - GLSL, ShaderMaterial, uniforms, custom effects. | · | [CloudAI-X](https://github.com/CloudAI-X/threejs-skills), MIT |
| [threejs-loaders](skills/threejs-loaders) | Three.js asset loading - GLTF, textures, images, models, async patterns. | · | [CloudAI-X](https://github.com/CloudAI-X/threejs-skills), MIT |
| [threejs-animation](skills/threejs-animation) | Three.js animation - keyframe animation, skeletal animation, morph targets, animation mixing. | · | [CloudAI-X](https://github.com/CloudAI-X/threejs-skills), MIT |
| [threejs-interaction](skills/threejs-interaction) | Three.js interaction - raycasting, controls, mouse/touch input, object selection. | · | [CloudAI-X](https://github.com/CloudAI-X/threejs-skills), MIT |
| [threejs-postprocessing](skills/threejs-postprocessing) | Three.js post-processing - EffectComposer, bloom, DOF, screen effects. | · | [CloudAI-X](https://github.com/CloudAI-X/threejs-skills), MIT |

### AI image and video generation

Prompting Higgsfield, Seedance, Kling and friends, and art-directing fashion shoots.

| Skill | What it does | Loads | Source |
|---|---|---:|---|
| [prompt-craft](skills/prompt-craft) | The prompt-writing layer for every Narrow Gate image, video and 3D generation. | 36 | ours |
| [fashion-editorial-direction](skills/fashion-editorial-direction) | Art-direct AI fashion and streetwear photography and ads with models: lookbooks, editorial stills, flash and film street candids, carousels and short model clips that… | 13 | ours |
| [higgsfield-camera](skills/higgsfield-camera) | Use when the user asks about camera movements, shot types, or how to describe camera behavior in a Higgsfield prompt. | 4 | O-Side Media, extended by us, MIT |
| [higgsfield-cinema](skills/higgsfield-cinema) | Guides users through professional filmmaking workflows in Higgsfield Cinema Studio, including creating multi-shot sequences, configuring optical stacks, applying color… | 3 | O-Side Media, extended by us, MIT |
| [higgsfield-acting](skills/higgsfield-acting) | Writes the character-performance layer of a video prompt as behavior under pressure, not displayed emotion — objective, obstacle, tactics, beats, subtext, listening,… | 3 | O-Side Media, extended by us, MIT |
| [higgsfield-motion](skills/higgsfield-motion) | Use when the user wants to apply a named Higgsfield motion preset, asks about VFX presets, transformation effects, elemental effects, or transition presets. | 3 | O-Side Media, extended by us, MIT |
| [higgsfield-shotlist-director](skills/higgsfield-shotlist-director) | Turns a brief, script, scene breakdown, treatment, or story idea into ONE connected director's shotlist for Seedance 2.0 — a single editable HTML artifact with a global… | 3 | O-Side Media, extended by us, MIT |
| [higgsfield-generate](skills/higgsfield-generate) | Generate images/videos/3D assets/audio via Higgsfield AI. | 2 | [Higgsfield](https://github.com/higgsfield-ai/skills), MIT |
| [higgsfield-seedance-2-5](skills/higgsfield-seedance-2-5) | Seedance 2.5 prompt director — the omni-reference dialect. | 1 | O-Side Media, extended by us, MIT |
| [higgsfield-product-photoshoot](skills/higgsfield-product-photoshoot) | Generate brand-quality product images through Higgsfield product-photoshoot prompt enhancement on GPT Image 2 / gpt_image_2. | 1 | [Higgsfield](https://github.com/higgsfield-ai/skills), MIT |
| [higgsfield-prompt](skills/higgsfield-prompt) | Use when building, writing, refining, or structuring a Higgsfield AI prompt. | · | O-Side Media, extended by us, MIT |
| [higgsfield-facs](skills/higgsfield-facs) | Controls facial expressions in Seedance 2.0 with FACS (Facial Action Coding System) Action Unit codes — muscle-level direction (AU12 = lip-corner puller, AU6 = cheek… | · | O-Side Media, extended by us, MIT |
| [higgsfield-style](skills/higgsfield-style) | Use when the user asks about visual styles, aesthetics, color grades, film looks, or how to set the tone and atmosphere of a Higgsfield generation. | · | O-Side Media, extended by us, MIT |
| [higgsfield-troubleshoot](skills/higgsfield-troubleshoot) | Use when a Higgsfield generation fails, produces poor quality, looks wrong, doesn't match the prompt, or the user needs to fix or improve an output. | · | O-Side Media, extended by us, MIT |
| [higgsfield-brandkit](skills/higgsfield-brandkit) | Create and extend complete visual brand systems through the Higgsfield CLI and bundled deterministic local tooling: palettes, SVG logo marks, typography, mockups, social… | · | [Higgsfield](https://github.com/higgsfield-ai/skills), MIT |
| [higgsfield-marketplace-cards](skills/higgsfield-marketplace-cards) | Generate marketplace product image cards through Higgsfield: compliant main image, secondary product images, and A+ style content modules. | · | [Higgsfield](https://github.com/higgsfield-ai/skills), MIT |
| [higgsfield-soul-id](skills/higgsfield-soul-id) | Train a Soul Character — a personalized model on a person's face that Higgsfield uses for identity-faithful image and video generation. | · | [Higgsfield](https://github.com/higgsfield-ai/skills), MIT |
| [higgsfield-video-explainer](skills/higgsfield-video-explainer) | Build a complete non-photoreal narrated explainer or story video from ordered 10-second blocks: one narrator, one universal style key, one Seed Audio take and one Gemini… | · | [Higgsfield](https://github.com/higgsfield-ai/skills), MIT |
| [higgsfield-websites](skills/higgsfield-websites) | Build, edit, and deploy full-stack websites, apps and games via the Higgsfield CLI (`higgsfield website …`). | · | [Higgsfield](https://github.com/higgsfield-ai/skills), MIT |
| [higgsfield-youtube-thumbnail](skills/higgsfield-youtube-thumbnail) | Create high-click-through YouTube thumbnails and vertical video covers through the Higgsfield CLI. | · | [Higgsfield](https://github.com/higgsfield-ai/skills), MIT |

### Voice and audio

Voice-overs, sound effects, music and local voice cloning.

| Skill | What it does | Loads | Source |
|---|---|---:|---|
| [elevenlabs-sound-effects](skills/elevenlabs-sound-effects) | Generate sound effects from text descriptions using ElevenLabs. | 5 | [ElevenLabs](https://github.com/elevenlabs/skills), MIT |
| [voicestudio](skills/voicestudio) | Generate local speech with saved or designed voices, transcribe audio, and automate dubbing or narration workflows through VoiceStudio's REST API or MCP server. | 4 | [VoiceStudio](https://github.com/debpalash/VoiceStudio), AGPL-3.0 |
| [elevenlabs-text-to-speech](skills/elevenlabs-text-to-speech) | Convert text to speech using ElevenLabs voice AI. | · | [ElevenLabs](https://github.com/elevenlabs/skills), MIT |
| [elevenlabs-music](skills/elevenlabs-music) | Generate music using ElevenLabs Music API. | · | [ElevenLabs](https://github.com/elevenlabs/skills), MIT |
| [elevenlabs-speech-to-text](skills/elevenlabs-speech-to-text) | Transcribe audio to text using ElevenLabs Scribe v2. | · | [ElevenLabs](https://github.com/elevenlabs/skills), MIT |
| [elevenlabs-dubbing](skills/elevenlabs-dubbing) | Dub audio and video into other languages using the ElevenLabs Dubbing API (dubbing_v2), preserving the original speakers' voices. | · | [ElevenLabs](https://github.com/elevenlabs/skills), MIT |
| [elevenlabs-voice-changer](skills/elevenlabs-voice-changer) | Transform the voice in an audio recording into a different target voice while preserving emotion, timing, and delivery using the ElevenLabs Voice Changer… | · | [ElevenLabs](https://github.com/elevenlabs/skills), MIT |
| [elevenlabs-voice-isolator](skills/elevenlabs-voice-isolator) | Remove background noise and isolate vocals/speech from audio using ElevenLabs Voice Isolator (audio isolation) API. | · | [ElevenLabs](https://github.com/elevenlabs/skills), MIT |
| [elevenlabs-setup-api-key](skills/elevenlabs-setup-api-key) | Guides users through setting up an ElevenLabs API key for REST API and SDK workflows. | · | [ElevenLabs](https://github.com/elevenlabs/skills), MIT |
| [voicestudio-maintainer](skills/voicestudio-maintainer) | Triage GitHub issues, review contributor pull requests, diagnose CI, and prepare explicitly requested releases for VoiceStudio's Electron desktop app and Python backend. | · | [VoiceStudio](https://github.com/debpalash/VoiceStudio), AGPL-3.0 |

### Writing and scripts

Short-form scripts and story structure.

| Skill | What it does | Loads | Source |
|---|---|---:|---|
| [script-writer](skills/script-writer) | Short-form video script writer. | 4 | [creator-skills (criscatalyst)](https://github.com/criscatalyst/creator-skills), MIT |

### Narrow Gate brand pipeline

Our own playbook for a print-on-demand streetwear brand: stills, hooks, UGC and finishing. They point at our internal tools, so read them as worked examples rather than install-and-run.

| Skill | What it does | Loads | Source |
|---|---|---:|---|
| [narrow-gate-stills](skills/narrow-gate-stills) | Make Narrow Gate brand stills and site plates end to end: cast shots of Eli, Mara, Noa and Caleb in Drop 001 garments through MachGen, empty 4K background plates, QC,… | 32 | ours |
| [narrow-gate-hooks](skills/narrow-gate-hooks) | Make Narrow Gate short-form videos (TikTok, Reels, Shorts) that hook in the first 2 seconds, built from proven top niche videos rather than taste. | 17 | ours |
| [narrow-gate-finishing](skills/narrow-gate-finishing) | Finish every Narrow Gate video, carousel, Story and still for TikTok, Instagram and Facebook with the house standard, so it survives platform compression and looks real… | 9 | ours |
| [ugc-studio](skills/ugc-studio) | Make Narrow Gate UGC-style short videos (TikTok, Reels, Shorts, TikTok Shop) from an idea and a product, backed by data: pick a proven template from a library of 25 real… | · | ours |

### n8n automation

Building n8n workflows with the n8n MCP server.

| Skill | What it does | Loads | Source |
|---|---|---:|---|
| [n8n-workflow-patterns](skills/n8n-workflow-patterns) | Proven workflow architectural patterns from real n8n workflows. | · | [n8n-skills (czlonkowski)](https://github.com/czlonkowski/n8n-skills), MIT |
| [n8n-mcp-tools-expert](skills/n8n-mcp-tools-expert) | Expert guide for using n8n-mcp MCP tools effectively. | · | [n8n-skills (czlonkowski)](https://github.com/czlonkowski/n8n-skills), MIT |
| [n8n-node-configuration](skills/n8n-node-configuration) | Operation-aware node configuration guidance. | · | [n8n-skills (czlonkowski)](https://github.com/czlonkowski/n8n-skills), MIT |
| [n8n-expression-syntax](skills/n8n-expression-syntax) | Validate n8n expression syntax and fix common errors. | · | [n8n-skills (czlonkowski)](https://github.com/czlonkowski/n8n-skills), MIT |
| [n8n-validation-expert](skills/n8n-validation-expert) | Interpret validation errors and guide fixing them. | · | [n8n-skills (czlonkowski)](https://github.com/czlonkowski/n8n-skills), MIT |
| [n8n-code-javascript](skills/n8n-code-javascript) | Write JavaScript code in n8n Code nodes. | · | [n8n-skills (czlonkowski)](https://github.com/czlonkowski/n8n-skills), MIT |
| [n8n-code-python](skills/n8n-code-python) | Write Python code in n8n Code nodes. | · | [n8n-skills (czlonkowski)](https://github.com/czlonkowski/n8n-skills), MIT |

### Agent

| Agent | What it does | Source |
|---|---|---|
| [ng-design-lab](agents/ng-design-lab.md) | Creates print-ready garment designs (DTG, puff, embroidery) inside Printify's real blank and placement limits, scored against what sells. | ours |

## Used, but not copied here

**Third-party skills with no licence.** Get them from the original repo:

| Skill | Loads | Where |
|---|---:|---|
| dataviz: Data visualisation and dashboards (ECharts). | 34 | https://github.com/indi256s/dataviz-skill |
| storytelling-frameworks: Six story structures for short-form video. | 4 | https://github.com/advisorita/storytelling-frameworks |
| script: Video scripts in your own voice. | · | https://github.com/tenfoldmarc/script-skill |

**Built into Claude**, so there is nothing to install:

| Skill | Comes with | What it does |
|---|---|---|
| artifact-design, artifact-capabilities | Claude app | Design pass and runtime features for published Artifact pages. |
| built-in-browser | Claude app | Driving the browser pane inside the Claude desktop app. |
| chrome-browser | Claude app | Driving your real Chrome through the Claude in Chrome extension. |
| deep-research | Claude app | Multi-source research reports with sub-agents. |
| docx, pdf, xlsx, pptx, docs | Claude app | Office files and documents. |
| workflow-authoring | Claude Code | Writing multi-agent Workflow scripts. |
| claude-api | Claude Code | Claude API and SDK reference. |
| skill-creator | Claude Code | Writing and testing new skills. |
| admin-graphql | Shopify connector | Shopify Admin GraphQL, shipped with the Shopify MCP server. |

**Plugins** (install with `/plugin` in Claude Code after adding the marketplace):

| Plugin | Marketplace |
|---|---|
| frontend-design | claude-code-plugins (anthropics/claude-code) |
| feature-dev | claude-code-plugins |
| pr-review-toolkit | claude-code-plugins |
| security-guidance | claude-code-plugins |
| hookify | claude-plugins-official |
| claude-md-management | claude-plugins-official |
| commit-commands | claude-plugins-official |
| skill-creator | claude-plugins-official |
| pyright-lsp | claude-plugins-official |
| unreal-engine-skills-for-claude-code | claude-plugins-official |
| codex | openai-codex (openai/codex-plugin-cc) |
| claude-mem | thedotmack/claude-mem |

**Installed, source not recorded yet.** These were on the machine, but we could not confirm who wrote them or their licence, so they are held back until that is checked:

| Skill | What it does |
|---|---|
| treg | Reach for this first for external or live data. |
| ffmpeg-transitions-effects | Complete video transition system. |
| make-ugc | Make AI UGC videos end to end through treg. |
| ai-video-storyboard | Use when planning a multi-shot AI video (TikTok Reel, Instagram Ad, YouTube Shorts, product explainer) where the target… |
| animate | Make a short procedural animation in any style — an explainer, a history, a little story — as a single-file canvas… |
| animated-chart | Make a looping animated chart for LinkedIn or a newsletter in code with Claude Code. |
| brand-intake | The setup step every other skill in this pack reads. |
| cut-mistakes | Agent 2 of the video editing pipeline. |
| cut-silences | Agent 1 of the video editing pipeline. |
| ffmpeg-color-grading-chromakey | Complete color manipulation and green screen effects system. |
| lead-signals | Use when the user wants to find buyers, warm or hot leads, or in-market accounts; asks about buying signals, intent… |
| loop-cover | Turn a newsletter or blog cover into a seamless looping GIF at 896 x 640, 180 frames at 20fps. |
| milestone-reveal | Make a 12-second looping milestone clip in code with Claude Code. |
| motion-brief-writer | Turns a rough idea for an animated graphic into a precise build brief for Claude Code, in your own brand. |
| motion-broll | Turn a talking-head video and its transcript into motion-graphic B-roll timed to the speaker's words, in a continuous… |
| motion-effects | Build any of 16 premium motion effects from scratch in your own brand, as one 8-second looping HTML file with… |
| motion-prompt-writer | Write a complete 8-part Claude Motion prompt (The bar, Format, The one rule, Look, Motion, Never, Before you finish,… |
| newsletter-promo | Turn a newsletter edition into a 12-20 second promo clip for LinkedIn, Instagram or X that drives people to read and… |
| nothing-design | This skill should be used when the user explicitly says "Nothing style", "Nothing design", "/nothing-design", or… |
| object-separation | Separate a person, product or hand from the background in a video, on the user's own computer with SAM 2. |
| paper-animation | The paper-animation visual style for videos and ads. |
| reel-export | Turn any horizontal or square motion video into a 1080 x 1920 Instagram Reel or TikTok that uploads cleanly. |
| reference-to-motion | Turn references you admire into a scene-by-scene Claude Motion prompt for your own topic and brand. |
| title-sequence-3d | Make a cinematic 3D title sequence (8-15 seconds) in code with Claude Code and Three.js. |
| vox-animation | Guided studio that turns one idea into a finished narrated motion-graphics explainer video (Vox style): fact-driven… |
| vox-explainer | Make a short Vox-style documentary explainer (30-60 seconds) entirely in code with Claude Code. |

## Licences

Third-party skills keep their own licence. Each source is named in the tables above, the licence texts are in [`licenses/`](licenses), and some folders carry their own `LICENSE` file. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). Skills marked "ours" were written for our own studio and brand. Some of them point at internal tools and folders that are not in this repo.
