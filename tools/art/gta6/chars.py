"""Miguel Caminos (idle/hurt) and VCPD officer (idle/attack + partner) as hand-placed 32x32 pixel art.

Lighting matches the 48x48 portrait: peach key from the left, plum midtones, teal cool fill
on the right, pink only as a minor bounce. Palette letters only; no anti-aliasing.
Silhouettes stay readable; idle and hurt stay clearly different poses.
"""
from common import *
from PIL import Image

class C:
    def __init__(s): s.g=[['.']*32 for _ in range(32)]
    def r(s,x0,y0,x1,y1,c):
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                if 0<=x<32 and 0<=y<32: s.g[y][x]=c
    def p(s,pts,c):
        for x,y in pts:
            if 0<=x<32 and 0<=y<32: s.g[y][x]=c
    def col(s,x,y0,y1,c):
        s.p([(x,y) for y in range(y0,y1+1)],c)
    def rows(s): return [''.join(r) for r in s.g]

def miguel_head(c,ox,oy,hurt=False):
    """Head with portrait lighting. ox,oy shift the whole head (used by the hurt pose)."""
    X=lambda x:x+ox; Y=lambda y:y+oy
    # hair: plum/night cap, cream key on the top-left, teal rim on the right
    c.r(X(12),Y(2),X(19),Y(4),'d')
    c.p([(X(11),Y(3)),(X(11),Y(4)),(X(20),Y(4)),(X(12),Y(1)),(X(15),Y(1)),(X(17),Y(1))],'d')
    c.p([(X(13),Y(2)),(X(14),Y(3)),(X(16),Y(2))],'h')          # cream key-light curls
    c.p([(X(12),Y(3))],'m')                                   # one pink bounce, minor
    c.p([(X(19),Y(2)),(X(20),Y(3)),(X(20),Y(4)),(X(20),Y(5))],'t')  # teal rim
    # face: peach, cream forehead, teal cool fill on the right
    c.r(X(12),Y(5),X(19),Y(9),'g'); c.r(X(13),Y(10),X(18),Y(10),'g')
    c.p([(X(13),Y(5)),(X(14),Y(5))],'h')
    c.p([(X(12),Y(5))],'d')                                   # hairline
    c.p([(X(19),Y(6)),(X(19),Y(8)),(X(19),Y(10))],'t')            # thin teal rim, not a cheek smear
    c.p([(X(18),Y(9)),(X(18),Y(10))],'d')                         # plum jaw
    c.p([(X(11),Y(6)),(X(11),Y(7))],'g'); c.p([(X(11),Y(8))],'h')  # ear + gold stud
    if hurt:
        # squeezed-shut eyes and an open grimace
        c.p([(X(13),Y(6)),(X(14),Y(7)),(X(16),Y(7)),(X(17),Y(6))],'k')
        c.r(X(14),Y(9),X(16),Y(10),'k'); c.p([(X(15),Y(9))],'d')
    else:
        c.p([(X(13),Y(5)),(X(14),Y(5)),(X(16),Y(5)),(X(17),Y(5))],'d')  # brows (forehead h sits under)
        c.p([(X(13),Y(5)),(X(14),Y(5))],'h')                            # keep forehead
        c.p([(X(13),Y(6)),(X(16),Y(6))],'d'); c.p([(X(14),Y(6)),(X(17),Y(6))],'k')  # lids + pupils
        c.p([(X(15),Y(7))],'h'); c.p([(X(16),Y(7))],'d')                # nose highlight + underside
        c.p([(X(14),Y(9)),(X(15),Y(9)),(X(16),Y(9)),(X(17),Y(9))],'d')  # stubble / mouth
        c.p([(X(15),Y(9))],'k')                                        # mouth line
        c.p([(X(14),Y(10)),(X(17),Y(10))],'d')

def miguel_idle():
    c=C()
    miguel_head(c,0,0)
    # neck: peach, teal on the right
    c.r(14,11,17,11,'g'); c.p([(17,11)],'t')
    # shoulders and arms: peach, cream highlight on the lit left, teal fill on the right
    c.r(9,12,22,13,'g')
    c.r(8,13,10,21,'g'); c.r(21,13,23,21,'g')
    c.col(8,14,21,'h')        # lit outer arm
    c.col(23,14,21,'t')       # 1px teal rim only — the arm stays peach
    # tank: cream body, peach folds, plum armholes, teal on the far right
    c.r(11,12,20,22,'h')
    c.r(14,12,17,13,'g'); c.p([(13,12),(18,12)],'h')
    c.col(11,14,22,'g'); c.col(20,14,22,'t')
    c.p([(12,16),(12,17),(19,16),(19,17)],'d')
    c.p([(14,14),(17,14)],'h')
    c.p([(11,12),(11,13),(11,14),(20,12),(20,13),(20,14),(12,15),(19,15)],'d')  # armholes
    c.p([(14,11),(17,11)],'g')
    # gold chain + pendant
    c.p([(13,13),(13,14),(14,15),(15,16),(16,16),(17,15),(18,14),(18,13)],'h')
    c.p([(15,17),(16,17)],'g')
    # hands
    c.r(8,21,10,22,'g'); c.r(21,21,23,22,'g')
    c.p([(8,22)],'h'); c.p([(23,22)],'t')
    # board shorts: teal, plum waist, cream drawstring, peach (not pink) flowers
    c.r(11,22,20,27,'t'); c.r(11,22,20,22,'d'); c.p([(15,23),(16,24)],'h')
    c.p([(12,24),(18,25),(13,26),(19,23)],'g')
    c.r(15,25,16,27,'.')
    # legs: peach, teal on the right shin
    c.r(12,28,14,29,'g'); c.r(17,28,19,29,'g')
    c.p([(12,28),(12,29)],'h'); c.p([(19,28),(19,29)],'t')
    # sneakers: cream uppers, plum sole, teal tab — no pink sole
    c.r(11,30,15,30,'h'); c.r(16,30,20,30,'h')
    c.r(11,31,15,31,'d'); c.r(16,31,20,31,'d')
    c.p([(13,30),(18,30)],'t')
    return c.rows()

def miguel_hurt():
    """Recoils back and right-of-frame: hand to head, other arm clutching the side, knee buckled.
    Same lighting as idle, so the two poses stay easy to tell apart by silhouette."""
    c=C()
    miguel_head(c,3,1,hurt=True)
    c.r(16,12,19,12,'g'); c.p([(19,12)],'t')                  # neck
    c.r(12,13,23,14,'g')
    c.r(13,13,22,23,'h'); c.r(16,13,19,14,'g'); c.p([(15,13),(20,13)],'h')
    c.col(22,15,23,'d'); c.p([(22,15),(22,23)],'t')  # plum fold, teal only at the rim
    c.col(13,15,23,'g')
    c.p([(14,16),(14,17),(21,16),(21,17)],'d')
    c.p([(15,14),(16,15),(17,16),(18,16),(19,15),(20,14)],'h')  # chain swings
    # left arm up to the head: peach, cream on the outer/lit side
    c.r(9,13,12,15,'g'); c.r(8,9,10,13,'g'); c.r(10,6,13,9,'g')
    c.col(8,10,14,'h'); c.p([(11,6),(12,6)],'h')
    c.p([(13,13),(13,14),(13,15),(22,13),(22,14),(22,15)],'d')  # armholes
    # right arm folded across the stomach (clutch): teal on the outer edge
    c.r(23,14,25,18,'g'); c.r(17,18,24,20,'g')
    c.col(25,15,18,'t'); c.p([(17,20),(18,20)],'d')
    # shorts tilted, same teal/plum language
    c.r(13,23,22,27,'t'); c.r(13,23,22,23,'d'); c.p([(17,24),(18,25)],'h'); c.p([(14,25),(20,26)],'g')
    c.r(17,26,18,27,'.')
    # legs: planted left, buckled right
    c.r(13,28,15,29,'g'); c.p([(13,28)],'h')
    c.r(11,30,15,30,'h'); c.r(11,31,15,31,'d'); c.p([(13,30)],'t')
    c.r(20,28,23,28,'g'); c.r(22,29,24,29,'g'); c.p([(24,29)],'t')
    c.r(21,30,26,30,'h'); c.r(21,31,26,31,'d'); c.p([(24,30)],'t')
    # impact burst (cream/peach, one pink spark) + teal sweat
    c.p([(2,15),(3,15),(4,15),(5,15),(3,13),(3,14),(3,16),(3,17),(1,13),(5,13),(1,17),(5,17)],'h')
    c.p([(0,15),(6,15),(3,12),(3,18)],'g')
    c.p([(4,14)],'m')                                          # one pink spark
    c.p([(27,5),(28,7),(26,8)],'t')
    return c.rows()

def cop(attack=False, shirt='t', pants='d'):
    """VCPD officer. shirt/pants are palette letters so the partner can be a cream-shirt recolour.
    Same left-key / right-teal lighting as Miguel."""
    c=C()
    # cap: plum crown, cream band, night brim, gold badge; no pink
    c.r(10,2,21,3,'d'); c.r(11,4,20,4,'h'); c.r(11,5,20,5,'k')
    c.p([(15,2),(16,2),(15,3),(16,3)],'g')                    # badge
    c.p([(20,2),(21,3)],'t')                                  # teal rim on the cap
    # face: peach, teal cool fill, teal aviators with cream glints
    c.r(12,6,19,11,'g')
    c.p([(19,8),(19,9),(19,10),(18,11)],'t')
    c.p([(13,6),(14,6)],'h')                                  # forehead
    c.r(12,7,19,8,'t'); c.p([(15,7),(16,8)],'d'); c.p([(13,7),(17,7)],'h')
    c.r(14,10,17,10,'d'); c.p([(15,11),(16,11)],'d')           # moustache + mouth
    c.p([(11,8),(11,9)],'g'); c.p([(11,9)],'h')                # ear + hint of a stud
    c.r(14,12,17,12,'g'); c.p([(17,12)],'t')                  # neck
    # torso
    c.r(9,13,22,23,shirt)
    c.r(14,13,17,14,'h' if shirt!='h' else 'g')                # collar
    c.col(15,15,22,'d')                                       # placket
    c.r(11,16,12,17,'h'); c.p([(12,16)],'g')                  # badge
    c.r(19,16,20,16,'d')                                      # pocket flap
    c.r(8,13,9,17,shirt)                                      # sleeves
    c.r(22,13,23,17,shirt)
    # form: highlight on the lit left, teal (or plum, if the shirt is already teal) on the right
    # teal shirt: plum folds. cream shirt: peach folds + a 1px teal rim, not a teal sleeve
    fold = 'd' if shirt=='t' else 'g'
    hi   = 'h' if shirt!='h' else 'g'
    c.col(9,14,22,hi)
    c.col(22,14,22,fold)
    c.col(23,13,17,'t')
    c.r(9,23,22,23,'h'); c.p([(15,23),(16,23)],'g')           # belt + buckle
    if attack:
        # gun arm extended right, flash; teal on the top of the forearm
        c.r(22,14,27,15,'g'); c.r(26,12,29,13,'h'); c.r(27,14,28,15,'d'); c.p([(29,13)],'d')
        c.p([(27,14)],'t')
        c.p([(31,9),(30,10),(31,11),(31,12),(31,13),(31,14),(30,15),(31,16),(30,12),(30,13)],'h')
        c.p([(30,11),(30,14),(29,10),(29,15)],'g')
        c.r(7,18,8,22,'g'); c.col(7,18,22,'h')                # off hand, lit
        # no hanging right arm
        c.p([(23,y) for y in range(18,23)],'.')
        c.r(21,17,22,22,shirt)
        c.col(22,17,22,fold)
    else:
        c.r(7,18,8,22,'g'); c.r(23,18,24,22,'g')
        c.col(7,18,22,'h'); c.col(24,18,22,'t')               # hands: lit left, cool right
        c.r(22,21,24,24,'d'); c.p([(23,22)],'h')             # holster
    # trousers: plum, teal side stripe (not pink), night boots with plum toe
    c.r(10,24,21,29,pants); c.r(15,26,16,29,'.')
    c.col(10,24,29,'t'); c.col(21,24,29,'t')
    c.r(9,30,14,31,'k'); c.r(17,30,22,31,'k')
    c.r(9,30,14,30,'d'); c.r(17,30,22,30,'d')
    c.p([(22,30),(22,31)],'t')
    return c.rows()

def render():
    return {
      'sprites/miguel/miguel-idle-32.png': grid(miguel_idle(),32,32),
      'sprites/miguel/miguel-hurt-32.png': grid(miguel_hurt(),32,32),
      'sprites/enemy/vcpd-idle-32.png': grid(cop(False),32,32),
      'sprites/enemy/vcpd-attack-32.png': grid(cop(True),32,32),
      'sprites/enemy/vcpd-partner-idle-32.png': grid(cop(False,shirt='h',pants='d'),32,32),
    }

if __name__=='__main__':
    import sys
    ims=render()
    for k,im in ims.items(): save(im,k)
    sheet=Image.new('RGB',(len(ims)*(256+16)+16,256+32),BG)
    for i,im in enumerate(ims.values()):
        b=Image.new('RGBA',im.size,BG+(255,)); b.alpha_composite(im)
        sheet.paste(up(b,8),(16+i*(256+16),16))
    sheet.save(f'/tmp/gta6_chars_{sys.argv[1] if len(sys.argv)>1 else "a"}.png')
