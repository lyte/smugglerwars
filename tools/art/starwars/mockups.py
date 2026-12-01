import os
from PIL import Image, ImageDraw, ImageFont
from common import *

A=lambda rel: Image.open(os.path.join(ROOT,rel)).convert('RGBA')
FD='/usr/share/fonts/truetype/sand-box/google/'
VT=ImageFont.truetype(FD+'VT323/VT323-Regular.ttf',20)
P8=ImageFont.truetype(FD+'Press Start 2P/PressStart2P-Regular.ttf',8)
P16=ImageFont.truetype(FD+'Press Start 2P/PressStart2P-Regular.ttf',16)
W,H=360,640
C={'k':BG,'d':DIM,'m':MID,'g':INK,'h':HI,'r':RED,'o':ORANGE,'x':DKRED}
GLYPH={  # tiny inline glyphs (1x, drawn at 2x)
 'arrow':['m.....','hh....','hhh...','hhhh..','hhh...','hh....','m.....'],
 'skull':['.hhhh.','hkhhkh','hkhhkh','hhhhhh','.hkkh.','.hhhh.'],
 'check':['.....h','....hh','h..hh.','hhhh..','.hh...'],
 'star':['..h..','..h..','hhhhh','.hhh.','.h.h.'],
 'up':['..h..','.hhh.','hhhhh'],   # high-price marker (Trek has no down arrow)
}

def money(n): return '₡'+format(n,',')   # credits (VT323 has the glyph)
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
            s.rect(x+14,y,lw,8,'k'); s.t(x+18,y,label,'g',P8)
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
        s.t(x,y,'// '+txt.upper()+' _','m' if col=='m' else col,P8)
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
ITEMS=[('STIMS','stimshots'),('BACTA','bacta'),('DEATHSTK','deathsticks'),('RYLL','ryll'),('MEDCHIP','medchips'),('GLITTER','glitterstim')]
IC=lambda k: A(f'icons/items/item-{k}.png')
AREAS=['spires','senate','uscru','works','southern','l1313']
ANAMES=['UPPER SPIRES','SENATE DISTRICT','USCRU ENTERTAINMENT','THE WORKS','SOUTHERN UNDERGROUND','LEVEL 1313']
import json
META=json.load(open(os.path.join(ROOT,'map/areas.json')))
MPOS={a['id']:a['marker_xy'] for a in META['areas']}

def status(s,y=28):
    s.panel(8,y,344,46,'STATUS')
    s.t(20,y+6,'DAY 07/30','h'); s.t(340,y+6,'CASH '+money(12400),'h',VT,'ra')
    s.t(20,y+23,'DEBT','g'); s.t(62,y+23,money(9750),'o')
    s.t(250,y+23,'BAG 64/150','g',VT,'ra'); s.t(340,y+23,'HP 82','g',VT,'ra')
    return y+46

def map_block(s,y,sel='spires',here='southern',labels=True,n=2):
    m=A('map/coruscant-map-160x146.png' if labels else 'map/coruscant-map-nolabels-160x146.png')
    b=Image.new('RGBA',m.size,(0,0,0,0)); b.alpha_composite(m)
    b.alpha_composite(A(f'map/highlight/highlight-{sel}.png'))
    b.alpha_composite(A('markers/marker-home.png'),tuple(MPOS['southern']))
    b.alpha_composite(A('markers/marker-shop.png'),tuple(MPOS['works']))
    b.alpha_composite(A('markers/marker-you-are-here.png'),tuple(MPOS[here]))
    s.paste(b,(W-160*n)//2,y,n)
    return y+146*n

def is_high(i,p):
    lo,hi=TIERS[i]; return p is not None and p>=lo+0.8*(hi-lo)

def scr_map():
    s=S(); s.header('STAR WARS // CORUSCANT','D07')
    y=status(s)+2
    y=map_block(s,y)+4
    a=0  # upper spires
    s.glyph('arrow',12,y+8,'h'); s.t(28,y+4,'UPPER SPIRES','h')
    s.button(150,y,128,'TRAVEL · 1 DAY','on',h=30); s.button(284,y,68,'BAG',h=30)
    y+=36
    s.t(56,y,'ITEM','m',P8); s.t(250,y,'BUY','m',P8,'ra'); s.t(340,y,'SELL','m',P8,'ra')
    s.hline(10,y+10,340,'d'); y+=12
    for i,(n,k) in enumerate(ITEMS):
        p=price_at(a,i,7)
        s.paste(IC(k),14,y,2)
        hot=is_high(i,p)
        s.t(56,y+6,n,'g' if p else 'd')
        if hot: s.glyph('up',150,y+12,'o')
        s.t(250,y+6,money(p) if p else '--','o' if hot else ('g' if p else 'd'),VT,'ra')
        s.t(340,y+6,money(round(p*0.9)) if p else '--','o' if hot else ('h' if p else 'd'),VT,'ra')
        if i<5: s.hline(10,y+32,340,'d',True)
        y+=33
    return s.save('03-map')

def scr_name():
    s=S()
    wm=A('title/wordmark-smugglerwars.png'); s.paste(wm,(W-wm.width*2)//2,16,2)
    s.header('ENTER YOUR NAME',None) if False else None
    y=64; s.label(20,y,'enter your name')
    y+=36
    for i,c in enumerate('K4D_'):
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
        s.button(cx,cy,kw,k,'p' if k=='E' else 'n',h=kh)
    y+=6*(kh+gap)+6
    s.button(x0,y,158,'DEL'); s.button(x0+170,y,158,'OK >','on')
    y+=46
    s.t(180,y,'LAST NAME REMEMBERED ON THIS DEVICE','m',VT,'ma')
    return s.save('01-name-entry')

def scr_world():
    s=S(); s.header('CHOOSE YOUR WORLD')
    s.t(20,32,'PLAYER: K4DE','h'); s.t(340,32,'BEST '+money(655010),'g',VT,'ra')
    tc=A('title/title-card-starwars-128x32.png'); s.paste(tc,(W-256)//2,58,2)
    y=58+64+8
    s.panel(8,y,344,124,'KADE VOSS · EX-TK-4417')
    s.paste(A('sprites/kade/kade-portrait-48.png'),20,y+14,2)
    bio=['WALKED OUT ON HIS SQUAD.','ARMOR IN A COMPACTOR;','THE RECORD ISN\'T.','OWES GORRAN \u20a15,500.','30 DAYS IN THE UNDERCITY.']
    for i,l in enumerate(bio): s.t(126,y+12+i*20,l,'g' if i else 'h')
    y+=134
    rows=[('CLASSIC','NEW YORK',False),('STAR WARS','CORUSCANT',True),('STAR TREK','ORION',False),('GTA6','VICE CITY',False)]
    for t,sub,on in rows:
        s.nine(BTN_ON if on else BTN,8,y,344,40)
        if on: s.glyph('arrow',20,y+13,'k')
        s.t(38,y+9,t,'k' if on else 'g'); s.t(340,y+9,sub,'k' if on else 'm',VT,'ra')
        y+=46
    s.button(80,y+16,200,'START >','on')
    return s.save('02-choose-world')

def scr_trade():
    base=Image.open(os.path.join(ROOT,'mockups/03-map-360x640.png')).convert('RGBA')
    s=S(); s.im.alpha_composite(base); s.dim()
    x,y,w,h=24,150,312,330
    s.panel(x,y,w,h,'BUY DEATH STICKS')
    s.paste(IC('deathsticks'),x+20,y+22,4)
    p=price_at(0,2,3) or 500
    s.t(x+96,y+24,'DEATHSTK','h',P16); s.t(x+96,y+48,'PRICE '+money(p)+' EA','g'); s.t(x+96,y+68,'YOU HAVE 4 · SPACE 86','m')
    yy=y+104
    s.button(x+16,yy,56,'-10'); s.button(x+78,yy,40,'-')
    s.t(x+w//2,yy+8,'12','h',P16,'ma')
    s.button(x+w-118,yy,40,'+'); s.button(x+w-72,yy,56,'+10')
    yy+=48; s.hline(x+16,yy,w-32,'d')
    s.kv(x+20,yy+8,w-40,'TOTAL',money(p*12)); s.kv(x+20,yy+30,w-40,'CASH AFTER',money(12400-p*12))
    s.kv(x+20,yy+52,w-40,'BAG AFTER','76/150','g','g')
    yy+=86
    s.button(x+16,yy,80,'MAX'); s.button(x+102,yy,100,'CANCEL'); s.button(x+208,yy,88,'BUY','on')
    s.t(x+w//2,yy+40,'SELL: SAME DIALOG + SELL ALL','m',VT,'ma')
    return s.save('04-buy-sell')

def scr_travel():
    s=S(); s.header('TRAVELING','D07>08')
    s.t(180,32,'SOUTHERN UNDERGRND >> UPPER SPIRES','h',VT,'ma')
    y=map_block(s,56,sel='spires',here='spires',labels=False)+6
    s.t(20,y+2,'SPEEDER','m',P8)
    for i in range(10): s.rect(84+i*26,y,22,12,'g' if i<7 else 'd')
    y+=20
    s.kv(20,y,320,'DAY 07 > 08','+1 DAY'); s.kv(20,y+20,320,'DEBT +10%',money(10725),'o','o'); s.kv(20,y+40,320,'CREDIT UNION +3%',money(3090),'g','h')
    y+=66
    s.panel(8,y,344,88,'HOLONEWS')
    s.t(22,y+12,'IMPERIAL SWEEP OF THE WORKS.','g'); s.t(22,y+32,'DEATH STICKS FLOOD THE MARKET!','h')
    s.t(22,y+54,'DEATH STICKS  '+money(780)+' > '+money(240),'m')
    y+=96
    s.button(80,y,200,'CONTINUE >','on')
    return s.save('05-travel')

def scr_encounter():
    s=S(); s.header('ENCOUNTER!','!!!',alert=True)
    sq=A('sprites/enemy/trooper-squad-idle-32.png'); atk=A('sprites/enemy/trooper-attack-32.png')
    # patrol on the left aiming right, toward Kade on the right
    s.paste(sq,6,40,2); s.paste(sq,6,106,2); s.paste(atk,70,38,4)
    s.paste(A('sprites/kade/kade-hurt-32.png'),256,74,3)
    y=176
    s.paste(ALERT('danger'),12,y+2,2)
    s.t(196,y,'A STORMTROOPER PATROL (3)','r',VT,'ma'); s.t(196,y+20,'HAS SPOTTED YOU!','r',VT,'ma')
    y+=50
    s.panel(8,y,344,148,'KADE')
    s.kv(22,y+14,316,'YOUR HP','34/100','g','r')
    s.rect(22,y+38,316,10,'x'); s.rect(22,y+38,107,10,'r')
    s.paste(ALERT('warning'),22,y+56); s.t(44,y+54,'LOW HEALTH: MED-DROID HEALS ~15/HP','o')
    s.paste(A('icons/gear/gear-blaster.png'),20,y+76,2)
    s.t(62,y+82,'LASER GUN','g'); s.t(338,y+82,'65% HIT','h',VT,'ra')
    s.kv(22,y+114,316,'RUN CHANCE','70%')
    y+=160
    s.button(8,y,108,'RUN','on'); s.button(124,y,108,'FIGHT'); s.button(240,y,112,'PAY 15%')
    y+=44
    s.label(12,y,'log')
    for i,(l,c) in enumerate([('> BLASTER BOLT. YOU TAKE 8 DAMAGE.','r'),('> YOUR SHOT SCORCHES A HELMET.','m'),('> TWO MORE TROOPERS CLOSE IN...','m')]):
        s.t(12,y+14+i*20,l,c)
    return s.save('06-encounter')

def level_bar(s,x,y,n,of=4,seg=14,col='g'):
    for i in range(of):
        s.rect(x+i*(seg+3),y,seg,6,col if i<n else 'd')
        for k in range(0,seg,3):   # ref 08 hatching on empty segments
            if i>=n: s.rect(x+i*(seg+3)+k,y+1,1,4,'m')
def diamond(s,cx,cy,r,col='m',fill='k'):
    for dy in range(-r,r+1):
        w=r-abs(dy)
        for dx in range(-w,w+1):
            s.im.putpixel((cx+dx,cy+dy),C[col if abs(dx)==w else fill]+(255,))
def scr_shop():
    s=S(); s.header('THE WORKS · MOD SHOP','SHOP')
    # blueprint grid background (ref 08)
    for y in range(26,H,16):
        s.hline(0,y,W,'d',True)
    for x in range(0,W,16):
        for y in range(26,H,2): s.im.putpixel((x,y),C['d']+(255,))
    s.t(20,30,'CASH '+money(12400),'h'); s.t(340,30,'BAG 64/150','g',VT,'ra')
    y=56
    s.label(12,y,'carry')
    packs=[('belt-pouch','BELT POUCH',100,'OWNED',1),('cargo-pack','CARGO PACK',150,'OWNED',2),('satchel','SMUGGLER SATCHEL',220,money(6000),3),('repulsor-crate','REPULSOR CRATE',300,money(15000),4)]
    y+=14
    for i,(k,n,cap,pr,lv) in enumerate(packs):
        sel=i==2
        diamond(s,30,y+22,22,'h' if sel else 'm')
        s.paste(A(f'icons/packs/pack-{k}.png'),14,y+6,2)
        s.t(60,y+2,n,'h' if sel else ('m' if pr=='OWNED' else 'g'))
        level_bar(s,60,y+26,lv if pr=='OWNED' else lv-1,4,14,'g' if pr=='OWNED' else 'm')
        s.t(136,y+19,str(cap),'m')
        s.t(338,y+12,pr,'m' if pr=='OWNED' else 'h',VT,'ra')
        y+=46
    y+=4
    s.label(12,y,'gear')
    y+=14
    gear=[('boots','ANTI-GRAV BOOTS','RUN +15%','OWNED',4),('speeder','HOVER SPEEDER BIKE','RUN +30% ENC -15%',money(2000),0),
          ('droid','BATTLE DROID GUARD','TAKES 1/2 HITS +40% SHOT',money(4000),0),('blaster','LASER GUN','FIGHT 65% HIT',money(3500),0)]
    for i,(k,n,fx,pr,lv) in enumerate(gear):
        diamond(s,30,y+20,20,'m')
        s.paste(A(f'icons/gear/gear-{k}.png'),14,y+4,2)
        s.t(60,y,n,'m' if pr=='OWNED' else 'g'); s.t(60,y+18,fx,'m')
        s.t(338,y+8,pr,'m' if pr=='OWNED' else 'h',VT,'ra')
        y+=44
    s.button(8,H-40,168,'BUY SATCHEL','on'); s.button(184,H-40,168,'BACK')
    return s.save('07-gear-shop')

def scr_bank():
    s=S(); s.header('LENDER & CREDIT UNION','HOME')
    s.t(20,32,'SOUTHERN UNDERGROUND','h'); s.t(340,32,money(12400),'h',VT,'ra')
    y=60
    s.panel(8,y,344,214,'OLD GORRAN · LENDER')
    s.kv(22,y+14,316,'YOU OWE',money(9750),'g','o'); s.kv(22,y+34,316,'INTEREST','10% / DAY','g','o'); s.kv(22,y+54,316,'LIMIT',money(20000),'g','m')
    s.t(22,y+78,'"CREDITS, KADE. OR YOUR KNEECAPS."','m')
    s.paste(ALERT('warning'),22,y+104); s.t(44,y+100,'OVER \u20a120,000 AFTER DAY 10:','o'); s.t(44,y+118,'GORRAN SENDS HIS ENFORCERS.','o')
    s.button(22,y+144,100,'REPAY','on'); s.button(128,y+144,110,'REPAY ALL'); s.button(244,y+144,94,'BORROW')
    s.t(22,y+184,'AMOUNT','g'); s.t(338,y+184,money(5000),'h',VT,'ra')
    y+=226
    s.panel(8,y,344,150,'UNDERCITY CREDIT UNION')
    s.kv(22,y+14,316,'BALANCE',money(3000)); s.kv(22,y+34,316,'INTEREST','3% / DAY','g','g')
    s.button(22,y+62,150,'DEPOSIT','on'); s.button(188,y+62,150,'WITHDRAW')
    s.t(22,y+108,'AMOUNT','g'); s.t(338,y+108,money(2000),'h',VT,'ra')
    y+=160
    s.t(180,y,'BANKED CREDITS CAN\'T BE PICKPOCKETED','m',VT,'ma')
    s.button(80,y+28,200,'BACK TO MAP')
    return s.save('08-bank-loan')

def scr_board():
    s=S(); s.header('GLOBAL HIGH SCORES','TOP')
    s.t(180,34,'ALL WORLDS · ONE BOARD','g',VT,'ma')
    y=64
    s.t(20,y,'#','m',P8); s.t(56,y,'NAME','m',P8); s.t(130,y,'WORLD','m',P8); s.t(340,y,'SCORE','m',P8,'ra')
    s.hline(12,y+12,336,'m'); y+=18
    rows=[('VLAD','VICE',2410550,0),('NEO1','NYC',1284000,0),('DEZ9','NYC',912300,0),('K4DE','CORU',655010,0),('MIGL','VICE',401770,1),
          ('JRN7','ORION',288120,0),('ROSA','NYC',190400,0),('IKE2','NYC',96350,1),('ZZ80','ORION',88400,0),('SUGR','CORU',41200,0)]
    for i,(n,wld,sc,died) in enumerate(rows):
        me=i==3
        if me: s.nine(BTN_ON,8,y-2,344,30)
        col='k' if me else ('h' if i<3 else 'g')
        s.t(20,y+3,str(i+1),col); s.t(56,y+3,n,col); s.t(130,y+3,wld,'k' if me else 'm')
        if died: s.glyph('skull',214,y+7,'k' if me else 'r')
        s.t(340,y+3,format(sc,','),col,VT,'ra')
        y+=32
    y+=6
    s.glyph('skull',20,y+5,'r'); s.t(38,y,'= DIED   TIES: EARLIER RUN WINS','m')
    s.button(8,y+34,168,'PLAY AGAIN','on'); s.button(184,y+34,168,'SETTINGS')
    return s.save('09-leaderboard')

def scr_over():
    s=S(); s.header('DAY 30 · GAME OVER','END')
    s.paste(A('sprites/kade/kade-portrait-48.png'),(W-144)//2,32,3)
    y=32+144+6
    s.t(180,y,'K4DE','h',P16,'ma'); s.t(180,y+20,'KADE VOSS MADE IT OUT','g',VT,'ma')
    y+=48
    s.panel(8,y,344,214,'FINAL TALLY')
    rows=[('CASH',money(1053400),'g','h'),('STOCK AUTO-SOLD',money(48600),'g','h'),('BANK',money(182000),'g','h'),('DEBT TO GORRAN',money(0),'g','h')]
    for i,(k,v,kc,vc) in enumerate(rows): s.kv(22,y+14+i*22,316,k,v,kc,vc)
    s.hline(22,y+104,316,'g')
    s.kv(22,y+112,316,'NET WORTH',money(1284000),'h','h')
    s.t(22,y+140,'LOST ALONG THE WAY','m',P8)
    s.kv(22,y+152,316,'PICKPOCKET DROIDS','-'+money(4200),'r','r'); s.kv(22,y+172,316,'BRIBES TO PATROLS','-'+money(12600),'r','r')
    y+=226
    s.glyph('star',56,y+5,'h'); s.t(180,y,'NEW HIGH SCORE · RANK #2','h',VT,'ma'); s.glyph('star',294,y+5,'h')
    s.button(8,y+28,168,'LEADERBOARD','on'); s.button(184,y+28,168,'NEW GAME')
    return s.save('10-game-over')

def scr_settings():
    s=S(); s.header('SETTINGS / ABOUT','v0.1')
    y=32
    s.kv(20,y,320,'VERSION','v0.1.0 · a1b2c3d','g','m')
    y+=24
    rows=[('music-on','MUSIC','ON','on'),('sfx-on','SFX','ON','on'),(None,'DEFAULT WORLD','STAR WARS','n'),(None,'LOGIN','OFF','n'),(None,'LEADERBOARD','RESET...','danger')]
    for icon,lab,val,kind in rows:
        if icon: s.paste(A(f'icons/settings/icon-{icon}.png'),16,y+2,2)
        s.t(56,y+6,lab,'r' if kind=='danger' else 'g'); s.button(228,y,112,val,kind,h=32)
        y+=36
    s.t(56,y-2,'WIPES ALL SCORES. CAN\'T BE UNDONE.','m')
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
        s.t(20,y+12+i*19,k,'m'); s.t(340,y+12+i*19,v,'g',VT,'ra')
    s.t(20,y+90,'NOT AFFILIATED WITH LUCASFILM/DISNEY','m'); s.t(20,y+107,'OR DOPE WARS. FICTIONAL, MATURE THEMES.','m')
    s.t(180,y+142,'GAME & ART BY FUTURISTICVLAD','h',VT,'ma')
    return s.save('11-settings-about')

ALL=[scr_name,scr_world,scr_map,scr_trade,scr_travel,scr_encounter,scr_shop,scr_bank,scr_board,scr_over,scr_settings]
if __name__=='__main__':
    for f in ALL: f(); print(f.__name__)
