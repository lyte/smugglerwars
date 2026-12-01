import os
from PIL import Image
ROOT = "/workspace/smugglerwars/art/starwars"
PAL = {   # Star Wars world: white on blue
    'k': (0x0D,0x1B,0x6E),   # bg (deep blue)
    'd': (0x2B,0x44,0xB8),   # dim
    'm': (0x7F,0x93,0xE0),   # mid
    'g': (0xE6,0xEC,0xFF),   # ink
    'h': (0xFF,0xFF,0xFF),   # hi
    # accents: ONLY for alerts, warnings, danger and high prices
    'r': (0xFF,0x5C,0x6C),   # alert red (warm coral-red, pops on blue)
    'o': (0xFF,0xA9,0x4D),   # warning orange
    'x': (0x5C,0x12,0x3E),   # dark red/plum (fills behind red)
}
BG, DIM, MID, INK, HI = (PAL[c] for c in 'kdmgh')
RED, ORANGE, DKRED = (PAL[c] for c in 'rox')
GREENS = {PAL[c] for c in 'kdmgh'}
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
    """multi-line string to rows, strip blank first/last lines and indentation"""
    lines = [l.strip() for l in s.strip('\n').split('\n')]
    return [l for l in lines if l]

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
