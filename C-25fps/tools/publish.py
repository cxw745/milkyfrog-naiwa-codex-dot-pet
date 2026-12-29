import argparse
import csv
import subprocess
from pathlib import Path

from PIL import Image, ImageChops, ImageSequence


MASTER = Path(__file__).resolve().parents[1]
FRAME_TIME = 40


def movie_check(path, size, length):
    with Image.open(path) as animation:
        if animation.size != size or animation.info["loop"] != 0:
            raise ValueError(f"{path} 尺寸或循环设置有误")
        intervals = []
        for frame in ImageSequence.Iterator(animation):
            frame.load()
            intervals.append(frame.info["duration"])
        if intervals != [FRAME_TIME] * length:
            raise ValueError((path, intervals))


def encode(folder, name, ticks, length, ffmpeg):
    source = folder / "frames" / name
    keys = folder / "keys" / name
    output_webp = folder / "webp" / f"{name}.webp"
    output_gif = folder / "gif" / f"{name}.gif"
    for path in (output_webp, output_gif):
        path.parent.mkdir(exist_ok=True)
    paths = sorted(source.glob("*.png"))
    if len(paths) != length:
        raise ValueError((name, len(paths), length))
    with Image.open(paths[0]) as first:
        size = first.size
    margin = min(size)
    extrema = []
    for i, path in enumerate(paths):
        with Image.open(path) as frame:
            if frame.mode != "RGBA" or frame.size != size:
                raise ValueError(path)
            alpha = frame.getchannel("A")
            x0, y0, x1, y1 = alpha.getbbox()
            margin = min(margin, x0, y0, size[0]-x1, size[1]-y1)
            extrema.append(alpha.point(lambda p: 255 if p >= 128 else 0).getbbox())
            if i in ticks:
                key = ticks.index(i) + 1
                with Image.open(keys / f"K{key:02d}_F{i:03d}.png") as ref:
                    if ImageChops.difference(frame, ref).getbbox(alpha_only=False):
                        raise ValueError(f"{path} 与关键帧不一致")
    if margin == 0:
        raise ValueError(f"{name} 碰到画布边缘")
    # WebP 保留透明度。GIF 使用整个循环共同的调色板，减少黄色皮肤的帧间闪动。
    images = [Image.open(path) for path in paths]
    images[0].save(output_webp, save_all=True, append_images=images[1:], duration=FRAME_TIME,
                   loop=0, quality=96, method=4, alpha_quality=100)
    for image in images:
        image.close()
    palette = ("split[main][colors];[colors]palettegen=reserve_transparent=1:stats_mode=full[p];"
               "[main][p]paletteuse=dither=bayer:bayer_scale=4:alpha_threshold=128")
    subprocess.run([
        ffmpeg, "-nostdin", "-v", "error", "-threads", "1", "-filter_complex_threads", "1",
        "-framerate", "25", "-i", str(source / "%03d.png"), "-filter_complex", palette,
        "-threads", "1", "-loop", "0", str(output_gif),
    ], check=True)
    for movie in (output_webp, output_gif):
        movie_check(movie, size, length)
    base = [box[3] for box in extrema]
    print(name, length, size, "margin", margin, "baseline", min(base), max(base), flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--ffmpeg", default="ffmpeg")
    parser.add_argument("--output", type=Path, default=MASTER)
    parser.add_argument("rows", nargs="+", type=int)
    args = parser.parse_args()
    with (args.output / "motion.csv").open(encoding="utf-8-sig") as stream:
        manifest = list(csv.DictReader(stream))
    for row in args.rows:
        data = manifest[row - 1]
        ticks = [int(i) for i in data["关键帧编号(0起)"].split(",")]
        encode(args.output, data["动作"], ticks, int(data["总帧数"]), args.ffmpeg)


if __name__ == "__main__":
    main()
