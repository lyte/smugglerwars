from common import *
from PIL import Image

def pad(rows, w=32, h=32):
    rows=[r+'.'*(w-len(r)) for r in rows]
    for r in rows: assert len(r)==w, (len(r), r)
    while len(rows)<h: rows.append('.'*w)
    assert len(rows)==h, len(rows)
    return rows

DEZ_IDLE = pad(['']*2 + [
'............dmmmmmmd',
'...........ddmhmmhmdd',
'...........dmhhhhgmmd',
'...........dkkhhgkkmd',
'..........hdhkhhgkmmd',
'..........hdhhhhggmmd',
'............dhhhhgmd',
'............dhmkkgmd',
'.............dhhgmd',
'..............dgmd',
'.........ddhggghggmmmdd',
'.......dhggmmgmmmmmmmmdd',
'.......dghdgmmgmmgmmmdmmd',
'.......dghdgmmmmmmmmmdmmd',
'.......dghdgmmmmmmmmmdmmd',
'.......dgmdgmmmmmmmmmdmmd',
'.......dgmdgmdddddddmdmmd',
'.......dgmdgmmmmmmmmmdmmd',
'........hgdmmmmmmmmmmdgm',
'........hm.hgddd..mdddd.md',
'..........hgddd..mdddd',
'..........mgddd..mdddd',
'..........mmddd..mmddd',
'..........mgddd..mdddd',
'..........mgddd..mdddd',
'..........mgddd..mdddd',
'..........mgddd..ddddd',
'........hhhhhhm..mhhhhhh',
'........ddddddd..ddddddd'
])

def shift_rows(rows, y0, y1, dx):
    out=list(rows)
    for y in range(y0, y1+1):
        r=rows[y]
        out[y]=('.'*dx + r)[:32] if dx>0 else (r[-dx:]+'.'*(-dx))
    return out

def setpx(rows, pts):
    rows=[list(r) for r in rows]
    for (x,y,c) in pts: rows[y][x]=c
    return [''.join(r) for r in rows]

# hurt: lean back, head snapped, eyes shut, mouth open, impact spark
DEZ_HURT = shift_rows(DEZ_IDLE, 2, 11, 2)
DEZ_HURT = shift_rows(DEZ_HURT, 12, 20, 1)
DEZ_HURT = setpx(DEZ_HURT, [
  # eyes shut (lines) row 6 head now at x13..22
  (15,6,'k'),(16,6,'k'),(19,6,'k'),(20,6,'k'),(15,5,'h'),(16,5,'k'),(19,5,'k'),(20,5,'m'),
  # mouth open grimace
  (16,9,'k'),(17,9,'k'),(16,10,'k'),(17,10,'k'),
  # impact spark at top-left
  (4,5,'h'),(4,6,'h'),(4,7,'h'),(2,6,'h'),(3,6,'h'),(5,6,'h'),(6,6,'h'),
  (2,4,'g'),(6,4,'g'),(2,8,'g'),(6,8,'g'),(8,6,'m'),(0,6,'m'),
  # sweat/blood drops
  (24,4,'g'),(25,6,'g'),(24,8,'m'),
  # clutch: hand moved to stomach
  (9,20,'.'),(8,21,'.'),(9,21,'.'),(8,20,'.'),(12,18,'h'),(13,18,'h'),(12,19,'g'),
])

KOW_IDLE = pad([
'',
'............dmmmmmmd',
'...........dmhhhhhmmd',
'...........dgggggggmd',
'...........dkkkkkkkkd',
'........dmhggggggggmmmmd',
'...........ddddddddddd',
'...........dhkhhgkhmd',
'...........dhhhhgmmmd',
'...........dkkkkkkkmd',
'............dhhkkgmd',
'.............ddhmdd',
'......dhhggggmhkhmgggmmmd',
'......dhhgggggmhkhmggmmmd',
'......dhhgggggmmkmmgggmmmd',
'......dhgdhhgggmkmgggmmdmmd',
'......dhgdhhgggmkmgggmmdmmd',
'......dhgdgggggmkmgggmmdmmd',
'......dhgdgggggmmmgggmmdmmd',
'......dhgdmmmmmhhmmmmmmdmmd',
'......dhgdgggggmmggggmmdmmd',
'......hhgdgggggdkgggggmdmhh',
'......hh.dhgggmdkdgggmmd.hh',
'.........dhggggdkdggggmd',
'.........dhgggmdkdgggmmd',
'.........dhggggdkdgggmmd',
'.........ddddddkkkdddddd',
'...........gdd....mdd',
'...........gdd....mdd',
'..........hgkkk...gkkkd',
'..........ddddd...ddddd'
])

# attack: body shifted right, gun arm extended to the left, muzzle flash
KOW_ATK = [r for r in KOW_IDLE]
KOW_ATK = shift_rows(KOW_ATK, 0, 31, 4)
KOW_ATK = setpx(KOW_ATK, [
  # remove lowered left arm/hand (cols 10..12 rows 15..22 after shift)
  *[(x,y,'.') for y in range(21,23) for x in range(10,13)],
])
# draw extended arm row 13-15 from x=3..11
arm = [
 (13, '...mmhhhhhhhd'),
 (14, '..dhhggggggggd'),
 (15, '..dmmmmmmmmmd'),
]
KOW_ATK=[list(r) for r in KOW_ATK]
for y,s in arm:
    for x,c in enumerate(s):
        if c!='.': KOW_ATK[y][x]=c
# lower left sleeve now empty: fill coat side
for y in range(16,23):
    KOW_ATK[y][10]='d'; KOW_ATK[y][11]='h'; KOW_ATK[y][12]='g'
KOW_ATK[21][10]='d'; KOW_ATK[22][10]='.'; KOW_ATK[22][11]='.'; KOW_ATK[22][12]='.'
# gun in hand + flash
for x,y,c in [(0,12,'g'),(1,12,'h'),(2,12,'h'),(3,12,'h'),(4,12,'m'),(1,13,'h'),(2,13,'k'),(2,14,'h'),(0,11,'h'),(0,13,'h'),(0,14,'g'),(1,11,'g'),(1,15,'g')]:
    KOW_ATK[y][x]=c
KOW_ATK=[''.join(r) for r in KOW_ATK]
# v2: aim RIGHT (toward Dez's side of the encounter layout): mirror, then a bigger muzzle flash
KOW_ATK=[r[::-1] for r in KOW_ATK]
_f=[list(r) for r in KOW_ATK]
for x,y,c in [(31,9,'h'),(30,10,'g'),(31,10,'g'),(29,11,'g'),(31,11,'h'),(31,12,'h'),(30,12,'h'),(31,13,'h'),(29,14,'g'),(31,14,'g'),(30,14,'g'),(31,15,'h'),(28,10,'m'),(28,15,'m')]:
    if _f[y][x]=='.': _f[y][x]=c
KOW_ATK=[''.join(r) for r in _f]

def render():
    return {
      'sprites/dez/dez-idle-32.png': grid(DEZ_IDLE,32,32),
      'sprites/enemy/kowalski-idle-32.png': grid(KOW_IDLE,32,32),
      'sprites/enemy/kowalski-attack-32.png': grid(KOW_ATK,32,32),
      'sprites/enemy/deputy-idle-32.png': grid([r.translate(str.maketrans('hgm','gmd')) for r in KOW_IDLE],32,32),
    }

if __name__=='__main__':
    import sys
    ims=render()
    for k,im in ims.items(): save(im,k)
    sheet=Image.new('RGB',(5*(256+16)+16,256+32),(40,40,40))
    for i,im in enumerate(ims.values()):
        b=Image.new('RGBA',im.size,(0,0,0,255)); b.alpha_composite(im)
        sheet.paste(up(b,8),(16+i*(256+16),16))
    tag=sys.argv[1] if len(sys.argv)>1 else 'a'
    sheet.save(f'/tmp/chars_{tag}.png')
