# 奶蛙安装说明 · Installation guide

[中文首页](../README.md) · [English](#english) · [投稿目录](../community/actions/)

在 Codex 里使用奶蛙，请按下文安装。要让 Claude Code 等多个 Agent 共用一只独立桌宠，请看 [Petdex 连接指南](petdex.md)。

给支持自定义 Pets 的 Agent 使用。目标是安装用户指定的奶蛙，保留已有身份、其他宠物和客户端。此说明适用于个人非商业使用。

## 选择文件

已指定版本就按指定版本准备。只说“默认”或“统一配色”时使用 C。用户想先挑选时，展示[三版动作对比](../archive/README.md#三个版本逐项比较)和下方四种待机。遇到同名宠物或动作，先确认具体对象。

![站立抱肚、向内揉、交替揉和向外揉，最右是默认 C / Hold, inward, alternating and outward circles. Default C is on the right.](../assets/preview/idle-choices-a53feeeb.webp)

相对路径从本仓库的 [assets](../assets/) 开始。按同一个 Git 提交获取素材和清单。默认只取一套安装图，混搭时再取额外动作。

| 选择 / Choice | 安装图 / Installable file | 校验 / Verify |
|---|---|---|
| 默认 C / Default C | [milkyfrog-v2.png](../assets/milkyfrog-v2.png) | [sprite-manifest.json](../assets/sprite-manifest.json) 中的 `sha256` |
| 原定稿修订 A、早期高清 B、高清重制 C | [A.png](../assets/gallery/A.png) · [B.png](../assets/gallery/B.png) · [C.png](../assets/gallery/C.png) | [gallery/SHA256SUMS](../assets/gallery/SHA256SUMS) |
| 抱肚、向内、交替、向外 | [hold](../assets/idle/hold.png) · [inward](../assets/idle/inward.png) · [alternate](../assets/idle/alternate.png) · [outward](../assets/idle/outward.png) | [idle/SHA256SUMS](../assets/idle/SHA256SUMS) |

默认图、`gallery/C.png` 和 `idle/outward.png` 字节相同。只安装透明 PNG。动图、宣传图和白底总览供预览。

## 安装与验收

1. 用官方 Pets 工具列出已有宠物并确认目标。已有同一只奶蛙时记录原 ID、当前选择和原图，先备份。
2. 核对下载文件的 SHA-256。用官方 Pets 工具验证最终安装图。图像为 1536 × 2288 RGBA，8 列 11 行，每格 192 × 208。前九行有效帧数依次为 6、8、8、4、5、8、6、6、6。保留第 1 行第 7 格中性视线和最后 16 个视线格。
3. 展示用户所选版本的待机、悬停、工作、结果动图和改过的状态。说明新建还是更新、启用桌宠或 Dot，或两处都启用。两处使用同一只奶蛙时共享图像。当前观察到的 Mac Dot 只用 `idle` 与 `running`。
4. 用户看过并明确同意后，通过官方 Pets 上传流程新建或更新。更新已有奶蛙时沿用原 ID，只更新用户指定字段。不要改客户端文件、签名、其他宠物或缓存。
5. 核对返回的 ID 和选中状态。必要时回读线上安装图，对解码后的 RGBA 做逐像素比较，服务可能重新编码 PNG。对无法执行的步骤说明原因，交付 PNG 和预览，勿声称已启用未验证的界面。

## 单独换一个动作

从仓库根目录运行，需要 Python 3.10 及以上和 Pillow 11.3 至 13。结果保存在新文件里。已有同名文件时请改用新路径。工具只生成 PNG 和 WebP，不连接账号。用官方 Pets 验证整张图后再安装。

```bash
python3 tools/equip.py --base C --source B --state review --out my-laugh.png
python3 tools/equip.py --base C --action inward --state idle --out my-idle.png
python3 tools/equip.py --base C --action 闪身步 --state running-left --out my-step.png
python3 tools/equip.py --base C --action squat-kick --state review --out my-kick.png
python3 tools/equip.py --base C --source classic-jump --state jumping --out my-jump.png
```

- 第一条只换结果时的仰笑。第二条把向外揉换成向内揉。已有自选安装图时，`--base` 可以是它的本地路径。
- 第三条把向左移动换成[闪身步](../community/actions/cxw745/running-left/flash-step/)。第四条选[俄罗斯蹲踢](../community/actions/cxw745/running/squat-kick/)的六格适配版，任务完成时播放。11 个新动作都提供 4、5、6、8 格四种长度。
- 第五条从[历史变体](../archive/variants/)提取经典跳跃，只替换鼠标悬停时的动作。其他历史版本可用[清单](../archive/variants/manifest.json)里的 `id`，脚本会先核对对应安装图的校验值。
- `--action` 接受[动作清单](../community/actions/index.json)中的中文名、英文名、短名、动作条文件名或完整目录。例如 `向内揉肚`、`"Inward circles"`、`inward` 和 `inward.png` 指向同一套手势。遇到重名请用完整目录。省略 `--state` 时沿用建议状态。
- 只替换目标状态的有效格。不同状态需要的帧数不同时，取投稿目录中预先制作的 `fits/帧数.png`。缺少对应文件就先做适配预览，不能截掉动作或改变状态数。
- 适配到 Dot 时只选 `idle` 或 `running`。例如把原来的思考换掉时选 `running`。桌宠的悬停状态 ID 是 `jumping`，默认画面是捧腹笑。

## English

Use the instructions below for Codex. To share a separate floating pet across agents, see the [Petdex guide](petdex.md#english).

Use this guide with an agent that supports custom Pets. Preserve the existing identity, client and other pets. Use the selected edition, defaulting to C for “default” or “matched colors.” To help someone choose, show the [three editions](../archive/README.en.md#compare-the-three-editions) and [four idle options](../assets/preview/idle-choices-a53feeeb.webp). Resolve ambiguous pet or move names before proceeding.

1. List pets with the official tools. Back up an existing MilkyFrog and record its ID and selection. Use the file table above to download the chosen sheet and its checksum from the same revision. Default C, `gallery/C.png` and `idle/outward.png` are identical.
2. Check SHA-256, then validate the final transparent PNG with the official Pets validator. The sheet is 1536 × 2288 with 8 columns and 11 rows of 192 × 208 cells. The nine actions use 6, 8, 8, 4, 5, 8, 6, 6 and 6 cells. Preserve row 1 column 7 and the last sixteen gaze frames.
3. Preview idle, hover, work, result and any customized rows. Identify the target pet and the requested surfaces. The same pet shares its art across desktop and Dot. Mac Dot was observed using `idle` and `running`.
4. Wait for approval before saving. Use the official upload flow to create or update. Retain the pet ID when updating and preserve all unrelated fields and pets. Leave the client and its cache untouched.
5. Check the ID and active selection. Compare decoded RGBA on readback if needed because a service may re-encode the PNG. Explain any unsupported steps and provide the sheet and preview. Report only the surfaces you verified.

### Swap a single move

For an earlier jump or laugh, pass the ID from the [variant manifest](../archive/variants/manifest.json) to `--source`. The last example restores the classic jump on hover, checks the archived sheet and keeps C’s other actions and gaze poses.

Run the [commands above](#单独换一个动作) from the repository root with Python 3.10+ and Pillow 11.3–13. They demonstrate the B result laugh, inward circles at rest, a [side step](../community/actions/cxw745/running-left/flash-step/) for left travel and a [squat kick](../community/actions/cxw745/running/squat-kick/) on completion. Each writes a new sheet and a WebP preview without contacting an account. A local sheet path also works for `--base`.

Use a Chinese or English title, slug, strip filename or full directory from the [index](../community/actions/index.json) with `--action`. For example, `"Inward circles"`, `向内揉肚`, `inward` and `inward.png` select the same gesture. Specify a directory when names collide. Omit `--state` to keep the suggested state. A target with a different frame count needs an authored `fits/<count>.png` strip. Preserve all other cells. Validate the result with official Pets tools before installing. For Dot, target only `idle` or `running`.
