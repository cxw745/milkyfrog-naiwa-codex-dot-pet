# 奶蛙 C · 25 fps / Motion library

[素材库 / Home](../README.md) · [安装图 / Installable PNG](../choices/C.png) · [时序 / Timeline](motion.csv) · [原始姿势 / Source poses](../client-keys/)

每个动作都从默认 C 的对应姿势开始。57 张 768 × 832 透明原帧按固定区域等比取景，再用 RIFE 生成过渡。九组共 333 帧，每帧 40 毫秒。站姿画布为 1024 × 1536，爬行画布为 1536 × 1024。这些尺寸是输出画幅，原画分辨率为 768 × 832。

Each loop uses the matching C poses. Fixed framing preserves the relative size and position of the character. RIFE fills the intervals between the 57 source poses. The nine clips contain 333 frames at 40 ms each. Originals measure 768 × 832. Output canvases measure 1024 × 1536 for upright actions and 1536 × 1024 for crawling.

| 动作 / Action | 单帧 / Still | 关键帧 / Keys | 全部帧 / PNGs | 片长 / Duration | 循环 / Loops |
|---|---|---:|---:|---:|---|
| 揉肚子 · Belly rub | [PNG](stills/NW_A01_向外揉肚.png) | [6](keys/NW_A01_向外揉肚/) | [40](frames/NW_A01_向外揉肚/) | 1.60 s | [WebP](webp/NW_A01_向外揉肚.webp) · [GIF](gif/NW_A01_向外揉肚.gif) |
| 向右爬 · Crawl right | [PNG](stills/NW_A02_向右爬行.png) | [8](keys/NW_A02_向右爬行/) | [32](frames/NW_A02_向右爬行/) | 1.28 s | [WebP](webp/NW_A02_向右爬行.webp) · [GIF](gif/NW_A02_向右爬行.gif) |
| 向左爬 · Crawl left | [PNG](stills/NW_A03_向左爬行.png) | [8](keys/NW_A03_向左爬行/) | [32](frames/NW_A03_向左爬行/) | 1.28 s | [WebP](webp/NW_A03_向左爬行.webp) · [GIF](gif/NW_A03_向左爬行.gif) |
| 挥手 · Wave | [PNG](stills/NW_A04_挥手.png) | [4](keys/NW_A04_挥手/) | [28](frames/NW_A04_挥手/) | 1.12 s | [WebP](webp/NW_A04_挥手.webp) · [GIF](gif/NW_A04_挥手.gif) |
| 俯笑 · Belly laugh | [PNG](stills/NW_A05_弯腰笑.png) | [5](keys/NW_A05_弯腰笑/) | [29](frames/NW_A05_弯腰笑/) | 1.16 s | [WebP](webp/NW_A05_弯腰笑.webp) · [GIF](gif/NW_A05_弯腰笑.gif) |
| 沮丧 · Head down | [PNG](stills/NW_A06_沮丧.png) | [8](keys/NW_A06_沮丧/) | [56](frames/NW_A06_沮丧/) | 2.24 s | [WebP](webp/NW_A06_沮丧.webp) · [GIF](gif/NW_A06_沮丧.gif) |
| 摊手 · Open palms | [PNG](stills/NW_A07_摊手.png) | [6](keys/NW_A07_摊手/) | [40](frames/NW_A07_摊手/) | 1.60 s | [WebP](webp/NW_A07_摊手.webp) · [GIF](gif/NW_A07_摊手.gif) |
| 托腮 · Chin rub | [PNG](stills/NW_A08_托腮眨眼.png) | [6](keys/NW_A08_托腮眨眼/) | [40](frames/NW_A08_托腮眨眼/) | 1.60 s | [WebP](webp/NW_A08_托腮眨眼.webp) · [GIF](gif/NW_A08_托腮眨眼.gif) |
| 仰笑 · Head-back laugh | [PNG](stills/NW_A09_仰头笑.png) | [6](keys/NW_A09_仰头笑/) | [36](frames/NW_A09_仰头笑/) | 1.44 s | [WebP](webp/NW_A09_仰头笑.webp) · [GIF](gif/NW_A09_仰头笑.gif) |

## 使用与重建 / Use and rebuild

做视频时，把对应目录的 `000.png` 起始序列以每秒 25 帧导入。制作客户端动作时，使用 [client-keys](../client-keys/) 中的完整 768 × 832 单格，以 4 倍整数缩减到 192 × 208。把上面竖版画布直接缩到客户端格子会改变身材比例。

For video, import the PNG sequence from `000.png` at 25 fps. For the pet, use the full 768 × 832 cells in [client-keys](../client-keys/) and reduce both dimensions by four. Stretching a portrait clip into a desktop cell distorts the proportions.

重建需 Python、Pillow 11.3 或更新版本、NumPy、PyTorch 2.8、FFmpeg 和 [RIFE 作者发布的模型](https://github.com/hzwer/Practical-RIFE)。模型文件及其授权由原作者提供，仓库没有打包模型。将 4.26 版中的 `IFNet_HDv3.py` 和 `flownet.pkl` 放在同一目录。先核对来源，再使用下面的命令。

To rebuild, use Python, Pillow 11.3 or later, NumPy, PyTorch 2.8 and FFmpeg. Obtain the model and its accompanying terms from the [RIFE project](https://github.com/hzwer/Practical-RIFE). Put the verified 4.26 files `IFNet_HDv3.py` and `flownet.pkl` together. Run from the root of this branch and choose an empty output directory. The example renders all nine actions. For one row, use just its number in both commands.

```bash
RIFE=/path/to/rife-4.26
OUT=/path/to/new-output
mkdir "$OUT"
PYTHONPATH="$RIFE" python3 C-25fps/tools/render.py \
  --weights "$RIFE/flownet.pkl" --output "$OUT" 1 2 3 4 5 6 7 8 9
python3 C-25fps/tools/publish.py --output "$OUT" 1 2 3 4 5 6 7 8 9
```

校验会逐帧检查来源、输出尺寸、关键帧、边距和动图时长。只运行部分行时，`motion.csv` 仍列出整套时序。工具版本可能影响编码结果。

The tools check the source cells, output dimensions, key poses, margins and animation timing. The CSV describes all nine timelines even when a subset is rendered. Encoded files can vary across tool versions.

[个人非商业使用与许可边界 / License and third-party rights](../LICENSE-ASSETS.md)
