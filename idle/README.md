# 奶蛙 · 四种待机 / Four idle options

![客户端逐帧对比 / Six frames per idle cycle](choices.gif)

**[抱肚 Hold](hold.png) · [向内 Inward](inward.png) · [交替 Alternate](alternate.png) · [向外 Outward · 默认 Default](outward.png)**

最右侧的向外版就是默认 C。双手先下再上，画面右手顺时针、左手逆时针，6.6 秒轻揉一圈。

The rightmost option is the default C. Both hands start downward, tracing one small circle in 6.6 seconds.

每个 PNG 都可以单独安装。默认向外版的闭眼时刻提前 0.66 秒，双手轨迹不变。四款只在待机行有区别，其他动作和视线共用同一套素材。[上一版 C](../archive/C-638569fb/C.png)

Each PNG is a complete V2 sheet. The default outward edition closes its eyes 0.66 seconds earlier with unchanged hand motion. Only the idle row differs across the four editions. [Previous C](../archive/C-638569fb/C.png)

[安装指令 / Install](https://github.com/cxw745/milkyfrog-naiwa-codex-dot-pet#安装指令) · [SHA-256](SHA256SUMS) · [75 张透明帧 / 75 transparent frames](frames/) · [许可 / License](../LICENSE-ASSETS.md)

## 手掌与手腕 / Hands and wrists

按画面左右判断。向内先上，右手逆时针、左手顺时针。交替时两手一上一下。向外先下，右手顺时针、左手逆时针。每套都加入眼睑过渡。Mac 待机六帧一圈，共 6.6 秒。

Inward starts upward, with the screen-right hand moving counterclockwise. Alternating moves the hands up and down in opposition. Outward starts downward, with the screen-right hand moving clockwise and the left hand counterclockwise. Each six-frame loop includes a blink transition and lasts 6.6 seconds.

![手部特写 / Hand detail](hands.gif)

以下是 25 fps 的连续动作研究，双手转两圈。安装图只使用上方的六帧。

The 25 fps study below shows two continuous circles. The installable sheets use the six frames above.

![连续动画 / Continuous motion](smooth.gif)

## 俯笑的脚踝 / Ankle alignment

![调整前后 / Before and after](ankles.gif)

## 九种动作的配色 / Colors across all nine actions

![站立、原 C 与统一配色 / Idle, original C and matched](colors.gif)

## 当前安装图 / Current installable sheet

当前 C 的 57 个姿势见 [client-keys](../client-keys/)，以 [C.png](../choices/C.png) 为校验参照。站在本分支根目录运行 `python3 choices/tools/pack_hd.py .`，可核对 57 个姿势并在 `choices/assets/` 重新输出安装图与清单。请在独立副本中运行。

The 57 current poses are in [client-keys](../client-keys/). From the root of a separate checkout, run `python3 choices/tools/pack_hd.py .` to verify them against [C.png](../choices/C.png) and rebuild the sheet and file list in `choices/assets/`.

## 早期手势工具 / Historical gesture tools

以下流程保留早期制作方法。若要精确重建本版，请使用上一节的原帧。

These steps document the earlier gesture study. Use the preceding procedure to reproduce this edition.

在一个空目录运行下列命令。将 HD 指向本分支的本地目录，需要 C++17、Clang、FFmpeg、Python 3.11 和 Pillow。输出写入本分支的 idle 目录，建议使用独立副本。

Run in a fresh directory with HD set to a checkout of this branch. Use Clang with C++17, FFmpeg, Python 3.11 and Pillow. Work on a copy because the commands regenerate the contents of idle.

```bash
HD=/path/to/hd-assets
for i in 1 2 3 4 5 6 7 8 9; do
  folder=$(find "$HD/archive/C-132a5bf5/client-keys" -type d -name "NW_A0${i}_*")
  ffmpeg -v error -start_number 1 -i "$folder/%02d.png" \
    -pix_fmt rgba -f rawvideo "$i.rgba"
done
mkdir unified
clang++ -O2 -std=c++17 "$HD/idle/unify.cpp" -o unify
./unify
clang++ -O2 -std=c++17 "$HD/idle/contact.cpp" -o animate
cd unified
../animate | ffmpeg -y -v error -f rawvideo -pix_fmt rgba -s 1542x792 -framerate 25 -i - \
  -filter_complex_threads 2 -filter_complex 'color=white:size=1542x792:rate=25[bg];[bg][0:v]overlay=shortest=1:format=rgb,scale=1152:592:flags=lanczos,split[a][b];[a]palettegen[p];[b][p]paletteuse=dither=bayer:bayer_scale=4' \
  -loop 0 "$HD/idle/smooth.gif"
python3 "$HD/idle/assemble.py"
```
