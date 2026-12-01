"""Dez Mercer 48x48 portrait: GenerateImage concept (concepts/dez-portrait-concept.jpg),
box-downsampled, mapped onto the five world greens by luminance (so mid-tones and the
black background survive — RGB-nearest alone folded the dark-green backdrop into dim
hair), despeckled, then hand-tuned brows, eyes and mouth. Palette only, opaque, no AA."""
from PIL import Image
from collections import Counter
from common import *

src = Image.open('concepts/dez-portrait-concept.jpg').convert('RGB')
c = src.crop((130, 60, 990, 920)).resize((48, 48), Image.BOX)

def lum(p):
    return 0.299 * p[0] + 0.587 * p[1] + 0.114 * p[2]

# cuts sit between the concept's clusters: bg ~25, hair/hoodie ~40-70,
# mid planes ~90-130, lit skin ~150-170, forehead highlights ~174+
CUTS = (28, 55, 110, 160)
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

def seg(x, y, cols):
    for i, ch in enumerate(cols):
        A[y][x + i] = ch

# left eye: heavy brow, narrow almond, tiny catchlight, almost no sclera
seg(11, 13, 'mmmmmm')
seg(11, 14, 'ddddddd')
seg(11, 15, 'dmhkdd')
seg(11, 16, 'mmdddm')
# right eye, deep shadow, thin glint
seg(21, 14, 'ddddd')
seg(21, 15, 'dkdmd')
seg(21, 16, 'ddddd')
# mouth: short grim crease, mid lower lip (don't punch a wide black bar)
for x in range(17, 23):
    if A[28][x] in 'gmh':
        A[28][x] = 'd'
    if A[29][x] == 'd':
        A[29][x] = 'm'

im = grid([''.join(r) for r in A], 48, 48)
if __name__ == '__main__':
    save(im, 'sprites/dez/dez-portrait-48.png')
    preview(im, '/tmp/dez_portrait_8x.png', 8)
    print(Counter(v for r in A for v in r))
