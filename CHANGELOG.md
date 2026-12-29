# Design evolution / 版本迭代

## 动作库与归档 / Move library and archive

- [动作库](community/actions/)新增 11 个可选动作。加上四种待机，共 15 项。每个新动作都附上适配 4、5、6、8 格的动作条和[高清动画](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/optional-25fps)。
- 中英文首页统一使用奶眼字标。旧版对比、设计原件、替代动作和宣传图集中到[历史归档](archive/)。[文件索引](docs/files.md)列出当前路径和整理前的版本。
- 默认安装图仍为 `af66ca7d`。作者可授权的内容从本次起采用 [CC BY-NC 4.0](LICENSE.md)。先前授予的许可继续有效，商业使用须另行取得相应权利人同意。

Eleven new moves join the four idle options. Each new move includes four strip lengths and an HD loop. The bilingual gallery now uses the eye mark. See the [archive](archive/README.en.md) for earlier art and the [file index](docs/files.md) for paths. The default sheet is unchanged. Eligible contributions now use [CC BY-NC 4.0](LICENSE.md). Earlier grants remain valid. Commercial use requires separate permission.

## C · 奶眼标志与高清动作 / Eye logo and HD loops

- 新版[四屏轮播](assets/preview/showcase-372d78a2.webp)把奶眼放进 MilkyFrog 的 o，四屏各 2.5 秒。安装指令缩至三行，完整检查和换动作方法见[安装指南](docs/install.md)。
- C 版 57 个姿势制成 [333 张连续帧](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/C-25fps)。每个动作都有独立 PNG、GIF、WebP 和时序。
- [动作库](community/actions/)收录四种已定稿的待机手势。换一个状态后可预览新图，保留其他格子。[早期展示与全部对比](archive/)继续保留。
- 这次只更新展示和素材工具，默认安装图仍是 `af66ca7d`。桌宠与 Dot 的触发逻辑保持原样。

The four-slide carousel uses the MilkyFrog eye in the wordmark. The three-line prompt links to a full installation guide. All 57 C poses now have a 333-frame HD set, independent clips and timing data. Four established idle choices are indexed for single-row swaps. The default sheet still starts with `af66ca7d`. [Earlier gallery and full comparisons](archive/README.en.md).

## C · 眨眼提前一帧 / Earlier blink

向外版的闭眼时刻从 2.34 秒提前到 1.68 秒，六帧手部轨迹不变。[上一版安装图](archive/releases/c-outward-638569fb/sheet.png)

The outward edition now closes its eyes at 1.68 seconds instead of 2.34 seconds. Hand motion is unchanged in all six frames. [Previous sheet](archive/releases/c-outward-638569fb/sheet.png)

## C · 向外小圈 / Outward belly circles

[默认版](assets/milkyfrog-v2.png)与[向外版](assets/idle/outward.png)为同一张图。双手先下再上，轻揉一圈，同时自然眨眼。六帧共 6.6 秒。九种动作统一配色，俯笑时保持脚掌固定。Dot 空闲时使用第 1 行，工作时使用第 8 行。保留[上一版 C](archive/releases/c-hold-132a5bf5/sheet.png)和[其他待机选项](archive/README.md#四种待机与手势)。

The default C now uses matched colors, stable ankles during the forward laugh and a six-frame outward belly rub with a blink. One idle cycle lasts 6.6 seconds. Dot uses row 1 at rest and row 8 while working. [Previous C](archive/releases/c-hold-132a5bf5/sheet.png) · [Other idle options](assets/preview/idle-choices-a53feeeb.webp)

## 上一版 C · 高清重制 / Previous HD remaster

上一版 C 采用站立抱肚待机。安装区轮播每 2.5 秒切换一个动作，[总图](archive/comparisons/editions/all-abc.png)并排展示三版。[旧 C](archive/releases/c-remaster-b2e02dd5/sheet.png)和[此前默认版](archive/releases/original-b1946985/sheet.png)仍可下载。

The previous C remastered A’s 57 action frames with a standing belly hold. The [overview](archive/comparisons/editions/all-abc.png) compares all three editions. The [former C](archive/releases/c-remaster-b2e02dd5/sheet.png) and [previous default](archive/releases/original-b1946985/sheet.png) remain available.

The labels below refer to the project's artwork iterations, not official client version numbers. No client code was changed.

| Revision | Design evolution |
|---|---|
| 02 | Refined standing/waiting proportions and a more mature pose. |
| 03 | Compared four body forms; selected option 2 as the character reference. |
| 04 | Explored lower crawling posture, check/review alternatives, and expressive rear-arch-to-forward-bend laughter; assembled nine states and directional look frames. |
| 05 | Tried a check-then-laugh result sequence. |
| 06 | Unified standing proportions based on the waiting pose; emphasized large, planted-foot belly laughter, and registered frame placement. |
| 07 | Improved continuous thinking, greeting, downcast failure and cheerful hovering poses; checked loop continuity. |
| 08 | Preserved the earlier expressive belly laugh while retaining the improved loops. |
| 09 | Swapped the hover and result artwork. Five-frame hover now laughs; six-frame result jumps, holding the final landing frame. Every other row and gaze pose is pixel-identical to revision 08. |
| 10 | Five-frame forward laugh and six-frame reclined laugh with planted feet; subtle head/eye tracking on side-facing body. Seven other actions are pixel-identical to rev09. Four optional complete V2 variants retained. |
| **11 · final** | Rebuilt downcast pose as one connected character with hands lowered, slowly nodding head and stable torso. All other rows preserved pixel-for-pixel; the revised failed row is shared by all selectable variants. |

[Current recommended V2](assets/milkyfrog-v2.png) · [Selectable variants](archive/variants/)

## Reference assets

- [Selected proportion study](assets/design/body-proportion-study.png)
- [Crawl revision study](assets/design/crawl-side-study.png)
- [Laugh key poses](assets/design/laugh-storyboard.png)
- [Unused review choices](assets/design/review-pose-options.png)
- [Longer laugh concept](assets/design/long-laugh-concept.gif)

## Archived release checkpoints

| Unified proportions (rev06) | Before the swap (rev08) | Archived swap (rev09) |
|---|---|---|
| [Transparent sheet](archive/releases/rev06-unified-proportions.png) | [Transparent sheet](archive/releases/rev08-before-swap.png) | [Transparent sheet](archive/releases/rev09-laugh-jump.png) |

![Swap frames](archive/comparisons/hover-and-result.png)

The revision-09 hover row is formed from earlier laughter frame numbers 1, 2, 4, 5, 6. The result row uses the original five jump frames plus a sixth hold. This changes the visible action, not the trigger or frame schedule. The V2 structure was validated after the exchange.
