#!/usr/bin/env python3
"""Favicon, touch icon, and PWA icons from static/icons/icon-900.png.

Nearest-neighbour only. When the target size does not divide 900, scale to
the largest divisor that fits and center that image on black. Maskable icons
keep the mark inside the center 80% and pad the rest black.
"""
import math
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "static" / "icons" / "icon-900.png"
ICONS = ROOT / "static" / "icons"
BLACK = (0, 0, 0, 255)


def divisors(n):
    out = []
    for k in range(1, int(math.sqrt(n)) + 1):
        if n % k == 0:
            out.append(k)
            if k * k != n:
                out.append(n // k)
    return sorted(out)


SIZES = divisors(900)


def crisp(limit):
    """Largest integer scale of the 900px source that is still <= limit."""
    fit = [s for s in SIZES if s <= limit]
    if not fit:
        raise SystemExit(f"no crisp size fits in {limit}")
    return fit[-1]


def scaled(src, size):
    """One source pixel per output pixel: the center of each integer block."""
    if src.width != 900 or src.height != 900:
        raise SystemExit(f"source is {src.size}, expected 900x900")
    if 900 % size != 0:
        raise SystemExit(f"{size} is not a divisor of 900")
    factor = 900 // size
    offset = factor // 2
    out = Image.new("RGBA", (size, size))
    src_px = src.load()
    out_px = out.load()
    for y in range(size):
        sy = y * factor + offset
        for x in range(size):
            out_px[x, y] = src_px[x * factor + offset, sy]
    return out


def place(mark, canvas):
    """Center mark on a black square. mark must already be crisp."""
    if mark.width > canvas or mark.height > canvas:
        raise SystemExit(f"{mark.size} does not fit in {canvas}")
    im = Image.new("RGBA", (canvas, canvas), BLACK)
    x = (canvas - mark.width) // 2
    y = (canvas - mark.height) // 2
    im.alpha_composite(mark, (x, y))
    return im


def icon(src, canvas, safe=False):
    limit = int(canvas * 0.8) if safe else canvas
    return place(scaled(src, crisp(limit)), canvas)


def write_png(im, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    im.save(path, "PNG")
    print(path.relative_to(ROOT), im.size)


def main():
    src = Image.open(SRC).convert("RGBA")
    any_192 = icon(src, 192)
    any_512 = icon(src, 512)
    mask_192 = icon(src, 192, safe=True)
    mask_512 = icon(src, 512, safe=True)
    fav32 = icon(src, 32)
    fav16 = icon(src, 16)
    touch = icon(src, 180)
    write_png(any_192, ICONS / "icon-192.png")
    write_png(any_512, ICONS / "icon-512.png")
    write_png(mask_192, ICONS / "icon-192-maskable.png")
    write_png(mask_512, ICONS / "icon-512-maskable.png")
    write_png(fav32, ICONS / "favicon-32.png")
    write_png(touch, ROOT / "static" / "apple-touch-icon.png")
    ico = ROOT / "static" / "favicon.ico"
    fav32.save(ico, format="ICO", sizes=[(16, 16), (32, 32)], append_images=[fav16])
    print(ico.relative_to(ROOT), "16+32")


if __name__ == "__main__":
    main()
