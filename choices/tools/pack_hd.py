import hashlib
import json
import sys
from pathlib import Path

from PIL import Image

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
            landscape = row in (1,2)
            # 每行沿用定稿首帧的身高和宽度，整行动作共用缩放比例。
            size = [(106,166),(151,105),(151,105),(107,169),(110,169),
                    (112,175),(106,166),(106,167),(101,168)][row]
            sprite = original.resize(size,Image.Resampling.LANCZOS)
        x = col*192
        y = row*208
        # 每个动作共用一个脚底基线，保留整帧内的相对位移。
        floor = 204 if row in (0,1,2,4,6,8) else 205
        bottom = sprite.getbbox()[3]
        offset = floor-bottom
        assert offset >= 0
        cell = Image.new("RGBA",(192,208))
        cell.paste(sprite, ((192-size[0])//2, offset))
        atlas.paste(cell,(x,y))
        if row == 0 and col == 0:
            atlas.paste(cell,(6*192,0))

atlas.save(assets / "milkyfrog-v2.png",optimize=True)
(assets / "hd-frames.json").write_text(json.dumps(frames,ensure_ascii=False,indent=2)+"\n")
assert hashlib.sha256((assets / "milkyfrog-v2.png").read_bytes()).digest() == hashlib.sha256((root / "C.png").read_bytes()).digest()
