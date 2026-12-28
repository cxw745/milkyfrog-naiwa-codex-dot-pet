import hashlib
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageSequence


folder = Path(__file__).resolve().parent
choices = folder.parent / "choices"
states = json.loads((choices / "assets/sprite-manifest.json").read_text())["states"]
durations = states[0]["frame_durations_ms_observed_mac"]
names = ["hold", "inward", "alternate", "outward"]
labels = ["抱肚", "向内", "交替", "向外"]
font_path = Path("/System/Library/Fonts/Hiragino Sans GB.ttc")
if not font_path.exists():
    font_path = Path("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc")
font = ImageFont.truetype(str(font_path), 22)


def read_frames(path, count):
    with path.open("rb") as stream:
        for index in range(count):
            yield Image.frombytes("RGBA", (768, 832), stream.read(768*832*4))
        assert not stream.read(1)


def encode(name, frames, times):
    file = folder / name
    frames[0].save(file, save_all=True, append_images=frames[1:], duration=times, loop=0, disposal=1)
    with Image.open(file) as gif:
        assert sum(f.info["duration"] for f in ImageSequence.Iterator(gif)) == sum(times)


def stage(frames, captions, crop, scale):
    x, y, right, bottom = crop
    width = (right-x)//scale
    height = (bottom-y)//scale
    canvas = Image.new("RGB", (width*len(frames), height+56), "white")
    draw = ImageDraw.Draw(canvas)
    for index, (frame, caption) in enumerate(zip(frames, captions, strict=True)):
        pose = frame.crop(crop).reduce(scale)
        left = index*width
        canvas.paste(pose, (left, 0), pose)
        draw.text((left+width//2, height+22), caption, fill="#184737", anchor="mm", font=font)
        if index:
            draw.line((left, 18, left, height+36), fill="#e0ebe5", width=2)
    return canvas


def store_sequence(key, frames):
    dest = folder / "frames" / key
    dest.mkdir(parents=True, exist_ok=True)
    for index, frame in enumerate(frames, 1):
        frame.save(dest / f"{index:02d}.png")


archive = folder.parent / "archive" / "C-132a5bf5"
original = Image.open(archive / "C.png")
base = original.copy()
for row, state in enumerate(states):
    raw = "hold.rgba" if row == 0 else f"{row+1}.rgba"
    frames = list(read_frames(Path(raw), state["frames"]))
    store_sequence(state["id"], frames)
    for col, frame in enumerate(frames):
        base.paste(frame.reduce(4), (192*col, 208*row))

editions = []
checksums = []
for number, key in enumerate(names):
    sheet = base.copy()
    path = Path("hold.rgba" if not number else f"idle-{number-1}.rgba")
    sequence = list(read_frames(path, 6))
    if number:
        store_sequence(key, sequence)
    for col, frame in enumerate(sequence):
        sheet.paste(frame.reduce(4), (192*col, 0))
    file = folder / f"{key}.png"
    sheet.save(file, optimize=True)
    checksums.append(f"{hashlib.sha256(file.read_bytes()).hexdigest()}  {file.name}")
    editions.append(sequence)
(folder / "SHA256SUMS").write_text("\n".join(checksums)+"\n")

captions = [cn+" / "+en.title() for cn, en in zip(labels, names)]
row_frames = list(zip(*editions, strict=True))
encode("choices.gif", [stage(row, captions, (124,40,644,832), 2) for row in row_frames], durations)
encode("hands.gif", [stage(row[1:], captions[1:], (184,372,544,576), 1) for row in row_frames], durations)
feet = []
for col, updated in enumerate(read_frames(Path("5.rgba"), 5), 1):
    previous, = (archive / "client-keys").glob(f"NW_A05_*/{col:02d}.png")
    with Image.open(previous) as old:
        feet.append(stage([old, updated], ["C / Before", "校正后 / After"], (180,568,540,828), 1))
encode("ankles.gif", feet, states[4]["frame_durations_ms_observed_mac"])

# 同一帧并排展示，站立待机作为固定的颜色参照。
colors = []
delays = []
standing = editions[0][0]
for row, state in enumerate(states, 1):
    previous, = (archive / "client-keys").glob(f"NW_A{row:02d}_*")
    for col, delay in enumerate(state["frame_durations_ms_observed_mac"], 1):
        name = f"{col:02d}.png"
        with Image.open(previous/name) as old, Image.open(folder/"frames"/state["id"]/name) as new:
            colors.append(stage([standing,old,new],["站立 / Idle","原 C / Original C","统一配色 / Matched"],(64,40,704,832),2))
        delays.append(delay)
encode("colors.gif",colors,delays)
