"""GTA6 / Vice City UI: 9-slices (rounded neon buttons), header bars, VICE CITY title card, wordmark."""
from common import *
from PIL import Image
import font3x5

def mirror_h(rows): return [r[::-1] for r in rows]
def mirror_v(rows): return rows[::-1]
def nine(tl, top, center):
    left=[''.join(top[x][y] for x in range(8)) for y in range(8)]
    tr=mirror_h(tl); bl=mirror_v(tl); br=mirror_v(tr)
    right=mirror_h(left); bottom=mirror_v(top)
    rows=[]
    for trio in [(tl,top,tr),(left,center,right),(bl,bottom,br)]:
        for y in range(8): rows.append(''.join(t[y] for t in trio))
    return rows

# panel: teal neon line with a plum inner glow, small rounded corner and a cream corner tick
# (pink is reserved as a minor accent, not the frame colour)
PANEL = nine(
 ['hh.ttttt','h.tddddd','.tdkkkkk','tdkkkkkk','tdkkkkkk','tdkkkkkk','tdkkkkkk','tdkkkkkk'],
 ['tttttttt','dddddddd']+['kkkkkkkk']*6,
 ['kkkkkkkk']*8)

def btn(border, fill, shine=None):
    """rounded button (~4px radius, 2px stroke) in the 8x8 corner tile; optional 1px shine row inside the top edge."""
    b,f=border,fill; s=shine or f
    tl=['...'+b*5, '.'+b*7, '.'+b*2+s*5, b*2+f*6, b*2+f*6, b*2+f*6, b*2+f*6, b*2+f*6]
    top=[b*8, b*8, s*8]+[f*8]*5
    return nine(tl, top, [f*8]*8)
BTN = btn('t','k')                # normal: teal line, night fill, peach text
BTN_ON = btn('h','t','g')         # primary: cream line, teal fill + peach shine, night text
BTN_PRESSED = btn('h','g','h')    # pressed: cream line, peach fill, night text
BTN_DISABLED = btn('d','k')       # disabled: plum line, plum text
BTN_DANGER = btn('r','x')         # destructive (red accent)

def header_rows(cols):
    """24x8: left cap | middle | right cap with speed slashes; row colours = sunset bands."""
    mask=[
     '..######'+'########'+'######..',
     '.#######'+'########'+'#####.#.',
     '########'+'########'+'####.#.#',
     '########'+'########'+'###.#.#.',
     '########'+'########'+'##.#.#..',
     '########'+'########'+'#.#.#...',
     '########'+'########'+'.#.#....',
     '########'+'########'+'###.....',
    ]
    return [''.join(cols[y] if c=='#' else '.' for c in r) for y,r in enumerate(mask)]
HEADER = header_rows('hhtttttd')  # cream into teal (pink no longer dominates the bar)
HEADER_ALERT = header_rows('rrrrrrrx')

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
'C':['.#####','##....','##....','##....','##....','##....','.#####'],
'I':['######','..##..','..##..','..##..','..##..','..##..','######'],
'V':['##..##','##..##','##..##','##..##','.####.','.####.','..##..'],
'T':['######','..##..','..##..','..##..','..##..','..##..','..##..'],
'Y':['##..##','##..##','.####.','..##..','..##..','..##..','..##..'],
' ':['...','...','...','...','...','...','...'],
}
def bigtext(text, scale=2, gap=1, shadow=2, ext=('t','d'), fill_cols=('h','g','t')):
    """chunky lettering. Default fill is cream > peach > teal. Pass fill_cols=('h','g','m') to keep pink on the Vice City logo."""
    gw=sum(len(BIG[c][0]) for c in text)+gap*(len(text)-1)
    W=gw*scale+shadow+2; H=7*scale+shadow+2
    fill=[[None]*W for _ in range(H)]
    x0=1
    for c in text:
        g=BIG[c]
        for r in range(7):
            for cc,ch in enumerate(g[r]):
                if ch=='#':
                    col=fill_cols[0] if r<2 else (fill_cols[1] if r<4 else fill_cols[2])
                    for sy in range(scale):
                        for sx in range(scale):
                            fill[1+r*scale+sy][x0+cc*scale+sx]=col
        x0+=(len(g[0])+gap)*scale
    out=[['.']*W for _ in range(H)]
    for s in range(shadow,0,-1):
        for y in range(H):
            for x in range(W):
                if fill[y][x] and 0<=y+s<H and 0<=x+s<W: out[y+s][x+s]=ext[1] if s==shadow else ext[0]
    for y in range(H):
        for x in range(W):
            if fill[y][x]: out[y][x]=fill[y][x]
    res=[r[:] for r in out]
    for y in range(H):
        for x in range(W):
            if out[y][x]=='.' and any(0<=y+dy<H and 0<=x+dx<W and out[y+dy][x+dx]!='.' for dx,dy in((1,0),(-1,0),(0,1),(0,-1))):
                res[y][x]='k'
    return grid([''.join(r) for r in res])

def wordmark():
    a=bigtext('SMUGGLER'); b=bigtext('WARS')
    one=bigtext('SMUGGLERWARS')
    W=a.width; H=a.height+b.height+2
    st=Image.new('RGBA',(W,H),(0,0,0,0)); st.alpha_composite(a,(0,0)); st.alpha_composite(b,((W-b.width)//2,a.height+2))
    px=st.load(); yb=a.height+2+b.height//2-2
    # sunset speed-lines either side of WARS
    for x in list(range(2,(W-b.width)//2-4))+list(range((W+b.width)//2+3,W-2)):
        px[x,yb]=MID+(255,)
        if x%2==0: px[x,yb+2]=TEAL+(255,)
        px[x,yb+4]=DIM+(255,)
    return one, st

PALM = G('''
..mm.mmm..
.m..mm..m.
m..mddm..m
..m.dd.m..
.m..d...m.
....d.....
.....d....
.....d....
.....d....
.....d....
.....d....
....ddd...
''')

def titlecard():
    """VICE CITY / LEONIDA logo, no enclosing box. Pink stays on the lettering only."""
    W,H=128,32
    im=Image.new('RGBA',(W,H),(0,0,0,0)); px=im.load()
    P=lambda x,y,c: px.__setitem__((x,y),PAL[c]+(255,)) if 0<=x<W and 0<=y<H else None
    # small striped sun sitting in the letter gap (not a box, not covering the subtitle)
    hz=18; cx,r=64,9
    for y in range(hz-r,hz+1):
        for x in range(cx-r,cx+r+1):
            if (x-cx)**2+(y-hz)**2<=r*r:
                band=hz-y
                if band in (2,5,8): continue
                P(x,y,'h' if band>6 else ('g' if band>2 else 'm'))  # pink only at the sun's rim
    # short teal horizon under the letters, well above LEONIDA
    for x in range(cx-20,cx+21):
        P(x,21,'t' if abs(x-cx)>6 else 'g')
        if abs(x-cx)>6 and x%2==0: P(x,22,'t')
    # tiny palm silhouettes at the sides of the horizon, not a frame
    pg=grid([r.replace('m','k').replace('d','k') for r in PALM])
    im.alpha_composite(pg,(6,12)); im.alpha_composite(pg.transpose(Image.FLIP_LEFT_RIGHT),(W-16,12))
    # logo: cream > peach > PINK (kept, per Vlad)
    t=bigtext('VICE CITY',2,1,2,fill_cols=('h','g','m'))
    im.alpha_composite(t,((W-t.width)//2,1))
    sub='LEONIDA'
    sw=font3x5.width(sub)
    font3x5.draw(im,(W-sw)//2,26,sub,HI+(255,))
    return im

def render():
    one,st=wordmark()
    return {
     'ui/panel-9slice-24.png':grid(PANEL,24,24),
     'ui/button-9slice-24.png':grid(BTN,24,24),
     'ui/button-primary-9slice-24.png':grid(BTN_ON,24,24),
     'ui/button-pressed-9slice-24.png':grid(BTN_PRESSED,24,24),
     'ui/button-disabled-9slice-24.png':grid(BTN_DISABLED,24,24),
     'ui/button-danger-9slice-24.png':grid(BTN_DANGER,24,24),
     'ui/header-bar-24x8.png':grid(HEADER,24,8),
     'ui/header-bar-alert-24x8.png':grid(HEADER_ALERT,24,8),
     'title/title-card-gta6-128x32.png':titlecard(),
     'title/wordmark-smugglerwars.png':one,
     'title/wordmark-smugglerwars-stacked.png':st,
    }

if __name__=='__main__':
    import sys
    ims=render()
    for k,v in ims.items(): save(v,k); print(k,v.size)
    sheet=Image.new('RGB',(1400,560),(40,40,40)); x=10;y=10;rowh=0
    for k,v in ims.items():
        b=Image.new('RGBA',v.size,BG+(255,)); b.alpha_composite(v); s=up(b,4)
        if x+s.width>1390: x=10; y+=rowh+10; rowh=0
        sheet.paste(s,(x,y)); rowh=max(rowh,s.height); x+=s.width+10
    sheet.save(f'/tmp/gta6_ui_{sys.argv[1] if len(sys.argv)>1 else "a"}.png')
