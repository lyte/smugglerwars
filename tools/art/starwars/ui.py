from common import *
from PIL import Image
import font3x5

def mirror_h(rows): return [r[::-1] for r in rows]
def mirror_v(rows): return rows[::-1]
def nine(tl, top, center):
    """build 24x24 9-slice sheet from TL corner, top edge and center tiles (8x8 each)."""
    left=[''.join(r[y] for r in top) for y in range(8)]  # transpose top edge -> left edge
    left=[''.join(top[x][y] for x in range(8)) for y in range(8)]
    tr=mirror_h(tl); bl=mirror_v(tl); br=mirror_v(tr)
    right=mirror_h(left); bottom=mirror_v(top)
    rows=[]
    for trio in [(tl,top,tr),(left,center,right),(bl,bottom,br)]:
        for y in range(8): rows.append(''.join(t[y] for t in trio))
    return rows

PANEL = nine(
 ['hhhhh...','hmmmmmmm','hmkkkkkk','hmkkkkkk','hmkkkkkk','.mkkkkkk','.mkkkkkk','.mkkkkkk'],
 ['........','mmmmmmmm','kkkkkkkk','kkkkkkkk','kkkkkkkk','kkkkkkkk','kkkkkkkk','kkkkkkkk'],
 ['kkkkkkkk']*8)
def btn(border, fill):
    b,f=border,fill
    # rounded corner (~4px radius) drawn inside the 8x8 corner tile, 2px stroke
    return nine(
     ['...'+b*5, '.'+b*7, '.'+b*2+f*5, b*2+f*6, b*2+f*6, b*2+f*6, b*2+f*6, b*2+f*6],
     [b*8, b*8]+[f*8]*6,
     [f*8]*8)
BTN = btn('m','k')
BTN_ON = btn('h','m')
BTN_PRESSED = btn('h','g')
BTN_DISABLED = btn('d','k')
BTN_DANGER = btn('r','x')   # destructive action (red accent)
HEADER_ALERT = None
HEADER = [  # 24x8: left cap | middle | right cap
 '..gggggg'+'gggggggg'+'gggggg..',
 '.ggggggg'+'gggggggg'+'ggggg.g.',
 'gggggggg'+'gggggggg'+'gggg.g.g',
 'gggggggg'+'gggggggg'+'ggg.g.g.',
 'gggggggg'+'gggggggg'+'gg.g.g..',
 'gggggggg'+'gggggggg'+'g.g.g...',
 'gggggggg'+'gggggggg'+'.g.g....',
 'mmmmmmmm'+'mmmmmmmm'+'mmm.....',
]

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
'T':['######','..##..','..##..','..##..','..##..','..##..','..##..'],
' ':['..','..','..','..','..','..','..'],
}
def bigtext(text, scale=2, gap=1, shadow=2):
    """chunky lettering: top-lit fill, extruded drop shadow, dark outline. returns RGBA."""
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
                            fill[yy][xx]='h' if r<2 else ('g' if r<5 else 'm') if scale==1 else ('h' if yy<1+scale*2 else 'g' if yy<1+scale*5 else 'g')
        x0+=(len(g[0])+gap)*scale
    out=[['.']*W for _ in range(H)]
    # shadow extrusion
    for s in range(shadow,0,-1):
        for y in range(H):
            for x in range(W):
                if fill[y][x] and 0<=y+s<H and 0<=x+s<W: out[y+s][x+s]='d' if s==shadow else 'm'
    for y in range(H):
        for x in range(W):
            if fill[y][x]: out[y][x]=fill[y][x]
    # bottom-row darkening on letters to add depth
    for y in range(H):
        for x in range(W):
            if fill[y][x] and (y+1>=H or not fill[y+1][x]) : out[y][x]='m' if out[y][x]!='h' else 'g'
    # outline in black around everything for legibility over art
    res=[r[:] for r in out]
    for y in range(H):
        for x in range(W):
            if out[y][x]=='.' and any(0<=y+dy<H and 0<=x+dx<W and out[y+dy][x+dx]!='.' for dx,dy in((1,0),(-1,0),(0,1),(0,-1))):
                res[y][x]='k'
    return grid([''.join(r) for r in res])

def wordmark():
    a=bigtext('SMUGGLER',2,1,2); b=bigtext('WARS',2,1,2)
    # single-line wordmark
    one=bigtext('SMUGGLERWARS',2,1,2)
    # stacked: SMUGGLER over WARS with // flourishes
    W=a.width; H=a.height+b.height+2
    st=Image.new('RGBA',(W,H),(0,0,0,0)); st.alpha_composite(a,(0,0)); st.alpha_composite(b,((W-b.width)//2,a.height+2))
    px=st.load()
    yb=a.height+2+b.height//2-2
    for x in list(range(2,(W-b.width)//2-4))+list(range((W+b.width)//2+3,W-2)):
        if x%2==0: px[x,yb]=MID+(255,)
        px[x,yb+2]=DIM+(255,)
    return one, st

def titlecard():
    W,H=128,32
    im=Image.new('RGBA',(W,H),(0,0,0,0)); px=im.load()
    # typography only — no frame or filled box around the world name / city
    t=bigtext('STAR WARS',2,1,2)
    im.alpha_composite(t,((W-t.width)//2,3))
    sub='CORUSCANT'
    font3x5.draw(im,(W-font3x5.width(sub))//2,24,sub,INK+(255,))
    return im

def render():
    one,st=wordmark()
    return {
     'ui/panel-9slice-24.png':grid(PANEL,24,24),
     'ui/button-9slice-24.png':grid(BTN,24,24),
     'ui/button-primary-9slice-24.png':grid(BTN_ON,24,24),
     'ui/button-pressed-9slice-24.png':grid(BTN_PRESSED,24,24),
     'ui/button-disabled-9slice-24.png':grid(BTN_DISABLED,24,24),
     'ui/header-bar-24x8.png':grid(HEADER,24,8),
     'ui/button-danger-9slice-24.png':grid(BTN_DANGER,24,24),
     'ui/header-bar-alert-24x8.png':grid([r.replace('g','r').replace('m','x') for r in HEADER],24,8),
     'title/title-card-starwars-128x32.png':titlecard(),
     'title/wordmark-smugglerwars.png':one,
     'title/wordmark-smugglerwars-stacked.png':st,
    }

if __name__=='__main__':
    import sys
    ims=render()
    for k,v in ims.items(): save(v,k); print(k,v.size)
    sheet=Image.new('RGB',(1400,700),(40,40,40)); x=10;y=10
    for k,v in ims.items():
        b=Image.new('RGBA',v.size,(0,0,0,255)); b.alpha_composite(v); s=up(b,4)
        if x+s.width>1390: x=10; y+=rowh+10
        sheet.paste(s,(x,y)); rowh=max(s.height, 0 if x>10 else 0) if x==10 else max(rowh,s.height); x+=s.width+10
    sheet.save(f'/tmp/ui_{sys.argv[1] if len(sys.argv)>1 else "a"}.png')
