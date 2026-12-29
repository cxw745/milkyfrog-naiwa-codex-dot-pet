import argparse
import hashlib
import html
import json
import re
from pathlib import Path
from urllib.parse import quote

from PIL import Image, ImageSequence

ROOT = Path(__file__).resolve().parents[1]
LIBRARY = ROOT / "community/actions"
STATES = {s["id"]: s for s in json.loads((ROOT / "assets/sprite-manifest.json").read_text())["states"]}
BEGIN = "<!-- BEGIN ACTION GALLERY -->"
END = "<!-- END ACTION GALLERY -->"
COLUMNS = 4


def require(ok, path):
    if not ok:
        raise ValueError(str(path))


def inspect_strip(path,count):
    require(path.is_file() and not path.is_symlink(),path)
    with Image.open(path) as strip:
        require(strip.format=="PNG" and not strip.is_animated and strip.mode=="RGBA",path)
        require(strip.size==(192*count,208),path)
        parts=[]
        for i in range(count):
            cell=strip.crop((192*i,0,192*(i+1),208))
            require(cell.getbbox() and cell.getchannel("A").getextrema()[0]==0,path)
            parts.append(cell.tobytes())
        require(len(set(parts))>1,path)
        return parts


def inspect_loop(path, expected_ms=None):
    require(not path.is_symlink(), path)
    elapsed = 0
    with Image.open(path) as loop:
        require(loop.format in ("WEBP","GIF") and 2<=loop.n_frames<=300 and loop.info.get("loop")==0,path)
        for frame in ImageSequence.Iterator(loop):
            frame.load()
            ms = frame.info.get("duration",0)
            require(ms == 40 if expected_ms is None else ms > 0, path)
            elapsed += ms
    if expected_ms is not None:
        require(elapsed == expected_ms, f"{path} plays for {elapsed} ms, expected {expected_ms} ms")


def move_labels(folder):
    # 只读首行，不用逐个解码整个动作库，也可识别尚未生成索引的新投稿。
    note = folder / "README.md"
    require(folder.resolve() == folder and note.is_file() and not note.is_symlink(), note)
    with note.open(encoding="utf-8-sig") as stream:
        title = stream.readline().strip()
    require(title.startswith("# ") and "<!--" not in title, note)
    zh, _, en = title[2:].partition(" · ")
    require(zh.strip() and en.strip(), note)
    return zh.strip(), en.strip()


def inspect_move(folder):
    author, state, slug = folder.relative_to(LIBRARY).parts
    require(state in STATES and folder.resolve() == folder, folder)
    require(all(re.fullmatch(r"[\w.-]+", name) for name in (author, slug)), folder)
    count = STATES[state]["frames"]
    names = [f"{i:02}.png" for i in range(1, count + 1)]
    require(sorted(p.name for p in folder.glob("[0-9][0-9].png")) == names, folder)
    frames = []
    for name in names:
        path = folder / name
        require(not path.is_symlink(), path)
        with Image.open(path) as image:
            require(image.format == "PNG" and not image.is_animated and image.size == (192, 208) and image.mode == "RGBA", path)
            require(image.getbbox() and image.getchannel("A").getextrema()[0] == 0, path)
            frames.append(image.tobytes())
    require(len(set(frames)) > 1, folder)
    strip = folder / (slug + ".png")
    if strip.exists():
        require(inspect_strip(strip,count)==frames,strip)
    # 只有作者提供了对应帧数，才能把这个动作改到另一种时长的状态。
    fits=folder/"fits"
    require(not fits.is_symlink(),fits)
    supported={count}
    for fit in sorted(fits.glob("*.png")):
        require(fit.stem in {"4","5","6","8"}, fit)
        amount=int(fit.stem)
        parts=inspect_strip(fit,amount)
        if amount==count:
            require(parts==frames,fit)
        supported.add(amount)
    preview = next((folder / n for n in ("preview.webp", "preview.gif") if (folder / n).is_file()), None)
    require(preview, folder)
    inspect_loop(preview, sum(STATES[state]["frame_durations_ms_observed_mac"]))
    if (folder/"smooth.webp").is_file():
        inspect_loop(folder/"smooth.webp")
    zh, en = move_labels(folder)
    return {"author": author, "state": state, "name": slug, "zh": zh, "en": en,
            "path": folder.relative_to(ROOT).as_posix(), "frames": count, "preview": preview.name,
            "frame_counts": sorted(supported),
            "file": strip.name if strip.exists() else names[0], "smooth": (folder / "smooth.webp").is_file()}


def card_name(move):
    # 只为本项目生成的展示图建立缓存键，动作帧或时序变化后不再使用旧图。
    directory = ROOT / move["path"]
    timing = STATES[move["state"]]["frame_durations_ms_observed_mac"]
    digest = hashlib.sha256(json.dumps(timing).encode())
    for index in range(1, move["frames"] + 1):
        digest.update((directory / f"{index:02}.png").read_bytes())
    return f"{move['name']}-{digest.hexdigest()[:8]}.webp"


def display_image(move):
    # 新投稿直接采用作者提供的循环图，贡献者无需安装 macOS 排版工具。
    if move["author"] == "cxw745":
        card = Path("assets/preview/cards") / card_name(move)
        if (ROOT / card).is_file():
            return card.as_posix()
    return f"{move['path']}/{move['preview']}"


def table(moves, lang):
    if not moves:
        return ""
    rows = ["<table>"]
    for index in range(0, len(moves), COLUMNS):
        rows.append("<tr>")
        for move in moves[index:index + COLUMNS]:
            path = quote(move["path"])
            name = html.escape(move[lang])
            state = move["state"]
            filename = html.escape(move["file"])
            image = quote(display_image(move))
            extra = f' · <a href="{path}/smooth.webp">25 fps</a>' if move["smooth"] else ""
            credit = "" if move["author"] == "cxw745" else f'<br><sub>@{html.escape(move["author"])}</sub>'
            rows.append(
                f'<td align="center" width="25%"><a href="{path}/"><img src="{image}" '
                f'width="200" alt="{name}"></a><br><b>{name}</b><br>'
                f'<a href="{path}/{quote(move["file"])}"><code>{filename}</code></a><br>'
                f'<sub>{state}{extra}</sub>{credit}</td>'
            )
        rows.append("</tr>")
    rows.append("</table>")
    return "\n".join(rows)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    moves = [inspect_move(p) for p in sorted(LIBRARY.glob("*/*/*")) if p.is_dir()]
    idle_order = ["hold","inward","alternate","outward"]
    def placement(item):
        if item["author"]=="cxw745" and item["state"]=="idle" and item["name"] in idle_order:
            return (0,idle_order.index(item["name"]),item["path"])
        return (1,STATES[item["state"]]["row"],item["path"])
    moves.sort(key=placement)
    files = {LIBRARY / "index.json": json.dumps(moves, ensure_ascii=False, indent=2) + "\n"}
    for lang, name in (("zh", "README.md"), ("en", "README.en.md")):
        path = ROOT / name
        old = path.read_text()
        require(old.count(BEGIN) == old.count(END) == 1 and old.index(BEGIN) < old.index(END), path)
        start = old.index(BEGIN) + len(BEGIN)
        files[path] = old[:start] + "\n" + table(moves, lang) + "\n" + old[old.index(END):]
    for path, text in files.items():
        require(not path.is_symlink(), path)
        if not path.exists() or path.read_text() != text:
            require(not args.check, f"Stale gallery: {path}")
            path.write_text(text)
    print(f"{len(moves)} actions / {sum(m['frames'] for m in moves)} frames")


if __name__ == "__main__":
    main()
