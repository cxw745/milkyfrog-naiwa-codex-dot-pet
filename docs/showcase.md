# 视觉素材与轮播 · Brand and motion previews

[中文首页](../README.md) · [English home](../README.en.md)

| 素材 / Artwork | 位置 / Files |
|---|---|
| 奶眼 / Eye | [透明原图 · 1254 × 1254](../assets/brand/milky-eye.png) |
| 字标 / Wordmark | [浅色背景 · Light](../assets/brand/wordmark-light.png) · [深色背景 · Dark](../assets/brand/wordmark-dark.png) |
| 四屏白底轮播 / Four slides | [1440 × 1000 WebP](../assets/preview/showcase-372d78a2.webp) · [1008 × 700 GIF](../assets/preview/showcase-8de06d3c.gif) · [1440 × 1000 GIF](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/blob/hd-assets/choices/assets/preview/showcase-6a463e39.gif) |
| 桌宠和 Dot / Desktop and Dot | [9 个独立动作 / Single actions](../assets/preview/actions/) · [Dot](../assets/preview/dot-states-ca22565c.webp) · [16 个视线方向 / Gaze](../assets/preview/gaze-16-bd45dd0f.webp) |
| 版本差异 / Compare | [两种笑 / Laughter](../assets/preview/laughs-abc-5bb2e611.webp) · [四种待机 / Idle](../assets/preview/idle-choices-a53feeeb.webp) |
| 设计和动作库 / Design and gallery | [站立和爬行 / Poses](../assets/preview/standing-and-crawl-db0ba93a.png) · [九动作流畅版 / Motion](../assets/preview/default-25fps-dd4d0f53.webp) · [可选动作卡 / Cards](../assets/preview/cards/) |
| 旧版轮播 / Earlier slides | [原 C](../archive/releases/c-blink-af66ca7d/hero-four-screen-af66ca7d.gif) · [经典版](../archive/showcase/classic/early-carousel.gif) · [生成脚本 / Legacy tools](../archive/tools/) |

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

## 制作动作图 / Build the other previews

在同一终端中运行下方命令。保留上面的 `HD` 和 `OUT`，其中 `$OUT/guides` 必须是新目录。若只检查排版，可在最后一条生成命令后加 `--samples`，并指定另一处新目录。

Keep the same `HD` and `OUT` variables. The generator creates a new `guides` folder. To export only still samples, choose a different new folder and add `--samples` to the render command.

```bash
swiftc -j 1 tools/Guide.swift -o "$OUT/guide"
python3 tools/render_guides.py "$OUT/guide" "$HD" "$OUT/guides"
python3 tools/action_gallery.py --check
```

| 类型 / Output | 怎么核对 / Verification |
|---|---|
| 单动作、待机对比和动作卡 / Actions, idles and cards | 每轮时长与[对应状态](../assets/sprite-manifest.json)一致。Match each row's recorded cycle length. |
| Dot 和两种笑 / Dot and laughter | 同屏各自播完整轮次。按 20 毫秒对齐换帧时刻。Fit whole cycles to the panel, aligning frame changes to 20 ms. |
| 视线 / Gaze | 逐个显示 16 个原始方向，每格 240 毫秒。Show all 16 original poses at 240 ms per direction. |
| 九宫格 / HD grid | 4.48 秒内覆盖 333 张连续帧。All 333 source frames appear over 4.48 seconds. |

奶眼用于展示图。安装图、透明原帧和历史作品保留原件。发布时把核对过的展示文件放到 [assets/preview](../assets/preview/)，同步更新中英文页面。动作卡文件名取自动作帧和时序的校验值。源帧变化后，图库会自动改用当前动作预览，直到生成新卡片。其他作者的投稿直接使用本人提供的预览和署名。

Use the eye mark on presentation copies. Keep the installation sheet, transparent source frames and historical originals intact. After reviewing the results, publish the new media under [assets/preview](../assets/preview/) and update both languages. A card's filename depends on its source cells and timing. When either changes, the gallery falls back to the move's own preview until a new card is ready. Community entries use their authors' previews and credits.

[高清动画生成 / Generate HD frames](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/C-25fps) · [设计 / Design](design.md) · [素材来源 / Provenance](provenance.md)
