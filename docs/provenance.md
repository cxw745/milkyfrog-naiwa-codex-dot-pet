# Asset provenance / 素材来源

Included visual files are curated project-created generated character artwork, compiled sprite sheets, and previews derived from those assets. Project creation used user-supplied visual references and iteration feedback; the original external reference files are omitted because their exact source and licensing have not been established. Generated outputs are not represented as proof of ownership of any third-party source character or underlying reference art. The maintainer selected CC BY-NC-SA 4.0 for contributions that the project has authority to license. No grant of rights over the original character or third-party material is claimed; further permission may be required. See [license and rights boundaries](../LICENSE-ASSETS.md).

## NaiWa-Verse

[奶蛙宇宙](https://github.com/Nailong-Studio/NaiWa-Verse)是同好维护的外部参考库。这里仅提供查找入口。本项目没有从该库复制图包，也没有将其条目纳入本项目的许可范围。

| 想找什么 / Goal | 从哪里找 / Start here |
|---|---|
| 表情、姿势、逐帧图 / Expressions, poses and frames | [星图 / Atlas](https://naiwa-verse.pages.dev/atlas.html) · [素材清单 / assets.json](https://github.com/Nailong-Studio/NaiWa-Verse/blob/main/docs/assets.json) |
| 动图与视频线索 / GIF and video references | [外链总账 / External links](https://naiwa-verse.pages.dev/links.html) |
| 角色关系和来历 / Characters and history | [奶家人 / Family](https://naiwa-verse.pages.dev/family.html) · [前世今生 / Timeline](https://naiwa-verse.pages.dev/history.html) |
| 署名、原始链接与许可 / Credits, original links and terms | [来源账本 / Source ledger](https://naiwa-verse.pages.dev/collect.html) · [SOURCES.md](https://github.com/Nailong-Studio/NaiWa-Verse/blob/main/docs/SOURCES.md) |

给 Agent 查资料时，先按关键词或编号查找，再打开条目核对作者、原始链接和单项许可。引用时附上编号和条目链接，例如 [NW-1-037](https://naiwa-verse.pages.dev/work.html?id=NW-1-037)。需要复用或分发时，查看同名 `.txt` 登记卡和原作者的使用条件。许可不明时只保留链接。

NaiWa-Verse is an external, fan-run reference archive. This project links to the archive without importing its collection or relicensing its entries. Search by keyword or ID. Cite the entry number and URL. Before reusing a file, check its matching `.txt` record, credit the creator and verify the original terms. If the terms are unclear, share the link alone.

## Project files

| File or path | Source and processing |
|---|---|
| `assets/milkyfrog-v2.png` | Default V2, identical to `assets/gallery/C.png` and `assets/idle/outward.png`. The remaster adds consistent colors across nine motions, a planted forward laugh, an eyelid transition and small outward circles. It preserves the 16 gaze directions. |
| `assets/idle/` | Four complete sheets and comparison animations. The [HD branch](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/idle) contains the motion source and individual frames. |
| `assets/sprite-manifest.json` | Project-generated metadata, dimensions, observed timings, checksums. |
| `assets/brand/` | The maintainer supplied the transparent eye mark from the project's generated eye art. The light and dark wordmarks set it as the letter o. |
| `assets/preview/showcase-*` | Four 2.5-second slides rendered from the C movement files with the eye mark. See [build notes](showcase.md). |
| `assets/preview/smooth-grid-*-25fps-*.webp` | A C-only grid of 25 fps motion, using full cycles over 4.48 seconds. |
| `assets/preview/*.gif` | Client-timing previews derived from the corresponding sheet. Older checksummed files remain available in the archive. |
| `community/actions/cxw745/idle/` | The active six frames of each existing C idle option, with exact PNG strips and lossless animated WebP previews. |
| [C-25fps](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/C-25fps) | C poses, fixed framing and RIFE 4.26 frame interpolation. Model weights and third-party model code are separate dependencies. |
| `assets/preview/gaze-directions.png`, `character-views.png` | Project-generated contact sheets of exact current cells; no new visual source. |
| `assets/design/body-proportion-study.png` | Project-created generated four-choice body-form study, earlier revision 03; not a 3D mesh. |
| `assets/design/crawl-side-study.png` | Earlier revision 04 project-created low-crawl posture comparison. |
| `assets/design/laugh-storyboard.png` | Earlier iteration of project-created exaggerated laugh key poses. |
| `assets/design/review-pose-options.png` | Project-created unused result-inspection proposals. |
| `assets/design/long-laugh-concept.gif` | Project-created alternative longer laugh concept preview; not a runtime row. |
| `assets/history/rev06-unified-proportions.png` | Project's earlier validated V2 sheet. |
| `assets/history/rev08-before-swap.png` | Project's V2 sheet immediately before swapping hover and result artwork. |
| `assets/history/swap-frame-comparison.png` | Project-generated revision 09 frame strip with timing labels. |
| `variants/` | Four curated complete V2 alternative compilations of project-created artwork; GIF previews and manifest. No downloaded source images. |
| `tools/build_preview.py` | New standalone preview generator for this repository. |
| `README*.md`, `docs/`, `CHANGELOG.md`, `preview/` | New project documentation and static gallery; not official client code. |

No original external references, private chat transcripts, user identifiers beyond the intended repository URL, API keys, proprietary client code, or hidden tool logs are included. The project names and state IDs describe an interoperability convention, not ownership of the application software. 
