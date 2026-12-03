# retro-cel

![A coastal city skyline at sunset with a classic sports coupe on the highway](assets/hero.jpg)

**A [Codex](https://github.com/openai/codex) skill that draws in a late-1980s Japanese illustration look, from a one-line prompt or from your own photo.**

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

## Text to image

![Five images generated from one-line prompts](assets/generate.jpg)

Each image comes from a one-line prompt; the skill picks the lighting, palette and composition.

- **Top row:**
  - *A young woman waiting at a seaside bus stop at dusk.*
  - *A monorail gliding past glass towers above a harbor.*
  - *A rainy backstreet in Tokyo at night with a convenience store and a parked scooter.*
- **Bottom row:**
  - *A quiet mountain lake with a small wooden cabin and a pier.*
  - *An old man feeding pigeons in a city plaza.*
- **Banner:** *A coastal city skyline at sunset with a classic sports coupe on the highway.*

## Photo restyle

In each pair, the photo is on the left and the retro-cel version on the right.

The skill keeps:
- the framing;
- each person's age, expression, skin depth, wrinkles and freckles;
- the weather and the time of day.

![Portrait photos and their retro-cel versions](assets/restyle-portraits.jpg)

![Scene photos and their retro-cel versions: a night skyline, a rainy street, a snowy village](assets/restyle-scenes.jpg)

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

Every image on this page comes from the final round, unretouched.

## Credits

All source photos are from Wikimedia Commons and released under CC0:
- [Face portrait](https://commons.wikimedia.org/wiki/File:Face_portrait_(Unsplash).jpg) and [Xavier](https://commons.wikimedia.org/wiki/File:Xavier_(Unsplash).jpg), by William Stitt
- [Happy blue collar worker](https://commons.wikimedia.org/wiki/File:Happy_blue_collar_worker_(Unsplash).jpg), by David Siglin
- [Fishmonger smiling, Maracaibo street market](https://commons.wikimedia.org/wiki/File:Fishmonger_smiling,_Maracaibo_street_market,_Venezuela.jpg) and [Victoria Harbour skyscrapers](https://commons.wikimedia.org/wiki/File:Victoria_Harbour_skyscrapers.jpg), by Wilfredor
- [Bearded man smoking pipe](https://commons.wikimedia.org/wiki/File:Bearded_man_smoking_pipe-3013924.jpg), by ThuyHaBich
- [Big Ben in the Rain](https://commons.wikimedia.org/wiki/File:Big_Ben_in_the_Rain_(Unsplash).jpg), by Heidi Sandstrom
- [Snow-covered Village des Eucherts](https://commons.wikimedia.org/wiki/File:View_of_snow-covered_Village_des_Eucherts,_La_Rosi%C3%A8re,_2024.jpg), by DimiTalen

## License

[MIT](LICENSE)

---

## 中文简介

retro-cel 是一个 Codex skill，可以用一句话描述生成图片，也可以把你的照片改成同一种风格。画面有四个特点：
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
