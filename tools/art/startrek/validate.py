"""Validate every PNG under art/<world> using validate_config.py: exact sizes, palette-only colours,
alpha only 0/255, accent placement, mask count/overlap/gap, marker anchors inside their area,
3x mockups = exact nearest-neighbour upscale of 1x, distinct idle/hurt poses."""
import os, sys, fnmatch, json, itertools
from PIL import Image
from validate_config import *
PAL=BASE|ACCENTS
ACCENT_USERS=[]
def check(path):
    rel=os.path.relpath(path,ROOT); errs=[]
    im=Image.open(path)
    rule=next((r for r in RULES if fnmatch.fnmatch(rel,r[0])),None)
    if rule is None: errs.append('no rule for file')
    elif rule[1] and im.size!=rule[1]: errs.append(f'size {im.size} != {rule[1]}')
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
    for d,_,fs in os.walk(ROOT): files+=[os.path.join(d,f) for f in fs if f.endswith('.png')]
    fail=0
    for f in sorted(files):
        rel,size,errs=check(f)
        if errs: fail+=1; print('FAIL',rel,size,'; '.join(errs))
    for rel in EXPECT:
        if not os.path.exists(os.path.join(ROOT,rel)): fail+=1; print('FAIL missing',rel)
    for folder,n in COUNTS.items():
        k=len([f for f in os.listdir(os.path.join(ROOT,folder)) if f.endswith('.png')]) if os.path.isdir(os.path.join(ROOT,folder)) else 0
        if k!=n: fail+=1; print(f'FAIL {folder}: {k} PNGs, expected {n}')
    # masks: no overlap, no touching, ids match areas.json, marker anchors inside their area
    masks=sorted(x for x in files if '/map/masks/' in x)
    ims={os.path.basename(m)[5:-4]:Image.open(m).convert('RGBA').getchannel('A') for m in masks}
    for (a,ia),(b,ib) in itertools.combinations(ims.items(),2):
        A=ia.load(); B=ib.load(); w,h=ia.size
        ov=sum(1 for y in range(h) for x in range(w) if A[x,y] and B[x,y])
        if ov: fail+=1; print('FAIL overlap',a,b,ov)
        touch=sum(1 for y in range(h) for x in range(w) if A[x,y] and any(0<=x+dx<w and 0<=y+dy<h and B[x+dx,y+dy] for dx,dy in((1,0),(-1,0),(0,1),(0,-1))))
        if touch: fail+=1; print('FAIL areas touch (no gap)',a,b,touch)
    meta=json.load(open(os.path.join(ROOT,'map/areas.json')))
    ids=[a['id'] for a in meta['areas']]
    if sorted(ids)!=sorted(ims): fail+=1; print('FAIL areas.json ids != masks',ids,sorted(ims))
    for a in meta['areas']:
        mx,my=a['marker_xy']
        if a['id'] in ims and not ims[a['id']].getpixel((mx+3,my+7)): fail+=1; print('FAIL marker anchor outside area',a['id'])
    if sum(a['home'] for a in meta['areas'])!=1 or sum(a['shop'] for a in meta['areas'])!=1: fail+=1; print('FAIL need exactly one home and one shop')
    # 3x mockups are exact nearest-neighbour upscales
    for f in files:
        if f.endswith('-360x640.png'):
            big=f.replace('-360x640','-1080x1920')
            if os.path.exists(big):
                a=Image.open(f).convert('RGBA').resize((1080,1920),Image.NEAREST); b=Image.open(big).convert('RGBA')
                if a.tobytes()!=b.tobytes(): fail+=1; print('FAIL 3x mockup is not a clean upscale',os.path.basename(big))
    # idle vs hurt must be clearly different poses (>=35% of figure pixels change)
    for i,hu in [('sprites/jorin/jorin-idle-32.png','sprites/jorin/jorin-hurt-32.png')]:
        A=Image.open(os.path.join(ROOT,i)).convert('RGBA'); B=Image.open(os.path.join(ROOT,hu)).convert('RGBA')
        a,b=A.tobytes(),B.tobytes(); diff=sum(1 for k in range(0,len(a),4) if a[k:k+4]!=b[k:k+4]); fig=sum(1 for k in range(3,len(a),4) if a[k])
        print(f'idle vs hurt: {diff} px differ ({100*diff//fig}% of the idle figure)')
        if diff<0.35*fig: fail+=1; print('FAIL hurt pose too similar to idle')
    print('accent colours used in:', ', '.join(sorted(ACCENT_USERS)))
    print(f'checked {len(files)} PNGs, {len(masks)} masks; failures: {fail}')
    sys.exit(1 if fail else 0)
