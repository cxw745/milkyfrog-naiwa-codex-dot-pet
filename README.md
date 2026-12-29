<div align="center">

# MilkyFrog 奶蛙 · Codex Dot & Pet

**奶家人，来领你工位上的奶蛙！**

AI 在干活，它在托腮；鼠标靠近，它就笑；<br>
任务搞定，它笑得往后仰。<br>
不催进度，只陪你把今天的事情慢慢做好。

<img src="assets/preview/hero-four-screen-af66ca7d.gif" alt="默认 C 向外揉肚 · 九个动作总览、移动、互动与工作" width="900">

**[安装与选款](#安装)　·　[可选动作库](#可选动作库)　·　[目录](#目录)　·　[九动作总图 ↗](assets/gallery/all-abc.png)　·　[English](README.en.md)**

**[下载默认 C · 向外小圈](assets/milkyfrog-v2.png)**　·　[看完整待机](assets/preview/idle.gif)　·　[非商业同人作品，许可范围](#声明与许可)

</div>

## 安装

<div align="center">
<img src="assets/gallery/choose-abc.gif" width="720" alt="每屏一个动作，从左到右同步对比 A、B、C">

**[九动作总图 ↗](assets/gallery/all-abc.png)**　·　[统一配色与四种待机](#统一配色与四种待机)　·　[完整循环](#动作对比)　·　[复制安装指令](#安装指令)

</div>

**直接复制[安装指令](#安装指令)即可选择首屏的 C 版。** 想换动作或先看对比，只改第一行即可。

| 选择 | 画面 | 直接下载 |
|---|---|---|
| **A · 原定稿修订版** | 保留早期比例，更新了低头和托腮 | [A.png](assets/gallery/A.png) |
| **B · 高清版** | 新版造型和动作 | [B.png](assets/gallery/B.png) |
| **C · 高清重制（默认）** | 九种动作统一配色，空闲时双手向外轻揉肚子，工作时托腮思考 | [C.png](assets/gallery/C.png) |

### 统一配色与四种待机

**最右侧的向外版就是默认 C。** 双手先下再上，轻轻画一个小圈。闭眼比上一版提前 0.66 秒，手势和 6.6 秒的循环时长保持不变。四款只在待机动作上有区别。

![抱肚、向内、交替、向外，按 Mac 客户端六帧时序播放](assets/idle/choices.gif)

| 选项 | 按画面左右看手势 | 完整安装图 |
|---|---|---|
| 抱肚 | 双手轻放在肚子上 | [hold.png](assets/idle/hold.png) |
| 向内 | 先上再下，右手逆时针、左手顺时针 | [inward.png](assets/idle/inward.png) |
| 交替 | 一只手向上时，另一只手向下 | [alternate.png](assets/idle/alternate.png) |
| **向外（默认 C）** | 先下再上，右手顺时针、左手逆时针 | [outward.png](assets/idle/outward.png) |

[手部特写与配色对比](#待机与配色对比) · [文件校验](assets/idle/SHA256SUMS) · [高清帧与源码](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/idle)

### 安装指令

复制给支持自定义 Pets 的 Dot。只想启用一处时，把第一行改成“仅桌宠”或“仅 Dot”。想比较其他动作，可以写 `我的选择：先看对比`。

```text
我的选择：C，统一配色、双手向外轻揉肚子，桌宠和 Dot 都启用
请帮我安装 MilkyFrog 奶蛙，仅供个人非商业使用。
仓库：https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet
如果我还没选，请展示 README 的 A/B/C 对比和四种统一配色待机，等我选择。
如果我已经指定版本或动作，请直接准备预览，不要重复询问。

从 https://raw.githubusercontent.com/cxw745/milkyfrog-naiwa-codex-dot-pet/main/assets/ 下载素材。
A、B、C 分别用 gallery/A.png、gallery/B.png、gallery/C.png，核对 gallery/SHA256SUMS。
默认版、C 和向外版是同一张图。选默认版时下载 milkyfrog-v2.png，核对 sprite-manifest.json。
选“统一配色”时直接下载对应的完整 PNG，核对 idle/SHA256SUMS。
抱肚用 idle/hold.png，向内用 idle/inward.png，交替用 idle/alternate.png，向外用 idle/outward.png。
只指定统一配色时使用向外版。只需下载所选的一张图，混搭除外。
混搭时以我指定的版本为底，只替换指定动作的整行，保留中性格和 16 个视线方向。
若选择不明确，请先问我。不要把 GIF 或宣传图当成安装图。

用官方 Pets 工具验证最终透明 PNG（1536×2288，8 列 11 行，每格 192×208）。
展示动作预览、各行来源，并说明将新建还是更新哪只奶蛙。
确认我希望启用桌宠、Dot 还是两者，说明共用同一只奶蛙时素材也会同步。
等我同意后再保存，更新时保留原宠物 ID。不要改客户端或其他宠物。
最后核对选中状态。若工具不支持某一步，请说明并把 PNG 交给我。
```

例如，第一行写 `我的选择：以 B 为主，俯笑用 C，仰笑用 A，桌宠和 Dot 都启用`。Dot 只使用待机和托腮，两个笑的变化只在桌宠里可见。

## 一起给奶蛙加动作

奶家人，你家蛙还会啥？欢迎把自制动作分享给大家。**只做一个动作也能投稿**，比如把挥手换成比耶，其余八个动作和视线照旧。

1. Fork 仓库，在 [community/actions/](community/actions/) 下新建 `你的GitHub用户名/状态名/动作名/`，例如 `momo/waving/peace-sign/`。
2. 放入透明 PNG 单帧（每张 **192 × 208**，从 `01.png` 连续编号）、循环预览 `preview.webp` 或 `preview.gif`，再附一份 `README.md` 说明作者、来源、基于哪一版和改了什么。高清源帧可另放 `hd/`。
3. 对 `main` 发起 Pull Request，贴上动图。保留原版文件，按现有状态提交。挥手需要 4 帧，其他动作见[九种动作帧数和投稿示例](community/actions/)。

**复制给 Agent**　请读仓库的 community/actions/README.md，按我指定的动作准备透明逐帧图、循环预览和投稿说明。检查尺寸、帧数和循环衔接，先让我看效果，保留默认奶蛙。

## 目录

| 想看什么 | 直接前往 |
|---|---|
| 换个动作 | [默认九动作](#九种桌宠动作) · [可选动作库](#可选动作库) · [投稿](#一起给奶蛙加动作) · [动作清单](community/actions/index.json) |
| 选款与安装 | [三款轮播](#安装) · [九动作总图](assets/gallery/all-abc.png) · [复制指令](#安装指令) · [默认 PNG](assets/milkyfrog-v2.png) |
| 待机与配色 | [四种待机下载](#统一配色与四种待机) · [手部特写、脚踝与九动作配色](#待机与配色对比) |
| 动作与触发 | [九种动作](#九种桌宠动作) · [分动作对比](#动作对比) · [比例测试与混搭](#对比测试) · [桌宠与 Dot](#桌宠和-dot-区别) · [16 种视线](#16-个视线方向) |
| 高清素材 | [高清轮播](#高清动画) · [11 组动画与关键帧](#每秒-25-帧的制作素材) · [设计档案](#角色设计档案) · [高清设计稿](#高清设计稿) |
| 扩展与历史 | [跳跃与笑姿变体](#挑一个你喜欢的奶蛙) · [奶氏家族](#这个工位的奶蛙和奶氏家族) · [历史归档](#历史版本) · [更新记录](CHANGELOG.md) |
| 制作与使用 | [生成预览](#验证与再生成演示素材) · [规格](docs/design.md) · [校验值](assets/gallery/SHA256SUMS) · [许可](#声明与许可) |

## 九种桌宠动作

<div align="center">
<img src="assets/preview/actions-zh-af66ca7d.gif" alt="C 版九种动作" width="820">
</div>

[单独查看九种动作总览动图](assets/preview/actions-zh-af66ca7d.gif) · [原版宣传动图](assets/preview/hero.gif)

这些 GIF 按观察到的 Mac 客户端逐帧时长独立循环；它们是素材演示，而不是客户端实录。推荐版悬停俯身捧腹大笑，完成时持续仰笑；保留原有客户端触发规则，不修改客户端。

### 九宫格流畅演示

盯着正中间那只看。它笑弯了腰，右下角那只已经笑得仰过去了。

<div align="center">
<img src="assets/preview/smooth-grid-zh-25fps.webp" alt="奶蛙九种动作同步循环，25 帧每秒" width="680">
</div>

[打开高清动图](assets/preview/smooth-grid-zh-25fps.webp) · 每秒 25 帧，4.48 秒一轮。九格都能播完整套动作。安装后的节奏见上方客户端帧时演示。

## 可选动作库

想让奶蛙在任务完成时蹲下比耶，还是等你输入时表演猫式梳洗？先看下面的循环，再把喜欢的文件名告诉 Agent。

**每格是一项可选动作。** 点击动图看逐帧素材，点文件名取透明 PNG。状态名决定何时触发，25 fps 链接打开流畅演示。首批动作以高清正面原画做二维改编，保留默认 C 版供随时换回。

> 请以 cxw745/milkyfrog-naiwa-codex-dot-pet 的默认 C 为底，在 community/actions/index.json 查找 peace-squat.png。按条目中的 state 和 assets/sprite-manifest.json 只替换有效帧，保留其他动作、中性格和视线。先验证整张 PNG 并展示预览，等我确认再启用。

同一状态一次选一个，多个状态可以混搭。Dot 只使用 `idle` 和 `running`。动作条和单帧 PNG 都需要合入完整安装图。[投稿指南](community/actions/) · [制作方法](tools/moves/) · [更多历史变体](#挑一个你喜欢的奶蛙)

<!-- BEGIN ACTION GALLERY -->
<table>
<tr>
<td align="center" width="25%"><a href="community/actions/cxw745/review/peace-squat/"><img src="community/actions/cxw745/review/peace-squat/preview.webp" width="192" alt="M字蹲吐舌比耶"></a><br><b>M字蹲吐舌比耶</b><br><a href="community/actions/cxw745/review/peace-squat/peace-squat.png"><code>peace-squat.png</code></a><br><a href="community/actions/cxw745/review/peace-squat/">review</a> · <a href="community/actions/cxw745/review/peace-squat/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/failed/shock/"><img src="community/actions/cxw745/failed/shock/preview.webp" width="192" alt="抱头惊讶"></a><br><b>抱头惊讶</b><br><a href="community/actions/cxw745/failed/shock/shock.png"><code>shock.png</code></a><br><a href="community/actions/cxw745/failed/shock/">failed</a> · <a href="community/actions/cxw745/failed/shock/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/waiting/groom/"><img src="community/actions/cxw745/waiting/groom/preview.webp" width="192" alt="猫式梳洗"></a><br><b>猫式梳洗</b><br><a href="community/actions/cxw745/waiting/groom/groom.png"><code>groom.png</code></a><br><a href="community/actions/cxw745/waiting/groom/">waiting</a> · <a href="community/actions/cxw745/waiting/groom/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/jumping/pogo/"><img src="community/actions/cxw745/jumping/pogo/preview.webp" width="192" alt="单脚蹦"></a><br><b>单脚蹦</b><br><a href="community/actions/cxw745/jumping/pogo/pogo.png"><code>pogo.png</code></a><br><a href="community/actions/cxw745/jumping/pogo/">jumping</a> · <a href="community/actions/cxw745/jumping/pogo/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
</tr>
<tr>
<td align="center" width="25%"><a href="community/actions/cxw745/review/shadow/"><img src="community/actions/cxw745/review/shadow/preview.webp" width="192" alt="影流之主"></a><br><b>影流之主</b><br><a href="community/actions/cxw745/review/shadow/shadow.png"><code>shadow.png</code></a><br><a href="community/actions/cxw745/review/shadow/">review</a> · <a href="community/actions/cxw745/review/shadow/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/running/dribble/"><img src="community/actions/cxw745/running/dribble/preview.webp" width="192" alt="胯下运球"></a><br><b>胯下运球</b><br><a href="community/actions/cxw745/running/dribble/dribble.png"><code>dribble.png</code></a><br><a href="community/actions/cxw745/running/dribble/">running</a> · <a href="community/actions/cxw745/running/dribble/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/jumping/bump/"><img src="community/actions/cxw745/jumping/bump/preview.webp" width="192" alt="铁山靠"></a><br><b>铁山靠</b><br><a href="community/actions/cxw745/jumping/bump/bump.png"><code>bump.png</code></a><br><a href="community/actions/cxw745/jumping/bump/">jumping</a> · <a href="community/actions/cxw745/jumping/bump/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/review/kick/"><img src="community/actions/cxw745/review/kick/preview.webp" width="192" alt="浪子踢球"></a><br><b>浪子踢球</b><br><a href="community/actions/cxw745/review/kick/kick.png"><code>kick.png</code></a><br><a href="community/actions/cxw745/review/kick/">review</a> · <a href="community/actions/cxw745/review/kick/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
</tr>
<tr>
<td align="center" width="25%"><a href="community/actions/cxw745/failed/shake/"><img src="community/actions/cxw745/failed/shake/preview.webp" width="192" alt="狗熊哆嗦毛"></a><br><b>狗熊哆嗦毛</b><br><a href="community/actions/cxw745/failed/shake/shake.png"><code>shake.png</code></a><br><a href="community/actions/cxw745/failed/shake/">failed</a> · <a href="community/actions/cxw745/failed/shake/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/waiting/dodge/"><img src="community/actions/cxw745/waiting/dodge/preview.webp" width="192" alt="闪身步"></a><br><b>闪身步</b><br><a href="community/actions/cxw745/waiting/dodge/dodge.png"><code>dodge.png</code></a><br><a href="community/actions/cxw745/waiting/dodge/">waiting</a> · <a href="community/actions/cxw745/waiting/dodge/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/review/cossack/"><img src="community/actions/cxw745/review/cossack/preview.webp" width="192" alt="交叉抱臂蹲踢"></a><br><b>交叉抱臂蹲踢</b><br><a href="community/actions/cxw745/review/cossack/cossack.png"><code>cossack.png</code></a><br><a href="community/actions/cxw745/review/cossack/">review</a> · <a href="community/actions/cxw745/review/cossack/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/review/sway/"><img src="community/actions/cxw745/review/sway/preview.webp" width="192" alt="摇头晃脑"></a><br><b>摇头晃脑</b><br><a href="community/actions/cxw745/review/sway/sway.png"><code>sway.png</code></a><br><a href="community/actions/cxw745/review/sway/">review</a> · <a href="community/actions/cxw745/review/sway/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
</tr>
<tr>
<td align="center" width="25%"><a href="community/actions/cxw745/idle/tea/"><img src="community/actions/cxw745/idle/tea/preview.webp" width="192" alt="喝口热茶"></a><br><b>喝口热茶</b><br><a href="community/actions/cxw745/idle/tea/tea.png"><code>tea.png</code></a><br><a href="community/actions/cxw745/idle/tea/">idle</a> · <a href="community/actions/cxw745/idle/tea/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/waiting/watch/"><img src="community/actions/cxw745/waiting/watch/preview.webp" width="192" alt="看表催更"></a><br><b>看表催更</b><br><a href="community/actions/cxw745/waiting/watch/watch.png"><code>watch.png</code></a><br><a href="community/actions/cxw745/waiting/watch/">waiting</a> · <a href="community/actions/cxw745/waiting/watch/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/idle/stretch/"><img src="community/actions/cxw745/idle/stretch/preview.webp" width="192" alt="伸个懒腰"></a><br><b>伸个懒腰</b><br><a href="community/actions/cxw745/idle/stretch/stretch.png"><code>stretch.png</code></a><br><a href="community/actions/cxw745/idle/stretch/">idle</a> · <a href="community/actions/cxw745/idle/stretch/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/running/type/"><img src="community/actions/cxw745/running/type/preview.webp" width="192" alt="键盘冒火"></a><br><b>键盘冒火</b><br><a href="community/actions/cxw745/running/type/type.png"><code>type.png</code></a><br><a href="community/actions/cxw745/running/type/">running</a> · <a href="community/actions/cxw745/running/type/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
</tr>
<tr>
<td align="center" width="25%"><a href="community/actions/cxw745/running/phone/"><img src="community/actions/cxw745/running/phone/preview.webp" width="192" alt="摸鱼刷手机"></a><br><b>摸鱼刷手机</b><br><a href="community/actions/cxw745/running/phone/phone.png"><code>phone.png</code></a><br><a href="community/actions/cxw745/running/phone/">running</a> · <a href="community/actions/cxw745/running/phone/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/review/clap/"><img src="community/actions/cxw745/review/clap/preview.webp" width="192" alt="啪啪鼓掌"></a><br><b>啪啪鼓掌</b><br><a href="community/actions/cxw745/review/clap/clap.png"><code>clap.png</code></a><br><a href="community/actions/cxw745/review/clap/">review</a> · <a href="community/actions/cxw745/review/clap/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/waving/heart/"><img src="community/actions/cxw745/waving/heart/preview.webp" width="192" alt="双手送心"></a><br><b>双手送心</b><br><a href="community/actions/cxw745/waving/heart/heart.png"><code>heart.png</code></a><br><a href="community/actions/cxw745/waving/heart/">waving</a> · <a href="community/actions/cxw745/waving/heart/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/failed/peek/"><img src="community/actions/cxw745/failed/peek/preview.webp" width="192" alt="捂眼偷看"></a><br><b>捂眼偷看</b><br><a href="community/actions/cxw745/failed/peek/peek.png"><code>peek.png</code></a><br><a href="community/actions/cxw745/failed/peek/">failed</a> · <a href="community/actions/cxw745/failed/peek/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
</tr>
<tr>
<td align="center" width="25%"><a href="community/actions/cxw745/waving/point/"><img src="community/actions/cxw745/waving/point/preview.webp" width="192" alt="灵光一闪"></a><br><b>灵光一闪</b><br><a href="community/actions/cxw745/waving/point/point.png"><code>point.png</code></a><br><a href="community/actions/cxw745/waving/point/">waving</a> · <a href="community/actions/cxw745/waving/point/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/running-left/glide/"><img src="community/actions/cxw745/running-left/glide/preview.webp" width="192" alt="太空滑步"></a><br><b>太空滑步</b><br><a href="community/actions/cxw745/running-left/glide/glide.png"><code>glide.png</code></a><br><a href="community/actions/cxw745/running-left/glide/">running-left</a> · <a href="community/actions/cxw745/running-left/glide/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/waiting/signal/"><img src="community/actions/cxw745/waiting/signal/preview.webp" width="192" alt="搜索信号"></a><br><b>搜索信号</b><br><a href="community/actions/cxw745/waiting/signal/signal.png"><code>signal.png</code></a><br><a href="community/actions/cxw745/waiting/signal/">waiting</a> · <a href="community/actions/cxw745/waiting/signal/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/failed/flag/"><img src="community/actions/cxw745/failed/flag/preview.webp" width="192" alt="举旗投降"></a><br><b>举旗投降</b><br><a href="community/actions/cxw745/failed/flag/flag.png"><code>flag.png</code></a><br><a href="community/actions/cxw745/failed/flag/">failed</a> · <a href="community/actions/cxw745/failed/flag/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
</tr>
<tr>
<td align="center" width="25%"><a href="community/actions/cxw745/jumping/football/"><img src="community/actions/cxw745/jumping/football/preview.webp" width="192" alt="大力抽射"></a><br><b>大力抽射</b><br><a href="community/actions/cxw745/jumping/football/football.png"><code>football.png</code></a><br><a href="community/actions/cxw745/jumping/football/">jumping</a> · <a href="community/actions/cxw745/jumping/football/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/running/headphones/"><img src="community/actions/cxw745/running/headphones/preview.webp" width="192" alt="耳机蹦迪"></a><br><b>耳机蹦迪</b><br><a href="community/actions/cxw745/running/headphones/headphones.png"><code>headphones.png</code></a><br><a href="community/actions/cxw745/running/headphones/">running</a> · <a href="community/actions/cxw745/running/headphones/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/idle/nap/"><img src="community/actions/cxw745/idle/nap/preview.webp" width="192" alt="工位打盹"></a><br><b>工位打盹</b><br><a href="community/actions/cxw745/idle/nap/nap.png"><code>nap.png</code></a><br><a href="community/actions/cxw745/idle/nap/">idle</a> · <a href="community/actions/cxw745/idle/nap/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
<td align="center" width="25%"><a href="community/actions/cxw745/waving/salute/"><img src="community/actions/cxw745/waving/salute/preview.webp" width="192" alt="收到敬礼"></a><br><b>收到敬礼</b><br><a href="community/actions/cxw745/waving/salute/salute.png"><code>salute.png</code></a><br><a href="community/actions/cxw745/waving/salute/">waving</a> · <a href="community/actions/cxw745/waving/salute/smooth.webp">25 fps</a><br><sub>@cxw745</sub></td>
</tr>
</table>
<!-- END ACTION GALLERY -->

## 动作对比

[↑ 目录](#目录) · [安装](#安装指令) · [对比测试](#对比测试) · [总图 ↗](assets/gallery/all-abc.png)

每一行从左到右都是 **A 原定稿修订版 · B 高清版 · C 高清重制**。同一行同步播放，第 1 行展示 6.6 秒的完整待机循环。

| 桌宠触发 | A　·　B　·　C |
|---|---|
| 01 空闲 | ![站立待机，C 版双手向外揉肚](assets/gallery/idle.gif) |
| 02 向右移动 | ![向右爬行](assets/gallery/running-right.gif) |
| 03 向左移动 | ![向左爬行](assets/gallery/running-left.gif) |
| 04 首次唤醒 | ![挥手](assets/gallery/waving.gif) |
| 05 鼠标悬停 | ![俯身捧腹笑](assets/gallery/jumping.gif) |
| 06 任务失败 | ![双手垂下，慢慢低头](assets/gallery/failed.gif) |
| 07 等待输入 | ![摊手等待](assets/gallery/waiting.gif) |
| 08 执行任务 | ![托腮思考](assets/gallery/running.gif) |
| 09 结果就绪 | ![仰头大笑](assets/gallery/review.gif) |

### 对比测试

以安装图每格内透明度超过 125/255 的像素计算角色高度。范围表示一轮中最矮和最高的姿势，单位为像素。

| 动作 | A | B | C | 看哪里 |
|---|---:|---:|---:|---|
| 待机 | 162–163 | 167–168 | 162 | C 的六帧高度一致，双手轻轻画圈 |
| 俯笑 | 122–136 | 137–146 | 122–136 | A 和 C 五帧的高度逐帧一致 |
| 仰笑 | 161–165 | 167–168 | 161–165 | A 和 C 六帧的高度逐帧一致 |

三套图都包含 57 个动作帧、16 个方向和 1 个中性格。举例来说，选 B 作底，俯笑用 C，仰笑用 A，对应九行 `BBBBCBBBA`。

在 [高清素材库的 choices 目录](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/choices) 用 Python 和 Pillow 可自行导出。下面的命令只生成新文件。

```bash
python mix.py BBBBCBBBA my-frog.png
```

## 待机与配色对比

[↑ 目录](#目录) · [选待机](#统一配色与四种待机) · [安装指令](#安装指令)

**手部特写**　从左到右依次为向内、交替、向外。Mac 客户端每轮 6.6 秒，用六帧转一圈。

![三种摸肚子的手指与手腕](assets/idle/hands.gif)

**连续动作预览**　每秒 25 帧，双手转两圈。安装后的节奏以上方六帧版为准。

![向内、交替、向外的连续预览](assets/idle/smooth.gif)

**九种动作校色**　左边固定为站立参照，中间是原 C，右边是统一配色版。

![九种动作颜色比较](assets/idle/colors.gif)

**俯笑脚踝**　保留弯膝起伏，五帧的脚掌位置固定。

![脚踝调整前后](assets/idle/ankles.gif)

## 高清动画

[↑ 目录](#目录) · [三款轮播](#安装) · [制作素材](#每秒-25-帧的制作素材)

### B · 高清版

![B 高清版四屏轮播](assets/gallery/hero-four-screen-c28d58a5-2500.gif)

### C · 高清重制

![C 高清重制四屏轮播](assets/preview/hero-four-screen-af66ca7d.gif)

### 每秒 25 帧的制作素材

下方是高清动画的缩小预览。最后两段是额外的待机练习。客户端使用上方对比表中的动作节奏。

| 抱肚眨眼 | 向右爬行 | 向左爬行 |
|---|---|---|
| ![抱肚](assets/gallery/A01.gif) | ![右爬](assets/gallery/A02.gif) | ![左爬](assets/gallery/A03.gif) |
| **挥手** | **弯腰笑** | **沮丧** |
| ![挥手](assets/gallery/A04.gif) | ![弯腰笑](assets/gallery/A05.gif) | ![沮丧](assets/gallery/A06.gif) |
| **摊手** | **托腮眨眼** | **仰头笑** |
| ![摊手](assets/gallery/A07.gif) | ![托腮](assets/gallery/A08.gif) | ![仰头笑](assets/gallery/A09.gif) |
| **待机练习 1** | **待机练习 2** | **待机定稿原画** |
| ![待机一](assets/gallery/A10.gif) | ![待机二](assets/gallery/A11.gif) | <img src="assets/gallery/idle-approved-5f0d5878.png" alt="抱肚站姿原画" width="200"> |

![制作素材的 74 张关键帧](assets/gallery/keyframes.png)

[13 张透明原画](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/stills) · [原尺寸 GIF](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/gif) · [透明 WebP](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/webp) · [445 张逐帧图](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/frames) · [C 的 57 帧和源码](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets)

## 挑一个你喜欢的奶蛙

[↑ 目录](#目录) · [经典快乐跳](#经典快乐跳) · [见面笑，成功跳](#见面笑成功跳) · [突然笑崩](#突然笑崩) · [独立表情俯笑](#独立表情俯笑)

除了默认的双大笑版本，还提供经典跳跃、见面笑成功跳、突然笑崩和独立表情俯笑四套完整备选。每一套都可单独下载安装。

[四种备选的动态对比与下载](variants/README.md) · [本地可交互预览](preview/index.html)

### 经典快乐跳

悬停跳跃、完成前俯后仰大笑

<div align="center">
<img src="variants/previews/classic-jump-hover.gif" width="190" alt="Hover"> <img src="variants/previews/classic-jump-result.gif" width="190" alt="Result">
</div>

[下载该完整精灵图](variants/classic-jump.png)

### 见面笑，成功跳

悬停原版前俯后仰笑、完成开心跳跃

<div align="center">
<img src="variants/previews/laugh-jump-hover.gif" width="190" alt="Hover"> <img src="variants/previews/laugh-jump-result.gif" width="190" alt="Result">
</div>

[下载该完整精灵图](variants/laugh-jump.png)

### 突然笑崩

悬停由站立突然弯腰大笑、完成仰笑

<div align="center">
<img src="variants/previews/burst-laugh-hover.gif" width="190" alt="Hover"> <img src="variants/previews/burst-laugh-result.gif" width="190" alt="Result">
</div>

[下载该完整精灵图](variants/burst-laugh.png)

### 独立表情俯笑

悬停五张独立绘制的笑姿、完成仰笑

<div align="center">
<img src="variants/previews/expressive-laugh-hover.gif" width="190" alt="Hover"> <img src="variants/previews/expressive-laugh-result.gif" width="190" alt="Result">
</div>

[下载该完整精灵图](variants/expressive-laugh.png)



## 这个工位的奶蛙，和奶氏家族

一只蛙也可以有很多种可爱。奶家人的创作社区中，还有小奶蛙（幼态奶蛙）、奶蛋、奶鼠、奶狗、奶豆等角色；也有十二生肖、十二星座和字母主题的同人变体。我们也想把这份有趣带到开发者和研究者的日常工位。

- [Naiwa Hub：小奶蛙与相关角色](https://naiwahub.com/zh/series/little-naiwa)
- [奶蛙网站：奶氏家族与社区](https://milkyfrog.com/)
- [凤凰网刊载的社区变体介绍](https://biz.ifeng.com/c/8y84B2gXF7C)

<div align="center">
<img src="assets/preview/community-inspirations.png" width="820" alt="Nai family community inspirations">
</div>

这些是社区创作与灵感来源，**本仓库当前只提供这里展示的奶蛙精灵图**，未包含其他角色、生肖系列或外部网站原图。将来是否制作更多角色，取决于创作需求和权利许可。

## 桌宠和 Dot 区别

[↑ 目录](#目录) · [视线](#16-个视线方向) · [安装](#安装指令)

已核对 macOS Codex 26.1218.51550 的自定义宠物映射。桌宠可触发九行，Dot 头像只使用第 1、8 行。

### ① 桌宠（九种动作）

| 行 | 官方状态 | 触发（Mac 桌宠观察） | 奶蛙画面 | 帧数 | 单轮 |
|---:|---|---|---|---:|---:|
| 1 | `idle` | 空闲 | 双手向外揉肚、眨眼 | 6 | 6.60s |
| 2 | `running-right` | 向右移动 | 向右爬 | 8 | 1.06s |
| 3 | `running-left` | 向左移动 | 向左爬 | 8 | 1.06s |
| 4 | `waving` | 首次唤醒 | 挥手 | 4 | 0.70s |
| 5 | `jumping` | 鼠标悬停 | **捧腹大笑** | 5 | 0.84s |
| 6 | `failed` | 任务失败提示 | 低头沮丧 | 8 | 1.22s |
| 7 | `waiting` | 等待输入 | 等待回复 | 6 | 1.01s |
| 8 | `running` | 执行任务 | 持续托腮思考 | 6 | 0.82s |
| 9 | `review` | 成功提示 / 未读结果 | **仰身大笑** | 6 | 1.03s |

### ② Dot（两种动作）

| 新建对话 | 正在搜索、生成 | 完成后 |
|---|---|---|
| ![待机](assets/preview/idle.gif) | ![托腮](assets/preview/running.gif) | ![回到待机](assets/preview/idle.gif) |

| 触发场景（Mac Dot） | 官方状态 | 奶蛙画面 | 素材行 | 单轮 |
|---|---|---|---:|---:|
| 空闲、新建对话 | `idle` | 双手向外揉肚、眨眼 | 1 | 6.60s |
| 工作、搜索、生成、思考 | `running` | 持续托腮思考 | 8 | 0.82s |
| 等待输入、完成、暂停、失败 | `idle` | 回到向外揉肚待机 | 1 | 6.60s |

两处宠物选择可分别设置，但使用同一自定义宠物时会共享同一张精灵图。Dot 头像只映射两种动作；桌宠映射九种。Android、iOS、网页以及未来版本的具体行为未验证。

## 16 个视线方向

<div align="center">
<img src="assets/preview/gaze-directions.png" alt="V2 十六视线方向" width="760">
<br>
<img src="assets/preview/gaze-directions-af66ca7d.gif" alt="视线方向循环演示" width="220">
</div>

客户端切换到悬停等不使用视线帧的状态时，角色可能突然回正。这属于客户端状态切换限制，并非素材可以完全消除的问题；不需要修改客户端。

## 角色设计档案

[↑ 目录](#目录) · [高清设计稿](#高清设计稿) · [爬行](#低姿爬行设计) · [笑姿](#原版大笑关键姿势) · [历史版本](#历史版本)

### 最终精灵图（9动作与16个视线方向）

<div align="center"><img src="assets/preview/final-atlas-af66ca7d.png" alt="当前 C 版安装图" width="820"></div>

[下载原始透明PNG](assets/milkyfrog-v2.png)



<div align="center">
<img src="assets/preview/character-views.png" alt="正向／两侧爬行比例" width="720">
</div>

### 高清设计稿

体型参照下方体型探索图右上角的②号抱肚站姿。看不同动作时，可以对照圆腹、背部弧线和脚掌支点。

![抱肚待机、正面、侧面与背面](assets/gallery/hd-views-2edf334f.png)
![左右爬行](assets/gallery/hd-crawl-bfd5e213.png)
![托腮、沮丧、俯笑与仰笑](assets/gallery/hd-emotions-1b6c8bc8.png)
![挥手、摊手和闭眼](assets/gallery/hd-gestures-95b7d7f0.png)

- [角色体型与早期设计稿](assets/design/body-proportion-study.png)
- [左右爬行比例设计](assets/design/crawl-side-study.png)
- [大笑关键姿态设计](assets/design/laugh-storyboard.png)
- [五种未采用的检查动作](assets/design/review-pose-options.png)
- [长节奏大笑概念动图](assets/design/long-laugh-concept.gif)
- [素材规格、来源与使用边界](docs/design.md)
- [版本迭代与对比](CHANGELOG.md)

### 体型探索 · 最终选择②

<div align="center"><img src="assets/design/body-proportion-study.png" alt="体型探索 · 最终选择②" width="760"></div>

[查看原图](assets/design/body-proportion-study.png)

### 低姿爬行设计

<div align="center"><img src="assets/design/crawl-side-study.png" alt="低姿爬行设计" width="760"></div>

[查看原图](assets/design/crawl-side-study.png)

### 原版大笑关键姿势

<div align="center"><img src="assets/design/laugh-storyboard.png" alt="原版大笑关键姿势" width="760"></div>

[查看原图](assets/design/laugh-storyboard.png)

### 检查结果历史备选

<div align="center"><img src="assets/design/review-pose-options.png" alt="检查结果历史备选" width="760"></div>

[查看原图](assets/design/review-pose-options.png)

### 完整前俯后仰大笑（历史概念）

<div align="center"><img src="assets/design/long-laugh-concept.gif" alt="完整前俯后仰大笑（历史概念）" width="760"></div>

[查看原图](assets/design/long-laugh-concept.gif)

### 此前悬停与完成动作互换记录

<div align="center"><img src="assets/history/swap-frame-comparison.png" alt="此前悬停与完成动作互换记录" width="760"></div>

[查看原图](assets/history/swap-frame-comparison.png)

### 历史版本

- 向外小圈，原眨眼时机 · [上一版 C](assets/history/C-638569fb.png) · [轮播](assets/preview/hero-four-screen-638569fb.gif)
- 原配色与抱肚待机 · [早期 C](assets/history/C-132a5bf5.png) · [轮播](assets/preview/hero-four-screen-132a5bf5.gif) · [57 张高清原帧](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/archive/C-132a5bf5)

[↑ 目录](#目录) · [旧 C 安装图](assets/history/C-b2e02dd5.png) · [旧 C 轮播](assets/gallery/hero-four-screen-b2e02dd5-2500.gif) · [旧 C 逐帧素材与源码](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/archive/C-b2e02dd5) · [此前默认版](assets/history/default-b1946985.png)

| 06 · 统一比例 | 08 · 交换前 | 09 · 笑与跳互换 | 10 · 双大笑 |
|---|---|---|---|
| ![06](assets/history/rev06-unified-proportions.png) | ![08](assets/history/rev08-before-swap.png) | ![09](assets/history/rev09-laugh-jump.png) | ![10](assets/history/rev10-double-laugh.png) |

![早期宣传动图](assets/history/hero-classic.gif)

这里展示的是二维透明精灵图与设计稿。背面图供造型参考，未提供可编辑的三维模型。

## 验证与再生成演示素材

需要 Python 3 与 Pillow，仅用于重建本仓库的 GIF，不用于安装宠物：

```bash
python -m pip install pillow
python tools/build_preview.py
```

[格式清单](assets/sprite-manifest.json) 记录了九行有效帧数、透明留白、视线帧布局及发布图 SHA-256。脚本会检查精灵图尺寸与帧布局；安装时仍以对应客户端的官方 Pets 验证结果为准。

## 声明与许可

[↑ 目录](#目录) · [返回安装](#安装)

这是独立的非官方、非商业同人素材项目，与奶蛙、奶龙及 OpenAI 等相关权利人无隶属、授权或背书关系。Codex、ChatGPT 与 Dot 名称仅用于说明兼容用途。

- 本项目中维护者有权授权的动画编排、生成式设计及文档等贡献，以 [CC BY-NC-SA 4.0 国际许可](https://creativecommons.org/licenses/by-nc-sa/4.0/) 公开分享：署名、非商业使用、改编后按相同或兼容许可分享。原角色及相关商标和其他第三方权利不在本授权范围内。
- [2026 年 12 月 16 日公开报道](https://static.cdsb.com/micropub/Articles/202612/8d17eef29fd12c580d9efda424e91251.html)载有奶龙 IP 方面针对商业化运营行为的声明，并区分了网友个人非商业二创；[奶蛙网站的公司介绍](https://milkyfrog.com/company)亦说明欢迎非商业二创。上述公开说明并不构成本项目获得全面授权的证明。
- 素材仅包含本项目产生、编排和处理的生成式视觉资产，不分发外部原始参考图。参见 [资产来源](docs/provenance.md) 与 [许可和权利边界](LICENSE-ASSETS.md)。
- 仓库内独立预览生成和展示代码也按上述非商业许可分享，仅供配套演示。CC 许可并非推荐的软件许可，本仓库不宣称为 OSI 定义的开源软件。
