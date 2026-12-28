import argparse
from pathlib import Path

from PIL import Image


parser = argparse.ArgumentParser(description="Select A, B or C for each of the nine actions.")
parser.add_argument("rows", type=str.upper, help="Example: BBBBCBCBC")
parser.add_argument("output", type=Path)
args = parser.parse_args()
if len(args.rows) != 9 or set(args.rows) - set("ABC"):
    parser.error("Enter nine letters using A, B and C.")
root = Path(__file__).resolve().parent
sources = {key: Image.open(root / f"{key}.png") for key in "ABC"}
result = sources["B"].copy()
for row, key in enumerate(args.rows):
    # 第 1 行包含中性视线，末两行保留共用的方向视线。
    area = (0, row*208, 1536, (row+1)*208)
    result.paste(sources[key].crop(area), area)
with args.output.open("xb") as target:
    result.save(target, format="PNG", optimize=True)
