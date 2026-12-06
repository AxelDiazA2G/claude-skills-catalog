# Unreal settings for photoreal output (UE 5.8)

Legend: **[E]** taken from an Epic doc page or Epic staff post (see sources.md). **(verify in 5.8)** = name/default believed correct for UE 5.x but not confirmed against 5.8. Always confirm with the Details panel search box or `help <cvar>` in the console. Python names are snake_case versions of the C++ properties (e.g. `FPostProcessSettings::AutoExposureMethod` -> `auto_exposure_method`).

---

## 1. Project settings

| Setting | Value | Notes |
|---|---|---|
| Rendering > Dynamic Global Illumination Method | Lumen | |
| Rendering > Reflection Method | Lumen | |
| Rendering > Support Hardware Ray Tracing | On (Windows RTX); on Mac only if testing experimental Metal HWRT | **[E]** Path Tracer requires it |
| Rendering > Path Tracing | On (Windows) | **[E]** Also needs Support Compute Skin Cache for skinned meshes |
| Rendering > Extend default luminance range in Auto Exposure settings | On (UE5 default) | Makes EV100 values physical |
| Rendering > Shadow Map Method | Virtual Shadow Maps | |
| Rendering > Anti-Aliasing Method | TSR | MRQ overrides to None for finals |
| Rendering > Substrate | Optional; enable at project start, not mid-project | Changes all materials; path tracer support is "initial / experimental" **[E]** |
| Platforms > Mac > Targeted shader formats / SM6 | Enable Metal SM6 (macOS 15+) | **[E]** strands need SM6 and M2+ (verify exact label in 5.8) |
| Plugins | Movie Render Queue, Movie Render Graph (5.4+), Camera Calibration (lens files), Groom, Alembic Groom Importer, NNE Denoiser / NFOR Denoiser (path tracer), OpenColorIO | |

---

## 2. Post Process Volume (Unbound, Priority high) - photoreal baseline

| Category | Property (UI / C++) | Value | Note |
|---|---|---|---|
| Exposure | Metering Mode / `AutoExposureMethod` | Manual (`AEM_Manual`) | |
| Exposure | Apply Physical Camera Exposure / `AutoExposureApplyPhysicalCameraExposure` | true | EV from CineCamera ISO/shutter/aperture |
| Exposure | Exposure Compensation / `AutoExposureBias` | 0 (adjust lights instead) | |
| Exposure | Min/Max EV100 | equal (if not Manual) | Locks adaptation |
| Local Exposure | Highlight Contrast Scale / `LocalExposureHighlightContrastScale` | 1.0 | (verify in 5.8 default) <1 compresses |
| Local Exposure | Shadow Contrast Scale / `LocalExposureShadowContrastScale` | 1.0 | |
| Local Exposure | Detail Strength / `LocalExposureDetailStrength` | 1.0 | >1 = crunchy "HDR" |
| Film | Method (5.8) | Filmic (default) or Standard ACES | **[E-forum]** both ACES 2.0 based in 5.8; cvar `r.LUT.TonemappingMethod` |
| Film | Slope / Toe / Shoulder / Black Clip / White Clip | Slope 0.88, Toe 0.55, Shoulder 0.26, Black Clip 0, White Clip 0.04 (UE defaults) | Filmic only. For a softer film toe try Toe 0.6-0.65; for print-like rolloff Shoulder 0.3-0.35 |
| Bloom | Method / `BloomMethod` | Convolution (`BM_FFT`) for finals; Standard for drafts | |
| Bloom | Intensity (Standard) | 0.05-0.2 | default 0.675 |
| Bloom | Threshold | -1 (physical, energy-conserving) | |
| Bloom | Convolution Scale / Center UV / Pre-Filter / Buffer Scale | 1.0 / 0.5,0.5 / defaults / 0.133-0.25 | Use a lens-shaped kernel texture (real aperture star) for realism |
| Lens Flares | Intensity / `LensFlareIntensity` | 0 | |
| Image Effects | Vignette Intensity / `VignetteIntensity` | 0.2-0.4 | default 0.4 |
| Image Effects | Sharpen (5.x PPV) | 0-0.5 | (verify in 5.8) also `r.Tonemapper.Sharpen` |
| Chromatic Aberration | Intensity / `SceneFringeIntensity` | 0.1-0.5 | |
| Chromatic Aberration | Start Offset / `ChromaticAberrationStartOffset` | 0.5-0.7 | Keeps centre clean |
| Film Grain | Film Grain Intensity / `FilmGrainIntensity` | 0.05-0.2 | (verify defaults) |
| Film Grain | Intensity Shadows / Midtones / Highlights | 1.0 / 1.0 / 0.5 | Film grain is weakest in highlights |
| Film Grain | Texel Size / `FilmGrainTexelSize` | 1.0-1.5 at 4K | Bigger at lower res would scale with frame |
| Ambient Occlusion | Intensity | 0-0.3 with Lumen | |
| Global Illumination | Lumen Scene Lighting Quality | 2-4 (final) | default 1 |
| Global Illumination | Lumen Scene Detail | 2-4 | |
| Global Illumination | Final Gather Quality | 2-4 | default 1 |
| Global Illumination | Max Trace Distance | scene size | |
| Reflections | Lumen Reflection Quality | 2-4 | |
| Reflections | Ray Lighting Mode | Hit Lighting for Reflections (HWRT only) | Surface Cache otherwise |
| Reflections | High Quality Translucency Reflections | On | Glass, eyes, wet surfaces |
| Motion Blur | Amount / Max | 0.5 (=180 deg) / 50-100 | When MRQ temporal samples >= 8 the accumulated blur dominates |
| Lens > DoF | Depth of Field Squeeze Factor | 1 spherical; 1.33/1.5/1.8/2 anamorphic | (verify in 5.8) |
| Path Tracing | Max Bounces | 8-16 interior, 4-8 exterior | **[E]** |
| Path Tracing | Samples Per Pixel | ignored by MRQ | **[E]** use MRQ samples |
| Path Tracing | Max Path Intensity | default; raise for brighter specular, lower for fireflies | **[E]** relative to exposure |
| Path Tracing | Reference Depth of Field | On | **[E]** handles hair/translucency |
| Path Tracing | Emissive Materials | Off if they double light sources | **[E]** |
| Path Tracing | Denoiser | On | **[E]** NNE default |

---

## 3. CineCameraActor

| Property | Value |
|---|---|
| Filmback Sensor Width/Height | S35 24.89 x 14.00 (16:9) / Alexa 35 27.99 x 19.22 / Alexa LF 36.70 x 25.54 / FF 36 x 24 |
| Lens Settings Min/Max Focal Length | Prime: both = focal length |
| Lens Settings Min F-Stop | 1.3-2.0 (real max aperture of chosen lens) |
| Lens Settings Max F-Stop | 16-22 |
| Lens Settings Diaphragm Blade Count | 7-11 (default 7; verify) |
| Lens Settings Squeeze Factor | 1 or anamorphic value (verify in 5.8) |
| Current Aperture | per shot |
| Focus Settings | Manual or Tracking; animate Manual Focus Distance in Sequencer for racks |
| Post Process > Camera ISO / Shutter Speed | ISO 800 base; 1/48 at 24 fps (verify property names `CameraISO`, `CameraShutterSpeed`) |
| Lens Component / Lens File | Camera Calibration plugin: spherical distortion (k1,k2,k3,p1,p2), focus/zoom-dependent FOV (breathing) |

Lens distortion with lens files renders with overscan; set overscan 5-10% so distorted edges are filled, then crop. Alternative: render undistorted with overscan and apply an ST-map in Nuke/Resolve Fusion.

---

## 4. MRQ (classic) job settings

| Setting | Draft | Final Lumen | Final Path Tracer |
|---|---|---|---|
| Output | 1920x1080, PNG/JPG or ProRes 422 | 3840x2160 EXR 16-bit (PIZ/DWAA) or ProRes 4444 XQ | EXR 16/32-bit |
| Deferred Rendering pass | Deferred | Deferred | Path Tracer pass |
| Anti-Aliasing: Spatial / Temporal | 1 / 4 | 1 / 16-32 (Epic HQ guide 1 / 64) **[E]** | still: N / 1; animation: 1 / 64-256 **[E]** |
| Override Anti Aliasing / Method | Off | On / None **[E]** | On / None |
| Render Warm Up Count / Engine Warm Up Count | 32 / 32 | 64-120 / 64-120 (**[E]** guide uses 120/120) | 8-32 |
| Use Camera Cut For Warm Up | On if shots have pre-roll | On | On |
| Render Warm Up Frames | On if GPU particles / virtual textures | On | |
| Game Overrides: Cinematic Quality Settings | On | On | On |
| Game Overrides: Texture Streaming | Default | Disable Streaming | Disable Streaming |
| Game Overrides: Use LODZero / Disable HLODs | | On / On | On / On |
| Game Overrides: Screen Percentage | 100 | 100 (125 if samples < 8) | 100 |
| Camera: Shutter Angle / Shutter Timing | 180 / Frame Center | 180 / Frame Center | 180 + Reference Motion Blur **[E]** |
| High Resolution tiling | Off | 2x2, overlap 0.1-0.2 only if VRAM-limited | Supported **[E]** |
| Color Output | sRGB display | OCIO to ACEScg linear, or Disable Tone Curve for linear EXR (verify label) | same |

Movie Render Graph equivalents: Global Output Settings node (resolution, frame rate), Deferred Renderer / Path Traced Renderer node (Temporal Sample Count, AA, Reference Motion Blur, Denoiser Type Spatial/Temporal **[E]**), Render Layer + Render Type (Spatial Samples per layer **[E]**), Apply CVar Preset node **[E]**, Warm Up (single count + emulate motion blur **[E]**), Game Settings node (cinematic quality, LOD, streaming).

---

## 5. Console variable presets

Apply via MRQ "Console Variables" setting or MRG "Apply CVar Preset". MRQ restores previous values after the render **[E]**.

### 5.1 Epic HQ guide set **[E]**
```
r.MotionBlurQuality 4
r.MotionBlurSeparable 1
r.DepthOfFieldQuality 4
r.BloomQuality 5
r.Tonemapper.Quality 5
```
(Epic's guide also lists r.RayTracing.GlobalIllumination/Reflections cvars from the pre-Lumen ray tracing path; skip those with Lumen.)

### 5.2 Lumen final (verify each in 5.8 with `help`)
```
sg.GlobalIlluminationQuality 4
sg.ReflectionQuality 4
sg.ShadowQuality 4
sg.PostProcessQuality 4
sg.EffectsQuality 4
r.Lumen.ScreenProbeGather.DownsampleFactor 8        ; lower = finer GI probes (default 16)
r.Lumen.ScreenProbeGather.TracingOctahedronResolution 16 ; default 8
r.Lumen.ScreenProbeGather.Temporal.MaxFramesAccumulated 32 ; with long warm-up
r.Lumen.Reflections.DownsampleFactor 1
r.Lumen.TranslucencyReflections.FrontLayer.Allow 1
r.Shadow.Virtual.SMRT.RayCountLocal 16
r.Shadow.Virtual.SMRT.SamplesPerRayLocal 16
r.Shadow.Virtual.SMRT.RayCountDirectional 16
r.Shadow.Virtual.SMRT.SamplesPerRayDirectional 16
r.Shadow.Virtual.ResolutionLodBiasLocal -1
r.Shadow.Virtual.ResolutionLodBiasDirectional -1
r.ForceLOD 0
r.SkeletalMeshLODBias -10
r.Streaming.FullyLoadUsedTextures 1
r.TextureStreaming 0
r.Nanite.MaxPixelsPerEdge 0.5
r.HairStrands.Visibility.MSAA.SamplePerPixel 8
r.HairStrands.DeepShadow.SuperSampling 1
r.HairStrands.Voxelization.Virtual 1
r.ScreenPercentage 100
```
Mac: start with half of these (SMRT 8, octahedron 8, MSAA 4) and raise only if memory allows.

### 5.3 Path tracer **[E]**
```
r.PathTracing.SpatialDenoiser.Type 0        ; 0 spatial, 1 temporal
r.PathTracing.Denoiser.Name NNEDenoiser     ; or OIDN (CPU)
r.PathTracing.TemporalDenoiser.Name NFOR    ; NFOR / NNEDenoiser / OptiX
r.PathTracing.ApproximateCaustics 1
r.PathTracing.DispatchSize 2048             ; lower to avoid GPU timeouts
r.PathTracing.HairStrands.RaytracingProceduralSplits 4 ; 1-2 for heavy grooms
r.PathTracing.EnableEmissive 0              ; only if emissives double-light
r.PathTracing.VisibleLights 0
```
Windows only: raise TdrDelay (GPU timeout) before long path-traced frames **[E]**. Substrate glass in 5.8 path tracer renders black unless the material is a thin surface (bIsThinSurface = true) or a closed volume is intended **[E-forum]**.

### 5.4 Tonemapper (5.8) **[E-forum]**
```
r.LUT.TonemappingMethod  <Filmic|Standard ACES>   ; mirrors PPV Film > Method (values: verify)
r.HDR.Aces.Version 2                              ; 5.8 default; 1 = pre-5.7 look
r.HDR.Aces.SceneColorMultiplier                   ; Standard ACES only
r.LUT.Shaper                                      ; HDR default now Log2; 1 = PQ
```

---

## 6. Light component properties used by this skill

| Light | Property | Value |
|---|---|---|
| Directional (sun) | Intensity (lux) | 75,000-120,000 sun; 0.1-0.3 full moon |
| Directional | Source Angle | 0.5357 (sun disc), 1-5 hazy |
| Directional | Contact Shadow Length | 0.02-0.05 |
| Point/Spot | Source Radius / Soft Source Radius | 2-10 cm |
| Point/Spot | Use Inverse Squared Falloff | true |
| Rect | Source Width/Height | real fixture size in cm |
| Rect | Barn Door Angle/Length | 45-88 deg / 10-40 cm |
| Any | Intensity Units | Candelas or Lumens (cd preferred for consistency with lighting-design) |
| Any | Specular Scale | 1.0 (never 0 on key lights: kills eye catchlights) |
| Any | Cast Shadows | On (unshadowed fill = CG tell) |
| SkyLight | Real Time Capture | On with Sky Atmosphere |
| SkyLight | Source Type | Captured Scene or Specified Cubemap (calibrated HDRI) |

---

## 7. Mac (Apple Silicon) support summary **[E]**

| Feature | Requirement on Mac (Epic docs, 5.8 page) |
|---|---|
| macOS for UE 5.8 | Sonoma 14.5+; SM6 needs macOS 15+ |
| Lumen software RT | M1+ |
| Lumen hardware RT + MegaLights | M2+ (experimental) |
| Nanite + Virtual Shadow Maps | M2+ (beta) |
| TSR | M1+ |
| Path Tracer | Not listed; Epic Path Tracer page lists Windows/DX12/RTX only. Treat as unavailable; verify in-build |
| Groom strands | M2+ with SM6 (MetaHuman hardware page); M1 cannot render strands |
| Recommended chip | M3; 32 GB memory recommended for MetaHuman |
| MetaHuman Animator facial | macOS supported in 5.8; body animation Windows only |
