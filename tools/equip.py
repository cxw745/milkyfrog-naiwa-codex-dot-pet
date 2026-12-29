import argparse
import hashlib
from io import BytesIO
import json
from pathlib import Path

from PIL import Image, ImageChops, ImageSequence

from action_gallery import LIBRARY, ROOT, STATES, inspect_move, move_labels, require

CELL = (192, 208)
SHEET = (1536, 2288)
EDITIONS = ("A","B","C","hold","outward","inward","alternate")
IDLE_EDITIONS = {"hold", "outward", "inward", "alternate"}


def source_sheet(choice, state):
    if choice in IDLE_EDITIONS:
        require(state == "idle", "Idle editions may only replace idle")
    if choice in EDITIONS:
        return sheet(choice)

    # 历史版只读取清单内的整图，并在取出指定动作之前核对原件。
    folder = ROOT / "archive/variants"
    variants = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
    for item in variants:
        path = folder / item["file"]
        if choice in {item["id"], item["file"], path.relative_to(ROOT).as_posix()}:
            require(path.resolve().parent == folder and not path.is_symlink(), path)
            require(hashlib.sha256(path.read_bytes()).hexdigest() == item["sha256"], path)
            return sheet(str(path))
    raise ValueError(f"Unknown edition or archived variant: {choice}")


def sheet_path(choice):
    if choice not in EDITIONS:
        return Path(choice).expanduser()
    directory = ROOT / "assets" / ("gallery" if choice in {"A","B","C"} else "idle")
    path = directory / (choice + ".png")
    sums = dict(reversed(line.split()) for line in (directory/"SHA256SUMS").read_text().splitlines())
    require(hashlib.sha256(path.read_bytes()).hexdigest() == sums[path.name], path)
    return path


def sheet(choice):
    path = sheet_path(choice)
    with Image.open(path) as im:
        require(im.format in {"PNG","WEBP"} and im.size == SHEET and im.mode == "RGBA" and not im.is_animated, path)
        check_cells(im)
        return im.copy()


def box(row, col, count=1):
    return (192*col, 208*row, 192*(col+count), 208*(row+1))


def check_cells(im):
    # 第 1 行第 7 格可以是中性视线。其余空白格不写入像素。
    counts = [s["frames"] for s in STATES.values()] + [8,8]
    for r,count in enumerate(counts):
        for c in range(8):
            if (r,c)==(0,6):
                continue
            alpha = im.crop(box(r,c)).getchannel("A")
            if c<count:
                require(alpha.getbbox() and alpha.getextrema()[0]==0, f"Empty or opaque cell {r+1}/{c+1}")
            else:
                require(not alpha.getbbox(), f"Unexpected content in cell {r+1}/{c+1}")


def matches_name(folder, value):
    # 中文名和英文名取自动作说明，与首页一致。带扩展名时只按动作条文件名查找。
    if value.endswith(".png"):
        return folder.name + ".png" == value
    labels = (folder.name, *move_labels(folder))
    return any(value.casefold() == name.casefold() for name in labels)


def resolve_move(value):
    value = value.strip()
    path = Path(value)
    if len(path.parts) == 1:
        matches = [folder for folder in LIBRARY.glob("*/*/*")
                   if folder.is_dir() and matches_name(folder, value)]
        require(len(matches) == 1, f"{len(matches)} matches for {value}. Specify community/actions/author/state/slug.")
        path = matches[0]
    elif not path.is_absolute():
        path = ROOT/path
    if path.suffix==".png" and path.name==path.parent.name+".png":
        path=path.parent
    require(path.is_dir() and path.resolve().is_relative_to(LIBRARY), path)
    return path, inspect_move(path)


def cells_for_move(folder, entry, count):
    if count==entry["frames"]:
        parts=[]
        for i in range(1,count+1):
            with Image.open(folder/f"{i:02d}.png") as im:
                parts.append(im.copy())
        return parts
    strip=folder / "fits" / f"{count}.png"
    require(strip.is_file(), f"No {count}-frame adaptation for {entry['name']}")
    with Image.open(strip) as im:
        require(im.mode=="RGBA" and im.size==(192*count,208),strip)
        return [im.crop(box(0,i)) for i in range(count)]


def assemble(base, frames, state):
    row = state["row"]-1
    count = state["frames"]
    require(len(frames)==count and len({im.tobytes() for im in frames})>1, state["id"])
    changed = base.copy()
    for col,im in enumerate(frames):
        require(im.mode=="RGBA" and im.size==CELL, state["id"])
        changed.paste(im,box(row,col))
    check_cells(changed)
    # 写入 PNG 后重新解码，逐像素验证替换范围、透明留白及视线区域。
    result = BytesIO()
    changed.save(result,format="PNG",optimize=True)
    with Image.open(BytesIO(result.getvalue())) as reopened:
        require(reopened.tobytes()==changed.tobytes(), "PNG readback mismatch")
        diff=ImageChops.difference(reopened,base)
        diff.paste((0,0,0,0),box(row,0,count))
        require(diff.getbbox(alpha_only=False) is None, "Pixels outside the selected cells changed")
    return result.getvalue()


def preview(frames,state):
    # 预览使用原生单格尺寸和 Mac 上观察到的时长。相邻相同画面可能被编码器合并。
    result=BytesIO()
    times=state["frame_durations_ms_observed_mac"]
    frames[0].save(result,format="WEBP",save_all=True,append_images=frames[1:],
                   loop=0,duration=times,lossless=True)
    with Image.open(BytesIO(result.getvalue())) as movie:
        duration=0
        for item in ImageSequence.Iterator(movie):
            item.load()
            duration+=item.info["duration"]
        require(movie.n_frames>=2 and duration==sum(times), "Preview timing mismatch")
    return result.getvalue()


def main():
    parser=argparse.ArgumentParser(description="Preview one replacement row in a new V2 PNG. Never installs it.")
    parser.add_argument("--base",default="C",help="A, B, C, an idle edition or a V2 sheet path")
    source=parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--source", help="A, B, C, an idle edition or a variant ID from archive/variants/manifest.json")
    source.add_argument("--action",help="Chinese or English title, slug, strip file name or repository folder")
    parser.add_argument("--state",choices=sorted(STATES))
    parser.add_argument("--out",type=Path,required=True)
    args=parser.parse_args()
    out = args.out
    loop = out.with_suffix(".webp")
    if out.suffix.lower()!=".png" or out.exists() or loop.exists():
        parser.error("Use a new .png path with a free matching .webp name")
    base=sheet(args.base)
    if args.action:
        folder, entry=resolve_move(args.action)
        state=STATES[args.state or entry["state"]]
        frames=cells_for_move(folder,entry,state["frames"])
    else:
        if not args.state:
            parser.error("--source requires --state")
        state=STATES[args.state]
        other=source_sheet(args.source, args.state)
        frames=[other.crop(box(state["row"]-1,k)) for k in range(state["frames"])]
    png=assemble(base,frames,state)
    movie=preview(frames,state)
    out.parent.mkdir(exist_ok=True,parents=True)
    with out.open("xb") as target:
        target.write(png)
    with loop.open("xb") as target:
        target.write(movie)
    print(state["id"],len(frames),"frames",loop)
    print(hashlib.sha256(png).hexdigest(),out)


if __name__=="__main__":
    main()
