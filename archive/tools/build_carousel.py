import argparse
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

parser = argparse.ArgumentParser(description="Render four legacy panels in a new directory.")
parser.add_argument("destination", type=Path)
OUT = parser.parse_args().destination
OUT.mkdir(parents=True, exist_ok=False)
ROOT = Path(__file__).resolve().parents[2]
A=Image.open(ROOT/'assets/milkyfrog-v2.png').convert('RGBA')
assert A.size==(1536,2288)
M=json.loads((ROOT/'assets/sprite-manifest.json').read_text())
W,H=1280,960
WHITE='#ffffff'; INK='#25312a'; GREEN='#365b42'; MUTED='#66726a'; LINE='#e4e9e5'
SPECS=[
 ("空闲","Idle","向外揉肚","Outward belly rub","idle"),
 ("向右移动","Move right","向右爬行","Crawl right","running-right"),
 ("向左移动","Move left","向左爬行","Crawl left","running-left"),
 ("首次唤醒","First wake","挥手问候","Wave","waving"),
 ("鼠标悬停","Cursor hover","俯身大笑","Forward laugh","jumping"),
 ("任务失败","Task failed","低头沮丧","Downcast","failed"),
 ("等待输入","Input needed","摊手等待","Waiting","waiting"),
 ("执行任务","Working","托腮思考","Thinking","running"),
 ("任务完成","Result ready","仰身大笑","Reclined laugh","review"),
]
def font(size,bold=False):
 for path in ('/System/Library/Fonts/Hiragino Sans GB.ttc','/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc','/System/Library/Fonts/STHeiti Medium.ttc'):
  try:return ImageFont.truetype(path,size,index=1 if bold and 'Hiragino' in path else 0)
  except OSError:pass
 try:return ImageFont.truetype('DejaVuSans.ttf',size)
 except OSError:return ImageFont.load_default()
F={n:font(n) for n in [20,22,24,26,28,30,34,38,44,50]}
def draw(d,text,x,y,size,color=INK,anchor=None):
 d.text((x,y),text,font=F[size],fill=color,anchor=anchor)
def cell(row,t):
 ds=M['states'][row]['frame_durations_ms_observed_mac'];v=t%sum(ds);c=0
 while v>=ds[c]:v-=ds[c];c+=1
 return A.crop((c*192,row*208,(c+1)*192,(row+1)*208))
def put(im,fr,box):
 x,y,w,h=box;fr=fr.resize((w,h),Image.Resampling.LANCZOS);im.paste(fr,(x,y),fr)
def base(page,cn,en):
 im=Image.new('RGB',(W,H),WHITE);d=ImageDraw.Draw(im)
 draw(d,'MILKYFROG 奶蛙',50,24,26,GREEN)
 draw(d,'CODEX DOT & PET',1230,24,22,MUTED,'rt')
 d.line((50,71,1230,71),fill=LINE,width=2)
 draw(d,cn,640,94,44,GREEN,'mt')
 draw(d,en,640,153,24,MUTED,'mt')
 d.line((50,884,1230,884),fill=LINE,width=2)
 for i in range(4):
  x=600+i*27
  d.ellipse((x,918,x+13,931),fill=GREEN if i==page else LINE)
 draw(d,f'{page+1:02}/04',1230,908,24,MUTED,'rt')
 return im,d
def overview(t):
 im,d=base(0,'奶家人的工位伴侣 · 九种动态','Nine animated desktop actions · 16 gaze directions')
 for r,(tr,en,act,ae,state) in enumerate(SPECS):
  x=50+(r%3)*400;y=202+(r//3)*225
  d.rounded_rectangle((x,y,x+380,y+214),radius=17,outline=LINE,width=1)
  # Fit the entire sprite at consistent source scale, no crop-based size changes.
  put(im,cell(r,t),(x+4,y+7,180,195))
  draw(d,f'{r+1:02}',x+195,y+34,22,MUTED)
  draw(d,act,x+195,y+70,30,GREEN)
  # English text uses short names so it remains comfortably inside the card.
  short=['Belly rub','Crawl right','Crawl left','Wave','Forward laugh','Downcast','Waiting','Thinking','Reclined laugh'][r]
  draw(d,short,x+195,y+111,20,MUTED)
  draw(d,state,x+195,y+151,20,GREEN)
 return im
groups=[('日常与移动','Idle & movement'),('互动与情绪','Interaction & emotion'),('工作流与结果','Workflow & result')]
def detail(page,t):
 cn,en=groups[page-1];im,d=base(page,cn,en)
 for i in range(3):
  r=(page-1)*3+i;tr,te,act,ae,state=SPECS[r];x=50+i*400
  d.rounded_rectangle((x,215,x+380,848),radius=24,outline=LINE,width=2)
  draw(d,f'{r+1:02}',x+25,238,28,GREEN)
  draw(d,f'{state}',x+355,239,22,MUTED,'rt')
  put(im,cell(r,t),(x+2,286,376,407))
  draw(d,act,x+190,690,38,GREEN,'mt')
  draw(d,ae,x+190,738,22,MUTED,'mt')
  d.line((x+34,773,x+346,773),fill=LINE,width=1)
  draw(d,tr+' / '+te,x+190,800,24,INK,'mt')
 return im
# 每屏 2.5 秒，动作时序保持原样。
DURATIONS=[2500]*4
STEP=120
# Single shared palette keeps white background and prevents color flashing across slides.
samples=[overview(0),detail(1,0),detail(2,280),detail(3,400)]
palette_canvas=Image.new('RGB',(640,480),'white')
for i,s in enumerate(samples):palette_canvas.paste(s.resize((320,240),Image.Resampling.LANCZOS),((i%2)*320,(i//2)*240))
palette=palette_canvas.quantize(colors=256)
frames=[];dur=[]
for page,ms in enumerate(DURATIONS):
 for t in range(0,ms,STEP):
  f=overview(t) if page==0 else detail(page,t)
  frames.append(f.quantize(palette=palette,dither=Image.Dither.NONE));dur.append(min(STEP,ms-t))
frames[0].save(OUT/'hero-four-screen.gif',save_all=True,append_images=frames[1:],duration=dur,loop=0,disposal=1,optimize=True)
for i,s in enumerate(samples):s.save(OUT/f'carousel-panel-{i+1}.png',optimize=True)
print(f'Four screens, {sum(DURATIONS)/1000:.1f}s, {len(frames)} samples, {W}×{H}, all-white background.')
