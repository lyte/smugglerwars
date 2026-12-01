"""Star Trek / Orion world: 32x32 character sprites, hand-authored pixel grids.

Shaded in the same language as the 48x48 portrait: peach highlights, orange
midtones, salmon form-shadow, lilac cool midtones and rim light, periwinkle
cloth, violet deep shadow, black sockets. Warm key on the face (the side each
character faces), cool rim on the far side. Silhouettes stay readable; Jorin
hurt is a clearly different pose (kneeling, doubled over, eyes shut, sparks).
"""
from common import *

# k black  d violet  m periwinkle  g orange  h peach  l lilac  s salmon

def rows32(*lines):
    out=[]
    for line in lines:
        line=line.replace(' ','') if False else line
        assert len(line)==32, (len(line), line)
        out.append(line)
    assert len(out)==32, len(out)
    return out

# Jorin Kesh, 3/4 view facing left (toward the enemy). Torn duty tunic,
# insignia ripped off (pale lilac patch), stubble, grey temples.
# Lit from the left (face), lilac rim on the right.
JORIN_IDLE = rows32(
'................................',
'................................',
'.............dggddd.............',
'............dgddddddl...........',
'...........ddghhhhddl...........',
'...........dghhhhhgdl...........',
'...........hdddhddhsl...........',
'...........hkhhkhssl............',
'..........hhhhhggssl............',
'...........hhhggssl.............',
'...........hhddddgs.............',
'............sgsds...............',
'.............hgs................',
'...........mmhgslm..............',
'........hddddmmmmmddddl.........',
'.......mhddddddddddddddl........',
'.......mhddddhmmmmddddddl.......',
'.......mmdhmmmmmmmmllmdsl.......',
'.......hmdhmmmmmmdmmkkmdhk......',
'.......hmdhmmmmmmdmmmmmdkh......',
'.......mmdmmmmmmdmmmmmdhs.......',
'.......mmdmmmmmmdmmmmmdss.......',
'.......hhddddddddgddddddhh......',
'.......hs.mdddd..mdddd.hs.......',
'..........hmddd..mdddd..........',
'..........hmddd..mdddd..........',
'..........mdddd..mdddd..........',
'..........mdddd..dmddd..........',
'..........mdddd..dmddd..........',
'.........hlllll..llllll.........',
'.........dddddd..dddddd.........',
'................................',
)

# Hurt: hit in the chest, dropped to one knee, doubled over clutching the
# wound, eyes shut, sparks. Same shading, clearly different silhouette.
JORIN_HURT = rows32(
'................................',
'................................',
'....h....h......................',
'.....h..h.......................',
'...hh.hgh.hh....................',
'.....h..h.......................',
'....h....h......................',
'................................',
'............dggddd..............',
'...........dgddddddl............',
'..........ddghhhhddl............',
'..........dghhhhhgdl............',
'..........hdddhddhsl............',
'..........hhkkhkkhsl............',
'.........hhhhhggsssdddd.........',
'..........hhhddgssmmddddl.......',
'...........sgsdsmmmmmdddd.......',
'............hhggmmmmmllmddl.....',
'...........hhhgmhmmmmlkkmddl....',
'............hhmhmmmmdmmmmddl....',
'.............dmmmmmdmmmmmddl....',
'..............dddddgddddddsds...',
'..........hmddddddd..ddddsd.....',
'.........hmdddd.......mdddd.ss..',
'.........hmddd........mdddddhh..',
'.........mdddd........dmddddhs..',
'.........mdddd.......dmdddddd...',
'.........mdddd......mddddddd....',
'........hlllll.....mmmmddddllll.',
'........dddddd.....dddddddddddd.',
'................................',
'................................',
)

# Orion Syndicate enforcer: broad, bald with topknot, lilac skin, studded
# leather vest, arm bands. Faces right (toward the player). Lit on the face
# (right), cool/darker on the left.
ENF_IDLE = rows32(
'................................',
'..............hgh...............',
'..............dgg...............',
'.............dllhd..............',
'............dllhhhd.............',
'............dllllhhd............',
'............dldddddd............',
'............dlhkhhkd............',
'............dllllshs............',
'...........sdllllllhs...........',
'...........gdllssssd............',
'............dsllllhs............',
'.............ddsssd.............',
'.........dddddlllhsdddd.........',
'.......dlllldddddddhlllhd.......',
'......dlllllddgddgddhlllhd......',
'......dllllddddddddddhllhsd.....',
'......dllldddgddddgdddhllsd.....',
'......dggddddddddddddddggsd.....',
'......dlldddgddddddgdddllsd.....',
'......slldddddddddddddhllsd.....',
'......slldgggggggggggdhhhsd.....',
'......dlldddddddddddddmhmsd.....',
'.......ddmddddd.dddddmdmd.......',
'.........mdddddd.hmdddd.........',
'.........mddddd...hmddd.........',
'.........mddddd...mdddd.........',
'.........dmdddd...mdddd.........',
'.........dmdddd...mdddd.........',
'........ggggggg...hggggg........',
'........ddddddd...dddddd........',
'................................',
)

# Attack: steps forward, disruptor raised to the right, beam flash at the
# right edge. Same shading, wider stance, arm outstretched.
ENF_ATTACK = rows32(
'................................',
'............hgh.................',
'............dgg.................',
'...........dllhd................',
'..........dllhhhd...............',
'..........dllllhhd..............',
'..........dldddddd..............',
'..........dlkkdkkd..............',
'..........dllllshs..............',
'.........sdllllllhs.............',
'.........gdllssssd..............',
'..........dsllllhs..............',
'...........ddsssd...............',
'.....dddddlllhsdddddddd.........',
'...dllllddddddddhllllllldmmmd.h.',
'..dlllllddgddgddhllllllldhmhggh.',
'..dllllddddddddddsssssssddmddhg.',
'..dllldddgddddgdd.......ddd..h..',
'..dggdddddddddddd...............',
'..slldddgddddddgd...............',
'..slldddddddddddd...............',
'..dlldggggggggggd...............',
'..dlldddddddddddd...............',
'...dddddddddddddd...............',
'....hmdddd...hmddd..............',
'...hmdddd.....mdddd.............',
'..hmdddd.......mdddd............',
'.mddddd.........mdddd...........',
'.mdddd...........mdddd..........',
'ggggggg.........hggggg..........',
'ddddddd.........dddddd..........',
'................................',
)

# Second enforcer for groups: salmon skin (distinct from the lilac enforcer),
# periwinkle trims, same vest language. Hand-shaded, not a flat recolor, so
# all seven palette shades stay in play.
ENF2_IDLE = rows32(
'................................',
'..............hmh...............',
'..............dgg...............',
'.............dsshg..............',
'............dsshhhg.............',
'............dsssshhg............',
'............dsdddddd............',
'............dshkhhkd............',
'............dssssdhs............',
'...........ldsssssshs...........',
'...........mdssssssd............',
'............ddsssshs............',
'.............ddgggd.............',
'.........dddddssshsdddd.........',
'.......dssssddddddddhssshd......',
'......dsssssddgddgddhssshd......',
'......dssssddddddddddhsshsd.....',
'......dsssdddgddddgdddhsssd.....',
'......dggddddddddddddddggsd.....',
'......dssdddgddddddgdddsssd.....',
'......lssdddddddddddddhsssd.....',
'......lssdgggggggggggdhhhsd.....',
'......dssdddddddddddddmhmsd.....',
'.......ddmddddd.dddddmdmd.......',
'.........mdddddd.hmdddd.........',
'.........mddddd...hmddd.........',
'.........mddddd...mdddd.........',
'.........dmdddd...mdddd.........',
'.........dmdddd...mdddd.........',
'........mmmmmmm...hmmmmm........',
'........ddddddd...dddddd........',
'................................',
)

if __name__=='__main__':
    out={
     'sprites/jorin/jorin-idle-32.png':JORIN_IDLE,
     'sprites/jorin/jorin-hurt-32.png':JORIN_HURT,
     'sprites/enemy/enforcer-idle-32.png':ENF_IDLE,
     'sprites/enemy/enforcer-attack-32.png':ENF_ATTACK,
     'sprites/enemy/enforcer2-idle-32.png':ENF2_IDLE,
    }
    ims=[]
    for k,rows in out.items():
        im=grid(rows,32,32); save(im,k); ims.append(im)
        from collections import Counter
        print(k.split('/')[-1], Counter(c for r in rows for c in r if c!='.'))
    sheet(ims,'/tmp/st_chars.png',12,5)
