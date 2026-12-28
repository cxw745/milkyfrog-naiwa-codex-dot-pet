"""Create consistent, compact GIF previews from the accepted sprite assets.

Requires Pillow. No network calls, third-party reference artwork, or app changes.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import json, hashlib
ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / 'assets/milkyfrog-v2.png'
DEST = ROOT / 'assets/preview'
DEST.mkdir(parents=True, exist_ok=True)
A=Image.open(SRC).convert('RGBA')
CELL=(192,208); CANVAS=(1536,2288)
if A.size!=CANVAS: raise ValueError(f'Expected {CANVAS}, got {A.size}')
def cell(r,c):return A.crop((c*192,r*208,(c+1)*192,(r+1)*208))
SPEC=[
 ('idle','Idle: small outward belly circles and blink',[1680,660,660,840,840,1920]),
 ('running-right','Crawl right',[120]*7+[220]),
 ('running-left','Crawl left',[120]*7+[220]),
 ('waving','Wave',[140]*3+[280]),
 ('jumping','Hover: forward laugh',[140]*4+[280]),
 ('failed','Failed',[140]*7+[240]),
 ('waiting','Waiting',[150]*5+[260]),
 ('running','Working: thinking',[120]*5+[220]),
 ('review','Result: reclined laugh',[150]*5+[280]),
]
BG='#ffffff'; INK='#35312e'; MUTED='#8d8274'; ACCENT='#e4ab38'
def font(n):
 for name in ('DejaVuSans.ttf','/System/Library/Fonts/Supplemental/Arial.ttf'):
  try:return ImageFont.truetype(name,n)
  except OSError:continue
 return ImageFont.load_default(size=n)
def gif(frames,path,ds,loop=0):
 frames[0].save(path,save_all=True,append_images=frames[1:],duration=ds,loop=loop,disposal=2,optimize=True)
def placed(im,wh=(480,500),scale=1.96,shadow=False):
 c=Image.new('RGB',wh,BG); im=im.resize((round(im.width*scale),round(im.height*scale)),Image.Resampling.LANCZOS)
 c.paste(im,((wh[0]-im.width)//2,(wh[1]-im.height)//2),im);return c
for r,(key,label,ds) in enumerate(SPEC):
 frames=[placed(cell(r,c)) for c in range(len(ds))]
 gif(frames,DEST/f'{key}.gif',ds)
 for c in range(8):
  exists=cell(r,c).getchannel('A').getbbox() is not None
  if exists != (c<len(ds) or (r==0 and c==6)): raise ValueError(f'Unexpected alpha cell r={r} c={c}')
gaze=Image.new('RGB',(1380,1410),BG); d=ImageDraw.Draw(gaze)
d.text((36,26),'MilkyFrog / 16 gaze directions',font=font(42),fill=INK)
for i in range(16):
 im=cell(9+i//8,i%8).resize((264,286),Image.Resampling.LANCZOS)
 if not im.getchannel('A').getbbox():raise ValueError(f'Missing gaze {i}')
 x=(i%4)*345+40;y=(i//4)*327+79
 gaze.paste(im,(x,y),im);d.text((x+132,y+280),f'{i*22.5:g}°',font=font(24),fill=INK,anchor='mt')
gaze.save(DEST/'gaze-directions.png',optimize=True)
gif([placed(cell(9+i//8,i%8)) for i in range(16)],DEST/'gaze-directions.gif',[180]*16)
# Sequence actual state frames: wave, forward laugh, reclined laugh, thinking.
# Hero remains art-first; captured client states are illustrative, not live app recording.
hero=[]; durations=[]
for r in (3,4,8,7):
 for c,ms in enumerate(SPEC[r][2]):
  canvas=Image.new('RGB',(560,310),BG)
  draw=ImageDraw.Draw(canvas); draw.rounded_rectangle((15,15,545,295),radius=24,fill='#ffffff')
  im=cell(r,c).resize((230,249),Image.Resampling.LANCZOS)
  canvas.paste(im,(298,30),im)
  draw.text((35,86),'MilkyFrog',font=font(37),fill=INK)
  draw.text((37,135),'Codex Dot & Pet',font=font(17),fill=MUTED)
  draw.rounded_rectangle((37,187,252,222),radius=14,fill='#f6ddb1')
  draw.text((48,195),SPEC[r][1],font=font(14),fill=INK)
  hero.append(canvas);durations.append(ms)
gif(hero,DEST/'hero.gif',durations)
# A frame layout with representative pose plus factual size numbers.
sheet=Image.new('RGB',(720,325),BG); d=ImageDraw.Draw(sheet)
d.text((24,18),'Character / pose & proportion reference',font=font(23),fill=INK)
for i,(r,c,label) in enumerate([(0,0,'Neutral front/three-quarter'),(1,2,'Right-facing crawl'),(2,2,'Left-facing crawl')]):
 img=cell(r,c); x=i*240+24; y=44
 sheet.paste(img,(x,y),img)
 d.text((i*240+120,261),label,font=font(13),fill=INK,anchor='mt')
 bbox=img.getchannel('A').getbbox()
 d.text((i*240+120,288),f'Visible bbox: {bbox[2]-bbox[0]} × {bbox[3]-bbox[1]} px',font=font(12),fill=MUTED,anchor='mt')
sheet.save(DEST/'character-views.png',optimize=True)
m={'format':'V2','width':A.width,'height':A.height,'cell_width':192,'cell_height':208,'columns':8,'rows':11,
   'neutral_look_frame':{'row':1,'column':7},'gaze_directions':16,'sha256':hashlib.sha256(SRC.read_bytes()).hexdigest(),
   'states':[{'id':k,'artwork':l,'row':i+1,'frames':len(ds),'frame_durations_ms_observed_mac':ds} for i,(k,l,ds) in enumerate(SPEC)]}
(ROOT/'assets/sprite-manifest.json').write_text(json.dumps(m,indent=2,ensure_ascii=False)+'\n')
print('Preview generated; SHA-256:',m['sha256'])

# White-background, bilingual 3×3 animated overview, avoiding GitHub's striped tables.
# This uses the same actual state durations; each cell loops independently.
def cjk_font(n):
 for name in ('/System/Library/Fonts/Hiragino Sans GB.ttc','/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc','/System/Library/Fonts/STHeiti Medium.ttc'):
  try:return ImageFont.truetype(name,n)
  except OSError:pass
 return font(n)
labels_zh=['向外揉肚','向右爬行','向左爬行','挥手问候','悬停俯笑','低头沮丧','摊手等待','托腮思考','完成仰笑']
labels_en=['Belly rub','Crawl right','Crawl left','Wave','Hover laugh','Downcast','Waiting','Thinking','Result laugh']
def make_grid(lang):
    labels=labels_zh if lang=='zh' else labels_en
    face=cjk_font(36) if lang=='zh' else font(36)
    timeline=[]
    for t in range(0,6600,120):
        screen=Image.new('RGB',(1350,1170),'white')
        d=ImageDraw.Draw(screen)
        for r,(_,_,ds) in enumerate(SPEC):
            cur=t%sum(ds); c=0
            while cur>=ds[c]:
                cur-=ds[c];c+=1
            im=cell(r,c)
            x=(r%3)*450+81;y=(r//3)*390+6
            im=im.resize((288,312),Image.Resampling.LANCZOS)
            screen.paste(im,(x,y),im)
            d.text(((r%3)*450+225,(r//3)*390+336),f'{r+1:02d} · {labels[r]}',font=face,fill=INK,anchor='mt')
        timeline.append(screen)
    gif(timeline,DEST/f'actions-{lang}.gif',[120]*len(timeline))
make_grid('zh')
make_grid('en')

# Compact white-background hero: three distinctive live-like poses at measured row timing.
# Each column is its own loop, so the preview is not a client screen recording.
def hero_banner(lang):
    arr=[];labels=['托腮思考','悬停俯笑','完成仰笑'] if lang=='zh' else ['Thinking','Hover laugh','Result laugh']
    title='奶家人的工位伴侣' if lang=='zh' else 'A desk buddy for the Nai family'
    sub='9 种动作  ·  16 方向跟随  ·  5 套可选' if lang=='zh' else '9 actions  ·  16 gaze directions  ·  5 variants'
    typeface=cjk_font if lang=='zh' else font
    for t in range(0,2880,120):
        screen=Image.new('RGB',(1440,624),'white');d=ImageDraw.Draw(screen)
        d.text((720,32),title,font=typeface(51),fill='#335a3e',anchor='mt')
        d.text((720,107),sub,font=typeface(30),fill='#817866',anchor='mt')
        for i,r in enumerate([7,4,8]):
            x=i*480;ds=SPEC[r][2]
            cursor=t%sum(ds);c=0
            while cursor>=ds[c]:
                cursor-=ds[c];c+=1
            d.ellipse((x+77,170,x+403,496),outline='#f0f0f0',width=2)
            im=cell(r,c).resize((371,402),Image.Resampling.LANCZOS)
            screen.paste(im,(x+54,134),im)
            d.text((x+240,565),labels[i],font=typeface(38),fill='#335a3e',anchor='mt')
        arr.append(screen)
    gif(arr,DEST/f'hero-{lang}.gif',[120]*len(arr))
hero_banner('zh')
hero_banner('en')

# Keep the original cream promotional animation as an archival source;
# interleave it with the newer white preview. No visual copy is removed.
classic=ROOT/'assets/history/hero-classic.gif'
if classic.exists():
    def carousel_frames(path):
        im=Image.open(path);frames=[];durations=[]
        for n in range(im.n_frames):
            im.seek(n);f=im.convert('RGB');dst=Image.new('RGB',(1120,620),'white')
            ratio=min(1120/f.width,620/f.height)
            f=f.resize((int(f.width*ratio),int(f.height*ratio)),Image.Resampling.LANCZOS)
            dst.paste(f,((1120-f.width)//2,(620-f.height)//2))
            frames.append(dst);durations.append(im.info.get('duration',120))
        return frames,durations
    # The original file is also kept at its familiar public path.
    (DEST/'hero.gif').write_bytes(classic.read_bytes())
    for language in ('zh','en'):
        a,ad=carousel_frames(classic);b,bd=carousel_frames(DEST/f'hero-{language}.gif')
        gif(a+b,DEST/f'hero-carousel-{language}.gif',ad+bd)
