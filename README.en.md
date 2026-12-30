<div align="center">

# MilkyFrog 奶蛙 · Codex Dot & Pet

**Nai family, meet your new desk buddy!**

When the AI is busy, MilkyFrog is thinking too. Move your cursor close and it bursts into laughter.<br>
When the job is done, it laughs with its head tilted back. No deadlines, no sprint meetings, just a little company while you get through the day.

<img src="assets/preview/showcase-372d78a2.webp" width="940" alt="Nine moves, then three groups showing movement, reactions and work. Each slide lasts 2.5 seconds.">

<a id="contents"></a>

**[📥 Install](#installation-prompt)　[🔌 Multiple agents](#petdex)　[🐸 Desktop pet](#desktop-pet)　[💬 Dot](#dot)　[🎭 Moves](#move-library)　[👀 Gaze](#sixteen-gaze-directions)**<br>
[🎞️ HD animation](#hd-animation)　[🎨 Design and source](#design-and-source)　[🗂️ File index](docs/files.md)　[🕰️ Archive](archive/README.en.md)　[📜 License](#attribution-and-license)　[🌐 简体中文](README.md)

</div>

<a id="installation"></a>

## Installation prompt

Paste these three lines into your agent. The default **C edition** rubs its belly in small outward circles with both hands and blinks occasionally.

```text
Help me install MilkyFrog C using this repository’s instructions.
https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet
Show me a preview, then let me choose the Codex desktop pet, Dot or Petdex for multiple agents. Wait for my approval before installing.
```

Use the Codex desktop pet and Dot separately or together. For another edition, replace `C` with `A` or `B`. To share one pet across agents, see [Petdex setup](#petdex) below.

[⬇️ Download C](assets/milkyfrog-v2.png) · [📖 Installation checks](docs/install.md#english) · [✨ Contribute a move](community/actions/)

### Two laughs

Compare the open mouth on hover and the backward lean when a result is ready. Pick either laugh independently.

<p align="center">
<img src="assets/preview/laughs-abc-5bb2e611.webp" width="780" alt="Hover laughs above, result laughs below. Left to right are A, the revised original, B, the HD edition, and C, the remaster.">
</p>

[All nine actions side by side](archive/comparisons/editions/all-abc.png) · [Compare editions and download earlier files](archive/README.en.md#compare-the-three-editions)

<a id="petdex"></a>

### Petdex · Multi-agent setup

<img src="docs/icons/petdex/petdex-mark.svg" width="24" height="24" alt="Petdex"> **One frog can follow several agents.** On Mac, [Petdex Desktop](https://github.com/crafter-station/petdex/releases/tag/desktop-v0.10.0) brings updates from the agents below to a single floating pet. Codex still manages Dot separately.

<table align="center">
<tr>
<td align="center" width="20%"><a href="https://github.com/openai/codex"><img src="docs/icons/petdex/codex.png" width="36" height="36" alt="Codex icon"><br><b>Codex</b></a></td>
<td align="center" width="20%"><a href="https://github.com/anthropics/claude-code"><img src="docs/icons/petdex/claude-code.png" width="36" height="36" alt="Claude Code icon"><br><b>Claude Code</b></a></td>
<td align="center" width="20%"><a href="https://github.com/google-gemini/gemini-cli"><img src="docs/icons/petdex/gemini.png" width="36" height="36" alt="Gemini CLI icon"><br><b>Gemini CLI</b></a></td>
<td align="center" width="20%"><a href="https://github.com/anomalyco/opencode"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/icons/petdex/opencode-dark.png"><img src="docs/icons/petdex/opencode-light.png" width="36" height="36" alt="OpenCode icon"></picture><br><b>OpenCode</b></a></td>
<td align="center" width="20%"><a href="https://github.com/NousResearch/hermes-agent"><img src="docs/icons/petdex/hermes.png" width="36" height="36" alt="Hermes icon"><br><b>Hermes</b></a></td>
</tr>
</table>

While Gemini CLI is working, MilkyFrog [rests its chin on one hand](assets/preview/actions/running-f515af38.webp). If Claude Code asks for input, it [opens its palms](assets/preview/actions/waiting-111727c2.webp). From highest to lowest, priority is **waiting for input → failed → working → completed → idle**.

```text
Follow https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/blob/main/docs/petdex.md
Set up one MilkyFrog for Codex and Claude Code in Petdex.
Show the configuration changes and wait for my approval before connecting.
```

Replace the two example names with any combination above. [Get the C files](assets/petdex/milkyfrog-naiwa/) · [Setup and events by agent](docs/petdex.md#english)

<sub>Checked against Petdex v0.10.0 for macOS. Its Codex connector sets up completion notifications only. The upstream loader read the files successfully. Live multi-agent sessions are untested.</sub>

<a id="nine-desktop-pet-actions"></a>

## Desktop pet

Click a move to watch it on its own. Give your agent the state name to change that row. Times are for one cycle on the Mac build we checked.

| Trigger | Preview | State | Frames | Cycle |
|---|---|---|---:|---:|
| Idle | [Outward belly rub](assets/preview/actions/idle-238e23a0.webp) | `idle` | 6 | 6.60 s |
| Move right | [Crawl right](assets/preview/actions/running-right-7fda4eee.webp) | `running-right` | 8 | 1.06 s |
| Move left | [Crawl left](assets/preview/actions/running-left-73d66450.webp) | `running-left` | 8 | 1.06 s |
| First wake | [Wave hello](assets/preview/actions/waving-918d4391.webp) | `waving` | 4 | 0.70 s |
| Hover | [Belly laugh](assets/preview/actions/jumping-d74b47ba.webp) | `jumping` | 5 | 0.84 s |
| Task fails | [Head down](assets/preview/actions/failed-562e3876.webp) | `failed` | 8 | 1.22 s |
| Waiting for input | [Open palms](assets/preview/actions/waiting-111727c2.webp) | `waiting` | 6 | 1.01 s |
| Working | [Chin rub](assets/preview/actions/running-f515af38.webp) | `running` | 6 | 0.82 s |
| Result ready | [Head-back laugh](assets/preview/actions/review-56ee2e7f.webp) | `review` | 6 | 1.03 s |

**Why does MilkyFrog hold its belly while a task is running?** The Mac build we checked usually returns to idle after three work cycles, about 2.46 seconds. Cursor tracking also shows a belly hold. Check the conversation for task status. [Compare the poses](docs/design.md#working-idle-and-cursor-tracking)

## Dot

<p align="center">
<img src="assets/preview/dot-states-ca22565c.webp" width="780" alt="Mac Dot alternates between rubbing its belly at rest and holding its chin at work.">
</p>

| Dot on Mac | Gesture | Shared desktop row |
|---|---|---|
| Idle, waiting for input, paused or finished | Two-handed belly rub | Row 1 · `idle` |
| Searching, generating or thinking | Hand under chin | Row 8 · `running` |

When both surfaces use the same pet, changing either of these rows affects both. Other clients may use different triggers.

## Move library

The first row offers four idle gestures. Each move below it, from grooming to a squat kick, can replace one gesture. Click an animation for the frame set, the file name for the transparent strip or **25 fps** for the smoother loop.

### Swap one move

> Use MilkyFrog from this repository. Replace leftward travel with Side step. Keep all other moves and gaze poses. Show me an animation and wait for my approval before installing.

You can also ask for the result laugh from B while keeping C everywhere else. [Examples](docs/install.md#swap-a-single-move) · [Move index for agents](community/actions/index.json)

<!-- BEGIN ACTION GALLERY -->
<table>
<tr>
<td align="center" width="25%"><a href="community/actions/cxw745/idle/hold/"><img src="assets/preview/cards/hold-029af4ec.webp" width="200" alt="Belly hold"></a><br><b>Belly hold</b><br><a href="community/actions/cxw745/idle/hold/hold.png"><code>hold.png</code></a><br><sub>idle</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/idle/inward/"><img src="assets/preview/cards/inward-371e1a5d.webp" width="200" alt="Inward circles"></a><br><b>Inward circles</b><br><a href="community/actions/cxw745/idle/inward/inward.png"><code>inward.png</code></a><br><sub>idle</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/idle/alternate/"><img src="assets/preview/cards/alternate-c9ee3a5f.webp" width="200" alt="Alternating rub"></a><br><b>Alternating rub</b><br><a href="community/actions/cxw745/idle/alternate/alternate.png"><code>alternate.png</code></a><br><sub>idle</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/idle/outward/"><img src="assets/preview/cards/outward-b443e3cf.webp" width="200" alt="Outward circles"></a><br><b>Outward circles</b><br><a href="community/actions/cxw745/idle/outward/outward.png"><code>outward.png</code></a><br><sub>idle</sub></td>
</tr>
<tr>
<td align="center" width="25%"><a href="community/actions/cxw745/idle/cat-groom/"><img src="assets/preview/cards/cat-groom-897300e4.webp" width="200" alt="Cat grooming"></a><br><b>Cat grooming</b><br><a href="community/actions/cxw745/idle/cat-groom/cat-groom.png"><code>cat-groom.png</code></a><br><sub>idle · <a href="community/actions/cxw745/idle/cat-groom/smooth.webp">25 fps</a></sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/running-right/cross-step-kick/"><img src="assets/preview/cards/cross-step-kick-1c186015.webp" width="200" alt="Cross-step kick"></a><br><b>Cross-step kick</b><br><a href="community/actions/cxw745/running-right/cross-step-kick/cross-step-kick.png"><code>cross-step-kick.png</code></a><br><sub>running-right · <a href="community/actions/cxw745/running-right/cross-step-kick/smooth.webp">25 fps</a></sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/running-left/flash-step/"><img src="assets/preview/cards/flash-step-09cb53a7.webp" width="200" alt="Side step"></a><br><b>Side step</b><br><a href="community/actions/cxw745/running-left/flash-step/flash-step.png"><code>flash-step.png</code></a><br><sub>running-left · <a href="community/actions/cxw745/running-left/flash-step/smooth.webp">25 fps</a></sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/waving/squat-peace/"><img src="assets/preview/cards/squat-peace-34085c7a.webp" width="200" alt="Squat and double peace"></a><br><b>Squat and double peace</b><br><a href="community/actions/cxw745/waving/squat-peace/squat-peace.png"><code>squat-peace.png</code></a><br><sub>waving · <a href="community/actions/cxw745/waving/squat-peace/smooth.webp">25 fps</a></sub></td>
</tr>
<tr>
<td align="center" width="25%"><a href="community/actions/cxw745/jumping/one-foot-hop/"><img src="assets/preview/cards/one-foot-hop-0ee81b50.webp" width="200" alt="One-foot hop"></a><br><b>One-foot hop</b><br><a href="community/actions/cxw745/jumping/one-foot-hop/one-foot-hop.png"><code>one-foot-hop.png</code></a><br><sub>jumping · <a href="community/actions/cxw745/jumping/one-foot-hop/smooth.webp">25 fps</a></sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/failed/gasp/"><img src="assets/preview/cards/gasp-a7370c33.webp" width="200" alt="Hands-on-head gasp"></a><br><b>Hands-on-head gasp</b><br><a href="community/actions/cxw745/failed/gasp/gasp.png"><code>gasp.png</code></a><br><sub>failed · <a href="community/actions/cxw745/failed/gasp/smooth.webp">25 fps</a></sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/waiting/bear-shake/"><img src="assets/preview/cards/bear-shake-1583e7ac.webp" width="200" alt="Shoulder shake"></a><br><b>Shoulder shake</b><br><a href="community/actions/cxw745/waiting/bear-shake/bear-shake.png"><code>bear-shake.png</code></a><br><sub>waiting · <a href="community/actions/cxw745/waiting/bear-shake/smooth.webp">25 fps</a></sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/running/crossover/"><img src="assets/preview/cards/crossover-466f440f.webp" width="200" alt="Between-the-legs dribble"></a><br><b>Between-the-legs dribble</b><br><a href="community/actions/cxw745/running/crossover/crossover.png"><code>crossover.png</code></a><br><sub>running · <a href="community/actions/cxw745/running/crossover/smooth.webp">25 fps</a></sub></td>
</tr>
<tr>
<td align="center" width="25%"><a href="community/actions/cxw745/running/shadow-shuffle/"><img src="assets/preview/cards/shadow-shuffle-15576970.webp" width="200" alt="Side-to-side shuffle"></a><br><b>Side-to-side shuffle</b><br><a href="community/actions/cxw745/running/shadow-shuffle/shadow-shuffle.png"><code>shadow-shuffle.png</code></a><br><sub>running · <a href="community/actions/cxw745/running/shadow-shuffle/smooth.webp">25 fps</a></sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/running/squat-kick/"><img src="assets/preview/cards/squat-kick-6c8eaa61.webp" width="200" alt="Cossack squat kick"></a><br><b>Cossack squat kick</b><br><a href="community/actions/cxw745/running/squat-kick/squat-kick.png"><code>squat-kick.png</code></a><br><sub>running · <a href="community/actions/cxw745/running/squat-kick/smooth.webp">25 fps</a></sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/review/shoulder-bump/"><img src="assets/preview/cards/shoulder-bump-1b09ccfa.webp" width="200" alt="Shoulder bump"></a><br><b>Shoulder bump</b><br><a href="community/actions/cxw745/review/shoulder-bump/shoulder-bump.png"><code>shoulder-bump.png</code></a><br><sub>review · <a href="community/actions/cxw745/review/shoulder-bump/smooth.webp">25 fps</a></sub></td>
</tr>
</table>
<!-- END ACTION GALLERY -->

### Share a move

Submit **192 × 208 transparent PNGs** numbered from `01.png`, a looping preview and a README under `community/actions/username/state/move-name/`. Open a PR to `main`. Both galleries update automatically after merge, with four moves per row. [Submission guide](community/actions/README.md)

## Sixteen gaze directions

The green dot shows the cursor direction. The close-ups on the right track the eyes clockwise. Hovering triggers a belly laugh.

<p align="center">
<img src="assets/preview/gaze-16-bd45dd0f.webp" width="820" alt="C in its standing pose beside 16 gaze directions, spaced 22.5 degrees apart.">
</p>

## HD animation

<p align="center">
<img src="assets/preview/default-25fps-dd4d0f53.webp" width="840" alt="A complete 25 fps loop for each of the nine default moves.">
</p>

For videos, stickers or edits, download the transparent originals below. The preview runs at 25 fps. The client sets the installed pet's playback timing.

| Collection | Download |
|---|---|
| Nine default C moves | [57 source poses](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/client-keys) · [333 frames, GIFs and WebP loops](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/C-25fps) |
| Eleven optional moves | [Overview and 391 HD frames](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/optional-25fps) · [Matching desktop cells](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/optional-25fps/cells) |
| Home carousel | [GIF](assets/preview/showcase-8de06d3c.gif) · [Full-size GIF](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/blob/hd-assets/choices/assets/preview/showcase-6a463e39.gif) · [How to render it](docs/showcase.md) |

## Design and source

The **o** in MilkyFrog is the frog's eye. The top-right pose in the [proportion study](assets/design/body-proportion-study.png) set the three-quarter view and round belly. The wordmark stays on presentation artwork. Installation sheets and transparent animation cells keep the original art.

<p align="center">
<img src="assets/preview/standing-and-crawl-db0ba93a.png" width="820" alt="Standing, crawling right and crawling left at the same scale.">
</p>

| Explore | Resources |
|---|---|
| Character design | [Body, crawl and laughter studies](docs/design.md) · [Eye and wordmarks](assets/brand/) |
| Build and edit | [File guide](docs/files.md) · [Move replacement tool](tools/equip.py) · [Preview renderer](docs/showcase.md) |
| Fan references | [NaiWa-Verse](https://github.com/Nailong-Studio/NaiWa-Verse) · [Atlas](https://naiwa-verse.pages.dev/atlas.html) · [Sources and permissions](docs/provenance.md#naiwa-verse) |
| Past editions | [Archive](archive/README.en.md) · [Jump and laugh variants](archive/variants/) · [Changelog](CHANGELOG.md) |

## Attribution and license

This is an independent fan project. [CC BY-NC 4.0](LICENSE.md) covers the contributions we can license. Noncommercial use and adaptation are free. When sharing, credit the creators, link the license and describe changes. **Commercial use requires separate permission from the relevant rights holders.** Third-party character and trademark rights remain with their owners. [Credit example and scope](LICENSE-ASSETS.md#english)

[↑ Contents](#contents) · [📥 Install](#installation-prompt) · [🌐 简体中文](README.md)
