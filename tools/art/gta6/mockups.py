import os
from PIL import Image, ImageDraw, ImageFont
from common import *

A=lambda rel: Image.open(os.path.join(ROOT,rel)).convert('RGBA')
FD='/usr/share/fonts/truetype/sand-box/google/'
VT=ImageFont.truetype(FD+'VT323/VT323-Regular.ttf',20)
P8=ImageFont.truetype(FD+'Press Start 2P/PressStart2P-Regular.ttf',8)
P16=ImageFont.truetype(FD+'Press Start 2P/PressStart2P-Regular.ttf',16)
W,H=360,640
C={'k':BG,'d':DIM,'m':MID,'g':INK,'h':HI,'t':TEAL,'r':RED,'o':ORANGE,'x':DKRED}
GLYPH={  # tiny inline glyphs (1x, drawn at 2x)
 'arrow':['m.....','hh....','hhh...','hhhh..','hhh...','hh....','m.....'],
 'skull':['.hhhh.','hkhhkh','hkhhkh','hhhhhh','.hkkh.','.hhhh.'],
 'check':['.....h','....hh','h..hh.','hhhh..','.hh...'],
 'star':['..h..','..h..','hhhhh','.hhh.','.h.h.'],
 'up':['..h..','.hhh.','hhhhh'],
 'siren':['.hh.','hhhh','hhhh','dddd'],
}

def money(n): return '$'+format(n,',')
TIERS=[(15,60),(90,250),(300,900),(1000,4500),(5000,14000),(15000,30000)]
def price_at(a,i,seed):
    if (a*3+i+seed)%7==5: return None
    f=((a*37+i*17+seed*11)%100)/99; lo,hi=TIERS[i]; return round(lo+(hi-lo)*f)

class S:
    def __init__(s):
        s.im=Image.new('RGBA',(W,H),BG+(255,)); s.d=ImageDraw.Draw(s.im); s.d.fontmode='1'
    def t(s,x,y,txt,col='g',f=VT,anchor='la'):
        s.d.text((x,y),txt,font=f,fill=C[col]+(255,),anchor=anchor)
    def w(s,txt,f=VT): return int(f.getlength(txt))
    def paste(s,img,x,y,n=1): s.im.alpha_composite(up(img,n) if n>1 else img,(x,y))
    def rect(s,x,y,w,h,col): s.d.rectangle([x,y,x+w-1,y+h-1],fill=C[col]+(255,))
    def hline(s,x,y,w,col,dotted=False):
        for i in range(w):
            if not dotted or i%4<2: s.im.putpixel((x+i,y),C[col]+(255,))
    def glyph(s,name,x,y,col='h',n=2):
        for j,r in enumerate(GLYPH[name]):
            for i,c in enumerate(r):
                if c!='.': s.rect(x+i*n,y+j*n,n,n,col if c=='h' else c)
    def nine(s,sheet,x,y,w,h,n=2):
        T=8*n; sh=up(sheet,n)
        def tile(sx,sy,dx,dy,dw,dh):
            src=sh.crop((sx*T,sy*T,sx*T+T,sy*T+T))
            for yy in range(dy,dy+dh,T):
                for xx in range(dx,dx+dw,T):
                    cw=min(T,dx+dw-xx); ch=min(T,dy+dh-yy)
                    s.im.alpha_composite(src.crop((0,0,cw,ch)),(xx,yy))
        tile(0,0,x,y,T,T); tile(2,0,x+w-T,y,T,T); tile(0,2,x,y+h-T,T,T); tile(2,2,x+w-T,y+h-T,T,T)
        tile(1,0,x+T,y,w-2*T,T); tile(1,2,x+T,y+h-T,w-2*T,T)
        tile(0,1,x,y+T,T,h-2*T); tile(2,1,x+w-T,y+T,T,h-2*T)
        tile(1,1,x+T,y+T,w-2*T,h-2*T)
    def panel(s,x,y,w,h,label=None):
        s.nine(PANEL,x,y,w,h)
        if label:
            lw=s.w(label,P8)+8
            s.rect(x+14,y,lw,8,'k'); s.t(x+18,y,label,'t',P8)
    def header(s,title,right='//',alert=False):
        x,y,w=8,8,344; T=16; hb=up(HEADER_ALERT if alert else HEADER,2)
        s.im.alpha_composite(hb.crop((0,0,T,T)),(x,y))
        for xx in range(x+T,x+w-T,T): s.im.alpha_composite(hb.crop((T,0,2*T,T)).crop((0,0,min(T,x+w-T-xx),T)),(xx,y))
        s.im.alpha_composite(hb.crop((2*T,0,3*T,T)),(x+w-T,y))
        s.t(x+10,y+4,title.upper(),'k',P8)
        if right: s.t(x+w-24,y+4,right,'k',P8,'ra')
    def button(s,x,y,w,label,kind='n',icon=None,h=32):
        sheet={'n':BTN,'on':BTN_ON,'p':BTN_PRESSED,'x':BTN_DIS,'danger':BTN_DANGER}[kind]
        s.nine(sheet,x,y,w,h)
        col={'n':'g','on':'k','p':'k','x':'d','danger':'r'}[kind]
        tw=s.w(label); iw=0
        if icon is not None: iw=icon.width+6
        sx=x+(w-tw-iw)//2
        if icon is not None:
            s.paste(icon,sx,y+(h-icon.height)//2); sx+=iw
        s.t(sx,y+(h-20)//2-1,label,col)
    def kv(s,x,y,w,k,v,kc='g',vc='h'):
        s.t(x,y,k,kc); s.t(x+w,y,v,vc,VT,'ra')
    def label(s,x,y,txt,col='m'):
        s.t(x,y,'// '+txt.upper()+' _','t' if col=='m' else col,P8)
    def dim(s):
        px=s.im.load()
        for y in range(H):
            for x in range(W):
                if (x+y)%2==0: px[x,y]=BG+(255,)
    def save(s,name):
        out=os.path.join(ROOT,'mockups'); os.makedirs(out,exist_ok=True)
        s.im.save(os.path.join(out,f'{name}-360x640.png'))
        up(s.im,3).save(os.path.join(out,f'{name}-1080x1920.png'))
        return s.im

PANEL=A('ui/panel-9slice-24.png'); BTN=A('ui/button-9slice-24.png'); BTN_ON=A('ui/button-primary-9slice-24.png')
BTN_PRESSED=A('ui/button-pressed-9slice-24.png'); BTN_DIS=A('ui/button-disabled-9slice-24.png'); HEADER=A('ui/header-bar-24x8.png')
BTN_DANGER=A('ui/button-danger-9slice-24.png'); HEADER_ALERT=A('ui/header-bar-alert-24x8.png')
ALERT=lambda k: A(f'icons/alerts/icon-{k}.png')
ITEMS=[('BARS','bars'),('WEED','weed'),('KET','ket'),('MOLLY','molly'),('LEAN','lean'),('COKE','coke')]
IC=lambda k: A(f'icons/items/item-{k}.png')
AREAS=['havana','downtown','starfish','port','beach']
ANAMES=['LITTLE HAVANA','DOWNTOWN','STARFISH ISLAND','VICE PORT','VICE BEACH']
import json
META=json.load(open(os.path.join(ROOT,'map/areas.json')))
MPOS={a['id']:a['marker_xy'] for a in META['areas']}

def status(s,y=28):
    s.panel(8,y,344,46,'STATUS')
    s.t(20,y+6,'DAY 07/30','h'); s.t(340,y+6,'CASH '+money(12400),'h',VT,'ra')
    s.t(20,y+23,'DEBT','g'); s.t(62,y+23,money(9750),'o')
    s.t(250,y+23,'BAG 64/150','g',VT,'ra'); s.t(340,y+23,'HP 82','g',VT,'ra')
    return y+46

def map_block(s,y,sel='beach',here='downtown',labels=True,n=2):
    m=A('map/vice-map-160x146.png' if labels else 'map/vice-map-nolabels-160x146.png')
    b=Image.new('RGBA',m.size,(0,0,0,0)); b.alpha_composite(m)
    b.alpha_composite(A(f'map/highlight/highlight-{sel}.png'))
    b.alpha_composite(A('markers/marker-home.png'),tuple(MPOS['havana']))
    b.alpha_composite(A('markers/marker-shop.png'),tuple(MPOS['starfish']))
    b.alpha_composite(A('markers/marker-you-are-here.png'),tuple(MPOS[here]))
    s.paste(b,(W-160*n)//2,y,n)
    return y+146*n

def is_high(i,p):
    lo,hi=TIERS[i]; return p is not None and p>=lo+0.8*(hi-lo)

def scr_map():
    s=S(); s.header('GTA6 // VICE CITY','D07')
    y=status(s)+2
    y=map_block(s,y)+4
    a=4  # vice beach
    s.glyph('arrow',12,y+8,'t'); s.t(28,y+4,'VICE BEACH','h')
    s.button(150,y,128,'TRAVEL · 1 DAY','on',h=30); s.button(284,y,68,'BAG',h=30)
    y+=36
    s.t(56,y,'ITEM','t',P8); s.t(250,y,'BUY','t',P8,'ra'); s.t(340,y,'SELL','t',P8,'ra')
    s.hline(10,y+10,340,'d'); y+=12
    for i,(n,k) in enumerate(ITEMS):
        p=price_at(a,i,7)
        s.paste(IC(k),14,y,2)
        hot=is_high(i,p)
        s.t(56,y+6,n,'g' if p else 'd')
        if hot: s.glyph('up',168,y+12,'o')
        s.t(250,y+6,money(p) if p else '--','o' if hot else ('g' if p else 'd'),VT,'ra')
        s.t(340,y+6,money(round(p*0.9)) if p else '--','o' if hot else ('h' if p else 'd'),VT,'ra')
        if i<5: s.hline(10,y+32,340,'d',True)
        y+=33
    return s.save('03-map')

def scr_name():
    s=S()
    wm=A('title/wordmark-smugglerwars.png'); s.paste(wm,(W-wm.width*2)//2,16,2)
    s.header('ENTER YOUR NAME',None) if False else None
    y=64; s.label(20,y,'enter your name'); 
    y+=36
    for i,c in enumerate('MIG_'):
        x=180-2*48-12+i*(48+8)
        s.nine(BTN_ON if i==3 else BTN,x,y,48,56)
        s.t(x+24,y+20,c if c!='_' else '','h',P16,'ma')
        if c=='_': s.rect(x+14,y+38,20,4,'h')
    y+=76
    keys='ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
    kw,kh,gap=52,40,6
    x0=(W-(6*kw+5*gap))//2
    for i,k in enumerate(keys):
        cx=x0+(i%6)*(kw+gap); cy=y+(i//6)*(kh+gap)
        s.button(cx,cy,kw,k,'p' if k=='9' else 'n',h=kh)
    y+=6*(kh+gap)+6
    s.button(x0,y,158,'DEL'); s.button(x0+170,y,158,'OK >','on')
    y+=46
    # sunset scene along the bottom: striped half-sun on a pink horizon, palm silhouettes (2x pixels)
    cx,hz,r=180,604,26
    for yy in range(hz-r,hz):
        for xx in range(cx-r,cx+r+1):
            if (xx-cx)**2+(yy-hz)**2<=r*r and (hz-yy) not in (3,4,8,9,14):
                pass
    for yy in range(0,r):
        for xx in range(-r,r+1):
            if xx*xx+yy*yy<=r*r:
                band=yy
                if band in (2,5,9,14): continue
                s.rect(cx+xx*2-1,hz-2*yy-2,2,2,'h' if band>12 else ('g' if band>6 else ('m' if band<=2 else 't')))
    s.rect(0,hz,W,2,'t')
    for yy in range(hz+4,H-2,6):
        for xx in range(0,W,10): s.rect(xx+(5 if (yy//6)%2 else 0),yy,4,2,'t' if abs(xx-cx)>40 else 'g')
    palm=['..mm.mmm..','.m..mm..m.','m..mddm..m','..m.dd.m..','.m..d...m.','....d.....','.....d....','.....d....','.....d....','.....d....']
    for (px0,flip) in [(10,False),(40,False),(296,True),(326,True)]:
        for j,row in enumerate(palm):
            row=row[::-1] if flip else row
            for i,c in enumerate(row):
                if c!='.': s.rect(px0+i*2,hz-20+j*2,2,2,'d')
    s.t(180,y,'LAST NAME REMEMBERED ON THIS DEVICE','t',VT,'ma')
    return s.save('01-name-entry')

def scr_world():
    s=S(); s.header('CHOOSE YOUR WORLD')
    s.t(20,32,'PLAYER: MIGL','h'); s.t(340,32,'BEST '+money(401770),'g',VT,'ra')
    tc=A('title/title-card-gta6-128x32.png'); s.paste(tc,(W-256)//2,58,2)
    y=58+64+8
    s.panel(8,y,344,124,'MIGUEL CAMINOS')
    s.paste(A('sprites/miguel/miguel-portrait-48.png'),20,y+14,2)
    bio=['LUCIA\'S COUSIN.','GREW UP ON HER STORIES,','WANTS HIS OWN NAME.','OWES TIO BETO $5,500.','30 DAYS TO MAKE IT RIGHT.']
    for i,l in enumerate(bio): s.t(126,y+12+i*20,l,'g' if i else 'h')
    y+=134
    rows=[('CLASSIC','NEW YORK',False),('STAR WARS','CORUSCANT',False),('STAR TREK','ORION',False),('GTA6','VICE CITY',True)]
    for t,sub,on in rows:
        s.nine(BTN_ON if on else BTN,8,y,344,40)
        if on: s.glyph('arrow',20,y+13,'k')
        s.t(38,y+9,t,'k' if on else 'g'); s.t(340,y+9,sub,'k' if on else 't',VT,'ra')
        y+=46
    s.button(80,y+16,200,'START >','on')
    return s.save('02-choose-world')

def scr_trade():
    base=Image.open(os.path.join(ROOT,'mockups/03-map-360x640.png')).convert('RGBA')
    s=S(); s.im.alpha_composite(base); s.dim()
    x,y,w,h=24,150,312,330
    s.panel(x,y,w,h,'BUY MOLLY')
    s.paste(IC('molly'),x+20,y+22,4)
    p=1450
    s.t(x+96,y+24,'MOLLY','h',P16); s.t(x+96,y+48,'PRICE '+money(p)+' EA','g'); s.t(x+96,y+68,'YOU HAVE 4 · SPACE 86','t')
    yy=y+104
    s.button(x+16,yy,56,'-10'); s.button(x+78,yy,40,'-')
    s.t(x+w//2,yy+8,'8','h',P16,'ma')
    s.button(x+w-118,yy,40,'+'); s.button(x+w-72,yy,56,'+10')
    yy+=48; s.hline(x+16,yy,w-32,'d')
    s.kv(x+20,yy+8,w-40,'TOTAL',money(p*8)); s.kv(x+20,yy+30,w-40,'CASH AFTER',money(12400-p*8))
    s.kv(x+20,yy+52,w-40,'BAG AFTER','72/150','g','g')
    yy+=86
    s.button(x+16,yy,80,'MAX'); s.button(x+102,yy,100,'CANCEL'); s.button(x+208,yy,88,'BUY','on')
    s.t(x+w//2,yy+40,'SELL: SAME DIALOG + SELL ALL','t',VT,'ma')
    return s.save('04-buy-sell')

def scr_travel():
    s=S(); s.header('TRAVELING','D07>08')
    s.t(180,32,'DOWNTOWN  >>  VICE BEACH','h',VT,'ma')
    y=map_block(s,56,sel='beach',here='beach',labels=False)+6
    s.t(20,y+2,'CAUSEWAY','t',P8)
    for i in range(9): s.rect(96+i*28,y,24,12,'t' if i<6 else 'd')
    y+=20
    s.kv(20,y,320,'DAY 07 > 08','+1 DAY'); s.kv(20,y+20,320,'DEBT +10%',money(10725),'o','o'); s.kv(20,y+40,320,'BANK +3%',money(3090),'g','h')
    y+=66
    s.panel(8,y,344,88,'NEWS FLASH')
    s.t(22,y+12,'SPRING BREAK HITS VICE BEACH.','g'); s.t(22,y+32,'MOLLY SELLS AT 4X!','h')
    s.t(22,y+54,'MOLLY  '+money(2100)+' > ','t'); s.t(22+s.w('MOLLY  '+money(2100)+' > '),y+54,money(8400),'o')
    y+=96
    s.button(80,y,200,'CONTINUE >','on')
    return s.save('05-travel')

def scr_encounter():
    s=S(); s.header('ENCOUNTER!','!!!',alert=True)
    dep=A('sprites/enemy/vcpd-partner-idle-32.png'); kow=A('sprites/enemy/vcpd-attack-32.png')
    # cops on the left aiming right, toward Dez on the right
    for xx in range(0,140,2): s.rect(xx,160,2,2,'d' if xx%8 else 't')   # street kerb
    s.paste(dep,6,72,2); s.paste(kow,70,38,4)
    s.glyph('siren',22,48,'r'); s.glyph('siren',36,48,'t')
    s.paste(A('sprites/miguel/miguel-hurt-32.png'),256,74,3)
    y=176
    s.paste(ALERT('danger'),12,y+2,2)
    s.t(196,y,'A VCPD CRUISER (2 COPS)','r',VT,'ma'); s.t(196,y+20,'LIGHTS YOU UP!','r',VT,'ma')
    y+=50
    s.panel(8,y,344,148,'MIGUEL')
    s.kv(22,y+14,316,'YOUR HP','34/100','g','r')
    s.rect(22,y+38,316,10,'x'); s.rect(22,y+38,107,10,'r')
    s.paste(ALERT('warning'),22,y+56); s.t(44,y+54,'LOW HEALTH: A CLINIC HEALS ~15/HP','o')
    s.paste(A('icons/gear/gear-pistol.png'),20,y+76,2)
    s.t(62,y+82,'PISTOL','g'); s.t(338,y+82,'55% HIT','h',VT,'ra')
    s.kv(22,y+114,316,'RUN CHANCE','70%')
    y+=160
    s.button(8,y,108,'RUN','on'); s.button(124,y,108,'FIGHT'); s.button(240,y,112,'PAY 15%')
    y+=44
    s.label(12,y,'log')
    for i,(l,c) in enumerate([('> THEY FIRE. YOU TAKE 8 DAMAGE.','r'),('> YOU MISS. THE OFFICER DUCKS.','t'),('> HER PARTNER CALLS IT IN...','t')]):
        s.t(12,y+14+i*20,l,c)
    return s.save('06-encounter')

def scr_shop():
    s=S(); s.header('STARFISH GEAR GARAGE','$')
    s.t(20,32,'CASH '+money(12400),'h'); s.t(340,32,'BAG 64/150','g',VT,'ra')
    y=58
    s.panel(8,y,344,190,'CARRY')
    packs=[('pockets','FANNY PACK',100,'OWNED'),('backpack','BACKPACK',150,'OWNED'),('duffel','GYM DUFFEL',220,money(6000)),('cooler','ROLLING COOLER',300,money(15000))]
    for i,(k,n,cap,pr) in enumerate(packs):
        yy=y+14+i*42
        if i==2: s.nine(BTN_ON,14,yy-2,332,40)
        s.paste(A(f'icons/packs/pack-{k}.png'),22,yy,2)
        on=i==2
        s.t(64,yy+6,n,'k' if on else ('t' if pr=='OWNED' else 'g')); s.t(250,yy+6,str(cap),'k' if on else 't',VT,'ra')
        s.t(338,yy+6,pr,'k' if on else ('t' if pr=='OWNED' else 'h'),VT,'ra')
    y+=200
    s.panel(8,y,344,226,'GEAR')
    gear=[('ebike','E-BIKE','RUN +30% ENC -10%','OWNED'),('smokebomb','SMOKE BOMB','SURE ESCAPE · CARRY 3',money(300)),('pistol','PISTOL','FIGHT 55% HIT',money(2500)),('mgun','MACHINE GUN','FIGHT 80% 2 SHOTS',money(9000))]
    for i,(k,n,fx,pr) in enumerate(gear):
        yy=y+14+i*52
        s.paste(A(f'icons/gear/gear-{k}.png'),22,yy+4,2)
        s.t(64,yy,n,'t' if pr=='OWNED' else 'g'); s.t(64,yy+20,fx,'t')
        s.t(338,yy+8,pr,'t' if pr=='OWNED' else 'h',VT,'ra')
        if i<3: s.hline(18,yy+46,324,'d',True)
    y+=236
    s.button(8,y,168,'BUY DUFFEL','on'); s.button(184,y,168,'BACK')
    return s.save('07-gear-shop')

def scr_bank():
    s=S(); s.header('BANK & LOAN','HOME')
    s.t(20,32,'LITTLE HAVANA','h'); s.t(340,32,'CASH '+money(12400),'h',VT,'ra')
    y=60
    s.panel(8,y,344,214,'TIO BETO · LOAN SHARK')
    s.kv(22,y+14,316,'YOU OWE',money(9750),'g','o'); s.kv(22,y+34,316,'INTEREST','10% / DAY','g','o'); s.kv(22,y+54,316,'LIMIT',money(20000),'g','t')
    s.t(22,y+78,'"FAMILY PAYS FAMILY, MIJO."','t')
    s.paste(ALERT('warning'),22,y+104); s.t(44,y+100,'OVER $20,000 AFTER DAY 10:','o'); s.t(44,y+118,'BETO SENDS COLLECTORS.','o')
    s.button(22,y+144,100,'REPAY','on'); s.button(128,y+144,110,'REPAY ALL'); s.button(244,y+144,94,'BORROW')
    s.t(22,y+184,'AMOUNT','g'); s.t(338,y+184,money(5000),'h',VT,'ra')
    y+=226
    s.panel(8,y,344,150,'LEONIDA SAVINGS')
    s.kv(22,y+14,316,'BALANCE',money(3000)); s.kv(22,y+34,316,'INTEREST','3% / DAY','g','g')
    s.button(22,y+62,150,'DEPOSIT','on'); s.button(188,y+62,150,'WITHDRAW')
    s.t(22,y+108,'AMOUNT','g'); s.t(338,y+108,money(2000),'h',VT,'ra')
    y+=160
    s.t(180,y,'BANKED MONEY CAN\'T BE MUGGED','t',VT,'ma')
    s.button(80,y+28,200,'BACK TO MAP')
    return s.save('08-bank-loan')

def scr_board():
    s=S(); s.header('GLOBAL HIGH SCORES','TOP')
    s.t(180,34,'ALL WORLDS · ONE BOARD','g',VT,'ma')
    y=64
    s.t(20,y,'#','t',P8); s.t(56,y,'NAME','t',P8); s.t(130,y,'WORLD','t',P8); s.t(340,y,'SCORE','t',P8,'ra')
    s.hline(12,y+12,336,'t'); y+=18
    rows=[('VLAD','VICE',2410550,0),('NEO1','NYC',1284000,0),('DEZ9','NYC',912300,0),('K4DE','CORU',655010,0),('MIGL','VICE',401770,0),
          ('JRN7','ORION',288120,0),('ROSA','NYC',190400,0),('IKE2','NYC',96350,1),('ZZ80','ORION',88400,0),('SUGR','CORU',41200,0)]
    for i,(n,wld,sc,died) in enumerate(rows):
        me=i==4
        if me: s.nine(BTN_ON,8,y-2,344,30)
        col='k' if me else ('h' if i<3 else 'g')
        s.t(20,y+3,str(i+1),col); s.t(56,y+3,n,col); s.t(130,y+3,wld,'k' if me else 't')
        if died: s.glyph('skull',214,y+7,'k' if me else 'r')
        s.t(340,y+3,format(sc,','),col,VT,'ra')
        y+=32
    y+=6
    s.glyph('skull',20,y+5,'r'); s.t(38,y,'= DIED   TIES: EARLIER RUN WINS','t')
    s.button(8,y+34,168,'PLAY AGAIN','on'); s.button(184,y+34,168,'SETTINGS')
    return s.save('09-leaderboard')

def scr_over():
    s=S(); s.header('DAY 30 · GAME OVER','END')
    s.paste(A('sprites/miguel/miguel-portrait-48.png'),(W-144)//2,32,3)
    y=32+144+6
    s.t(180,y,'MIGL','h',P16,'ma'); s.t(180,y+20,'MIGUEL CAMINOS MADE A NAME','g',VT,'ma')
    y+=48
    s.panel(8,y,344,214,'FINAL TALLY')
    rows=[('CASH',money(310000),'g','h'),('STOCK AUTO-SOLD',money(21770),'g','h'),('BANK',money(70000),'g','h'),('DEBT TO TIO BETO',money(0),'g','h')]
    for i,(k,v,kc,vc) in enumerate(rows): s.kv(22,y+14+i*22,316,k,v,kc,vc)
    s.hline(22,y+104,316,'g')
    s.kv(22,y+112,316,'NET WORTH',money(401770),'h','h')
    s.t(22,y+140,'LOST ALONG THE WAY','t',P8)
    s.kv(22,y+152,316,'MUGGINGS','-'+money(4200),'r','r'); s.kv(22,y+172,316,'PAY-OFFS TO VCPD','-'+money(12600),'r','r')
    y+=226
    s.glyph('star',56,y+5,'h'); s.t(180,y,'NEW HIGH SCORE · RANK #5','h',VT,'ma'); s.glyph('star',294,y+5,'h')
    s.button(8,y+28,168,'LEADERBOARD','on'); s.button(184,y+28,168,'NEW GAME')
    return s.save('10-game-over')

def scr_settings():
    s=S(); s.header('SETTINGS / ABOUT','v0.1')
    y=32
    s.kv(20,y,320,'VERSION','v0.1.0 · a1b2c3d','g','t')
    y+=24
    rows=[('music-on','MUSIC','ON','on'),('sfx-on','SFX','ON','on'),(None,'DEFAULT WORLD','GTA6','n'),(None,'LOGIN','OFF','n'),(None,'LEADERBOARD','RESET...','danger')]
    for icon,lab,val,kind in rows:
        if icon: s.paste(A(f'icons/settings/icon-{icon}.png'),16,y+2,2)
        s.t(56,y+6,lab,'r' if kind=='danger' else 'g'); s.button(228,y,112,val,kind,h=32)
        y+=36
    s.t(56,y-2,'WIPES ALL SCORES. CAN\'T BE UNDONE.','t')
    y+=22
    s.panel(8,y,344,150,'DONATE')
    for i,l in enumerate(['LIKE THE GAME? IT\'S FREE FOR ALL;','DONATING UNLOCKS NOTHING BUT MY','OVERWHELMING APPRECIATION.']):
        s.t(20,y+12+i*18,l,'g' if i<2 else 'h')
    s.button(20,y+70,320,'BUY ME A COFFEE',icon=up(A('icons/settings/icon-coffee.png'),2),h=36)
    s.button(20,y+108,320,'BUY ME LUNCH',icon=up(A('icons/settings/icon-burger.png'),2),h=36)
    y+=160
    s.panel(8,y,344,134,'LICENSES')
    lic=[('CODE','MIT (C) 2026 FUTURISTICVLAD'),('ART/MAPS','CC BY 4.0 FUTURISTICVLAD'),('FONTS','PRESS START 2P, VT323: OFL'),('MUSIC/SFX','ORIGINAL · JSFXR CC0')]
    for i,(k,v) in enumerate(lic):
        s.t(20,y+12+i*19,k,'t'); s.t(340,y+12+i*19,v,'g',VT,'ra')
    s.t(20,y+90,'NOT AFFILIATED WITH DOPE WARS OR ANY','t'); s.t(20,y+107,'FRANCHISE. FICTIONAL, MATURE THEMES.','t')
    s.t(180,y+142,'GAME & ART BY FUTURISTICVLAD','h',VT,'ma')
    return s.save('11-settings-about')

ALL=[scr_name,scr_world,scr_map,scr_trade,scr_travel,scr_encounter,scr_shop,scr_bank,scr_board,scr_over,scr_settings]
if __name__=='__main__':
    for f in ALL: f(); print(f.__name__)
