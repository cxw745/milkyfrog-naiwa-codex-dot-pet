import argparse
import hashlib
from pathlib import Path

from PIL import Image, ImageSequence


def convert(movie, width):
    scale = (width,round(width*1000/1440))
    # 共享四屏的白底和主题色，避免同一只蛙在各帧间改变颜色。
    samples = Image.new("RGB",(1440,1000),"white")
    for index in range(4):
        with Image.open(movie.parent/f"panel-{index+1}.png") as panel:
            small = panel.convert("RGB").resize((720,500),Image.Resampling.LANCZOS)
            samples.paste(small,(index%2*720,index//2*500))
    palette=samples.quantize(colors=256)
    frames,delays=[],[]
    with Image.open(movie) as animation:
        for frame in ImageSequence.Iterator(animation):
            frame.load()
            rgb=frame.convert("RGB")
            if rgb.size!=scale:
                rgb=rgb.resize(scale,Image.Resampling.LANCZOS)
            frames.append(rgb.quantize(palette=palette,dither=Image.Dither.NONE))
            delays.append(frame.info["duration"])
    path = movie.with_name(f"showcase-{width}.gif")
    with path.open("xb") as out:
        frames[0].save(out,format="GIF",save_all=True,append_images=frames[1:],duration=delays,
                       loop=0,disposal=1,optimize=False)
    with Image.open(path) as animation:
        times=[0]
        for frame in ImageSequence.Iterator(animation):
            times.append(times[-1]+frame.info["duration"])
        if times[-1]!=10000 or not {2500,5000,7500}.issubset(times):
            raise ValueError(times)
        print(animation.size,animation.n_frames,times[-1])
    tag=hashlib.sha256(path.read_bytes()).hexdigest()[:8]
    print(tag,path.stat().st_size)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("movie",type=Path)
    parser.add_argument("--width",type=int,default=1440)
    args=parser.parse_args()
    convert(args.movie,args.width)
