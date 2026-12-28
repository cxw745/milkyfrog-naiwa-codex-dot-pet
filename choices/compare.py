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


def panel(row, col, progress=False):
    frame = Image.new("RGB", (720, 324), "white")
    pen = ImageDraw.Draw(frame)
    state = states[row]
    ms = sum(state["frame_durations_ms_observed_mac"])
    pen.rounded_rectangle((18, 16, 24, 42), 3, "#efb53b")
    pen.text((38, 29), f"{row+1:02}   {names[row]}   /   {state['id']}", "#184737", title, anchor="lm")
    if progress:
        for index in range(9):
            left = 470+index*26
            color = "#efb53b" if index == row else "#dbe7e1"
            pen.rounded_rectangle((left, 25, left+21, 32), 3, color)
    else:
        pen.text((695, 29), f"{ms/1000:.2f} s", "#416d60", label, anchor="rm")
    pen.line((18, 56, 702, 56), "#dbe7e1")
    x, y = col*192, row*208
    for i, caption in enumerate(["A   原定稿  /  Original", "B   高清  /  HD", "C   重制  /  Remaster"]):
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

# 安装区每屏截取 2.5 秒，三列从同一帧开始。待机从眨眼前开始。
slides = []
timing = []
for row, state in enumerate(states):
    delays = state["frame_durations_ms_observed_mac"]
    col = 2 if row == 0 else 0
    remaining = 2500
    while remaining:
        delay = min(delays[col], remaining)
        if remaining-delay == 10:
            delay = remaining
        slides.append(panel(row, col, True))
        timing.append(delay)
        remaining -= delay
        col = (col+1) % len(delays)
save_loop("choose-abc.gif", slides, timing)

# 总图取各行动作最易识别的同一帧，保留透明格内的相对位置。
grid = Image.new("RGB", (960, 2000), "white")
draw = ImageDraw.Draw(grid)
draw.text((28,50), "MilkyFrog  /  奶蛙", "#184737", title, anchor="lm")
for index, caption in enumerate(["A  原定稿", "B  高清版", "C  高清重制"]):
    center = 340+index*244
    draw.text((center,40), caption, "#184737", title, anchor="mm")
    draw.text((center,74), ["Original","HD","Remaster"][index], "#416d60", label, anchor="mm")
for row, col in enumerate([0,2,2,1,3,6,3,1,4]):
    top = 104+208*row
    draw.line((24,top,936,top), "#dbe7e1", width=2)
    draw.text((28,top+84),f"{row+1:02d}   {names[row]}","#184737",title,anchor="lm")
    draw.text((28,top+120),states[row]["id"],"#416d60",label,anchor="lm")
    for index,sheet in enumerate(sheets):
        sprite = sheet.crop((192*col,208*row,192*(col+1),208*(row+1)))
        grid.paste(sprite,(244+244*index,top-14),sprite)
grid.save(root/"all-abc.png",optimize=True)
