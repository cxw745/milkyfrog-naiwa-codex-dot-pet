# MilkyFrog 设计规范 / Design specification

![角色比例与姿态](../assets/preview/character-views.png)

## Identity / 角色识别

奶黄色身体、浅米色圆腹、绿色眼睛、低饱和黄褐色手足以及柔和的曲面阴影；保持安静、略带呆萌的表情。风格是立体渲染观感的二维图像，而不是可调参数的三维模型。

统一比例基准来自等待回复动作。站立动作应保持同一人物身份、肢体比例与落脚基线；动作的合理变化（跳跃、弯腰、仰头、爬行）允许可见边界变化。用实际透明像素范围衡量：当前待机代表帧可见区域 93×168 px、右爬代表帧 151×87 px、左爬代表帧 152×87 px；这不是人体尺寸指标，而是精灵帧的实际边界。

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
- Current release stores five forward-laugh frames during hover and six reclined-laugh frames at result. Both sequences preserve planted feet; the final downcast row uses one continuous arms-down silhouette; the six remaining original action rows are unchanged from revision 09. Sixteen gaze frames retain the side-facing body and move only the head and eyes. Earlier jump and laugh combinations are preserved as selectable variants.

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
