"""README images from the checked-in title art.

Reads static/art/<world>/title/ and writes docs/images/. The Classic banner
is the SMUGGLERWARS wordmark on black, framed in the Classic greens, composed
at 256x64 and scaled 5x with nearest-neighbour to 1280x320. Each world's
title card is flattened onto that world's background and scaled 3x the same way.

Run from anywhere: python3 tools/art/docs_images.py
"""
import os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
ART = os.path.join(REPO, 'static', 'art')
OUT = os.path.join(REPO, 'docs', 'images')

# Classic greens. Same five colours as static/art/classic/ and tools/art/common.py.
BG = (0x00, 0x00, 0x00, 255)
DIM = (0x0A, 0x3A, 0x0A, 255)
MID = (0x1A, 0x8C, 0x1A, 255)
INK = (0x33, 0xFF, 0x33, 255)
HI = (0xB6, 0xFF, 0xB6, 255)
CLASSIC = {c[:3] for c in (BG, DIM, MID, INK, HI)}

# Logical banner. 256*5 = 1280, 64*5 = 320.
BANNER_SCALE = 5
BANNER_W, BANNER_H = 256, 64
TITLE_SCALE = 3

# Background each title card is flattened onto, from that world's palette.
WORLDS = (
    ('classic', 'title/title-card-classic-128x32.png', (0x00, 0x00, 0x00, 255)),
    ('starwars', 'title/title-card-starwars-128x32.png', (0x0D, 0x1B, 0x6E, 255)),
    ('startrek', 'title/title-card-startrek-128x32.png', (0x00, 0x00, 0x00, 255)),
    ('gta6', 'title/title-card-gta6-128x32.png', (0x1B, 0x0B, 0x2E, 255)),
)


def nearest(im, n):
    return im.resize((im.width * n, im.height * n), Image.Resampling.NEAREST)


def assert_crisp(im, n):
    """Every n-by-n block is one colour, so the scale was nearest-neighbour."""
    if im.width % n or im.height % n:
        raise SystemExit(f'{im.size} is not a {n}x scale')
    px = im.load()
    for y in range(0, im.height, n):
        for x in range(0, im.width, n):
            c = px[x, y]
            for dy in range(n):
                for dx in range(n):
                    if px[x + dx, y + dy] != c:
                        raise SystemExit(f'blurred pixel at {x + dx},{y + dy}')


def colors(im):
    return {c[:3] for _, c in im.getcolors(1 << 24) if c[3] == 255}


def frame(im):
    """2px bezel, top-left highlight, plus a 1px dim inner line. Classic greens only."""
    px = im.load()
    w, h = im.size
    outer = 2
    for y in range(h):
        for x in range(w):
            on_outer = x < outer or y < outer or x >= w - outer or y >= h - outer
            on_inner = x < outer + 1 or y < outer + 1 or x >= w - outer - 1 or y >= h - outer - 1
            if on_outer:
                if y < outer or x < outer:
                    px[x, y] = HI if (y == 0 or x == 0) else MID
                else:
                    px[x, y] = DIM if (y == h - 1 or x == w - 1) else MID
            elif on_inner:
                px[x, y] = DIM


def rules(im, y_dash, y_solid):
    """Dashed mid line with a dim line beside it, the same flourish as the stacked wordmark."""
    px = im.load()
    w, _ = im.size
    for x in range(6, w - 6):
        if x % 2 == 0:
            px[x, y_dash] = MID
        px[x, y_solid] = DIM


def banner():
    wm = Image.open(os.path.join(ART, 'classic', 'title', 'wordmark-smugglerwars.png')).convert('RGBA')
    extra = colors(wm) - CLASSIC
    if extra:
        raise SystemExit(f'wordmark has colours outside the Classic greens: {sorted(extra)}')
    if wm.width > BANNER_W - 12 or wm.height > BANNER_H - 16:
        raise SystemExit(f'wordmark {wm.size} does not fit a {BANNER_W}x{BANNER_H} banner')
    im = Image.new('RGBA', (BANNER_W, BANNER_H), BG)
    frame(im)
    x = (BANNER_W - wm.width) // 2
    y = (BANNER_H - wm.height) // 2
    rules(im, y - 5, y - 3)
    rules(im, y + wm.height + 2, y + wm.height + 4)
    im.alpha_composite(wm, (x, y))
    out = nearest(im, BANNER_SCALE)
    assert_crisp(out, BANNER_SCALE)
    if out.size != (1280, 320):
        raise SystemExit(f'banner {out.size} != 1280x320')
    extra = colors(out) - CLASSIC
    if extra:
        raise SystemExit(f'banner has colours outside the Classic greens: {sorted(extra)}')
    if any(c[3] != 255 for _, c in out.getcolors(1 << 24)):
        raise SystemExit('banner is not fully opaque')
    path = os.path.join(OUT, 'banner-classic.png')
    out.save(path)
    print(path, out.size)


def title_cards():
    for world, rel, bg in WORLDS:
        src = Image.open(os.path.join(ART, world, rel)).convert('RGBA')
        if src.size != (128, 32):
            raise SystemExit(f'{rel} is {src.size}, expected 128x32')
        flat = Image.new('RGBA', src.size, bg)
        flat.alpha_composite(src)
        out = nearest(flat, TITLE_SCALE)
        assert_crisp(out, TITLE_SCALE)
        if out.size != (128 * TITLE_SCALE, 32 * TITLE_SCALE):
            raise SystemExit(f'{world} title card {out.size}')
        # Flat pixels are the card's own colours plus the world background.
        allowed = colors(src) | {bg[:3]}
        extra = colors(out) - allowed
        if extra:
            raise SystemExit(f'{world} title card gained colours {sorted(extra)}')
        name = f'title-card-{world}.png'
        path = os.path.join(OUT, name)
        out.save(path)
        print(path, out.size)


def main():
    os.makedirs(OUT, exist_ok=True)
    banner()
    title_cards()


if __name__ == '__main__':
    main()
