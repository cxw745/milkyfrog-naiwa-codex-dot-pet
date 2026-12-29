import argparse
import csv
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
        with Image.open(path) as image:
            require(image.format == "PNG" and image.size == (192, 208) and image.mode == "RGBA", path)
            require(image.getbbox() and image.getchannel("A").getextrema()[0] == 0, path)
            frames.append(image.tobytes())
    require(len(set(frames)) > 1, folder)
    strip = folder / (slug + ".png")
    if strip.exists():
        with Image.open(strip) as image:
            require(image.size == (192 * count, 208) and image.mode == "RGBA", strip)
            for i, frame in enumerate(frames):
                require(image.crop((192*i, 0, 192*(i+1), 208)).tobytes() == frame, strip)
    preview = next((folder / n for n in ("preview.webp", "preview.gif") if (folder / n).is_file()), None)
    require(preview, folder)
    with Image.open(preview) as loop:
        require(loop.format in ("WEBP", "GIF") and 2 <= loop.n_frames <= 300 and loop.info.get("loop") == 0, preview)
        for frame in ImageSequence.Iterator(loop):
            frame.load()
            require(frame.info.get("duration", 0) > 0, preview)
    lines = (folder / "README.md").read_text().splitlines()
    heading = next((line[2:] for line in lines if line.startswith("# ")), slug)
    zh, _, en = heading.partition(" · ")
    return {"author": author, "state": state, "name": slug, "zh": zh, "en": en or zh,
            "path": folder.relative_to(ROOT).as_posix(), "frames": count, "preview": preview.name,
            "file": strip.name if strip.exists() else names[0], "smooth": (folder / "smooth.webp").is_file()}


def table(moves, lang):
    rows = ["<table>"]
    for index in range(0, len(moves), COLUMNS):
        rows.append("<tr>")
        for move in moves[index:index + COLUMNS]:
            path = quote(move["path"])
            name = html.escape(move[lang])
            state = move["state"]
            filename = html.escape(move["file"])
            extra = ""
            if move["smooth"]:
                extra = f' · <a href="{path}/smooth.webp">25 fps</a>'
            rows.append(
                f'<td align="center" width="25%"><a href="{path}/"><img src="{path}/{move["preview"]}" '
                f'width="192" alt="{name}"></a><br><b>{name}</b><br>'
                f'<a href="{path}/{quote(move["file"])}"><code>{filename}</code></a><br>'
                f'<a href="{path}/">{state}</a>{extra}<br><sub>@{html.escape(move["author"])}</sub></td>'
            )
        rows.append("</tr>")
    rows.append("</table>")
    return "\n".join(rows)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    with (ROOT / "tools/moves/catalog.tsv").open() as source:
        order = {row[1]: int(row[0]) for row in csv.reader(source, delimiter="\t")}
    moves = [inspect_move(p) for p in sorted(LIBRARY.glob("*/*/*")) if p.is_dir()]
    moves.sort(key=lambda m: order.get(m["name"], 999) if m["author"] == "cxw745" else 999)
    require(moves, LIBRARY)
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
