<div align="center">

# MilkyFrog 奶蛙 · Codex Dot & Pet

**Nai family, meet your new desk buddy!**

When the AI is busy, MilkyFrog is thinking too. Move your cursor close and it bursts into laughter. When the job is done, it laughs with its head tilted back. No deadlines, no sprint meetings, just a little company while you get through the day.

<img src="assets/preview/hero-four-screen-af66ca7d.gif" alt="Default C with outward belly circles, movement, reactions and work" width="900">

**[Choose and install](#installation) · [Move library](#move-library) · [Contents](#contents) · [All nine poses ↗](assets/gallery/all-abc.png) · [简体中文](README.md)**

**[Download C · Outward circles](assets/milkyfrog-v2.png)** · [Full idle loop](assets/preview/idle.gif) · [Noncommercial fan work and license](#attribution--license)

</div>

## Installation

<div align="center">
<img src="assets/gallery/choose-abc.gif" width="720" alt="One action per slide, comparing A, B and C in sync">

**[All nine poses ↗](assets/gallery/all-abc.png)** · [Four color-matched options](#four-color-matched-options) · [Full loops](#action-comparison) · [Copy the prompt](#installation-prompt)

</div>

**Copy the [installation prompt](#installation-prompt) for C, the edition shown above.** Edit the first line to choose another edition or mix actions.

| Choice | Artwork | Download |
|---|---|---|
| **A · Revised original** | Earlier proportions with updated downcast and thinking poses | [A.png](assets/gallery/A.png) |
| **B · HD edition** | Updated character artwork and movement | [B.png](assets/gallery/B.png) |
| **C · HD remaster (default)** | Matched colors across nine actions, small outward belly circles at rest and a chin rub while working | [C.png](assets/gallery/C.png) |

### Four color-matched options

**The rightmost option is the default C.** Both hands start downward and trace a small outward circle. The eyes close 0.66 seconds earlier than in the previous release. The hand motion and 6.6-second cycle are unchanged. Only the idle animation differs among the four sheets.

![Hold, inward, alternate and outward at the six-frame Mac timing](assets/idle/choices.gif)

| Choice | Motion from the viewer’s perspective | Complete sheet |
|---|---|---|
| Hold | Both hands rest on the belly | [hold.png](assets/idle/hold.png) |
| Inward | Up first, right hand counterclockwise and left hand clockwise | [inward.png](assets/idle/inward.png) |
| Alternate | One hand rises as the other moves down | [alternate.png](assets/idle/alternate.png) |
| **Outward (default C)** | Down first, right hand clockwise and left hand counterclockwise | [outward.png](assets/idle/outward.png) |

[Hand and color comparisons](#idle-and-color-comparisons) · [Checksums](assets/idle/SHA256SUMS) · [HD frames and source](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/idle)

### Installation prompt

Copy this into a Dot with custom Pets support. Specify desktop only or Dot only on the first line if desired. For a preview of every option, use `My choice: Show me the comparison first`.

```text
My choice: C with matched colors and small outward belly circles for both desktop and Dot
Please install MilkyFrog 奶蛙 for personal, noncommercial use.
Repository: https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet
If I have not chosen yet, show the A/B/C comparison and the four color-matched options. Wait for my choice.
If I already chose, go straight to preparing the preview.

Download from https://raw.githubusercontent.com/cxw745/milkyfrog-naiwa-codex-dot-pet/main/assets/
Use gallery/A.png, gallery/B.png or gallery/C.png and check gallery/SHA256SUMS.
Default, C and outward are identical. For default, use milkyfrog-v2.png and verify sprite-manifest.json.
For matched colors, use the complete sheet and check idle/SHA256SUMS.
Choose idle/hold.png, idle/inward.png, idle/alternate.png or idle/outward.png by name.
If I ask only for matched colors, use outward. Download just one sheet unless I request a mix.
For a mix, start with my base and replace only the requested action rows.
Keep the neutral cell and 16 gaze directions. Ask if unclear. Use only the transparent PNG.

Validate the final sheet with official Pets tools (1536×2288, 8 columns, 11 rows, 192×208 cells).
Show the animation, row sources and which pet you would create or update.
Confirm desktop pet, Dot or both. Explain that choosing the same pet shares its artwork.
Wait for approval before saving. Preserve the pet ID on update. Leave other pets and the client alone.
Verify the selection. If a step is unavailable, explain what remains and give me the PNG.
```

Example first line: `My choice: B with C for the belly laugh and A for the head-back laugh, on both desktop and Dot.` Dot uses only idle and thinking, so the two laughs appear on the desktop pet.

## Share a new move

What can your frog do? **One action is enough.** Try swapping the wave for a peace sign while keeping the other eight actions and all gaze directions.

1. Fork the repository. Under [community/actions/](community/actions/), create `your-github-name/state/move-name/`, for example `momo/waving/peace-sign/`.
2. Add transparent **192 × 208** PNG frames numbered from `01.png`, a looping `preview.webp` or `preview.gif`, and a `README.md` with your credit, sources, base edition and changes. Optional HD frames go in `hd/`.
3. Open a pull request against `main` and show the animation. Keep existing files intact and use an existing state. A wave needs four frames. See the [frame counts and example](community/actions/) for all nine actions.

**Copy to your Agent**　Read community/actions/README.md and prepare transparent frames, a looping preview and submission notes for my move. Check dimensions, frame count and the loop transition. Show me the preview first and keep the default frog intact.

## Contents

| Looking for | Jump to |
|---|---|
| Change a move | [Default nine](#nine-desktop-pet-actions) · [Move library](#move-library) · [Contribute](#share-a-new-move) · [Index](community/actions/index.json) |
| Installation | [Compare sets](#installation) · [All poses](assets/gallery/all-abc.png) · [Copy prompt](#installation-prompt) · [Default PNG](assets/milkyfrog-v2.png) |
| Idle and color | [Four downloads](#four-color-matched-options) · [Hand, ankle and color comparisons](#idle-and-color-comparisons) |
| Motion | [Nine actions](#nine-desktop-pet-actions) · [Compare loops](#action-comparison) · [Measurements and mixing](#comparing-the-poses) · [Desktop and Dot](#desktop-pet-versus-dot) · [Gaze](#sixteen-gaze-directions) |
| HD artwork | [Carousels](#hd-animation) · [11 loops and key poses](#production-loops-at-25-fps) · [Design archive](#design-archive) · [HD studies](#hd-character-studies) |
| Alternatives | [Jump and laugh variants](#choose-your-favorite) · [Community](#one-desk-buddy-a-whole-community) · [Earlier releases](#earlier-releases) · [Changelog](CHANGELOG.md) |
| Resources | [Build previews](#rebuild-the-previews) · [Specifications](docs/design.md) · [Checksums](assets/gallery/SHA256SUMS) · [License](#attribution--license) |

## Nine desktop pet actions

<div align="center">
<img src="assets/preview/actions-en-af66ca7d.gif" alt="Nine animated actions in C" width="820">
</div>

[View the independent nine-action animation](assets/preview/actions-en-af66ca7d.gif) · [Original promo GIF](assets/preview/hero.gif)

Each GIF loops the artwork at the observed macOS frame timings for that row. These are asset previews, not a recording of the application. The recommended edition shows a forward belly laugh on hover and a reclined belly laugh on completion, retaining client state names and triggers.

### Smooth nine-action preview

Watch the middle frog double over laughing while the one at the bottom right throws its head back.

<div align="center">
<img src="assets/preview/smooth-grid-en-25fps.webp" alt="All nine MilkyFrog actions looping together at 25 fps" width="680">
</div>

[Open the HD animation](assets/preview/smooth-grid-en-25fps.webp) · Each action completes at least one cycle in this 4.48-second loop at 25 fps. The preview above shows the timing used by the desktop client.

## Move library

Celebrate a finished task with a double peace sign or let your frog groom itself while it waits for input. Pick a loop and give its filename to your Agent.

**Each tile is an optional move.** Click the animation for the frames, the filename for a transparent PNG, or 25 fps for a smooth demo. The first collection uses 2D adaptations of the HD front portrait. You can always return to default C.

> Start with default C from cxw745/milkyfrog-naiwa-codex-dot-pet. Find peace-squat.png in community/actions/index.json. Use its state and assets/sprite-manifest.json to replace only the active frames. Keep the other actions, neutral cell and gaze directions. Validate the full PNG and show me the preview before asking to apply it.

Pick one move per state and mix across states. Dot uses only `idle` and `running`. Merge strips or individual frames into the full sheet before installation. [Contribute](community/actions/) · [How the moves were made](tools/moves/) · [Earlier variants](#choose-your-favorite)

<!-- BEGIN ACTION GALLERY -->
<table>
<tr>
<td align="center" width="25%"><a href="community/actions/cxw745/review/peace-squat/"><img src="community/actions/cxw745/review/peace-squat/preview.webp" width="192" alt="Peace squat"></a><br><b>Peace squat</b><br><a href="community/actions/cxw745/review/peace-squat/peace-squat.png"><code>peace-squat.png</code></a><br><a href="community/actions/cxw745/review/peace-squat/">review</a> · <a href="community/actions/cxw745/review/peace-squat/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/failed/shock/"><img src="community/actions/cxw745/failed/shock/preview.webp" width="192" alt="Double take"></a><br><b>Double take</b><br><a href="community/actions/cxw745/failed/shock/shock.png"><code>shock.png</code></a><br><a href="community/actions/cxw745/failed/shock/">failed</a> · <a href="community/actions/cxw745/failed/shock/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/waiting/groom/"><img src="community/actions/cxw745/waiting/groom/preview.webp" width="192" alt="Cat grooming"></a><br><b>Cat grooming</b><br><a href="community/actions/cxw745/waiting/groom/groom.png"><code>groom.png</code></a><br><a href="community/actions/cxw745/waiting/groom/">waiting</a> · <a href="community/actions/cxw745/waiting/groom/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/jumping/pogo/"><img src="community/actions/cxw745/jumping/pogo/preview.webp" width="192" alt="One-foot hop"></a><br><b>One-foot hop</b><br><a href="community/actions/cxw745/jumping/pogo/pogo.png"><code>pogo.png</code></a><br><a href="community/actions/cxw745/jumping/pogo/">jumping</a> · <a href="community/actions/cxw745/jumping/pogo/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
</tr>
<tr>
<td align="center" width="25%"><a href="community/actions/cxw745/review/shadow/"><img src="community/actions/cxw745/review/shadow/preview.webp" width="192" alt="Shadow trio"></a><br><b>Shadow trio</b><br><a href="community/actions/cxw745/review/shadow/shadow.png"><code>shadow.png</code></a><br><a href="community/actions/cxw745/review/shadow/">review</a> · <a href="community/actions/cxw745/review/shadow/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/running/dribble/"><img src="community/actions/cxw745/running/dribble/preview.webp" width="192" alt="Crossover"></a><br><b>Crossover</b><br><a href="community/actions/cxw745/running/dribble/dribble.png"><code>dribble.png</code></a><br><a href="community/actions/cxw745/running/dribble/">running</a> · <a href="community/actions/cxw745/running/dribble/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/jumping/bump/"><img src="community/actions/cxw745/jumping/bump/preview.webp" width="192" alt="Shoulder bump"></a><br><b>Shoulder bump</b><br><a href="community/actions/cxw745/jumping/bump/bump.png"><code>bump.png</code></a><br><a href="community/actions/cxw745/jumping/bump/">jumping</a> · <a href="community/actions/cxw745/jumping/bump/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/review/kick/"><img src="community/actions/cxw745/review/kick/preview.webp" width="192" alt="Swing kick"></a><br><b>Swing kick</b><br><a href="community/actions/cxw745/review/kick/kick.png"><code>kick.png</code></a><br><a href="community/actions/cxw745/review/kick/">review</a> · <a href="community/actions/cxw745/review/kick/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
</tr>
<tr>
<td align="center" width="25%"><a href="community/actions/cxw745/failed/shake/"><img src="community/actions/cxw745/failed/shake/preview.webp" width="192" alt="Bear shake"></a><br><b>Bear shake</b><br><a href="community/actions/cxw745/failed/shake/shake.png"><code>shake.png</code></a><br><a href="community/actions/cxw745/failed/shake/">failed</a> · <a href="community/actions/cxw745/failed/shake/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/waiting/dodge/"><img src="community/actions/cxw745/waiting/dodge/preview.webp" width="192" alt="Side dodge"></a><br><b>Side dodge</b><br><a href="community/actions/cxw745/waiting/dodge/dodge.png"><code>dodge.png</code></a><br><a href="community/actions/cxw745/waiting/dodge/">waiting</a> · <a href="community/actions/cxw745/waiting/dodge/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/review/cossack/"><img src="community/actions/cxw745/review/cossack/preview.webp" width="192" alt="Squat kicks"></a><br><b>Squat kicks</b><br><a href="community/actions/cxw745/review/cossack/cossack.png"><code>cossack.png</code></a><br><a href="community/actions/cxw745/review/cossack/">review</a> · <a href="community/actions/cxw745/review/cossack/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/review/sway/"><img src="community/actions/cxw745/review/sway/preview.webp" width="192" alt="Head sway"></a><br><b>Head sway</b><br><a href="community/actions/cxw745/review/sway/sway.png"><code>sway.png</code></a><br><a href="community/actions/cxw745/review/sway/">review</a> · <a href="community/actions/cxw745/review/sway/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
</tr>
<tr>
<td align="center" width="25%"><a href="community/actions/cxw745/idle/tea/"><img src="community/actions/cxw745/idle/tea/preview.webp" width="192" alt="Tea break"></a><br><b>Tea break</b><br><a href="community/actions/cxw745/idle/tea/tea.png"><code>tea.png</code></a><br><a href="community/actions/cxw745/idle/tea/">idle</a> · <a href="community/actions/cxw745/idle/tea/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/waiting/watch/"><img src="community/actions/cxw745/waiting/watch/preview.webp" width="192" alt="Clock check"></a><br><b>Clock check</b><br><a href="community/actions/cxw745/waiting/watch/watch.png"><code>watch.png</code></a><br><a href="community/actions/cxw745/waiting/watch/">waiting</a> · <a href="community/actions/cxw745/waiting/watch/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/idle/stretch/"><img src="community/actions/cxw745/idle/stretch/preview.webp" width="192" alt="Big stretch"></a><br><b>Big stretch</b><br><a href="community/actions/cxw745/idle/stretch/stretch.png"><code>stretch.png</code></a><br><a href="community/actions/cxw745/idle/stretch/">idle</a> · <a href="community/actions/cxw745/idle/stretch/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/running/type/"><img src="community/actions/cxw745/running/type/preview.webp" width="192" alt="Typing spree"></a><br><b>Typing spree</b><br><a href="community/actions/cxw745/running/type/type.png"><code>type.png</code></a><br><a href="community/actions/cxw745/running/type/">running</a> · <a href="community/actions/cxw745/running/type/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
</tr>
<tr>
<td align="center" width="25%"><a href="community/actions/cxw745/running/phone/"><img src="community/actions/cxw745/running/phone/preview.webp" width="192" alt="Scrolling"></a><br><b>Scrolling</b><br><a href="community/actions/cxw745/running/phone/phone.png"><code>phone.png</code></a><br><a href="community/actions/cxw745/running/phone/">running</a> · <a href="community/actions/cxw745/running/phone/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/review/clap/"><img src="community/actions/cxw745/review/clap/preview.webp" width="192" alt="Applause"></a><br><b>Applause</b><br><a href="community/actions/cxw745/review/clap/clap.png"><code>clap.png</code></a><br><a href="community/actions/cxw745/review/clap/">review</a> · <a href="community/actions/cxw745/review/clap/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/waving/heart/"><img src="community/actions/cxw745/waving/heart/preview.webp" width="192" alt="Heart hands"></a><br><b>Heart hands</b><br><a href="community/actions/cxw745/waving/heart/heart.png"><code>heart.png</code></a><br><a href="community/actions/cxw745/waving/heart/">waving</a> · <a href="community/actions/cxw745/waving/heart/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/failed/peek/"><img src="community/actions/cxw745/failed/peek/preview.webp" width="192" alt="Peekaboo"></a><br><b>Peekaboo</b><br><a href="community/actions/cxw745/failed/peek/peek.png"><code>peek.png</code></a><br><a href="community/actions/cxw745/failed/peek/">failed</a> · <a href="community/actions/cxw745/failed/peek/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
</tr>
<tr>
<td align="center" width="25%"><a href="community/actions/cxw745/waving/point/"><img src="community/actions/cxw745/waving/point/preview.webp" width="192" alt="Bright idea"></a><br><b>Bright idea</b><br><a href="community/actions/cxw745/waving/point/point.png"><code>point.png</code></a><br><a href="community/actions/cxw745/waving/point/">waving</a> · <a href="community/actions/cxw745/waving/point/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/running-left/glide/"><img src="community/actions/cxw745/running-left/glide/preview.webp" width="192" alt="Moonwalk"></a><br><b>Moonwalk</b><br><a href="community/actions/cxw745/running-left/glide/glide.png"><code>glide.png</code></a><br><a href="community/actions/cxw745/running-left/glide/">running-left</a> · <a href="community/actions/cxw745/running-left/glide/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/waiting/signal/"><img src="community/actions/cxw745/waiting/signal/preview.webp" width="192" alt="Finding a signal"></a><br><b>Finding a signal</b><br><a href="community/actions/cxw745/waiting/signal/signal.png"><code>signal.png</code></a><br><a href="community/actions/cxw745/waiting/signal/">waiting</a> · <a href="community/actions/cxw745/waiting/signal/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/failed/flag/"><img src="community/actions/cxw745/failed/flag/preview.webp" width="192" alt="White flag"></a><br><b>White flag</b><br><a href="community/actions/cxw745/failed/flag/flag.png"><code>flag.png</code></a><br><a href="community/actions/cxw745/failed/flag/">failed</a> · <a href="community/actions/cxw745/failed/flag/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
</tr>
<tr>
<td align="center" width="25%"><a href="community/actions/cxw745/jumping/football/"><img src="community/actions/cxw745/jumping/football/preview.webp" width="192" alt="Goal kick"></a><br><b>Goal kick</b><br><a href="community/actions/cxw745/jumping/football/football.png"><code>football.png</code></a><br><a href="community/actions/cxw745/jumping/football/">jumping</a> · <a href="community/actions/cxw745/jumping/football/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/running/headphones/"><img src="community/actions/cxw745/running/headphones/preview.webp" width="192" alt="Headphone groove"></a><br><b>Headphone groove</b><br><a href="community/actions/cxw745/running/headphones/headphones.png"><code>headphones.png</code></a><br><a href="community/actions/cxw745/running/headphones/">running</a> · <a href="community/actions/cxw745/running/headphones/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/idle/nap/"><img src="community/actions/cxw745/idle/nap/preview.webp" width="192" alt="Desk nap"></a><br><b>Desk nap</b><br><a href="community/actions/cxw745/idle/nap/nap.png"><code>nap.png</code></a><br><a href="community/actions/cxw745/idle/nap/">idle</a> · <a href="community/actions/cxw745/idle/nap/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/waving/salute/"><img src="community/actions/cxw745/waving/salute/preview.webp" width="192" alt="Salute"></a><br><b>Salute</b><br><a href="community/actions/cxw745/waving/salute/salute.png"><code>salute.png</code></a><br><a href="community/actions/cxw745/waving/salute/">waving</a> · <a href="community/actions/cxw745/waving/salute/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
</tr>
</table>
<!-- END ACTION GALLERY -->

## Action comparison

[↑ Contents](#contents) · [Install](#installation-prompt) · [Measurements](#comparing-the-poses) · [All poses ↗](assets/gallery/all-abc.png)

Each row plays **A · Revised original, B · HD edition, C · HD remaster** from left to right on the same clock. Row 1 shows the full 6.6-second idle cycle.

| Desktop trigger | A · B · C |
|---|---|
| 01 Idle | ![Standing idle with an outward belly rub in C](assets/gallery/idle.gif) |
| 02 Move right | ![Crawl right](assets/gallery/running-right.gif) |
| 03 Move left | ![Crawl left](assets/gallery/running-left.gif) |
| 04 First wake | ![Wave](assets/gallery/waving.gif) |
| 05 Hover | ![Belly laugh](assets/gallery/jumping.gif) |
| 06 Task failed | ![Lower arms and bow head](assets/gallery/failed.gif) |
| 07 Input needed | ![Palms up](assets/gallery/waiting.gif) |
| 08 Working | ![Chin rest](assets/gallery/running.gif) |
| 09 Result ready | ![Head-back laugh](assets/gallery/review.gif) |

### Comparing the poses

The ranges show the shortest and tallest poses in one cycle, measured in pixels within each cell using alpha above 125/255.

| Action | A | B | C | What to watch |
|---|---:|---:|---:|---|
| Idle | 162–163 | 167–168 | 162 | C keeps a steady height as the hands trace small circles |
| Belly laugh | 122–136 | 137–146 | 122–136 | A and C match in height across all five frames |
| Head-back laugh | 161–165 | 167–168 | 161–165 | A and C match in height across all six frames |

All three sheets contain 57 action frames, 16 gaze directions and one neutral cell. To use B with C’s belly laugh and A’s head-back laugh, select `BBBBCBBBA` in row order.

With Python and Pillow, run this in the [choices directory](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/choices) to export a new file. It leaves your installed pet alone.

```bash
python mix.py BBBBCBBBA my-frog.png
```

## Idle and color comparisons

[↑ Contents](#contents) · [Choose an idle](#four-color-matched-options) · [Install](#installation-prompt)

**Hand detail** · Inward, alternating and outward from left to right. The Mac client uses six frames for one circle in 6.6 seconds.

![Hand and wrist motion](assets/idle/hands.gif)

**Continuous preview** · Two circles at 25 fps. The six-frame preview above shows the timing of the installable sheets.

![Continuous hand motion](assets/idle/smooth.gif)

**All nine actions** · The left column holds the standing reference. The middle shows original C and the right shows the matched colors.

![Color comparison](assets/idle/colors.gif)

**Forward laugh** · The knees bend while the feet stay planted across all five frames.

![Ankles before and after](assets/idle/ankles.gif)

## HD animation

[↑ Contents](#contents) · [Compare editions](#installation) · [Production loops](#production-loops-at-25-fps)

### B · HD edition

![Four slides for B](assets/gallery/hero-four-screen-c28d58a5-2500.gif)

### C · HD remaster

![Four slides for C](assets/preview/hero-four-screen-af66ca7d.gif)

### Production loops at 25 fps

These smaller previews show the HD animation artwork. The last two loops are extra idle studies. The client uses the timing in the comparison above.

| Belly hold | Crawl right | Crawl left |
|---|---|---|
| ![Idle](assets/gallery/A01.gif) | ![Right](assets/gallery/A02.gif) | ![Left](assets/gallery/A03.gif) |
| **Wave** | **Belly laugh** | **Head down** |
| ![Wave](assets/gallery/A04.gif) | ![Belly laugh](assets/gallery/A05.gif) | ![Head down](assets/gallery/A06.gif) |
| **Palms up** | **Chin rest** | **Head-back laugh** |
| ![Palms up](assets/gallery/A07.gif) | ![Chin rest](assets/gallery/A08.gif) | ![Head-back laugh](assets/gallery/A09.gif) |
| **Idle study 1** | **Idle study 2** | **Approved standing pose** |
| ![Idle 1](assets/gallery/A10.gif) | ![Idle 2](assets/gallery/A11.gif) | <img src="assets/gallery/idle-approved-5f0d5878.png" alt="Approved idle artwork" width="200"> |

![74 key poses from the production loops](assets/gallery/keyframes.png)

[13 transparent stills](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/stills) · [Full-size GIFs](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/gif) · [Transparent WebP](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/webp) · [445 PNG frames](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/frames) · [C’s 57 frames and source](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets)

## Choose your favorite

[↑ Contents](#contents) · [Classic jump](#classic-jump) · [Laugh and jump](#laugh--jump) · [Burst laugh](#burst-laugh) · [Expressive laugh](#expressive-laugh)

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

[↑ Contents](#contents) · [Gaze](#sixteen-gaze-directions) · [Install](#installation-prompt)

Verified in Codex 26.1218.51550 on macOS. The desktop pet uses nine action rows. Custom Dot avatars use only rows 1 and 8.

### ① Desktop pet (nine actions)

| Row | State ID | Trigger observed on macOS desktop | Artwork | Frames | Cycle |
|---:|---|---|---|---:|---:|
| 1 | `idle` | Idle | Outward belly circles and blink | 6 | 6.60s |
| 2 | `running-right` | Move right | Crawl right | 8 | 1.06s |
| 3 | `running-left` | Move left | Crawl left | 8 | 1.06s |
| 4 | `waving` | First wake | Wave | 4 | 0.70s |
| 5 | `jumping` | Hover | **Belly laugh** | 5 | 0.84s |
| 6 | `failed` | Failure notification | Downcast | 8 | 1.22s |
| 7 | `waiting` | Input needed | Waiting | 6 | 1.01s |
| 8 | `running` | Working | Sustained thinking | 6 | 0.82s |
| 9 | `review` | Success notification / unread result | **Reclined belly laugh** | 6 | 1.03s |

### ② Dot (two actions)

| New conversation | Searching or generating | Finished |
|---|---|---|
| ![Idle](assets/preview/idle.gif) | ![Thinking](assets/preview/running.gif) | ![Back to idle](assets/preview/idle.gif) |

| Trigger (macOS Dot) | State ID | Artwork | Row | Cycle |
|---|---|---|---:|---:|
| Idle, new conversation | `idle` | Outward belly circles and blink | 1 | 6.60s |
| Work, search, generation, thinking | `running` | Sustained thinking | 8 | 0.82s |
| Input needed, completed, paused, failed | `idle` | Return to outward belly circles | 1 | 6.60s |

The desktop pet and Dot selections can be configured separately, but they share the sprite sheet if the same custom pet is selected. Dot uses two animation states; the desktop pet uses nine. Android, iOS, web, and future client behavior have not been verified.

## Sixteen gaze directions

<div align="center">
<img src="assets/preview/gaze-directions.png" alt="Sixteen gaze directions" width="760">
<br>
<img src="assets/preview/gaze-directions-af66ca7d.gif" alt="Gaze cycle" width="220">
</div>

The client can return to a front-facing pose when switching to a state that does not retain the latest cursor-tracking pose, e.g. hover. This transition is client-controlled and cannot be entirely prevented by editing the sprite artwork.

## Design archive

[↑ Contents](#contents) · [HD artwork](#hd-character-studies) · [Crawl](#crawling-pose-design) · [Laugh](#original-laugh-storyboard) · [Earlier releases](#earlier-releases)

### Final sprite atlas (9 actions and 16 gaze directions)

<div align="center"><img src="assets/preview/final-atlas-af66ca7d.png" alt="Current C sprite atlas on white" width="820"></div>

[Download original transparent PNG](assets/milkyfrog-v2.png)



<div align="center">
<img src="assets/preview/character-views.png" alt="Front/side pose and proportion references" width="720">
</div>

### HD character studies

The reference pose is option 2, in the upper right of the proportion study below. Compare the belly, curve of the back and foot placement across poses.

![Idle, front, side and rear](assets/gallery/hd-views-2edf334f.png)
![Crawling in both directions](assets/gallery/hd-crawl-bfd5e213.png)
![Thinking, sad and both laughs](assets/gallery/hd-emotions-1b6c8bc8.png)
![Wave, open palms and blink](assets/gallery/hd-gestures-95b7d7f0.png)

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

### Earlier releases

- Outward circles with the previous blink timing · [Previous C](assets/history/C-638569fb.png) · [Carousel](assets/preview/hero-four-screen-638569fb.gif)
- Original colors and resting hands · [Earlier C](assets/history/C-132a5bf5.png) · [Carousel](assets/preview/hero-four-screen-132a5bf5.gif) · [57 HD frames](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/archive/C-132a5bf5)

[↑ Contents](#contents) · [Archived C PNG](assets/history/C-b2e02dd5.png) · [Old C carousel](assets/gallery/hero-four-screen-b2e02dd5-2500.gif) · [Old C frames and source](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/archive/C-b2e02dd5) · [Previous default](assets/history/default-b1946985.png)

| 06 · Proportions | 08 · Before swap | 09 · Laugh and jump swapped | 10 · Two laughs |
|---|---|---|---|
| ![06](assets/history/rev06-unified-proportions.png) | ![08](assets/history/rev08-before-swap.png) | ![09](assets/history/rev09-laugh-jump.png) | ![10](assets/history/rev10-double-laugh.png) |

![Original promotional animation](assets/history/hero-classic.gif)

The gallery contains 2D sprites and design studies. The rear view is a visual reference. No editable 3D model is included.

## Rebuild the previews

Python 3 and Pillow are needed only to recreate the preview GIFs, not to install the pet.

```bash
python -m pip install pillow
python tools/build_preview.py
```

The [sprite manifest](assets/sprite-manifest.json) records the layout, row frame counts, timings, and SHA-256. The script checks sheet dimensions and occupied cells; installation still requires the official compatible Pets validator.

## Attribution & license

[↑ Contents](#contents) · [Installation](#installation)

An independent, unofficial, noncommercial fan project. It is not affiliated with, licensed by, or endorsed by the relevant MilkyFrog / Nailong rights holders or OpenAI. The Codex, ChatGPT and Dot names describe compatibility only.

- Licensable project contributions, including animation arrangement, design outputs and documentation, are shared under [CC BY-NC-SA 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/): attribution, noncommercial use, and sharing adaptations under the same or a compatible license. The underlying character, trademarks and other third-party rights are excluded.
- A [public report dated December 16, 2026](https://static.cdsb.com/micropub/Articles/202612/8d17eef29fd12c580d9efda424e91251.html) describes a statement from the Nailong IP side distinguishing commercial operations from personal, noncommercial fan creations. The [MilkyFrog company's public page](https://milkyfrog.com/company) also expresses support for noncommercial fan creations. Neither public statement establishes a blanket license for this repository.
- External reference artwork is excluded. See [asset provenance](docs/provenance.md) and the [license and rights boundaries](LICENSE-ASSETS.md).
- The standalone preview-generation and gallery code is also shared under the same noncommercial terms as ancillary material. CC licenses are not recommended for software; this repository is not described as OSI-defined open-source software.
