# 用 Petdex 让多个 Agent 共用一只奶蛙

[中文首页](../README.md#petdex) · [English](#english) · [Petdex v0.10.0 下载](https://github.com/crafter-station/petdex/releases/tag/desktop-v0.10.0) · [奶蛙 C 版文件](../assets/petdex/milkyfrog-naiwa/)

如果只用 Codex 桌宠或 Dot，按[原安装说明](install.md)操作即可。想把不同 Agent 的提醒汇集到一只奶蛙上，可以在 Mac 上打开 Petdex。它有自己的桌宠窗口，Codex 里的头像和宠物选择保持不变。两边都开启桌宠时，桌面可能同时显示两只。

## 在 Mac 上连接

1. 下载 [Petdex 桌面版](https://github.com/crafter-station/petdex/releases/tag/desktop-v0.10.0)。Apple 芯片选 `Petdex-arm64.dmg`，Intel 选 `Petdex-x64.dmg`。
2. 将 [milkyfrog-naiwa](../assets/petdex/milkyfrog-naiwa/) 整个文件夹放到 `~/.petdex/pets/` 下。里面只有 [pet.json](../assets/petdex/milkyfrog-naiwa/pet.json) 和 [spritesheet.webp](../assets/petdex/milkyfrog-naiwa/spritesheet.webp)。若有同名目录，先保留原件，给新目录换个名字。
3. 打开 Petdex 设置，进入 **Installed → Reload Pets**，选择 **MilkyFrog 奶蛙**。未显示时点击 **Open Folder**，核对两份文件是否直接放在同一个宠物目录中。
4. 进入 **Coding Agents → Rescan**，只对需要的 Agent 点 **Connect**。连接会写入下表中的配置或插件。已有自定义通知时，先备份并核对是否冲突。取消连接用同一处的 **Disconnect**。
5. 想同时看各会话的提醒，在 **Appearance → Bubbles** 打开 **Speech bubbles** 和 **Stack all active sessions**。检查 **Coding Agents** 显示 **Hook Server Running**，再用一项正常任务验证提醒。

本地使用无需把奶蛙上传到 Petdex 公共图库。让 Agent 协助时，可复制[首页的指令](../README.md#petdex)。只处理指定的连接，不改变其他 Agent、原有宠物或 Dot 的设置。

## 各 Agent 上报什么

以下是 macOS 版 v0.10.0 的连接器设置。应用能显示哪些动作，还取决于每个 Agent 发送了哪些事件。

| Agent | 连接器上报的事件 | 配置或插件位置 |
|---|---|---|
| <img src="icons/petdex/codex.png" width="20" alt="Codex"> Codex | 完成通知。仅靠这项配置无法判断是否正在工作 | `~/.codex/config.toml` 中的 `notify` |
| <img src="icons/petdex/claude-code.png" width="20" alt="Claude Code"> Claude Code | 提交提示、停止、通知，分别对应工作、完成、等待输入 | `~/.claude/settings.json` |
| <img src="icons/petdex/gemini.png" width="20" alt="Gemini CLI"> Gemini CLI | 开始、结束、通知，分别对应工作、完成、等待输入 | `~/.gemini/settings.json` |
| <picture><source media="(prefers-color-scheme: dark)" srcset="icons/petdex/opencode-dark.png"><img src="icons/petdex/opencode-light.png" width="20" alt="OpenCode"></picture> OpenCode | 会话空闲、错误、权限更新，分别对应完成、失败、等待输入 | `~/.config/opencode/plugins/petdex-hook.js` |
| <img src="icons/petdex/hermes.png" width="20" alt="Hermes"> Hermes | 转发调用方传入的状态，省略状态时默认为工作中 | `~/.hermes/hooks/petdex-hook.sh` |

同一时刻，奶蛙优先显示仍然有效的最高优先级状态。举例来说，Gemini CLI 正在工作时，Claude Code 若发来等待输入的通知，奶蛙就会从托腮切换到摊手。任务进度以各 Agent 的会话为准。

| 1 · 等待输入 | 2 · 失败 | 3 · 工作中 | 4 · 完成 | 5 · 空闲 |
|:---:|:---:|:---:|:---:|:---:|
| ![摊手 / Open palms](../assets/preview/waiting.gif) | ![低头 / Head down](../assets/preview/failed.gif) | ![托腮 / Chin rest](../assets/preview/running.gif) | ![仰笑 / Head-back laugh](../assets/preview/review.gif) | ![揉肚 / Belly rub](../assets/preview/idle.gif) |
| `waiting` | `failed` | `running` | `review` | `idle` |

以上动图展示默认 C 的姿势。Petdex 控制播放节奏。该版本在设置中也列出了 Qoder、Kimi Code、CodeBuddy、Oh My Pi 和 DeepSeek，尚未提供连接开关。

## 已验证的范围

随附的 WebP 是[默认 C 安装图](../assets/milkyfrog-v2.png)的无损转码，保持单张透明图、1536 × 2288 像素、8 列 × 11 行，每格 192 × 208。所有像素的 RGBA 都与原图一致，包括完全透明的区域。用上游 macOS 读取器加载这份目录，核对了显示名称、网格和 74 个有效格。

Petdex 核心定义九行动作。文件保留中性格和 16 个视线格，尚未验证 Petdex 的视线跟随或多 Agent 实时联动。Dot 仍由 Codex 管理。[许可范围](../LICENSE-ASSETS.md)

## English

[Return to the example prompt](../README.en.md#petdex) · [Download Petdex v0.10.0](https://github.com/crafter-station/petdex/releases/tag/desktop-v0.10.0) · [Get MilkyFrog C](../assets/petdex/milkyfrog-naiwa/)

For Codex desktop or Dot alone, use the [standard guide](install.md#english). Petdex opens its own floating window and brings updates from several agents to one pet. Codex manages Dot separately. Leaving both desktop pets on can show two frogs.

### Connect on Mac

1. Choose `Petdex-arm64.dmg` for Apple silicon or `Petdex-x64.dmg` for Intel.
2. Copy the [milkyfrog-naiwa folder](../assets/petdex/milkyfrog-naiwa/) into `~/.petdex/pets/`. Keep [pet.json](../assets/petdex/milkyfrog-naiwa/pet.json) and [spritesheet.webp](../assets/petdex/milkyfrog-naiwa/spritesheet.webp) together. If that folder already exists, give the new copy a different name.
3. In Petdex settings, choose **Installed → Reload Pets**, then **MilkyFrog 奶蛙**. If it is missing, use **Open Folder** to check the layout.
4. Under **Coding Agents → Rescan**, select **Connect** for each agent you want. This writes the configuration or plugin files in the [table above](#各-agent-上报什么). Back up existing custom notifications and check for conflicts first. Use **Disconnect** to remove a connection.
5. To see several sessions, enable **Speech bubbles** and **Stack all active sessions** under **Appearance → Bubbles**. Check for **Hook Server Running** under **Coding Agents**, then try a normal task.

Local use requires no public catalog submission. When an agent helps with setup, have it list the requested changes first. Keep other agents, pets and Dot settings intact.

### Events and verification

The macOS v0.10.0 Codex connector configures completion notifications only. Claude Code and Gemini CLI report work, completion and notifications. OpenCode maps idle, error and permission events to completion, failure and input requests. Hermes forwards the supplied status and defaults to running. Qoder, Kimi Code, CodeBuddy, Oh My Pi and DeepSeek have no connection toggle in this version.

The highest-priority live status sets the pose. The [five previews](#各-agent-上报什么) show open palms for input, head down for failure, chin rest for work, a head-back laugh on completion and a belly rub at idle, in that order. Petdex controls the timing. Check individual sessions for progress.

We verified all RGBA pixels against the [C PNG](../assets/milkyfrog-v2.png) and used the upstream Mac loader to read the name, the 8 × 11 grid and all 74 occupied cells. The single 1536 × 2288 WebP retains the neutral cell and 16 gaze poses. Petdex defines nine action rows. Gaze tracking and live multi-agent sessions have not been tested. [Terms](../LICENSE-ASSETS.md#english)

## 依据与图标 / Sources and icons

- [Mac settings and enabled agents](https://github.com/crafter-station/petdex/blob/desktop-v0.10.0/crates/petdex-macos/Sources/PetdexMacOS/PetdexSettingsStore.swift#L98-L107) · [Settings controls](https://github.com/crafter-station/petdex/blob/desktop-v0.10.0/crates/petdex-macos/Sources/PetdexMacOS/PetdexSettingsView.swift#L1404-L1442)
- [Codex and OpenCode](https://github.com/crafter-station/petdex/blob/desktop-v0.10.0/crates/petdex-core/src/hook_installer.rs#L416-L501) · [Hermes](https://github.com/crafter-station/petdex/blob/desktop-v0.10.0/crates/petdex-core/src/hook_installer.rs#L522-L544) · [Claude Code and Gemini](https://github.com/crafter-station/petdex/blob/desktop-v0.10.0/crates/petdex-core/src/hook_installer.rs#L636-L666)
- [Status priority and pose mapping](https://github.com/crafter-station/petdex/blob/desktop-v0.10.0/crates/petdex-core/src/attention.rs#L49-L67) · [Concurrent sessions](https://github.com/crafter-station/petdex/blob/desktop-v0.10.0/crates/petdex-core/src/attention.rs#L187-L195)
- [Pet discovery](https://github.com/crafter-station/petdex/blob/desktop-v0.10.0/crates/petdex-macos/Sources/PetdexMacOS/PetSpriteAtlas.swift#L185-L246) · [Grid detection](https://github.com/crafter-station/petdex/blob/desktop-v0.10.0/crates/petdex-macos/Sources/PetdexMacOS/PetSpriteAtlas.swift#L82-L121) · [Animation rows](https://github.com/crafter-station/petdex/blob/desktop-v0.10.0/crates/petdex-core/src/animation.rs#L112-L167)
- [Petdex 标志 / Mark](https://github.com/crafter-station/petdex/blob/desktop-v0.10.0/public/brand/petdex-mark.svg) · [Agent 图标 / Icons](https://github.com/crafter-station/petdex/tree/desktop-v0.10.0/crates/petdex-macos/Sources/PetdexMacOS/Resources/agents) · [上游 MIT 许可 / Upstream notice](icons/petdex/LICENSE)

图标只用于标识各产品，商标归各自权利人。Icons identify the products. Trademarks belong to their respective owners.
