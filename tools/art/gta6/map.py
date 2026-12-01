"""Vice City map 160x146: mainland (Little Havana, Downtown), Vice Port, Starfish Island in the bay,
Vice Beach barrier island; streets, palms, sand, cranes, containers, causeways, water texture."""
import json, os, math
from PIL import Image, ImageDraw
from common import *
import font3x5

W,H=160,146
def ellipse(cx,cy,rx,ry,n=28):
    return [(round(cx+rx*math.cos(2*math.pi*i/n)),round(cy+ry*math.sin(2*math.pi*i/n))) for i in range(n)]
AREAS = [
 ('havana','Little Havana','L. HAVANA',[(4,10),(20,6),(43,8),(46,20),(45,46),(44,71),(30,73),(6,71),(3,50),(2,28)],{'home':True}),
 ('downtown','Downtown','DOWNTOWN',[(51,8),(80,6),(90,10),(92,24),(90,44),(92,62),(84,71),(52,71),(50,40)],{}),
 ('starfish','Starfish Island','ISLAND',ellipse(108,52,9,12),{'shop':True}),
 ('port','Vice Port','VICE PORT',[(4,83),(40,81),(60,84),(78,82),(92,86),(94,104),(88,118),(92,132),(70,140),(40,138),(10,138),(3,122),(5,100)],{}),
 ('beach','Vice Beach','BEACH',[(124,4),(138,3),(147,7),(149,40),(149,80),(146,110),(143,134),(134,141),(127,137),(122,100),(121,64),(123,30)],{}),
]
LABEL_POS = {'havana':(8,38),'downtown':(53,52),'starfish':(97,66),'port':(8,104),'beach':(126,70)}
MARKER_POS = {'havana':(32,22),'downtown':(78,38),'starfish':(105,43),'port':(72,92),'beach':(128,24)}

def mask_of(poly):
    m=Image.new('1',(W,H),0); ImageDraw.Draw(m).polygon(poly,fill=1); return m
def hsh(a,b): return (a*73856093 ^ b*19349663) & 0xffff

L = {  # tiny landmark stamps ('.' = leave as is)
'palm':['t.t.t','.ttt.','..g..','..g..'],
'palm_s':['t.t','.g.','.g.'],
'skyline':[
 '........h.........','.......hth........','.......hth....h...','..h....hth...hth..','.hth...hth...hth..',
 '.hth..hgtgh..htht.','.htth.hgtgh.hhtth.','hhtth.hgtgh.htgth.','htgthhhgtghhhtgthh','htgthhggtgghhtgthg',
 'htgthhgttgghhtgthg','htgthggttggghtgthg','mmmmmmmmmmmmmmmmmm'],
'crane':['hhhhhhhhh','.h.h..h..','..hh.....','..hh.....','.hggh....','.h..h....','.h..h....','.h..h....','mm..mm...'],
'cruise':['......hm.......','..hhhhhhhhhh...','.hthhthhthhth..','hhhhhhhhhhhhhhh','.mmmmmmmmmmmmm.','..ddddddddddd..'],
'boat':['.h..','hhhm'],
'mansion':['mmmm','hhhh','hgkh','tttt'],
'deco':['mm','th','hh'],
'deco2':['tt','mh','hh'],
'tower':['h','t','h'],
'lifeguard':['mm','h.'],
'domino':['hhhh','hkkh','hkkh','hhhh'],
'warehouse':['mmmmmm','gggggg','gkgkgg'],
'stadium':['.hhhhh.','hgtttgh','hgtttgh','.hhhhh.'],
}

def build(labels=True):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); px=im.load()
    P=lambda x,y,c: px.__setitem__((x,y),PAL[c]+(255,)) if 0<=x<W and 0<=y<H else None
    masks={a[0]:mask_of(a[3]) for a in AREAS}
    union=Image.new('1',(W,H),0)
    for m in masks.values(): union.paste(1,(0,0),m)
    U=union.load()
    # ---- water: staggered wave dashes (plum), sparse teal glints; open ocean east of the beach gets teal swell
    for y in range(2,H,4):
        off=(y//4)%3*3
        for x in range(off,W,8):
            for k in range(3):
                xx=x+k
                if xx<W and not U[xx,y]:
                    ocean = xx>=149
                    P(xx,y,'t' if (ocean and k==1) or (k==1 and hsh(x,y)%6==0) else 'd')
    # river/canal between the mainland areas: brighter teal current lines
    for y in range(73,83):
        for x in range(0,96):
            if not U[x,y] and y in (76,79) and (x+y)%5<2: P(x,y,'t')
    for y in range(8,72):
        for x in range(46,51):
            if not U[x,y] and (y%5==0) and x==48: P(x,y,'t')
    # ---- land per area
    for aid,m in masks.items():
        M=m.load()
        for y in range(H):
            for x in range(W):
                if not M[x,y]: continue
                edge=any(not(0<=x+dx<W and 0<=y+dy<H and M[x+dx,y+dy]) for dx,dy in((1,0),(-1,0),(0,1),(0,-1)))
                if edge: P(x,y,'t'); continue  # teal coast, pink is no longer the outline
                h=hsh(x//5,y//5)
                if aid=='havana':       # low-rise grid: small peach/pink roofs, Calle Ocho avenue
                    if y==30: P(x,y,'h' if x%2 else 'g'); continue
                    if x%6==0 or y%5==0: P(x,y,'k'); continue
                    lx,ly=x%6,y%5
                    v=hsh(x//6,y//5)%5
                    if v<3 and lx in (1,2) and ly in (1,2): P(x,y,'g' if v else ('t' if v==2 else 'h'))
                    elif v in (1,3) and lx in (3,4) and ly in (2,3): P(x,y,'t' if v==1 else 'g')
                    else: P(x,y,'d')
                elif aid=='downtown':   # towers from above: teal glass + cream roof edge, peach mid-rises, pink avenues
                    if x in (86,87): P(x,y,'h' if y%2 else 'g'); continue
                    if x%5==0 or y%5==0: P(x,y,'t' if (x%15==0 or y%15==0) else 'k'); continue
                    lx,ly=x%5,y%5; v=hsh(x//5,y//5)%6
                    if v==0: P(x,y,'h' if (ly==1 or lx==1) else 't')
                    elif v in (1,2): P(x,y,'h' if (lx==1 and ly==1) else ('g' if v==1 or (lx>=2 and ly>=2) else 'd'))
                    else: P(x,y,'d' if (x+y)%2 or v==5 else 'k')
                elif aid=='port':       # container yard blocks (12x9) with roads, stacked 3px boxes
                    bx,by=(x-4)%13,(y-2)%9
                    if bx==0 or by==0: P(x,y,'k'); continue          # yard roads
                    if by==8 and x%2: P(x,y,'k'); continue          # rail ties
                    if hsh((x-4)//13,(y-2)//9)%4==0:                 # warehouse block: peach roof, pink ridges
                        P(x,y,'t' if by in (1,7) else ('h' if by==4 else 'g')); continue
                    if by in (2,4,6) and 1<=bx<=11:
                        v=hsh((x-4)//4+bx//4*3,y)%6
                        P(x,y,['g','g','t','h','d','t'][v] if (bx%4)!=0 else 'd')
                    else: P(x,y,'d')
                elif aid=='starfish':   # gardens, ring road
                    r=((x-108)/9)**2+((y-52)/12)**2
                    if 0.45<r<0.62: P(x,y,'k')
                    else: P(x,y,'t' if hsh(x,y)%13==0 else 'd')
                elif aid=='beach':      # city strip (west) | Ocean Drive deco row | sand (east)
                    # east edge of the mask on this row
                    xe=x
                    while xe+1<W and M[xe+1,y]: xe+=1
                    dx=xe-x
                    if dx<=5: P(x,y,'h' if (x+y)%2 else 'g')            # sand
                    elif dx<=6: P(x,y,'k')                                 # Ocean Drive
                    elif dx<=8: pass                                       # deco hotels (stamped below)
                    elif x%5==0 or y%6==0: P(x,y,'k')
                    else:
                        v=hsh(x//5,y//6)%4
                        P(x,y,'g' if (v==0 and x%5 in (2,3) and y%6 in (2,3)) else ('t' if (v==1 and x%5==2 and y%6 in (2,3,4)) else 'd'))
    MB=masks['beach'].load()
    # deco hotel facades along Ocean Drive (alternating pink/teal neon)
    for y in range(6,138,3):
        xs=[x for x in range(W) if MB[x,y]]
        if not xs: continue
        xe=max(xs); x0=xe-8
        st=L['deco'] if (y//3)%2 else L['deco2']
        for j,r in enumerate(st):
            for i,c in enumerate(r):
                if y+j<H and MB[x0+i,y+j] and c!='.': P(x0+i,y+j,c)
    # palms along the sand + lifeguard huts + surf line
    for y in range(8,134,7):
        xs=[x for x in range(W) if MB[x,y]]
        if not xs: continue
        xe=max(xs)
        for j,r in enumerate(L['palm_s']):
            for i,c in enumerate(r):
                if c!='.': P(xe-5+i,y+j,c)
        if y%21==1:
            for j,r in enumerate(L['lifeguard']):
                for i,c in enumerate(r):
                    if c!='.': P(xe-2+i,y+3+j,c)
    for y in range(0,H):
        xs=[x for x in range(W) if MB[x,y]]
        if xs and (y%3): P(max(xs)+1,y,'h')
    # ---- landmarks
    def stamp(x,y,key,clear=None):
        for j,r in enumerate(L[key]):
            for i,c in enumerate(r):
                if c in PAL: P(x+i,y+j,c)
                elif clear: P(x+i,y+j,clear)
    stamp(62,24,'skyline','d')                        # Downtown skyline
    stamp(70,8,'stadium')                             # arena on the bay
    stamp(14,15,'domino','d')                         # domino park
    for (x,y) in [(9,12),(28,9),(40,20),(10,52),(24,58),(38,50),(32,40),(16,63),(41,64)]: stamp(x,y,'palm')
    for (x,y) in [(58,44),(78,58),(60,62)]: stamp(x,y,'palm')
    # Starfish Island mansions + palms
    for (x,y) in [(102,42),(110,43),(101,51),(112,52),(106,59)]: stamp(x,y,'mansion')
    for (x,y) in [(102,45),(113,45),(100,58)]: stamp(x,y,'palm_s')
    # Vice Port cranes along the bay edge, warehouses, cruise ship and freighters in the water
    for x in (62,71,80): stamp(x,84,'crane')
    stamp(12,86,'warehouse'); stamp(22,86,'warehouse'); stamp(40,126,'warehouse')
    stamp(95,122,'cruise'); stamp(52,139,'cruise')
    for (x,y) in [(100,12),(112,90),(96,70),(118,128),(20,78),(155,60),(154,100)]: stamp(x,y,'boat')
    # ---- causeways / bridges (2px decks: cream + pink), not part of any area
    def deck(x0,x1,y,towers=()):
        for x in range(x0,x1+1):
            if not U[x,y]: P(x,y,'h')
            if not U[x,y+1]: P(x,y+1,'t')
        for t in towers: P(t,y-1,'h'); P(t,y-2,'h')
    def vdeck(x,y0,y1):
        for y in range(y0,y1+1):
            if not U[x,y]: P(x,y,'h')
            if not U[x+1,y]: P(x+1,y,'t')
    deck(91,124,16,(100,115))      # north causeway  Downtown > Beach
    deck(90,124,47)                # Starfish causeway Downtown > Island > Beach
    deck(93,125,100,(104,114))     # south bridge     Port > Beach
    vdeck(22,72,83); vdeck(70,71,84)   # river bridges to the port
    for y in (24,58): 
        for x in range(44,53):
            if not U[x,y]: P(x,y,'h')
            if not U[x,y+1]: P(x,y+1,'t')
    # south bridge arch
    for x in range(100,119):
        a=int(3*(1-((x-109)/9.0)**2))
        if a>0: P(x,100-a,'g')
    if labels:
        for aid,_,lab,_,_ in AREAS:
            x,y=LABEL_POS[aid]
            for yy in range(y-1,y+6):
                for xx in range(x-1,x+font3x5.width(lab)+1): P(xx,yy,'k')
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
                P[x,y]=TEAL+(255,)
    return o

if __name__=='__main__':
    import sys
    im,masks=build(True); save(im,'map/vice-map-160x146.png')
    im2,_=build(False); save(im2,'map/vice-map-nolabels-160x146.png')
    meta={'size':[W,H],'areas':[]}
    for aid,name,lab,poly,flags in AREAS:
        m=masks[aid]
        mk=Image.new('RGBA',(W,H),(0,0,0,0)); mk.paste(HI+(255,),(0,0),m)
        save(mk,f'map/masks/mask-{aid}.png'); save(outline(m),f'map/highlight/highlight-{aid}.png')
        meta['areas'].append({'id':aid,'name':name,'label':lab,'bbox':list(m.getbbox()),'label_xy':list(LABEL_POS[aid]),
            'marker_xy':list(MARKER_POS[aid]),'home':flags.get('home',False),'shop':flags.get('shop',False),
            'mask':f'masks/mask-{aid}.png','highlight':f'highlight/highlight-{aid}.png'})
    json.dump(meta,open(os.path.join(ROOT,'map/areas.json'),'w'),indent=1)
    b=Image.new('RGBA',(W,H),BG+(255,)); b.alpha_composite(im)
    b.alpha_composite(Image.open(os.path.join(ROOT,'map/highlight/highlight-downtown.png')))
    for aid,f in [('havana','home'),('starfish','shop'),('downtown','you-are-here')]:
        p=os.path.join(ROOT,f'markers/marker-{f}.png')
        if os.path.exists(p): b.alpha_composite(Image.open(p),tuple(MARKER_POS[aid]))
    up(b,5).convert('RGB').save(f'/tmp/gta6_map_{sys.argv[1] if len(sys.argv)>1 else "a"}.png')
