# Attribution and sources

## Chain of authorship

| Creator | Contribution | Link |
| --- | --- | --- |
| 上善无形（上善） | Original whale girl character (DeepSeek only) | https://space.bilibili.com/4456176 |
| ZipZipPipe | Original designs for the PA Cafe set (《AI娘化》) | https://www.pixiv.net/artworks/148186519 · https://space.bilibili.com/4168597 |
| ZipZipPipe-character-pack | Chibi sprite adaptation for PA Cafe | this repository |

## Licence basis (checked 2026-11-14)

- Pixiv work 148186519 《AI娘化》 by ZipZipPipe (17 images, posted 2026-08-08). The author's caption says the images are posted so that everyone can take and use them, that the author must be credited, and that commercial use is not allowed. It also says the DeepSeek girl is a derivative of the whale girl by the user 上善 and follows the CC BY-NC-SA 4.0 licence signed by that creator.
- The caption is not itself a Creative Commons licence for the characters other than DeepSeek. This pack treats it as permission to adapt with attribution, non-commercially, and releases its own adaptation under CC BY-NC-SA 4.0, which keeps both conditions. If the author states different terms, those terms win.
- The original images are not redistributed here; only the adapted sprites are.

## What was changed

Each character was redrawn as a chibi game sprite (about 2.3 heads tall) with AI image generation (the codex CLI's built-in image tool), using the original image as the reference: one standing model, four 8-frame walking strips and four 3-frame seated strips. Hand-held props were left out. `tools/pack.mjs` then cut the figures apart, scaled them uniformly and aligned them to the PA Cafe sheet layouts; nothing was drawn or retouched by hand. Prompts are in `tools/gen.mjs` and `tools/roster.json`.

Which AI product each original image personifies was read from the emblems in the artwork, not from an author-supplied list; `raven` (page 9 of the work) could not be identified and has a descriptive name. Corrections are welcome.

## Suggested credit line

> 角色原設計：ZipZipPipe《AI娘化》（https://www.pixiv.net/artworks/148186519）；DeepSeek 鯨魚娘原始形象：上善无形。Q 版改編：ZipZipPipe-character-pack。授權：CC BY-NC-SA 4.0。

## Interactive examples

These short demonstrations use edited excerpts of CC BY 4.0 reference material. No scored test recordings or official answer files are included.

- Milling audio. Eunseob Kim, Yuseop Sim, Adrian Shuai Li, Mir Imtiaz Mostafiz, Zachary Van Meter, Martin Byung-Guk Jun, Elisa Bertino and Ali Shakouri. Metal milling anomaly dataset v2. https://doi.org/10.34740/kaggle/ds/8392825 · 2 s segment, gain adjusted, short fades, derived waveform and spectrum.
- Robot audio. Sliwowski, Jadav, Stanovcic, Orbik, Heidersberger and Lee. REASSEMBLE, TU Wien. https://doi.org/10.48436/0ewrv-8cb44 · Three 2 s segments, resampled and gain adjusted, short fades, combined in a new sequence, derived waveforms.
- Household meter. Jack Kelly and William Knottenbelt. UK-DALE. https://jack-kelly.com/data/ · Seven minutes of aggregate readings on a reference day, shown with relative times.
- License for the above measurements: https://creativecommons.org/licenses/by/4.0/. No endorsement by the data authors is implied.

The optical vibration and screen acoustics examples use new synthetic signals. The receipt is an original specimen for this site.

## StepFun, Hunyuan, MiniCPM and 小红书点点 · community portraits

角色设计与立绘：@甶丶  https://space.bilibili.com/1758596086
角色库：https://github.com/fuzhu-ai-chan/ai-chan-designs
许可：CC BY-NC-SA 4.0  https://creativecommons.org/licenses/by-nc-sa/4.0/
Source revision: https://github.com/fuzhu-ai-chan/ai-chan-designs/tree/7cf9314eeb197ed6768572ba2a9ae912c23dc14b

The site uses new pixel sprite adaptations of the four fan designs. GPT Image generated the directional walk sheets. We registered the frames, aligned foot positions, reduced the palette and derived static sprites and portraits. These adaptations are shared under CC BY-NC-SA 4.0 with the original design credit above. The original PNGs are available from the creator at the source revision. These AI-assisted fan designs represent model families. They do not imply endorsement by the brands. The following paths are relative to the above revision.

- StepFun · 角色/step/04_Q版/step Q版 b.png · 角色/step/05_头像/step 头像 b.png
- 混元 · 角色/hunyuan/04_Q版/hunyuan Q版 b.png · 角色/hunyuan/05_头像/hunyuan 头像 b.png
- 点点 · 角色/diandian/04_Q版/dots Q版 b.png · 角色/diandian/05_头像/dots 头像 b.png
- MiniCPM · 角色/minicpm/04_Q版/minicpm Q版 b.png

The MiniCPM-V entry uses the supplied 面壁智能 / ModelBest logo. The compact mark is a vector rendering of the emblem. Brand marks belong to their respective owners and are separate from the character license.
