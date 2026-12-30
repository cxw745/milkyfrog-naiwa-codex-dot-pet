<div align="center">

# MilkyFrog 奶蛙 · Codex Dot & Pet

**奶家人，来领你工位上的奶蛙！**

AI 在干活，它在托腮。鼠标靠近，它就笑。任务搞定，它笑得往后仰。<br>
不催进度，只陪你把今天的事情慢慢做好。

<img src="assets/preview/showcase-372d78a2.webp" width="940" alt="九个动作总览、日常与移动、互动与情绪、工作与结果。四屏各 2.5 秒。">

<a id="目录"></a>

**[📥 安装](#安装指令)　[🔌 多 Agent](#petdex)　[🐸 桌宠](#桌宠)　[💬 Dot](#dot)　[🎭 动作库](#可选动作库)　[👀 视线](#16-个视线方向)**<br>
[🎞️ 高清动画](#高清动画)　[🎨 设计和源码](#设计和源码)　[🗂️ 文件索引](docs/files.md)　[🕰️ 历史版本](archive/)　[📜 许可](#声明与许可)　[🌐 English](README.en.md)

</div>

<a id="安装"></a>

## 安装指令

把这三行复制给你的 Agent。默认 **C 版**的奶蛙会用双手向外揉肚子，偶尔眨一下眼。

```text
请按这个仓库的说明帮我装 C 版奶蛙
https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet
先给我看动图，再让我选 Codex 桌宠、Dot 或 Petdex（多个 Agent 共用），确认后再装。
```

Codex 桌宠和 Dot 可以单独选，也可以一起用。想换版本，把 `C` 改成 `A` 或 `B`。想让多个 Agent 共用奶蛙，见下方的 [Petdex 设置](#petdex)。

[⬇️ 下载 C 版 PNG](assets/milkyfrog-v2.png)　·　[📖 安装与校验](docs/install.md)　·　[✨ 贡献一个动作](community/actions/)

### 俯笑和仰笑

看鼠标靠近时嘴张多大，再看出结果时能笑到多靠后。喜欢哪一格，可以只换那一个动作。

<p align="center">
<img src="assets/preview/laughs-abc-5bb2e611.webp" width="780" alt="上排是悬停捧腹笑，下排是结果就绪时仰头笑。从左到右为 A 原定稿修订、B 高清版、C 高清重制。">
</p>

[九动作三版对比总图](archive/comparisons/editions/all-abc.png)　·　[逐项对比和旧版下载](archive/README.md#三个版本逐项比较)

<a id="petdex"></a>

### Petdex · 多 Agent 设置

<img src="docs/icons/petdex/petdex-mark.svg" width="24" height="24" alt="Petdex"> **几个 Agent 同时开工，一只奶蛙就够了。** 在 Mac 上，[Petdex 桌面版](https://github.com/crafter-station/petdex/releases/tag/desktop-v0.10.0) 可以把下面这些 Agent 的消息汇集到同一只桌宠。Codex 里的 Dot 仍然单独工作。

<table align="center">
<tr>
<td align="center" width="20%"><a href="https://github.com/openai/codex"><img src="docs/icons/petdex/codex.png" width="36" height="36" alt="Codex 图标"><br><b>Codex</b></a></td>
<td align="center" width="20%"><a href="https://github.com/anthropics/claude-code"><img src="docs/icons/petdex/claude-code.png" width="36" height="36" alt="Claude Code 图标"><br><b>Claude Code</b></a></td>
<td align="center" width="20%"><a href="https://github.com/google-gemini/gemini-cli"><img src="docs/icons/petdex/gemini.png" width="36" height="36" alt="Gemini CLI 图标"><br><b>Gemini CLI</b></a></td>
<td align="center" width="20%"><a href="https://github.com/anomalyco/opencode"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/icons/petdex/opencode-dark.png"><img src="docs/icons/petdex/opencode-light.png" width="36" height="36" alt="OpenCode 图标"></picture><br><b>OpenCode</b></a></td>
<td align="center" width="20%"><a href="https://github.com/NousResearch/hermes-agent"><img src="docs/icons/petdex/hermes.png" width="36" height="36" alt="Hermes 图标"><br><b>Hermes</b></a></td>
</tr>
</table>

比如 Gemini CLI 在工作，奶蛙就[托腮思考](assets/preview/actions/running-f515af38.webp)。这时 Claude Code 等你确认，它会先[摊手等你](assets/preview/actions/waiting-111727c2.webp)。多个状态同时出现时，优先级从高到低为 **等待输入 → 失败 → 工作中 → 已完成 → 空闲**。

```text
请按 https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/blob/main/docs/petdex.md
用 Petdex 让 Codex 和 Claude Code 共用奶蛙。先列出要改的配置，等我确认再连接。
```

可把示例中的两个名字换成上表里的任意组合。[直接取用 C 版文件](assets/petdex/milkyfrog-naiwa/) · [安装和各 Agent 的通知范围](docs/petdex.md)

<sub>按 macOS 版 Petdex v0.10.0 核对。该版的 Codex 连接只配置完成通知。已用原版读取器验证奶蛙文件，尚未测试多个 Agent 的实时联动。</sub>

<a id="九种桌宠动作"></a>

## 桌宠

点击动作名可以单独看它播放。状态名供 Agent 换动作时使用，时长按 Mac 客户端的一轮计算。

| 什么时候 | 动作预览 | 状态名 | 帧数 | 一轮 |
|---|---|---|---:|---:|
| 空闲 | [向外揉肚](assets/preview/actions/idle-238e23a0.webp) | `idle` | 6 | 6.60 秒 |
| 向右移动 | [向右爬行](assets/preview/actions/running-right-7fda4eee.webp) | `running-right` | 8 | 1.06 秒 |
| 向左移动 | [向左爬行](assets/preview/actions/running-left-73d66450.webp) | `running-left` | 8 | 1.06 秒 |
| 首次唤醒 | [挥手问好](assets/preview/actions/waving-918d4391.webp) | `waving` | 4 | 0.70 秒 |
| 鼠标悬停 | [捧腹大笑](assets/preview/actions/jumping-d74b47ba.webp) | `jumping` | 5 | 0.84 秒 |
| 任务失败 | [低头沮丧](assets/preview/actions/failed-562e3876.webp) | `failed` | 8 | 1.22 秒 |
| 等待输入 | [摊手等你](assets/preview/actions/waiting-111727c2.webp) | `waiting` | 6 | 1.01 秒 |
| 执行任务 | [托腮思考](assets/preview/actions/running-f515af38.webp) | `running` | 6 | 0.82 秒 |
| 结果就绪 | [仰头大笑](assets/preview/actions/review-56ee2e7f.webp) | `review` | 6 | 1.03 秒 |

**还在工作，怎么又抱肚子了？** 在已核对的 Mac 版本中，桌宠通常托腮三轮，约 2.46 秒，随后回到待机。跟随光标时也可能显示抱肚站姿。任务进度以对话为准。[看手势与视线的区别](docs/design.md#工作时的托腮与视线)

## Dot

<p align="center">
<img src="assets/preview/dot-states-ca22565c.webp" width="780" alt="Mac Dot 空闲时双手揉肚，工作时一手托腮。">
</p>

| Mac 上的 Dot | 对应动作 | 复用桌宠 |
|---|---|---|
| 空闲、等待输入、暂停、结束 | 双手揉肚子 | 第 1 行 `idle` |
| 搜索、生成、思考 | 一手托腮 | 第 8 行 `running` |

桌宠和 Dot 选中同一只奶蛙时共享素材。换这两行中的任意一行，两处都会变。其他客户端的触发方式可能不同。

## 可选动作库

第一排是四种待机。后面从猫式梳洗到俄罗斯蹲踢，每个动作都能单独换。点动图看单帧，点文件名取透明动作条，点 **25 fps** 看流畅版。

### 只换一个动作

> 用这个仓库的奶蛙，把向左移动换成闪身步。保留其他动作和视线，先给我看动图，等我确认再装。

也可以说“把任务完成时的仰笑换成 B 版”。[换动作示例](docs/install.md#单独换一个动作) · [给 Agent 的动作清单](community/actions/index.json)

<!-- BEGIN ACTION GALLERY -->
<table>
<tr>
<td align="center" width="25%"><a href="community/actions/cxw745/idle/hold/"><img src="assets/preview/cards/hold-029af4ec.webp" width="200" alt="站立抱肚"></a><br><b>站立抱肚</b><br><a href="community/actions/cxw745/idle/hold/hold.png"><code>hold.png</code></a><br><sub>idle</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/idle/inward/"><img src="assets/preview/cards/inward-371e1a5d.webp" width="200" alt="向内揉肚"></a><br><b>向内揉肚</b><br><a href="community/actions/cxw745/idle/inward/inward.png"><code>inward.png</code></a><br><sub>idle</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/idle/alternate/"><img src="assets/preview/cards/alternate-c9ee3a5f.webp" width="200" alt="交替揉肚"></a><br><b>交替揉肚</b><br><a href="community/actions/cxw745/idle/alternate/alternate.png"><code>alternate.png</code></a><br><sub>idle</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/idle/outward/"><img src="assets/preview/cards/outward-b443e3cf.webp" width="200" alt="向外揉肚"></a><br><b>向外揉肚</b><br><a href="community/actions/cxw745/idle/outward/outward.png"><code>outward.png</code></a><br><sub>idle</sub></td>
</tr>
<tr>
<td align="center" width="25%"><a href="community/actions/cxw745/idle/cat-groom/"><img src="assets/preview/cards/cat-groom-897300e4.webp" width="200" alt="猫式梳洗"></a><br><b>猫式梳洗</b><br><a href="community/actions/cxw745/idle/cat-groom/cat-groom.png"><code>cat-groom.png</code></a><br><sub>idle · <a href="community/actions/cxw745/idle/cat-groom/smooth.webp">25 fps</a></sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/running-right/cross-step-kick/"><img src="assets/preview/cards/cross-step-kick-1c186015.webp" width="200" alt="浪子踢球"></a><br><b>浪子踢球</b><br><a href="community/actions/cxw745/running-right/cross-step-kick/cross-step-kick.png"><code>cross-step-kick.png</code></a><br><sub>running-right · <a href="community/actions/cxw745/running-right/cross-step-kick/smooth.webp">25 fps</a></sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/running-left/flash-step/"><img src="assets/preview/cards/flash-step-09cb53a7.webp" width="200" alt="闪身步"></a><br><b>闪身步</b><br><a href="community/actions/cxw745/running-left/flash-step/flash-step.png"><code>flash-step.png</code></a><br><sub>running-left · <a href="community/actions/cxw745/running-left/flash-step/smooth.webp">25 fps</a></sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/waving/squat-peace/"><img src="assets/preview/cards/squat-peace-34085c7a.webp" width="200" alt="M字蹲吐舌比耶"></a><br><b>M字蹲吐舌比耶</b><br><a href="community/actions/cxw745/waving/squat-peace/squat-peace.png"><code>squat-peace.png</code></a><br><sub>waving · <a href="community/actions/cxw745/waving/squat-peace/smooth.webp">25 fps</a></sub></td>
</tr>
<tr>
<td align="center" width="25%"><a href="community/actions/cxw745/jumping/one-foot-hop/"><img src="assets/preview/cards/one-foot-hop-0ee81b50.webp" width="200" alt="虎哥单脚跳"></a><br><b>虎哥单脚跳</b><br><a href="community/actions/cxw745/jumping/one-foot-hop/one-foot-hop.png"><code>one-foot-hop.png</code></a><br><sub>jumping · <a href="community/actions/cxw745/jumping/one-foot-hop/smooth.webp">25 fps</a></sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/failed/gasp/"><img src="assets/preview/cards/gasp-a7370c33.webp" width="200" alt="抱头惊讶"></a><br><b>抱头惊讶</b><br><a href="community/actions/cxw745/failed/gasp/gasp.png"><code>gasp.png</code></a><br><sub>failed · <a href="community/actions/cxw745/failed/gasp/smooth.webp">25 fps</a></sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/waiting/bear-shake/"><img src="assets/preview/cards/bear-shake-1583e7ac.webp" width="200" alt="狗熊哆嗦毛"></a><br><b>狗熊哆嗦毛</b><br><a href="community/actions/cxw745/waiting/bear-shake/bear-shake.png"><code>bear-shake.png</code></a><br><sub>waiting · <a href="community/actions/cxw745/waiting/bear-shake/smooth.webp">25 fps</a></sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/running/crossover/"><img src="assets/preview/cards/crossover-466f440f.webp" width="200" alt="胯下运球"></a><br><b>胯下运球</b><br><a href="community/actions/cxw745/running/crossover/crossover.png"><code>crossover.png</code></a><br><sub>running · <a href="community/actions/cxw745/running/crossover/smooth.webp">25 fps</a></sub></td>
</tr>
<tr>
<td align="center" width="25%"><a href="community/actions/cxw745/running/shadow-shuffle/"><img src="assets/preview/cards/shadow-shuffle-15576970.webp" width="200" alt="影流之主"></a><br><b>影流之主</b><br><a href="community/actions/cxw745/running/shadow-shuffle/shadow-shuffle.png"><code>shadow-shuffle.png</code></a><br><sub>running · <a href="community/actions/cxw745/running/shadow-shuffle/smooth.webp">25 fps</a></sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/running/squat-kick/"><img src="assets/preview/cards/squat-kick-6c8eaa61.webp" width="200" alt="俄罗斯蹲踢"></a><br><b>俄罗斯蹲踢</b><br><a href="community/actions/cxw745/running/squat-kick/squat-kick.png"><code>squat-kick.png</code></a><br><sub>running · <a href="community/actions/cxw745/running/squat-kick/smooth.webp">25 fps</a></sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/review/shoulder-bump/"><img src="assets/preview/cards/shoulder-bump-1b09ccfa.webp" width="200" alt="铁山靠"></a><br><b>铁山靠</b><br><a href="community/actions/cxw745/review/shoulder-bump/shoulder-bump.png"><code>shoulder-bump.png</code></a><br><sub>review · <a href="community/actions/cxw745/review/shoulder-bump/smooth.webp">25 fps</a></sub></td>
</tr>
</table>
<!-- END ACTION GALLERY -->

### 一起给奶蛙加动作

准备一套 **192 × 208 透明 PNG**，从 `01.png` 开始编号，附上循环预览和说明。放进 `community/actions/用户名/状态名/动作名/`，向 `main` 发起 PR。合入后中英文首页都会自动更新，每行四项。[投稿格式和例子](community/actions/README.md)

## 16 个视线方向

绿色圆点指示光标方向。右边放大眼睛，按顺时针顺序展示 16 个方向。切换到悬停时，奶蛙会捧腹笑。

<p align="center">
<img src="assets/preview/gaze-16-bd45dd0f.webp" width="820" alt="C 版站姿和随光标变化的 16 种视线，每隔 22.5 度一个方向。">
</p>

## 高清动画

<p align="center">
<img src="assets/preview/default-25fps-dd4d0f53.webp" width="840" alt="默认九动作的 25 fps 完整循环，每格都走完至少一轮。">
</p>

做视频、贴纸或改动作，可以直接拿透明原件。上面的演示每秒 25 帧，桌宠按客户端自己的节奏播放。

| 想用什么 | 直接取用 |
|---|---|
| 默认 C 的九个动作 | [57 张原始姿势](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/client-keys) · [333 张动画帧、GIF 和 WebP](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/C-25fps) |
| 11 个可选动作 | [同屏演示和 391 张高清帧](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/optional-25fps) · [对应的桌宠单格](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/optional-25fps/cells) |
| 首页轮播 | [GIF](assets/preview/showcase-8de06d3c.gif) · [高清原尺寸](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/blob/hd-assets/choices/assets/preview/showcase-6a463e39.gif) · [生成方法](docs/showcase.md) |

## 设计和源码

MilkyFrog 里的 **o** 是奶蛙的一只眼睛。我们选了[体型探索图](assets/design/body-proportion-study.png)右上角的抱肚站姿，保留侧前方的视角和圆肚子。奶眼只出现在展示图上，安装图和透明单帧保留原画。

<p align="center">
<img src="assets/preview/standing-and-crawl-db0ba93a.png" width="820" alt="默认 C 的抱肚站姿及左右爬行，按相同比例排版。">
</p>

| 想找什么 | 入口 |
|---|---|
| 设计稿与标志 | [体型、爬行和大笑分镜](docs/design.md) · [奶眼和字标](assets/brand/) |
| 改动作和做动图 | [文件放哪里](docs/files.md) · [替换工具](tools/equip.py) · [生成预览](docs/showcase.md) |
| 找奶家人的素材 | [奶蛙宇宙](https://github.com/Nailong-Studio/NaiWa-Verse) · [星图搜图](https://naiwa-verse.pages.dev/atlas.html) · [出处与单项许可](docs/provenance.md#naiwa-verse) |
| 找旧版 | [历史归档](archive/) · [跳跃和大笑变体](archive/variants/) · [更新记录](CHANGELOG.md) |

## 声明与许可

本项目是非官方同人作品。可授权部分按 [CC BY-NC 4.0](LICENSE.md) 分享。非商业使用和改编免费，分享时请署名、附许可链接并注明改动。**商业使用须另行取得相应权利人同意。** 原角色、商标等第三方权利归各自权利人。[署名示例与权利范围](LICENSE-ASSETS.md)

[↑ 回到目录](#目录)　·　[📥 安装指令](#安装指令)　·　[🌐 English](README.en.md)
