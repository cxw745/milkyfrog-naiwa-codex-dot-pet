# 奶蛙动作投稿指南 · Share a MilkyFrog move

[中文首页](../../README.md) · [English home](../../README.en.md) · [帧数与时序 / Frame timing](../../assets/sprite-manifest.json) · [许可 / License](../../LICENSE-ASSETS.md)

每个动作单独建目录。以下是一个比耶动作的文件布局示例，用户名和动作名请换成自己的。  
Use one folder per move. Replace the example username and move name with your own.

```text
community/actions/momo/waving/peace-sign/
├── 01.png
├── 02.png
├── 03.png
├── 04.png
├── preview.webp
└── README.md
```

## 自动收录 · Automatic listing

把动作目录命名为英文字母、数字或短横线组合。说明文件首行写 `# 中文动作名 · English name`。可附与目录同名的横排 PNG，每格 192 × 208，按编号从左到右拼接，无间距。可附额外的 `smooth.webp` 作为每秒 25 帧的演示。

合入 main 后，GitHub Actions 检查有效帧、透明度和动图，并在两个 README 里每行并排显示四项。没有动作条时，文件名链接指向首帧，点击动图可取全部帧。无需手改首页。用 `python tools/action_gallery.py` 在仓库根目录预览更新，需要 Pillow。

Use letters, digits and hyphens in the folder name. Begin the README with `# 中文动作名 · English name`. Optionally include a PNG named after the folder with all active cells side by side, no gaps, and a 25 fps `smooth.webp`. After merge to main, GitHub Actions validates entries, refreshes [index.json](index.json) and builds four columns in both READMEs. If no strip is present, the file link points to the first frame. Click the preview for the entire set. Run `python tools/action_gallery.py` with Pillow locally to preview the update.

## 跨状态适配 · Fit another state

只投稿一个状态即可。如果希望同一动作换进别的状态，可额外附上 `fits/4.png`、`fits/5.png`、`fits/6.png` 或 `fits/8.png`。每个文件是一条透明横图，宽度为 192 × 文件名中的帧数，高 208。按新节奏选关键姿势，别截掉动作的后半段。与默认帧数相同的条带要和单帧一致。可选 `smooth.webp` 逐帧时长为 40 毫秒。

One state is enough. For reuse across states, optionally include `fits/4.png`, `fits/5.png`, `fits/6.png` or `fits/8.png`. Each transparent strip measures 192 times the frame count by 208 pixels. Choose poses that complete the action at the new cadence. If a strip matches the default count, its cells must match the numbered PNGs. Optional `smooth.webp` frames last 40 ms each.

[本地换动作示例 / Try a move locally](../../docs/install.md#单独换一个动作)

首页的中英文名可直接用于 `--action`。检查工具会核对预览总时长与状态时长是否相同。投稿前用下面两条命令更新并复查索引。

Both display names work with `--action`. The checker compares the duration of one preview loop with the duration of its assigned state. Refresh the index and verify it before submitting.

```bash
python3 tools/action_gallery.py
python3 tools/action_gallery.py --check
```

## 选一个状态 · Pick a state

| 行 / Row | 目录名 / State | 默认动作 / Default | 帧数 / PNGs |
|---|---|---|---:|
| 1 | `idle` | 揉肚子 / Belly rub | 6 |
| 2 | `running-right` | 向右爬 / Crawl right | 8 |
| 3 | `running-left` | 向左爬 / Crawl left | 8 |
| 4 | `waving` | 挥手 / Wave | 4 |
| 5 | `jumping` | 俯身捧腹笑 / Belly laugh | 5 |
| 6 | `failed` | 低头沮丧 / Feeling down | 8 |
| 7 | `waiting` | 摊手 / Open palms | 6 |
| 8 | `running` | 托腮 / Thinking | 6 |
| 9 | `review` | 仰头笑 / Laugh out loud | 6 |

新动作复用已有触发条件。Dot 只用 `idle` 和 `running`。每张图为 192 × 208 透明 RGBA PNG，按播放顺序从 `01.png` 编号，只交有效帧。可选 `hd/` 保存同名高清源帧，推荐 768 × 832。请直接提交文件，方便大家逐帧取用。

Reuse an existing trigger. Dot uses only `idle` and `running`. Submit the active frames as transparent 192 × 208 RGBA PNGs numbered from `01.png` in playback order. Optional HD originals can use matching names in `hd/` at 768 × 832. Commit individual files so others can reuse them.

## 预览和投稿 · Preview and submit

1. 用上方清单中对应状态的 `frame_durations_ms_observed_mac` 制作循环 `preview.webp` 或 `preview.gif`。例如挥手四帧依次为 140、140、140、280 毫秒。按原尺寸看两轮，确认首尾连贯、身体配色和比例一致、脚掌支点稳定、没有裁切或穿模。
2. 在动作目录的 `README.md` 写明作者、基准版本、触发状态、改动、来源、工具与许可。仅提交有权分发的内容。新增投稿中本人有权授权的部分采用 [CC BY-NC 4.0](../../LICENSE-ASSETS.md)，既有角色与其他第三方权利除外。请保留作者和来源。商用须另行取得相应权利人同意。
3. 从自己的 Fork 向 `main` 提交 PR，附动图和检查结果。保留默认图和其他作者的目录。若另做安装测试，在副本中只换目标行，保留空格布局、中性格与 16 个视线格，用官方 Pets 工具验证整张 1536 × 2288 PNG。投稿无需提交整张图。

1. Loop a `preview.webp` or `preview.gif` using the state's `frame_durations_ms_observed_mac` from the manifest. A wave uses 140, 140, 140 and 280 ms. Watch two cycles at native size. Check the seam, colors, proportions, foot contact, clipping and limb overlap.
2. Credit the author in the move's `README.md`. Include the base edition, state, changes, sources, tools and license. Submit only work you may distribute. License your eligible new contributions under [CC BY-NC 4.0](../../LICENSE-ASSETS.md). Existing character and third-party rights are excluded. Commercial use requires separate permission.
3. Open a PR from your fork to `main` with the preview and checks. Preserve the default sheet and other contributors' folders. For optional installation tests, replace only the target row in a copy, preserve padding, neutral gaze and all 16 gaze cells, and validate the full 1536 × 2288 PNG with the official Pets tool. The full sheet is optional.
