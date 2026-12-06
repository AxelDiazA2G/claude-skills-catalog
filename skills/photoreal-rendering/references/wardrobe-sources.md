# Wardrobe: realistic MetaHuman-compatible clothing, legally

Clothing is a large share of a character's screen area. Default or game-style garments (too thick, too clean, no folds, no stretch, perfect seams) undo good skin and hair. Get garments from licensed sources, simulate or wrinkle them, then dirty them.

Agents must not log in, accept licences or buy on the user's behalf. List options, prices/licence types, and let the user do the account steps.

## 1. Sources

| Source | What you get | Format / version | Login / cost | Licence notes |
|---|---|---|---|---|
| **MetaHuman Creator (in-engine, UE 5.6+)** wardrobe | Epic-provided outfits and garments, many **parametric** (resize to body) | Outfit Asset (Chaos cloth asset type) + Wardrobe Items | Epic account; free with UE | Covered by MetaHuman/UE licence |
| **Fab** (fab.com), MetaHuman > Clothing | Free and paid outfits from Epic and third parties; "Outfit Clothing" (parametric, may auto-resize) and "Skeletal Clothing" (fixed body sizes) | **.mhpkg** MetaHuman package: Import or drag into Content Browser; **does not work before UE 5.6** | Epic account login on Fab; free items still need "purchase" at $0 | Per listing: **Fab Standard License** (any engine/tool unless stated) or **UE-Only**; read each listing. MetaHuman character use outside UE allowed by Epic, third-party clothing only per its listing |
| **Marvelous Designer** (or CLO 3D) | Pattern-based garments with real drape, folds, seams | Export OBJ/FBX/Alembic; bring into UE and build a parametric outfit via MetaHuman "tailoring your own wardrobe items" workflow, or skeletal clothing | Paid subscription (Personal/Enterprise; check current price); user's account | You own garments you author; marketplace (e.g. CLO-SET Connect) assets carry their own licence |
| Self-authored in DCC (Blender/Maya + Substance) | Full control | FBX + MetaHuman DCC export of body as fit reference | | Own work |
| ArtStation / Superhive (Blender Market) / other stores | MetaHuman-ready outfits | varies (.mhpkg or FBX) | store account | Licences vary widely (e.g. one-project or capped-sales licences); check commercial terms |

Avoid: ripped game assets, "free MetaHuman clothes" uploads of commercial assets, Daz/Character Creator content without a licence that allows UE/MetaHuman use (Daz content generally needs an Interactive licence for game-engine use).

## 2. MetaHuman parametric clothing facts (Epic docs)

- The **Outfit Asset** is a Chaos cloth asset type that can hold parametric clothing. It records the source body the garment was made for, then warps it to the target body's measurements.
- Wardrobe clothing is either **parametric** (resizes with the body) or **skeletal** (fixed size). Skeletal clothing can now be authored for any body shape, not only the base archetypes.
- Fit tighter/looser by choosing a different source size in **Source Size Override**.
- 5.8 fixes: removing a wardrobe item now unwears and unprepares it; stale items cleaned by Remove Unused Wardrobe Items; MetaHuman Manager can package selected wardrobe sub-assets **[5.8 notes]**.
- MetaHuman Crowd (Experimental, 5.8) composes characters from modular head/body/hair/clothing collections.

## 3. Making clothing look real

| Problem | Fix |
|---|---|
| No folds at elbows, knees, waist, armpits | Simulate (Chaos Cloth / Marvelous) in a posed state or add compression wrinkle normals driven by joint angle |
| Cloth too thick or too stiff | Real thickness 0.5-3 mm (shirts), 3-6 mm (denim/wool coats); bend stiffness lower; density matched to fabric |
| Floats off the body / clipping | Collision against physics asset, offset 2-5 mm; check shoulders and collar in profile |
| Too clean | Lint/fuzz (Substrate Fuzz or sheen), pilling, faded wash on denim seams/knees, sweat darkening (armpits, back), dust on shoes, creasing on shoes at the toe flex |
| Uniform fabric | Weave normal at correct scale (shirt weave ~0.2-0.5 mm, denim twill ~1-2 mm), roughness by fibre (cotton 0.7-0.9, silk 0.3-0.5 with anisotropy, leather 0.4-0.6) |
| Perfect seams/fit | Slight asymmetry, sleeve bunching at the wrist, untucked shirt at the back, pocket bulges |
| Static during motion | Chaos Cloth simulation on hems, skirts, coats; or cached Alembic from Marvelous |

## 4. Licence checklist for the user

1. Note each asset's source URL and licence type in the project's asset log.
2. Confirm commercial use and whether use outside Unreal is allowed (matters if rendering in another DCC).
3. For MetaHumans themselves: MetaHuman is covered by the UE licence (free under USD 1M annual revenue; seat licence above when rendering outside UE). MetaHumans may not be used as AI training data. Verify current terms at metahuman.com/license.
4. Keep receipts of $0 Fab "purchases".
