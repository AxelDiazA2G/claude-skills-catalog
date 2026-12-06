# Sources

Tags: **[V]** read and used directly for this skill (Oct 2026). **[S]** search-result summary only, not opened in full. **[B]** background industry/practitioner knowledge, not separately cited here; treat numbers as starting points.

## Epic Games documentation (Unreal Engine 5.8)

- [V] Path Tracer in Unreal Engine (settings, denoisers, r.PathTracing.* cvars, supported features, Windows/DX12/RTX requirement, MRQ stills vs animation sample advice). https://dev.epicgames.com/documentation/en-us/unreal-engine/path-tracer-in-unreal-engine
- [V] Rendering High Quality Frames with Movie Render Queue (1 spatial x 64 temporal, AA None, warm-up 120/120, r.MotionBlurQuality 4, r.DepthOfFieldQuality 4, r.BloomQuality 5, r.Tonemapper.Quality 5). https://dev.epicgames.com/documentation/en-us/unreal-engine/rendering-high-quality-frames-with-movie-render-queue-in-unreal-engine
- [S] Movie Render Graph nodes (Path Traced Renderer temporal samples, spatial per layer, Apply CVar Preset, warm-up). https://dev.epicgames.com/documentation/en-us/unreal-engine/movie-render-graph-nodes-in-unreal-engine
- [S] NFOR Denoiser in Unreal Engine (frame count 0-3, temporal mode). https://dev.epicgames.com/documentation/en-us/unreal-engine/nfor-denoiser-in-unreal-engine
- [S] UMoviePipelineAntiAliasingSetting API (warm-up counts, override AA). https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/MovieRenderPipelineCore/UMoviePipelineAntiAliasingSettin-
- [V] macOS Development Requirements for Unreal Engine (Sonoma 14.5 for 5.8; Lumen SW M1+; Lumen HWRT + MegaLights M2+ experimental; Nanite/VSM M2+ beta; recommended M3). https://dev.epicgames.com/documentation/en-us/unreal-engine/macos-development-requirements-for-unreal-engine
- [S] Hardware and software specifications for Unreal Engine. https://dev.epicgames.com/documentation/en-us/unreal-engine/hardware-and-software-specifications-for-unreal-engine
- [S] Unreal Engine 5.8 release notes (MegaLights production ready; Lumen Lite beta; AxF to Substrate). https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-engine-5-8-release-notes
- [S] Color Grading and the Filmic Tonemapper. https://dev.epicgames.com/documentation/en-us/unreal-engine/color-grading-and-the-filmic-tonemapper-in-unreal-engine
- [S] Supported features by rendering path for desktop. https://dev.epicgames.com/documentation/en-us/unreal-engine/supported-features-by-rendering-path-for-desktop-with-unreal-engine
- [S] Unreal Engine 5.2 native Apple Silicon blog (strands unsupported on macOS at 5.2 due to image atomics). https://www.unrealengine.com/en-US/tech-blog/unreal-engine-5-2-brings-native-support-for-apple-silicon-and-other-developments-for-macos
- [S] Bringing Unreal Engine on macOS up to feature parity with Windows (SM6, Nanite M2+, HWRT M3+ in progress). https://www.unrealengine.com/tech-blog/bringing-unreal-engine-on-macos-up-to-feature-parity-with-windowsprogress-report
- [B] Using Physical Lighting Units; Rectangular Area Lights; Post Process Effects; Cine Camera Actor; Camera Calibration / Lens Files (see lighting-design sources for URLs).

## Epic forums

- [V] "TonemappingMethod" thread (5.8 Film > Method Filmic vs Standard ACES, r.LUT.TonemappingMethod, r.HDR.Aces.Version default 2, LMT pending UE-383303, r.LUT.Shaper). https://forums.unrealengine.com/t/tonemappingmethod/2747218
- [S] "Substrate Glass Rendering Black and Opaque Only in Path Tracer in 5.8" (random-walk volumes; set thin surface). https://forums.unrealengine.com/t/substrate-glass-rendering-black-and-opaque-only-in-path-tracer-in-5-8/2762890
- [S] "When will path tracer be available on Mac OS?" (no Mac path tracer; M3+ HW RT needed). https://forums.unrealengine.com/t/when-will-path-tracer-be-available-on-mac-os/1828505/61
- [S] "Groom Hair in Mac" (invisible grooms on M1). https://forums.unrealengine.com/t/groom-hair-in-mac/545635

## MetaHuman

- [V] MetaHuman 5.8 release notes (wardrobe fixes, VT disabled in editor, Lumen in Creator viewport, lighting scenarios, Animator on macOS face only, OpenRigLogic MIT). https://dev.epicgames.com/documentation/metahuman/metahuman-5-8-release-notes-in-unreal-engine
- [S] MetaHuman 5.8 is now available (Crowd, Mesh to MetaHuman). https://www.metahuman.com/news/metahuman-5-8-is-now-available
- [V] MetaHuman hardware requirements (M1 cannot render strands; SM6 required; M2 Ultra in GPU list; 32 GB). https://dev.epicgames.com/documentation/metahuman/metahuman-hardware-requirements-in-unreal-engine
- [S] Getting started with parametric clothing (Outfit Asset, source/target body, Source Size Override). https://dev.epicgames.com/documentation/metahuman/getting-started-for-creating-parametric-clothing-in-metahuman
- [S] Tailoring your own wardrobe items. https://dev.epicgames.com/documentation/metahuman/tailoring-your-own-wardrobe-items
- [S] MetaHumans on Fab (.mhpkg, Outfit vs Skeletal clothing, 5.6+). https://dev.epicgames.com/documentation/en-us/metahuman/metahumans-on-fab
- [S] MetaHuman licence. https://www.metahuman.com/license
- [S] Digital Production, "MetaHumans Graduate: Ready for Unity, Godot, and the Fab Cash Register" (2025 licence change). https://digitalproduction.com/2025/06/05/metahumans-graduate-ready-for-unity-godot-and-the-fab-cash-register/

## Third-party tools

- [S] TonemapOverride (AgX for UE) and Fab "Film Emulator" / "Advanced Tonemapper" listings (via search results; check current listings on fab.com).
- [B] Blackmagic DaVinci Resolve manual: Film Grain, Halation, ACES 2.0 colour management.
- [B] Marvelous Designer, CLO 3D documentation (garment export to UE).
- [S] Apple Silicon M5 and UE 2026 overview (Lumen HWRT on Metal M3+, path tracer not confirmed). https://www.strayspark.studio/blog/apple-silicon-m5-unreal-engine-development-2026

## Practitioner knowledge (background [B])

- ILM StageCraft / The Mandalorian (Greig Fraser, ASC Magazine): in-camera realism comes from real lenses, real interactive light and grain/finishing on top of real-time renders. https://theasc.com/?p=21102
- Unreal Fellowship / Epic virtual production field guide: lock exposure, physical camera, film-like post at low intensities.
- Weta FX / DNEG digital-human talks (SIGGRAPH): eyes (meniscus, caustics, occlusion), vellus hair, skin micro-geometry and asymmetric performance drive realism.
- Photographic exposure value tables (EV100 by scene) and Rec.709 waveform targets (see lighting-design `photometry.md`).
- PBR albedo/metal reference values: physically based material charts (e.g. physicallybased.info, Unreal/Unity PBR guides).

## Uncertainty notes

- Path Tracer on macOS: no Epic source confirms availability in 5.8; Epic's path tracer page lists Windows only. Verify in-build.
- Lumen HWRT on Mac: Epic's page is inconsistent across versions (experimental M2+ vs not supported). Test on the target machine.
- Film Grain, Local Exposure, Squeeze Factor, Sharpen property names/defaults are from UE 5.x knowledge; verify in 5.8.
- M4 render times in SKILL.md section 4 are estimates for planning, not benchmarks.
