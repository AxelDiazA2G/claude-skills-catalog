# Film emulation and the image pipeline

Order matters. A real image is: scene light -> lens (vignette, CA, distortion, flare, bokeh, breathing) -> sensor/film (grain, halation, highlight response) -> display transform/print (tonemap, print LUT) -> grade. Emulate in the same order. Do lens effects in-engine (they depend on depth/geometry); do sensor/film/grade in the finishing tool on linear EXR where possible.

## 1. Tonemapping and colour pipeline

| Option | When | Notes |
|---|---|---|
| **UE 5.8 Filmic** (default) | In-engine final, quick turnarounds | Built on ACES 2.0 in 5.8; keeps Slope/Toe/Shoulder controls; same look SDR/HDR **[Epic forum]** |
| **UE 5.8 Standard ACES** | Neutral ACES output, HDR deliveries | No curve controls; LMT support pending (UE-383303) **[Epic forum]** |
| `r.HDR.Aces.Version 1` | Match a project's pre-5.7 look | **[Epic forum]** |
| **Linear EXR -> Resolve (ACES 2.0 or DaVinci Wide Gamut)** | Best: full grading latitude, film print emulation, grain, halation | Render scene-linear (ACEScg via OCIO or tone curve disabled), 16-bit half |
| **AgX** (Blender 4.x default) via plugin (e.g. TonemapOverride on GitHub) or OCIO config | When ACES hue skews (blue -> purple highlights, oversaturated lights) bother you | Smooth path-to-white for saturated lights; flatter by default, needs a look on top |
| Film print emulation LUT (Kodak 2383/2393, Fuji 3513) | "Shot on film" look | Apply after a log/linear-to-Cineon transform, then a display transform. Print stocks give: dense blacks with colour in the toe, warm highlights, cyan-ish shadows, desaturated highlight rolloff |

ACES 1.x hue-skew is a known CG tell: saturated blue/red lights going magenta/orange and clipping to flat colour. ACES 2.0 (UE 5.8 default) is hue-preserving, which can change the look of bright VFX vs older projects.

Grade targets (Rec.709): blacks 0-3% on waveform but with detail at 2-8%; 18% grey ~41-45%; skin per lighting-design; highlights roll into 90-100% without hard clipping plateaus. Saturation: real footage rarely exceeds ~60-70% on a vectorscope except for practical lights and signage.

## 2. Grain

- Real film grain is per-frame random, density-dependent (strongest in mid-tones for negative film, weaker in deep shadows and highlights for print), and slightly chroma-varying. Digital sensor noise is strongest in shadows and is finer.
- **UE:** Film Grain Intensity 0.05-0.2; Shadows/Midtones/Highlights weights ~1.0/1.0/0.5; Texel Size 1.0-1.5 at 4K (verify in 5.8). Grain is applied in the tonemapper pass, so re-tune after switching Filmic/Standard ACES.
- **Resolve (preferred):** Film Grain OFX: 35 mm 250D/500T preset at 4K, grain size 0.8-1.2, strength 10-25% (S35 4-perf 500T stronger; 65 mm much weaker). Always add after scaling to the final resolution so grain size is correct.
- Super 16 look: grain size ~1.6-2x 35 mm; 8 mm: 3-4x.
- Never grain titles/graphics; never use a static grain plate.

## 3. Halation

- Physical cause: light passes through the film emulsion, reflects off the base, and re-exposes the red (and some green) layer, giving a red-orange glow around bright highlights against dark backgrounds. Cinestill (no remjet) shows it strongly; normal motion picture stock subtly.
- Parameters: threshold ~+2.5 to +4 stops over mid-grey; radius 0.2-0.5% of frame width (8-20 px at 4K); strength 5-15%; colour red-orange (approx. 1.0, 0.3, 0.1).
- Tools: DaVinci Resolve Studio Halation FX (Resolve 18.5+), Dehancer, FilmConvert Nitrate, or a UE post-process material (threshold scene colour, blur, tint red, add before tonemap). Bloom is not halation: bloom is lens/optical veiling glare, halation is film.

## 4. Lens characteristics

| Characteristic | Real-world values | UE / finishing implementation |
|---|---|---|
| Vignetting | 0.5-1.5 stops at corners wide open, ~0.3 stops at f/5.6 | PPV Vignette 0.2-0.4; vary with aperture per shot |
| Lateral CA | 0.5-1.5 px at 4K corners on modern cine primes; vintage up to 3-5 px | Scene Fringe 0.1-0.5 with Start Offset 0.5-0.7 |
| Longitudinal CA (purple/green fringing in out-of-focus areas) | Visible on fast vintage lenses wide open | Not native; subtle comp effect |
| Distortion | Wide primes 1-3% barrel; 50 mm ~0; zooms barrel at wide/pincushion at tele | Lens File (Camera Calibration) or ST-map; render 5-10% overscan |
| Corner softness | MTF drop 10-30% at edges wide open | Subtle radial blur 0.5-1 px at corners in comp |
| Veiling glare / low contrast | Lifts blacks 0.5-2% with bright sources in frame | Convolution bloom with low intensity, or a slight black lift in grade when a bright source is in frame |
| Flares | Only from bright sources in or near frame; coated modern primes produce few ghosts | Lens Flares Intensity 0; use a real flare element in comp only when motivated |
| Bokeh | Spherical: round wide open, polygonal (7-11 blades) stopped down; cat's-eye at edges (optical vignetting); onion-ring texture in aspherical lenses | Blade count; Min F-stop = lens max aperture; path tracer Reference DoF for hair/translucency |
| Focus breathing | 1-5% FOV change over full focus throw (cine lenses are designed for low breathing) | Lens file focus-dependent FOV or animate focal length slightly during racks |
| Anamorphic (2x) | Oval vertical bokeh, horizontal streak flares, mumps distortion at close focus, fall-off at edges | Squeeze Factor (verify 5.8), render squeezed or desqueeze; streak flares only if motivated |

## 5. Sensor / camera

- Rolling shutter skew on fast pans (digital cameras ~10-20 ms readout) can sell "handheld digital" but is usually a defect; omit unless matching a plate.
- Shutter: 180 deg. 45-90 deg for staccato action (Saving Private Ryan style), 270-360 deg for dreamy smear.
- Frame rate: 23.976/24 for drama; 25 for PAL broadcast; 29.97/30 for US TV/online talking heads.
- Sharpness: real 4K footage from a 4.6K sensor is slightly soft per-pixel; no edge halos.

## 6. Recommended finishing chain (Resolve)

1. EXR linear (ACEScg) from MRQ, or ProRes 4444 XQ log if in-engine tonemap is bypassed.
2. ACES 2.0 or DWG colour management; input transform ACEScg.
3. Balance (exposure/white balance) -> match to reference (color-grade skill can produce a .cube).
4. Look: film print emulation LUT at 50-100% or a custom curve.
5. Halation (if film look), then subtle glow for veiling glare.
6. Lens effects not done in-engine (corner softness, longitudinal CA).
7. Grain at final resolution.
8. Output: Rec.709 gamma 2.4 for broadcast / Rec.709-A or sRGB for web, check on a phone.
