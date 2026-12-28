import json
import subprocess
import sys
from pathlib import Path

from PIL import Image


here = Path(__file__).resolve().parent
base = Path(sys.argv[1]).resolve()
ffmpeg = sys.argv[2] if len(sys.argv)>2 else "ffmpeg"
states = json.loads((here.parents[1]/"assets/sprite-manifest.json").read_text())["states"]
Path("source").mkdir(exist_ok=True)
subprocess.run(["clang++","-std=c++17","-O3",here/"animate.cpp","-o","motion"],check=True)
for code in (1,5,7,8,9,10,11,12,13):
    original, = (base/"stills").glob(f"NW_S{code:02d}_*.png")
    subprocess.run([ffmpeg,"-nostdin","-v","error","-y","-i",original,"-f","rawvideo",
                    "-pix_fmt","rgba",f"source/{code:02d}.rgba"],check=True)
for row,state in enumerate(states,1):
    size = "1536x1024" if row in (2,3) else "1024x1536"
    reference, = (base/"keys").glob(f"NW_A{row:02d}_*")
    folder=base/"client-keys"/reference.name
    folder.mkdir(parents=True,exist_ok=True)
    count=state["frames"]
    with subprocess.Popen(["./motion",str(row),str(count),"-1"],stdout=subprocess.PIPE) as render:
        subprocess.run([ffmpeg,"-v","error","-y","-f","rawvideo","-s",size,"-pix_fmt","rgba","-i","-",
                        "-threads","2","-start_number","1",folder/"%02d.png"],stdin=render.stdout,check=True)
        assert render.wait()==0
    for path in sorted(folder.glob("*.png")):
        with Image.open(path) as frame:
            x,y,r,b=frame.getbbox()
            if min(x,y,frame.width-r,frame.height-b)==0:
                print("Review edge",path)
