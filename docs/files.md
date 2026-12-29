# 奶蛙文件索引 / File index

[中文首页](../README.md) · [English home](../README.en.md) · [安装 / Install](install.md) · [投稿 / Contribute](../community/actions/) · [历史归档 / Archive](../archive/)

**装桌宠只需一张[透明 PNG](../assets/milkyfrog-v2.png)。** 做视频、贴纸或修改动作时，再到[高清分支](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets)取单帧。两边的文件都可以单独下载。

For installation, use the [complete transparent sheet](../assets/milkyfrog-v2.png). For videos, stickers or editing, use the [HD library](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets). Files are available individually.

## 安装与换动作 / Install and customize

| 需要什么 / Goal | 文件 / Files | 用途 / Use |
|---|---|---|
| 默认 C / Default | [milkyfrog-v2.png](../assets/milkyfrog-v2.png) · [sprite-manifest.json](../assets/sprite-manifest.json) | 透明安装图、各行时序、SHA-256 / Sheet, timing and checksum |
| 选版本 / Edition | [A · B · C](../assets/gallery/) · [对比 / Compare](../archive/README.md#三个版本逐项比较) | 每张 PNG 都能独立安装 / Complete sheets |
| 选手势 / Idle | [四种待机 / Four idles](../assets/idle/) · [动图 / Preview](../assets/preview/idle-choices-a53feeeb.webp) | 抱肚、向内、交替、向外 / Hold, inward, alternating, outward |
| 只换一行 / One move | [动作目录 / Moves](../community/actions/) · [索引 / JSON](../community/actions/index.json) · [示例 / Commands](install.md#单独换一个动作) | 先看动作名和状态，再取有效帧 / Pick a state and its active cells |
| 旧版跳跃和笑 / Earlier variants | [四套整图 / Four sheets](../archive/variants/) · [清单 / Manifest](../archive/variants/manifest.json) | 可用 `--source classic-jump` 等只取一行 / Select one row by ID |
| 多个 Agent 共用奶蛙 / Share one pet | [Petdex 安装目录 / Pet folder](../assets/petdex/milkyfrog-naiwa/) · [连接指南 / Setup](petdex.md) | Mac 版使用同目录中的 `pet.json` 和 `spritesheet.webp` / Keep both files together on Mac |

默认图、`assets/gallery/C.png` 和 `assets/idle/outward.png` 是同一份文件。只改一行动作时，建议以自己正在用的安装图为 `--base`，保留个人视线与其他选择。

The default, `gallery/C.png` and `idle/outward.png` are identical. Use your own sheet as `--base` to preserve custom gaze poses and other choices.

## 高清帧与展示图 / HD and presentation files

| 内容 / Content | 入口 / Start here |
|---|---|
| 默认 C / Default C | [57 张透明原帧 / Poses](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/client-keys) · [333 张连续帧与成片 / Loops](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/C-25fps) |
| 新增 11 个动作 / Optional moves | [391 张高清帧 / HD frames](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/optional-25fps) · [对应单格 / Matching cells](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/optional-25fps/cells) |
| 奶眼与宣传图 / Identity | [字标 / Logo](../assets/brand/) · [四屏轮播 / Carousel](../assets/preview/showcase-372d78a2.webp) · [制作方法 / Build](showcase.md) |
| 单独预览 / Individual demos | [默认九动作 / Default actions](../assets/preview/actions/) · [动作卡 / Cards](../assets/preview/cards/) · [原 GIF / GIFs](../assets/preview/) |
| 设计与引用 / References | [设计规范 / Design](design.md) · [原始探索图 / Studies](../assets/design/) · [来源与授权 / Sources](provenance.md) |

## 源码与投稿 / Tools and submissions

- [equip.py](../tools/equip.py) 生成新安装图和预览，不连接账号。Build a new sheet and an animated preview locally.
- [action_gallery.py](../tools/action_gallery.py) 验证投稿、生成索引和双语动作表。[GitHub Actions](../.github/workflows/gallery.yml) 在合入后更新。Validate new contributions and regenerate both tables and the JSON index.
- [export_idle.py](../tools/export_idle.py) 从四份完整安装图中导出待机帧，使用 `--out` 指向新目录。Export idle frames to a fresh directory.
- [轮播和动作图 / Artwork tools](showcase.md) 使用 Swift 与 Pillow。[早期工具 / Legacy tools](../archive/tools/)单独保存。

新动作按 `community/actions/<author>/<state>/<slug>/` 命名。用短横线连接英文单词，如 [flash-step](../community/actions/cxw745/running-left/flash-step/)。编号单帧从 `01.png` 开始，动作条与目录同名。请按[投稿指南](../community/actions/README.md)准备预览、双语名称、来源和许可。

Name each move folder after its short ID. Number the PNGs from `01.png` and give the optional strip the same name as the folder. Include a loop, bilingual title, source and license as described in the [submission guide](../community/actions/README.md).

## 旧路径 / Earlier paths

| 以前 / Before | 现在 / Now |
|---|---|
| `ARCHIVE.zh.md` · `ARCHIVE.en.md` | [中文](../archive/README.md) · [English](../archive/README.en.md) |
| `assets/history/` · `variants/` | [各版安装图 / Releases](../archive/releases/) · [动作变体 / Variants](../archive/variants/) |
| 旧版宣传图、设计稿、对照图 / Earlier previews | [Showcase](../archive/showcase/) · [Artwork](../archive/artwork/) · [Comparisons](../archive/comparisons/) |
| 早期高清素材 / Early HD | [动图 / GIFs](../archive/early-hd/) · [原画、帧与视频 / HD originals](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/archive/early-hd) |

整理前的固定版本 / Previous layouts　[main](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/af491665050ce9ea4d7ee2e48037ae3c2251d8e5) · [hd-assets](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/d4edaf7fcaa247611be113d5d00b9293609ff578) · [当前使用条款 / Terms](../LICENSE-ASSETS.md)
