<div align="center">

# MilkyFrog 奶蛙 · Codex Dot & Pet

**Nai family, meet your new desk buddy!**

When the AI is busy, MilkyFrog is thinking too. Move your cursor close and it bursts into laughter.<br>
When the job is done, it laughs with its head tilted back. No deadlines, no sprint meetings, just a little company while you get through the day.

<img src="assets/preview/showcase-372d78a2.webp" width="940" alt="Nine moves followed by three groups of actions and their triggers. Each slide lasts 2.5 seconds.">

**[Install](#installation-prompt)　·　[Pick a move](#move-library)　·　[HD loops](#hd-animation)　·　[Contents](#contents)　·　[简体中文](README.md)**

[Download C](assets/milkyfrog-v2.png)　/　[Watch the GIF](assets/preview/showcase-8de06d3c.gif)　/　[Full-size GIF](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/blob/hd-assets/choices/assets/preview/showcase-6a463e39.gif)　/　[Noncommercial fan work](#attribution--license)

</div>

## Installation

### Installation prompt

Paste these three lines into an agent that supports custom Pets. The default C edition traces little outward circles on its belly with both hands. The blink happens slightly before the rub.

```text
Please follow docs/install.md in this repository to install MilkyFrog
https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet
Use C for both desktop and Dot. Show me the animation and wait for my approval.
```

Replace `C` with `A` or `B` to choose another edition. You can also specify “desktop only” or “Dot only.” [Compare editions and idles](ARCHIVE.en.md#installation) · [Installation checks](docs/install.md#english)

### Share a new move

One move is enough. Put its transparent frames, loop and notes under `community/actions/<your-name>/<state>/<move>/`, then open a pull request against `main`. The two homepages update automatically after merge, with four entries per row.

Use **192 × 208** RGBA PNGs starting at `01.png`. Choose a [state and frame count](#desktop-pet) and follow the [submission guide](community/actions/README.md).

## Contents

| Goal | Jump to |
|---|---|
| Pick a gesture | [Nine defaults](#nine-desktop-pet-actions) · [Move library](#move-library) · [Swap one move](#swap-one-move) · [Both laughs](#two-laughs) |
| See the triggers | [Desktop pet](#desktop-pet) · [Dot](#dot) · [Sixteen gaze directions](#sixteen-gaze-directions) |
| Edit a clip | [25 fps](#hd-animation) · [Individual frames](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/C-25fps) · [Design and source](#design-and-source) |
| Find references | [NaiWa-Verse](#naiwa-verse) · [Search the atlas](https://naiwa-verse.pages.dev/atlas.html) · [Trace a source](https://naiwa-verse.pages.dev/collect.html) |
| Find an older version | [Four idle options](ARCHIVE.en.md#four-color-matched-options) · [Variants](ARCHIVE.en.md#choose-your-favorite) · [Archive](#archive) |

## Nine desktop pet actions

MilkyFrog rubs its belly when idle and crawls when you drag it around the screen. It holds out both hands when it needs your input. As soon as work resumes, one hand goes back under its chin. Watch the two laughs in the middle and bottom right.

<div align="center">
<img src="assets/preview/actions-en-af66ca7d.gif" width="850" alt="Nine default animations at the frame durations observed on Mac">
</div>

The preview follows frame durations observed on Mac. The desktop pet and Dot share artwork when you choose the same pet for both. **The desktop pet uses nine moves. Dot uses the idle and thinking rows.** [See triggers and timings](#desktop-pet)

## Move library

The first row has four idle gestures. The next 11 moves include a squat kick for completed tasks and a side step for moving left. Give your agent the repository link, move name and trigger. Click an animation for its individual frames, a filename for the complete strip, or **25 fps** for a smooth loop.

[Watch all 11 moves together or get the 391 transparent HD frames and matching desktop cells](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/optional-25fps)

<!-- BEGIN ACTION GALLERY -->
<table>
<tr>
<td align="center" width="25%"><a href="community/actions/cxw745/idle/hold/"><img src="community/actions/cxw745/idle/hold/preview.webp" width="192" alt="Belly hold"></a><br><b>Belly hold</b><br><a href="community/actions/cxw745/idle/hold/hold.png"><code>hold.png</code></a><br><a href="community/actions/cxw745/idle/hold/">idle</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/idle/inward/"><img src="community/actions/cxw745/idle/inward/preview.webp" width="192" alt="Inward circles"></a><br><b>Inward circles</b><br><a href="community/actions/cxw745/idle/inward/inward.png"><code>inward.png</code></a><br><a href="community/actions/cxw745/idle/inward/">idle</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/idle/alternate/"><img src="community/actions/cxw745/idle/alternate/preview.webp" width="192" alt="Alternating rub"></a><br><b>Alternating rub</b><br><a href="community/actions/cxw745/idle/alternate/alternate.png"><code>alternate.png</code></a><br><a href="community/actions/cxw745/idle/alternate/">idle</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/idle/outward/"><img src="community/actions/cxw745/idle/outward/preview.webp" width="192" alt="Outward circles"></a><br><b>Outward circles</b><br><a href="community/actions/cxw745/idle/outward/outward.png"><code>outward.png</code></a><br><a href="community/actions/cxw745/idle/outward/">idle</a><br><sub>@cxw745</sub></td>
</tr>
<tr>
<td align="center" width="25%"><a href="community/actions/cxw745/idle/cat-groom/"><img src="community/actions/cxw745/idle/cat-groom/preview.webp" width="192" alt="Cat grooming"></a><br><b>Cat grooming</b><br><a href="community/actions/cxw745/idle/cat-groom/cat-groom.png"><code>cat-groom.png</code></a><br><a href="community/actions/cxw745/idle/cat-groom/">idle</a> · <a href="community/actions/cxw745/idle/cat-groom/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/running-right/cross-step-kick/"><img src="community/actions/cxw745/running-right/cross-step-kick/preview.webp" width="192" alt="Cross-step kick"></a><br><b>Cross-step kick</b><br><a href="community/actions/cxw745/running-right/cross-step-kick/cross-step-kick.png"><code>cross-step-kick.png</code></a><br><a href="community/actions/cxw745/running-right/cross-step-kick/">running-right</a> · <a href="community/actions/cxw745/running-right/cross-step-kick/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/running-left/flash-step/"><img src="community/actions/cxw745/running-left/flash-step/preview.webp" width="192" alt="Side step"></a><br><b>Side step</b><br><a href="community/actions/cxw745/running-left/flash-step/flash-step.png"><code>flash-step.png</code></a><br><a href="community/actions/cxw745/running-left/flash-step/">running-left</a> · <a href="community/actions/cxw745/running-left/flash-step/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/waving/squat-peace/"><img src="community/actions/cxw745/waving/squat-peace/preview.webp" width="192" alt="Squat and double peace"></a><br><b>Squat and double peace</b><br><a href="community/actions/cxw745/waving/squat-peace/squat-peace.png"><code>squat-peace.png</code></a><br><a href="community/actions/cxw745/waving/squat-peace/">waving</a> · <a href="community/actions/cxw745/waving/squat-peace/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
</tr>
<tr>
<td align="center" width="25%"><a href="community/actions/cxw745/jumping/one-foot-hop/"><img src="community/actions/cxw745/jumping/one-foot-hop/preview.webp" width="192" alt="One-foot hop"></a><br><b>One-foot hop</b><br><a href="community/actions/cxw745/jumping/one-foot-hop/one-foot-hop.png"><code>one-foot-hop.png</code></a><br><a href="community/actions/cxw745/jumping/one-foot-hop/">jumping</a> · <a href="community/actions/cxw745/jumping/one-foot-hop/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/failed/gasp/"><img src="community/actions/cxw745/failed/gasp/preview.webp" width="192" alt="Hands-on-head gasp"></a><br><b>Hands-on-head gasp</b><br><a href="community/actions/cxw745/failed/gasp/gasp.png"><code>gasp.png</code></a><br><a href="community/actions/cxw745/failed/gasp/">failed</a> · <a href="community/actions/cxw745/failed/gasp/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/waiting/bear-shake/"><img src="community/actions/cxw745/waiting/bear-shake/preview.webp" width="192" alt="Shoulder shake"></a><br><b>Shoulder shake</b><br><a href="community/actions/cxw745/waiting/bear-shake/bear-shake.png"><code>bear-shake.png</code></a><br><a href="community/actions/cxw745/waiting/bear-shake/">waiting</a> · <a href="community/actions/cxw745/waiting/bear-shake/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/running/crossover/"><img src="community/actions/cxw745/running/crossover/preview.webp" width="192" alt="Between-the-legs dribble"></a><br><b>Between-the-legs dribble</b><br><a href="community/actions/cxw745/running/crossover/crossover.png"><code>crossover.png</code></a><br><a href="community/actions/cxw745/running/crossover/">running</a> · <a href="community/actions/cxw745/running/crossover/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
</tr>
<tr>
<td align="center" width="25%"><a href="community/actions/cxw745/running/shadow-shuffle/"><img src="community/actions/cxw745/running/shadow-shuffle/preview.webp" width="192" alt="Side-to-side shuffle"></a><br><b>Side-to-side shuffle</b><br><a href="community/actions/cxw745/running/shadow-shuffle/shadow-shuffle.png"><code>shadow-shuffle.png</code></a><br><a href="community/actions/cxw745/running/shadow-shuffle/">running</a> · <a href="community/actions/cxw745/running/shadow-shuffle/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/running/squat-kick/"><img src="community/actions/cxw745/running/squat-kick/preview.webp" width="192" alt="Cossack squat kick"></a><br><b>Cossack squat kick</b><br><a href="community/actions/cxw745/running/squat-kick/squat-kick.png"><code>squat-kick.png</code></a><br><a href="community/actions/cxw745/running/squat-kick/">running</a> · <a href="community/actions/cxw745/running/squat-kick/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/review/shoulder-bump/"><img src="community/actions/cxw745/review/shoulder-bump/preview.webp" width="192" alt="Shoulder bump"></a><br><b>Shoulder bump</b><br><a href="community/actions/cxw745/review/shoulder-bump/shoulder-bump.png"><code>shoulder-bump.png</code></a><br><a href="community/actions/cxw745/review/shoulder-bump/">review</a> · <a href="community/actions/cxw745/review/shoulder-bump/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
</tr>
</table>
<!-- END ACTION GALLERY -->

[Machine-readable index](community/actions/index.json) · [Contribute a move](community/actions/) · [Archived variants](ARCHIVE.en.md#choose-your-favorite)

### Swap one move

> Keep edition C and use edition B’s head-back laugh when a result is ready. Leave the other moves and gaze alone. Show me the animation first.

You can also assign a move to the thinking row when it includes a six-frame adaptation. The tool saves a new PNG and loop for each request. [Examples](docs/install.md#swap-a-single-move)

### Two laughs

Read each row left to right as **A · Revised original, B · Earlier HD, C · HD remaster**. Watch how the mouth opens on the forward bend, then how the chest lifts on the backward laugh.

| Trigger | A　·　B　·　C |
|---|---|
| Cursor hover | ![Bending forward with both hands on the belly](assets/gallery/jumping.gif) |
| Result ready | ![Laughing with the head tilted back](assets/gallery/review.gif) |

[All nine moves at a glance ↗](assets/gallery/all-abc.png) · [All comparisons and measurements](ARCHIVE.en.md#action-comparison)

## HD animation

<div align="center">
<img src="assets/preview/smooth-grid-en-25fps-4399154f.webp" width="680" alt="Nine C animations at 25 fps, each completing at least one cycle">
</div>

This 25 fps grid loops every 4.48 seconds. Every move completes at least one cycle. **For videos, choose a sequence from the 333 transparent PNGs.** For pet edits, start with the 57 full-cell source poses. The client controls the installed frame count and timing.

[HD WebP](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/C-25fps/webp) · [GIF](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/C-25fps/gif) · [57 source poses](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/client-keys) · [333 animation frames](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/C-25fps/frames) · [Timing](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/blob/hd-assets/C-25fps/motion.csv)

## Desktop pet

| Trigger | Motion | State | Frames | Cycle |
|---|---|---|---:|---:|
| Idle | [Outward belly rub](assets/preview/idle.gif) | `idle` | 6 | 6.60 s |
| Move right | [Crawl right](assets/preview/running-right.gif) | `running-right` | 8 | 1.06 s |
| Move left | [Crawl left](assets/preview/running-left.gif) | `running-left` | 8 | 1.06 s |
| First wake | [Wave hello](assets/preview/waving.gif) | `waving` | 4 | 0.70 s |
| Cursor hover | [Belly laugh](assets/preview/jumping.gif) | `jumping` | 5 | 0.84 s |
| Task failed | [Head down](assets/preview/failed-af66ca7d.gif) | `failed` | 8 | 1.22 s |
| Input needed | [Open palms](assets/preview/waiting.gif) | `waiting` | 6 | 1.01 s |
| Working | [Chin rub](assets/preview/running.gif) | `running` | 6 | 0.82 s |
| Result ready | [Head-back laugh](assets/preview/review.gif) | `review` | 6 | 1.03 s |

**Why is MilkyFrog holding its belly while a task is running?** In the Mac build we checked, the desktop pet usually returns to idle after three chin rub cycles, about 2.46 seconds. While tracking a cursor it holds its belly and looks toward the target. Check the conversation for task status. [Compare the work, idle and gaze frames](docs/design.md#working-idle-and-cursor-tracking)

## Dot

| Idle or starting a chat | Searching, generating or thinking |
|:---:|:---:|
| <img src="assets/preview/idle.gif" width="220" alt="Belly rub and blink"> | <img src="assets/preview/running.gif" width="220" alt="Rubbing the chin"> |
| Row 1 · `idle` · 6.60 s | Row 8 · `running` · 0.82 s |

On the observed Mac version, Dot returns to idle when work pauses, needs input, finishes or fails. Other clients and future versions may differ. [Other agents and Petdex](docs/petdex.md#english)

## Sixteen gaze directions

<div align="center">
<img src="assets/preview/gaze-directions.png" width="690" alt="All sixteen C gaze cells">
<br>
<img src="assets/preview/gaze-directions-af66ca7d.gif" width="200" alt="Clockwise gaze sweep">
</div>

C keeps the standing pose steady and uses small changes in the eyes and face to follow the cursor. On hover, the client switches to the laugh row. [View all cells](assets/preview/final-atlas-af66ca7d.png)

## Design and source

<img src="assets/brand/milky-eye.png" align="right" width="99" alt="MilkyFrog eye emblem">

**The o in MilkyFrog is the frog’s eye.** The top-right sketch in the body study set the proportions. Edition C keeps the original left-facing three-quarter pose, uninterrupted back curve and cream belly.

[Eye artwork](assets/brand/milky-eye.png) · [Light background](assets/brand/wordmark-light.png) · [Dark background](assets/brand/wordmark-dark.png) · [Character archive](ARCHIVE.en.md#design-archive)

![Standing and crawling in both directions](assets/preview/character-views.png)

| Body study · top right selected | Crawl | Laughter |
|---|---|---|
| ![Body](assets/design/body-proportion-study.png) | ![Crawl](assets/design/crawl-side-study.png) | ![Laughter](assets/design/laugh-storyboard.png) |

[Design notes](docs/design.md) · [Provenance](docs/provenance.md) · [Rebuild previews](docs/showcase.md) · [Swap tool](tools/equip.py) · [HD animation source](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/C-25fps/tools)

### NaiWa-Verse

Looking for an expression, a pose or a family story? [NaiWa-Verse](https://github.com/Nailong-Studio/NaiWa-Verse) is a public archive curated by fans. Press `⌘K` or `Ctrl+K` on the site to search, then save the entry number to find it again.

[Browse the atlas](https://naiwa-verse.pages.dev/atlas.html) · [Meet the family](https://naiwa-verse.pages.dev/family.html) · [Video and GIF links](https://naiwa-verse.pages.dev/links.html) · [Sources and licenses](docs/provenance.md#naiwa-verse)

## Archive

[Hand gestures and colors](ARCHIVE.en.md#idle-and-color-comparisons) · [Community inspirations](ARCHIVE.en.md#one-desk-buddy-a-whole-community) · [Older downloads and promotions](ARCHIVE.en.md#earlier-releases) · [Earlier HD artwork](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/blob/hd-assets/ARCHIVE.md) · [Changelog](CHANGELOG.md)

## Attribution & license

This independent, noncommercial fan project has no affiliation with or endorsement from the owners of MilkyFrog, Nailong, OpenAI or other third-party rights holders. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) covers only the animation arrangements, generated designs, documentation and supporting code the contributors have authority to license. Existing characters, trademarks and other third-party rights are excluded. [Rights and limits](LICENSE-ASSETS.md) · [Full notice](ARCHIVE.en.md#attribution--license)

[↑ Installation prompt](#installation-prompt) · [简体中文](README.md)
