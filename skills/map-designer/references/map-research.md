# Map design for code-drawn documentary video: research for the `map-designer` skill

Scope: maps drawn as SVG and rendered frame by frame (fframes). No tiles and no network at render time. Geodata is pre-downloaded vector or raster.
Researched 2026-10-21.

**Label key**
- **[S]** documented: the source says it.
- **[H]** heuristic: practitioner rule of thumb or our own inference, not stated by a source. Treat it as a default you may tune.

Where a URL is given with an [H], it is context, not proof.

---

## 0. TL;DR rules for the skill

1. **One base, one accent.** Use a muted, low-chroma base with land and water separated by value, not by hue alone. Use one or two saturated accents for the subject. [S] figure-ground and value contrast; [H] the exact counts.
2. **Pick the projection by extent.**
   - World: Equal Earth.
   - Mid-latitude region that is wide east–west: Albers or Lambert conformal conic.
   - Compact or north–south region: Lambert azimuthal equal-area, centred on the subject.
   - Never Mercator for continents or the world. [S]
3. **Generalise to the frame.** Use Natural Earth 110m, 50m or 10m by zoom, plus Visvalingam simplification. Never draw sub-pixel coastline detail. [S]
4. **Follow Imhof's labelling rules.**
   - Water: italic and blue-ish.
   - Areas: uppercase and letter-spaced across the shape.
   - Points: label sits top-right of the dot first.
   - Never upside-down; no overlaps.
   [S]
5. **Be correct for the date.** Borders, names and capitals as of the date being narrated. Mark uncertain borders as fuzzy or dashed. [S] for practice; [H] for the house rule.
6. **Motion serves reading.**
   - Animate one change at a time, because of change blindness.
   - Hold labels long enough to read: about 0.3 s per word, minimum about 1.2 s. [S]
   - Draw routes on the narration word. [H]
7. **Lint it.** Label size, label count, land/water ΔL, hue count, projection and as-of date are all checkable. See §6.

---

## 1. Studio and channel practice

Most of these channels publish little about their own process. Where no first-party source exists, the description comes from observing the videos and is marked [H].

### 1.1 Vox Atlas (Sam Ellis) and Vox Borders / Johnny Harris

- **[S]** Vox Atlas videos pair animated maps with news clips, photos and data visualisations. Ellis switches between a bird's-eye map and ground footage. He imports geolocated point data (for example every well in Egypt, one dot each). He traced non-geolocated material from old books. One video took about 5 weeks. https://www.storybench.org/vox-atlas-producer-sam-ellis-on-his-map-animations/
- **[S]** The palette shown in that piece:
  - city limits shaded red;
  - landmark callouts on yellow banners;
  - yellow boxes outlining areas;
  - red and black 3D data spikes.

  In short, a muted base with one or two hot accents. (Same source.)
- **[S]** Vox used Google Earth Studio for 3D orbits, for example a slow drone-like orbit around a plant. Ellis called keyframing its most useful feature. https://medium.com/google-earth/how-vox-video-uses-earth-studio-for-dynamic-visual-storytelling-703fc871766e
- **[S]** Ellis's approach starts from the "napkin drawing" idea: explain by sketching the geography. https://www.storybench.org/how-vox-explained-chinas-belt-and-road-initiative/
- **[S]** The Johnny Harris look is widely built with After Effects plus GEOlayers, often on a custom Mapbox style with labels stripped. Tutorials animate five camera properties (lat, lon, zoom, bearing, pitch) and offset the bearing keys so the camera "comes down and orbits." They add paper and grain textures, Posterize Time to 12 fps, and masked blur to imitate a lens.
  - https://aescripts.com/learn/post/create-a-johnny-harris-style-animated-map-montage
  - https://www.flatpackfx.com/blog/johnny-harris-style-map-animation-adobe-after-effects

  These are third-party tutorials, not Harris's own statement.
- **[S]** A mapmaker for Harris describes the pipeline: Google Earth Studio track points, exported as 3D data, then a script builds an After Effects camera with text nulls that follow the camera. https://www.premiumbeat.com/blog/making-maps-for-johnny-harris/
- **[H] Harris "paper" style:**
  - beige or cream land;
  - desaturated blue-grey water;
  - hand-drawn marker strokes for borders and routes;
  - torn-paper or photo cut-outs pinned to the map;
  - push-in plus bearing rotation toward the subject;
  - heavy grain.

  Reproduce it in code with:
  - an SVG `feTurbulence` paper texture, seeded and static per shot;
  - a stroke-dashoffset "marker" reveal with a slightly jittered path;
  - 12 fps stepped holds on overlays only, never on the camera.

### 1.2 Kings and Generals

- **[S]** No first-party making-of was found. An outside studio that produced for the channel says the channel's policy is "storytelling through an interactive map". Their pipeline was: script, scene breakdown, choose the map-drawing technology, icon and font kit, then scene animation. https://asterman.org/works/creating-videos-for-the-kings-and-generals-youtube-channel
- **[H]** The observed style:
  - painted, relief-textured terrain base in desaturated greens and ochres;
  - faction colour fills at partial opacity;
  - unit blocks or banners (rectangles with faction colour and an icon);
  - thick curved arrows for manoeuvres;
  - serif or "antique" labels;
  - slow push-ins from the theatre map to the battlefield, then 3D battle cutaways.

  Many contained beats run one movement per sentence.

### 1.3 RealLifeLore, Wendover, PolyMatter, Kurzgesagt

- **[S]** No first-party map process was found for RealLifeLore or Wendover.
- **[S]** Google Earth Studio does not render its map-style borders or labels into exports, so channels that use it overlay borders and labels themselves. https://earth.google.com/studio/docs/the-basics/interface/
- **[H] RealLifeLore:**
  - satellite or relief base with flat translucent country fills;
  - white or yellow outlines;
  - large sans labels;
  - long continuous zooms from globe to region;
  - pulsing outlines to direct attention.

  Its weakness is frequent use of the Web-Mercator base.
- **[S] PolyMatter** is described as minimalist, vector-based, flat assets with a unified palette, putting legibility and on-screen labels ahead of fast cuts. The sole creator builds visuals from simple shapes (rectangles, circles, text).
  - https://www.ad-hoc-news.de/boerse/news/ueberblick/polymatter-and-the-footprint-of-animated-explainers-on-youtube/69642572
  - https://www.skillshare.com/en/classes/make-animated-youtube-videos/1143408374
- **[S] Kurzgesagt:** the style is rounded shapes and vibrant colour. https://artsatmichigan.umich.edu/ink/2019/09/27/simple-bright-beautiful-the-work-of-kurzgesagt/ Its "Human Perspective" world map uses a projection chosen to show countries closer to true size. https://shop-eu.kurzgesagt.org/products/world-map-2-poster
- **[H]** Kurzgesagt-style maps use:
  - dark navy water, one value step below land;
  - vibrant but harmonised land hues from one palette;
  - no outlines, or same-hue darker outlines;
  - very few labels;
  - an icon-driven story.

### 1.4 Documentary history maps and 1930s–40s period maps

- **[S]** The *Why We Fight* series (1942–45) used Disney-animated map inserts in every film. Axis-occupied territory was shown in black, with "black ink spreading" over the map as the recurring image. *Prelude to War* contrasts a lit "free world" globe with a "slave world" in shadow.
  - https://en.wikipedia.org/wiki/Why_We_Fight
  - https://en.wikipedia.org/wiki/List_of_Walt_Disney's_World_War_II_productions_for_Armed_Forces
  - https://unwritten-record.blogs.archives.gov/2020/09/01/why-we-fight-prelude-to-war-americas-crash-history-lesson/
- **[S]** The National Archives hosts the restored films, which are a good reference for period motion. (Same NARA blog.)
- **[S] National Geographic, 1930s:**
  - Hand lettering gave way to photolettering. Albert Bumstead's photocomposing machine was first used on the May 1933 US supplement.
  - Charles Riddiford designed the Society's map typefaces for photomechanical reproduction; they are still in use.

  Period NatGeo maps therefore have crisp, classical serif lettering: roman for land and italic for water.
  - https://www.smithsonianmag.com/arts-culture/the-secret-to-national-geographics-maps-is-an-80-year-old-font-22205390/
  - https://www.nationalgeographic.com/maps/article/national-geographics-cartogaphic-typefaces
- **[S] WPA / Federal Art Project, 1935–43:**
  - mostly American Regionalism, "the American scene";
  - posters influenced by Bauhaus: silhouettes, pictograms, cutting unneeded information;
  - many printed as colour silkscreens;
  - pictorial maps were produced (e.g. "The Old Northwest Territory", Ohio, 1937).
  - https://en.wikipedia.org/wiki/Federal_Art_Project
  - https://adht.parsons.edu/historyofdesign/objectives/wpa-posters/
  - https://www.raremaps.com/mapmaker/727/Federal_Art_Project_WPA
- **[H] Period style recipe (1930s–40s):**
  - limited palette of 3–5 flat ink colours on off-white or buff stock;
  - slight misregistration between ink layers (1–2 px offset);
  - hachure or stipple for relief instead of hillshade;
  - all-caps spaced roman for countries, italic for seas;
  - newsreel-style hard black arrows and spreading black fill;
  - a gate weave of about 0.5 px and flicker on the final frame;
  - no gradients, no drop shadows.

### 1.5 Camera moves seen across the genre [H]

- **Push-in:** the theatre map eases into the subject. Use a log-zoom ease and interpolate the scale exponentially so the perceived speed stays constant. Typical length is 2–4 s.
- **Flyover or orbit:** a pitched 3D view with slow bearing rotation, usually Google Earth Studio based. In flat SVG, fake it with a slow bearing rotation of 5–15° plus a push. Keep north-up for any shot where the viewer must read the geography.
- **Rotate to the subject:**
  - Globes: rotate the orthographic centre to the subject (d3 `geoOrthographic().rotate`). The globe is usually the opener, followed by a cut or match-dissolve to the regional projection.
  - Regional projections: re-centre the projection on the subject so its shape is truest at the frame centre.
- **Hold:** after every move, hold still while labels and data appear. Never move the camera and change the data at the same time; see §5 on change blindness.

---

## 2. Cartographic design rules

### 2.1 Visual hierarchy and figure-ground

- **[S]** Borden Dent (1972) applied perceptual psychology to figure-ground and visual hierarchy. Value (lightness) contrast is a primary tool for separating figure from ground. Land/water differentiation is a special case of figure-ground and "essential in most maps."
  - Helped by breaking the graticule at the coast, vignetting the coastline, and hue plus value differences.
  - https://gistbok-ltb.ucgis.org/current/concept/CV-03-007
  - https://en.wikipedia.org/wiki/Figure-ground_(cartography)
- **[S]** Esri's primary design principles are legibility, visual contrast, figure-ground, visual hierarchy and proportion. Making water lighter or darker than land strengthens the hierarchy. https://www.esri.com/arcgis-blog/products/arcgis-pro/mapping/primary-design-principles-for-cartography
- **[S]** Rank features by importance, then map rank to style. https://www.axismaps.com/guide/labeling
  - Promote with larger, bolder, capitalised, darker or saturated styling.
  - Demote with smaller, tighter, grey styling.
- **[H] Layer stack** (each layer's z-order and contrast reflect its importance):
  1. ocean
  2. relief
  3. neighbour land, muted
  4. subject land
  5. internal borders
  6. international borders
  7. rivers
  8. data and accents
  9. routes
  10. markers
  11. labels
  12. callouts

### 2.2 Generalisation by scale

- **[S]** Natural Earth comes at 1:10m, 1:50m and 1:110m. Douglas–Peucker works for light simplification of regular shapes, but heavy use on complex coasts gives an "angular, very busy" look. https://www.naturalearthdata.com/about/data-creation/
- **[S]** Mapshaper defaults to weighted Visvalingam for map-making because it removes details too small to show clearly. With Visvalingam, `interval=` sets the approximate size of the smallest detail kept. Simplification artefacts should not be visible in finished maps.
  - https://github.com/mbloch/mapshaper/wiki/Simplification-Tips
  - https://mapshaper.org/docs/guides/simplification.html
- **[S]** Simplification can often remove 95%+ of points and keep enough detail. https://bost.ocks.org/mike/simplify/
- **[S]** At very small scales, automated hillshade from high-resolution DEMs looks like "sandpaper." Lit and shadowed slopes need "at least several pixels of width." Downsample-and-blur looks like "melted plastic," so generalise the DEM thoughtfully.
  - https://shadedrelief.com/manual_relief/
  - https://shadedrelief.com/berchtesgaden/Proceedings_10th_ICA_CMC_Patterson.pdf
- **[H] Scale picker for 1920×1080** (based on the visible span in the frame):

  | Visible span | Natural Earth set | Visvalingam `interval` |
  |---|---|---|
  | More than 60° | 110m | about 1.5 px |
  | 15–60° | 50m | about 1.5 px |
  | Less than 15° | 10m | about 1.5 px |
  | City scale | OSM extract | about 1.5 px |

  Re-simplify for each shot, not each frame, so geometry does not shimmer during a zoom. For a continuous zoom, cross-fade between two levels of detail over about 10 frames, or pre-simplify for the end scale.
- **[H]** Drop islands and lakes whose area is below about 4 px² at the shot's final scale, unless the story names them.

### 2.3 Label placement (Imhof and successors)

- **[S]** Imhof's "Positioning Names on Maps" (1962; English version in *The American Cartographer* 1975) sets the goals: legibility, clear association with the feature, no overlap with other labels or features, and labels that show the extent of what they name. Points, lines and areas each get specific rules. https://cartographicperspectives.org/index.php/journal/article/download/cp60-kern-brewer/pdf
- **[S] Point labels:** the preferred order is top-right, then bottom-right, top-left, bottom-left. Avoid directly above, below or to the side. Never place labels upside-down. https://www.axismaps.com/guide/labeling ; https://arxiv.org/pdf/2407.11996
- **[S] Area labels:** uppercase, letter-spaced, centred visually to show the area's extent. Large water bodies get uppercase stretched across the feature. https://www.axismaps.com/guide/labeling ; https://gis.unbc.ca/wp-content/uploads/2021/02/lettering2021.pdf
- **[S] Water:** italic, coloured blue. Rivers get a label that follows the line in a gentle curve with a small gap from it. Land features are labelled on land and coastal features in water.
  - https://www.axismaps.com/guide/labeling
  - https://courses.ems.psu.edu/geog486/node/557
  - https://gis.unbc.ca/wp-content/uploads/2021/02/lettering2021.pdf
- **[S] Fonts:** at most one serif plus one sans. Serif versus sans can separate physical from cultural features. Large x-height fonts stay legible small. Ranked categories should differ by at least 2 pt. https://www.axismaps.com/guide/labeling
- **[S]** Imhof's rules were codified for automation by Yoeli (1972) and Freeman and Ahn (1987), and extended by Wood (2000). (Same Cartographic Perspectives source.)
- **[H] For SVG:**
  - Put curved labels on a smoothed centreline path with `<textPath>`.
  - Keep the curve radius above about 4× the cap height.
  - Never put a label on a path whose direction runs right-to-left; flip the path instead.
  - Use a halo on dark or textured bases: `paint-order: stroke` with a 2–4 px stroke in the background colour at 60–80% opacity.
  - Avoid drop shadows.

### 2.4 Colour

- **[S] Qualitative palettes** separate classes mainly by hue with small lightness differences. ColorBrewer qualitative sets reach 8–12 classes depending on the set; sequential stops at 9 and diverging at 11.
  - https://www.personal.psu.edu/cab38/ColorBrewer/ColorBrewer_learnMore.html
  - https://www.cs.rpi.edu/~cutler/classes/visualization/S18/papers/colorbrewer.pdf
- **[S] Colour-blind safety:** at most about 4 qualitative colours. https://www.nki.nl/about-us/responsible-research/guidelines-color-blind-friendly-figures
- **[S] Rainbow schemes** cannot convey order: "how do we know if green is more or less than orange?" (Kenneth Field). https://medium.com/nightingale/so-you-want-to-make-a-map-58c7f55f6b20
- **[S]** Patterson aims for relief "light enough so as to not interfere with" place names and roads. https://www.shadedrelief.com/web_relief/
- **[H] Muted base plus accent:**
  - Base land and water at OKLCH chroma ≤ 0.04.
  - Neighbour countries share one fill, not one hue each.
  - The subject gets the brand accent.
  - At most one secondary accent, for the opponent or for a "before" state.
  - Total distinct hues on screen ≤ 5, counting the ink and label colour.
- **[H] Land/water value:** keep ΔL\* ≥ 8 (CIELAB) between the land and water fills. Choose a direction and keep it across the series:
  - light land on darker water (classic, Kurzgesagt-like); or
  - darker land on pale water (atlas-like).

### 2.5 Projections

- **[S]** Mercator scales area by 1/cos²φ: ×2 at 45°, ×4 at 60°, ×14.9 at 75°. Greenland looks the size of Africa, which is about 14× larger. https://atlas.co/blog/map-projections-mercator-vs-the-true-size-of-each-country/
- **[S]** Equal Earth (Šavrič, Patterson, Jenny 2018) is an equal-area world projection. In September 2026 a UN resolution encouraged wider use of equal-area projections such as Equal Earth.
  - https://en.wikipedia.org/wiki/Equal_Earth_projection
  - https://www.npr.org/2026/09/04/nx-s1-5958611/africa-world-map-un-vote
- **[S] Projection Wizard** applies Snyder's guideline, choosing by extent and distortion property:
  - World: world projections in normal aspect.
  - Hemisphere: azimuthal, oblique aspect.
  - Continent or smaller, square extent: Lambert azimuthal equal-area or stereographic.
  - East–west extent: conic at mid-latitudes, cylindrical near the equator, azimuthal near the poles.
  - North–south extent: transverse cylindrical or azimuthal.
  - Examples: USA in Albers with tuned standard parallels; Argentina in LAEA centred on the country.
  - https://projectionwizard.org/
  - https://www.researchgate.net/publication/303311220_Projection_Wizard_-_An_Online_Map_Projection_Selection_Tool
- **[H] Code defaults** (d3-geo or proj4 at build time):

  | Shot | Projection |
  |---|---|
  | World | `geoEqualEarth` |
  | Globe opener | `geoOrthographic` |
  | Europe, USA, China | `geoConicEqualArea`, parallels at 1/6 and 5/6 of the latitude span |
  | Compact region or battle | `geoAzimuthalEqualArea`, rotated to the centroid |
  | City or battlefield under ~200 km | Any conformal choice is fine (`geoTransverseMercator` centred) |

  Distortion is negligible at city scale, so Mercator itself is acceptable there. The ban is on Mercator at continent or world scale.
- **[H] During a zoom from world to region**, either cut, or interpolate projection parameters (rotate and scale) within one family. Never jump projection families mid-move.

### 2.6 Insets and locator maps

- **[S]** A locator or overview map is smaller-scale and shows where the main map sits. Use one when the area is unfamiliar to the audience. A detail inset is larger-scale, for crowded or distant areas.
- **[S]** Keep locators minimal: the outline plus the footprint box, few or no labels.
- **[S]** Use a recognisable "closed form" (country, world) so less context is needed.
- **[S]** Don't use insets to fill empty space.
- **[S]** Use a distinct neat line.
- Sources:
  - https://www.esri.com/arcgis-blog/products/product/mapping/cartographic-design-inset-maps
  - https://www.timeandspatial.com/study/map-design/insets-locator-maps-and-annotations
  - https://en.wikipedia.org/wiki/Locator_map
- **[H] In video:**
  - A locator is often better as a **time** inset: a 1–1.5 s globe or continent establishing shot before the push-in.
  - If kept on screen, place it in a corner inside the title-safe area, about 12–16% of frame width.
  - It needs no labels, only a footprint rectangle in the accent colour.

### 2.7 Scale bars and north arrows

- **[S]** Not every map needs them, and some should not have them, such as orthographic world views.
  - On conic projections, north is true only on the central meridian, so a north arrow on a US Albers map is a common mistake. Show the graticule instead.
  - Large-scale maps that are not north-up must carry an orientation indicator.
  - https://www.esri.com/arcgis-blog/products/product/mapping/does-every-map-need-a-north-arrow-and-scale-bar
  - https://eeg260.academic.wlu.edu/?p=111
  - https://open.maricopa.edu/gist/chapter/4-2-map-design-and-map-elements/
- **[S]** Fancy scale bars and north arrows that clash with the map are a top mapping mistake. https://gcdi.commons.gc.cuny.edu/2021/05/12/top-mapping-mistakes/
- **[H] Video rule:**
  - North arrow: only when the view is rotated off north (bearing ≠ 0) or on battlefield-scale maps.
  - Scale bar: only below about 1,000 km of visible span on an equal-area or conformal regional projection.
  - Never on world or globe shots, and never on Mercator at small scale, where scale varies with latitude.
  - Prefer the narration ("300 km of open steppe") plus a measured line to a scale bar.

### 2.8 Historical accuracy

- **[S]** Practice at Maps of History (secondary):
  - Modern shapes are used as stated approximations, and polygons are split where a modern shape would mislead (e.g. East Prussia).
  - Reference datasets (CShapes 2.1, historical-basemaps, Pleiades) are used for verification only, because they contain errors.
  - Borrowed borders must pass "anchor tests": named places that must fall inside or outside them.
  - https://mapsofhistory.com/methodology/
- **[S]** Projecting modern borders and claims into the past is a documented criticism, as with the Historical Atlas of China. Early states are often drawn with overly precise outer borders. https://en.wikipedia.org/wiki/The_Historical_Atlas_of_China
- **[S]** Ancient and medieval maps often named regions without drawn borders, so a crisp line is itself an anachronism. http://www.myoldmaps.com/maps-from-antiquity-6200-bc/introduction---ancient-maps.html
- **[H] House rules:**
  - Every map scene declares `as_of: YYYY-MM-DD`.
  - Borders, capitals and names come from that date, using period names (Danzig in 1939, Constantinople in 1453, Persia before 1935). Add the modern name in smaller type on first mention if the audience needs it.
  - Pre-modern frontiers are drawn as soft gradients or dashed, never hard lines.
  - Coastlines and rivers stay modern unless the change is story-relevant (e.g. the Zuiderzee, the Aral Sea, Nile delta silting). If so, say so.

---

## 3. Offline data sources and licences

| Source | What | Licence | Notes |
|---|---|---|---|
| **Natural Earth** | World vector at 1:10m, 50m and 110m; raster relief | **Public domain**. "No permission is needed... Crediting the authors is unnecessary." [S] | https://www.naturalearthdata.com/about/terms-of-use/ . Some admin-1 columns derive from GADM; drop them if worried. [S] https://datahub.io/core/geo-ne-admin1 . Borders are modern and de facto, so they are not historical. |
| **Natural Earth III / shadedrelief.com** | Raster relief and textures | Public domain [S] | http://www.shadedrelief.com/natural3/pages/use.html |
| **OpenStreetMap extracts** (Geofabrik, osmium) | Detailed vectors at city scale | **ODbL**. A video is a "Produced Work": attribution only, no share-alike on the video. [S] | Credit "© OpenStreetMap contributors" in a map corner when OSM is a major visual, plus the credits or description with the URL `openstreetmap.org/copyright`. It must be on screen long enough to read, but not during pans or zooms. [S] https://osmfoundation.org/wiki/Licence/Attribution_Guidelines ; https://wiki.openstreetmap.org/wiki/Open_Data_License/Legal_Structure |
| **CShapes 2.0** (ETH/ICR) | Country borders and capitals, 1886–2019, dated polygons | **CC BY-NC-SA 4.0**: **no commercial use** [S] | https://github.com/ldproxy/demo/blob/main/doc/cshapes.md ; https://www.loc.gov/item/2023592015 . Fine for research and verification. **Do not ship its geometry in monetised videos without permission.** Check the licence file in the download. |
| **Newberry Atlas of Historical County Boundaries** | US county and state boundaries, 1629–2000, dated polygons | Reuse "for any lawful purpose, commercial or non-commercial" without fees. Old CC BY-NC-SA files inside zips "can be ignored." [S] | https://publications.newberry.org/ahcb/downloads/united_states.html . Generalised versions at 0.01°, 0.001° and 0.0001° are available. Filter by START_DATE/END_DATE. |
| **aourednik/historical-basemaps** | World snapshots, ~2000 BC to 2010, GeoJSON | Repo is **GPL-3.0**. Whether it applies to the data is unclear (issue #74, June 2026). [S] | https://github.com/aourednik/historical-basemaps . Geometry is coarse. Use for drafts and verification, and run anchor tests. |
| **GeaCron** | Year-by-year world atlas since 3000 BC | **Proprietary**. Databases are offered for sale; there is no polygon export. [S] | http://geacron.com/offer/ ; https://github.com/aourednik/historical-basemaps . Treat as all rights reserved: visual reference only, never trace it. |
| **Euratlas** | Europe and Middle East, one shapefile per century (1–2000 AD), provinces, fuzzy borders | **Commercial**. About €100–160 for a simple licence and 4× for an extended licence. [S] | https://www.euratlas.net/shop/maps_gis/gis_1500.html . Buy the extended licence for broadcast or YouTube use. Includes `fuzzy_borders` polygons, which are useful for pre-modern frontiers. |
| **SRTM** (NASA/NGA via USGS) | DEM, 1″ (~30 m) global between 60°N and 56°S | **Public domain**. Citation is recommended. [S] | https://www.usgs.gov/centers/eros/science/usgs-eros-archive-digital-elevation-shuttle-radar-topography-mission-srtm ; https://www.earthdata.nasa.gov/data/catalog/lpcloud-srtmgl1-003 |
| **OpenHistoricalMap** | Crowd-sourced dated features | "Various" [S] | https://en.wikipedia.org/wiki/OpenHistoricalMap . Check per layer. |

### 3.1 SRTM to hillshade or stylised relief, offline

- **[S]** `gdaldem hillshade` options:
  - `-multidirectional`: light from 225°, 270°, 315° and 360°; GDAL 2.2+.
  - `-combined`: slope plus oblique; GDAL 1.10+.
  - `-igor`.
  - `-compute_edges`: avoids black borders.
  - `-alg Horn` is preferred for relief.
  - For geographic DEMs, use `-s 111120`.
  - https://gdal.org/en/stable/programs/gdaldem.html
  - https://medium.com/@robsimmon/a-gentle-introduction-to-gdal-part-5-shaded-relief-ec29601db654
  - https://www.bathyl.com/en/blog/multidirectional-hillshade-for-relief-maps
- **[S]** Light from the upper left (north-west). Light from the lower right causes relief inversion. https://www.shadedrelief.com/shaded_relief_archive/SRA_English.pdf
- **[S]** Texture shading (Leland Brown) uses a fractional-Laplacian filter on the DEM and can be blended under hillshade. A public-domain Python implementation is `texshade-py`.
  - https://www.shadedrelief.com/texture_shading/
  - https://github.com/fasiha/texshade-py
- **[S]** Blend the hillshade, slope-shade and colour relief with multiply, using `gdal_calc.py` for gamma and overlay.
  - https://github.com/clhenrick/gdal_hillshade_tutorial
  - https://courses.spatialthoughts.com/gdal-tools.html
- **[H] Pipeline for code-drawn video** (build time only):
  1. Merge the tiles: `gdalbuildvrt`.
  2. Warp to the **shot's projection** with `gdalwarp -t_srs "<proj4 from the scene>"`, at about 1.5× the output pixel size. This avoids "sandpaper."
  3. Smooth lightly: Gaussian σ ≈ 1–2 px at output resolution, or mix with the original (Patterson's "resolution bumping").
  4. Shade: `gdaldem hillshade -multidirectional -alg Horn -compute_edges -z 1.5–3` (raise `-z` for flat regions).
  5. Optionally add texshade at α ≈ 0.3–0.5.
  6. Tone curve: lift the shadows so the darkest value is ≥ about 35% grey, and compress to a mid-grey range. The relief must stay a background layer.
  7. Export a greyscale PNG and embed it as an SVG `<image>`, multiplied over the land fill and clipped to land with `clipPath`.
- **[H] Stylised alternatives** that stay fully vector:
  - quantise the hillshade into 3–4 bands, then polygonise with `gdal_polygonize`, giving posterised relief;
  - draw contour lines with `gdal_contour` for a period look;
  - generate hachures along the gradient direction for 19th- and early-20th-century styles.

---

## 4. The "stock map" trap

What generic or AI explainer maps look like, and the fix for each.

| Trap | Why it's bad | Fix |
|---|---|---|
| Default Google/web blue water (#AADAFF-ish), Web Mercator base | Reads as a screenshot of a phone app, and inflates high latitudes [S, §2.5] | Custom low-chroma water. Choose the projection by extent (§2.5). [H] |
| Every country a random saturated colour (political "rainbow") | No hierarchy. Hue implies categories that do not exist. Colour-blind failure. [S] Field; NKI | One neutral fill for all non-subject land; the accent only on the subject. [H] |
| Mercator world | Greenland looks as big as Africa, which is about 14× larger [S] | Equal Earth for the world; equal-area conic or azimuthal for regions [S] |
| Drop shadows, bevels, glossy 3D pins, lens flares | Clip-art look. Shadows fight figure-ground and blur edges. [H] CUNY lists "unnecessary mapping elements" [S] | Flat fills and crisp strokes. Lift the subject with value and saturation, not effects. If depth is needed, use a single inner glow or a 1–2 px darker outline. [H] |
| Unreadable labels: tiny, over-busy relief, no halo, 40 labels at once, centred on points | Fails Imhof legibility and association [S] | Sizes in §6, at most 7 labels per beat, halos, top-right placement [S/H] |
| Modern borders on a historical story | Anachronism [S] | Data and names as of the date (§2.8) |
| Satellite imagery under graphics | Busy texture fights the labels; lower-right sun causes relief inversion [S] Patterson | Light, generalised hillshade or flat fills [S] |
| Over-detailed coastlines (10m data on a world shot) | Shimmer and aliasing when animated; "sandpaper" look [S] | Pick the level of detail by scale and simplify with Visvalingam [S] |
| North arrow and scale bar on a world or conic shot | Wrong, because scale and north vary [S] Esri | Omit them (§2.7) |
| Neighbours deleted, a floating country | Loses context. Wikipedia map conventions: "do not wipe neighbouring countries out of your map" [S] https://en.wikipedia.org/wiki/Wikipedia:WikiProject_Maps/Conventions | Keep neighbours muted |
| Arrows that are straight, uniform-width, cartoon-headed | Read as UI, not as manoeuvre | Curved paths, tapered width, faction colour, head at about 2.5× the shaft width [H] |

---

## 5. Animation

### 5.1 Cognition limits (why one thing at a time)

- **[S]** Harrower (2007), "The Cognitive Limits of Animated Maps", *Cartographica* 42(4). The bottleneck is what the viewer can see and process, not the technology.
  - Switching between information sources raises cognitive load.
  - Looping and replay help, but a video viewer cannot pause by design, so the beat has to be paced for one viewing.
  - https://www.researchgate.net/publication/220144122_The_Cognitive_Limits_of_Animated_Maps
- **[S]** Change blindness in animated choropleths (Fish, Goldsberry, Battersby). Readers miss changes, overrate their own detection, and tweening affects how legible a change is. https://www.researchgate.net/publication/233615293_Change_Blindness_in_Animated_Choropleth_Maps_An_Empirical_Study
- **[H] Consequences:**
  - One region changes per beat.
  - Flag the change before or while it happens with a pulse, an outline flash or a narration cue.
  - Never change data during a camera move.
  - Hold after the change.

### 5.2 Route drawing

- **[H] Speed** (no documented standard was found):
  - Choose the duration from narration, not from distance.
  - A route reveal should take the length of the phrase that describes it, typically 1.0–3.0 s for one leg.
  - Ease: ease-in-out cubic on path length. For marches, use near-linear with a 6-frame ease at each end so it feels like steady travel.
  - Very long routes (over 40% of the frame) get the camera to follow or a pre-framed wide shot. Do not make the line outrun the frame.
- **[H] Technique:**
  - `stroke-dasharray` / `stroke-dashoffset` on a smoothed path; compute length with `getTotalLength` or with geometry at build time.
  - The arrowhead rides the path tip at the tangent angle.
  - Add a faint "trail" (full path at 15–20% opacity) only when the destination should be predicted.
  - Great-circle routes over long distances use `d3.geoInterpolate`, which stays correct in any projection.
- **[H] Line styles:**
  - Planned or alternative routes are dashed.
  - Retreats are dashed in faction colour, or drawn with hollow heads.
  - Supply lines are thin and dotted.

### 5.3 Arrows and army markers

- **[S]** NATO APP-6 colours:
  - friendly: blue, rectangle frame;
  - hostile: red, diamond frame;
  - neutral: green, square frame;
  - unknown: yellow, quatrefoil frame.

  In single-colour versions, enemy units get a double border or an "EN" mark.
  - https://en.wikipedia.org/wiki/NATO_Joint_Military_Symbology
  - https://en-academic.com/dic.nsf/enwiki/668357
- **[H] For history docs:**
  - Use faction colours rather than strict blue and red, unless the story is modern NATO.
  - Use the rectangle unit box with a simple icon (crossed lines for infantry, ellipse for armour, dot for artillery), echoing APP-6. Keep it legible at a minimum of 28 px tall.
  - Unit size marks (XX, XXX) only if the narration uses them.
- **[H] Manoeuvre arrows:**
  - curved, wide-tailed and tapering to the head;
  - width encodes force size, in at most 3 steps;
  - main effort solid, supporting effort lighter;
  - arrows grow from the tail toward the head in sync with the verb in narration ("pushed", "encircled").
- **[H] Markers move along the route** at the same speed as the line tip. A unit never teleports; a cut is fine.

### 5.4 Border change over time

- **[S]** *Why We Fight* used ink spreading from the aggressor, a fill that grows across territory. https://thehorseshead.blog/2025/06/17/759-why-we-fight-1942-1945/
- **[H] Techniques, in order of preference:**
  1. **Wipe or spread fill.** Clip the new owner's colour with an animated mask expanding from the conquering side. This is a radial or directional mask, not a vertex morph. It is robust and reads as conquest.
  2. **Cross-fade between dated snapshots** with a 0.5–1 s dissolve plus a pulsing outline on the changed polygon. This is honest when the geometry is uncertain.
  3. **True polygon morph.** Pre-compute vertex correspondence at build time, e.g. with `flubber`, which is pure JS and offline. Use it only when topology is the same (one polygon becomes one polygon). It looks fluid but implies a smooth process that rarely happened.
- **[H]** Put the date counter on screen (year label, tabular figures) during any timeline sequence. Advance it in sync with the state changes. Use at least 0.5 s per year step, or 1.5 s per step if a change happens on that step.

### 5.5 Timing a map beat to narration

- **[S]** Subtitle research gives reading-time floors (secondary summaries of the BBC and Netflix guides):
  - BBC: about 160–180 wpm, roughly 0.3 s per word.
  - Netflix: minimum event 5/6 s (20 frames at 24 fps), maximum 7 s.
  - https://subtitlegenerator.app/guides/subtitle-guidelines
  - https://www.closedcaptioncreator.com/blog/articles/subtitle-reading-speed.html
- **[S]** One broadcast practice for legal supers: 3 s for the first line plus 1 s per additional line. https://creativecow.net/forums/thread/legals-on-a-spot-standardsae/
- **[H] Map beat template**, aligned to the VO word timestamps:
  1. **Establish:** a camera move or cut lands 6–12 frames *before* the place name is spoken.
  2. **Name:** the label animates in on the spoken name, with fade and rise lasting 8–12 frames.
  3. **Act:** the route, fill or arrow starts on the action verb and finishes before the end of the clause.
  4. **Hold:** at least 1.0 s still after the action before the next camera move.
- **[H] Minimum label time on screen:** max(1.2 s, 0.3 s × words + 0.5 s). Single-word place names need at least 1.2 s. Names that are not spoken need at least 2 s, because the viewer must find them first.

### 5.6 How many labels at once

- **[S]** Thematic maps carry fewer labels than reference maps. Avoid clusters of heavy labelling next to empty areas. https://www.axismaps.com/guide/labeling
- **[S]** Video text guidance suggests at most about 3 lines and about 30 characters per line on screen. https://legibility.info/rules-for-text-in-videos
- **[H] Per frame:**
  - At most 7 labels total.
  - At most 3 *new* labels per second.
  - Exactly 1 label in the accent style, for the current subject.
  - Labels that the narration is not about are demoted to grey at 60–70% opacity, or removed.

---

## 6. Measurable checks for a lint (1920×1080 reference; scale linearly for other sizes)

| # | Check | Threshold | Basis |
|---|---|---|---|
| 1 | Minimum label cap height | ≥ 20 px (≈ 28 px font size for most sans). Secondary labels ≥ 24 px font, primary ≥ 36 px, area or country labels ≥ 40 px | [S] 28 px minimum for 1080p 10-ft UI https://gameaccessibilityguidelines.com/use-an-easily-readable-default-font-size/ ; [S] 22 scan lines HD minimum for legals (forum) https://creativecow.net/forums/thread/legals-on-a-spot-standardsae/ ; [S] 40–60 px for phone-viewed video https://legibility.info/rules-for-text-in-videos ; exact numbers [H] |
| 2 | Hierarchy step between label ranks | Font size ratio ≥ 1.25 between adjacent ranks | [S] "at least two point sizes" https://www.axismaps.com/guide/labeling ; ratio [H] |
| 3 | Labels on screen | ≤ 7 total; ≤ 3 appearing within any 1 s window; exactly 1 accent label | [H] (§5.6) |
| 4 | Label dwell | Each label visible ≥ max(1.2 s, 0.3 s × words + 0.5 s) | [S] subtitle 0.3 s per word, Netflix 5/6 s minimum; formula [H] |
| 5 | Label contrast against the local background (sampled behind the glyph bbox in the rendered frame) | WCAG contrast ≥ 4.5:1, or ≥ 3:1 for labels with cap height ≥ 30 px | [S] WCAG 2.1 SC 1.4.3 https://www.w3.org/TR/WCAG21/#contrast-minimum ; applied to maps [H] |
| 6 | Label collisions | 0 bbox overlaps between labels; 0 overlaps of labels with point markers; label-to-feature gap 4–12 px | [S] Imhof: no overlap, clear association; px [H] |
| 7 | Upside-down text | 0 labels with rotation outside −90°…+90° | [S] https://www.axismaps.com/guide/labeling |
| 8 | Water label style | All hydro labels italic and in the water-label colour | [S] Axis Maps / UNBC |
| 9 | Land/water value contrast | ΔL\* (CIELAB) ≥ 8 between land and water base fills, measured on rendered pixels so relief is included | [S] value contrast is essential for figure-ground (GIS&T BoK); number [H] |
| 10 | Hue count | ≤ 5 distinct hues on screen (cluster in OKLCH, hue bins of 30°, ignoring chroma < 0.03); ≤ 4 categorical data colours | [S] ≤ 4 for colour-blind safe qualitative (NKI); 5 [H] |
| 11 | Base chroma | Non-subject land and water OKLCH chroma ≤ 0.05; accent chroma ≥ 0.12 | [H] |
| 12 | Projection sanity | Fail if Mercator or Web Mercator and the visible latitude span > 15° or the frame touches \|lat\| > 60° | [S] 1/cos²φ area inflation; thresholds [H] |
| 13 | Level of detail | Median rendered coastline segment length ≥ 1.5 px; no polygons < 4 px² unless tagged `keep` | [S] details too small to display (mapshaper); px [H] |
| 14 | As-of date | Every map scene declares `as_of`; every border layer's validity range includes it; place names are checked against a per-period gazetteer | [S] practice (§2.8); enforcement [H] |
| 15 | Anchor tests | For each borrowed historical polygon, listed anchor points fall inside or outside as expected | [S] https://mapsofhistory.com/methodology/ |
| 16 | North arrow / scale bar | North arrow only if bearing ≠ 0 or span < 50 km; scale bar only if span < 1,000 km and projection ≠ Mercator | [S] Esri / W&L; thresholds [H] |
| 17 | Effects ban | No `feDropShadow` or `feGaussianBlur` shadows on land, pins or labels; no gradients on political fills | [H] (§4) |
| 18 | One-change rule | During camera motion (any frame-to-frame change in transform > 0.5 px), no data-layer fill or geometry changes | [S] change blindness; rule [H] |
| 19 | Post-change hold | ≥ 1.0 s without camera motion after a fill or border change | [H] |
| 20 | Route speed | Line tip speed ≤ 0.6 frame-widths per second, unless the camera follows | [H] |
| 21 | Attribution | If any OSM-derived layer is used, a corner credit is visible ≥ 3 s when the OSM layer first appears (not mid-move) and also appears in the credits or description with `openstreetmap.org/copyright`. Fail on any CShapes or GeaCron geometry in a commercial build. | [S] OSMF guidelines; CShapes NC licence |
| 22 | Safe area | All labels and locators inside the title-safe area (90% of frame) | [H], broadcast convention |
| 23 | Relief tone | Hillshade darkest value ≥ 35% grey; mean luminance of relief under labels is within ±15% of the land fill | [S] Patterson "light enough not to interfere"; numbers [H] |
| 24 | Font families | ≤ 2 families (one serif and one sans); water labels in italic of the same family | [S] Axis Maps |

---

## 7. Source list

**Practice**
- https://www.storybench.org/vox-atlas-producer-sam-ellis-on-his-map-animations/
- https://www.storybench.org/how-vox-explained-chinas-belt-and-road-initiative/
- https://medium.com/google-earth/how-vox-video-uses-earth-studio-for-dynamic-visual-storytelling-703fc871766e
- https://www.premiumbeat.com/blog/making-maps-for-johnny-harris/
- https://aescripts.com/learn/post/create-a-johnny-harris-style-animated-map-montage
- https://asterman.org/works/creating-videos-for-the-kings-and-generals-youtube-channel
- https://earth.google.com/studio/docs/the-basics/interface/
- https://artsatmichigan.umich.edu/ink/2019/09/27/simple-bright-beautiful-the-work-of-kurzgesagt/
- https://en.wikipedia.org/wiki/Why_We_Fight
- https://unwritten-record.blogs.archives.gov/2020/09/01/why-we-fight-prelude-to-war-americas-crash-history-lesson/
- https://www.smithsonianmag.com/arts-culture/the-secret-to-national-geographics-maps-is-an-80-year-old-font-22205390/
- https://adht.parsons.edu/historyofdesign/objectives/wpa-posters/

**Design**
- https://www.axismaps.com/guide/labeling
- https://gis.unbc.ca/wp-content/uploads/2021/02/lettering2021.pdf
- https://courses.ems.psu.edu/geog486/node/557
- https://cartographicperspectives.org/index.php/journal/article/download/cp60-kern-brewer/pdf
- https://gistbok-ltb.ucgis.org/current/concept/CV-03-007
- https://www.esri.com/arcgis-blog/products/arcgis-pro/mapping/primary-design-principles-for-cartography
- https://projectionwizard.org/
- https://en.wikipedia.org/wiki/Equal_Earth_projection
- https://www.esri.com/arcgis-blog/products/product/mapping/cartographic-design-inset-maps
- https://www.esri.com/arcgis-blog/products/product/mapping/does-every-map-need-a-north-arrow-and-scale-bar
- https://medium.com/nightingale/so-you-want-to-make-a-map-58c7f55f6b20
- https://www.personal.psu.edu/cab38/ColorBrewer/ColorBrewer_learnMore.html

**Data**
- https://www.naturalearthdata.com/about/terms-of-use/
- https://osmfoundation.org/wiki/Licence/Attribution_Guidelines
- https://github.com/ldproxy/demo/blob/main/doc/cshapes.md
- https://publications.newberry.org/ahcb/downloads/united_states.html
- https://github.com/aourednik/historical-basemaps
- http://geacron.com/offer/
- https://www.euratlas.net/shop/maps_gis/gis_1500.html
- https://www.usgs.gov/centers/eros/science/usgs-eros-archive-digital-elevation-shuttle-radar-topography-mission-srtm
- https://gdal.org/en/stable/programs/gdaldem.html
- https://www.shadedrelief.com/texture_shading/
- https://github.com/mbloch/mapshaper/wiki/Simplification-Tips

**Animation and perception**
- https://www.researchgate.net/publication/220144122_The_Cognitive_Limits_of_Animated_Maps
- https://www.researchgate.net/publication/233615293_Change_Blindness_in_Animated_Choropleth_Maps_An_Empirical_Study
- https://en.wikipedia.org/wiki/NATO_Joint_Military_Symbology
- https://subtitlegenerator.app/guides/subtitle-guidelines
- https://legibility.info/rules-for-text-in-videos
- https://gameaccessibilityguidelines.com/use-an-easily-readable-default-font-size/

## 8. Gaps and caveats

- There is no first-party making-of for RealLifeLore, Kings and Generals, PolyMatter or Kurzgesagt maps. Those style notes are observational [H].
- BBC subtitle figures come from secondary summaries; the BBC page was not reachable during research.
- The CShapes licence is from redistributors and the Library of Congress record. Confirm it against the licence file in the ETH download.
- Whether the historical-basemaps GPL covers the data is unresolved upstream (issue #74).
- The Euratlas licence text was not read; buy the extended licence for public video.
- No documented standard exists for route-draw speed or labels per frame. The §5–6 numbers are starting heuristics; calibrate them against reference frames before locking the lint.
