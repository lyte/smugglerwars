"""Star Trek / Orion world: shared palette + helpers. Output root: art/startrek."""
import os
from PIL import Image
ROOT = "/workspace/smugglerwars/art/startrek"
PAL = {
    'k': (0x00,0x00,0x00),   # bg / outlines
    'd': (0x4D,0x3B,0x66),   # dim violet: shadows, water ticks, dim text, disabled
    'm': (0x99,0x99,0xFF),   # periwinkle: lines, secondary text, normal buttons
    'g': (0xFF,0x99,0x00),   # LCARS orange: main ink, primary buttons, elbows
    'h': (0xFF,0xCC,0x99),   # peach: highlights, values, selected
    'l': (0xCC,0x99,0xCC),   # lilac: panels, accent frames
    's': (0xCC,0x66,0x66),   # salmon (brief "alt"): LCARS frame colour, loan-shark panel, Orion skin shade
    # accents: ONLY for alerts, warnings, danger and high prices
    'r': (0xFF,0x33,0x22),   # red alert
    'o': (0xFF,0x66,0x11),   # warning orange (hotter/redder than the #FF9900 ink)
    'x': (0x5C,0x14,0x10),   # dark red (fills behind red)
}
BG, DIM, MID, INK, HI, LIL, SAL = (PAL[c] for c in 'kdmghls')
RED, ORANGE, DKRED = (PAL[c] for c in 'rox')
BASE = {PAL[c] for c in 'kdmghls'}
ACCENTS = {RED, ORANGE, DKRED}
PALSET = set(PAL.values())

def grid(rows, w=None, h=None):
    rows = [r for r in rows]
    H = len(rows); W = max(len(r) for r in rows)
    if w: assert W == w, (W, w, rows)
    if h: assert H == h, (H, h)
    im = Image.new('RGBA', (W, H), (0,0,0,0))
    px = im.load()
    for y, r in enumerate(rows):
        for x, c in enumerate(r):
            if c in PAL:
                px[x, y] = PAL[c] + (255,)
            elif c not in '. ':
                raise ValueError(f'bad char {c!r} at {x},{y}')
    return im

def G(s):
    lines = [l.strip() for l in s.strip('\n').split('\n')]
    return [l for l in lines if l]

def pad(rows, w, h=None):
    out=[]
    for r in rows:
        assert len(r)<=w, (len(r), r)
        out.append(r+'.'*(w-len(r)))
    if h:
        assert len(out)<=h, (len(out),h)
        out+=['.'*w]*(h-len(out))
    return out

def save(im, rel):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    im.save(p)
    return p

def up(im, n):
    return im.resize((im.width*n, im.height*n), Image.NEAREST)

def preview(im, path, n=8, bg=BG):
    b = Image.new('RGBA', im.size, bg+(255,))
    b.alpha_composite(im)
    up(b, n).convert('RGB').save(path)

def sheet(ims, path, n=8, cols=6, bg=(40,40,40)):
    """contact sheet of RGBA images on black tiles, enlarged n x."""
    cw=max(i.width for i in ims)*n+16; ch=max(i.height for i in ims)*n+16
    rows=(len(ims)+cols-1)//cols
    S=Image.new('RGB',(cols*cw,rows*ch),bg)
    for i,im in enumerate(ims):
        b=Image.new('RGBA',im.size,BG+(255,)); b.alpha_composite(im)
        S.paste(up(b,n).convert('RGB'),((i%cols)*cw+8,(i//cols)*ch+8))
    S.save(path)
