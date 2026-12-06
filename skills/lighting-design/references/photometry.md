# Photometry and measurement reference

## Units

| Quantity | Unit | Meaning | Conversion |
|---|---|---|---|
| Luminous intensity | candela (cd) | light per steradian from a source | E(lux) = I(cd) / d²(m) on axis, far field |
| Luminous flux | lumen (lm) | total light output | 1 cd = 1 lm/sr |
| Illuminance | lux (lx) = lm/m² | light arriving on a surface (incident meter) | **1 fc = 10.76 lux** |
| Luminance | cd/m² (nits) | brightness of a surface or screen as seen by the camera (spot meter) | for a matte (Lambertian) surface, L = E·ρ/π |
| Exposure value | EV100 | camera exposure at ISO 100 | EV = log2(N²/t) at ISO 100 |

## Inverse square law (with real data)

The BBC *Low Energy Lighting Guidelines* (Rev. 2, 2011, section 10) give measurements for an ARRI Junior 1000 W tungsten Fresnel:

| Beam | 3 m | 5 m | 8 m | 10 m | Implied intensity |
|---|---|---|---|---|---|
| Flood (55°) | 2,028 lux | 730 | 285 | 183 | ≈ 18,250 cd |
| Spot (11°) | 13,556 lux | 4,880 | 1,906 | 1,220 | ≈ 122,000 cd |

The flood-to-spot gain is about 6.7x (≈ 2.7 stops) from the same lamp. That's why profile spots and spotted Fresnels can key from 8-10 m in wide-shot news studios when soft panels can't.

- Doubling the distance gives ¼ of the light (−2 stops). Moving 1.41x farther costs −1 stop.
- The law holds within about 1% when the distance is ≥ 5x the source's largest dimension. A 1.2 m soft box at 1.5 m falls off much more slowly than a point source.

## Incident level needed for a given T-stop (shutter 1/48-1/50)

Formula (incident meter calibration C ≈ 250): **E(lux) = 250 · N² / (t · ISO)**.

| T-stop | ISO 100 | ISO 400 | ISO 800 | ISO 1600 |
|---|---|---|---|---|
| T1.4 | 235 lux (22 fc) | 59 | 29 | 15 |
| T2 | 480 (45 fc) | 120 | 60 | 30 |
| T2.8 | 940 (87 fc) | 235 | 118 (11 fc) | 59 |
| T4 | 1,920 (178 fc) | 480 | 240 (22 fc) | 120 |
| T5.6 | 3,760 (350 fc) | 940 | 470 (44 fc) | 235 |
| T8 | 7,680 (714 fc) | 1,920 | 960 (89 fc) | 480 |

The classic sanity check (Blain Brown, Box) is **100 fc at ISO 100, 1/48 ≈ T2.8**.

Incident EV100 ≈ log2(E/2.5):

| Lux | EV100 | Typical scene |
|---|---|---|
| 50 | 4.3 | dim living room, night interior key |
| 100 | 5.3 | home interior |
| 500 | 7.6 | office / small studio |
| 860 (80 fc) | 8.4 | modern news studio key |
| 2,000 | 9.6 | bright studio |
| 10,000 | 12.0 | overcast exterior |
| 32,000 | 13.6 | bright overcast / shade |
| 100,000 | 15.3 | direct sun ("sunny 16") |

## Contrast ratio ↔ stops ↔ meter readings

| Ratio (key+fill):fill | Stops | Example (fill reads) | Key side reads |
|---|---|---|---|
| 1.5:1 | 0.6 | 400 lux | 600 lux |
| 2:1 | 1 | 300 | 600 |
| 3:1 | 1.6 | 200 | 600 |
| 4:1 | 2 | 150 | 600 |
| 8:1 | 3 | 75 | 600 |
| 16:1 | 4 | 38 | 600 |

Measuring: put the incident dome at the face and shade it from the other source(s), or use a flat disc aimed at each source. Read the key side with all lights on, then the fill side with the key blocked.

## TV light levels (sources in sources.md)

| Era / context | Level on talent |
|---|---|
| 1940s (SMPTE) | up to 800 fc foundation; up to 2,400 fc possible |
| Early 1970s colour cameras | ~300 fc |
| VLS rule of thumb (starting point) | base/fill 50 fc, key 150 fc, back 100 fc |
| Modern HD studios (TV Technology) | 45-65 fc |
| 4K news studio (CHCH, 2023) | 60-80 fc |
| Educational studio (Curtin) | 400-600 lux |

Broadcast cameras state sensitivity as "f-number at 2,000 lux, 89.9% reflectance". Use that spec to work out the level a given aperture needs.

## Colour

**Mired** = 1,000,000 / K. Gels shift by a fixed mired amount whatever the starting CCT.

| Gel (Lee no.) | Mired | Common use | Light loss |
|---|---|---|---|
| Full CTO (204) | +159 | daylight → tungsten | ~0.7-1 stop |
| ½ CTO (205) | +81 | warm a daylight source; "late afternoon" | ~0.5 |
| ¼ CTO (206) | +42 | skin warmth | ~0.3 |
| ⅛ CTO (223) | +20 | subtle | ~0.1 |
| Full CTB (201) | −137 | tungsten → daylight | ~1.5 stops |
| ½ CTB (202) | −78 | moonlight on tungsten; cool ambient | ~0.8 |
| ¼ CTB (203) | −35 | slight cool | ~0.5 |
| ⅛ CTB (218) | −18 | subtle | ~0.2 |
| Plus Green (full/½/¼/⅛) | G axis | match fluorescent/sodium ambience | |
| Minus Green (full/½/¼/⅛) | M axis | remove green from LED, fluorescent, sodium | |
| ND 0.3 / 0.6 / 0.9 / 1.2 | — | windows, practicals, sun | 1 / 2 / 3 / 4 stops |

Other names: Rosco equivalents are Full CTO 3407 and Full CTB 3202 (Rosco quotes 3,200 → 5,500K). Tough Plusgreen 3304 and Tough Minusgreen 3308 are full corrections.

**Source CCTs (approximate):** candle/fire 1,800-1,900K; HPS sodium ~2,000-2,100K (spiky); household tungsten/warm LED 2,700K; halogen 3,000-3,200K; studio tungsten 3,200K (the BBC table lists the generic tungsten lamp at 2,800K); warm-white LED ~3,300K; cool-white LED ~5,500K; HMI/daylight 5,600K; overcast 6,500-7,500K; north sky / open shade 8,000-10,000K+.

**Colour quality:** the EBU **TLCI-2012** (EBU Tech 3355 / R 137) is the broadcast measure, replacing CRI for camera use. Scores of about 85-100 need little or no correction by a colourist, and lower scores need increasing correction. **Use ≥ 90 for skin keys.** CRI is less reliable for narrow-band LED sources, which is why EBU introduced TLCI.

## Skin and grey on the monitor

| Target | Rec.709 % | Notes |
|---|---|---|
| 18% grey card | 41-45% | depends on the camera's 709 transform |
| Light skin (≈ 36% reflectance) | 60-70% | about +1 stop over grey |
| Medium skin | 50-60% | |
| Deep skin | 35-50% | keep sheen and texture; don't flatten |
| Diffuse white (90%) | ~90-95% | |
| Legal luma | 0-100% | EBU R 103 tolerances: luma −1% to +103% |

ARRI LogC3 at EI 800 puts 18% grey at 38.4% signal. ARRI false colour shows 18% grey as green and about +1 stop (light-skin reference) as pink.

## Softness and apparent size

Angular size θ ≈ 2·atan(s / 2d) for a source of size s at distance d.

| s / d | θ | Quality |
|---|---|---|
| ≥ 1 | ≥ 53° | very soft, wraps |
| 0.5 | 28° | soft with an edge |
| 0.2 | 11° | semi-hard |
| ≤ 0.1 | ≤ 6° | hard (the sun is ~0.5°) |

## Diffusion and bounce losses (approximate)

| Material | Loss | Character |
|---|---|---|
| ¼ grid cloth / Opal | ~0.5 stop | light softening |
| ½ grid cloth | ~1-1.5 | |
| Full grid cloth / 216 | ~1.5-2 | very diffuse |
| Full silk (artificial) | ~1-1.5 | sheen, keeps some direction |
| Muslin, unbleached (bounce) | ~2-3 | warm, soft (Deakins' "cove" light) |
| Ultrabounce (bounce) | ~1.5-2.5 | neutral |
| Book light (bounce + diffusion) | ~2-3 (total) | softest directional source |
