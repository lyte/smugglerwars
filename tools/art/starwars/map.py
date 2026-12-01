"""Coruscant map 160x146: six stacked city levels (ref 02), white on blue, each level a tappable mask."""
import json, os, random
from PIL import Image, ImageDraw
from common import *
import font3x5

W,H=160,146
# id, name, label, y0, y1, x0, x1, flags, brightness (0 = darkest level)
LEVELS = [
 ('spires','Upper Spires','UPPER SPIRES',2,22,8,151,{},3),
 ('senate','Senate District','SENATE DISTRICT',26,46,4,155,{},3),
 ('uscru','Uscru Entertainment','USCRU ENTERTAINMENT',50,70,4,155,{},2),
 ('works','The Works','THE WORKS',74,94,4,155,{'shop':True},2),
 ('southern','Southern Underground','SOUTHERN UNDERGROUND',98,118,4,155,{'home':True},1),
 ('l1313','Level 1313','LEVEL 1313',122,143,8,151,{},0),
]
SLAB=9   # deck thickness at the bottom of each level (holds the label)
MARKER_POS = {'spires':(138,6),'senate':(140,30),'uscru':(140,54),'works':(140,78),'southern':(140,102),'l1313':(136,126)}

def mask_poly(x0,y0,x1,y1):
    c=3
    return [(x0+c,y0),(x1-c,y0),(x1,y0+c),(x1,y1),(x0,y1),(x0,y0+c)]
def mask_of(poly):
    m=Image.new('1',(W,H),0); ImageDraw.Draw(m).polygon(poly,fill=1); return m

def build(labels=True):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); px=im.load()
    P=lambda x,y,c: px.__setitem__((x,y),PAL[c]+(255,)) if 0<=x<W and 0<=y<H else None
    rnd=random.Random(1313)
    masks={}
    # --- between-level gaps: support pillars, hanging conduits, traffic lanes (not tappable)
    gaps=[(LEVELS[i][4]+1,LEVELS[i+1][3]-1) for i in range(len(LEVELS)-1)]
    for (g0,g1) in gaps:
        for x in range(0,W):
            if x%6==0: P(x,(g0+g1)//2,'d')           # traffic lane dashes
        for x in range(3,W,13): P(x,(g0+g1)//2,'m'); P(x+1,(g0+g1)//2,'h')  # speeders
        for px_ in (14,52,108,146):
            for y in range(g0,g1+1):
                P(px_,y,'d'); P(px_+1,y,'d'); P(px_+2,y,'m')
    for (lid,name,lab,y0,y1,x0,x1,flags,br) in LEVELS:
        m=mask_of(mask_poly(x0,y0,x1,y1)); masks[lid]=m; M=m.load()
        sy=y1-SLAB+1          # slab top row
        lit = ['d','m','g','h'][br]; body=['k','d','d','m'][br]; win=['m','g','h','h'][br]
        # background inside the level: faint grid (city depth)
        for y in range(y0,sy):
            for x in range(x0,x1+1):
                if M[x,y]: P(x,y,'k')
        for y in range(y0+1,sy,3):
            for x in range(x0,x1+1,4):
                if M[x,y]: P(x,y,'d')
        # skyline per level
        def tower(x,w,h,top='flat'):
            for yy in range(sy-h,sy):
                for xx in range(x,x+w):
                    if not (0<=xx<W) or not M[xx,yy]: continue
                    edge = xx==x
                    P(xx,yy, lit if edge else body)
                    if (xx-x)%2==1 and (yy-(sy-h))%3==1 and xx<x+w-1 and rnd.random()<0.7: P(xx,yy,win)
            if top=='spire':
                cx=x+w//2
                for k in range(1,5):
                    if sy-h-k>=y0: P(cx,sy-h-k,'h' if k==4 else lit)
            if top=='dome':
                r=w//2; cx=x+r
                for yy in range(-r//2,1):
                    for xx in range(-r,r+1):
                        if xx*xx+ (yy*2)**2 <= r*r and M[min(W-1,max(0,cx+xx)),max(y0,sy-h+yy-1)]:
                            P(cx+xx,sy-h+yy-1, lit if xx<0 else body)
        x=x0+2
        if lid=='spires':
            while x<x1-3:
                w=rnd.choice([3,3,4,5]); h=rnd.randint(7,sy-y0-1)
                tower(x,w,h,'spire' if rnd.random()<0.5 else 'flat'); x+=w+rnd.choice([0,1,1,2])
            for k in range(14): P(rnd.randint(x0+4,x1-4),rnd.randint(y0+1,y0+5),'h')   # sky traffic
        elif lid=='senate':
            tower(x0+20,24,6,'dome')          # rotunda
            for c in range(x0+48,x0+72,3): tower(c,2,8)   # columned hall
            for c in range(x0+48,x0+73): P(c,sy-9,'h')
            x=x0+78
            while x<x1-3:
                w=rnd.choice([4,5,6]); tower(x,w,rnd.randint(5,11)); x+=w+2
            for c in range(x0+3,x0+16): P(c,sy-3,'h')     # landing pad
            tower(x0+4,3,4)
        elif lid=='uscru':
            while x<x1-3:
                w=rnd.choice([4,5,6,7]); h=rnd.randint(5,11); tower(x,w,h)
                if rnd.random()<0.6:   # neon marquee
                    for xx in range(x,x+w): P(xx,sy-h-1,'h' if xx%2 else 'm')
                x+=w+1
            for xx in range(x0+30,x0+60,2): P(xx,y0+3,'h'); P(xx+1,y0+4,'g')   # holo-sign
        elif lid=='works':
            while x<x1-3:
                w=rnd.choice([6,8,9]); h=rnd.randint(5,9); tower(x,w,h)
                if rnd.random()<0.5:   # smokestack + smoke
                    sx=x+w-2
                    for yy in range(sy-h-4,sy-h): P(sx,yy,'m')
                    P(sx-1,sy-h-6,'d'); P(sx,sy-h-7,'d'); P(sx+1,sy-h-6,'d')
                x+=w+2
            # gantry crane
            for yy in range(y0+2,sy): P(x0+70,yy,'g')
            for xx in range(x0+62,x0+90): P(xx,y0+2,'g')
            for yy in range(y0+3,y0+8): P(x0+86,yy,'m')
            for xx in range(x0+84,x0+89): P(xx,y0+8,'h')
        elif lid=='southern':
            while x<x1-3:
                w=rnd.choice([3,4,5]); tower(x,w,rnd.randint(3,7)); x+=w+1
            for xx in range(x0,x1): 
                if xx%3: P(xx,y0+4,'d')                     # pipe run
            for xx in range(x0,x1,9): P(xx,y0+5,'m'); P(xx,y0+6,'m')
        else:  # level 1313: ruins, shacks, sludge, few lights
            while x<x1-3:
                w=rnd.choice([3,4,6]); h=rnd.randint(2,6); tower(x,w,h)
                if rnd.random()<0.3:   # broken top
                    P(x+1,sy-h,'k'); P(x+2,sy-h+1,'k')
                x+=w+rnd.choice([1,2,3])
            for k in range(10): P(rnd.randint(x0+3,x1-3),rnd.randint(y0+2,sy-4),'g')   # lone lights
        # deck slab (ref 02): bright edge, dashed light strip, underside
        for xx in range(x0,x1+1):
            for yy in range(sy,y1+1):
                if M[xx,yy]: P(xx,yy,'d')
            if M[xx,sy]: P(xx,sy,'h' if br>=2 else 'g' if br==1 else 'm')
            if M[xx,y1]: P(xx,y1,'m')
        for xx in range(x0+2,x1-1,6):
            for k in range(3):
                if M[xx+k,sy+4]: P(xx+k,sy+4,'m')
        for xx in range(x0+5,x1-3,9):
            if M[xx,sy+2]: P(xx,sy+2,'g'); P(xx,sy+6,'k'); P(xx+1,sy+6,'k')
        # hanging structures below the deck into the gap (decoration)
        if lid!='l1313':
            for xx in range(x0+6,x1-6,rnd.choice([11,13])):
                for k in range(rnd.randint(1,3)): P(xx,y1+1+k,'d')
        # outline sides of the level
        for yy in range(y0,y1+1):
            for xx in range(x0,x1+1):
                if M[xx,yy] and any(not(0<=xx+dx<W and 0<=yy+dy<H and M[xx+dx,yy+dy]) for dx,dy in((1,0),(-1,0),(0,-1))):
                    if yy<sy: P(xx,yy,'m')
        if labels:
            lx=x0+4; ly=y1-SLAB+3
            for yy in range(ly-1,ly+6):
                for xx in range(lx-1,lx+font3x5.width(lab)+1): P(xx,yy,'k')
            font3x5.draw(im,lx,ly,lab,HI+(255,))
            pass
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
    im,masks=build(True); save(im,'map/coruscant-map-160x146.png')
    im2,_=build(False); save(im2,'map/coruscant-map-nolabels-160x146.png')
    meta={'size':[W,H],'areas':[]}
    for (lid,name,lab,y0,y1,x0,x1,flags,br) in LEVELS:
        m=masks[lid]
        mk=Image.new('RGBA',(W,H),(0,0,0,0)); mk.paste(HI+(255,),(0,0),m)
        save(mk,f'map/masks/mask-{lid}.png'); save(outline(m),f'map/highlight/highlight-{lid}.png')
        meta['areas'].append({'id':lid,'name':name,'label':lab,'bbox':list(m.getbbox()),'label_xy':[x0+4,y1-SLAB+3],
            'marker_xy':list(MARKER_POS[lid]),'home':flags.get('home',False),'shop':flags.get('shop',False),
            'mask':f'masks/mask-{lid}.png','highlight':f'highlight/highlight-{lid}.png'})
    json.dump(meta,open(os.path.join(ROOT,'map/areas.json'),'w'),indent=1)
    b=Image.new('RGBA',(W,H),BG+(255,)); b.alpha_composite(im)
    b.alpha_composite(Image.open(os.path.join(ROOT,'map/highlight/highlight-uscru.png')))
    for aid,f in [('southern','home'),('works','shop'),('uscru','you-are-here')]:
        b.alpha_composite(Image.open(os.path.join(ROOT,f'markers/marker-{f}.png')),tuple(MARKER_POS[aid]))
    up(b,5).convert('RGB').save(f'/tmp/swmap_{sys.argv[1] if len(sys.argv)>1 else "a"}.png')
