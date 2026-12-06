# Refero Selection and Adaptation Guide

Use this guide after establishing the product job. It provides a compact comparison method and an output shape; it is not a fixed aesthetic recipe.

## Search by job

Useful query combinations pair the surface with two or three constraints:

- Landing or pricing: `SaaS product proof restrained`, `fintech trust conversion`, `editorial storytelling`.
- Dashboard or operations: `dense analytics dashboard`, `devtool dark data`, `clinical enterprise workflow`.
- Documentation: `technical docs code-forward`, `developer reference restrained`.
- Ecommerce: `catalog product photography`, `premium commerce conversion`, `playful consumer product`.
- Portfolio or studio: `editorial gallery`, `experimental agency`, `case-study typography`.
- Onboarding or settings: `calm product UI`, `high-trust form`, `minimal account settings`.

If the Refero interface is unavailable, a domain-restricted web search for `site:styles.refero.design/style` plus the same terms can locate candidate pages. Verify the exact page before using it.

## Candidate scorecard

Compare at most three candidates. Job fit should dominate visual novelty.

| Criterion | What to test |
| --- | --- |
| Surface fit | Does the reference solve the same kind of screen or content hierarchy? |
| Density fit | Can its rhythm support the amount of data and controls required? |
| Audience and tone | Does it create the right trust, energy, familiarity, or restraint? |
| Interaction model | Are its navigation and component patterns suitable for the platform? |
| Token feasibility | Are fonts, assets, color roles, and effects practical in the target stack? |
| Brand collision | Would its signature make the result look like a clone or conflict with existing identity? |
| Accessibility risk | Do contrast, text scale, motion, focus, and touch targets need material adaptation? |

Choose a reference for a coherent signature, not for isolated hex values. A useful signature usually combines one typographic relationship, one color/material rule, and one spacing or component rule.

## Translation rules

| Reference signal | Project translation |
| --- | --- |
| Named colors | Map to semantic roles such as canvas, surface, text, muted text, border, action, success, warning, and danger. Recheck contrast in the target combinations. |
| Type scale | Preserve hierarchy and tension, then clamp extreme sizes for the real viewport and content. Use available licensed fonts or documented fallbacks. |
| Spacing and grid | Convert recurring values into a small scale; adapt section rhythm to content density and responsive breakpoints. |
| Radius, borders, elevation | Preserve the style's material logic, but reduce decoration where dense controls or data readability require it. |
| Imagery | Specify subject, crop, lighting, and treatment. Use original or properly licensed assets, never borrowed source screenshots by default. |
| Motion | Preserve purpose and tempo, not exact choreography. Respect reduced motion and avoid motion that delays task completion. |
| Components | Translate framing and weight through existing components; include hover, focus, active, disabled, loading, empty, error, and success states as applicable. |

Do not combine references just to add variety. If two are necessary, the primary reference owns type, spacing, surfaces, and component geometry; the secondary may donate one bounded trait such as illustration treatment or accent behavior.

## Project DESIGN.md shape

Use this structure when the user requests an implementation-ready design file:

```markdown
# [Product or Surface] Design Direction

Source reference:
- [Refero style title](exact-style-url), inspected YYYY-MM-DD

Reference role: Visual-system input only; no affiliation or exact reproduction is implied.

## Product job
[Audience, surface, user decision, required content/actions, platform, and constraints.]

## Direction
[One concrete sentence describing the adapted visual system.]

## Preserve, adapt, omit
| Aspect | Reference signal | Product decision | Reason |
| --- | --- | --- | --- |
| ... | ... | Preserve / Adapt / Omit | ... |

## Tokens
[Semantic colors, typography, spacing, shape, elevation, imagery, and motion.]

## Components and states
[Navigation, actions, forms, data display, content modules, and required states.]

## Responsive and accessibility behavior
[Reflow, type limits, touch/keyboard behavior, focus, contrast, and reduced motion.]

## Do / avoid
[Short rules that preserve the signature and prevent generic drift.]

## Acceptance checks
[Observable rendered-interface checks appropriate to the task.]

## Evidence boundary
[What came from Refero, what was adapted, and what has or has not been verified in the product.]
```

## Implementation prompt handoff

When handing the direction to an implementation workflow, keep visual context separate from product requirements:

```text
Use [Refero style + URL] as the primary visual reference.
Preserve: [2-4 signature traits].
Adapt: [responsive, brand, accessibility, asset, or density changes].
Omit: [source-specific or unsuitable traits].

Build [specific surface] for [audience and job]. It must include [content, actions,
states, platform constraints, and observable acceptance criteria]. Reuse the
project's existing components and tokens where they meet the adapted direction.
```
