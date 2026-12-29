# 奶蛙 · 九个动作分别选 / Mix nine actions

<img src="assets/preview/showcase-372d78a2.webp" alt="C · 高清重制 / Remaster" width="900">

[高清 GIF / Full GIF](assets/preview/showcase-6a463e39.gif) · [完整动画帧 / 25 fps](../C-25fps/) · [早期轮播 / Previous carousel](assets/preview/hero-four-screen.gif)

**[A 原定稿 / Original](A.png)　·　[B 高清版 / HD](B.png)　·　[C 默认向外小圈 / Default outward](C.png)**

![三版对比 / Compare editions](choose-abc.gif)

[九种动作总图 / All poses](all-abc.png) · [上一版 C / Previous C](../archive/C-638569fb/) · [抱肚 C / Resting C](../archive/C-132a5bf5/) · [早期 C / Early C](../archive/C-b2e02dd5/)
[选择与安装 / Choose and install](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/main#安装) · [连续对比 / All comparisons](compare.gif)

每个动作独立选择，三列使用相同的 Mac 播放时序。C 使用统一配色与向外小圈待机。每屏 2.5 秒，完整待机请看第 1 行。

Pick each row independently. All columns use the same recorded Mac timing. C includes matched colors and small outward belly circles. Each slide lasts 2.5 seconds. Row 1 shows the full idle cycle.

### B · 高清版 / HD edition

<img src="assets/preview/hero-four-screen-c28d58a5-2500.gif" alt="B · 高清版 / HD edition" width="900">

## 自选组合 / Mix your own

[统一配色与四种待机 / Color-matched editions and four idle motions](../idle/)

在此目录用 Python 和 Pillow 运行。示例选用 C 的第 5、7、9 行，其余沿用 B。仅导出 PNG，保留原安装。  
Run here with Python and Pillow. This example takes rows 5, 7 and 9 from C and the rest from B. It exports a new PNG without installing it.

```sh
python mix.py BBBBCBCBC my-frog.png
```

## 桌宠 / Desktop pet

| 触发 / Trigger | A · B · C |
|---|---|
| 01 空闲 / Idle | ![站立待机 / Standing idle](idle.gif) |
| 02 向右 / Move right | ![右爬 / Crawl right](running-right.gif) |
| 03 向左 / Move left | ![左爬 / Crawl left](running-left.gif) |
| 04 唤醒 / Wake | ![挥手 / Wave](waving.gif) |
| 05 悬停 / Hover | ![俯笑 / Belly laugh](jumping.gif) |
| 06 失败 / Failure | ![沮丧 / Sad](failed.gif) |
| 07 等待输入 / Input needed | ![摊手 / Palms up](waiting.gif) |
| 08 工作 / Working | ![托腮 / Chin rest](running.gif) |
| 09 结果就绪 / Result ready | ![仰笑 / Head-back laugh](review.gif) |

## Dot

| 状态 / State | 动作 / Action |
|---|---|
| 空闲 / Idle | 01 向外揉肚 / Outward belly rub (C) |
| 工作、搜索、思考 / Work, search, thinking | 08 托腮 / Chin rest |

## 设计与源码 / Artwork and source

![多视角 / Views](assets/preview/hd-views-2edf334f.png)
![移动 / Movement](assets/preview/hd-crawl-bfd5e213.png)
![表情 / Expressions](assets/preview/hd-emotions-1b6c8bc8.png)
![手势 / Gestures](assets/preview/hd-gestures-95b7d7f0.png)

[57 帧 / HD frames](../client-keys/) · [时序 / Timing](assets/sprite-manifest.json) · [动作 / Motion](tools/motion/) · [许可 / License](../LICENSE-ASSETS.md)

使用 Python 3.11 和 Pillow 从现有帧重建 C 和预览。轮播字体使用 macOS 系统字体或 Linux Noto Sans CJK 与 DejaVu Sans。  
Rebuild C and its previews from the supplied frames using Python 3.11 and Pillow. Use macOS system fonts or Noto Sans CJK and DejaVu Sans on Linux.

```sh
python tools/pack_hd.py ..
python compare.py
python tools/hd_gallery.py ..
```
