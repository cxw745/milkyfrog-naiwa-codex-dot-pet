# 视觉素材与轮播 · Brand and motion previews

[中文首页](../README.md) · [English home](../README.en.md)

| 素材 / Artwork | 位置 / Files |
|---|---|
| 奶眼 / Eye | [透明原图 · 1254 × 1254](../assets/brand/milky-eye.png) |
| 字标 / Wordmark | [浅色背景 · Light](../assets/brand/wordmark-light.png) · [深色背景 · Dark](../assets/brand/wordmark-dark.png) |
| 四屏白底轮播 / Four slides | [1440 × 1000 WebP](../assets/preview/showcase-372d78a2.webp) · [1008 × 700 GIF](../assets/preview/showcase-8de06d3c.gif) · [1440 × 1000 GIF](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/blob/hd-assets/choices/assets/preview/showcase-6a463e39.gif) |
| 旧版轮播 / Earlier slides | [原 C](../assets/preview/hero-four-screen-af66ca7d.gif) · [经典版](../assets/history/hero-classic.gif) |

轮播按九动作总览、日常与移动、互动与情绪、工作与结果依次展示。每屏 2500 毫秒，四屏共 10 秒。各动作在屏内完成整数次循环，实际客户端使用[独立时序](../assets/sprite-manifest.json)。

The sequence covers all nine actions, then movement, reactions and work. Each slide lasts 2.5 seconds. The loops fit complete cycles into each slide. See the [manifest](../assets/sprite-manifest.json) for the separate client timing.

## 重建轮播 / Rebuild the carousel

需要两个分支的完整目录、macOS、Swift、AppKit 和 Pillow 12 或 13。请从 main 的根目录运行。HD 指向 hd-assets 分支的目录，OUT 指向一个新的输出目录。

Use full checkouts of both branches, macOS, Swift, AppKit and Pillow 12 or 13. From the root of main, set HD to the hd-assets checkout and choose a new output directory.

```bash
HD=/path/to/hd-assets
OUT=/path/to/new-preview
mkdir "$OUT"
swiftc -j 1 tools/Showcase.swift -o "$OUT/showcase"
python3 tools/render_showcase.py "$OUT/showcase" "$HD" "$OUT"
python3 tools/showcase_gif.py "$OUT"/showcase-*.webp --width 1008
```

生成器把 57 张高清姿势逐格缩小，与安装图核对。输出目录含四张分屏、两种透明字标和动图。编码后会回读时长和分屏边界。WebP 文件名含内容哈希。发布 GIF 时同样用内容哈希命名，并在两份 README 里更新路径。

The tool reduces each of the 57 HD poses and checks it against its installed cell. It exports four stills, two transparent wordmarks and the loop, then checks slide boundaries and duration. The WebP name contains a content hash. Use a content hash for the published GIF as well and update both READMEs.

[高清动画生成 / Generate HD frames](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/C-25fps) · [设计 / Design](design.md) · [素材来源 / Provenance](provenance.md)
