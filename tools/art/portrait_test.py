from PIL import Image, ImageFilter
from common import *
src = Image.open('concepts/dez-portrait-concept.jpg').convert('RGB')
import sys
for i,(box,th) in enumerate([((130,60,990,920),(40,85,150,205)),((160,90,960,890),(35,80,140,200)),((130,60,990,920),(30,70,130,190))]):
    c = src.crop(box)
    s = c.resize((48,48), Image.BOX)
    # use green channel as luminance
    out = Image.new('RGBA',(48,48))
    for y in range(48):
        for x in range(48):
            r,g,b = s.getpixel((x,y))
            l = g
            col = BG if l<th[0] else DIM if l<th[1] else MID if l<th[2] else INK if l<th[3] else HI
            out.putpixel((x,y), col+(255,))
    out.save(f'/tmp/port{i}.png'); preview(out, f'/tmp/port{i}_8x.png', 8)
print('done')
