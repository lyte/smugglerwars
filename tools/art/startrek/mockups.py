"""Star Trek / Orion world: 11 phone mockups (360x640 @1x, 1080x1920 @3x), LCARS-style framing:
orange elbow + header bar, segmented side rail, rounded panels, pill buttons, black background."""
import os, json
from PIL import Image, ImageDraw, ImageFont
from common import *
import font3x5

A=lambda rel: Image.open(os.path.join(ROOT,rel)).convert('RGBA')
FD='/usr/share/fonts/truetype/sand-box/google/'
VT=ImageFont.truetype(FD+'VT323/VT323-Regular.ttf',20)
P8=ImageFont.truetype(FD+'Press Start 2P/PressStart2P-Regular.ttf',8)
P16=ImageFont.truetype(FD+'Press Start 2P/PressStart2P-Regular.ttf',16)
W,H=360,640
CX,CW=28,324          # content column (right of the LCARS rail)
CR=CX+CW              # 352
MIDX=CX+CW//2         # 190
C={k:PAL[k] for k in PAL}
GLYPH={
 'arrow':['m.....','hh....','hhh...','hhhh..','hhh...','hh....','m.....'],
 'skull':['.hhhh.','hkhhkh','hkhhkh','hhhhhh','.hkkh.','.hhhh.'],
 'star':['..h..','..h..','hhhhh','.hhh.','.h.h.'],
 'up':['..h..','.hhh.','hhhhh'],
 'gem':['..h..','.hhh.','hhhhh','.hhh.','..h..'],   # latinum strip symbol (shown as a diamond)
}
CUR='\u25c6'   # currency mark in strings; drawn as the 'gem' glyph
def money(n): return CUR+format(n,',')
TIERS=[(15,60),(90,250),(300,900),(1000,4500),(5000,14000),(15000,30000)]
def price_at(a,i,seed):
    if (a*3+i+seed)%7==5: return None
    f=((a*37+i*17+seed*11)%100)/99; lo,hi=TIERS[i]; return round(lo+(hi-lo)*f)
def is_high(i,p):
    lo,hi=TIERS[i]; return p is not None and p>=lo+0.8*(hi-lo)

class S:
    def __init__(s, title=None, right='', alert=False, rail=True):
        s.im=Image.new('RGBA',(W,H),BG+(255,)); s.d=ImageDraw.Draw(s.im); s.d.fontmode='1'
        if title is not None: s.frame(title,right,alert,rail)
    # ---- text with the custom currency glyph ----
    def w(s,txt,f=VT):
        parts=txt.split(CUR); gw=12 if f is VT else 10
        return int(sum(f.getlength(p) for p in parts))+gw*(len(parts)-1)
    def t(s,x,y,txt,col='g',f=VT,anchor='la'):
        tw=s.w(txt,f)
        if anchor[0]=='r': x-=tw
        elif anchor[0]=='m': x-=tw//2
        parts=txt.split(CUR)
        for i,p in enumerate(parts):
            if p: s.d.text((x,y),p,font=f,fill=C[col]+(255,)); x+=int(f.getlength(p))
            if i<len(parts)-1:
                s.glyph('gem',x+1,y+(5 if f is VT else 0),col,2); x+=12 if f is VT else 10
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
    # ---- LCARS chrome ----
    def frame(s,title,right,alert,rail):
        col='r' if alert else 'g'
        s.paste(A('ui/elbow-alert-16x16.png' if alert else 'ui/elbow-16x16.png'),4,8,2)
        tw=s.w(title.upper(),P8)
        cap=up(A('ui/header-bar-alert-24x8.png' if alert else 'ui/header-bar-24x8.png'),2)
        xe=CR-16                      # right pill cap
        xt=xe-8-tw                    # title text (black gap either side, LCARS style)
        s.rect(36,8,xt-8-36,16,col)
        s.im.alpha_composite(cap.crop((32,0,48,16)),(xe,8))
        s.t(xt,12,title.upper(),'h' if not alert else 'r',P8)
        if right: s.t(42,12,right,'k',P8)
        if rail:
            segs=[(40,64,'l'),(108,26,'m'),(138,150,'g' if not alert else 'r'),(292,36,'s'),(332,190,'l'),(526,40,'m'),(570,62,'g')]
            for i,(y,h,c) in enumerate(segs):
                if alert and c=='g': c='s'
                s.rect(4,y,18,h,c)
                if h>=24: s.t(20,y+h-12,'%02d'%((i*17+3)%97),'k',P8,'ra')
            # rounded foot
            last=segs[-1]; yb=last[0]+last[1]
            foot=[(0,18),(1,18),(2,16),(3,14)]
            for dy,wd in foot: s.rect(4+(18-wd)//2,yb+dy*2,wd,2,last[2])
    def panel(s,x,y,w,h,label=None,alt=False):
        s.nine(PANEL_ALT if alt else PANEL,x,y,w,h)
        if label:
            lw=s.w(label,P8)+8
            s.rect(x+18,y,lw,4,'k'); s.t(x+22,y-2,label,'s' if alt else 'g',P8)
    def button(s,x,y,w,label,kind='n',icon=None,h=32):
        sheet={'n':BTN,'on':BTN_ON,'p':BTN_PRESSED,'x':BTN_DIS,'danger':BTN_DANGER}[kind]
        s.nine(sheet,x,y,w,h)
        col={'n':'k','on':'k','p':'k','x':'d','danger':'r'}[kind]
        tw=s.w(label); iw=0
        if icon is not None: iw=icon.width+6
        sx=x+(w-tw-iw)//2
        if icon is not None:
            s.paste(icon,sx,y+(h-icon.height)//2); sx+=iw
        s.t(sx,y+(h-20)//2-1,label,col)
    def kv(s,x,y,w,k,v,kc='g',vc='h'):
        s.t(x,y,k,kc); s.t(x+w,y,v,vc,VT,'ra')
    def label(s,x,y,txt,col='l'):
        s.rect(x,y,10,8,col); s.t(x+16,y,txt.upper(),col,P8)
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

PANEL=A('ui/panel-9slice-24.png'); PANEL_ALT=A('ui/panel-alt-9slice-24.png')
BTN=A('ui/button-9slice-24.png'); BTN_ON=A('ui/button-primary-9slice-24.png')
BTN_PRESSED=A('ui/button-pressed-9slice-24.png'); BTN_DIS=A('ui/button-disabled-9slice-24.png')
BTN_DANGER=A('ui/button-danger-9slice-24.png')
ALERT=lambda k: A(f'icons/alerts/icon-{k}.png')
ITEMS=[('NEURAL STIMS','neural-stims'),('HYPOSPRAYS','hyposprays'),('ROMULAN ALE','romulan-ale'),
       ('DERMAL REGEN','dermal-regenerators'),('CORDRAZINE','cordrazine'),('KETRACEL-WHITE','ketracel-white')]
IC=lambda k: A(f'icons/items/item-{k}.png')
META=json.load(open(os.path.join(ROOT,'map/areas.json')))
MPOS={a['id']:a['marker_xy'] for a in META['areas']}

def status(s,y=30):
    s.panel(CX,y,CW,48,'STATUS')
    s.t(CX+16,y+6,'DAY 07/30','h'); s.t(CR-12,y+6,'LATINUM '+money(12400),'h',VT,'ra')
    s.t(CX+16,y+24,'DEBT','g'); s.t(CX+58,y+24,money(9750),'o')
    s.t(CR-80,y+24,'PACK 64/150','g',VT,'ra'); s.t(CR-12,y+24,'HP 82','g',VT,'ra')
    return y+48

def map_block(s,y,sel='spice-docks',here='spice-docks',labels=True,n=2):
    m=A('map/velshara-map-160x146.png' if labels else 'map/velshara-map-nolabels-160x146.png')
    b=Image.new('RGBA',m.size,(0,0,0,0)); b.alpha_composite(m)
    b.alpha_composite(A(f'map/highlight/highlight-{sel}.png'))
    b.alpha_composite(A('markers/marker-home.png'),tuple(MPOS['old-quarter']))
    b.alpha_composite(A('markers/marker-shop.png'),tuple(MPOS['jade-bazaar']))
    b.alpha_composite(A('markers/marker-you-are-here.png'),tuple(MPOS[here]))
    s.paste(b,CX+(CW-160*n)//2,y,n)
    return y+146*n

def scr_map():
    s=S("ORION // VEL'SHARA",'03-D07')
    y=status(s)+2
    y=map_block(s,y)+4
    a=2
    s.glyph('arrow',CX+4,y+8,'h'); s.t(CX+20,y+4,'SPICE DOCKS','h')
    s.button(CX+130,y,118,'TRAVEL 1 DAY','on',h=30); s.button(CR-70,y,70,'PACK',h=30)
    y+=36
    s.t(CX+44,y,'ITEM','l',P8); s.t(CX+240,y,'BUY','l',P8,'ra'); s.t(CR-4,y,'SELL','l',P8,'ra')
    s.hline(CX+2,y+10,CW-4,'d'); y+=12
    for i,(n,k) in enumerate(ITEMS):
        p=price_at(a,i,5)
        s.paste(IC(k),CX+4,y,2)
        hot=is_high(i,p)
        s.t(CX+44,y+6,n,'g' if p else 'd')
        if hot: s.glyph('up',CX+150,y+12,'o')
        s.t(CX+240,y+6,money(p) if p else '--','o' if hot else ('h' if p else 'd'),VT,'ra')
        s.t(CR-4,y+6,money(round(p*0.9)) if p else '--','o' if hot else ('m' if p else 'd'),VT,'ra')
        if i<5: s.hline(CX+2,y+32,CW-4,'d',True)
        y+=33
    return s.save('03-map')

def scr_name():
    s=S('NEW CAPTAIN','01')
    wm=A('title/wordmark-smugglerwars-stacked.png'); s.paste(wm,MIDX-wm.width,34,2)
    y=118; s.label(CX+4,y,'enter your name')
    y+=28
    for i,c in enumerate('JRN_'):
        x=MIDX-2*48-18+i*(48+12)
        s.nine(BTN_ON if i==3 else PANEL,x,y,48,56)
        s.t(x+24,y+20,c if c!='_' else '','h',P16,'ma')
        if c=='_': s.rect(x+14,y+38,20,4,'k')
    y+=72
    keys='ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
    kw,kh,gap=48,38,6
    x0=CX+(CW-(6*kw+5*gap))//2
    for i,k in enumerate(keys):
        cx=x0+(i%6)*(kw+gap); cy=y+(i//6)*(kh+gap)
        s.button(cx,cy,kw,k,'p' if k=='N' else 'n',h=kh)
    y+=6*(kh+gap)+4
    s.button(x0,y,150,'DEL','n'); s.button(x0+168,y,150,'ENGAGE >','on')
    y+=44
    s.t(MIDX,y,'LAST NAME REMEMBERED ON THIS DEVICE','l',VT,'ma')
    return s.save('01-name-entry')

def scr_world():
    s=S('CHOOSE YOUR WORLD','02')
    s.t(CX+12,32,'PLAYER: JRN7','h'); s.t(CR-8,32,'BEST '+money(288120),'g',VT,'ra')
    tc=A('title/title-card-startrek-128x32.png'); s.paste(tc,MIDX-128,58,2)
    y=58+64+10
    s.panel(CX,y,CW,132,'JORIN KESH')
    s.paste(A('sprites/jorin/jorin-portrait-48.png'),CX+14,y+14,2)
    bio=['EX-LT. COMMANDER.','COURT-MARTIALED FOR','SELLING MED PATTERNS','TO A QUARANTINED','COLONY. NO SHIP.','OWES '+money(5500)+'.']
    for i,l in enumerate(bio): s.t(CX+118,y+8+i*19,l,'h' if i==0 else ('o' if i==5 else 'g'))
    y+=142
    rows=[('CLASSIC','NEW YORK',False),('STAR WARS','CORUSCANT',False),('STAR TREK','ORION',True),('GTA6','VICE CITY',False)]
    for t,sub,on in rows:
        s.nine(BTN_ON if on else BTN,CX,y,CW,36)
        if on: s.glyph('arrow',CX+14,y+11,'k')
        s.t(CX+32,y+7,t,'k'); s.t(CR-18,y+7,sub,'k',VT,'ra')
        y+=42
    s.button(MIDX-100,y+8,200,'ENGAGE >','on')
    return s.save('02-choose-world')

def scr_trade():
    base=Image.open(os.path.join(ROOT,'mockups/03-map-360x640.png')).convert('RGBA')
    s=S(); s.im.alpha_composite(base); s.dim()
    x,y,w,h=CX+4,150,CW-8,334
    s.rect(x,y,w,h,'k')
    s.panel(x,y,w,h,'BUY ROMULAN ALE')
    s.paste(IC('romulan-ale'),x+20,y+22,4)
    p=price_at(2,2,5) or 500
    s.t(x+96,y+24,'ROMULAN','h',P16); s.t(x+96,y+42,'ALE','h',P16)
    s.t(x+96,y+62,'PRICE '+money(p)+' EA','g'); s.t(x+96,y+80,'YOU HAVE 4 · SPACE 86','l')
    yy=y+108
    s.button(x+16,yy,54,'-10'); s.button(x+76,yy,40,'-')
    s.t(x+w//2,yy+8,'12','h',P16,'ma')
    s.button(x+w-116,yy,40,'+'); s.button(x+w-70,yy,54,'+10')
    yy+=48; s.hline(x+16,yy,w-32,'d')
    s.kv(x+20,yy+8,w-40,'TOTAL',money(p*12)); s.kv(x+20,yy+30,w-40,'LATINUM AFTER',money(12400-p*12))
    s.kv(x+20,yy+52,w-40,'PACK AFTER','76/150','g','g')
    yy+=86
    s.button(x+16,yy,76,'MAX'); s.button(x+98,yy,100,'CANCEL'); s.button(x+204,yy,w-220,'BUY','on')
    s.t(x+w//2,yy+40,'SELL: SAME DIALOG + SELL ALL','l',VT,'ma')
    return s.save('04-buy-sell')

def scr_travel():
    s=S('IN TRANSIT','D07>08')
    s.t(MIDX,32,'OLD QUARTER  >>  SPICE DOCKS','h',VT,'ma')
    y=map_block(s,56,sel='spice-docks',here='spice-docks',labels=False)+6
    s.t(CX+4,y+2,'SKIFF','l',P8)
    for i in range(10): s.rect(CX+56+i*26,y,22,12,'g' if i<7 else 'd')
    y+=20
    s.kv(CX+8,y,CW-16,'DAY 07 > 08','+1 DAY'); s.kv(CX+8,y+20,CW-16,'DEBT +10%',money(10725),'o','o'); s.kv(CX+8,y+40,CW-16,'BANK +3%',money(3090),'g','h')
    y+=66
    s.panel(CX,y,CW,92,'SUBSPACE NEWS')
    s.t(CX+16,y+10,'SYNDICATE BUST AT THE DOCKS.','g'); s.t(CX+16,y+30,'ROMULAN ALE PRICES CRASH!','h')
    s.t(CX+16,y+52,'ROMULAN ALE  '+money(880)+' > '+money(310),'m')
    y+=100
    s.button(MIDX-100,y,200,'CONTINUE >','on')
    return s.save('05-travel')

def scr_encounter():
    s=S('RED ALERT','!!!',alert=True)
    e2=A('sprites/enemy/enforcer2-idle-32.png'); boss=A('sprites/enemy/enforcer-attack-32.png')
    s.paste(e2,CX,40,2); s.paste(e2,CX,104,2); s.paste(boss,CX+60,36,4)
    s.paste(A('sprites/jorin/jorin-hurt-32.png'),CR-96,72,3)
    y=176
    s.paste(ALERT('danger'),CX+4,y+2,2)
    s.t(MIDX+18,y,'3 SYNDICATE ENFORCERS','r',VT,'ma'); s.t(MIDX+18,y+20,'BLOCK THE ALLEY!','r',VT,'ma')
    y+=50
    s.panel(CX,y,CW,150,'JORIN')
    s.kv(CX+16,y+14,CW-30,'YOUR HP','34/100','g','r')
    s.rect(CX+16,y+38,CW-30,10,'x'); s.rect(CX+16,y+38,(CW-30)*34//100,10,'r')
    s.paste(ALERT('warning'),CX+16,y+56); s.t(CX+38,y+54,'LOW HEALTH: CLINIC HEALS '+money(15)+'/HP','o')
    s.paste(A('icons/gear/gear-phaser.png'),CX+14,y+76,2)
    s.t(CX+56,y+82,'PHASER · STUN','g'); s.t(CR-14,y+82,'65% HIT','h',VT,'ra')
    s.kv(CX+16,y+116,CW-30,'RUN CHANCE','70%')
    y+=162
    s.button(CX,y,100,'RUN','on'); s.button(CX+108,y,100,'FIGHT'); s.button(CX+216,y,CW-216,'PAY 15%')
    y+=44
    s.label(CX+4,y,'log','s')
    for i,(l,c) in enumerate([('> DISRUPTOR HIT: YOU TAKE 8 DAMAGE.','r'),('> YOU MISS. THE BOSS GRINS.','l'),('> 2 ENFORCERS CLOSE IN...','l')]):
        s.t(CX+4,y+14+i*20,l,c)
    return s.save('06-encounter')

def scr_shop():
    s=S('JADE BAZAAR QUARTERMASTER','SHOP')
    s.t(CX+12,32,'LATINUM '+money(12400),'h'); s.t(CR-8,32,'PACK 64/150','g',VT,'ra')
    y=60
    s.panel(CX,y,CW,190,'CARRY')
    packs=[('pockets','UNIFORM POCKETS',100,'OWNED'),('away-pack','AWAY-TEAM PACK',150,'OWNED'),
           ('satchel','BUFFER SATCHEL',220,money(6000)),('subspace-pouch','SUBSPACE POUCH',300,money(15000))]
    for i,(k,n,cap,pr) in enumerate(packs):
        yy=y+14+i*42
        on=i==2
        if on: s.nine(BTN_ON,CX+10,yy-2,CW-16,38)
        s.paste(A(f'icons/packs/pack-{k}.png'),CX+20,yy+1,2)
        s.t(CX+60,yy+6,n,'k' if on else ('l' if pr=='OWNED' else 'g')); s.t(CX+226,yy+6,str(cap),'k' if on else 'm',VT,'ra')
        s.t(CR-14,yy+6,pr,'k' if on else ('l' if pr=='OWNED' else 'h'),VT,'ra')
    y+=200
    s.panel(CX,y,CW,228,'GEAR')
    gear=[('uniform','FLEET UNIFORM','ENCOUNTERS -25%','OWNED'),('force-field','PERSONAL FORCE-FIELD','DAMAGE TAKEN -50%',money(3000)),
          ('transport','EMERGENCY TRANSPORT','3 CHARGES: SURE ESCAPE',money(2500)),('phaser','PHASER','FIGHT 65% · STUN',money(3500))]
    for i,(k,n,fx,pr) in enumerate(gear):
        yy=y+14+i*52
        s.paste(A(f'icons/gear/gear-{k}.png'),CX+18,yy+4,2)
        s.t(CX+60,yy,n,'l' if pr=='OWNED' else 'g'); s.t(CX+60,yy+20,fx,'m')
        s.t(CR-14,yy+8,pr,'l' if pr=='OWNED' else 'h',VT,'ra')
        if i<3: s.hline(CX+14,yy+46,CW-28,'d',True)
    y+=238
    s.button(CX,y,158,'BUY SATCHEL','on'); s.button(CX+166,y,CW-166,'BACK')
    return s.save('07-gear-shop')

def scr_bank():
    s=S('BANK & LENDER','HOME')
    s.t(CX+12,32,'OLD QUARTER','h'); s.t(CR-8,32,'LATINUM '+money(12400),'h',VT,'ra')
    y=60
    s.panel(CX,y,CW,214,'SYNDICATE MONEYLENDER',alt=True)
    s.kv(CX+16,y+14,CW-30,'YOU OWE',money(9750),'g','o'); s.kv(CX+16,y+34,CW-30,'INTEREST','10% / DAY','g','o'); s.kv(CX+16,y+54,CW-30,'LIMIT',money(20000),'g','l')
    s.t(CX+16,y+78,'"THE SYNDICATE IS PATIENT. I AM NOT."','l')
    s.paste(ALERT('warning'),CX+16,y+104); s.t(CX+38,y+100,'OVER '+money(20000)+' AFTER DAY 10:','o'); s.t(CX+38,y+118,'THE LENDER SENDS ENFORCERS.','o')
    s.button(CX+14,y+144,92,'REPAY','on'); s.button(CX+112,y+144,110,'REPAY ALL'); s.button(CX+228,y+144,CW-242,'BORROW')
    s.t(CX+16,y+184,'AMOUNT','g'); s.t(CR-14,y+184,money(5000),'h',VT,'ra')
    y+=226
    s.panel(CX,y,CW,150,'BANK OF BOLARUS · BRANCH')
    s.kv(CX+16,y+14,CW-30,'BALANCE',money(3000)); s.kv(CX+16,y+34,CW-30,'INTEREST','3% / DAY','g','g')
    s.button(CX+14,y+62,144,'DEPOSIT','on'); s.button(CX+166,y+62,CW-180,'WITHDRAW')
    s.t(CX+16,y+108,'AMOUNT','g'); s.t(CR-14,y+108,money(2000),'h',VT,'ra')
    y+=160
    s.t(MIDX,y,"BANKED LATINUM CAN'T BE TAXED",'l',VT,'ma')
    s.button(MIDX-100,y+28,200,'BACK TO MAP')
    return s.save('08-bank-loan')

def scr_board():
    s=S('GLOBAL HIGH SCORES','TOP')
    s.t(MIDX,34,'ALL WORLDS · ONE BOARD','g',VT,'ma')
    y=64
    s.t(CX+8,y,'#','l',P8); s.t(CX+40,y,'NAME','l',P8); s.t(CX+112,y,'WORLD','l',P8); s.t(CR-8,y,'SCORE','l',P8,'ra')
    s.hline(CX+4,y+12,CW-8,'m'); y+=18
    rows=[('VLAD','VICE',2410550,0),('NEO1','NYC',1284000,0),('DEZ9','NYC',912300,0),('K4DE','CORU',655010,0),('MIGL','VICE',401770,1),
          ('JRN7','ORION',288120,0),('ROSA','NYC',190400,0),('IKE2','NYC',96350,1),('ZZ80','ORION',88400,0),('SUGR','CORU',41200,0)]
    for i,(n,wld,sc,died) in enumerate(rows):
        me=i==5
        if me: s.nine(BTN_ON,CX,y-3,CW,30)
        col='k' if me else ('h' if i<3 else 'g')
        s.t(CX+8,y+3,str(i+1),col); s.t(CX+40,y+3,n,col); s.t(CX+112,y+3,wld,'k' if me else 'm')
        if died: s.glyph('skull',CX+196,y+7,'k' if me else 'r')
        s.t(CR-8,y+3,format(sc,','),col,VT,'ra')
        y+=32
    y+=6
    s.glyph('skull',CX+8,y+5,'r'); s.t(CX+26,y,'= DIED   TIES: EARLIER RUN WINS','l')
    s.button(CX,y+34,158,'PLAY AGAIN','on'); s.button(CX+166,y+34,CW-166,'SETTINGS')
    return s.save('09-leaderboard')

def scr_over():
    s=S('DAY 30 · GAME OVER','END')
    s.paste(A('sprites/jorin/jorin-portrait-48.png'),MIDX-72,32,3)
    y=32+144+6
    s.t(MIDX,y,'JRN7','h',P16,'ma'); s.t(MIDX,y+20,'JORIN KESH SLIPS THE SYNDICATE','g',VT,'ma')
    y+=48
    s.panel(CX,y,CW,214,'FINAL TALLY')
    rows=[('LATINUM',money(196400),'g','h'),('STOCK AUTO-SOLD',money(18120),'g','h'),('BANK',money(73600),'g','h'),('DEBT TO LENDER',money(0),'g','h')]
    for i,(k,v,kc,vc) in enumerate(rows): s.kv(CX+16,y+14+i*22,CW-30,k,v,kc,vc)
    s.hline(CX+16,y+104,CW-30,'g')
    s.kv(CX+16,y+112,CW-30,'NET WORTH',money(288120),'h','h')
    s.t(CX+16,y+140,'LOST ALONG THE WAY','l',P8)
    s.kv(CX+16,y+152,CW-30,'SYNDICATE "TAXES"','-'+money(4200),'r','r'); s.kv(CX+16,y+172,CW-30,'BRIBES TO ENFORCERS','-'+money(2600),'r','r')
    y+=226
    s.glyph('star',MIDX-124,y+5,'h'); s.t(MIDX,y,'NEW HIGH SCORE · RANK #6','h',VT,'ma'); s.glyph('star',MIDX+114,y+5,'h')
    s.button(CX,y+28,158,'LEADERBOARD','on'); s.button(CX+166,y+28,CW-166,'NEW GAME')
    return s.save('10-game-over')

def scr_settings():
    s=S('SETTINGS / ABOUT','v0.1')
    y=32
    s.kv(CX+8,y,CW-16,'VERSION','v0.1.0 · a1b2c3d','g','m')
    y+=24
    rows=[('music-on','MUSIC','ON','on'),('sfx-on','SFX','ON','on'),(None,'DEFAULT WORLD','STAR TREK','n'),(None,'LOGIN','OFF','n'),(None,'LEADERBOARD','RESET...','danger')]
    for icon,lab,val,kind in rows:
        if icon: s.paste(A(f'icons/settings/icon-{icon}.png'),CX+4,y+2,2)
        s.t(CX+44,y+6,lab,'r' if kind=='danger' else 'g'); s.button(CR-120,y,120,val,kind,h=32)
        y+=36
    s.t(CX+44,y-2,"WIPES ALL SCORES. CAN'T BE UNDONE.",'r')
    y+=24
    s.panel(CX,y,CW,150,'DONATE')
    for i,l in enumerate(["LIKE THE GAME? IT'S FREE FOR ALL;",'DONATING UNLOCKS NOTHING BUT MY','OVERWHELMING APPRECIATION.']):
        s.t(CX+16,y+10+i*18,l,'g' if i<2 else 'h')
    s.button(CX+14,y+70,CW-28,'BUY ME A COFFEE',icon=up(A('icons/settings/icon-coffee.png'),2),h=36)
    s.button(CX+14,y+108,CW-28,'BUY ME LUNCH',icon=up(A('icons/settings/icon-burger.png'),2),h=36)
    y+=160
    s.panel(CX,y,CW,136,'LICENSES')
    lic=[('CODE','MIT (C) 2026 FUTURISTICVLAD'),('ART/MAPS','CC BY 4.0 FUTURISTICVLAD'),('FONTS','PRESS START 2P, VT323: OFL'),('MUSIC/SFX','ORIGINAL · JSFXR CC0')]
    for i,(k,v) in enumerate(lic):
        s.t(CX+16,y+10+i*19,k,'l'); s.t(CR-12,y+10+i*19,v,'g',VT,'ra')
    s.t(CX+16,y+88,'FAN-MADE. NOT AFFILIATED WITH DOPE','l'); s.t(CX+16,y+106,'WARS, PARAMOUNT OR ANY FRANCHISE.','l')
    s.t(MIDX,y+142,'GAME & ART BY FUTURISTICVLAD','h',VT,'ma')
    return s.save('11-settings-about')

ALL=[scr_name,scr_world,scr_map,scr_trade,scr_travel,scr_encounter,scr_shop,scr_bank,scr_board,scr_over,scr_settings]
if __name__=='__main__':
    for f in ALL: f(); print(f.__name__)
