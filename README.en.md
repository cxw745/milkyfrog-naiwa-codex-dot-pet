<div align="center">

# MilkyFrog 奶蛙 · Codex Dot & Pet

<img src="assets/preview/hero-en.gif" alt="MilkyFrog character animation" width="820">

**Nai family, meet your new desk buddy!** · Unofficial, noncommercial fan-made sprites.

[简体中文](README.md) · [Download V2 sprite](assets/milkyfrog-v2.png) · [Choose a variant](variants/README.md) · [Installation](#installation) · [Design archive](docs/design.md) · [Changelog](CHANGELOG.md)

</div>

## Installation

Copy and send this prompt to your Dot with custom Pets support (or a compatible Codex / ChatGPT Work client):

```text
Please install and activate MilkyFrog as my desktop pet and Dot avatar: https://raw.githubusercontent.com/cxw745/milkyfrog-naiwa-codex-dot-pet/main/assets/milkyfrog-v2.png . Use the official Pets workflow to validate it and ask me to confirm the preview before saving. Do not modify the client or replace unrelated pets.
```

[Download the PNG](assets/milkyfrog-v2.png) · [Choose another variant](variants/README.md). A compatible account and client with custom Pets support is required; no client patching is needed.

## Nine desktop pet actions

<div align="center">
<img src="assets/preview/actions-en.gif" alt="9 animated desk pet actions" width="820">
</div>

Each GIF loops the artwork at the observed macOS frame timings for that row. These are asset previews, not a recording of the application. The recommended edition shows a forward belly laugh on hover and a reclined belly laugh on completion, retaining client state names and triggers.

## Choose your favorite

[Compare and download four additional ready-to-install V2 variants](variants/README.md). The original jump/full laugh, laugh/jump, sudden burst and independently drawn expressive laugh are retained.

## One desk buddy, a whole community

Fans of MilkyFrog, sometimes called 奶家人 (the Nai family), have created little/baby-like MilkyFrog (小奶蛙), milk egg (奶蛋), milk mouse (奶鼠), milk dog (奶狗), milk bean (奶豆), zodiac-themed variants, star-sign versions, and letter-themed creations. We wanted to bring a little of that playful community spirit to developers' and researchers' desks.

- [Naiwa Hub: Little Naiwa and related characters](https://naiwahub.com/zh/series/little-naiwa)
- [MilkyFrog website: family and community](https://milkyfrog.com/)
- [Phoenix-hosted article on fan-made variants](https://biz.ifeng.com/c/8y84B2gXF7C)

These are community inspirations, not included releases. **This repository contains only the MilkyFrog sprite shown here**, not the other characters, zodiac variants, or any artwork downloaded from these sources. Any additional designs would depend on creative interest and appropriate rights.

## Desktop pet versus Dot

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

The macOS custom Dot avatar was observed to use only the `idle` and `running` states. Its selected pet can differ from the desktop pet; selecting the same asset on both surfaces shares the sprite sheet. Android, iOS, web, and future client behavior have not been verified.

## Sixteen gaze directions

<div align="center">
<img src="assets/preview/gaze-directions.png" alt="Sixteen gaze directions" width="760">
<br>
<img src="assets/preview/gaze-directions.gif" alt="Gaze cycle" width="220">
</div>

The client can return to a front-facing pose when switching to a state that does not retain the latest cursor-tracking pose, e.g. hover. This transition is client-controlled and cannot be entirely prevented by editing the sprite artwork.

## Design archive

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
