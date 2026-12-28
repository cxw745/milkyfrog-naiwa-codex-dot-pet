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
 ('idle','Idle',[1680,660,660,840,840,1920]),
 ('running-right','Crawl right',[120]*7+[220]),
 ('running-left','Crawl left',[120]*7+[220]),
 ('waving','Wave',[140]*3+[280]),
 ('jumping','Hover: forward laugh',[140]*4+[280]),
 ('failed','Failed',[140]*7+[240]),
 ('waiting','Waiting',[150]*5+[260]),
 ('running','Working: thinking',[120]*5+[220]),
 ('review','Result: reclined laugh',[150]*5+[280]),
]
BG='#f6f2e9'; INK='#35312e'; MUTED='#8d8274'; ACCENT='#e4ab38'
def font(n):
 try:return ImageFont.truetype('DejaVuSans.ttf',n)
 except OSError:return ImageFont.load_default()
def gif(frames,path,ds,loop=0):
 frames[0].save(path,save_all=True,append_images=frames[1:],duration=ds,loop=loop,disposal=2,optimize=True)
def placed(im,wh=(240,250),scale=.98,shadow=False):
 c=Image.new('RGB',wh,BG); im=im.resize((round(im.width*scale),round(im.height*scale)),Image.Resampling.LANCZOS)
 c.paste(im,((wh[0]-im.width)//2,(wh[1]-im.height)//2),im);return c
for r,(key,label,ds) in enumerate(SPEC):
 frames=[placed(cell(r,c)) for c in range(len(ds))]
 gif(frames,DEST/f'{key}.gif',ds)
 for c in range(8):
  exists=cell(r,c).getchannel('A').getbbox() is not None
  if exists != (c<len(ds) or (r==0 and c==6)): raise ValueError(f'Unexpected alpha cell r={r} c={c}')
gaze=Image.new('RGB',(920,940),BG); d=ImageDraw.Draw(gaze)
d.text((24,17),'MilkyFrog / 16 gaze directions',font=font(28),fill=INK)
for i in range(16):
 im=cell(9+i//8,i%8).resize((176,191),Image.Resampling.LANCZOS)
 if not im.getchannel('A').getbbox():raise ValueError(f'Missing gaze {i}')
 x=(i%4)*230+27;y=(i//4)*218+53
 gaze.paste(im,(x,y),im);d.text((x+88,y+187),f'{i*22.5:g}°',font=font(16),fill=INK,anchor='mt')
gaze.save(DEST/'gaze-directions.png',optimize=True)
gif([placed(cell(9+i//8,i%8)) for i in range(16)],DEST/'gaze-directions.gif',[180]*16)
# Sequence actual state frames: wave, forward laugh, reclined laugh, thinking.
# Hero remains art-first; captured client states are illustrative, not live app recording.
hero=[]; durations=[]
for r in (3,4,8,7):
 for c,ms in enumerate(SPEC[r][2]):
  canvas=Image.new('RGB',(560,310),BG)
  draw=ImageDraw.Draw(canvas); draw.rounded_rectangle((15,15,545,295),radius=24,fill='#fffaf0')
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
