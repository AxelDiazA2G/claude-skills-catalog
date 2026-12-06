---
name: refero-design-direction
description: Select and adapt live Refero Styles references (styles.refero.design, 2,000+ design systems taken from real product websites, each as a DESIGN.md) into a project-specific visual direction, DESIGN.md or UI implementation. Use when the user names Refero, pastes a styles.refero.design URL, asks for a design system based on a real site ("make it feel like Linear / Stripe / Apple"), wants a DESIGN.md for an AI coding tool, or wants reference-led direction for a web or mobile UI.
---

# Refero Design Direction

Use [Refero Styles](https://styles.refero.design/) as a live visual-reference library. Turn a relevant style into decisions that fit the user's product. Do not recreate the source website.

This is the visual-direction layer of UI work. Product requirements, accessibility, platform behaviour, the repository's existing design system and the user's requested implementation still come first.

Sibling skills:
- `design-direction` sets the overall point of view.
- `design-taste-frontend` builds the page.
- `typography-and-layout` and `color` refine tokens.
- `critique` reviews the render.

Use Refero when a real-site reference should anchor those choices.

## Reading Refero from Claude

Refero's `robots.txt` blocks AI crawlers (ClaudeBot, GPTBot and others) and points AI tools to its own MCP server. Respect that:

1. **Refero MCP first.** If a `refero` MCP server is connected (tools named `mcp__refero__*`), search and read styles through it. It is Refero's official route for agents, at `https://api.refero.design/mcp`. It may need a paid Refero plan and the user's own sign-in or token. If it isn't connected, tell the user it can be added with `claude mcp add --transport http refero https://api.refero.design/mcp` (docs: https://doc.refero.design/mcp/getting-started). Do not add it or handle their token yourself.
2. **Otherwise, read only the pages the task needs.**
   - Use the exact style URL the user gave, or find two or three candidates with WebSearch: `site:styles.refero.design/style <surface> <constraints>`.
   - Read each chosen page with WebFetch, or in the browser pane when you need to see the visuals.
   - Style pages are server-rendered. The text holds the summary, palette with roles, typography, spacing, components and do/don't guidance.
   - Never walk the sitemap, page through the catalogue or download styles in bulk. Don't use a scraping MCP for Refero either.
3. **Pasted DESIGN.md.** If live access fails, use a DESIGN.md or URL the user pastes, and say the reference could not be checked live.

## Source and scope rules

- Inspect Refero live during the task. The catalogue and individual style pages change, so don't rely on a remembered list.
- Resolve only the few references needed for the current design job.
- Treat a Refero page as a derived reference, not proof of the source site's production CSS, accessibility or official design system.
- Reuse system-level ideas: palette roles, typography relationships, spacing rhythm, component weight, imagery treatment and visual restraint.
- Do not copy source logos, trademarks, product copy, screenshots, proprietary illustrations or paid fonts without suitable rights. Substitute assets and type deliberately.

## Workflow

1. **Establish the design job.** Pin down the product, audience, screen or flow, information density, desired tone, required content, actions and states, platform, brand constraints and technical constraints. When repository files are in scope, inspect its components, tokens, dependencies and CLAUDE.md before choosing a direction.
2. **Select the reference.**
   - If the user supplied an exact style URL, inspect it and use it unless it clearly conflicts with the product job. Explain any mismatch.
   - Otherwise search by screen type and constraints, not brand admiration.
   - Shortlist no more than three candidates. Compare job fit, density, signature traits, how feasible they are to build, and risks.
   - Choose the strongest candidate when the evidence is clear. Ask the user only when the alternatives would materially change the product direction.
3. **Inspect the chosen style page completely.** Record its title, exact URL, access date, one-sentence signature, palette roles, typography, spacing and grid, shape and elevation, imagery and motion, component patterns, and its stated do/don't guidance.
4. **Reconcile conflicts in this order:**
   1. product and content requirements;
   2. accessibility, usability and platform conventions;
   3. the existing brand, components and tokens;
   4. the reference's aesthetics.
5. **Translate the style rather than pasting it wholesale.**
   - Mark what is preserved, adapted and omitted.
   - Use no more than two source references. When two are justified, name one primary system and one limited accent donor.
6. **Deliver at the requested boundary:**
   - Direction only: the chosen reference, the rationale, the adaptation decisions and a concise implementation-ready brief.
   - Design spec: create or update the requested `DESIGN.md` using [the adaptation guide](references/adaptation-guide.md).
   - Implementation: apply the adapted system through the product's existing components first, cover real interaction states, and check the rendered interface at relevant sizes (browser pane screenshots at desktop and phone widths).
   - When the user asked only for analysis or a recommendation, don't modify project files.
7. **Report evidence honestly.**
   - Link the exact Refero page and state when it was inspected, and whether through the MCP or the public page.
   - Keep reference inspection, source changes, automated checks and browser or device checks distinct.

## Quality bar

Before finishing, confirm:

- the reference matches the actual interface job and audience;
- the exact live source and inspection date are recorded;
- preserve/adapt/omit decisions are explicit;
- tokens have semantic roles, and font and asset substitutions are feasible;
- responsive behaviour, contrast, focus, reduced motion, and loading/empty/error/success states are covered where relevant;
- the result does not imply affiliation with, or exact reproduction of, the source brand;
- any implementation claim is backed by a test or a rendered-interface check.

Read [references/adaptation-guide.md](references/adaptation-guide.md) when comparing candidates, writing a project `DESIGN.md`, blending references or turning extracted values into production tokens.

*Origin: written with Codex on 2026-08-25 from the owner's request; ported to Claude Code on 2026-12-06. It now uses the Refero MCP first and reads single pages otherwise.*
