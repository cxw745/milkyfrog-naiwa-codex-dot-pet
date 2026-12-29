import argparse
import csv
import json
import os
from pathlib import Path

import torch
from PIL import Image, ImageChops

from motion import load_rife, paths_for_action, sequence


ROOT = Path(__file__).resolve().parents[2]
MASTER = ROOT / "C-25fps"
PORTRAIT = ((150, 128, 618, 830), (1024, 1536))
LANDSCAPE = ((76, 422, 688, 830), (1536, 1024))
TIMELINES = [
    ([0, 8, 13, 20, 27, 34], 40, 0.30),
    ([0, 4, 8, 12, 16, 20, 24, 28], 32, 0.16),
    ([0, 4, 8, 12, 16, 20, 24, 28], 32, 0.16),
    ([0, 7, 14, 21], 28, 0.85),
    ([0, 6, 12, 18, 24], 29, 0.64),
    ([0, 7, 14, 21, 28, 35, 42, 49], 56, 0.23),
    ([0, 6, 14, 20, 28, 34], 40, 0.48),
    ([0, 9, 14, 18, 22, 28], 40, 0.16),
    ([0, 6, 12, 18, 24, 30], 36, 0.54),
]


def frame_on_canvas(frame, crop, resolution):
    # 同类动作共用固定画幅。逐帧按轮廓缩放会改变头身比例和脚掌支点。
    return frame.crop(crop).resize(resolution, Image.Resampling.LANCZOS)


def reference_atlas(master, number, index):
    x, y = index * 192, (number - 1) * 208
    return master.crop((x, y, x + 192, y + 208))


def render(model, root, output, number):
    ticks, count, curve = TIMELINES[number - 1]
    poses = paths_for_action(root, number)
    name = poses[0].parent.name
    crop, resolution = LANDSCAPE if number in (2, 3) else PORTRAIT
    frames = output / "frames" / name
    keys = output / "keys" / name
    stills = output / "stills"
    for directory in (frames, keys, stills):
        directory.mkdir(parents=True, exist_ok=True)
    with Image.open(root / "choices/C.png") as master:
        for i, pose in enumerate(poses):
            with Image.open(pose) as image:
                tile = reference_atlas(master, number, i)
                if ImageChops.difference(image.reduce(4), tile).getbbox(alpha_only=False):
                    raise ValueError(f"{pose} 与安装图不一致")
    # 托腮时手掌移动很短，先放大运动估计的输入，保留指尖左右移动。
    scale = 2.0 if number == 8 else 1.0
    with torch.inference_mode():
        for index, frame in enumerate(sequence(model, poses, ticks, count, curve, scale)):
            result = frame_on_canvas(frame, crop, resolution)
            path = frames / f"{index:03d}.png"
            result.save(path, compress_level=5)
            if index in ticks:
                key = ticks.index(index) + 1
                os.link(path, keys / f"K{key:02d}_F{index:03d}.png")
            if index == 0:
                os.link(path, stills / f"{name}.png")
    print(name, len(poses), count, count * 40, resolution, flush=True)


def inventory(root, output):
    state_list = json.loads((root / "choices/assets/sprite-manifest.json").read_text())["states"]
    with (output / "motion.csv").open("w", newline="", encoding="utf-8-sig") as stream:
        rows = csv.writer(stream, lineterminator="\n")
        rows.writerow(["动作", "状态", "fps", "原帧数", "总帧数", "时长(ms)", "尺寸", "关键帧编号(0起)"])
        for number, (ticks, count, _) in enumerate(TIMELINES, 1):
            name = paths_for_action(root, number)[0].parent.name
            resolution = LANDSCAPE[1] if number in (2, 3) else PORTRAIT[1]
            rows.writerow([name, state_list[number - 1]["id"], 25, len(ticks), count, count*40,
                           "×".join(map(str, resolution)), ",".join(map(str, ticks))])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--weights", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=MASTER)
    parser.add_argument("rows", nargs="+", type=int, choices=range(1, 10))
    args = parser.parse_args()
    model = load_rife(args.weights)
    for row in args.rows:
        render(model, ROOT, args.output, row)
    inventory(ROOT, args.output)


if __name__ == "__main__":
    main()
