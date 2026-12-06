# How renowned DPs and TV lighting directors actually work

These are documented methods with sources (see `sources.md`). Each entry separates **what they said or did** from **how to apply it**. Avoid the myths noted at the end.

---

## Roger Deakins, CBE, ASC, BSC

**Documented**
- **A ring of small sources makes a soft wrap.** For *Jarhead* (AC, Nov 2005) he described making "a sort of ring" of lights round the character. The lamps at three-quarter side are the hottest, and they're progressively dimmed toward the front, "creating this soft wrap of light." For a cinema-audience scene he hung 45 Tweenies overhead in a triangular arrangement instead of using one large source.
- **Soft overhead rigs.** On *A Serious Man* (synagogue) he used a rig hung about 20 ft above the centre of the space: ~17 kW total, dimmed to about 40%, with muslin dropped from the rig shot by shot as extra fill. That was the only lighting.
- **Bounce when space is tight.** On *Unbroken* a large bounce outside the windows was more efficient than a grid of small lamps. His stated priorities are "quality of light, aperture and cost – in that order" (rogerdeakins.com forum).
- **Many focused lamps make one soft source, for control.** He builds soft sources from multiple directly focused lamps so that he can steer where the light goes.
- **Documentary roots:** "My lighting approach hasn't changed all that much; it's still basically what I learned shooting documentaries" (AC on *The Village*, Aug 2004).
- **Motivated sources even in heightened worlds.** On *Blade Runner 2049* gaffer Bill O'Leary described the approach as motivated and naturalistic (ARRI). The Wallace interiors were imagined as an artificial world where light moves like sunlight.
- *Sicario* (AC Oct 2015 / ASC Film Book) covers space lights, sunlight and custom top lights.

**Apply**
- Build the key from a dimmable array, brightest at about ¾ side and falling off toward the front. In UE this is 3-5 RectLights in an arc with intensities like 100/70/40% (`unreal-mapping.md`).
- For rooms, use a high, soft, dimmable overhead (space lights or a soft box) as the ambient, then subtract with negative fill.
- **Cove light** (a PremiumBeat reconstruction, not Deakins' own term): unbleached muslin wrapped round part of the set, lit by small Fresnels from below or the side. It gives a warm, soft, low-angle ambient that still reaches eyes looking down.

---

## Emmanuel "Chivo" Lubezki, AMC, ASC

**Documented**
- *The Revenant* (AC Jan 2016, ASC "Wrap Shot", British Cinematographer): shot with **natural light and period firelight only**. The single exception was a campfire scene, where bulbs placed round the fire created "a cushion of light" because wind made the flames erratic. Film tests weren't sensitive enough for dawn and dusk, so he moved to the **ARRI Alexa 65**. Wide lenses (12-21 mm), long takes, shot in story order. Winter daylight windows were about 9:30-16:00, sometimes with only about 5 usable hours. "I wanted to kill any artifice."
- An earlier natural-light lineage includes *The New World* and *The Tree of Life* with Malick.
- *Gravity* (AC Nov 2013): the actors were lit inside an LED "Light Box" whose panels displayed the pre-visualised environment. It was a direct precursor of LED-volume lighting.

**Apply**
- When the brief is "natural", schedule around the sun (magic hour, the direction of light at each time) and block actors to face into soft skylight with the sun as a backlight.
- Firelight: put flicker on dimmers or in UE flicker curves, at about 1,800-2,000K, with randomised ±0.5 stop variation.
- In CG, a natural light look means **one directional sun plus an HDRI/sky**, with no added character lights except a subtle "cushion" bounce.

---

## Vittorio Storaro, AIC, ASC

**Documented**
- *Writing with Light* (books: Vol. 1 The Light, then Colour, then The Elements; 1992 documentary): light and colour carry meaning through the story.
- *Apocalypse Now* (AC Feb 2001): near-monochrome at the start, then an imposed, unnatural colour (red) on a natural one (green) as the war escalates, moving toward the surreal by the end.
- *The Last Emperor*: the development of a man's identity told through colour symbolism (Film Comment). *The Conformist*: chiaroscuro as a visual allegory of Fascist Italy.
- *Bulworth* (AC Jun 1998): colour used to structure the story.

**Apply**
- Write a **colour script**: assign a hue or temperature to each act or character state, and change it at story turns, not at random.
- Use lighting changes *within* a shot (dimmer cues or Sequencer keyframes) to mark an emotional change.

---

## Gordon Willis, ASC

**Documented**
- *The Godfather*: **top light** on Brando. "You don't really want to see his eyes… You can't." Partly practical too, since Brando wore special makeup that top light handled best.
- AC June 1971 (on set): he kept a thin negative, "Theoretically, the negative is about one-half-stop underexposed, but it's even more than that," and used chocolate-toned gelatin filters for a brown look.
- AFI seminar (AC Sep 1978): he lit from up high, avoided floor light, and underexposed the contemporary material in *Part II* by half a stop while printing the period material warm and dense.
- Nicknamed the "Prince of Darkness" for heavy underexposure and an amber palette.

**Apply**
- Use a high soft top source (60-90°) with no fill, keep black levels truly black and expose the face ½-1 stop under the "normal" target.
- Use it when a character's interior is hidden. Drop it (add an eye light) when the audience must connect.

---

## Bradford Young, ASC

**Documented**
- Prefers **bounced light** to direct light, and finds "subtle strokes of light". On bounce reaching the meter: "technically 'underexposed,' but really what we're doing is decreasing the light so we can increase the richness of the skin tone" (ASC interview, via PremiumBeat).
- *Team Deakins* podcast (ep. 90): blacks everything out and then adds light, "subtracting is adding". Wants it in camera rather than fixed in post.
- Work includes *Pariah*, *Selma* and *A Most Violent Year* (AC Feb 2015), and *Arrival* (AC Dec 2016; Oscar nomination).

**Apply**
- Rich, deep skin: use a bounce key rather than a direct fixture, about ½-1 stop under a "textbook" exposure, with controlled shine and minimal fill. Grade blacks lifted slightly and soft rather than crushed.
- Start from darkness (blackout, negative fill everywhere) and add only what the story needs.

---

## Hoyte van Hoytema, ASC, FSF, NSC

**Documented**
- Prefers fixtures at the **periphery of, or outside, the set**, shining in through large diffusion or bounce. That keeps naturalism and frees actors and camera (Wolfcrow analysis; consistent with his AC interviews).
- Favours the 18K ARRIMAX for pushing light through windows. Uses CTO, CTB and plus/minus green for colour accents.
- *Spectre* (AC Nov 2015, ASC blog with gaffer David Smith): a grand hall's ambient came from 50 space lights in a soft box with a silk dyed ¼ CTO.
- *Interstellar*: front projection for spacecraft windows, so the light comes from the projected image. *Oppenheimer* (AC Oct 2023): naturalistic lighting, 65 mm/IMAX film, and a networked console programme for long-range lighting control ("Long-Range Lighting for *Oppenheimer*").

**Apply**
- Push big sources from outside through windows and large diffusion so the space is lit, not the actor. In UE, use large RectLights placed outside windows, plus a sky.
- Use interactive content (projection/LED) for anything visible through windows or for vehicle interiors.

---

## Greig Fraser, ASC, ACS (virtual production)

- *Rogue One*: LED screens (9 mm pitch) lit the cockpits and space-battle landings.
- *The Mandalorian* (AC "This Is the Way"): a 270° curved LED wall about 20 ft tall (about 1,300+ panels) with an LED ceiling and movable flat panels covering the remaining 90°. The wall provided the lighting and reflections, so even shots facing one direction needed a 360° environment. The sun in a sunset environment had to be far brighter than the sky for the light to match. His caveat: if the Volume fails there's no plan B.
- See `virtual-production.md`.

---

## TV lighting directors (news, studio, entertainment)

- **Wide-shot news sets (NewscastStudio):** wide establishing shots push keys 18-30+ ft from talent, beyond the reach of soft panels and Fresnels. Ellipsoidals with frost are now common as keys. In smaller studios (fixtures within about 10 ft), soft sources (e.g. ARRI SkyPanel, Rosco) work.
- **CHCH Hamilton (2023):** the 4K camera choice set a requirement of 60-80 fc on talent. Elation KL Panels for soft coverage, and KL Fresnel 6 CW for keys and backlights.
- **BBC *Morning Live*:** tunable LED Fresnels did key, back, fill and general coverage, often at full output (18,000 lm) to compete with daylight through the glass wall.
- **BBC LEL guidance:** a low-energy rig must match the colour and lux performance of the tungsten it replaces.
- **VLS fundamentals:** a starting point of base/fill 50 fc, key 150 fc and back 100 fc. Backlight at 60-75° elevation, talent at least 3 ft from the set.
- **Method common to TV LDs:** plot on paper or in CAD first (grid positions, cameras, desk marks), give each presenter a key and backlight on DMX, check every camera on the vision mixer, and match levels and tint with the vision engineer (shading/CCU) so cuts are seamless.

---

## Myths to avoid

- "Deakins only uses one light." He uses arrays, bounce rigs and many fixtures, unified to read as one source.
- "Lubezki never uses lights." That's true of *The Revenant* (with one exception), not of his whole career (*Gravity*, *Birdman* practicals rigs).
- "Underexposure = dark film." Willis and Young control *where* light falls and print or grade for density. Their exposure is deliberate, not noisy.
- "Three-point lighting is how films are lit." It's a teaching model. Professional plots start from motivation and subtraction.
