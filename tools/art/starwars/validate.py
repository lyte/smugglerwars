"""Validate every PNG under art/starwars (Star Wars / Coruscant world): exact size, palette-only colours, alpha only 0/255."""
import os, re, sys, fnmatch
from PIL import Image
ROOT='/workspace/smugglerwars/art/starwars'
BLUES={(0x0D,0x1B,0x6E),(0x2B,0x44,0xB8),(0x7F,0x93,0xE0),(0xE6,0xEC,0xFF),(0xFF,0xFF,0xFF)}
ACCENTS={(0xFF,0x5C,0x6C),(0xFF,0xA9,0x4D),(0x5C,0x12,0x3E)}   # coral red, amber orange, dark plum-red
PAL=BLUES|ACCENTS
# accents are only allowed in alert assets and in screens/previews; anywhere else = FAIL
ACCENT_OK=['mockups/*','preview-starwars.png','icons/alerts/*','ui/button-danger-*','ui/header-bar-alert-*']
RULES=[  # (glob, (w,h), must_be_opaque)
 ('map/coruscant-map*-160x146.png',(160,146),False),('map/masks/*.png',(160,146),False),('map/highlight/*.png',(160,146),False),
 ('markers/*.png',(8,8),False),('icons/*/*.png',(16,16),False),
 ('sprites/*/*-32.png',(32,32),False),('sprites/kade/kade-portrait-48.png',(48,48),False),
 ('ui/*-9slice-24.png',(24,24),False),('ui/header-bar*-24x8.png',(24,8),False),
 ('title/title-card-starwars-128x32.png',(128,32),False),('title/wordmark-*.png',None,False),
 ('mockups/*-360x640.png',(360,640),True),('mockups/*-1080x1920.png',(1080,1920),True),
 ('preview-starwars.png',None,True),
]
ACCENT_USERS=[]
def check(path):
    rel=os.path.relpath(path,ROOT); errs=[]
    im=Image.open(path); 
    rule=next((r for r in RULES if fnmatch.fnmatch(rel,r[0])),None)
    if rule is None: errs.append('no rule for file')
    else:
        if rule[1] and im.size!=rule[1]: errs.append(f'size {im.size} != {rule[1]}')
    im=im.convert('RGBA')
    bad_a=0; bad_c=set(); transparent=0
    for (n,(r,g,b,a)) in im.getcolors(1<<24):
        if a not in (0,255): bad_a+=n
        elif a==255 and (r,g,b) not in PAL: bad_c.add((r,g,b))
        elif a==0: transparent+=n
    if bad_a: errs.append(f'{bad_a} semi-transparent px')
    if bad_c: errs.append(f'off-palette colours {sorted(bad_c)[:5]}')
    used_acc={c[1][:3] for c in im.getcolors(1<<24) if c[1][3]==255 and c[1][:3] in ACCENTS}
    if used_acc and not any(fnmatch.fnmatch(rel,g) for g in ACCENT_OK):
        errs.append(f'accent colour used outside alert assets/screens: {sorted(used_acc)}')
    if used_acc: ACCENT_USERS.append(rel)
    if rule and rule[2] and transparent: errs.append('expected fully opaque')
    if rel.startswith('map/masks/') and transparent==im.width*im.height: errs.append('empty mask')
    return rel, im.size, errs
if __name__=='__main__':
    files=[]
    for d,_,fs in os.walk(ROOT):
        files+= [os.path.join(d,f) for f in fs if f.endswith('.png')]
    fail=0
    for f in sorted(files):
        rel,size,errs=check(f)
        if errs: fail+=1; print('FAIL',rel,size,'; '.join(errs))
    # masks must not overlap and must each be present
    import itertools
    masks=sorted(x for x in files if '/map/masks/' in x)
    ims=[Image.open(m).convert('RGBA') for m in masks]
    for (a,ia),(b,ib) in itertools.combinations(zip(masks,ims),2):
        A=ia.getchannel('A').load(); B=ib.getchannel('A').load()
        ov=sum(1 for y in range(ia.height) for x in range(ia.width) if A[x,y] and B[x,y])
        if ov: fail+=1; print('FAIL overlap',os.path.basename(a),os.path.basename(b),ov)
        touch=sum(1 for y in range(ia.height) for x in range(ia.width) if A[x,y] and any(0<=x+dx<ia.width and 0<=y+dy<ia.height and B[x+dx,y+dy] for dx,dy in((1,0),(-1,0),(0,1),(0,-1))))
        if touch: fail+=1; print('FAIL areas touch (no gap)',os.path.basename(a),os.path.basename(b),touch)
    print('accent colours used in:', ', '.join(sorted(ACCENT_USERS)))
    print(f'checked {len(files)} PNGs, {len(masks)} masks; failures: {fail}')
    sys.exit(1 if fail else 0)
