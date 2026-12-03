# Retro Cel Style Bible

The visual rules of the style. Read this once per session before writing prompts.

## 1. What the style is

The world it shows is **1980s Japan at its most optimistic**: the bubble-era city of glass towers, coastal highways, sports coupes, Walkmans and endless summer evenings, as painted on **city-pop record sleeves** and drawn in **late-80s / early-90s TV-anime cels and manga**. It is nostalgic and quiet, not technological spectacle.

It is NOT:
- 1950s atompunk (chrome rockets, ray guns, googie diners)
- 3D synthwave renders (neon wireframe grid floors, chrome text, Greek statues, Windows-95 vaporwave collage)
- modern glossy anime (hyper-detailed lens-flare skies, huge sparkling eyes, moe faces, heavy bloom on everything)
- photorealism with a pink filter

## 2. Rendering (how it is drawn)

- **Line**: thin, even-weight ink outlines in dark teal / navy (never pure black), on every form, near and far, down to the smallest background shapes. Interior detail lines are sparse and confident: a few lines for folds, hair strands, window mullions. Line weight barely varies.
- **Fill**: flat cel color. Each surface has at most 3 values: base, ONE hard-edged shadow shape, and (when sunlit) ONE flat warm light shape. Shadows have crisp graphic edges, often long diagonal bands across faces, walls and clothing.
- **Gradients**: only in sky and water (smooth vertical sky gradient; water as horizontal streak strokes). Not on bodies, buildings or cars.
- **Simplified shapes, dense fine detail**: this is an 80s anime *background plate*, not a flat vector poster. Foliage = clustered silhouette shapes carrying many small leaf-tip marks; palm fronds = crisp feathered silhouettes; buildings = clean boxes carrying hundreds of tiny, unevenly lit window dashes and specks (never big uniform cells); thin wires, railings, poles and distant micro-buildings everywhere; water = horizontal dashes/streaks and, when the sun is visible, a vertical reflection column broken into slices; clouds = long thin horizontal streaks, flat peach masses with soft, rounded, irregular edges and a few loose round dabs drifting beside them (never a ring of square or jigsaw-shaped bits), or cumulus with teal shading and peach undersides (never a regular zig-zag or stair-step outline).
- **Faces**: invented (generated) people have very few lines: almond eyes, one-line nose, two-line mouth, one hard shadow shape. A restyled photo keeps its own faces: the same features, every wrinkle as a fine ink line, freckles and stubble as dots, over flat hard-edged tone shapes (see `people.md`). Never airbrushed skin.
- **Texture**: a fine, uniform film/paper grain over the WHOLE image, like an offset or risograph print of a 1986 LP sleeve. Matte, but not hazy: the light still glows. Neon variant adds faint horizontal scanlines and light halation (90s anime screencap / VHS).

## 3. Color (measured, see `scripts/palette_check.py`)

The palette is **restricted (3-5 hue families) and faded, but the light is luminous**:
- Darkest values: Dusk Coast / Pastel Noon around luminance 50-95 (deep teal, e.g. `#2A4844`, `#3C4A46`); Sunset Pop silhouettes 20-50 (`#20231D`); Neon Night 0-45 (deep indigo-navy `#141C28`/`#243039`, small near-black areas allowed). Never large pure-black fields.
- Brightest values sit around luminance 180-220 and must actually be reached: sunlit planes, lit windows and the sun glow clean peach-cream (`#F4BFA2`, `#F6E2CF`). An image whose brightest peach stays below ~175 reads muddy and sepia, the most common failure. Never pure white.
- Mean saturation ≈ 0.3 (muted). Nothing is fully saturated except tiny accents (a sun, a taillight, a neon sign).
- Color temperature split: **cool slate-teal for sky and every shadow, warm peach-salmon for every sunlit surface**. This two-temperature split is the single most recognizable feature.

## 4. Variants

| Variant | Palette (approx.) | Light |
|---|---|---|
| **Dusk Coast** (default) | sky `#5E7F8F`→`#628092`, shadow teal `#3C4A46`/`#466A71`, peach light `#D9A58F`, salmon sun `#F2A285`, cream `#F1DDCB` | sun low (disc on the horizon), just set (glowing band, no disc) or off-frame (raking light); buildings and roads catch flat peach light; lit windows |
| **Pastel Noon** | clear sky `#598695`→paler at horizon, teal shadow `#355958`, sunlit cream `#E9D6C1`, sand/peach `#D6AF9A` | high afternoon sun, crisp long palm/railing shadows on pavement; no sunset |
| **Sunset Pop** | periwinkle sky `#597BA1`, coral band `#E58186`, pink `#EFB0A9`, near-black teal silhouettes `#20231D` | big sunset, strong pink-coral sky, palms in silhouette, sun disc sometimes sliced by horizontal stripes |
| **Neon Night** | indigo-navy `#243039`/`#334656`, mauve-magenta neon `#C198B5`/`#E0609A`, cyan accent `#6FC3D0`, sodium-orange window light | night city, neon signs, wet reflective asphalt, glowing tail-lights, halation, faint scanlines |

## 5. Motifs (use only those that fit the subject)

- Scenery: seaside city skylines, curving coastal highways, palm trees, bougainvillea, resort villas with pools, glass high-rises with lit window grids, harbor bridges, railings and promenades, telephone poles and wires, low sun disc with a broken reflection column on water, streak clouds, shooting star.
- Objects / era props: classic 80s coupes (boxy wedge shapes, pop-up headlights, chrome trim), wired earphones / Walkman / cassette, chunky over-ear headphones, aviator or round sunglasses, payphones, vending machines, CRT screens.
- Fashion: oversized button shirts with rolled sleeves, denim jackets, high-waisted jeans, off-shoulder tops, blazers with shoulder pads, loafers and white sneakers.
- People: adults with realistic proportions; windblown shoulder-length or bob hair drawn as flowing clumps with fine strand lines; almond eyes of natural size; nose as one line plus a shadow; lips a soft coral; calm, introspective expressions, often looking away or eyes closed; hard light bands crossing the face.

## 6. Composition

- Scenes: cinematic wide (16:9 or 3:2). Horizon in the lower third or middle, large calm sky. Strong diagonals (roads, railings, shorelines) leading into depth. Foreground framing (palm fronds at a top corner, bushes, railing) gives depth.
- Portraits: 3:4, bust or half-body, subject off-center, a lot of flat sky or sea behind, wind in the hair.
- Population: sparse. One or two figures, a single car. Quiet empty streets.

## 7. Mood

Nostalgic, introspective, warm-but-melancholic summer evening. "Anemoia" — longing for a time you never lived. Stillness: no action poses, no drama.

## 8. Common failure modes to guard against

| Failure | Looks like | Fix in prompt |
|---|---|---|
| Too clean / digital | vector-flat, no grain, crisp pure colors | demand fine print grain + faded matte paper |
| Too painterly | brush texture, soft blended shadows, watercolor blooms | "flat cel fills, hard-edged shadow shapes, no brush texture" |
| Too modern-anime | large shiny eyes, glossy hair highlights, bloom | "late-80s cel anime realism, natural eye size, matte hair" |
| Palette creep | saturated greens, pure blue sky, black shadows, white highlights | restate the palette, "no black, no white, everything shifted into teal or peach" |
| Synthwave cliché | grid floor, chrome, magenta overload | "no outrun grid, no chrome text, no vaporwave statues" |
| Identity drift (restyle) | person becomes a generic young anime face, lighter skin, missing wrinkles or freckles | draw the photo's own face: age number, every wrinkle as a fine ink line, freckles and stubble as dots, skin at the photo's lightness |
| Gibberish text | fake signage | "no legible text" or keep signs as abstract color blocks |
| Muddy light | grey-brown midtones, peach never glows (brightest < ~175) | use the variant value line: luminous peach-cream against clear teal |
| Filtered photo (restyle) | photographic skin gradients and texture under a color grade | "ink lines over 2–4 flat hard-edged tone shapes, no gradient, not a filtered photo" |
| Formula sameness | every image has the horizon sun disc + corner palm | vary sun treatment (disc / afterglow / raking light) and framing |
| Relit restyle | overcast snow turned orange, noon turned sunset, dry street turned wet | keep the source's time, weather and surface |
