import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


root = Path(__file__).resolve().parent
states = json.loads((root / "assets/sprite-manifest.json").read_text())["states"]
sheets = [Image.open(root / f"{key}.png") for key in "ABC"]
names = ["抱肚待机", "向右爬行", "向左爬行", "挥手", "俯身捧腹笑", "垂手低头", "摊手等待", "托腮思考", "仰头大笑"]
font_path = Path("/System/Library/Fonts/Hiragino Sans GB.ttc")
if not font_path.exists():
    font_path = Path("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc")
title = ImageFont.truetype(str(font_path), 22)
label = ImageFont.truetype(str(font_path), 17)


def panel(row, col):
    frame = Image.new("RGB", (720, 324), "white")
    pen = ImageDraw.Draw(frame)
    state = states[row]
    ms = sum(state["frame_durations_ms_observed_mac"])
    pen.rounded_rectangle((18, 16, 24, 42), 3, "#efb53b")
    pen.text((38, 29), f"{row+1:02}   {names[row]}   /   {state['id']}", "#184737", title, anchor="lm")
    pen.text((695, 29), f"{ms/1000:.2f} s", "#416d60", label, anchor="rm")
    pen.line((18, 56, 702, 56), "#dbe7e1")
    x, y = col*192, row*208
    for i, caption in enumerate(["A   定稿  /  Original", "B   现用  /  HD", "C   候选  /  Alternate"]):
        sprite = sheets[i].crop((x,y,x+192,y+208))
        frame.paste(sprite, (24+i*240, 61), sprite)
        pen.text((120+i*240, 294), caption, "#184737", label, anchor="mm")
    return frame


def save_loop(name, frames, times):
    path = root / name
    frames[0].save(path, save_all=True, append_images=frames[1:], duration=times, loop=0, disposal=1)
    with Image.open(path) as check:
        assert sum(check.seek(i) or check.info["duration"] for i in range(check.n_frames)) == sum(times)


all_frames, durations = [], []
for row, state in enumerate(states):
    frames = [panel(row, col) for col in range(state["frames"])]
    times = state["frame_durations_ms_observed_mac"]
    save_loop(state["id"]+".gif", frames, times)
    repeats = 1 if row == 0 else 3
    all_frames.extend(frames*repeats)
    durations.extend(times*repeats)
save_loop("compare.gif", all_frames, durations)
