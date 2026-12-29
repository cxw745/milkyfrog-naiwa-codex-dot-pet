import csv
import json
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[2]
states = {item["id"]: item for item in json.loads((root / "assets/sprite-manifest.json").read_text())["states"]}
renderer, portrait, target, *only = sys.argv[1:]
with Path(__file__).with_name("catalog.tsv").open() as source:
    for index, slug, state, zh, en in csv.reader(source, delimiter="\t"):
        if only and slug not in only:
            continue
        output = Path(target) / "cxw745" / state / slug
        if output.exists():
            raise FileExistsError(output)
        delays = states[state]["frame_durations_ms_observed_mac"]
        subprocess.run([renderer, portrait, index, str(len(delays)), str(output), *map(str, delays)], check=True)
        description = f"""# {zh} · {en}

![{zh} / {en}](preview.webp)

**{state}** · {len(delays)} 帧 / frames · {', '.join(map(str, delays))} ms

[动作条 / Row PNG]({slug}.png) · [高清帧 / HD frames](hd/) · [25 fps 演示 / Smooth demo](smooth.webp)

cxw745 · C 版可选动作，基于奶蛙正面原画的二维改编。只替换对应状态的有效帧。<br>
Optional 2D interpretation using the front portrait. Replace only the active cells for this state in C.

[制作与参考 / Source and references](../../../../../tools/moves/) · [CC BY-NC-SA 4.0](../../../../../LICENSE-ASSETS.md)
"""
        (output / "README.md").write_text(description)
        print(index, slug, flush=True)
