import argparse
import hashlib
import json
from pathlib import Path
import subprocess

from PIL import Image, ImageSequence

ROOT = Path(__file__).resolve().parents[1]
SIZE = (1440, 1000)
PER_PAGE = 62
LENGTHS = [40] * (PER_PAGE-1) + [60]


def check_inputs(hd):
    # 每个关键帧都应能还原安装格。视线和中性格不参与这四屏。
    manifest = json.loads((ROOT/"assets/sprite-manifest.json").read_text())
    with Image.open(ROOT/"assets/milkyfrog-v2.png") as sheet:
        for i,state in enumerate(manifest["states"]):
            folder, = (hd/"client-keys").glob(f"NW_A{i+1:02d}_*")
            paths = sorted(folder.glob("*.png"))
            if len(paths) != state["frames"]:
                raise ValueError(folder)
            for k,path in enumerate(paths):
                cell = (k*192,i*208,(k+1)*192,(i+1)*208)
                with Image.open(path) as pose:
                    if pose.reduce(4).tobytes() != sheet.crop(cell).tobytes():
                        raise ValueError(path)


def render(binary, hd, output):
    from PIL import _webp
    check_inputs(hd)
    output.mkdir(parents=True,exist_ok=True)
    # 一次只保留一帧 RGBA，WebP 的帧间压缩可以减少重复的文字和白底。
    codec = _webp.WebPAnimEncoder(SIZE,0,0,False,32,61,False,False)
    elapsed = 0
    with subprocess.Popen([binary,hd,output],stdout=subprocess.PIPE,cwd=ROOT) as source:
        for delay in LENGTHS*4:
            data = source.stdout.read(4*SIZE[0]*SIZE[1])
            if len(data) != 4*SIZE[0]*SIZE[1]:
                raise ValueError(("incomplete",elapsed))
            frame = Image.frombytes("RGBA", SIZE, data)
            codec.add(frame.getim(),elapsed,False,91,100,4)
            elapsed+=delay
        if source.wait()!=0:
            raise RuntimeError(binary)
    codec.add(None,elapsed,False,91,100,0)
    encoded = codec.assemble(b"",b"",b"")
    name = "showcase-"+hashlib.sha256(encoded).hexdigest()[:8]+".webp"
    path = output/name
    path.write_bytes(encoded)
    with Image.open(path) as film:
        if film.size != SIZE or film.info.get("loop") != 0:
            raise ValueError(path)
        ticks = [0]
        for frame in ImageSequence.Iterator(film):
            frame.load()
            ticks.append(ticks[-1]+frame.info["duration"])
        if not all(x in ticks for x in (2500,5000,7500,10000)) or ticks[-1]!=10000:
            raise ValueError(ticks)
        print(path.name,film.n_frames,ticks[-1],len(encoded))


if __name__=="__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("binary", type=Path)
    parser.add_argument("hd", type=Path)
    parser.add_argument("output", type=Path)
    args=parser.parse_args()
    render(args.binary.resolve(),args.hd.resolve(),args.output.resolve())
