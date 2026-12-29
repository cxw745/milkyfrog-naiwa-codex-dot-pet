import argparse
from pathlib import Path

from PIL import Image, ImageSequence

from equip import sheet, box, preview
from action_gallery import ROOT, STATES


def export(name, library):
    state = STATES["idle"]
    master = sheet(name)
    folder = library/"cxw745"/"idle"/name
    folder.mkdir(parents=True,exist_ok=True)
    strip = master.crop(box(0, 0, state["frames"]))
    frames = [strip.crop(box(0, i)) for i in range(state["frames"])]
    files = [folder/f"{i:02}.png" for i in range(1,len(frames)+1)]
    output = folder/f"{name}.png"
    clip = folder/"preview.webp"
    for path in files+[output,clip]:
        if path.exists():
            raise FileExistsError(path)
    # 只取六个有效格，独立中性视线保持在完整安装图中。
    for img,path in zip(frames,files):
        img.save(path)
    strip.save(output)
    clip.write_bytes(preview(frames,state))
    with Image.open(clip) as animation:
        for pose,frame in zip(frames, ImageSequence.Iterator(animation),strict=True):
            if pose.tobytes()!=frame.convert("RGBA").tobytes():
                raise ValueError(f"Encoding mismatch in {clip}")


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--out",type=Path,default=ROOT/"community/actions")
    destination=parser.parse_args().out
    for edition in ["hold","inward","alternate","outward"]:
        export(edition,destination)
