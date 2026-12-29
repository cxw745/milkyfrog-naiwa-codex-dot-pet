import hashlib
import json
import sys
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


root = Path(__file__).resolve().parents[1]
source = Path(sys.argv[1])
assets = root / "assets"
dest = assets / "preview"
manifest = json.loads((assets / "sprite-manifest.json").read_text())
frames = json.loads((assets / "hd-frames.json").read_text())
ink = "#173d34"
muted = "#536f66"
accent = "#f6bd4d"
rule = "#e3ebe6"
titles = [
    ("九种桌宠动作", "Nine desktop actions"),
    ("待机与移动", "At rest and on the move"),
    ("问候与表情", "Greetings and reactions"),
    ("陪你工作", "While you work"),
]
actions = [
    ("向外揉肚", "Outward belly rub", "空闲", "Idle"),
    ("向右爬行", "Crawl right", "向右移动", "Move right"),
    ("向左爬行", "Crawl left", "向左移动", "Move left"),
    ("挥手问候", "Wave", "首次唤醒", "First wake"),
    ("捧腹大笑", "Belly laugh", "鼠标悬停", "Hover"),
    ("低头沮丧", "Head down", "任务失败", "Task failed"),
    ("摊手等待", "Palms up", "等待输入", "Input needed"),
    ("托腮思考", "Chin rest", "执行任务", "Working"),
    ("仰头大笑", "Head-back laugh", "结果就绪", "Result ready"),
]


@lru_cache(None)
def font(size, bold, chinese):
    if chinese:
        path = Path("/System/Library/Fonts/Hiragino Sans GB.ttc")
        if path.exists():
            return ImageFont.truetype(str(path),size,index=int(bold))
        style = "Bold" if bold else "Regular"
        return ImageFont.truetype(f"/usr/share/fonts/opentype/noto/NotoSansCJK-{style}.ttc",size,index=2)
    style = "Arial Bold" if bold else "Arial"
    path = Path(f"/System/Library/Fonts/Supplemental/{style}.ttf")
    fallback = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(str(path) if path.exists() else fallback,size)


def label(im,xy,text,size,bold=False,color=ink,anchor="lm"):
    face = font(size,bold,any(ord(char)>255 for char in text))
    context = ImageDraw.Draw(im)
    box = context.textbbox(xy,text,font=face,anchor=anchor)
    assert box[0]>=0 and box[2]<=im.width and box[1]>=0 and box[3]<=im.height, text
    context.text(xy,text,font=face,anchor=anchor,fill=color)


@lru_cache(150)
def artwork(path,width,height):
    with Image.open(source/path) as im:
        im.thumbnail((width,height),Image.Resampling.LANCZOS)
        return im.copy()


def place(im,path,x,y,w,h,baseline=False):
    frame = artwork(path,w,h)
    top = y-frame.height if baseline else y-frame.height//2
    im.paste(frame,(x-frame.width//2,top),frame)


def pose(row,ms):
    # 短轮播从待机动作开始时取样，预览完整循环见单项 GIF。
    if row == 0:
        ms += 1680
    durations = manifest["states"][row]["frame_durations_ms_observed_mac"]
    tick = ms % sum(durations)
    for path,duration in zip(frames[row],durations,strict=True):
        if tick < duration:
            return path
        tick -= duration


def page(index):
    im = Image.new("RGB",(1680,1120),"white")
    draw = ImageDraw.Draw(im)
    draw.rounded_rectangle((56,47,74,105),radius=9,fill=accent)
    label(im,(94,76),"MilkyFrog",52,True)
    label(im,(364,76),"奶蛙",44,True)
    label(im,(1620,75),"CODEX   /   DOT  +  PET",26,True,muted,"rm")
    draw.line((56,138,1624,138),fill=rule,width=2)
    label(im,(60,205),titles[index][0],49,True)
    label(im,(1620,204),titles[index][1],34,False,muted,"rm")
    for j in range(4):
        x = 60+390*j
        draw.rounded_rectangle((x,1055,x+378,1064),radius=4,fill=accent if j==index else rule)
    for col in (1,2):
        draw.line((60+520*col,286,60+520*col,997),fill=rule,width=2)
    if index==0:
        for y in (512,767):
            draw.line((60,y,1620,y),fill=rule,width=2)
        for row,(cn,en,_,_) in enumerate(actions):
            x = 60+520*(row%3)+253
            y = 385+255*(row//3)
            label(im,(x,y-45),cn,39,True)
            label(im,(x,y+5),en,28,False,muted)
            label(im,(x,y+55),manifest["states"][row]["id"],22,True,muted)
    else:
        for col in range(3):
            row = (index-1)*3+col
            cn,en,trigger,english = actions[row]
            x = 320+520*col
            label(im,(x,316),f'{row+1:02d}   /   '+manifest["states"][row]["id"],27,True,muted,"mm")
            label(im,(x,839),cn,44,True,ink,"mm")
            label(im,(x,897),en,32,True,ink,"mm")
            label(im,(x,971),trigger+"  /  "+english,28,False,muted,"mm")
    return im


def animate(index,ms):
    im = templates[index].copy()
    if index==0:
        for row in range(9):
            place(im,pose(row,ms),180+520*(row%3),367+255*(row//3),245,254)
    else:
        for col in range(3):
            row = (index-1)*3+col
            place(im,pose(row,ms),320+520*col,779,454,490,True)
    return im


def versioned(path):
    name = path.stem+"-"+hashlib.sha256(path.read_bytes()).hexdigest()[:8]+path.suffix
    path.replace(path.with_name(name))
    print(name,flush=True)


def design(name,items):
    im = Image.new("RGB",(1680,760),"white")
    width = 1600//len(items)
    for index,(n,cn,en) in enumerate(items):
        path, = (source / "archive/early-hd/stills").glob(f"NW_S{n:02d}_*.png")
        x = 40+width*index+width//2
        place(im,path.relative_to(source),x,605,width-10,563,True)
        label(im,(x,661),cn,34,True,ink,"mm")
        label(im,(x,708),en,25,False,muted,"mm")
    path = dest/(name+".png")
    im.save(path)
    versioned(path)


design("hd-views",[(1,"抱肚待机","Idle"),(2,"正面","Front"),(3,"侧面","Side"),(4,"背面","Back")])
design("hd-crawl",[(6,"向左爬行","Crawl left"),(5,"向右爬行","Crawl right")])
design("hd-emotions",[(7,"托腮","Thinking"),(9,"沮丧","Sad"),(8,"俯笑","Belly laugh"),(12,"仰笑","Head-back laugh")])
design("hd-gestures",[(10,"挥手","Wave"),(11,"摊手","Palms up"),(13,"眨眼","Blink")])
templates=[page(i) for i in range(4)]
samples=[animate(i,t) for i,t in enumerate([0,0,155,375])]
palette = Image.new("RGB",(1680,1120),"white")
for i,im in enumerate(samples):
    palette.paste(im.resize((840,560)),(840*(i%2),560*(i//2)))
palette = palette.quantize(256)
colors = palette.getpalette()
white_slot = max(range(256),key=lambda i:sum(colors[i*3:i*3+3]))
colors[white_slot*3:white_slot*3+3] = [255,255,255]
palette.putpalette(colors)
for i,im in enumerate(samples):
    im.save(dest/f"carousel-panel-{i+1}.png")


def sequence():
    # 每屏 2.5 秒，动作时序保持原样。
    for i in range(4):
        boundaries={0,2500}
        for r in (range(9) if i==0 else range((i-1)*3,i*3)):
            t=-1680 if r==0 else 0
            while t<2500:
                for duration in manifest["states"][r]["frame_durations_ms_observed_mac"]:
                    t+=duration
                    if t<2500:
                        boundaries.add(20*round(t/20))
        marks=sorted(boundaries)
        for start,end in zip(marks,marks[1:]):
            frame=animate(i,start).quantize(palette=palette,dither=Image.Dither.NONE)
            frame.info["duration"]=end-start
            yield frame


hero=dest/"hd-four-screen.gif"
animation=sequence()
next(animation).save(hero,save_all=True,append_images=animation,loop=0,disposal=1,optimize=False)
(dest/"hero-four-screen.gif").write_bytes(hero.read_bytes())
print("Hero",hashlib.sha256(hero.read_bytes()).hexdigest()[:8])
