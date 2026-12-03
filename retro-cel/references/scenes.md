# Scenes and surfaces

Read the sections that match the image: in restyle, every section that applies to the photo; in generate, the ones that match the brief. Paste only the matching guidance into the prompt.

## Dark areas

A region that is near-black in the photo (a silhouetted foreground, an unlit street, a dark room) is drawn the way an anime background painter draws a shadowed foreground: two or three dark teal values (about `#20231D`, `#2F4A4E`, `#45626A`; Neon Night: indigo-navy steps) that keep each object in it separate, thin lighter-teal lines between them, a faint sky-colored sheen on upward-facing surfaces, a cream rim where it meets the light and a warm pool under each lamp. The darkest value fills only the deepest pockets. The shadow-lifted copy from SKILL.md step 2 shows what a dark area holds (a hillside under scattered lights, a deck, a street, folds). In the prompt, name what the dark area is as concrete objects with their light. Where even the lifted copy is pure black, the lamps, people and edges you can see tell you what it is. Lamps standing in rows that converge toward a vanishing point line the two edges of a surface running into depth (a road, bridge deck, quay, promenade or path): that surface fills the dark between and below them, down to the bottom edge of the frame, with its joint lines converging on the same point. It is not more buildings. Drawing that surface and what holds the lamps (its paving or deck in perspective toward the lamps, the parapet, railing or wall the lamps stand on, a sheen, a pool under each lamp) is reading the photo, not inventing it, and a correction never removes it; it stays in the frame's two darkest values (about `#20231D` to `#2F4A4E`; Neon Night indigo steps), its joint lines thin and only slightly lighter, the lamp pools its only lit shapes, each one or two flat hard-edged cel steps (never an airbrushed gradient ellipse); a foreground that comes out as light as the sky or the lit buildings has been relit and loses to the darker version, but a drawn surface only one or two steps lighter than the dark silhouettes still beats an empty slab; all of this applies only where the photo itself is near-black (luminance under about 40); a road, plaza or wall the photo shows lit by lamps (mid-tone asphalt with a warm sheen) keeps the photo's own lightness in the lamps' hue family as one or two flat stepped tones, and a correction never pushes it into the darkest values; without it, posts and pedestals get stretched down to the ground. Never pair it with "do not add paving or details" or "only within the existing contours". A "flat dark" correction names the same surface again, never "separate the dark into planes". Example: "the promenade in the foreground: paving with joint lines receding between two low walls lined with the small lamps, a faint sky-colored sheen on the wall tops, a warm pool under each lamp, the paving running down to the bottom edge of the frame". Never write "implied", "remains dark", "keep the dark foreground", "no foreground detail", "silhouette continuing to the bottom edge" or any other phrase that leaves the dark area unnamed: the model then paints one slab. Name the surface in the first prompt, not only in a correction, with its cues: joint lines converging between the lamp rows toward their vanishing point and the parapet, kerb or wall each lamp row stands on. A name alone ("the terrace") still gets one slab.

## Surfaces

The model traces any patterned surface it can see and draws any noun it is given, so never write a patterned surface as a bare noun:
- paving, cobbles, bricks or tiles underfoot → "one flat plane with 4–6 long perspective joint lines, no individual bricks or tiles"; write it this way in the Keep line and Subject notes too, never as a bare "tiled walkway" or "the paving joints", which the model traces one by one
- brick or block wall → "flat wall with 3–4 course lines"
- tiled roof → "flat roof plane with a few ridge lines"
- dense twigs, reeds or grass → "one soft flat tone with a few marks along its edge"
- foliage → "clustered shapes with leaf-tip marks"

A large plain ground plane (road, plaza, quay) keeps a few cues on it: 4–6 long joint or lane lines in perspective, cast shadows, light pools, kerbs, drains.

## Out-of-focus backgrounds

A blurred background is drawn as a few flat, hard-edged shapes of what it is (an awning, a stall, a wall, a building and a lawn), with thin ink edges and the print grain, like a painted anime background plate, never as a soft blur, bokeh or photographic gradient. In every line of the prompt describe it by what it is, never with the words "blurred", "soft", "out-of-focus", "bokeh" or "not crisp", which the model reproduces as blur. Never name people, goods, signs or buildings you cannot actually make out in it, and never write a count you have not made ("lamps", "buildings") when the photo shows one. Name every shape you ask for ("the window bands of a pale building", "the awning edge"); "a few flat shapes" with no noun becomes clouds. When you cannot tell what a blurred area is, write "one flat <palette color> field" and ask for no shapes there. Stains, damp patches or peeling paint on a wall become a few short, dry, angular marks one step darker than the wall, never rounded puffs, which read as clouds.

## Black-and-white photos

Colorize into the chosen variant palette in the same dusty, faded values, never a saturated teal-and-orange split; keep the original light direction for the shadow shapes. Write every garment, hat and hair mass with the lightness the photo shows ("a mid-grey tweed cap → a mid slate-teal cap"); never "pale" or "white" for something mid-grey, because the model paints the named tone, not the photo's.

## Snow and winter

- Snow is cream or pale pink-peach on lit sides and pale teal-blue in shadow; never pure white, never orange. Overcast snow stays diffuse (see the variant pick in SKILL.md). Trunks, the shadowed forest interior and other dark parts keep the depth they have in the photo, as deep grey-teal (about `#2F4A4E`), and the grey middle distance becomes greyed lavender or slate, so the frame holds a dark, several mids and the cream: never only cream and one teal, which reads as a two-colour screen print.
- Snow on boughs, branches and roofs: a cream shape with a thin teal ink line along its lower edge. Bare trees: inked trunks and main limbs; the fine twigs behind them one soft flat grey-lavender tone, not a mesh of lines.
- Falling snow the photo shows stays, as sparse small cream flecks.

## Mountains, forests, lakes

- Keep the landscape, the outline of every ridge or peak the photo shows and the snow line exactly (no snow on bare rock); a slope that runs off the top edge stays a slope, with no summit and no sky added above it. Apply the palette and cel shapes with ink contours.
- A forest is many small tree crowns of varied size, each a flat grey-teal shape with a thin teal contour, one lighter top edge and a few leaf-tip or needle marks, like a 1980s anime background, never a few large outline-less cut-outs or a repeated stamp. A snowy conifer slope is hundreds of such small dark trees, each carrying small cream snow marks, so the slope reads as dense drawn texture, never one flat dark mass.
- Reflections are streaked mirror shapes, no brighter than in the photo.
- Do not invent palm trees, cities or lit houses.

## Historic architecture

Keep every silhouette (spires, domes, lamps); render as flat shapes, with lit windows as peach dots only where the photo shows lit windows. A building the photo shows as a silhouette stays one, in two or three dark values with thin lighter lines at its roof and wall edges: no invented windows, columns or facade detail. No modern towers.

## Night

Neon Night palette; halation around lights; wet reflections only where the source ground is already wet. Dry pavement stays dry, with flat hard-edged colored light pools. Keep the source lights' own hue family (warm-white lights become warm peach-orange glows, not magenta).
