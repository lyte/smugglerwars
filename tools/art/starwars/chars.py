"""Star Wars world sprites: Kade Voss (idle, hurt), patrol trooper (idle, attack), squad-mate."""
from common import *
from PIL import Image, ImageDraw

def pad(rows, w=32, h=32):
    rows=[r+'.'*(w-len(r)) for r in rows]
    for r in rows: assert len(r)==w, (len(r), r)
    while len(rows)<h: rows.append('.'*w)
    assert len(rows)==h, len(rows)
    return rows

KADE_IDLE = pad(['']*2 + [
'............dmmmmmmd',
'...........ddmggmmmmd',
'...........dmhhhhgmmd',
'...........dkkhhgkkmd',
'..........hdhkhhgkmmd',
'..........hdhhhhggmmd',
'............dhhhhgmd',
'............dhmkkgmd',
'.............dhggmd',
'.............ddddmd',
'.........dmhhddddhhmmd',
'.......dhggmmhdhddhgmmmdd',
'.......dghdgmhdhddhmmdmmd',
'.......dghdgmhdhddhmmdmmd',
'.......dghdgmhdhddhmmdmmd',
'.......dghdgmhdhddhmmdmmd',
'.......dgmdmmmmhhmmmmdmmd',
'.......dgmdgmhdhddhmmdmdd',
'........hgdgmhdhddhmddmd',
'........hm.hgddd..mddd.hm',
'..........hgddd..mdddd',
'..........mgddd..mdddd',
'..........hhgdd..hmgdd',
'..........mgddd..mdddd',
'..........mgddd..mdddd',
'..........mgddd..mdddd',
'..........mgddd..ddddd',
'.........mhhhhm..mhhhhm',
'.........dddddd..dddddd'
])

def kade_hurt():
    """kneeling, knocked to one knee, clutching a shot shoulder (clearly not the idle pose)"""
    im=Image.new('RGBA',(32,32),(0,0,0,0)); d=ImageDraw.Draw(im)
    C=lambda c: PAL[c]+(255,)
    # back leg: knee on the ground, shin trailing behind
    d.line([(19,22),(22,28)],fill=C('d'),width=3); d.line([(22,29),(28,29)],fill=C('d'),width=2)
    d.rectangle([22,27,24,28],fill=C('h'))                       # knee plate
    d.rectangle([28,28,30,30],fill=C('m'))                       # boot
    # front leg: thigh forward, shin down, foot flat
    d.line([(17,22),(12,24)],fill=C('d'),width=3); d.line([(12,24),(12,29)],fill=C('d'),width=3)
    d.rectangle([11,23,13,24],fill=C('h'))                       # knee plate
    d.rectangle([8,29,14,29],fill=C('h')); d.rectangle([8,30,14,30],fill=C('d'))
    # torso hunched forward, jacket lit from the top-left, dark undersuit in the opening
    d.polygon([(12,13),(19,10),(23,13),(22,22),(16,23),(13,19)],fill=C('m'))
    d.line([(12,13),(19,10),(22,12)],fill=C('g'))
    d.line([(13,14),(18,11),(20,12)],fill=C('h'))
    d.line([(15,14),(16,22)],fill=C('d'),width=2)                 # undersuit (d, so it reads on the navy bg)
    d.point([(15,16),(15,18),(15,20)],fill=C('m'))                # rib
    d.line([(14,21),(21,21)],fill=C('d'))                         # belt
    d.point([(17,21)],fill=C('g'))                                # buckle
    d.line([(23,13),(22,22)],fill=C('d'),width=2)
    # collar + head bowed, buzz cut + eyes squeezed
    d.rectangle([11,11,16,13],fill=C('h'))
    d.ellipse([7,5,15,13],fill=C('d')); d.ellipse([7,7,13,13],fill=C('g'))
    d.ellipse([7,8,12,13],fill=C('h'))
    d.line([(8,6),(13,5)],fill=C('m'))
    d.point([(8,5),(9,5),(10,6)],fill=C('g'))                     # buzz highlight
    d.line([(8,9),(10,10)],fill=C('k')); d.line([(9,12),(11,12)],fill=C('k'))
    d.point([(12,9),(12,10)],fill=C('m'))
    # arm across body, hand clamped on the hit shoulder
    d.line([(14,15),(18,17),(20,13)],fill=C('g'),width=2)
    d.rectangle([19,11,21,13],fill=C('h'))
    # other arm braced on the knee
    d.line([(13,16),(11,20),(12,23)],fill=C('m'),width=2)
    # bolt impact at shoulder + incoming streak
    for x,y,c in [(23,9,'h'),(24,10,'h'),(22,8,'g'),(25,8,'g'),(24,11,'m'),(26,11,'g'),(27,10,'h'),(29,10,'h'),(30,10,'h'),(31,10,'m')]:
        d.point((x,y),fill=C(c))
    return im

TROOP_IDLE = pad([
'',
'.............hhhhgm',
'............hhggggmd',
'...........hggggggmmd',
'...........hgggggmmmd',
'...........hkkkkkkkkd',
'...........hgkkkkkkmd',
'...........hggmdmgmmd',
'............hgmdmgmd',
'.............dmmmmd',
'......hhhhmhghggggmmmmmgd.h',
'......hgggmhgdgggdgmmmdgd.m',
'.......dhmdhggggggmmmmdgd.m',
'.......dhmdhgdddddgmmmdgd.m',
'.......dhmdhggggggmmmmdgd.m',
'.......dhmdhgdddddgmmmdgd.m',
'.......dhmddddddddddddmgdhm',
'.......dhmdmmmmhhmmmmdmgdhm',
'........dd.hggmmhggmm.dddmm',
'...........hggd..hggd',
'...........hggd..mggd',
'...........dddd..dddd',
'...........hhgd..hmgd',
'...........hggd..mggd',
'...........hggd..mggd',
'...........hggd..mggd',
'...........dddd..dddd',
'..........hhhgd..hhmgd',
'..........ddddd..ddddd'
])

def troop_attack():
    rows=[list(r) for r in TROOP_IDLE]
    # clear the right arm + slung rifle (cols 21..25, rows 10..19)
    for y in range(10,20):
        for x in range(21,28): rows[y][x]='.'
    for y in range(10,18): rows[y][21]='d'
    # right arm raised forward, rifle shouldered and aimed RIGHT
    for x,y,c in [(21,11,'h'),(22,11,'h'),(23,11,'g'),(21,12,'m'),(22,12,'m'),(23,12,'m'),(24,12,'d'),(24,11,'d')]:
        rows[y][x]=c
    rifle={9:'............mm',10:'....dddddddddddddd',11:'..ddmmmmhhhhhhhhhhhh',12:'....dddmdd'}
    for y,s in rifle.items():
        for i,c in enumerate(s):
            if c!='.': rows[y][14+i-2 if False else 12+i]=c
    # muzzle flash at the right edge
    for x,y,c in [(31,8,'h'),(30,9,'g'),(31,9,'h'),(29,10,'g'),(30,10,'h'),(31,10,'h'),(30,11,'h'),(31,11,'h'),(30,12,'g'),(31,12,'h'),(31,13,'g'),(28,8,'m'),(28,13,'m')]:
        rows[y][x]=c
    # left (viewer) arm bent up to support the barrel
    for x,y,c in [(8,12,'.'),(9,12,'.'),(8,13,'.'),(9,13,'.'),(8,14,'.'),(9,14,'.'),(8,15,'.'),(9,15,'.'),(8,16,'.'),(9,16,'.'),(8,17,'.'),(9,17,'.'),(8,18,'.'),(9,18,'.'),
                  (7,12,'.'),(7,13,'.'),(7,14,'.'),(7,15,'.'),(7,16,'.'),(7,17,'.'),
                  (9,12,'h'),(10,12,'h'),(11,12,'g'),(12,12,'h'),(13,12,'h'),(14,12,'d')]:
        rows[y][x]=c
    return [''.join(r) for r in rows]

def render():
    atk=troop_attack()
    return {
      'sprites/kade/kade-idle-32.png': grid(KADE_IDLE,32,32),
      'sprites/kade/kade-hurt-32.png': kade_hurt(),
      'sprites/enemy/trooper-idle-32.png': grid(TROOP_IDLE,32,32),
      'sprites/enemy/trooper-attack-32.png': grid(atk,32,32),
      'sprites/enemy/trooper-squad-idle-32.png': grid([r.translate(str.maketrans('hgm','gmd')) for r in TROOP_IDLE],32,32),
    }

if __name__=='__main__':
    import sys
    ims=render()
    for k,im in ims.items(): save(im,k)
    sheet=Image.new('RGB',(5*(256+16)+16,256+32),(40,40,40))
    for i,im in enumerate(ims.values()):
        b=Image.new('RGBA',im.size,BG+(255,)); b.alpha_composite(im)
        sheet.paste(up(b,8),(16+i*(256+16),16))
    sheet.save(f'/tmp/swchars_{sys.argv[1] if len(sys.argv)>1 else "a"}.png')
