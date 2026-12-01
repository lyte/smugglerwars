"""Miguel Caminos 48x48 portrait.

Pipeline: concept crop -> box downscale -> palette map (base 6 only, never alert accents)
-> despeckle -> hand shading for features and a teal cool-fill, so every world colour
is used with intent. Opaque night-purple background. No anti-aliasing, alpha 0 or 255.
"""
from PIL import Image
from collections import Counter
from common import *

src = Image.open('concepts/miguel-portrait-concept.jpg').convert('RGB')
c = src.crop((150,10,1000,860)).resize((48,48), Image.BOX)

def nearest(rgb):
    """Map mid skin to peach, not pink. Pink is reserved for real magenta rim light."""
    r,g,b=rgb
    L=0.30*r+0.55*g+0.15*b
    # true pink / magenta (high red, high blue, not a warm skin tone)
    if r>=160 and b>=90 and b>g-10 and g<=140:
        return 'm'
    if L<22: return 'k'
    if L<75: return 'd'
    if L<145: return 'g'     # mid skin = peach
    if L<200: return 'h'
    return 'h'

A=[[nearest(c.getpixel((x,y))) for x in range(48)] for y in range(48)]

def despeckle(A):
    B=[r[:] for r in A]
    for y in range(48):
        for x in range(48):
            nb=[A[y+dy][x+dx] for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)) if 0<=x+dx<48 and 0<=y+dy<48]
            if A[y][x] not in nb and nb:
                B[y][x]=Counter(nb).most_common(1)[0][0]
    return B
A=despeckle(despeckle(A))

def setp(x,y,v):
    if 0<=x<48 and 0<=y<48: A[y][x]=v

def hline(x0,x1,y,v):
    for x in range(x0,x1+1): setp(x,y,v)

def vline(x,y0,y1,v):
    for y in range(y0,y1+1): setp(x,y,v)

def fill_if(x,y,allowed,v):
    if 0<=x<48 and 0<=y<48 and A[y][x] in allowed: A[y][x]=v

# ---- cool teal fill on the shadow (right) side, like the Trek portrait's periwinkle ----
# Walk the right silhouette of the figure and wash adjacent plum/peach into teal/plum.
for y in range(6,48):
    xs=[x for x in range(48) if A[y][x]!='k']
    if not xs: continue
    xr=max(xs)
    # 1px teal rim on the right edge (even rows for a neon flicker)
    if xr+1<48 and A[y][xr+1]=='k' and y%2==0:
        setp(xr+1,y,'t')
    depth=2 if 30<=y<=40 else 4   # thin on the neck, fuller on hair and shoulder
    for i,x in enumerate(range(xr, max(xs[0], xr-depth)-1, -1)):
        cur=A[y][x]
        if i==0:
            setp(x,y,'t' if cur in 'mghd' else cur)
        elif i==1 and depth>2:
            if cur in 'mh': setp(x,y,'t')
            elif cur=='g': setp(x,y,'d')
        elif i>=2:
            if cur=='m': setp(x,y,'d')
            elif cur=='h': setp(x,y,'g')

# ---- hair: clearer clumps, a few peach/pink key-lights on the top-left, teal on the right ----
# flatten stray mid skin in the hair dome (y 1-9, mid-right)
for y in range(1,10):
    for x in range(10,40):
        # hair zone is above the forehead; keep only k/d plus planned highlights
        if y<=6 and A[y][x] in 'gh':
            setp(x,y,'d' if (x+y)%3 else 'k')
# key-light curls, top left
for (x,y,v) in [(12,2,'d'),(13,2,'d'),(14,3,'d'),(11,3,'d'),(12,3,'m'),(13,4,'d'),
                (14,5,'d'),(10,5,'d'),(11,6,'m'),(15,2,'d')]:
    setp(x,y,v)

# ---- forehead highlight and brow ----
# left brow (viewer's left, the facing brow)
hline(11,17,11,'d')
hline(12,16,10,'g')
# a cream highlight on the forehead
for x,y in [(12,9),(13,9),(14,9),(13,8)]: fill_if(x,y,'dgm','h')
# right brow in shadow
hline(21,25,12,'k')
hline(21,24,13,'d')

# ---- eyes ----
# left (facing) eye: socket, lid, pupil, catchlight, looking left
hline(12,17,13,'d')
hline(13,16,14,'k')          # upper lid / lash
setp(13,15,'k'); setp(14,15,'k'); setp(15,15,'d'); setp(16,15,'g')
setp(14,16,'d'); setp(15,16,'k'); setp(16,16,'h')  # iris + catchlight
setp(13,16,'g')
# right eye, smaller, in shadow, looking left
hline(22,25,15,'d')
setp(22,16,'k'); setp(23,16,'k'); setp(24,16,'d')
setp(23,17,'d')

# ---- nose (facing left): bridge, highlight, underside, nostril ----
setp(11,16,'g'); setp(11,17,'h'); setp(12,17,'h')
setp(11,18,'h'); setp(12,18,'g'); setp(13,18,'g')
setp(11,19,'g'); setp(12,19,'m'); setp(13,19,'g')  # a touch of pink bounce
setp(12,20,'d'); setp(11,20,'d'); setp(13,20,'g')
setp(12,21,'k')  # nostril

# ---- mouth and stubble ----
hline(13,17,23,'d')
hline(14,16,24,'g')          # upper lip
hline(13,17,25,'d')          # mouth line, flat / wary
setp(14,25,'k'); setp(15,25,'k')
setp(14,26,'g'); setp(15,26,'g'); setp(16,26,'d')
hline(13,18,27,'d')          # chin stubble
# jaw line, left
for y in range(22,32):
    fill_if(9,y,'ghm','d'); fill_if(10,y,'h','g')
# beard edge along the jaw toward the ear
for x,y in [(18,28),(19,29),(20,30),(21,30),(22,29),(23,28),(24,27)]:
    fill_if(x,y,'gmh','d')

# ---- ear + gold stud ----
# ear disk
for y in range(18,27):
    for x in range(27,31):
        if A[y][x]=='k' and x<=29: setp(x,y,'d')
setp(28,20,'g'); setp(29,21,'g'); setp(28,22,'d')
setp(28,23,'h'); setp(29,23,'g'); setp(28,24,'g')  # gold stud

# ---- neck planes: peach key, plum mid, teal cool ----
for y in range(32,40):
    for x in range(14,32):
        if A[y][x]=='k': continue
        if x<=18: fill_if(x,y,'d','g')
        elif x>=29: fill_if(x,y,'gmh','t' if (x+y)%2==0 else 'd')

# ---- gold chain, two strands over the collarbones ----
for (x0,y0,x1,y1) in [(11,40,18,47),(34,40,27,47)]:
    n=max(abs(x1-x0),abs(y1-y0))
    for i in range(n+1):
        x=round(x0+(x1-x0)*i/n); y=round(y0+(y1-y0)*i/n)
        if A[y][x]!='k':
            setp(x,y,'h')
            if 0<=y+1<48 and A[y+1][x] not in 'kh': setp(x,y+1,'g')

# ---- tank top: cream body, peach folds, plum armholes, a pink bounce only on the left strap ----
# left strap / shoulder
for y in range(40,48):
    for x in range(0,14):
        if A[y][x]=='k': continue
        if x<=3: setp(x,y,'m' if y>=44 else 'd')   # minor pink bounce on the far left
        elif A[y][x] in 'md': setp(x,y,'g')
# right strap already washed teal; keep cream highlight near the collarbone
for y in range(40,48):
    for x in range(30,48):
        if A[y][x] in 'mh' and x<36: setp(x,y,'g')

# a few peach/cream folds on the tank
for (x,y,v) in [(16,46,'h'),(17,47,'h'),(19,47,'g'),(31,46,'h'),(32,47,'h'),(8,47,'h')]:
    setp(x,y,v)

im=grid([''.join(r) for r in A],48,48)
save(im,'sprites/miguel/miguel-portrait-48.png')
preview(im,'/tmp/gta6_portrait_8x.png',8)
print(Counter(v for r in A for v in r))
