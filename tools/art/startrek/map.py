"""Vel'Shara (Orion) city map 160x146: six districts split by canals, each with its own
texture and landmark; masks, highlights and areas.json. Hand-authored landmark stamps."""
import json, os
from PIL import Image, ImageDraw
from common import *
import font3x5

W,H=160,146
# (id, name, label lines, unused, flags). District shapes come from the canal network in district(); canals keep masks apart.
AREAS = [
 ('jade-bazaar','Jade Bazaar',['JADE','BAZAAR'],None,{'shop':True}),
 ('syndicate-spire','Syndicate Spire',['SPIRE'],None,{}),
 ('spice-docks','Spice Docks',['SPICE','DOCKS'],None,{}),
 ('undergrove','Undergrove',['UNDER','GROVE'],None,{}),
 ('old-quarter','Old Quarter',['OLD QTR'],None,{'home':True}),
 ('emerald-baths','Emerald Baths',['EMERALD','BATHS'],None,{}),
]
LABEL_POS = {'jade-bazaar':(8,14),'syndicate-spire':(62,8),'spice-docks':(110,12),'undergrove':(8,76),'old-quarter':(62,74),'emerald-baths':(110,76)}
MARKER_POS = {'jade-bazaar':(40,46),'syndicate-spire':(88,48),'spice-docks':(126,46),'undergrove':(40,124),'old-quarter':(88,124),'emerald-baths':(126,124)}

import math
def gy(x): return 65+3*math.sin(x/13.0)            # Grand Canal centreline (east-west)
def wx(y): return 55+2*math.sin(y/11.0)            # West Canal (north-south)
def ex(y): return 104+2.5*math.sin(y/9.0+1)        # East Canal
def coast(y): return 145+3*math.sin(y/8.0)+(2 if 60<y<74 else 0)   # sea to the east
def city(x,y):
    return (x>3+1.5*math.sin(y/7.0) and y>3+1.5*math.sin(x/9.0) and y<142-1.5*math.sin(x/8.0) and x<coast(y))
def district(x,y):
    """which district (index into AREAS) a pixel belongs to, or None for canal/sea/outskirts"""
    if not city(x,y): return None
    g=gy(x)
    if abs(y-g)<3.5: return None
    if abs(x-wx(y))<2.5 or abs(x-ex(y))<2.5: return None
    col=0 if x<wx(y) else (1 if x<ex(y) else 2)
    row=0 if y<g else 1
    return row*3+col
_ORDER=['jade-bazaar','syndicate-spire','spice-docks','undergrove','old-quarter','emerald-baths']
def all_masks():
    ms={a:Image.new('1',(W,H),0) for a in _ORDER}
    P={a:ms[a].load() for a in _ORDER}
    for y in range(H):
        for x in range(W):
            d=district(x+.5,y+.5)
            if d is not None: P[_ORDER[d]][x,y]=1
    return ms
def hsh(a,b): return (a*73856093 ^ b*19349663) & 0xffff

L = {
# Syndicate Spire: needle tower, lit window bands, antenna (original design)
'spire': G('''
.....h.....
.....h.....
.....g.....
....hgs....
....hgs....
....hks....
...hhgss...
...hgggs...
...hgkgs...
...hgggs...
..hhgggss..
..hgkgkgs..
..hgggggs..
..hgkgkgs..
.hhgggggss.
.hgggggggs.
.hgkgkgkgs.
.hgggggggs.
hhgggggggss
hgkgkgkgkgs
mmmmmmmmmmm
'''),
# Jade Bazaar: great market dome
'dome': G('''
.......g.......
.......h.......
.....hhllm.....
...hhllllllm...
..hllllllllmm..
.hlllllllllllm.
.hllllllllllmm.
hhhhhhhhhhhhhhh
h.h.h.h.h.h.h.h
h.h.h.h.h.h.h.h
mmmmmmmmmmmmmmm
'''),
'stall': G('''
lhlhl
ddddd
.g.g.
'''),
# Spice Docks
'crane': G('''
hhhhhhh
.s...h.
.s...g.
.s.....
.s.....
.s.....
sss....
'''),
'freighter': G('''
.....hh.....
...mmhhmm...
mmmmmmmmmmmm
.dmdmdmdmdd.
'''),
'warehouse': G('''
ssssssssss
sgsgsgsgss
dddddddddd
'''),
# Undergrove: giant canopy trees, glowing fungus
'tree': G('''
..llll..
.llhlll.
lllllldl
llhllldl
.lldlld.
...ss...
...ss...
'''),
# Old Quarter: fountain plaza, old roofs
'fountain': G('''
...h...
..hmh..
.hmmmh.
hmmhmmh
.hmmmh.
..hmh..
...h...
'''),
'house': G('''
.ss.
ssss
gkgg
gggg
'''),
# Emerald Baths: domed bathhouse + colonnade
'bathhouse': G('''
......hh......
....hhllll....
...hlllllll...
..hllllllllm..
..hllllllllm..
hhhhhhhhhhhhhh
h.h.h.h.h.h.h.
h.h.h.h.h.h.h.
h.h.h.h.h.h.h.
llllllllllllll
'''),
'pool': G('''
.lllllllllll.
lmmmmmmmmmmml
lmmhmmmmmmmml
lmmmmmmhmmmml
lmmmmmmmmhmml
.lllllllllll.
'''),
'pool-round': G('''
..lllll..
.lmmmmml.
lmmhmmmml
lmmmmmhml
.lmmmmml.
..lllll..
'''),
'skiff': G('''
.h..
mmmm
.dd.
'''),
}

def build(labels=True):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); px=im.load()
    masks=all_masks()
    union=Image.new('1',(W,H),0)
    for m in masks.values(): union.paste(1,(0,0),m)
    U=union.load()
    def put(x,y,c):
        if 0<=x<W and 0<=y<H: px[x,y]=PAL[c]+(255,)
    def stamp(x,y,key,clear=None):
        for j,r in enumerate(L[key]):
            for i,c in enumerate(r):
                if c in PAL: put(x+i,y+j,c)
                elif clear: put(x+i,y+j,clear)
    # outskirts (not tappable): sparse dither; sea + canals: staggered wave ticks
    for y in range(H):
        for x in range(W):
            if not city(x+.5,y+.5) and x<coast(y+.5)-1 and x%3==0 and y%3==0: put(x,y,'d')
    for y in range(2,H,4):
        off=(y//4)%3*3
        for x in range(off,W,8):
            for k in range(2):
                xx=x+k
                if xx<W and not U[xx,y] and (city(xx+.5,y+.5) or xx>=coast(y+.5)-1):
                    px[xx,y]=PAL['m' if (hsh(x,y)%9==0 and k==0) else 'd']+(255,)
    # district fills
    for aid,m in masks.items():
        M=m.load()
        for y in range(H):
            for x in range(W):
                if not M[x,y]: continue
                edge=any(not(0<=x+dx<W and 0<=y+dy<H and M[x+dx,y+dy]) for dx,dy in((1,0),(-1,0),(0,1),(0,-1)))
                if edge: put(x,y,'m'); continue
                v=hsh(x//4,y//4)
                if aid=='jade-bazaar':          # market: stall blocks with striped awnings, lantern goods
                    lx,ly=x%7,y%6
                    if lx==0 or ly==0: c='k'
                    elif ly==1: c=('l' if (x//7+y//6)%2 else 'm') if lx%2 else 'h'
                    elif ly==3 and lx in (2,4): c='g'
                    else: c='d'
                elif aid=='syndicate-spire':     # tall dark blocks with lit windows
                    if x%7==0 or y%8==0: c='k'
                    else: c='g' if (x%7 in (2,4) and y%8 in (2,4,6) and v%3) else 'd'
                elif aid=='spice-docks':        # yards, crates, rail lines
                    if y%6==0: c='s' if x%2==0 else 'k'
                    elif x%9==0: c='k'
                    else: c='s' if (x%9 in (2,3,5,6) and y%6 in (2,3) and v%2) else 'd'
                elif aid=='undergrove':          # dark forest floor, rare fungus glints
                    hh=hsh(x,y)%97
                    c='h' if hh==0 else ('s' if hh in (1,2) else 'd')
                elif aid=='old-quarter':         # crooked lanes, salmon roofs, lamp-lit windows
                    off=(y//7)%2*4
                    lx,ly=(x+off)%8,y%7
                    if lx==0 or ly==0: c='k'
                    elif ly==1: c='s'
                    elif ly in (3,5) and lx in (2,5) and hsh((x+off)//8,y//7)%3==0: c='g'
                    else: c='d'
                else:                            # emerald baths: paved terraces, stone kerbs
                    if y%9==0: c='l'
                    elif x%12==0 and y%9<5: c='k'
                    else: c='d'
                put(x,y,c)
    # ---------------- canals: bridges and boats ----------------
    def bridge_h(x0,x1,y):
        for x in range(x0,x1+1): put(x,y,'h'); put(x,y+1,'g')
        put(x0,y-1,'h'); put(x1,y-1,'h')
    def bridge_v(x,y0,y1):
        for y in range(y0,y1+1): put(x,y,'h'); put(x+1,y,'g')
    bridge_h(51,59,30); bridge_h(100,109,34); bridge_h(51,59,108); bridge_h(100,109,100)
    bridge_v(28,59,71); bridge_v(80,60,70); bridge_v(124,59,70)
    stamp(64,63,'skiff'); stamp(38,63,'skiff'); stamp(112,64,'skiff')
    # sea traffic east of the docks
    stamp(150,26,'skiff'); stamp(151,88,'skiff'); stamp(149,120,'skiff')
    # ---------------- landmarks ----------------
    # Jade Bazaar: great dome on a cleared plaza, stall rows
    for y in range(28,42):
        for x in range(12,36): put(x,y,'k' if (x+y)%2 else 'd')
    stamp(16,29,'dome')
    # Syndicate Spire: tower over a ring plaza
    for y in range(36,52):
        for x in range(64,98):
            dx=(x-80.5)/15; dy=(y-44)/7
            r=dx*dx+dy*dy
            if r<=1: put(x,y,'l' if r>0.72 else 'k')
    stamp(75,23,'spire')
    for (x,y) in [(66,16),(92,16)]:          # syndicate banners
        for j in range(5): put(x,y+j,'s'); put(x+1,y+j,'s')
        put(x,y+5,'s')
    # Spice Docks: warehouses, cranes, piers into the sea + freighters
    stamp(111,26,'warehouse',clear='k'); stamp(111,36,'warehouse',clear='k'); stamp(120,50,'warehouse',clear='k')
    stamp(130,30,'crane'); stamp(127,13,'crane')
    for y in (18,34,46):
        for x in range(137,156): 
            if not district(x+.5,y+.5) is not None or x>=136: put(x,y,'h'); put(x,y+1,'s')
    stamp(146,13,'freighter'); stamp(147,38,'freighter')
    # Undergrove: dense canopy trees and a winding glow-path
    for (x,y) in [(6,84),(16,80),(26,84),(36,80),(44,86),(8,96),(20,94),(32,98),(44,100),(6,110),(16,108),(28,112),(40,114),
                  (8,124),(20,122),(32,126),(44,128),(14,134),(36,134)]:
        stamp(x,y,'tree')
    path=[(50,72),(46,80),(42,90),(38,96),(30,104),(26,112),(28,122),(36,132),(40,140)]
    for (a,b),(c,d) in zip(path,path[1:]):
        n=max(abs(c-a),abs(d-b))
        for i in range(n+1):
            put(round(a+(c-a)*i/n),round(b+(d-b)*i/n),'g')
    # Old Quarter: chequered fountain plaza
    for y in range(93,108):
        for x in range(69,92): put(x,y,'k' if (x+y)%2 else 'd')
    stamp(77,97,'fountain')
    # Emerald Baths: bathhouse, pools, colonnade
    stamp(115,89,'bathhouse',clear='k')
    stamp(110,101,'pool',clear='k'); stamp(126,104,'pool-round',clear='k'); stamp(111,111,'pool-round',clear='k'); stamp(123,115,'pool',clear='k')
    for x in range(110,140,3): put(x,128,'h'); put(x,129,'l'); put(x,130,'l')
    for x in range(109,141): put(x,131,'h')
    if labels:
        for aid,_,lab,_,_ in AREAS:
            x,y=LABEL_POS[aid]
            wmax=max(font3x5.width(l) for l in lab)
            for yy in range(y-1,y+6*len(lab)):
                for xx in range(x-1,x+wmax+1): put(xx,yy,'k')
            for i,l in enumerate(lab): font3x5.draw(im,x,y+6*i,l,HI+(255,))
    return im, masks

def outline(m):
    M=m.load(); o=Image.new('RGBA',(W,H),(0,0,0,0)); P=o.load()
    for y in range(H):
        for x in range(W):
            if M[x,y] and any(not(0<=x+dx<W and 0<=y+dy<H and M[x+dx,y+dy]) for dx,dy in((1,0),(-1,0),(0,1),(0,-1))):
                P[x,y]=HI+(255,)
    edge={(x,y) for y in range(H) for x in range(W) if P[x,y][3]}
    for y in range(H):
        for x in range(W):
            if M[x,y] and (x,y) not in edge and any((x+dx,y+dy) in edge for dx,dy in((1,0),(-1,0),(0,1),(0,-1))):
                P[x,y]=INK+(255,)
    return o

if __name__=='__main__':
    im,masks=build(True); save(im,'map/velshara-map-160x146.png')
    im2,_=build(False); save(im2,'map/velshara-map-nolabels-160x146.png')
    meta={'world':'startrek','city':"Vel'Shara",'size':[W,H],'areas':[]}
    for aid,name,lab,poly,flags in AREAS:
        m=masks[aid]
        mk=Image.new('RGBA',(W,H),(0,0,0,0)); mk.paste(HI+(255,),(0,0),m)
        save(mk,f'map/masks/mask-{aid}.png'); save(outline(m),f'map/highlight/highlight-{aid}.png')
        meta['areas'].append({'id':aid,'name':name,'label':' '.join(lab),'bbox':list(m.getbbox()),'label_xy':list(LABEL_POS[aid]),
            'marker_xy':list(MARKER_POS[aid]),'home':flags.get('home',False),'shop':flags.get('shop',False),
            'mask':f'masks/mask-{aid}.png','highlight':f'highlight/highlight-{aid}.png'})
    json.dump(meta,open(os.path.join(ROOT,'map/areas.json'),'w'),indent=1)
    b=Image.new('RGBA',(W,H),(0,0,0,255)); b.alpha_composite(im)
    b.alpha_composite(Image.open(os.path.join(ROOT,'map/highlight/highlight-spice-docks.png')))
    for aid,f in [('old-quarter','home'),('jade-bazaar','shop'),('spice-docks','you-are-here')]:
        b.alpha_composite(Image.open(os.path.join(ROOT,f'markers/marker-{f}.png')),tuple(MARKER_POS[aid]))
    import sys; up(b,5).convert('RGB').save('/tmp/st_map_%s.png'%(sys.argv[1] if len(sys.argv)>1 else 'x'))
