import argparse
from pathlib import Path

from PIL import GifImagePlugin, Image, ImageSequence


def shorten(source, target):
    # 保留原调色板与帧间隔，每屏仅取前 2.5 秒。
    GifImagePlugin.LOADING_STRATEGY = GifImagePlugin.LoadingStrategy.RGB_AFTER_DIFFERENT_PALETTE_ONLY
    with Image.open(source) as animation:
        clock = 0
        frames, delays = [], []
        palette = animation.copy()
        for image in ImageSequence.Iterator(animation):
            elapsed = clock % 4000
            delay = image.info["duration"]
            assert elapsed + delay <= 4000
            if elapsed < 2500:
                frame = image.copy()
                if frame.mode != "P":
                    frame = frame.convert("RGB").quantize(palette=palette, dither=Image.Dither.NONE)
                frames.append(frame)
                delays.append(min(delay, 2500 - elapsed))
            clock += delay
        assert clock == 16000 and sum(delays) == 10000
        with target.open("xb") as output:
            frames[0].save(output, format="GIF", save_all=True, append_images=frames[1:],
                           duration=delays, loop=0, optimize=False, disposal=1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Shorten a four-slide 16 s GIF to 10 s.")
    parser.add_argument("source", type=Path)
    parser.add_argument("target", type=Path)
    args = parser.parse_args()
    shorten(args.source, args.target)
