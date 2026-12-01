"""GTA6 / Vice City world: palette + pixel-grid helpers (copied from classic, retargeted)."""
import os
from PIL import Image
WORLD = "gta6"
ROOT = "/workspace/smugglerwars/art/gta6"
PAL = {
    'k': (0x1B,0x0B,0x2E),   # bg   night purple
    'd': (0x5B,0x1F,0x5E),   # dim  plum
    'm': (0xFF,0x5F,0xA2),   # mid  sunrise pink
    'g': (0xFF,0xB3,0x6B),   # ink  peach
    'h': (0xFF,0xE3,0xA3),   # hi   gold / cream
    't': (0x3F,0xD6,0xC6),   # teal (world accent: water, neon, selection)
    # alert accents: ONLY for alerts, warnings, danger and high prices
    'r': (0xF0,0x1E,0x2C),   # alert red   (pure red, clearly redder than pink #FF5FA2)
    'o': (0xFF,0x76,0x10),   # warning orange (saturated, darker than peach #FFB36B)
    'x': (0x5C,0x08,0x14),   # dark red (fills behind red; redder than plum #5B1F5E)
}
BG, DIM, MID, INK, HI, TEAL = (PAL[c] for c in 'kdmght')
RED, ORANGE, DKRED = (PAL[c] for c in 'rox')
BASE = {PAL[c] for c in 'kdmght'}
GREENS = BASE   # name kept for compatibility with the classic scripts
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
