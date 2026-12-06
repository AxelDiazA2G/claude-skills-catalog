# Film production design

Load this for drama, period, genre, commercials with a story, or any scene that needs a believable world rather than a "studio".

## 1. The job and the department

The production designer owns the look of everything that is not an actor or a costume: architecture, locations, sets, colour, texture, props and graphics. They work with the director and DP from script stage. Below them: supervising art director, art directors, set designers/draughtspeople, set decorator (dressing) and buyers, prop master, construction coordinator, scenic painters, greens, graphics, and on modern shows the virtual art department (VAD) (Barnwell 2004; LoBrutto 2002).

Process (LoBrutto, Barnwell, ADG practice):
1. **Script breakdown**: list every set, location, time period, day/night, number of scenes and pages per set. Sets with many pages earn a build.
2. **Research**: period photos, paintings, architecture, films. Stockhausen used Library of Congress photochrom prints of alpine resorts for *The Grand Budapest Hotel*; Fisk worked from ~150 period photographs from P.T. Anderson for *There Will Be Blood*; Greenwood drew on Russian paintings for *Anna Karenina*.
3. **Concept**: a metaphor that drives every decision. Vermette (*Dune*): brutalism as a colonizer's "show of power", scale that "diminishes human beings". Greenwood (*Anna Karenina*): the whole story in a decaying theatre, a metaphor for a decaying aristocracy, born of a budget limit.
4. **Location vs build decision**: find, adapt, or build (full, partial with wild walls, or miniature/extension).
5. **Drawings and models**: plans, elevations, white card models, previs (now often in Unreal).
6. **Colour and material boards**, signed off with DP and costume designer.
7. **Build, paint, age, dress**, then camera tests under the actual lighting.

## 2. Designer approaches (patterns to borrow)

| Designer | Signature practice | Borrow this |
|---|---|---|
| **Rick Carter** (*Forrest Gump*, *Jurassic Park*, *Avatar*, *Lincoln*) | Starts from story metaphor and emotional intuition; found one piece of land that "personified" Forrest and put Jenny's farm, the tree and "Vietnam" on it; on *Avatar* split design between physical and digital | Find the one place that *is* the character, then make everything else orbit it. Plan physical vs digital split early |
| **Dante Ferretti** (*Gangs of New York*, *The Aviator*, *Hugo*, with set decorator Francesca Lo Schiavo) | Builds whole worlds on stages: *Gangs* entirely at Cinecittà, full-scale Five Points streets, "nothing smaller, maybe bigger"; with Scorsese, "nothing on screen that's not real" | Over-scale slightly for the lens; build streets as continuous spaces so camera can travel |
| **Sarah Greenwood** (*Atonement*, *Pride & Prejudice*, *Anna Karenina*, *Barbie*, with set decorator Katie Spencer) | Colour decided with costume: changed corridor green in *Atonement* so Knightley's green dress would keep its emphasis; contrasts households through dressing density (cluttered Oblonsky home vs spare Karenins) | Set palette is subordinate to the key costume. Density of dressing = character |
| **Patrice Vermette** (*Dune*, *Arrival*, *Sicario*) | Design from in-world physics: 500 mph winds -> angled walls, thick concrete to keep cool, slit light wells. Mood boards mixing WWII bunkers, Aztec and Brazilian brutalism | Derive form from the world's rules; use light slots as architecture |
| **Adam Stockhausen** (Wes Anderson films, *12 Years a Slave*, *West Side Story*) | Storyboard animatics as the roadmap; miniatures (Grand Budapest at 1:18, observatory 1:12, forest 1:8, by Simon Weisse's team), painted backings, hand-made fabrics and murals, real antiques; pastel palette from Karlovy Vary's tangerine/pistachio/ochre buildings; separate garish green/orange palette for the 1960s era | One palette per era/act. Frontal, symmetrical sets designed for one lens position. Miniatures and painted backings are legitimate |
| **Jack Fisk** (*There Will Be Blood*, *The Revenant*, *Killers of the Flower Moon*, Malick films) | "Like I'm making a documentary": builds complete 3D structures on location, "so it can be shot from 360 degrees"; uses period tools; lets actors add dressing (Day-Lewis' pee pots, food on floor); site planning from walking the land and aerials | Build complete, real-material environments when the camera roams; let use create the mess |

## 3. Colour

- Work in a **colour script**: per set or act, a palette of 3–5 hues and a value key (dark/mid/light). Assign the most saturated colour to the story beat, often a costume.
- Desaturate and darken backgrounds 10–30% relative to the subject so skin and costume lead.
- Period and place: derive palettes from period reference (photochroms, paintings, faded paint chips), then push or mute.
- Each era or world gets its own palette (Grand Budapest 1930s pastel vs 1960s green/orange; Moscow vs St Petersburg in *Anna Karenina*).
- Sample physical paint under the show's actual lights and camera before committing (a paint chip under daylight is not what the LUT will show). Build ramps in OKLCH with `color`.

## 4. Texture, aging and breakdown

Texture is what light grabs. A flat painted wall under a raking light looks like a flat painted wall; plaster, slats, tile and fabric give the DP shapes.

Breakdown rules (scenic painting practice):
- Age follows **use and weather**: grime at hand height around switches, door edges and handles; scuffs at kick height; paths worn in floors along traffic lines; sun fade on the window side; water stains below windows and pipes; soot above heat sources.
- Build in layers: base paint -> glaze washes (darker in recesses) -> dry-brush highlights on edges -> spatter -> dust (fuller's earth, in film) in horizontal surfaces and corners.
- Graduate: heaviest at the bottom of walls and in corners, lightest at eye level centre.
- Nothing is pristine except what the story says is new; and "new" still has dust on top of picture frames.
- Clutter has logic: the newest things on top, frequently used things within arm's reach, stacked by the person who stacks them.

## 5. Scale and proportion

- Ceiling height sells status: domestic 2.4–2.7 m; period grand rooms 3.5–5 m; Dune-style power architecture 10 m+ so figures read small.
- Doors standard ~2.0–2.1 m; raising them to 2.4 m makes a room feel grand without looking wrong.
- Forced perspective: shrink background elements progressively to fake depth on a short stage; works only from the designed camera position.
- Miniatures: scales of 1:8 to 1:24 for exteriors; shoot at frame rate ≈ 24 × √(scale denominator) for things that fall or move (traditional VFX rule).
- Over-scale props 5–15% for wide-lens stage sets (Ferretti's "maybe bigger"), because wide lenses shrink the background.

## 6. Practicals built into sets

- Wire every visible lamp, sconce, chandelier, screen and sign to a dimmer channel; choose bulb and shade to motivate the DP's light.
- Place practicals behind and to the side of talent (back third, key side) to motivate edge and key, and to show depth.
- Hide real sources inside architecture: coves, pelmets, light wells (Vermette's slits), behind columns, under counters.
- Screens and signs: replace with controllable content; keep them 1–2 stops below clipping unless glow is wanted.

## 7. Stage construction for camera and lighting

- **Wild walls**: flats on casters or pins so cameras can shoot from where a wall stands.
- **Ceiling pieces**: build only where low angles see them; make them removable for top light.
- **Raised floors**: build the set on 30–60 cm decks so low angles, trap doors, and under-floor lighting are possible.
- **Backings**: painted or printed translights outside windows and doors; LED volumes are "just another backing" (ADG Perspective, 2023).
- **Swing sets**: one shell redressed to be several rooms.
- **Build to camera vs build 360**: Anderson-style frontal sets build to a few lens positions; Fisk-style roaming cameras need complete spaces.

## 8. Virtual production sets (LED volumes)

- Physical art department and VAD design one world together. Every physical set piece that also appears on the wall must be scanned and rebuilt digitally; final look decisions are made through the lens in the volume (VFX Voice "commandments").
- The physical-virtual seam: match floor material, value and colour exactly; dress the seam with real props (sand, rubble, furniture) colour-matched to the wall; use colour-correct regions in UE to blend.
- Wet or glossy floors and props pick up real reflections of the wall and sell parallax (Star Trek: SNW, Discovery).
- Depth: physical FG 3–6 m deep in front of the wall; many props at different depths give focus pullers planes to work with; add haze and diffusion.
- Keep the wall soft: focus on talent ≥ 1 m per mm pitch from the wall; avoid steep angles (moiré).
- Colour: match physical samples to wall content under the camera, not on monitors (colours on LED differ from preview monitors).
