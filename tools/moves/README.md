# 动作制作 · Making the moves

[动作库 / Library](../../README.md#可选动作库) · [清单 / Index](../../community/actions/index.json) · [投稿 / Contribute](../../community/actions/)

这些可选动作使用[高清正面原画](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/blob/hd-assets/stills/NW_S02_设定_正面.png)的面部，身体和四肢以二维曲线和渐变绘制。手、脚、肩、膝分别控制。它们是同人动作改编，和默认 C 的角度、材质有差异。

The optional set uses the face from the HD front portrait, with separately animated limbs, body contours and gradient shading. These are stylized 2D interpretations. The angle and shading differ from default C.

## 选动作 · Use a move

1. 从 [index.json](../../community/actions/index.json) 查作者、动作目录和状态。下载该目录从 01.png 开始的有编号 PNG，或者取同名动作条。
2. 复制[默认 C](../../assets/milkyfrog-v2.png)，根据 [manifest](../../assets/sprite-manifest.json) 找到对应状态的行号。左上角坐标为 x = 0，y = (行号 − 1) × 208。用替换模式填入有效帧的整个矩形，透明区域也要替换。不要覆盖行尾的保留格。
3. 验证其他区域像素未变，播放两轮并用官方 Pets 检查。先在副本中预览，确认后再安装。

Find a move in the index. Copy default C and replace only the active cells of the matching state using the numbered PNGs or the strip. Start at x = 0, y = (row − 1) × 208 and replace the full rectangle including transparent pixels. Preserve trailing cells and verify every other pixel. Preview two cycles and check with the official Pets tool before applying.

## 重新导出 · Rebuild

macOS 需要 Apple Command Line Tools、Python 3 和 libwebp。把 hd-assets 分支放在相邻目录 milkyhd。以下命令在仓库根目录执行，输出到独立目录。删除命令末尾的动作名可导出全部条目。

On macOS, use Apple Command Line Tools, Python 3 and libwebp. Place the hd-assets checkout in the sibling milkyhd directory. Run from the main checkout. Omit the trailing move names to export the complete collection to a fresh directory.

```sh
mkdir -p build
clang++ -std=c++17 -O2 tools/moves/render.cpp \
  -framework CoreGraphics -framework CoreFoundation -framework ImageIO \
  -o build/render
export WEBP_LIBRARY="$(brew --prefix webp)/lib/libwebp.dylib"
python3 tools/moves/export.py build/render \
  ../milkyhd/stills/NW_S02_*.png build/candidates peace-squat shake
```

[动作表](catalog.tsv) 第一列对应 [poses.hpp](poses.hpp) 的编号。预览按客户端时长播放，高清单帧为 768 × 832。另附的 smooth.webp 每轮 32 帧，每帧 40 毫秒。动作名和状态映射独立于客户端配置。

The first catalog column is the pose ID. Previews follow the client frame timing. Individual HD frames are 768 × 832. The optional smooth demo has 32 frames of 40 ms per loop.

### 动作灵感 · Motion references

[闪身步、狗熊哆嗦毛、浪子踢球](https://www.bilibili.com/video/BV1hWh26wE3f/) · [影流舞步](https://www.bilibili.com/video/BV1Qt411T7VS/) · [蹲踢](https://www.bilibili.com/video/BV1fZ4y1U7zt/)

参考动作名称、姿势与节奏，不含外部视频帧或音乐。/ Gesture interpretations only. No third-party footage or music is included.
