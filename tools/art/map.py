"""NYC map 160x146 (v2): street grid, building blocks, parks, bridges, water texture."""
import json, os
from PIL import Image, ImageDraw
from common import *
import font3x5

W,H=160,146
AREAS = [
 ('bronx','The Bronx','BRONX',[(90,8),(104,4),(130,5),(154,8),(157,24),(151,37),(120,36),(98,38),(91,30),(88,16)],{'home':True}),
 ('harlem','Harlem','HARLEM',[(52,10),(66,6),(82,10),(85,18),(83,40),(54,40),(50,26)],{}),
 ('manhattan','Manhattan','MANHTN',[(52,44),(82,44),(81,60),(77,82),(70,100),(64,108),(58,102),(53,82),(49,60)],{}),
 ('queens','Queens','QUEENS',[(87,45),(100,44),(130,42),(152,45),(157,64),(153,84),(140,88),(110,87),(90,87),(87,70),(85,56)],{'shop':True}),
 ('brooklyn','Brooklyn','BROOKLYN',[(86,92),(110,91),(140,92),(147,103),(145,122),(132,135),(110,139),(92,138),(85,128),(83,112),(85,98)],{}),
 ('staten','Staten Island','STATEN IS',[(10,104),(24,96),(40,98),(47,110),(45,128),(35,138),(18,140),(8,131),(5,116)],{}),
]
LABEL_POS = {'bronx':(108,21),'harlem':(55,31),'manhattan':(52,64),'queens':(96,58),'brooklyn':(92,100),'staten':(8,118)}
MARKER_POS = {'bronx':(94,18),'harlem':(74,17),'manhattan':(62,74),'queens':(90,48),'brooklyn':(130,99),'staten':(30,104)}
PARKS = {  # (x0,y0,x1,y1) inclusive, inside their areas
 'central':(59,47,71,57),'vancortlandt':(132,26,142,31),'flushing':(110,66,124,78),'prospect':(104,110,115,121),'greenbelt':(18,124,30,132),
}

def mask_of(poly):
    m=Image.new('1',(W,H),0); ImageDraw.Draw(m).polygon(poly,fill=1); return m
def stamp(px, x, y, rows, clear=False):
    for j,r in enumerate(rows):
        for i,c in enumerate(r):
            if c in PAL: px[x+i,y+j]=PAL[c]+(255,)
            elif clear and c=='.' : px[x+i,y+j]=DIM+(255,)

L = {
'stadium':['...hhhhh...','.hhgggggmm.','hggmmhmmggm','hgmmh.hmmgm','hggmmhmmggm','.mmgggggmm.','...mmmmm...'],
'brownstones':['hhhh..........','gkgk.....hhhh.','gggghhhh.gkgk.','gkgkgkgk.gggg.','gggggggg.gkgk.','gkgkgkgk.gggg.','gmmggmmg.gmmg.'],
'skyline':[
 '.......h..........','.......h..........','......hgh.........','......hgh.....h...','..h...hgh....hgh..',
 '.hgh..hkh..h.hkh..','.hkh.hgggh.hghgh..','.hgh.hkkkh.hkhgh.h','hhkh.hgggh.hghkhhg','hghh.hkkkh.hkhghhk',
 'hkhghhgggh.hghkhhg','hghkhhkkkhhhkhghhk','hkhghhgggghhghkhhg','mmmmmmmmmmmmmmmmmm'],
'runway':['hhhhhhhhhhhhhhhhhhhhhh','m.m.m.m.m.m.m.m.m.m.m.','hhhhhhhhhhhhhhhhhhhhhh'],
'plane':['...h...','...h...','hhhhhhh','...h...','..hhh..'],
'globe':['.hhh.','hgmgh','hhhhh','hgmgh','.hhh.','..m..','.mmm.'],
'ferris':['..hhhhh..','.h..h..h.','h...h...h','h.h.h.h.h','hhhhghhhh','h.h.h.h.h','h...h...h','.h..h..h.','..hhhhh..','..m...m..','.m.....m.'],
'lighthouse':['.h.','hgh','.g.','.g.','.h.','.g.','.g.','mgm'],
'liberty':['.h.h.','..h..','.hgh.','..g..','.ggg.','.ggg.','.ggg.','mmmmm','.ddd.'],
'ferry':['...h....','.hhhhh..','mmmmmmm.'],
'pier':['hhhhh','m.m.m'],
}

def hsh(a,b): return (a*73856093 ^ b*19349663) & 0xffff

def build(labels=True):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); px=im.load()
    masks={a[0]:mask_of(a[3]) for a in AREAS}
    union=Image.new('1',(W,H),0)
    for m in masks.values(): union.paste(1,(0,0),m)
    U=union.load()
    # NJ shoreline (not tappable): sparse dither + a few piers
    njm=mask_of([(0,0),(42,0),(46,14),(44,34),(47,60),(42,80),(30,90),(14,96),(0,98)]).load()
    for y in range(H):
        for x in range(W):
            if njm[x,y] and x%2==0 and y%2==0: px[x,y]=DIM+(255,)
    font3x5.draw(im,14,40,'NJ',MID+(255,))
    # water texture: staggered wave dashes, with brighter glints sparsely
    for y in range(3,H,5):
        off=(y//5)%3*3
        for x in range(off,W,9):
            for k in range(3):
                xx=x+k
                if xx<W and not U[xx,y] and not njm[xx,y]:
                    px[xx,y]=(MID if (k==1 and hsh(x,y)%7==0) else DIM)+(255,)
    # land: street grid with building blocks
    for aid,m in masks.items():
        M=m.load()
        for y in range(H):
            for x in range(W):
                if not M[x,y]: continue
                edge=any(not(0<=x+dx<W and 0<=y+dy<H and M[x+dx,y+dy]) for dx,dy in((1,0),(-1,0),(0,1),(0,-1)))
                if edge: px[x,y]=MID+(255,); continue
                sx=(x%5==0); sy=(y%6==0)
                if sx or sy:
                    avenue=(sx and x%15==0) or (sy and y%18==0)
                    px[x,y]=(MID if avenue else BG)+(255,)
                else:
                    bx,by=x//5,y//6; lx,ly=x%5,y%6
                    v=hsh(bx,by)%9
                    if v==0 and 1<=lx<=3 and 1<=ly<=4:   # tall building block
                        px[x,y]=(INK if (ly==1 and lx==2) else MID)+(255,)
                    elif v in (1,2) and 2<=lx<=3 and 3<=ly<=4:  # low building
                        px[x,y]=MID+(255,)
                    else:
                        px[x,y]=DIM+(255,)
    # parks
    for name,(x0,y0,x1,y1) in PARKS.items():
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                border = x in (x0,x1) or y in (y0,y1)
                if border: px[x,y]=INK+(255,)
                else: px[x,y]=(INK if (x*3+y*5)%7==0 else MID)+(255,)
    # Central Park reservoir
    for (x,y) in [(65,49),(66,49),(64,50),(65,50),(66,50),(67,50),(65,51),(66,51)]: px[x,y]=BG+(255,)
    # bridges -------------------------------------------------------
    def deck(x0,x1,y,towers=()):
        for x in range(x0,x1+1): px[x,y]=HI+(255,); px[x,y+1]=MID+(255,)
        for t in towers: px[t,y-1]=HI+(255,); px[t,y-2]=HI+(255,)
    deck(73,85,93,(76,82))                 # Brooklyn Bridge
    for x in range(77,83): px[x,92-(1 if 78<x<81 else 0)-1]=MID+(255,)   # cable sag
    deck(77,87,88,(80,))                   # Williamsburg-ish (Manhattan->Brooklyn/Queens line)
    deck(81,86,58)                         # Queensboro
    deck(84,89,28,(86,))                   # Triborough/RFK (Harlem->Bronx)
    deck(44,50,22,(46,))                   # George Washington (NJ->Harlem)
    # Verrazzano (Staten -> Brooklyn): long suspension span with towers + cables
    y=120
    for x in range(46,85): px[x,y]=HI+(255,); px[x,y+1]=MID+(255,)
    for t in (54,76):
        for k in range(1,6): px[t,y-k]=HI+(255,)
    for x in range(54,77):
        sag=int(4*((x-65)/11.0)**2)
        px[x,y-5+sag if y-5+sag<y else y-1]=MID+(255,)
    # ferry route + Liberty + pier
    for i,x in enumerate(range(46,62)):
        yy=int(110+(x-46)*(-6)/16)
        if i%2==0: px[x,yy]=MID+(255,)
    stamp(px,48,112,L['ferry'])
    stamp(px,44,84,L['liberty'])
    # landmarks (clear their footprint to plain land first)
    def land(x,y,key):
        rows=L[key]
        for j,r in enumerate(rows):
            for i,c in enumerate(r):
                px[x+i,y+j]=(PAL[c] if c in PAL else DIM)+(255,)
    land(140,10,'stadium')
    land(61,12,'brownstones')
    land(56,84,'skyline')
    land(128,47,'runway'); stamp(px,138,51,L['plane'])
    stamp(px,115,69,L['globe'])
    land(130,122,'ferris')
    land(92,126,'brownstones')
    land(20,106,'lighthouse')
    if labels:
        for aid,_,lab,_,_ in AREAS:
            x,y=LABEL_POS[aid]
            for yy in range(y-1,y+6):
                for xx in range(x-1,x+font3x5.width(lab)+1): px[xx,yy]=BG+(255,)
            font3x5.draw(im,x,y,lab,HI+(255,))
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
    import sys
    for f in ['map/nyc-map-160x110.png','map/nyc-map-nolabels-160x110.png']:
        p=os.path.join(ROOT,f)
        if os.path.exists(p): os.remove(p)
    im,masks=build(True); save(im,'map/nyc-map-160x146.png')
    im2,_=build(False); save(im2,'map/nyc-map-nolabels-160x146.png')
    meta={'size':[W,H],'areas':[]}
    for aid,name,lab,poly,flags in AREAS:
        m=masks[aid]
        mk=Image.new('RGBA',(W,H),(0,0,0,0)); mk.paste(HI+(255,),(0,0),m)
        save(mk,f'map/masks/mask-{aid}.png'); save(outline(m),f'map/highlight/highlight-{aid}.png')
        meta['areas'].append({'id':aid,'name':name,'label':lab,'bbox':list(m.getbbox()),'label_xy':list(LABEL_POS[aid]),
            'marker_xy':list(MARKER_POS[aid]),'home':flags.get('home',False),'shop':flags.get('shop',False),
            'mask':f'masks/mask-{aid}.png','highlight':f'highlight/highlight-{aid}.png'})
    json.dump(meta,open(os.path.join(ROOT,'map/areas.json'),'w'),indent=1)
    b=Image.new('RGBA',(W,H),(0,0,0,255)); b.alpha_composite(im)
    b.alpha_composite(Image.open(os.path.join(ROOT,'map/highlight/highlight-manhattan.png')))
    for aid,f in [('bronx','home'),('queens','shop'),('manhattan','you-are-here')]:
        b.alpha_composite(Image.open(os.path.join(ROOT,f'markers/marker-{f}.png')),tuple(MARKER_POS[aid]))
    up(b,5).convert('RGB').save(f'/tmp/map2_{sys.argv[1] if len(sys.argv)>1 else "a"}.png')
