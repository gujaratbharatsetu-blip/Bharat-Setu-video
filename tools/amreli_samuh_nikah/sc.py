# show-off wedding graphics: invitation in a safe, DJ and neighbour, one hour meal against years of instalments, guest's verdict
from gfx import *
def big(w,h,fn,k=2):
    im=Image.new("RGBA",(w*k,h*k));fn(ImageDraw.Draw(im),k,im);return np.array(im.resize((w,h),Image.LANCZOS))
def RR(d,k,x0,y0,x1,y1,r,**a): d.rounded_rectangle((x0*k,y0*k,x1*k,y1*k),r*k,**a)
def EL(d,k,cx,cy,r,**a): d.ellipse(((cx-r)*k,(cy-r)*k,(cx+r)*k,(cy+r)*k),**a)
GOLD=(214,168,62)
def _card(d,k,im):
    RR(d,k,4,4,396,536,18,fill=(150,16,34),outline=GOLD,width=8*k);RR(d,k,24,24,376,516,10,outline=GOLD,width=3*k)
    for x,y in((60,60),(340,60),(60,480),(340,480)): EL(d,k,x,y,20,outline=GOLD,width=4*k);EL(d,k,x,y,8,fill=GOLD)
    d.text((200*k,190*k),"શુભ લગ્ન",font=F(84*k),fill=(250,214,120),anchor="mm");d.line((90*k,262*k,310*k,262*k),fill=GOLD,width=4*k);d.text((200*k,315*k),"સહકુટુંબ પધારશો",font=F(40*k,0),fill=(250,226,170),anchor="mm")
    e=emoji("💎",100*k);im.alpha_composite(e,(200*k-e.width//2,370*k))
def _safe(d,k,im):
    RR(d,k,60,690,150,740,10,fill=(38,42,52));RR(d,k,570,690,660,740,10,fill=(38,42,52));RR(d,k,4,4,716,706,34,fill=(66,73,88),outline=(38,42,52),width=8*k);RR(d,k,60,60,660,650,18,fill=(24,26,34))
def _door(d,k,im):
    RR(d,k,0,0,600,590,18,fill=(98,107,126),outline=(38,42,52),width=8*k);RR(d,k,34,34,566,556,12,outline=(70,77,92),width=6*k)
    EL(d,k,300,295,130,fill=(200,205,214),outline=(38,42,52),width=8*k)
    for a in range(0,360,30): c,s=np.cos(np.radians(a)),np.sin(np.radians(a));d.line(((300+100*c)*k,(295+100*s)*k,(300+120*c)*k,(295+120*s)*k),fill=(38,42,52),width=5*k)
    EL(d,k,300,295,52,fill=(178,14,28));d.line((300*k,295*k,300*k,205*k),fill=(178,14,28),width=14*k)
def _box(d,k,im): RR(d,k,2,2,378,698,24,fill=(28,29,36),outline=(70,72,84),width=6*k);d.text((190*k,650*k),"ડીજે",font=F(56*k),fill=(255,214,60),anchor="mm")
def _cone(d,k,im): EL(d,k,150,150,148,fill=(86,88,100));EL(d,k,150,150,128,fill=(48,49,58));EL(d,k,150,150,92,fill=(66,68,80));EL(d,k,150,150,46,fill=(178,14,28))
def _house(d,k,im):
    d.polygon([(10*k,250*k),(310*k,20*k),(610*k,250*k)],fill=(168,60,48));RR(d,k,60,245,560,760,6,fill=(240,214,170),outline=(150,120,84),width=5*k);RR(d,k,150,320,470,620,10,fill=(60,84,120),outline=(120,78,44),width=14*k);d.text((310*k,690*k),"પડોશી",font=F(70*k),fill=DK,anchor="mm")
def _clock(d,k,im):
    EL(d,k,260,260,256,fill=(178,14,28));EL(d,k,260,260,228,fill="white")
    for a in range(0,360,30): c,s=np.cos(np.radians(a)),np.sin(np.radians(a));d.line(((260+185*c)*k,(260+185*s)*k,(260+212*c)*k,(260+212*s)*k),fill=DK,width=9*k)
def lab(t,z,c,b=1):
    f=F(z,b);im=Image.new("RGBA",(int(tl(t,f))+50,int(z*1.8)));ImageDraw.Draw(im).text((im.width/2,im.height/2),t,font=f,fill=c,anchor="mm",stroke_width=6,stroke_fill="white");return np.array(im)
def bubble(t,z,hot):
    f=F(z);w=int(tl(t,f))+130;h=int(z*2.3);im=Image.new("RGBA",(w+120,h+60));im.alpha_composite(shadowed(w,h,30,40,120),(60,0));d=ImageDraw.Draw(im);c=RED if hot else "white";d.rounded_rectangle((90,30,90+w,30+h),40,fill=c);d.polygon([(110,h-60),(20,h+20),(170,h+10)],fill=c);d.text((90+w/2,34+h/2),t,font=f,fill="white" if hot else DK,anchor="mm");return np.array(im)
CARD,SAFE,DOOR=big(400,540,_card),big(720,745,_safe),big(600,590,_door)
BOX,CONE,HOUSE,CLK=big(380,700,_box),big(300,300,_cone),big(620,765,_house),big(520,520,_clock)
E_=lambda c,s:np.array(emoji(c,s))
SICK,PILL,MAN,DAL,SALT,PLATE=E_("😫",240),E_("💊",130),E_("👨",460),E_("🍲",250),E_("🧂",170),E_("🍽️",150)
class Show:
    def __init__(s,T):
        s.T=T;y=np.linspace(252,222,T.H)[:,None,None];s.bg=np.broadcast_to(y,(T.H,T.W,3)).astype(np.uint8).copy()
        s.b0,s.b1=bubble("...",120,0),bubble("દાળમાં મીઠું ઓછું હતું!",92,1);s.l1,s.l2=lab("મહેમાન: 1 કલાક",74,DK),lab("બાપ: વર્ષો સુધી",74,RED);s.t0=lab("આપણાં લગ્નો",190,RED);s.t1=lab("હવે જરા જુઓ...",84,DK);s.cal=[s._cal(i) for i in range(1,61)]
    def _cal(s,i):
        im=shadowed(480,470,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,510,500),24,fill="white");d.rounded_rectangle((30,30,510,160),24,fill=RED);d.rectangle((30,130,510,160),fill=RED);d.text((270,98),"હપ્તો",font=F(82),fill="white",anchor="mm")
        for x in(130,410): d.rounded_rectangle((x-10,8,x+10,66),9,fill=DK)
        d.text((270,325),str(i),font=F(210),fill=DK,anchor="mm");return np.array(im)
    def c(s,fr,im,cx,cy,k=1.,op=1.):
        if k<=.02: return
        if abs(k-1)>.004: im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_LINEAR)
        s.T.blit(fr,im,cx-im.shape[1]/2,cy-im.shape[0]/2,op)
    def title(s,u):
        fr=s.bg.copy();s.c(fr,s.t1,960,330,1,ease(u/.3));k=ease((u-.55)/.25);s.c(fr,s.t0,960,530,.6+.4*k,k)
        return fr
    def kank(s,u):
        fr=s.bg.copy();s.c(fr,SAFE,1060,400,.98);p=ease((u-1.15)/.5)
        if u<2.35: s.c(fr,CARD,420+(1060-420)*p,400-90*np.sin(np.pi*p),(1.12-.2*p)*(.7+.3*ease(u/.3)),ease(u/.2))
        q=ease((u-1.95)/.45)
        if q>.02: w=max(4,int(588*q));d=cv2.resize(DOOR,(w,578),interpolation=cv2.INTER_AREA);s.T.blit(fr,d,1060-294,384-289,1)
        return fr
    def dj(s,u,A=0):
        T=s.T;fr=s.bg.copy();b=np.exp(-(u%.5)*7);V=T.V
        S_=((290,860),(790,860)) if V else (((775,390),(1110,390)) if A else ((330,390),(760,390)));k0=1.1 if V else .85 if A else 1.
        for j in range(3):
            ph=((u*1.4+j/3)%1);ov=fr.copy();x,y=(540,860) if V else (900,390)
            cv2.ellipse(ov,(x,y),(int((280+500*ph)*k0),)*2,0,-50 if not V else 0,50 if not V else 360,(60,40,200),14,cv2.LINE_AA);cv2.addWeighted(ov,.55*(1-ph),fr,1-.55*(1-ph),0,fr)
        if not V: HX=1590 if A else 1500;s.c(fr,HOUSE,HX+(5*np.sin(u*70)*b),400,.9 if A else .97);s.c(fr,SICK,HX+(5*np.sin(u*70)*b),466,1+.08*b)
        for x,y in S_:
            s.c(fr,BOX,x,y,k0*ease(u/.25+.4));s.c(fr,CONE,x,y-180*k0,k0*(.92+.13*b));s.c(fr,CONE,x,y+110*k0,k0*(1.0+.14*b))
        if not V and u>2.85 and not A: k=ease((u-2.85)/.3);s.c(fr,PILL,1720-30*(1-k),250,k);s.c(fr,PILL,1270+30*(1-k),300,k)
        return fr
    def hapta(s,u):
        fr=s.bg.copy();s.c(fr,CLK,480,330,ease(u/.3));a=np.radians(-90+360*min(1,u/2.1))
        cv2.line(fr,(480,330),(int(480+165*np.cos(a)),int(330+165*np.sin(a))),(28,14,178),14,cv2.LINE_AA);cv2.circle(fr,(480,330),18,(52,45,45),-1,cv2.LINE_AA);s.c(fr,PLATE,480,430,.9);s.c(fr,s.l1,480,665,1,ease((u-.7)/.3))
        x=u-2.2
        if x>0:
            n=int(min(59,(x/2.4)**1.6*59));s.c(fr,s.cal[n],1300,350,ease(x/.3)*(1+.03*np.sin(x*40)));s.c(fr,s.l2,1300,665,1,ease((x-.3)/.3))
        return fr
    def guest(s,u,p):
        fr=s.bg.copy();s.c(fr,MAN,430-300*(1-ease(u/.4)),470,1+.02*np.sin(u*9));s.c(fr,DAL,1330,660,ease((u-p)/.25) if u>p else 0);s.c(fr,SALT,1580,650+6*np.sin(u*20),ease((u-p-.25)/.25) if u>p+.25 else 0)
        if u<p: s.c(fr,s.b0,900,330,ease((u-1.6)/.25))
        else: k=ease((u-p)/.2);s.c(fr,s.b1,1130,330,.75+.25*k,k)
        return fr
