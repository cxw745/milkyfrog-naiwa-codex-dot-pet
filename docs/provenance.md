# 素材从哪里来 / Sources and rights

[首页](../README.md) · [English home](../README.en.md) · [署名与商用 / Attribution and commercial use](../LICENSE-ASSETS.md) · [文件索引 / Files](files.md)

本项目是非官方同人作品。创作时使用了维护者提供的参考、生成式工具和逐帧调整。授权情况不明的外部原图、视频和私人资料没有随仓库发布。当前版本中作者可以授权的部分按 [CC BY-NC 4.0](../LICENSE.md) 分享。原角色、商标、第三方素材和模型保留各自权利。

This independent fan project uses maintainer-supplied references, generated artwork and frame-by-frame edits. External source images and clips with unconfirmed permissions are excluded. [CC BY-NC 4.0](../LICENSE.md) covers only the contributions the authors may license. The underlying character, trademarks, third-party art and models retain their own rights.

## NaiWa-Verse

[奶蛙宇宙](https://github.com/Nailong-Studio/NaiWa-Verse)是同好维护的外部参考库。这里提供查找入口，没有导入该库图包。仓库根目录的 [MIT 许可](https://github.com/Nailong-Studio/NaiWa-Verse/blob/main/LICENSE)适用于其中相应的贡献。收录的外部作品需要逐件核对。例如，[来源记录](https://github.com/Nailong-Studio/NaiWa-Verse/blob/d67de0c29460c1b23fac44a399e717183cc43109/docs/SOURCES.md#L13)中部分图片要求商用前征得原作者同意。

| 想找什么 / Goal | 从哪里找 / Start here |
|---|---|
| 表情、姿势、逐帧图 / Expressions, poses and frames | [星图 / Atlas](https://naiwa-verse.pages.dev/atlas.html) · [素材清单 / assets.json](https://github.com/Nailong-Studio/NaiWa-Verse/blob/main/docs/assets.json) |
| 动图与视频线索 / GIF and video references | [外链总账 / External links](https://naiwa-verse.pages.dev/links.html) |
| 角色关系和来历 / Characters and history | [奶家人 / Family](https://naiwa-verse.pages.dev/family.html) · [前世今生 / Timeline](https://naiwa-verse.pages.dev/history.html) |
| 署名、原始链接与许可 / Credits and terms | [来源账本 / Source ledger](https://naiwa-verse.pages.dev/collect.html) · [SOURCES.md](https://github.com/Nailong-Studio/NaiWa-Verse/blob/main/docs/SOURCES.md) |

先按关键词或编号查找，引用时附上条目编号和链接，例如 [NW-1-037](https://naiwa-verse.pages.dev/work.html?id=NW-1-037)。准备复用或分发时，对照同名 `.txt` 登记卡和原始来源核对作者、许可、署名要求及商业用途。许可不明时只保留链接。

NaiWa-Verse is an external, fan-run reference archive. We link to it without importing the collection. Its repository-level MIT license does not cover every item in the collection. Search by keyword or ID and cite the entry link. Check the matching `.txt` record and the original terms before reuse. Some items require the creator's approval for commercial use. When in doubt, share the link only.

## 本项目的文件 / Project files

[Petdex 文件](../assets/petdex/milkyfrog-naiwa/)沿用默认 C 的画面和许可。说明中的 [Petdex 与 Agent 图标](icons/petdex/)取自上游 v0.10.0，保留[上游版权和许可声明](icons/petdex/LICENSE)。各产品商标归各自权利人。[图标来源](petdex.md#依据与图标--sources-and-icons)

The [Petdex files](../assets/petdex/milkyfrog-naiwa/) use the same art and terms as edition C. The [product icons](icons/petdex/) retain the [upstream notice](icons/petdex/LICENSE) and their owners' trademark rights. [Original files](petdex.md#依据与图标--sources-and-icons)

| 文件 / Files | 来源与处理 / How they were made |
|---|---|
| [默认 C](../assets/milkyfrog-v2.png) · [清单 / Manifest](../assets/sprite-manifest.json) | 统一九动作配色，俯笑时脚掌固定，待机向外揉肚子。清单记录规格、Mac 播放时长和校验值。 / Matched colors, planted feet during laughter and outward circles. The manifest lists dimensions, timings and checksum. |
| [A · B · C](../assets/gallery/) · [四种待机 / Idle](../assets/idle/) | 原定稿修订、高清版和重制版。手势原帧见[高清分支](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/idle)。 / Complete editions and the four matching idle options. |
| [奶眼 / Eye mark](../assets/brand/) · [预览 / Previews](../assets/preview/) | 维护者提供的奶眼用作 MilkyFrog 中的 o。展示副本由项目帧生成，见[制作方法](showcase.md)。 / The eye replaces the letter o. Presentation artwork uses project frames. |
| [动作库 / Move library](../community/actions/) | 每个动作的目录记录作者、来源和使用条件，单帧与动作条可以单独取用。 / Each folder contains credits, terms, cells and available strips. |
| [默认高清 / Default HD](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/C-25fps) · [新增动作 / Extras](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/optional-25fps) | 默认版由 C 的 57 张原始姿势固定取景并用 RIFE 4.26 补帧。可选动作另附姿势、关键帧和对应单格。模型和权重另有各自条款。 / Default loops use fixed framing and RIFE 4.26 interpolation. Optional moves include poses, keys and cells. Model code and weights are separate dependencies. |
| [体型 / Shape](../assets/design/body-proportion-study.png) · [爬行 / Crawl](../assets/design/crawl-side-study.png) · [笑的分镜 / Laughter](../assets/design/laugh-storyboard.png) | 早期二维设计研究，选用体型图右上角的站姿。 / Early 2D studies. The upper-right standing pose was selected. |
| [检查动作 / Review](../assets/design/review-pose-options.png) · [长版大笑 / Extended laugh](../assets/design/long-laugh-concept.gif) | 未采用的概念稿，保留供参考。 / Unused gesture studies. |
| [历次安装图 / Releases](../archive/releases/) · [互换记录 / Swap](../archive/comparisons/hover-and-result.png) · [变体 / Variants](../archive/variants/) | 留存当时的姿势、编排和预览。 / Earlier sheet arrangements and their previews. |
| [制作工具 / Tools](../tools/) · [本地展示页 / Local gallery](../preview/index.html) | 本项目的素材处理工具和展示页，不含官方客户端代码。 / Project-specific utilities and gallery. No proprietary client code is included. |

## 相关公开说明 / Background

[2026 年 12 月 16 日的报道](https://static.cdsb.com/micropub/Articles/202612/8d17eef29fd12c580d9efda424e91251.html)提到奶龙 IP 方面对商业化运营和个人非商业二创的区分。[奶蛙网站公司介绍](https://milkyfrog.com/company)也提及非商业二创。两处材料仅供了解背景，均不构成本项目或任何第三方的一揽子授权或背书。

The linked report and company page discuss noncommercial fan work. Neither establishes a blanket permission or an endorsement. For attribution, earlier grants and commercial inquiries, see the [license notes](../LICENSE-ASSETS.md#english).
