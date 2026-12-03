# retro-cel

![A young woman leaning on a balcony railing above a harbor town in the afternoon](assets/hero.jpg)

**A [Codex](https://github.com/openai/codex) skill that turns your photos into late-1980s Japanese illustration, keeping the people, the framing and the weather. It can also draw from a one-line prompt.**

The look has four parts:
- thin ink lines;
- flat, hard-edged cel shading;
- a faded but luminous teal-and-peach palette;
- fine print grain.

It builds on three sources:
- 1980s Japanese city-pop record-sleeve illustration;
- late-'80s cel anime and its painted backgrounds;
- the matte look of offset-printed LP sleeves.

On top of these sit my own preferences:
- a quiet, sparsely populated mood;
- light that glows without haze;
- in photo restyles, people who keep their own faces instead of becoming generic anime characters.

So it borrows from these styles rather than reproducing any one of them.

No reference images are needed: the whole look comes from the skill's text.

## Photo restyle

In each pair, the photo is on the left and the retro-cel version on the right.

The skill keeps:
- the framing;
- each person's age, expression, skin depth, wrinkles and freckles;
- the weather and the time of day.

### Scenes

![Scene photos and their retro-cel versions: Victoria Harbour at night, a snowy village, a tower with a plane overhead, a Tokyo alley, a Sapporo tram, a lighthouse, a desert road, palm trees, a beach at sunset and Big Ben in the rain](assets/restyle-scenes.webp)

### People

![Portrait photos and their retro-cel versions, from close-up faces to full figures](assets/restyle-people.webp)

## Text to image

![Fifteen images generated from one-line prompts](assets/generate.webp)

Each image comes from a one-line prompt; the skill picks the lighting, palette and composition.

<details>
<summary>The prompts, row by row</summary>

1. *A woman reading in a window seat of a café overlooking the sea in the morning.* / *A quiet residential street on a summer afternoon with vending machines, utility poles and a cyclist.* / *A close-up portrait of a young man with headphones looking out of a train window.*
2. *A young woman on a high-rise balcony at night with a soda can, the city lights below her. Vertical 2:3 frame.* / *A rainy backstreet in Tokyo at night with a convenience store and a parked scooter.* / *An old man feeding pigeons in a city plaza.*
3. *A red convertible parked at a seaside gas station at sunset.* / *A steep stone staircase street in a hillside harbor town, laundry hanging between the houses, the harbor at the bottom. Vertical 2:3 frame.* / *A late-night ramen stall under an elevated railway, steam rising, one customer on a stool.*
4. *A high-rise apartment window at blue hour, a cat sitting on the sill, the city outside. Square 1:1 frame.* / *A young woman waiting at a seaside bus stop at dusk.* / *A night highway curving between glass towers, seen from a rooftop.*
5. *A coastal city skyline at sunset with a classic sports coupe on the highway.* / *A young woman in a summer dress leaning on a balcony railing above a harbor town in the afternoon.* / *A poolside table with a cassette player, sunglasses and a glass of iced soda in the afternoon sun. Square 1:1 frame.*

The banner uses the same prompt as the middle image of row 5.

</details>

## Install

You need:
- **[Codex CLI](https://github.com/openai/codex)** with image generation (the built-in `image_gen` tool).
- **Python 3 with Pillow** for the palette check (`pip install pillow`).

```bash
git clone https://github.com/hu-jy-0406/retro-cel.git
mkdir -p ~/.codex/skills
cp -R retro-cel/retro-cel ~/.codex/skills/
```

Then start a new Codex session.

## Use

```text
$retro-cel A rainy backstreet in Tokyo at night with a parked scooter
$retro-cel Restyle photos/beach.jpg
```

The skill picks one of four lighting variants, or you can name one:

| Variant | When |
|---|---|
| Dusk Coast | The default: low sun, teal sky, peach light. |
| Pastel Noon | Bright daytime; also used for overcast and indoor photos. |
| Sunset Pop | Saturated sunsets and backlit silhouettes. |
| Neon Night | Night and lamp-lit scenes. |

A restyle keeps the photo's own time of day unless you ask for another. Results are saved to `output/retro-cel/` by default.

## How it works

1. **Classify** the job: generate or restyle, the subject, and the variant.
2. **Write the prompt** from fixed recipes, adding the rules for people and scenes that the image needs.
3. **Generate** each image with one `image_gen` call.
4. **Check** the result. `palette_check.py` measures:
   - the brightest and darkest values;
   - saturation;
   - empty dark areas;
   - the aspect ratio;
   - for restyles, the skin lightness against the photo.

   Codex also looks at the image. If something fails, it retries once with a targeted correction and keeps the better version.

| File | Contents |
|---|---|
| `SKILL.md` | The workflow and the six rules every image must follow |
| `references/style-bible.md` | The visual language, variants, motifs and common failures |
| `references/prompt-recipes.md` | Prompt templates for generate and restyle |
| `references/people.md` | Faces: anime-style for generated people; the photo's own face in ink and flat color for restyles |
| `references/scenes.md` | Dark areas, snow, night, landscapes, blurred backgrounds and black-and-white photos |
| `scripts/palette_check.py` | The objective color and value check |

## Known limitations

- **Saturated objects can come out pale.** A bright red hat may come out as a soft coral.
- **Dark clothing and shadows sometimes come out lighter than in the photo.** The skill retries once, which doesn't always fix it.
- **Lamp-lit pavement at night can turn cool blue or violet** instead of warm.
- **A plain studio backdrop may become a smooth gradient** instead of flat color.
- **It occasionally adds shadow shapes to clothing**, such as leaf shadows the photo doesn't have.
- **Some landscapes are more saturated than intended**, mainly conifer forests and tropical seas.
- **Each image takes one or two image-generation calls.** A retry adds one, so large batches use up quota quickly.

## How it was made

The skill text was refined over 16 rounds.
- In each round, Codex ran the skill on a fixed test set of 6 prompts and 19 photos.
- An LLM art director scored every image for style, aesthetics and faithfulness to the photo.
- The skill was then revised.

All restyles on this page were made with the released version. So were most of the text-to-image examples. The exceptions are three images from earlier versions:
- the bus stop in row 4;
- the coupe in row 5;
- the balcony in row 5.

None of the images is retouched.

## Credits

All source photos are from Wikimedia Commons and released under CC0.

Scenes:
- [Victoria Harbour skyscrapers](https://commons.wikimedia.org/wiki/File:Victoria_Harbour_skyscrapers.jpg), by Wilfredor
- [Snow-covered Village des Eucherts](https://commons.wikimedia.org/wiki/File:View_of_snow-covered_Village_des_Eucherts,_La_Rosi%C3%A8re,_2024.jpg), by DimiTalen
- [Tokyo, Japan (tower and plane)](https://commons.wikimedia.org/wiki/File:Tokyo,_Japan_(Unsplash_KxCJXXGsv9I).jpg), by Sorasak
- [Tokyo, Japan (alley)](https://commons.wikimedia.org/wiki/File:Tokyo,_Japan_(Unsplash_K3eEMaekQGY).jpg), by Charles Deluvio
- [Sapporo City Tram TypeA820](https://commons.wikimedia.org/wiki/File:Sapporo_City_Tram_TypeA820_A821%2BA822.jpg), by Akoihsin
- [Portland Head Lighthouse in October](https://commons.wikimedia.org/wiki/File:Portland_Head_Lighthouse_in_October.jpeg), by JaqNotJill
- [Palm Springs Tramway](https://commons.wikimedia.org/wiki/File:Palm_Springs_Tramway_(Unsplash).jpg), by Jeremy Gallman
- [Palm trees 1](https://commons.wikimedia.org/wiki/File:Palm_trees_1_(Unsplash).jpg), by Purple11
- [Sunset, Lone Ranch Beach, Oregon](https://commons.wikimedia.org/wiki/File:Sunset,_Lone_Ranch_Beach,_Oregon.jpg), by Bonnie Moreland
- [Big Ben in the Rain](https://commons.wikimedia.org/wiki/File:Big_Ben_in_the_Rain_(Unsplash).jpg), by Heidi Sandstrom

People:
- [Gray-haired man portrait](https://commons.wikimedia.org/wiki/File:Gray-haired_man_portrait_(Unsplash).jpg), by Foto Sushi
- [Drinking Coffee](https://commons.wikimedia.org/wiki/File:Drinking_Coffee_(Unsplash).jpg), by Sung Wang
- [Man with palm tree](https://commons.wikimedia.org/wiki/File:Man_with_palm_tree_(Unsplash).jpg), by Onur Ozkardes
- [Mother Nature, Summer](https://commons.wikimedia.org/wiki/File:Mother_Nature,_Summer_(Unsplash).jpg), by Autumn Goodman
- [Fishmonger smiling, Maracaibo street market](https://commons.wikimedia.org/wiki/File:Fishmonger_smiling,_Maracaibo_street_market,_Venezuela.jpg), by Wilfredor
- [Woman eating at counter](https://commons.wikimedia.org/wiki/File:Woman_eating_at_counter_(Unsplash).jpg), by Guillaume Bolduc
- [Woman with umbrella](https://commons.wikimedia.org/wiki/File:Woman_with_umbrella_(Unsplash).jpg), by Nicklas Bajema
- [Face portrait](https://commons.wikimedia.org/wiki/File:Face_portrait_(Unsplash).jpg), by William Stitt
- [Experience brings character.](https://commons.wikimedia.org/wiki/File:Experience_brings_character._(Unsplash).jpg), by Alex Harvey
- [Bearded man smoking pipe](https://commons.wikimedia.org/wiki/File:Bearded_man_smoking_pipe-3013924.jpg) (cropped), by ThuyHaBich

## License

[MIT](LICENSE)

---

## 中文简介

retro-cel 是一个 Codex skill，主要用来把你的照片改成 80 年代末日本插画的样子，保留人物、构图和天气；也可以用一句话描述直接生成图片。画面有四个特点：
- 细墨线；
- 平涂硬边的阴影；
- 褪色但通透的青绿和桃色；
- 细腻的印刷颗粒。

风格以三种来源为基础：
- 80 年代日本 city pop 唱片封套插画；
- 80 年代末赛璐珞动画及其背景美术；
- 胶印唱片封套的哑光质感。

在此之上融入了我个人的审美偏好：
- 安静、人少的氛围；
- 通透但不发灰的光；
- 改照片时保留人物本来的长相，而不是画成通用的动漫脸。

所以它是在这些风格的基础上整合而来，并不严格对应其中任何一种。使用时不需要参考图，风格完全来自 skill 的文字。安装和用法见上文。
