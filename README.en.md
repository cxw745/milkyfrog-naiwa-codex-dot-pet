<div align="center">

# MilkyFrog 奶蛙 · Codex Dot & Pet

<img src="assets/preview/hero-four-screen-b1946985.gif" alt="MilkyFrog four-screen bilingual animation carousel" width="900">

**Nai family, meet your new desk buddy!**

When the AI is busy, MilkyFrog is thinking too. Move your cursor close and it bursts into laughter. When the job is done, it laughs with its head tilted back. No deadlines, no sprint meetings, just a little company while you get through the day.

An unofficial, noncommercial fan-made transparent sprite sheet for supported Codex / ChatGPT Work and Dot clients.

[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) for licensable project contributions only, excluding underlying character IP.

[简体中文](README.md) · [Download V2 sprite](assets/milkyfrog-v2.png) · [Choose a variant](variants/README.md) · [Installation](#installation) · [Design archive](docs/design.md) · [Changelog](CHANGELOG.md)

</div>

## Installation

A compatible client with custom Pets support is required. **No client patching, app modification, or standalone installation script is needed.**

[Download the transparent PNG](assets/milkyfrog-v2.png) · [Format & checksum](assets/sprite-manifest.json)

### Ask your Dot

Copy the prompt below to a Dot that supports custom Pets:

```text
Please adopt MilkyFrog 奶蛙 (Codex Dot & Pet) as my noncommercial personal fan-use desk companion.
Download the public transparent PNG from:
https://raw.githubusercontent.com/cxw745/milkyfrog-naiwa-codex-dot-pet/main/assets/milkyfrog-v2.png
It is a V2 sheet, 1536×2288 pixels, 8 columns by 11 rows, 192×208 cells.
Check assets/sprite-manifest.json, the nine state rows, sixteen gaze frames, and transparent padding.
Use the current official Pets validation and creation/update workflow.
The hover row shows a forward belly laugh and the result row shows a reclined belly laugh; keep the selected variant as supplied.
Show me a preview and tell me whether this would create a pet or update an existing one.
Wait for my approval before saving. Ask whether I want the Work pet, Dot avatar, or both activated.
Do not modify the client or replace any unrelated pet.
If custom Pets tools are unavailable in this environment, explain the limitation and keep the PNG for me.
```

You can also download the PNG and supply it to the official custom-pet workflow yourself. Availability depends on client version, account, and enabled tools.

## Nine desktop pet actions

<div align="center">
<img src="assets/preview/actions-en-b1946985.gif" alt="Nine animated actions" width="820">
</div>

[View the independent nine-action animation](assets/preview/actions-en-b1946985.gif) · [Original promo GIF](assets/preview/hero.gif)

Each GIF loops the artwork at the observed macOS frame timings for that row. These are asset previews, not a recording of the application. The recommended edition shows a forward belly laugh on hover and a reclined belly laugh on completion, retaining client state names and triggers.

## Choose your favorite

[Compare and download four additional ready-to-install V2 variants](variants/README.md). The original jump/full laugh, laugh/jump, sudden burst and independently drawn expressive laugh are retained.

### Classic jump

Hover jump; result front/back laugh

<div align="center">
<img src="variants/previews/classic-jump-hover.gif" width="190" alt="Hover"> <img src="variants/previews/classic-jump-result.gif" width="190" alt="Result">
</div>

[Download full sprite sheet](variants/classic-jump.png)

### Laugh & jump

Hover full laugh; result happy jump

<div align="center">
<img src="variants/previews/laugh-jump-hover.gif" width="190" alt="Hover"> <img src="variants/previews/laugh-jump-result.gif" width="190" alt="Result">
</div>

[Download full sprite sheet](variants/laugh-jump.png)

### Burst laugh

Hover burst from standing; result reclined laugh

<div align="center">
<img src="variants/previews/burst-laugh-hover.gif" width="190" alt="Hover"> <img src="variants/previews/burst-laugh-result.gif" width="190" alt="Result">
</div>

[Download full sprite sheet](variants/burst-laugh.png)

### Expressive laugh

Hover individually drawn laugh poses; result reclined laugh

<div align="center">
<img src="variants/previews/expressive-laugh-hover.gif" width="190" alt="Hover"> <img src="variants/previews/expressive-laugh-result.gif" width="190" alt="Result">
</div>

[Download full sprite sheet](variants/expressive-laugh.png)



## One desk buddy, a whole community

Fans of MilkyFrog, sometimes called 奶家人 (the Nai family), have created little/baby-like MilkyFrog (小奶蛙), milk egg (奶蛋), milk mouse (奶鼠), milk dog (奶狗), milk bean (奶豆), zodiac-themed variants, star-sign versions, and letter-themed creations. We wanted to bring a little of that playful community spirit to developers' and researchers' desks.

- [Naiwa Hub: Little Naiwa and related characters](https://naiwahub.com/zh/series/little-naiwa)
- [MilkyFrog website: family and community](https://milkyfrog.com/)
- [Phoenix-hosted article on fan-made variants](https://biz.ifeng.com/c/8y84B2gXF7C)

<div align="center">
<img src="assets/preview/community-inspirations.png" width="820" alt="Nai family community inspirations">
</div>

These are community inspirations, not included releases. **This repository contains only the MilkyFrog sprite shown here**, not the other characters, zodiac variants, or any artwork downloaded from these sources. Any additional designs would depend on creative interest and appropriate rights.

## Desktop pet versus Dot

### ① Desktop pet (nine actions)

| Row | State ID | Trigger observed on macOS desktop | Artwork | Frames | Cycle |
|---:|---|---|---|---:|---:|
| 1 | `idle` | Idle | Belly-holding idle | 6 | 6.60s |
| 2 | `running-right` | Move right | Crawl right | 8 | 1.06s |
| 3 | `running-left` | Move left | Crawl left | 8 | 1.06s |
| 4 | `waving` | First wake | Wave | 4 | 0.70s |
| 5 | `jumping` | Hover | **Belly laugh** | 5 | 0.84s |
| 6 | `failed` | Failure notification | Downcast | 8 | 1.22s |
| 7 | `waiting` | Input needed | Waiting | 6 | 1.01s |
| 8 | `running` | Working | Sustained thinking | 6 | 0.82s |
| 9 | `review` | Success notification / unread result | **Reclined belly laugh** | 6 | 1.03s |

### ② Dot (two actions)

| Trigger (macOS Dot) | State ID | Artwork | Row | Cycle |
|---|---|---|---:|---:|
| Idle, new conversation | `idle` | Belly-holding idle, breathing & blink | 1 | 6.60s |
| Work, search, generation, thinking | `running` | Sustained thinking | 8 | 0.82s |
| Input needed, completed, paused, failed | `idle` | Belly-holding idle | 1 | 6.60s |

The desktop pet and Dot selections can be configured separately, but they share the sprite sheet if the same custom pet is selected. Dot uses two animation states; the desktop pet uses nine. Android, iOS, web, and future client behavior have not been verified.

## Sixteen gaze directions

<div align="center">
<img src="assets/preview/gaze-directions.png" alt="Sixteen gaze directions" width="760">
<br>
<img src="assets/preview/gaze-directions-b1946985.gif" alt="Gaze cycle" width="220">
</div>

The client can return to a front-facing pose when switching to a state that does not retain the latest cursor-tracking pose, e.g. hover. This transition is client-controlled and cannot be entirely prevented by editing the sprite artwork.

## Design archive

### Final sprite atlas (9 actions and 16 gaze directions)

<div align="center"><img src="assets/preview/final-atlas-b1946985.png" alt="Final exact V2 sprite atlas with white preview background" width="820"></div>

[Download original transparent PNG](assets/milkyfrog-v2.png)



<div align="center">
<img src="assets/preview/character-views.png" alt="Front/side pose and proportion references" width="720">
</div>

- [Four body-proportion concepts](assets/design/body-proportion-study.png)
- [Crawling pose study](assets/design/crawl-side-study.png)
- [Laugh storyboard](assets/design/laugh-storyboard.png)
- [Five unused review pose concepts](assets/design/review-pose-options.png)
- [Extended laugh concept](assets/design/long-laugh-concept.gif)
- [Design notes and specifications](docs/design.md)
- [Revision history](CHANGELOG.md)

### Body proportion study · option 2 selected

<div align="center"><img src="assets/design/body-proportion-study.png" alt="Body proportion study · option 2 selected" width="760"></div>

[View original asset](assets/design/body-proportion-study.png)

### Crawling pose design

<div align="center"><img src="assets/design/crawl-side-study.png" alt="Crawling pose design" width="760"></div>

[View original asset](assets/design/crawl-side-study.png)

### Original laugh storyboard

<div align="center"><img src="assets/design/laugh-storyboard.png" alt="Original laugh storyboard" width="760"></div>

[View original asset](assets/design/laugh-storyboard.png)

### Earlier review pose alternatives

<div align="center"><img src="assets/design/review-pose-options.png" alt="Earlier review pose alternatives" width="760"></div>

[View original asset](assets/design/review-pose-options.png)

### Full forward/backward laugh (historic concept)

<div align="center"><img src="assets/design/long-laugh-concept.gif" alt="Full forward/backward laugh (historic concept)" width="760"></div>

[View original asset](assets/design/long-laugh-concept.gif)

### Earlier hover/result swap comparison

<div align="center"><img src="assets/history/swap-frame-comparison.png" alt="Earlier hover/result swap comparison" width="760"></div>

[View original asset](assets/history/swap-frame-comparison.png)

These are 2D sprite assets and generated visual studies with a rounded 3D-rendered appearance, not editable 3D meshes. A rear orthographic view was not present in the project materials; gaze directions are not a body turnaround.

## Rebuild the previews

Python 3 and Pillow are needed only to recreate the preview GIFs, not to install the pet.

```bash
python -m pip install pillow
python tools/build_preview.py
```

The [sprite manifest](assets/sprite-manifest.json) records the layout, row frame counts, timings, and SHA-256. The script checks sheet dimensions and occupied cells; installation still requires the official compatible Pets validator.

## Attribution & license

An independent, unofficial, noncommercial fan project. It is not affiliated with, licensed by, or endorsed by the relevant MilkyFrog / Nailong rights holders or OpenAI. The Codex, ChatGPT and Dot names describe compatibility only.

- Licensable project contributions, including animation arrangement, design outputs and documentation, are shared under [CC BY-NC-SA 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/): attribution, noncommercial use, and sharing adaptations under the same or a compatible license. The underlying character, trademarks and other third-party rights are excluded.
- A [public report dated December 16, 2026](https://static.cdsb.com/micropub/Articles/202612/8d17eef29fd12c580d9efda424e91251.html) describes a statement from the Nailong IP side distinguishing commercial operations from personal, noncommercial fan creations. The [MilkyFrog company's public page](https://milkyfrog.com/company) also expresses support for noncommercial fan creations. Neither public statement establishes a blanket license for this repository.
- External reference artwork is excluded. See [asset provenance](docs/provenance.md) and the [license and rights boundaries](LICENSE-ASSETS.md).
- The standalone preview-generation and gallery code is also shared under the same noncommercial terms as ancillary material. CC licenses are not recommended for software; this repository is not described as OSI-defined open-source software.
