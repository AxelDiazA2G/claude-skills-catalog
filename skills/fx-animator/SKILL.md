---
name: fx-animator
description: >
  MANDATORY before animating any effect in a video drawn in code (SVG/fframes/canvas): smoke,
  gunsmoke, volcanic plumes, fire, explosions, impact dust, debris, sparks, muzzle flashes, rain,
  splashes and foam, wind streaks, ink and paint splats, light flashes and glows. It forces effects
  out of the stock-FX trap:
  - generic particle spray;
  - uniform circles ("popcorn");
  - the same puff copy-pasted;
  - glow on everything;
  - linear opacity fades;
  - everything peaking together;
  - effects ignoring the scene light and wind;
  - smooth CG motion on a drawn show;
  - symmetric flames;
  - effects that linger;
  - flashing that breaks photosensitivity limits.
  Effects are designed as energy with a path of action and a life cycle (anticipation, build, peak,
  dissipation by subdividing and shrinking), in 2–3 flat tones, on 2s or 3s, seeded and
  deterministic, coupled to the scene's light and wind. An `FX.json` spec per effect plus
  `fx_lint.py` must pass. Use it whenever anything burns, smokes, splashes, explodes, blows, rains,
  sparks or flashes on screen, or when someone says the effects look cheap, particle-y or pasted on.
---

# FX animator: effects with a path, a life and the scene's light

The research is in `references/fx-research.md`. It covers:
- Gilland's *Elemental Magic*;
- Disney, Pixar and Spider-Verse;
- Arcane on 12 fps;
- Riot's VFX style guide;
- the Flash FX and Love-Ink lessons;
- WCAG 2.3.1 (flash limits).

Read §1 (design), §2 (timing) and §5 (code recipes) before animating.

**Rule of authority:** no effect enters a shot without a passing `FX.json` + `fx_lint.py`, and a
render of its life cycle as an onion-skin strip.

## Banned defaults
| # | Banned | Replace with |
|---|---|---|
| F1 | Particle spray with uniform directions and sizes | A path of action with a purpose: one primary mass plus subordinate secondaries. Sizes skewed: few big, many small (CV ≥ 0.35). |
| F2 | Separate circles, the same arc everywhere ("popcorn") | Lobed silhouettes merged into one shape, with controlled randomness in lobe spacing (CV ≥ 0.25) |
| F3 | One puff copy-pasted | Re-seed every instance. Vary scale, rotation, flip, squash and timing. ≤ 2 identical instances alive at once. |
| F4 | Glow on everything; pure white | Glow only on the hot core and peak frames (≤ 15% of the effect area); value and saturation scale with importance |
| F5 | A linear opacity fade as the only exit | Dissipate by **subdividing and shrinking**, thinning edges, or shifting value or hue. If opacity is used, keep it ≥ 0.8 for the first half of life, with a late non-linear curve. |
| F6 | All components peaking together | Stagger blast → fire → smoke → debris peaks by ≥ 2 frames; stagger puffs by 4–5 frames |
| F7 | Ignoring the scene light and wind | Shadow tone on the side away from the key light (within 45°). Drift within 20° of the scene wind. Flash effects light the scene for 1–3 frames (ΔL* ≥ 5). |
| F8 | Smooth CG motion on a drawn show | Step on 2s or 3s with drawn smears. Smoke tails hold on 4s. Match the characters' line weight (0.75–1.25×) and tone count (+1 at most). |
| F9 | Symmetric flames and splats | Asymmetric tongues with staggered timing (mirror IoU < 0.85) |
| F10 | Effects that linger | Lifetimes per type: muzzle flash 2–3 f, impact flash 1–2 f, spark 4–12 f, impact dust 12–48 f, gunsmoke 18–40 f, explosion smoke 24–90 f, rain splash 3–5 f. The outro is shorter than the beat. |
| F11 | Flash every hit | ≤ 3 full-screen luminance flashes per second (WCAG 2.3.1); aim for ≤ 1 per 8 frames; flash frames on key impacts only |
| F12 | Big plumes moving fast | Speed scales down with size (large plumes are slow) |

## Gates
1. **G0: Purpose.** What the effect says in the story (danger rising, impact, a time skip), its path of
   action, and its life-cycle beats in frames. Sketch the primary silhouette at the peak.
2. **G1: Design.**
   - Shape language per element: fire = S-curves turning to C-curves with a stable base and pinch-offs;
     smoke = rolling lobes that leave fast then slow sharply; water = arcs and droplets with crowns;
     debris = ballistic with drag.
   - 2–3 flat tones from the scene palette.
   - The step rate.
   - Parity with the characters and background.
3. **G2: Spec.** Fill `FX.json` (template), then run `scripts/fx_lint.py FX.json`. It must PASS.
4. **G3: Build** with the recipes in the research §5:
   - lobed blobs from noise-offset circles merged into one path;
   - tapered flames from bezier pairs;
   - droplet arcs;
   - seeded RNG per instance (`seed = hash(effect_id, instance)`);
   - fully deterministic per frame: frame N renders identically alone or in sequence.
5. **G4: Review.**
   - Render an onion-skin or contact strip of the full life.
   - Check one frame in the scene: shadow side and light event.
   - Run a determinism re-render.
   - Self-audit F1–F12.

## Related skills
- `background-designer` (scene light and wind objects; weather as environment)
- `animator` (character interaction with the effect)
- `motion-designer` (the beat it serves)
- `generative-motion` (algorithmic art)
- `motion` (procedural recipes)
- `map-designer` (smoke and armies over terrain)
