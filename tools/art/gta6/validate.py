"""Validate every PNG under art/gta6: exact size, palette-only colours, alpha only 0/255,
alert accents only where allowed, masks present/non-overlapping/non-touching and matching areas.json.
Self-contained: palette comes from gta6/common.py, so the classic validator is untouched."""
import os, sys, json, fnmatch, itertools
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import ROOT, BASE, ACCENTS
PAL = BASE | ACCENTS
# accents are only allowed in alert assets and in screens/previews; anywhere else = FAIL
ACCENT_OK = ['mockups/*','preview-gta6.png','icons/alerts/*','ui/button-danger-*','ui/header-bar-alert-*']
RULES = [  # (glob, (w,h) or None, must_be_opaque)
 ('map/vice-map*-160x146.png',(160,146),False),('map/masks/*.png',(160,146),False),('map/highlight/*.png',(160,146),False),
 ('markers/*.png',(8,8),False),('icons/*/*.png',(16,16),False),
 ('sprites/*/*-32.png',(32,32),False),('sprites/miguel/miguel-portrait-48.png',(48,48),True),
 ('ui/*-9slice-24.png',(24,24),False),('ui/header-bar*-24x8.png',(24,8),False),
 ('title/title-card-gta6-128x32.png',(128,32),False),('title/wordmark-*.png',None,False),
 ('mockups/*-360x640.png',(360,640),True),('mockups/*-1080x1920.png',(1080,1920),True),
 ('preview-gta6.png',None,True),
]
EXPECT = {  # files the game loads by name
 'markers':['marker-you-are-here','marker-home','marker-shop'],
 'icons/items':['item-bars','item-weed','item-ket','item-molly','item-lean','item-coke'],
 'icons/gear':['gear-ebike','gear-smokebomb','gear-pistol','gear-mgun'],
 'icons/packs':['pack-pockets','pack-backpack','pack-duffel','pack-cooler'],
 'icons/settings':['icon-coffee','icon-burger','icon-music-on','icon-music-off','icon-sfx-on','icon-sfx-off'],
 'icons/alerts':['icon-warning','icon-danger'],
 'sprites/miguel':['miguel-idle-32','miguel-hurt-32','miguel-portrait-48'],
 'sprites/enemy':['vcpd-idle-32','vcpd-attack-32'],
}
SCREENS=['01-name-entry','02-choose-world','03-map','04-buy-sell','05-travel','06-encounter','07-gear-shop','08-bank-loan','09-leaderboard','10-game-over','11-settings-about']
ACCENT_USERS=[]
def check(path):
    rel=os.path.relpath(path,ROOT); errs=[]
    im=Image.open(path)
    rule=next((r for r in RULES if fnmatch.fnmatch(rel,r[0])),None)
    if rule is None: errs.append('no rule for file')
    elif rule[1] and im.size!=rule[1]: errs.append(f'size {im.size} != {rule[1]}')
    im=im.convert('RGBA'); cols=im.getcolors(1<<24)
    bad_a=sum(n for n,(r,g,b,a) in cols if a not in (0,255))
    bad_c={(r,g,b) for n,(r,g,b,a) in cols if a==255 and (r,g,b) not in PAL}
    transparent=sum(n for n,(r,g,b,a) in cols if a==0)
    if bad_a: errs.append(f'{bad_a} semi-transparent px')
    if bad_c: errs.append(f'off-palette colours {sorted(bad_c)[:5]}')
    used_acc={c[:3] for n,c in cols if c[3]==255 and c[:3] in ACCENTS}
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
    for folder,names in EXPECT.items():
        for n in names:
            if not os.path.exists(os.path.join(ROOT,folder,n+'.png')): fail+=1; print('FAIL missing',f'{folder}/{n}.png')
    for sname in SCREENS:
        for sz in ('360x640','1080x1920'):
            if not os.path.exists(os.path.join(ROOT,'mockups',f'{sname}-{sz}.png')): fail+=1; print('FAIL missing mockup',sname,sz)
    meta=json.load(open(os.path.join(ROOT,'map/areas.json')))
    ids=[a['id'] for a in meta['areas']]
    if sum(a['home'] for a in meta['areas'])!=1 or sum(a['shop'] for a in meta['areas'])!=1: fail+=1; print('FAIL areas.json needs exactly one home and one shop')
    masks=sorted(x for x in files if '/map/masks/' in x)
    mids=[os.path.basename(m)[5:-4] for m in masks]
    if sorted(mids)!=sorted(ids): fail+=1; print('FAIL masks',mids,'!= areas.json',ids)
    for a in meta['areas']:
        if not os.path.exists(os.path.join(ROOT,'map',a['highlight'])): fail+=1; print('FAIL missing highlight',a['id'])
        mk=Image.open(os.path.join(ROOT,'map',a['mask'])).getchannel('A').load()
        mx,my=a['marker_xy']
        if not mk[mx+4,my+7]: fail+=1; print('FAIL marker tip outside its area',a['id'])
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
