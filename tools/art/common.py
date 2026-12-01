import os
from PIL import Image
ROOT = "/workspace/smugglerwars/art/classic"
PAL = {
    'k': (0x00,0x00,0x00),   # bg
    'd': (0x0A,0x3A,0x0A),   # dim
    'm': (0x1A,0x8C,0x1A),   # mid
    'g': (0x33,0xFF,0x33),   # ink
    'h': (0xB6,0xFF,0xB6),   # hi
    # accents: ONLY for alerts, warnings, danger and high prices
    'r': (0xE0,0x4E,0x3C),   # alert red
    'o': (0xE8,0x96,0x3A),   # warning orange
    'x': (0x4A,0x16,0x10),   # dark red (alert fills/bars)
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
