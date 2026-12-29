import hashlib
import json
import sys
from pathlib import Path

from PIL import Image, ImageChops

root = Path(__file__).resolve().parents[1]
assets = root / "assets"
source = Path(sys.argv[1])
history = assets / "history" / "rev12-8d44507d.png"
atlas = Image.open(history).copy()
counts = [6, 8, 8, 4, 5, 8, 6, 6, 6]
frames = []
for row, count in enumerate(counts):
    folder, = (source / "client-keys").glob(f"NW_A{row+1:02d}_*")
    poses = sorted(folder.glob("*.png"))
    assert len(poses) == count
    frames.append([str(p.relative_to(source)) for p in poses])
    for col, path in enumerate(poses):
        with Image.open(path) as original:
            assert original.mode == "RGBA"
            # 高清帧已按脚掌位置对齐，整格缩小以保留重心变化。
            assert original.size == (768,832)
            cell = original.reduce(4)
        x = col*192
        y = row*208
        atlas.paste(cell,(x,y))
        if row == 0 and col == 0:
            # 中性视线保持睁眼，独立于提前眨眼的第一帧。
            with Image.open(source / "idle/frames/idle/01.png") as neutral:
                atlas.paste(neutral.reduce(4),(6*192,0))

with Image.open(root / "C.png") as master:
    if ImageChops.difference(master, atlas).getbbox(alpha_only=False):
        raise ValueError("重新组装的画面与 C.png 不一致")
atlas.save(assets / "milkyfrog-v2.png",optimize=True)
(assets / "hd-frames.json").write_text(json.dumps(frames,ensure_ascii=False,indent=2)+"\n")
assert hashlib.sha256((assets / "milkyfrog-v2.png").read_bytes()).digest() == hashlib.sha256((root / "C.png").read_bytes()).digest()
