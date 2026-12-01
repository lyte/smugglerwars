# Dez hurt pose: doubled over, clutching his gut, knees buckling (distinct from idle)
from PIL import Image, ImageDraw
from common import *
def make():
    im=Image.new('RGBA',(32,32),(0,0,0,0)); d=ImageDraw.Draw(im)
    C=lambda c: PAL[c]+(255,)
    # legs (jeans) - knees bent, buckling
    d.line([(19,21),(16,25),(16,29)],fill=C('d'),width=3)
    d.line([(23,21),(23,25),(25,29)],fill=C('d'),width=3)
    d.line([(18,22),(15,25),(15,28)],fill=C('m'),width=1)
    d.line([(22,22),(22,25)],fill=C('m'),width=1)
    # shoes
    d.rectangle([12,29,17,29],fill=C('h')); d.rectangle([12,30,17,30],fill=C('d'))
    d.rectangle([23,29,28,29],fill=C('h')); d.rectangle([23,30,28,30],fill=C('d'))
    # hips
    d.polygon([(17,18),(25,17),(26,21),(18,22)],fill=C('d'))
    # torso (hoodie) hunched, back up, lit from top-left
    d.polygon([(11,12),(16,8),(23,8),(27,12),(26,18),(18,20),(14,17)],fill=C('m'))
    d.line([(12,11),(16,8),(23,8),(26,11)],fill=C('g'),width=1)
    d.line([(13,12),(16,9),(21,9)],fill=C('h'),width=1)
    d.line([(13,13),(17,10),(20,10)],fill=C('g'),width=1)
    d.line([(26,12),(26,18)],fill=C('d'),width=2)
    d.line([(25,14),(25,18)],fill=C('d'),width=1)
    # hood bunched at neck
    d.ellipse([10,10,15,14],fill=C('g'),outline=C('m'))
    d.point([(11,11),(12,11)],fill=C('h'))
    # head hanging forward-down
    d.ellipse([3,11,12,20],fill=C('d'))
    d.ellipse([3,13,10,20],fill=C('h'))
    d.line([(5,12),(10,11)],fill=C('m')); d.point([(11,14),(11,15)],fill=C('m'))
    d.point([(4,14),(4,15)],fill=C('g'))   # cheek mid on the shadow edge
    # face: brow knotted, eye squeezed shut, teeth-gritted grimace
    d.line([(4,15),(6,16)],fill=C('k')); d.line([(5,17),(7,17)],fill=C('k'))
    d.line([(4,19),(7,19)],fill=C('k')); d.point([(5,19)],fill=C('h'))
    d.point([(9,15),(9,16),(10,16)],fill=C('g')); d.point([(3,17)],fill=C('g'))
    # arm clutching stomach
    d.line([(15,12),(14,16),(17,18)],fill=C('m'),width=3)
    d.line([(14,12),(13,16)],fill=C('g'),width=1)
    d.rectangle([16,17,18,19],fill=C('h'))
    # other arm dangling
    d.line([(24,12),(25,17),(27,20)],fill=C('m'),width=2)
    d.point([(27,21),(28,21),(28,20)],fill=C('h'))
    # impact burst at gut + sweat
    for (x,y,c) in [(3,10,'g'),(2,12,'m'),(4,8,'h'),(13,5,'h'),(13,6,'g'),(10,6,'g'),(16,4,'g')]:
        d.point((x,y),fill=C(c))
    return im
if __name__=='__main__':
    im=make(); save(im,'sprites/dez/dez-hurt-32.png')
    idle=Image.open(ROOT+'/sprites/dez/dez-idle-32.png')
    sheet=Image.new('RGB',(8*64+24,8*32+16),(40,40,40))
    for i,x in enumerate([idle,im]):
        b=Image.new('RGBA',(32,32),(0,0,0,255)); b.alpha_composite(x); sheet.paste(up(b,8),(8+i*(256+8),8))
    import sys; sheet.save('/tmp/hurt_'+(sys.argv[1] if len(sys.argv)>1 else 'a')+'.png')
