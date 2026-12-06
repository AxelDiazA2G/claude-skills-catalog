# Lighting for LED walls and virtual production (ICVFX)

## What the wall does and doesn't do

| The LED volume provides | It cannot provide |
|---|---|
| Ambient/fill light that matches the background (sky, city, interior) | **Hard, parallel sunlight.** Panels are large, near, soft and low-output per area. Add a real hard source (HMI or LED Fresnel) for the sun |
| Correct reflections on glossy props, armour, eyes and cars (Fraser: subtler, correct highlights versus green screen) | Full-spectrum colour. Most walls are narrow-band RGB, so skin under wall light alone can look off. Supplement with broad-spectrum fixtures (RGBW/RGBACL panels, or image-based lighting fixtures pixel-mapped to the content) |
| Interactive light that changes with the content (fire, passing lights, sunsets) | Unlimited contrast. Spill from physical lights greys the wall's blacks |

## Procedure

1. **Build the environment for light, not just for the lens.** Even if you only shoot one direction, build 360° so that reflections and ambient light are correct (*The Mandalorian*). Make the sun disc far brighter than the surrounding sky so the light it casts matches (Fraser, AC).
2. **Set the wall level to the camera exposure.** Expose for the talent first, then set wall brightness (nits) so the background reads at the intended level. Walls are often run well below maximum. Check the brightest content isn't clipping and the blacks aren't lifted by spill.
3. **Add the physical key and sun.** Hard sources need flags to keep them off the wall. Match their direction to the sun/key direction in the content, and their CCT to the content's white point (check with a colour meter on the wall and the talent).
4. **Use the ceiling** (or overhead LED/pixel-mapped panels) for top/ambient light and sky reflections. Use movable flats (wild walls) to close the volume for reflections or to open it for access.
5. **Synchronise.** Genlock the wall to the camera, and set shutter and frame rate to avoid scan lines. Check for refresh banding at the actual shutter angle.
6. **Moiré and pixel pitch.** Keep the wall softer than the focus plane (deep background, shallower DoF). As a rule of thumb, keep the closest camera-to-wall distance in metres at least equal to the pixel pitch in millimetres, and test at your lens and stop. Moiré appears when the wall is near focus.
7. **Colour pipeline.** Calibrate wall content to the camera (OCIO/ACES). Match the inner frustum and outer (lighting) content's exposure and white balance.
8. **Talent distance.** Keep talent far enough from the wall that it stays defocused and doesn't throw strong coloured spill on the back of the head unless intended (2-4 m or more is typical).

## Plot sketch: car interior on a volume

```
     LED wall (driving plate, 360° content) ─── reflections in glass/paint, ambient on faces
     LED ceiling ─── sky/street-light passes (interactive)
                 [car]   ← talent
     Pixel-mapped panels / RGBW fixtures right and left: passing streetlights, driven by the content
     Hard key (LED Fresnel, flagged off the wall) only if the content has a sun
     Camera on a mount outside the window
```

## Rogue One / Mandalorian facts (Greig Fraser, AC)

- *Rogue One*: a curved LED screen (9 mm pitch) was the main light source for the cockpit and landing scenes.
- *The Mandalorian*: a 270° curved wall about 20 ft high (~1,300+ panels) plus an LED ceiling and two movable flats closing the last 90°. Light and reflections came from the wall. Risk: if the volume goes down, the shoot stops.
- Antecedent: *Gravity*'s LED "Light Box" (Lubezki, AC Nov 2013).

## UE notes (nDisplay)

- Content brightness and white point come from the UE scene plus the wall's colour calibration. Exposure in the inner frustum must match the outer frustum.
- Lights inside the UE scene light the CG world only. Real light on actors comes from the wall, the ceiling and physical fixtures. Plan a DMX link (UE DMX plugin) if physical fixtures should follow content cues.
