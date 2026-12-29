# 用 Petdex 连接其他 Agent

[中文首页](../README.md) · [English](#english) · [Petdex 官方仓库](https://github.com/crafter-station/petdex)

Petdex 桌面端可以用一个独立窗口显示奶蛙。连接 Agent 后，工作、等待输入和完成等事件会带动动作。Dot 头像仍由原客户端管理。

## Mac 上确认的范围

按 [desktop-v0.10.0](https://github.com/crafter-station/petdex/releases/tag/desktop-v0.10.0) 的 macOS 设置页和连接代码核对。

| Agent | 该版本的连接开关 |
|---|---|
| Claude Code、Codex、Gemini CLI、OpenCode、Hermes | 可连接 |
| Qoder、Kimi Code、CodeBuddy、Oh My Pi、DeepSeek | 列入设置，连接开关未开放 |

连接会写入所选 Agent 的配置或插件目录。由设备所有者决定启用哪些连接。桌宠本身无需读取任何 API 密钥。其他 Agent 是否可接入，以对应的 Petdex 版本和扩展接口为准。

## 本地文件

Mac 版会在 `~/.petdex/pets/` 和 `~/.codex/pets/` 下按子目录发现宠物。奶蛙可使用独立目录 `~/.petdex/pets/milkyfrog-naiwa/`，包含下面两个文件。

- `spritesheet.webp` 来自 [C 版安装图](../assets/milkyfrog-v2.png) 的无损 WebP 转码，保留 1536 × 2288、透明度、8 列 11 行。整张图只有一帧。请勿把动图放在这里。
- `pet.json` 记录名称和格子尺寸。下面是本地 Mac 读取器用到的字段。

```json
{
  "name": "MilkyFrog 奶蛙",
  "frameWidth": 192,
  "frameHeight": 208,
  "grid": { "cols": 8, "rows": 11 }
}
```

在 Petdex 设置的 Pets 中选择奶蛙，再按需在 Agents 中连接。公开投稿是独立操作，本地使用无需把奶蛙发布到公共图库。

**验证范围**　C 版 PNG 无损转为 WebP 后，解码的 RGBA 逐像素一致。该版本的核心定义九个动作，额外两行视线和 Dot 头像不在这项验证内。尚未在 Petdex 里运行实际会话。安装或投稿前请先了解[许可范围](../LICENSE-ASSETS.md)。

## English

Petdex can show MilkyFrog in its own desktop window and react to events such as working, waiting for input and completion. Dot stays under the original client’s control.

For the [macOS v0.10.0 release](https://github.com/crafter-station/petdex/releases/tag/desktop-v0.10.0), the settings UI and hook installer enable connections to Claude Code, Codex, Gemini CLI, OpenCode and Hermes. Qoder, Kimi Code, CodeBuddy, Oh My Pi and DeepSeek appear in the settings metadata with the hook toggle disabled. Connecting can write to the selected agent’s configuration or plugin directory. Get the device owner’s approval first.

The Mac client scans `~/.petdex/pets/` and `~/.codex/pets/`. A local MilkyFrog directory can hold the `pet.json` above and a single lossless `spritesheet.webp` converted from the [C sheet](../assets/milkyfrog-v2.png). Preserve all 1536 × 2288 pixels. Select the pet under Pets and choose integrations under Agents. Local use does not require a public catalog submission.

The WebP round trip preserved every decoded RGBA pixel. The core defines nine motion states. This check does not establish support for the two extra gaze rows or the Dot avatar. A live session in Petdex has not been tested. Review [rights and limits](../LICENSE-ASSETS.md) before use or distribution.

## 核对依据 / Sources

- [macOS settings and connection flags](https://github.com/crafter-station/petdex/blob/desktop-v0.10.0/crates/petdex-macos/Sources/PetdexMacOS/PetdexSettingsStore.swift#L98-L107)
- [Agent hook installer](https://github.com/crafter-station/petdex/blob/desktop-v0.10.0/crates/petdex-core/src/hook_installer.rs#L636-L666)
- [Local discovery and file names](https://github.com/crafter-station/petdex/blob/desktop-v0.10.0/crates/petdex-macos/Sources/PetdexMacOS/PetSpriteAtlas.swift#L185-L246)
- [Grid detection](https://github.com/crafter-station/petdex/blob/desktop-v0.10.0/crates/petdex-macos/Sources/PetdexMacOS/PetSpriteAtlas.swift#L82-L145)
- [State rows and frame durations](https://github.com/crafter-station/petdex/blob/desktop-v0.10.0/crates/petdex-core/src/animation.rs#L112-L167)
