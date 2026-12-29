# 早期宣传图工具 / Legacy preview tools

[当前奶眼版的制作方法 / Current artwork](../../docs/showcase.md) · [已发布的旧图 / Earlier previews](../showcase/) · [原始脚本 / Original sources](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/af491665050ce9ea4d7ee2e48037ae3c2251d8e5/tools)

这些工具用当前安装图重现早期排版。需要 Python、Pillow 和中文字体。在仓库根目录执行，每次选择一个全新输出目录。清单副本也会保存在输出目录中。要取当时发布的成品，请直接下载[旧轮播](../showcase/classic/)或[版本存档](../releases/)。

These tools render the earlier layouts with the current sheet. Run from the repository root with Python, Pillow and a CJK font. Pick a fresh output path. The generated metadata stays with the preview files. For the original artwork, use the archive links above.

```sh
OUT="$HOME/MilkyFrog-legacy"
python3 archive/tools/build_preview.py "$OUT/previews"
python3 archive/tools/build_carousel.py "$OUT/carousel"
python3 archive/tools/build_readme_gallery.py "$OUT/gallery" "$OUT/previews" "$OUT/carousel"
```

16 秒版按原调色板缩成 10 秒，四屏各取前 2.5 秒。The optional converter takes the first 2.5 seconds of each four-second slide.

```sh
python3 archive/tools/short_carousel.py \
  archive/releases/original-b1946985/hero-four-screen-b1946985.gif \
  "$OUT/short.gif"
```
