"""Star Trek / Orion world UI: LCARS-style 9-slices (rounded panels, pill buttons), header bar,
elbows, title card and SmugglerWars wordmark. All original geometry, no copied LCARS assets."""
from common import *
from PIL import Image
import font3x5

def mirror_h(rows): return [r[::-1] for r in rows]
def mirror_v(rows): return rows[::-1]
def nine9(tl,top,tr,left,center,right,bl,bottom,br):
    rows=[]
    for trio in [(tl,top,tr),(left,center,right),(bl,bottom,br)]:
        for y in range(8): rows.append(''.join(t[y] for t in trio))
    return rows

def corner(r, stroke, b, f, R=8):
    """8x8 top-left corner tile: quarter disc of radius r (pixel-centred), stroke px border b, fill f."""
    rows=[]
    for y in range(8):
        row=''
        for x in range(8):
            dx=R-(x+.5); dy=R-(y+.5)
            inside = (x>=R-r or y>=R-r) or (dx*dx+dy*dy <= r*r) if False else None
            # distance from the arc centre at (R-r+r, ...) -> centre at (8,8) when r=8, general: centre (r,r) offset
            cx=cy=r  # arc centre in tile coords for a corner of radius r anchored at the tile's top-left
            ox=cx-(x+.5); oy=cy-(y+.5)
            if x>=r or y>=r: ins=True; edge = (y<stroke or x<stroke)
            else:
                d2=ox*ox+oy*oy; ins = d2 <= r*r
                edge = d2 > (r-stroke)**2
            row += (b if edge else f) if ins else '.'
        rows.append(row)
    return rows

# ---- panel: rounded LCARS frame, thick 4px lilac side bar on the left, 2px lines elsewhere ----
def panel(col='l'):
    c=col
    tl=['...'+c*5, '.'+c*7, '.'+c*3+'k'*4, c*4+'k'*4]+[c*4+'k'*4]*4
    top=[c*8,c*8]+['k'*8]*6
    tr=corner(6,2,c,'k')
    tr=mirror_h(tr)
    left=[c*4+'k'*4]*8
    right=['k'*6+c*2]*8
    return nine9(tl,top,tr,left,['k'*8]*8,right,mirror_v(tl),mirror_v(top),mirror_v(tr))

# ---- pill buttons: radius-8 corners in the 8x8 tiles, so a 16px-tall (32px at 2x) button is a perfect pill ----
def pill(b, f, stroke=2):
    tl=corner(8,stroke,b,f)
    top=[b*8]*stroke+[f*8]*(8-stroke)
    left=[b*stroke+f*(8-stroke)]*8
    return nine9(tl,top,mirror_h(tl),left,[f*8]*8,mirror_h(left),mirror_v(tl),mirror_v(top),mirror_v(mirror_h(tl)))

BTN         = pill('m','m')   # normal: solid periwinkle, black text
BTN_ON      = pill('g','g')   # primary: solid LCARS orange, black text
BTN_PRESSED = pill('g','h')   # pressed: peach fill with orange rim, black text
BTN_DISABLED= pill('d','k')   # disabled: violet outline, violet text
BTN_DANGER  = pill('r','x')   # destructive (accent): red rim, dark-red fill, red text

# ---- header bar 24x8: rounded left cap | middle | rounded right cap ----
def header(c='g'):
    cap=[]
    for y in range(8):
        row=''
        for x in range(8):
            ox=4-(x+.5); oy=4-(y+.5)
            row += c if (x>=4 or ox*ox+oy*oy<=16) else '.'
        cap.append(row)
    return [cap[y]+c*8+mirror_h(cap)[y] for y in range(8)]
HEADER=header('g')

# ---- LCARS elbow 16x16 (top-left): 8px top arm, 9px side arm, rounded outside, concave fillet inside ----
def elbow(c='g'):
    rows=[]
    for y in range(16):
        row=''
        for x in range(16):
            ins = y<8 or x<9
            if x<8 and y<8:
                ox=8-(x+.5); oy=8-(y+.5); ins = ox*ox+oy*oy<=64
            if 9<=x<13 and 8<=y<12:   # inner fillet, radius 4 centred at (13,12)
                ox=13-(x+.5); oy=12-(y+.5); ins = ox*ox+oy*oy>16
            row += c if ins else '.'
        rows.append(row)
    return rows
ELBOW=elbow('g')

# ---- condensed tall LCARS-ish lettering (original): 6x9 glyphs, 2px stems, drawn at y-scale 2 ----
COND={
'S':['.####.','##..##','##....','##....','.####.','....##','....##','##..##','.####.'],
'T':['######','..##..','..##..','..##..','..##..','..##..','..##..','..##..','..##..'],
'A':['.####.','##..##','##..##','##..##','######','##..##','##..##','##..##','##..##'],
'R':['#####.','##..##','##..##','##..##','#####.','##.##.','##..##','##..##','##..##'],
'K':['##..##','##.##.','####..','###...','###...','####..','##.##.','##..##','##..##'],
'E':['######','##....','##....','##....','#####.','##....','##....','##....','######'],
' ':['....']*9,
}
def cond_text(im, x, y, s, col, sy=2, shade=None):
    px=im.load()
    for ch in s:
        g=COND[ch]
        for r,row in enumerate(g):
            for cx,c in enumerate(row):
                if c=='#':
                    for k in range(sy):
                        yy=y+r*sy+k
                        px[x+cx,yy]=(shade if (shade and r>=7) else col)+(255,)
        x+=len(g[0])+2
    return x
def cond_width(s): return sum(len(COND[c][0])+2 for c in s)-2

def titlecard():
    """128x32 typography only: STAR TREK over ORION - VEL'SHARA, no enclosing box.
    Transparent background so it sits on the screen without a panel."""
    W,H=128,32
    im=Image.new('RGBA',(W,H),(0,0,0,0))
    t='STAR TREK'; tw=cond_width(t)
    cond_text(im,(W-tw)//2,4,t,INK,2)
    sub="ORION - VEL'SHARA"; sw=font3x5.width(sub)
    font3x5.draw(im,(W-sw)//2,23,sub,HI+(255,))
    return im

# ---- SmugglerWars wordmark: same original chunky lettering as Classic, recoloured to this palette ----
BIG = {
'S':['.#####','##....','##....','.####.','....##','....##','#####.'],
'M':['##...##','###.###','#######','##.#.##','##...##','##...##','##...##'],
'U':['##..##','##..##','##..##','##..##','##..##','##..##','.####.'],
'G':['.#####','##....','##....','##.###','##..##','##..##','.#####'],
'L':['##....','##....','##....','##....','##....','##....','######'],
'E':['######','##....','##....','#####.','##....','##....','######'],
'R':['#####.','##..##','##..##','#####.','##.##.','##..##','##..##'],
'W':['##...##','##...##','##...##','##.#.##','#######','###.###','##...##'],
'A':['.####.','##..##','##..##','######','##..##','##..##','##..##'],
}
def bigtext(text, scale=2, gap=1, shadow=2):
    gw=sum(len(BIG[c][0]) for c in text)+gap*(len(text)-1)
    W=gw*scale+shadow+2; H=7*scale+shadow+2
    fill=[[None]*W for _ in range(H)]
    x0=1
    for c in text:
        g=BIG[c]
        for r in range(7):
            for cc,ch in enumerate(g[r]):
                if ch=='#':
                    for sy in range(scale):
                        for sx in range(scale):
                            yy=1+r*scale+sy; xx=x0+cc*scale+sx
                            fill[yy][xx]='h' if yy<1+scale*2 else 'g'
        x0+=(len(g[0])+gap)*scale
    out=[['.']*W for _ in range(H)]
    for s in range(shadow,0,-1):
        for y in range(H):
            for x in range(W):
                if fill[y][x] and 0<=y+s<H and 0<=x+s<W: out[y+s][x+s]='d' if s==shadow else 's'
    for y in range(H):
        for x in range(W):
            if fill[y][x]: out[y][x]=fill[y][x]
    for y in range(H):
        for x in range(W):
            if fill[y][x] and (y+1>=H or not fill[y+1][x]): out[y][x]='s' if out[y][x]!='h' else 'g'
    res=[r[:] for r in out]
    for y in range(H):
        for x in range(W):
            if out[y][x]=='.' and any(0<=y+dy<H and 0<=x+dx<W and out[y+dy][x+dx]!='.' for dx,dy in((1,0),(-1,0),(0,1),(0,-1))):
                res[y][x]='k'
    return grid([''.join(r) for r in res])

def wordmark():
    a=bigtext('SMUGGLER'); b=bigtext('WARS'); one=bigtext('SMUGGLERWARS')
    W=a.width; H=a.height+b.height+2
    st=Image.new('RGBA',(W,H),(0,0,0,0)); st.alpha_composite(a,(0,0)); st.alpha_composite(b,((W-b.width)//2,a.height+2))
    px=st.load(); yb=a.height+2+b.height//2-2
    # LCARS-style segmented rules either side of WARS
    L=list(range(2,(W-b.width)//2-4)); Rr=list(range((W+b.width)//2+3,W-2))
    for xs,c in ((L,'l'),(Rr,'m')):
        for x in xs:
            for dy in (0,1,2): px[x,yb+dy]=PAL[c]+(255,)
        for x in (xs[len(xs)//3],):
            for dy in (0,1,2): px[x,yb+dy]=(0,0,0,0)
    return one, st

def render():
    one,st=wordmark()
    return {
     'ui/panel-9slice-24.png':grid(panel('l'),24,24),
     'ui/panel-alt-9slice-24.png':grid(panel('s'),24,24),
     'ui/button-9slice-24.png':grid(BTN,24,24),
     'ui/button-primary-9slice-24.png':grid(BTN_ON,24,24),
     'ui/button-pressed-9slice-24.png':grid(BTN_PRESSED,24,24),
     'ui/button-disabled-9slice-24.png':grid(BTN_DISABLED,24,24),
     'ui/button-danger-9slice-24.png':grid(BTN_DANGER,24,24),
     'ui/header-bar-24x8.png':grid(HEADER,24,8),
     'ui/header-bar-alert-24x8.png':grid(header('r'),24,8),
     'ui/elbow-16x16.png':grid(ELBOW,16,16),
     'ui/elbow-alert-16x16.png':grid(elbow('r'),16,16),
     'title/title-card-startrek-128x32.png':titlecard(),
     'title/wordmark-smugglerwars.png':one,
     'title/wordmark-smugglerwars-stacked.png':st,
    }

if __name__=='__main__':
    ims=render()
    for k,v in ims.items(): save(v,k); print(k,v.size)
    S=Image.new('RGB',(1400,760),(40,40,40)); x=10;y=10;rowh=0
    for k,v in ims.items():
        b=Image.new('RGBA',v.size,(0,0,0,255)); b.alpha_composite(v); s=up(b,4 if v.width<100 else 3)
        if x+s.width>1390: x=10; y+=rowh+10; rowh=0
        S.paste(s.convert('RGB'),(x,y)); rowh=max(rowh,s.height); x+=s.width+10
    S.save('/tmp/st_ui.png')
