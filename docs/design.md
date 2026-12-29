# MilkyFrog 设计规范 / Design specification

![默认 C 的站姿与左右爬行 / Default C standing and crawling](../assets/preview/standing-and-crawl-db0ba93a.png)

## Identity / 角色识别

使用 C 版的[单格高清原帧](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/client-keys)核对形象。眼睛睁开的站姿取第 1 行第 6 帧。半眨眼是待机动作里的过渡，新增动作的表情按动作需要选择。手臂可对照垂臂、抱肚和摊手三种姿势，核对肩、肘、腕和指尖。低头和蹲姿保持同一画布尺度。

Use the [C source poses](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/client-keys) for identity. Frame 6 of row 1 is the open-eyed standing reference. The half-blink belongs to the idle sequence. Compare the shoulder, elbow, wrist and fingertips with the relaxed, belly-hold and open-palm examples. Keep the same scale for crouching and bending.

默认 C 使用统一配色。待机时双手向外轻揉一圈，画面右手顺时针、左手逆时针。六帧共 6.6 秒，第 7 格保留中性视线。Dot 和桌宠共用一只奶蛙时，空闲动作相同。

Default C uses matched colors. The screen-right hand moves clockwise and the left counterclockwise, starting downward. The six-frame idle lasts 6.6 seconds. Column 7 holds the neutral gaze.

奶黄色身体、浅米色圆腹、绿色眼睛和黄褐色手足组成角色的基本配色。二维原画用柔和的阴影表现身体的弧度。

比例参照体型探索图右上角的②号抱肚站姿。C 版从 A 的 57 张动作帧重制，待机、挥手、沮丧、摊手、托腮共用脚位。两种笑保留原有的起伏和表情。每张高清帧为 768×832，客户端使用 192×208 的格子。

| Element | Direction |
|---|---|
| Shape | Pear-like silhouette, soft belly, upright head, natural hands and feet |
| Material | Pale yellow and warm cream, softly shaded, rounded 3D-like look |
| Expressions | Quiet anticipation, focused thinking, downcast failure, exaggerated laughter |
| Consistency | Keep one character across the states; legs and feet planted except where motion calls for lift |
| Motion | Crawling is low and lateral; thinking holds the chin rather than repeating a hand lift; recommended hover laughter folds forward without straightening; result laughter arches back with subtle breathing |

![Body proportion options](../assets/design/body-proportion-study.png)
*Earlier generated comparison: selected body-proportion option 2.*

![Crawl side profile](../assets/design/crawl-side-study.png)
*Low human-like four-limb crawl, left and right. Not a complete body turnaround.*

![Laugh poses](../assets/design/laugh-storyboard.png)
*Exploratory key poses showing the large backward arch, deep forward bend, breath, and recovery.*

## V2 spritesheet contract / 精灵图规格

- PNG / RGBA transparency
- 1536×2288 px, 8 columns × 11 rows
- Each cell 192×208 px
- Rows 1–9 state animations, valid frame counts: `[6,8,8,4,5,8,6,6,6]`
- Neutral look frame: row 1 / column 7 (one-based), outside idle animation's six frames
- Rows 10–11: 16 gaze poses at 22.5° intervals; these describe directional look poses rather than full-body orthographic angles.
- Remaining unused cells are transparent.
- The 57 C poses measure 768 × 832 each. Five standing actions share foot placement. The five-frame forward laugh and six-frame head-back laugh retain their original timing. The public C sheet uses the restrained gaze set with the original standing pose. Earlier jump and laugh combinations remain selectable.

The [25 fps edition](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet/tree/hd-assets/C-25fps) uses fixed crops and 333 exported frames for video and display. The installable sheet uses the original cells. The wordmark and four-screen layout are documented in [showcase.md](showcase.md).

[Exact metadata and SHA-256](../assets/sprite-manifest.json)

## Playback and compatibility

The state identifier selects an animation row. The artwork is replaceable independently of the identifier: `jumping` can show laughter and `review` can show jumping. The current Mac client determines frames, timing and when a state starts or stops. A sprite sheet alone cannot add state mappings, prevent the look reset in incompatible states, or change actual playback speed.

Desktop timings are observed values for the current tested Mac version, not universal platform guarantees. The GIF gallery loops each row independently to demonstrate the art. The live client can repeat non-idle animations a limited number of cycles then return to idle. The custom Dot avatar on the observed client continuously loops its working state. Mobile and web behavior remains unverified.

### 工作时的托腮与视线

| 空闲 · 第 1 行 | 工作 · 第 8 行 | 跟随鼠标 · 最后两行 |
|:---:|:---:|:---:|
| ![揉肚](../assets/preview/idle.gif) | ![托腮](../assets/preview/running.gif) | ![视线](../assets/preview/gaze-directions.gif) |
| 两手在肚子上 | 一手托住下巴，另一手抱肚 | 双手抱肚，眼睛看向不同方向 |

第 8 行六帧都托着下巴。单手只在下巴下方移动一点，缩小后可以看手的位置来判断播的是哪一行。这里的三幅图各自循环演示，实际播放次序由客户端决定。

Mac 版 Codex 26.1218.102019 的桌宠有两条播放规则，能解释为什么任务还在执行，奶蛙看起来却在抱肚子。

- 空闲、工作或挥手时，如果桌宠正在跟随电脑操作光标或输入框里的光标，客户端优先显示对应方向的单张视线图。此时两手都在肚子上，视线目标不动时，画面也会停在那一格。
- 常规工作动画默认播放三轮后回到待机。按[每轮 0.82 秒](../assets/sprite-manifest.json)计算，托腮约 2.46 秒。[相关用户记录](https://github.com/openai/codex/issues/28995#issuecomment-5553136964)也提到这一现象。Dot 的工作头像可以循环播放。

这些是该版本的播放规则。要确定某次显示对应哪一条，需要结合当时的动作和光标位置。换图可以调整姿势，播放时长和优先顺序由客户端决定。

### Working, idle and cursor tracking

Both hands rest on the belly during idle and cursor tracking. In all six work frames, one hand stays against the chin and moves slightly from side to side. Look for the hand position at small display sizes. The three examples above loop independently.

On Codex for Mac 26.1218.102019, an active gaze target takes priority during idle, work and waving. When the pet follows the computer-use cursor or a text caret, it holds the corresponding pose with both hands on its belly. If the target stays in one direction, the pose can stay still.

The desktop player normally runs three work cycles before returning to idle, about 2.46 seconds at 0.82 seconds per cycle. A [Mac user report](https://github.com/openai/codex/issues/28995#issuecomment-5553136964) describes the same transition. Dot can loop the work pose continuously. The app controls timing and priority. To identify which rule applied to a particular moment, check the gesture and cursor position together.

## Alternatives

![Five review alternatives](../assets/design/review-pose-options.png)
*Unused concept artwork: hand check, side scan, tilted observation, leaning inspection, and reading.*

[Extended laugh concept (GIF)](../assets/design/long-laugh-concept.gif) was explored as an expressive longer loop. It is a separate concept preview, not an additional runtime state.

## 悬停与完成动作的演变 / Hover and result history

![第 09 版的动作互换记录 / Revision 09](../archive/comparisons/hover-and-result.png)

上图记录第 09 版的笑和跳。现在的 C 版在悬停时俯身捧腹笑，结果就绪时仰头笑。[看 A、B、C 两种笑的对比](../assets/preview/laughs-abc-5bb2e611.webp)

Revision 09 swapped the hover and result artwork. It is archived. The current release replaces those two rows with separately animated forward and reclined laughter and uses the approved side-facing gaze set. Built-in state names/accepted cell counts are unchanged. No official client files are modified.
