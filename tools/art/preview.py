import os, glob
from PIL import Image, ImageDraw, ImageFont
from common import *
HERE=os.path.dirname(os.path.abspath(__file__))
REPO=os.path.abspath(os.path.join(HERE, '..', '..'))
ROOT=os.path.join(REPO, 'static', 'art', 'classic')
FD=os.path.join(REPO, 'static', 'fonts')
P8=ImageFont.truetype(os.path.join(FD, 'PressStart2P-Regular.ttf'), 8)
P16=ImageFont.truetype(os.path.join(FD, 'PressStart2P-Regular.ttf'), 16)
A=lambda rel: Image.open(os.path.join(ROOT,rel)).convert('RGBA')
GAP=24
mocks=sorted(glob.glob(os.path.join(ROOT,'mockups/*-360x640.png')))
cols=6
MW=cols*360+(cols+1)*GAP
im=Image.new('RGBA',(MW,4000),BG+(255,)); d=ImageDraw.Draw(im); d.fontmode='1'
d.text((GAP,GAP),'SMUGGLERWARS // CLASSIC WORLD // PHASE 1 ART',font=P16,fill=HI)
d.text((GAP,GAP+24),'PALETTE #000000 #0A3A0A #1A8C1A #33FF33 #B6FFB6 + ACCENTS #E04E3C #E8963A #4A1610 (ALERTS ONLY) ·  MOCKUPS 360x640 @1X  ·  ASSETS ENLARGED (NEAREST)  ·  ART BY FUTURISTICVLAD',font=P8,fill=INK)
for i,c in enumerate([BG,DIM,MID,INK,HI,RED,ORANGE,DKRED]):
    d.rectangle([MW-GAP-8*40+i*40,GAP,MW-GAP-8*40+i*40+31,GAP+31],fill=c,outline=MID)
y0=GAP+60
for i,f in enumerate(mocks):
    x=GAP+(i%cols)*(360+GAP); y=y0+(i//cols)*(640+GAP+16)
    d.text((x,y),os.path.basename(f).replace('-360x640.png','').upper(),font=P8,fill=INK)
    im.alpha_composite(Image.open(f).convert('RGBA'),(x,y+14))
    d.rectangle([x-1,y+13,x+360,y+14+640],outline=DIM)
y=y0+2*(640+GAP+16)+GAP
d.line([GAP,y,MW-GAP,y],fill=MID); y+=GAP
def put(img,x,y,n,label):
    d.text((x,y),label,font=P8,fill=INK)
    b=up(img,n); im.alpha_composite(b,(x,y+14)); d.rectangle([x-1,y+13,x+b.width,y+14+b.height],outline=DIM)
    return b.width, b.height+14
# row 1: map 4x + highlight demo + masks
x=GAP
w,h=put(A('map/nyc-map-160x146.png'),x,y,4,'MAP 160x146 @4X'); x+=w+GAP
m=A('map/nyc-map-160x146.png'); demo=Image.new('RGBA',m.size,(0,0,0,0)); demo.alpha_composite(m); demo.alpha_composite(A('map/highlight/highlight-queens.png'))
w2,_=put(demo,x,y,4,'SELECTED QUEENS (HIGHLIGHT OVERLAY)'); x+=w2+GAP
mx=x
for i,a in enumerate(['bronx','harlem','manhattan','queens','brooklyn','staten']):
    put(A(f'map/masks/mask-{a}.png'),mx+(i%2)*(160*2+GAP),y+(i//2)*(146*2+14+8),2,f'MASK {a.upper()}')
y+=max(h,3*(292+22))+GAP
# row 2: icons 6x
x=GAP
groups=[('ITEMS','icons/items'),('GEAR','icons/gear'),('PACKS','icons/packs')]
for gname,folder in groups:
    for f in sorted(glob.glob(os.path.join(ROOT,folder,'*.png'))):
        n=os.path.basename(f)[:-4].replace('item-','').replace('gear-','').replace('pack-','').upper()
        put(Image.open(f).convert('RGBA'),x,y,6,n); x+=96+GAP
y+=96+14+GAP; x=GAP
for f in sorted(glob.glob(os.path.join(ROOT,'icons/settings/*.png'))):
    put(Image.open(f).convert('RGBA'),x,y,6,os.path.basename(f)[5:-4].upper()); x+=96+GAP
for f in sorted(glob.glob(os.path.join(ROOT,'icons/alerts/*.png'))):
    put(Image.open(f).convert('RGBA'),x,y,6,'ALERT '+os.path.basename(f)[5:-4].upper()); x+=96+GAP
for f in ['you-are-here','home','shop']:
    put(A(f'markers/marker-{f}.png'),x,y,12,('MK '+f).upper()); x+=96+GAP
y+=120+14+GAP; x=GAP
for f in ['panel-9slice-24','button-9slice-24','button-primary-9slice-24','button-pressed-9slice-24','button-disabled-9slice-24','button-danger-9slice-24']:
    put(A(f'ui/{f}.png'),x,y,5,f.replace('-9slice-24','').upper()); x+=120+GAP
put(A('ui/header-bar-24x8.png'),x,y,5,'HEADER'); x+=120+GAP
put(A('ui/header-bar-alert-24x8.png'),x,y,5,'HEADER ALERT'); x+=120+GAP
y+=120+14+GAP; x=GAP
for f in ['dez/dez-idle-32','dez/dez-hurt-32','enemy/kowalski-idle-32','enemy/kowalski-attack-32','enemy/deputy-idle-32']:
    put(A(f'sprites/{f}.png'),x,y,6,f.split('/')[1].upper()); x+=192+GAP
put(A('sprites/dez/dez-portrait-48.png'),x,y,6,'DEZ PORTRAIT 48'); x+=288+GAP
w,h=put(A('title/title-card-classic-128x32.png'),x,y,4,'TITLE CARD 128x32')
put(A('title/wordmark-smugglerwars-stacked.png'),x,y+h+GAP,3,'WORDMARK STACKED')
y+=288+14+GAP
put(A('title/wordmark-smugglerwars.png'),GAP,y,4,'WORDMARK'); y+=18*4+14+GAP
im=im.crop((0,0,MW,y))
im.save(os.path.join(ROOT,'preview-classic.png')); print(im.size)
