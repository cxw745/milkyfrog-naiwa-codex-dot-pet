import argparse
import json
import shutil
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

parser = argparse.ArgumentParser(description="Build a separate copy of the legacy gallery.")
parser.add_argument("destination", type=Path)
parser.add_argument("previews", type=Path)
parser.add_argument("carousel", type=Path)
args = parser.parse_args()
ROOT = Path(__file__).resolve().parents[2]
OUT = args.destination
OUT.mkdir(parents=True, exist_ok=False)
M=json.loads((ROOT/'assets/sprite-manifest.json').read_text())
tag=M['sha256'][:8]
a=Image.open(ROOT/'assets/milkyfrog-v2.png').convert('RGBA')
bg=Image.new('RGB',a.size,'white');bg.paste(a,(0,0),a)
bg.save(OUT/f'final-atlas-{tag}.png',optimize=True)
for stem in ['hero-four-screen','actions-zh','actions-en','gaze-directions','failed']:
 folder = args.carousel if stem == "hero-four-screen" else args.previews
 shutil.copy2(folder / (stem + ".gif"), OUT / f"{stem}-{tag}.gif")
# Original community-inspired infographic: use only project-owned character artwork and text.
W,H=1200,620;im=Image.new('RGB',(W,H),'white');d=ImageDraw.Draw(im)
def ft(sz):
 for p in ('/System/Library/Fonts/Hiragino Sans GB.ttc','/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'):
  try:return ImageFont.truetype(p,sz)
  except OSError:pass
 return ImageFont.load_default()
def t(x,y,s,n,col='#25312a',anchor=None):d.text((x,y),s,font=ft(n),fill=col,anchor=anchor)
t(48,30,'奶氏家族 · 奶家人的灵感档案',42,'#335a3e')
t(48,90,'The Nai family · community inspirations',24,'#66726a')
f=a.crop((0,0,192,208));f=f.resize((380,412),Image.Resampling.LANCZOS);im.paste(f,(10,135),f)
d.rounded_rectangle((420,142,1152,563),28,outline='#e4e9e5',width=2,fill='white')
t(450,170,'社区常见创作主题 / Fan-created themes',31,'#335a3e')
for i,(cn,en) in enumerate([('成熟奶蛙 / 奶家人','MilkyFrog / Nai family'),('幼态奶蛙 · 奶蛋','Little Naiwa · Milk Egg'),('奶鼠 · 奶狗 · 奶豆','Milk Mouse · Dog · Bean'),('十二生肖 · 十二星座 · 字母','Zodiac · Star signs · Letters')]):
 y=234+i*70;t(450,y,cn,28);t(450,y+34,en,20,'#66726a')
t(48,578,'仅展示本项目奶蛙；其他角色为社区创作主题，未收录外部素材。',22,'#66726a')
im.save(OUT/'community-inspirations.png',optimize=True)
print('README visual tag',tag)
