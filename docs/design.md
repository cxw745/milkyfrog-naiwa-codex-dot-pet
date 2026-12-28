# MilkyFrog 设计规范 / Design specification

![角色比例与姿态](../assets/preview/character-views.png)

## Identity / 角色识别

默认 C 使用统一配色。待机时双手向外轻揉一圈，画面右手顺时针、左手逆时针。六帧共 6.6 秒，第 7 格保留中性视线。Dot 和桌宠共用一只奶蛙时，空闲动作相同。

Default C uses matched colors. The screen-right hand moves clockwise and the left counterclockwise, starting downward. The six-frame idle lasts 6.6 seconds. Column 7 holds the neutral gaze.

奶黄色身体、浅米色圆腹、绿色眼睛、低饱和黄褐色手足以及柔和的曲面阴影；保持安静、略带呆萌的表情。风格是立体渲染观感的二维图像，而不是可调参数的三维模型。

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
- C remasters the 57 frames from A at 768×832 per frame. Five standing actions share foot placement. The five-frame forward laugh and six-frame head-back laugh retain their original timing. The sixteen gaze frames are unchanged. Earlier jump and laugh combinations remain selectable.

[Exact metadata and SHA-256](../assets/sprite-manifest.json)

## Playback and compatibility

The state identifier selects an animation row. The artwork is replaceable independently of the identifier: `jumping` can show laughter and `review` can show jumping. The current Mac client determines frames, timing and when a state starts or stops. A sprite sheet alone cannot add state mappings, prevent the look reset in incompatible states, or change actual playback speed.

Desktop timings are observed values for the current tested Mac version, not universal platform guarantees. The GIF gallery loops each row independently to demonstrate the art. The live client can repeat non-idle animations a limited number of cycles then return to idle. The custom Dot avatar on the observed client continuously loops its working state. Mobile and web behavior remains unverified.

## Alternatives

![Five review alternatives](../assets/design/review-pose-options.png)
*Unused concept artwork: hand check, side scan, tilted observation, leaning inspection, and reading.*

[Extended laugh concept (GIF)](../assets/design/long-laugh-concept.gif) was explored as an expressive longer loop. It is a separate concept preview, not an additional runtime state.

## Current release comparison

![Swap frame comparison](../assets/history/swap-frame-comparison.png)

Revision 09 swapped the hover and result artwork. It is archived. The current release replaces those two rows with separately animated forward and reclined laughter and uses the approved side-facing gaze set. Built-in state names/accepted cell counts are unchanged. No official client files are modified.
