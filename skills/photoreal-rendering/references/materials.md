# Materials realism

The material is where most "plastic CG" comes from. Real surfaces are never one value: they have tonal variation in albedo, spatially varying roughness, micro-surface detail and a history (wear, dirt, fingerprints, sun-fade, moisture). Calibrate values first, then add history.

## 1. Calibrated value ranges (linear, PBR metal/rough)

### 1.1 Albedo (base colour)

| Material | Linear albedo | sRGB 8-bit (approx.) |
|---|---|---|
| Charcoal, black rubber | 0.02-0.04 | 25-50 (go no lower than ~30 sRGB) |
| Fresh asphalt | 0.04-0.06 | 50-65 |
| Worn asphalt | 0.08-0.12 | 75-95 |
| Dark fabric, black leather | 0.03-0.06 | 45-65 |
| Bare soil | 0.1-0.2 | 90-125 |
| Green grass/foliage | 0.08-0.2 (green channel) | |
| Skin (deep to light) | ~0.1-0.5 | ~85-190 average |
| Wood (oak, pine) | 0.15-0.45 | 110-180 |
| Concrete | 0.25-0.4 | 135-170 |
| Brick | 0.15-0.3 | 105-150 |
| White paint / plaster | 0.7-0.85 | 220-237 |
| Office paper | 0.75-0.85 | 225-237 |
| Fresh snow | 0.85-0.9 | 237-243 |

Rule: nothing below 0.02 or above 0.9 for dielectrics. Use the Buffer Visualization > Base Color view and a material-analyzer/`Base Color` colour picker check.

### 1.2 Metals (base colour = F0 reflectance, metallic = 1)

| Metal | Linear RGB F0 (approx.) |
|---|---|
| Silver | 0.97, 0.96, 0.91 |
| Aluminium | 0.91, 0.92, 0.92 |
| Iron/steel | 0.53-0.56, 0.51-0.57, 0.49-0.58 |
| Gold | 1.0, 0.77, 0.34 |
| Copper | 0.95, 0.64, 0.54 |
| Chrome | 0.55, 0.56, 0.55 |

Metallic stays 0 or 1. Intermediate only at transitions (rust, paint chips, dirt over metal) and only for a few texels.

### 1.3 Roughness

| Surface | Roughness | Breakup amplitude |
|---|---|---|
| Polished chrome/glass | 0.02-0.08 (never exactly 0) | smudges up to 0.2-0.4 |
| Car paint clearcoat | 0.05-0.15 | dust, orange peel normal |
| Glossy plastic, lacquer | 0.15-0.35 | +/-0.05-0.1 |
| Skin (T-zone vs cheek) | 0.3-0.5 (oily) / 0.5-0.65 (dry) | pore-level map |
| Satin paint, leather | 0.35-0.55 | +/-0.1 |
| Wood, concrete, fabric | 0.6-0.9 | +/-0.1-0.15 |
| Chalk, dry soil | 0.85-0.95 (never exactly 1) | |

### 1.4 Specular

Leave Specular = 0.5 (4% F0) for almost all dielectrics. Use it only as a cavity mask (0.2-0.4 in pores/crevices) so cavities don't catch reflections. Water/skin 0.5, gemstones up to 0.8-1.0.

## 2. Breakup recipe (any hero surface)

1. **Macro variation** (0.5-5 m): low-frequency noise or a world-aligned grunge multiplying albedo by 0.9-1.1 and adding +/-0.05 roughness. Kills tiling.
2. **Mid variation** (5-50 cm): material-specific (water stains, sun-fade, scuffs). Use curvature, AO, and world-Z gradient as masks.
3. **Micro** (< 5 cm): detail normal tiled 5-50x UV, intensity 0.1-0.3; fade out beyond 5-15 m (distance blend) to avoid shimmer.
4. **History layer:**
   - Edge wear: curvature (convex) mask > threshold, lighter albedo / exposed base metal, lower roughness on handled edges.
   - Crevice dirt: cavity/AO mask, darker and rougher (albedo x0.6-0.8, roughness +0.1-0.2).
   - Up-facing dust: world-normal Z > 0.7 mask, albedo toward 0.4-0.5 grey, roughness up.
   - Fingerprints/smudges on glossy: imperfection map driving roughness 0.05 -> 0.3. Most visible in reflections; essential on screens, glass, phones, cars.
   - Moisture: darker albedo (x0.5-0.7), roughness down to 0.05-0.2 in wet patches.
5. **Decals** for one-off detail (stains, chips, posters, stickers). Use DBuffer decals so they affect normal/roughness.

Imperfection map sources: Quixel/Fab Megascans "imperfections" atlases, Substance 3D Assets "smudges/fingerprints", self-shot photos (flat-lit, cross-polarised) converted to greyscale masks.

## 3. Geometry tells materials can't fix

- **Bevelled edges:** real objects have 1-5 mm radii. Razor-sharp edges catch no highlight. Bevel in DCC or use Nanite high-poly.
- **Thickness:** cloth, paper, leaves and glass need real thickness or they read as planes.
- **Asymmetry/deformation:** sagging cushions, bent cables, slightly crooked frames.

## 4. Texel density targets

| Shot | Px per metre (4K output) |
|---|---|
| Hero close-up prop/face | 2,048-4,096 |
| Medium shot | 1,024 |
| Wide set | 512 |
| Background | 128-256 |

## 5. Substrate (UE 5.x) notes

- Substrate replaces fixed shading models with slabs (Diffuse, Specular F0/F90, SSS MFP, Haziness, Fuzz, Glint, Thin Film). Useful for: dual-specular skin and car paint (haziness), velvet/cloth sheen (Fuzz), soap/oil films (Thin Film), sparkle (Glints).
- 5.8 adds import of X-Rite AxF measured materials as Substrate materials (useful for scanned fabrics/paints) **[from 5.8 release notes]**.
- Path tracer support for Substrate is still described as initial/experimental by Epic. In 5.8, non-thin translucent Substrate surfaces are treated as closed volumes in the path tracer (random walk); set Thin Surface for glass sheets or the result may be black **[Epic forum]**.
- Enable Substrate at project start; mixing legacy and Substrate content mid-project changes looks. MetaHuman materials work in Substrate via automatic conversion; verify skin parity visually before switching a MetaHuman project.

## 6. Material QC

- Buffer Visualization: Base Color (range), Roughness (variation present? any 0/1?), Metallic (binary?), Specular.
- Lit grey-ball test: put a 50% grey and chrome ball in shot; compare highlight and shadow to a reference photo's.
- Turn on Lumen/Path Tracer "Detail Lighting" (lighting only) view to separate lighting problems from material problems.
