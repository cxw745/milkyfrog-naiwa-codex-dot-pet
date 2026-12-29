import argparse
from bisect import bisect_right
import hashlib
from itertools import accumulate
import json
from pathlib import Path
import subprocess

from PIL import Image, ImageSequence, _webp

from action_gallery import ROOT, STATES, card_name, inspect_move
from render_showcase import check_inputs


def timings(name):
    return STATES[name]["frame_durations_ms_observed_mac"]


def paired(first, second, duration):
    # 两个动作各播完整轮次。按两者的换帧时刻合并，整段不会截断任何姿势。
    tracks = []
    changes = set()
    for name in (first, second):
        delays = timings(name)
        loops = round(duration / sum(delays))
        factor = duration / (sum(delays) * loops)
        # 避免浏览器把极短的区间按 100 毫秒显示。
        ends = [20 * round(t * factor / 20) for t in accumulate(delays * loops)]
        changes.update(ends)
        tracks.append((ends, len(delays)))
    start = 0
    frames = []
    durations = []
    for end in sorted(changes):
        frames.append([bisect_right(ends, start) % count for ends, count in tracks])
        durations.append(end - start)
        start = end
    return frames, durations


def motion(hd):
    root = hd / "C-25fps/frames"
    folders = sorted(root.glob("NW_A*"))
    counts = [len(list(folder.glob("*.png"))) for folder in folders]
    if counts != [40, 32, 32, 28, 29, 56, 40, 40, 36]:
        raise ValueError(f"Unexpected C tracks: {counts}")
    offsets = [34 * 112, 16, 60, 0, 52, 0, 32, 76, 96]
    rows = []
    for tick in range(112):
        indices = []
        for count, offset in zip(counts, offsets):
            loops = 112 // count
            indices.append((tick * count * loops + offset) // 112 % count)
        rows.append(indices)
    for track, count in zip(zip(*rows), counts):
        if set(track) != set(range(count)):
            raise ValueError("Missing motion frame")
    return rows, [40] * 112


def plans(hd):
    keys = hd / "client-keys"
    for name, state in STATES.items():
        row = state["row"] - 1
        steps = [[row, index] for index in range(state["frames"])]
        yield "single", "actions/" + name, (880, 552), keys, (steps, timings(name)), 0
    idle = ([[i] for i in range(len(timings("idle")))], timings("idle"))
    yield "idles", "idle-choices", (1440, 666), keys, idle, 0
    yield "dot", "dot-states", (1440, 576), keys, paired("idle", "running", 6600), 0
    yield "laughs", "laughs-abc", (1440, 960), keys, paired("jumping", "review", 5000), 0
    gaze = ([[index] for index in range(16)], [240] * 16)
    yield "gaze", "gaze-16", (1440, 692), keys, gaze, 0
    yield "reference", "standing-and-crawl", (1440, 798), keys, ([[]], []), 0
    yield "motion", "default-25fps", (1440, 945), hd / "C-25fps/frames", motion(hd), 0
    # 社区投稿用投稿者自己的预览。仅为本项目的 15 个动作附品牌小图。
    moves = json.loads((ROOT / "community/actions/index.json").read_text())
    for i, entry in enumerate(moves):
        if entry["author"] != "cxw745":
            continue
        path = ROOT / entry["path"]
        if entry != inspect_move(path):
            raise ValueError(f"Refresh community/actions/index.json for {path}")
        cells = [[number] for number in range(entry["frames"])]
        timeline = (cells, timings(entry["state"]))
        name = "cards/" + Path(card_name(entry)).stem
        yield "card", name, (264, 236), path, timeline, (i + i // 4) % 3


def export_movie(binary, job, size, durations, lossless):
    encoder = _webp.WebPAnimEncoder(size, 0, 0, False, 12, 21, False, False)
    elapsed = 0
    with subprocess.Popen([binary], stdin=subprocess.PIPE, stdout=subprocess.PIPE, cwd=ROOT) as proc:
        proc.stdin.write(job)
        proc.stdin.close()
        for duration in durations:
            raw = proc.stdout.read(4 * size[0] * size[1])
            frame = Image.frombytes("RGBA", size, raw)
            encoder.add(frame.getim(), elapsed, lossless, 94, 100, 4)
            elapsed += duration
        if proc.wait() != 0:
            raise RuntimeError(binary)
    encoder.add(None, elapsed, False, 94, 100, 0)
    return encoder.assemble(b"", b"", b"")


def build(binary, hd, dest, samples):
    check_inputs(hd)
    for panel, name, size, folder, (frames, delays), tone in plans(hd):
        data = {"panel":panel, "width":size[0], "height":size[1],
                "source":str(folder), "tone":tone, "frames":frames}
        job = json.dumps(data).encode()
        if samples or panel == "reference":
            path = dest / (name + ".png")
            path.parent.mkdir(parents=True, exist_ok=True)
            subprocess.run([binary, path], input=job, cwd=ROOT, check=True)
            if not samples:
                tag = hashlib.sha256(path.read_bytes()).hexdigest()[:8]
                path = path.rename(path.with_name(f"{name}-{tag}.png"))
        else:
            payload = export_movie(binary, job, size, delays, panel in {"card", "gaze"})
            tag = "" if panel == "card" else "-" + hashlib.sha256(payload).hexdigest()[:8]
            path = dest / (name + tag + ".webp")
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as output:
                output.write(payload)
            with Image.open(path) as loop:
                actual = []
                for frame in ImageSequence.Iterator(loop):
                    frame.load()
                    actual.append(frame.info["duration"])
                if loop.size != size or loop.info["loop"] != 0 or sum(actual) != sum(delays):
                    raise ValueError((path, actual))
                if panel in {"gaze", "motion", "single", "idles"} and actual != delays:
                    raise ValueError((path, actual))
        print(path.name, len(frames), sum(delays), path.stat().st_size, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Render MilkyFrog documentation artwork in a new directory.")
    parser.add_argument("binary", type=Path)
    parser.add_argument("hd", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--samples", action="store_true")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=False)
    build(args.binary.resolve(), args.hd.resolve(), args.output.resolve(), args.samples)
