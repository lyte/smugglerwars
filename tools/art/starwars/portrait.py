"""Kade Voss 48x48 portrait: GenerateImage concept (concepts/kade-portrait-concept.jpg),
box-downsampled, mapped onto the five world blues by luminance (RGB-nearest left the
face almost flat: the concept's brightest pixels sit closer to ink #E6ECFF than to
white), despeckled, then a hand-painted brow scar. Palette only, opaque, no AA."""
from PIL import Image
from collections import Counter
from common import *

src = Image.open('concepts/kade-portrait-concept.jpg').convert('RGB')
c = src.crop((220, 80, 880, 740)).resize((48, 48), Image.BOX)

def lum(p):
    return 0.299 * p[0] + 0.587 * p[1] + 0.114 * p[2]

# cuts: bg ~31, jacket/hair dark ~50-90, mid cloth/skin ~120-160,
# lit skin ~170-200, specular highlights 200+
CUTS = (38, 75, 150, 200)
KEYS = 'kdmgh'

def band(p):
    L = lum(p)
    for t, k in zip(CUTS, KEYS):
        if L < t:
            return k
    return KEYS[-1]

A = [[band(c.getpixel((x, y))) for x in range(48)] for y in range(48)]

def despeckle(A):
    B = [r[:] for r in A]
    for y in range(48):
        for x in range(48):
            nb = [A[y + dy][x + dx] for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))
                  if 0 <= x + dx < 48 and 0 <= y + dy < 48]
            if nb and A[y][x] not in nb:
                B[y][x] = Counter(nb).most_common(1)[0][0]
    return B

A = despeckle(A)

# eyebrow scar (viewer's left): thin dark diagonal down to the brow
FIX = [(16, 11, 'd'), (17, 12, 'd'), (17, 13, 'm'), (18, 13, 'd'), (18, 14, 'd')]
for x, y, col in FIX:
    A[y][x] = col

im = grid([''.join(r) for r in A], 48, 48)
if __name__ == '__main__':
    save(im, 'sprites/kade/kade-portrait-48.png')
    preview(im, '/tmp/kade_port.png', 8)
    print(Counter(v for r in A for v in r))
