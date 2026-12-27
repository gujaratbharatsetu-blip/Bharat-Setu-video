import sys;MODE=sys.argv[1];ST=[float(x) for x in sys.argv[2:]]
import jb,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter,ImageFont
def logo0(w):
    l=Image.open(jb.R+"assets/brand/bharat_setu_logo.png").convert("RGBA");l=l.crop(l.getbbox());w=int(w*.80);l=l.resize((w,int(l.height*w/l.width)),Image.LANCZOS)
    im=Image.new("RGBA",(l.width+30,l.height+30));s=Image.new("RGBA",im.size);s.paste((0,0,0,150),(15,18),l.getchannel("A"));im=s.filter(ImageFilter.GaussianBlur(7));im.alpha_composite(l,(15,15));return [np.array(im)]
jb.santa=logo0
from gfx import *
import gfx
from repcard import rep
V=MODE!="169";YT=MODE=="yt";T=Theme(V,"લીમડી, જિ. દાહોદ");W,H=T.W,T.H;C=T.card
AL,IN=8.55,4.3;B0=8.68;END=105.32-B0
v=lambda x:x-B0
QE=7.2;VE=(105.42,109.2) if YT else (7.36,8.5);EL=4.3 if YT else 3.2;TOT=QE+EL if V else AL+IN+END+5.3
class Clip:
    def __init__(s,n): s.p,s.i,s.c=f"c{n}.mp4",-1,None
    def at(s,t):
        n=max(0,int(t*30+.01))
        if s.c is None or n<s.i or n>s.i+90: s.c=cv2.VideoCapture(s.p);s.c.set(cv2.CAP_PROP_POS_FRAMES,n);s.i=n-1
        while s.i<n:
            ok,f=s.c.read();s.i+=1
            if ok:s.f=f
        return s.f
CL={n:Clip(n) for n in("A","B")}
PH={"P1":cv2.imread("81030d1f.jpg"),"P2":cv2.imread("62be7ab3.jpg"),"DOC":cv2.imread("79bbd00d.jpg")}
bgr=lambda im:np.array(im.convert("RGB"))[...,::-1].copy()
def lab(t):
    f=F(38 if V else 32,0);w=int(tl(t,f))+40;l=Image.new("RGBA",(w,62));d=ImageDraw.Draw(l);d.rounded_rectangle((0,0,w-1,61),10,fill=(20,20,26,205));d.text((w/2,33),t,font=f,fill="white",anchor="mm");return np.array(l)
LG_=lab("ગ્રાફિક્સ")
def head():
    a,b=("લીમડી","જિ. દાહોદ");f,g=(F(150),F(54,0)) if V else (F(104),F(40,0));w=int(max(tl(a,f),tl(b,g)))+70;h=250 if V else 165;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
HD=head();HX,HY=(0,170) if V else (6,0);RP=np.array(rep(1.15))
LA=[(0,1.42,C("ગાડી સ્વિફ્ટ!",[("નામ પણ ",0),("સ્વિફ્ટ",1)])),(1.5,3.5,C("પોલીસ વધુ સ્વિફ્ટ!",[("ભાગનારા ",0),("પાછળ રહી ગયા",1)])),(3.6,5.5,C("ગાડી મૂકી, દોડ્યા!",[("બે જણની ",0),("દોટ",1)])),(5.7,QE if V else 7.3,C("થેલામાં શું હતું?",[("એવું તે ",0),("શું?",1)])),(7.4,AL+1,C("જુઓ પૂરો અહેવાલ",[("લીમડીનો ",0),("આખો મામલો",1)]))]
A=lambda h,p:p if V else h
# scene: (source, clip start, speed, t0, t1, from(z,cx,cy), to(z,cx,cy))
SA=[("P1",0,1,0,1.55,A((1.75,.51,.44),(1.5,.52,.44)),A((2.1,.53,.62),(1.75,.53,.62))),("P1",0,1,1.55,3.6,A((1.9,.19,.5),(1.3,.19,.5)),A((2.2,.22,.42),(1.6,.21,.42))),A(("B",5.6,1,3.6,5.6,(1.,.5,.5),(1.12,.5,.5)),("ACC",0,1,3.6,5.6,(1.,.5,.5),(1.,.5,.5))),("A",4.6,1,5.6,QE if V else 7.35,(1.,.45,.5),(1.12,.4,.55))]+([] if V else [("P2",0,1,7.35,AL,(1.05,.5,.55),(1.2,.5,.6))])
L=[];S_=[]
def K(a,b,*x): L.append((v(a),v(b),C(*x)))
def txt(s,f,c,bg=None,ol=None):
    w=int(tl(s,f))+44;im=Image.new("RGBA",(w,int(f.size*1.7)));d=ImageDraw.Draw(im)
    if bg: d.rounded_rectangle((0,0,w-1,im.height-1),14,fill=bg,outline=ol,width=6 if ol else 0)
    d.text((w/2,im.height/2+2),s,font=f,fill=c,anchor="mm");return np.array(im)
def mid(fr,a,x,y,o=1.): T.blit(fr,a,x-a.shape[1]//2,y-a.shape[0]//2,o)
def two(l,le,r,re):
    w,h=1300,290;out=[]
    for k in(1,2):
        im,d,p=base(w,h);m=p+w/2;f=F(60)
        while max(tl(l,f),tl(r,f))>w/2-60: f=F(f.size-2)
        if k==2: d.rounded_rectangle((m,p,p+w,p+h),22,fill=RED);d.rectangle((m,p,m+30,p+h),fill=RED)
        else: d.line((m,p+40,m,p+h-40),fill=(214,215,220),width=4)
        e=emoji(le,130);im.alpha_composite(e,(int(p+w/4-e.width/2),p+26));d.text((p+w/4,p+h-62),l,font=f,fill=DK,anchor="mm")
        if k==2: e=emoji(re,130);im.alpha_composite(e,(int(p+w*3/4-e.width/2),p+26));d.text((p+w*3/4,p+h-62),r,font=f,fill="white",anchor="mm")
        else: d.text((p+w*3/4,p+h/2),"?",font=F(120),fill=(214,215,220),anchor="mm")
        out.append(im)
    return out
def rows(title,items,w=1180):
    out=[];rh,hh=88,96;h=hh+rh*len(items)+22;fT,fI=F(54),F(50,0)
    for k in range(1,len(items)+1):
        im,d,p=base(w,h);d.rounded_rectangle((p,p,p+w,p+hh),22,fill=RED);d.rectangle((p,p+hh-24,p+w,p+hh),fill=RED);d.text((p+w/2,p+hh/2+4),title,font=fT,fill="white",anchor="mm")
        for i,(e,tx,r) in enumerate(items[:k]):
            y=p+hh+12+i*rh+rh/2;c=RED if i==k-1 else DK
            if e: g=emoji(e,60);im.alpha_composite(g,(p+44,int(y-g.height/2)))
            d.text((p+130,y+4),tx,font=fI,fill=c,anchor="lm");d.text((p+w-46,y+4),r,font=F(52),fill=c,anchor="rm")
        out.append(im)
    return out
def big(t,s):
    w,h=1000,270;im,d,p=base(w,h);d.rounded_rectangle((p,p,p+20,p+h),9,fill=RED);d.text((p+w/2,p+54),t,font=F(54,0),fill=GR,anchor="mm");f=F(140)
    while tl(s,f)>w-80: f=F(f.size-4)
    d.text((p+w/2,p+172),s,font=f,fill=RED,anchor="mm");return im
def inr(n):
    x=str(int(n));return x if len(x)<4 else x[:-3]+","+x[-3:] if len(x)<6 else x[:-5]+","+x[-5:-3]+","+x[-3:]
def cnt(t,fm,n,a,s,b): N=14;S_.append(States(T,[big(t,fm(n*(1-(1-i/N)**2))) for i in range(1,N+1)],[v(a)]+[v(s)+i*.07 for i in range(N-1)],v(b)))
if not V:
    gfx.MapScene.PIN=(1291,451);ms=MapScene(T)
    y=np.linspace(253,226,H)[:,None,None];GB=np.broadcast_to(y,(H,W,3)).astype(np.uint8).copy();NAVY=(24,44,92)
    # ---- road, seen from above
    RY0,RY1=300,700;P_=1920
    RD=np.zeros((H,P_,3),np.uint8);RD[:]=(150,176,158);rg=np.random.default_rng(3)
    im=Image.fromarray(RD[...,::-1]);d=ImageDraw.Draw(im)
    for _ in range(260): x_,y_=rg.integers(0,P_),rg.integers(0,H);d.ellipse((x_,y_,x_+9,y_+5),fill=(146,164,138))
    for x_,y_,r_ in((160,120,62),(420,215,40),(760,90,70),(1120,190,46),(1500,110,66),(1770,205,42),(90,830,50),(520,800,64),(980,860,48),(1360,810,60),(1700,850,52)):
        d.ellipse((x_-r_+8,y_-r_+14,x_+r_+8,y_+r_+14),fill=(122,142,116));d.ellipse((x_-r_,y_-r_,x_+r_,y_+r_),fill=(66,112,66));d.ellipse((x_-r_*.7,y_-r_*.75,x_+r_*.45,y_+r_*.4),fill=(84,134,78))
    d.rectangle((0,RY0-26,P_,RY1+26),fill=(178,178,172));d.rectangle((0,RY0,P_,RY1),fill=(70,72,78));d.rectangle((0,RY0+12,P_,RY0+20),fill=(245,245,240));d.rectangle((0,RY1-20,P_,RY1-12),fill=(245,205,70))
    for x_ in range(0,P_,192):
        for y_ in(RY0+133,RY0+266): d.rectangle((x_,y_-5,x_+100,y_+5),fill=(240,240,236))
    RD=bgr(im)
    def car(kind):
        k=3;w,h=350,170;im=Image.new("RGBA",(w*k,h*k));d=ImageDraw.Draw(im);r=lambda a,rad,c,o=None,wd=0:d.rounded_rectangle([q*k for q in a],rad*k,fill=c,outline=o,width=wd*k)
        r((14,18,344,166),40,(0,0,0,90));bd=(246,247,249) if kind=="s" else (236,238,242)
        for a in((60,4,110,14),(250,4,300,14),(60,154,110,164),(250,154,300,164)): r(a,4,(25,25,28))
        r((8,10,340,158),42 if kind=="s" else 22,bd,(150,152,160),2)
        poly=lambda p,c:d.polygon([(a*k,b*k) for a,b in p],fill=c)
        poly([(222,34),(252,26),(252,142),(222,134)],(32,38,50));poly([(64,30),(88,38),(88,130),(64,138)],(32,38,50));r((92,20,218,30),4,(32,38,50));r((92,138,218,148),4,(32,38,50))
        if kind=="s":
            for a,b in(((258,46),(332,74)),((258,122),(332,94))): d.line([a[0]*k,a[1]*k,b[0]*k,b[1]*k],fill=RED,width=5*k)
        else:
            r((92,40,216,128),8,(222,226,232));r((146,34,170,134),6,(30,30,36));f=ImageFont.truetype(jb.R+"tools/fonts/NotoGuj900.ttf",26*k);d.rectangle((258*k,48*k,300*k,120*k),fill=(24,60,150));t=Image.new("RGBA",(150*k,40*k));ImageDraw.Draw(t).text((75*k,20*k),"POLICE",font=f,fill=(24,60,150),anchor="mm");t=t.rotate(90,expand=True);im.alpha_composite(t,(100*k,9*k))
        for y_ in(30,122): r((326,y_,340,y_+16),5,(255,236,150));r((8,y_,18,y_+16),4,(200,30,30))
        return np.array(im.resize((w,h),Image.LANCZOS))
    CS,CP=car("s"),car("p")
    ts=np.arange(0,120,1/30.)
    sp=np.interp(ts,[10,24.3,25.7,60,64,68.6,69.4,70.5,71.6],[900,900,0,0,900,900,0,0,900]);OFF=np.concatenate([[0],np.cumsum(sp)/30])
    off=lambda x:float(np.interp(x,np.arange(len(OFF))/30,OFF))
    def road(x): o=int(off(x))%P_;return np.concatenate([RD[:,o:],RD[:,:o]],1)
    SG_=txt("દિલ્હી-મુંબઈ એક્સપ્રેસ હાઈવે",F(62),"white",(16,104,62),(255,255,255));SG2=txt("ડગેરીયા ગામ",F(80),"white",RED);MPT=txt("મધ્યપ્રદેશ તરફથી  ➜".replace("➜","").strip(),F(52),"white",(16,104,62),(255,255,255))
    fl=lambda c,s:np.array(emoji(c,s).transpose(Image.FLIP_LEFT_RIGHT))
    RUN,COP,HAND=fl("🏃‍♂️",135),np.array(emoji("👮‍♂️",140)),np.array(emoji("✋",105));RUNC=fl("🏃‍♂️",135)
    st=Image.new("RGBA",(620,190));d=ImageDraw.Draw(st);d.rounded_rectangle((8,8,611,181),20,fill="white",outline=RED,width=12);d.text((310,98),"ઝડપાયા!",font=F(120),fill=RED,anchor="mm");STP=np.array(st.rotate(6,Image.BICUBIC,expand=True))
    def shake(x): return 3*np.sin(x*37)
    def beacon(fr,cx,cy,x):
        q=int(x*7)%2;c=(40,40,235) if q else (235,90,40);o=fr[max(0,cy-150):cy+150,max(0,cx-150):cx+150];g=np.zeros_like(o);cv2.circle(g,(g.shape[1]//2,g.shape[0]//2+(38 if q else -38)),46,c,-1);g=cv2.GaussianBlur(g,(0,0),24);cv2.add(o,cv2.convertScaleAbs(g,alpha=1.5),o)
    def tree_sign(fr,s,x,x0): X=int(1500-(off(x)-off(x0)));mid(fr,s,X,215)
    def chase(x):
        fr=road(x);cx=np.interp(x,[18.2,20.0,24.2,25.6],[-250,900,1180,1230]);mv=1 if x<25.5 else 0;tree_sign(fr,MPT,x,18.3)
        px=int(1700-(off(x)-off(20.9)))
        if x>20.3 and px>-200: mid(fr,COP,px,205);mid(fr,HAND,px+100,165+int(6*np.sin(x*14)))
        if x>22.8: jx=int(np.interp(x,[22.8,24.0,25.8],[-300,420,640]));T.blit(fr,CP,jx-175,420+shake(x+1)*mv);beacon(fr,jx-20,505,x)
        T.blit(fr,CS,cx-175,420+shake(x)*mv)
        if x>25.95:
            u=x-25.95;c=min(1,max(0,(x-28.1)/2.0));hop=lambda q:-abs(np.sin((x+q)*11))*16*(0 if x>30.05 else 1)
            for q,(ax,ay,bx,by) in enumerate(((1230,370,1470,170),(1230,640,1690,800))):
                e=min(1,u/3.9);X,Y=ax+(bx-ax)*e,ay+(by-ay)*e;mid(fr,RUN,int(X),int(Y+hop(q*.3)),min(1,u/.2))
                if c>0: e2=c*c*(3-2*c);mid(fr,COP,int(700+(X-125-700)*e2),int(505+(Y-505)*e2+hop(.7+q*.2)),min(1,c*8))
            if x>29.85: z=ease((x-29.85)/.18);mid(fr,cv2.resize(STP,None,fx=1.5-.5*z,fy=1.5-.5*z),700,190,z)
        return fr
    BOOTH=Image.new("RGBA",(230,760));d=ImageDraw.Draw(BOOTH);d.rounded_rectangle((20,30,210,740),14,fill=(0,0,0,80));d.rounded_rectangle((10,14,200,724),14,fill=RED);d.rectangle((34,14,60,724),fill="white");d.rectangle((150,14,176,724),fill="white");t_=Image.new("RGBA",(700,110));ImageDraw.Draw(t_).text((350,58),"ટોલ પ્લાઝા",font=F(78),fill="white",anchor="mm");BOOTH.alpha_composite(t_.rotate(90,expand=True),(52,20));BOOTH=np.array(BOOTH)
    def toll(x):
        fr=road(x);T.blit(fr,CS,760-175,420+shake(x)*(0 if 69.3<x<70.5 else 1));gx=int(1180-(off(x)-off(69.4)))
        if gx<W+300:
            up=ease((x-70.3)/.3) if x>70.3 else 0;an=np.pi/2*(1-up*.95);a=(gx-20,330);b=(int(a[0]-360*np.cos(an)),int(a[1]+360*np.sin(an)))
            cv2.line(fr,a,b,(255,255,255),18,cv2.LINE_AA)
            for i in range(0,6,2): p,q=[(int(a[0]+(b[0]-a[0])*r),int(a[1]+(b[1]-a[1])*r)) for r in(i/6,(i+1)/6)];cv2.line(fr,p,q,(28,14,190),18,cv2.LINE_AA)
            cv2.circle(fr,a,22,(40,40,46),-1,cv2.LINE_AA);T.blit(fr,BOOTH,gx,120)
        return fr
    # ---- dots
    H1=txt("દાહોદ જિલ્લો: છેલ્લા 18 મહિના",F(68),DK);N35,N11=txt("35 કેસ",F(150),DK),txt("11 પોષડોડાના",F(110),"white",RED);SRC=txt("સ્ત્રોત: ETV Bharat, ડિસેમ્બર 2026",F(34,0),GR)
    def dots(x):
        fr=GB.copy();mid(fr,H1,820,95);n=int(np.interp(x,[71.9,75.6],[0,35]));h=int(np.interp(x,[77.0,78.0],[0,11]))
        for i in range(n):
            X,Y=150+(i%7)*140,235+(i//7)*140;c=(28,14,178) if i<h else (120,112,108)
            cv2.rectangle(fr,(X-48,Y-56),(X+48,Y+56),c,-1,cv2.LINE_AA);cv2.rectangle(fr,(X-22,Y-66),(X+22,Y-46),(60,56,54),-1,cv2.LINE_AA)
            for q in range(3): cv2.line(fr,(X-30,Y-20+q*26),(X+30,Y-20+q*26),(235,235,235),5,cv2.LINE_AA)
        if x>75.5: mid(fr,N35,1480,400,ease((x-75.5)/.3))
        if x>77.0: mid(fr,N11,1480,640,ease((x-77.0)/.3))
        mid(fr,SRC,1480,900,ease((x-73.2)/.3) if x>73.2 else 0);return fr
    # ---- 50 kg gauge
    G0_,G1_=170,1650;GX=lambda kg:int(G0_+(G1_-G0_)*kg/55);HQ=txt("પોષડોડા: કાયદાની લાઈન",F(74),DK);T50=txt("50 કિલો",F(70),"white",DK);JL=txt("10 થી 20 વર્ષની જેલ",F(74),"white",RED);T44=txt("પકડાયા: 44.325 કિલો",F(66),DK);GAP=txt("માત્ર 5.675 કિલો ઓછું!",F(104),RED,"white",RED);SRL=txt("NDPS કાયદો, કલમ 15: 50 કિલોથી કોમર્શિયલ જથ્થો",F(36,0),GR)
    def gauge(x):
        fr=GB.copy();mid(fr,HQ,800,110);y0,y1=430,600;cv2.rectangle(fr,(G0_-12,y0-12),(G1_+12,y1+12),(255,255,255),-1);cv2.rectangle(fr,(G0_-12,y0-12),(G1_+12,y1+12),(150,146,142),4)
        kg=44.325*ease((x-85.5)/2.0) if x>85.5 else 0;l=GX(50)
        if x>80.4:
            if kg: cv2.rectangle(fr,(G0_,y0),(GX(kg),y1),(176,122,30),-1)
            for k in range(10,50,10): cv2.line(fr,(GX(k),y0-10),(GX(k),y0+24),(120,116,112),4)
            i=ease((x-80.4)/.3);cv2.line(fr,(l,y1+40),(l,int(y1+40-(y1-y0+90)*i)),(28,14,178),14,cv2.LINE_AA);mid(fr,T50,l,315,i)
        if x>83.6: mid(fr,JL,1230,725 if x<87.4 else 725,ease((x-83.6)/.3)*(1-ease((x-87.0)/.3) if x>87.0 else 1))
        if x>86.3: mid(fr,T44,GX(44.325)-420,675,ease((x-86.3)/.3))
        if x>87.4:
            g=GX(44.325);i=ease((x-87.4)/.25);q=int(6*np.sin(x*8));cv2.rectangle(fr,(g+4,y0),(l-7,y1),(90,90,250),-1);mid(fr,GAP,1240,815+q,i);cv2.arrowedLine(fr,((g+l)//2,735),((g+l)//2,y1+24),(28,14,178),10,cv2.LINE_AA,tipLength=.3)
        mid(fr,SRL,900,965);return fr
    # ---- who sent it
    def box(t):
        im,d,p=base(440,430);d.text((p+220,p+165),"?",font=F(270),fill=RED,anchor="mm");d.rounded_rectangle((p,p+330,p+440,p+430),22,fill=RED);d.rectangle((p,p+330,p+440,p+360),fill=RED);d.text((p+220,p+384),t,font=F(60),fill="white",anchor="mm");return np.array(im)
    B1,B2=box("મોકલનાર"),box("લેનાર");GJ,MP_=txt("ગુજરાતમાં?",F(54,0),DK),txt("માલ કોનો?",F(54,0),DK);GS=txt("ગંભીર પ્રશ્ન",F(90),"white",RED)
    def who(x):
        fr=GB.copy();mid(fr,GS,820,110,ease((x-93.7)/.3));cv2.line(fr,(560,450),(1360,450),(190,186,182),16,cv2.LINE_AA)
        for i in range(8): X=int(570+((i*100+x*160)%790));cv2.circle(fr,(X,450),11,(28,14,178),-1,cv2.LINE_AA)
        T.blit(fr,CS,960-175+8*np.sin(x*3),365)
        if x>95.5: i=ease((x-95.5)/.3);T.blit(fr,B1,60,200,i);mid(fr,MP_,310,720,i)
        if x>97.3: i=ease((x-97.3)/.3);T.blit(fr,B2,1360,250,i);mid(fr,GJ,1610,770,i)
        return fr
    def piece(c,s,col):
        im=Image.new("RGBA",(s+80,s+120));d=ImageDraw.Draw(im);f=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",s);d.text((s/2+40,s/2+60),c,font=f,fill=col,anchor="mm",stroke_width=5,stroke_fill="white");return np.array(im)
    PW,KG=piece("♟",300,(70,72,80)),piece("♛",430,(24,24,30));X1=txt("ઝડપાયાં",F(64),"white",(20,120,60));X2=txt("ક્યારે?",F(100),"white",RED);BRD=GB.copy()
    for i in range(12):
        for j in range(3):
            if (i+j)%2==0: cv2.rectangle(BRD,(i*160,560+j*160),(i*160+160,720+j*160),(196,202,210),-1)
    def chess(x):
        fr=BRD.copy()
        for q,X in enumerate((330,680)): i=ease((x-99.55-q*.2)/.25);mid(fr,PW,X,470-int((1-i)*300),i)
        mid(fr,X1,505,730,ease((x-100.05)/.2) if x>100.05 else 0)
        if x>100.5: i=ease((x-100.5)/.25);mid(fr,KG,1330,420,i*.45 if x<100.9 else .45+.25*np.sin(x*9));mid(fr,X2,1330,730,i)
        return fr
    kp=Image.open("kishor.webp").convert("RGB");kp=kp.resize((330,int(330*kp.height/kp.width)),Image.LANCZOS).crop((0,0,330,440));kf=Image.new("RGBA",(350,460),"white");kf.paste(kp,(10,10));KP=np.array(kf)
    K(8.75,10.2,"લીમડી",[("જિલ્લો ",0),("દાહોદ",1)])
    K(13.4,18.05,"પોલીસ પેટ્રોલિંગમાં",[("ASI શુક્રમભાઈ, ",1),("HC ઉપેન્દ્રભાઈ",0)])
    K(18.5,20.4,"આવી એક સ્વિફ્ટ!",[("નંબર ",0),("RJ-60",1)]);K(20.8,22.8,"ઊભી ન રહી!",[("પોલીસે ",0),("રોકી, પણ...",1)]);K(23.2,24.3,"પીછો શરૂ!",[("પોલીસ ",0),("પાછળ",1)]);K(26.1,27.95,"બે જણ દોડ્યા!",[("ગાડી ",0),("રસ્તામાં મૂકી",1)]);K(28.3,30.7,"પોલીસ વધુ ઝડપી!",[("દોટ ",0),("કામ ન આવી",1)])
    K(31.2,33.4,"4 થેલા નીકળ્યા!",[("પોલીસ યાદી મુજબ ",0),("ભરેલા થેલા",1)]);K(33.7,36.85,"અફીણના પોષડોડા!",[("એટલે ",0),("અફીણના જીંડવા",1)]);K(37.1,41.0,"FSL: પોઝિટિવ!",[("સ્થળ પર જ ",0),("પરીક્ષણ",1)])
    K(54.1,56.3,"બે આરોપી ઝડપાયા",[("બંને ",0),("મધ્યપ્રદેશના",1)]);K(64.3,67.0,"વિકાસની ઝડપ?",[("હાઈવે બન્યો ",0),("વિકાસ માટે",1)]);K(67.3,71.3,"નશો પણ ટોલ ભરે છે!",[("વેપારીઓ પણ ",0),("એક્સપ્રેસ",1)]);K(71.6,73.1,"પહેલી વાર નથી!",[("આંકડા ",0),("જોઈ લો",1)])
    K(95.55,97.2,"મોકલ્યો કોણે?",[("આ ",0),("માલ",1)]);K(97.4,99.3,"લેવાનું કોણ હતું?",[("ગુજરાતમાં ",0),("કોના માટે?",1)]);K(101.5,105.0,"કોમેન્ટમાં લખજો",[("વજીર ",0),("ક્યારે પકડાશે?",1)])
    cnt("કુલ વજન",lambda n:f"{n:.3f} કિલો",44.325,41.2,41.9,44.0);cnt("પોષડોડાની કિંમત",lambda n:"₹"+inr(n),664875,44.15,44.7,47.8)
    S_+=[States(T,rows("કબજે કરેલો મુદ્દામાલ",[("🌾","પોષડોડા","₹6,64,875"),("🚗","સ્વિફ્ટ ગાડી","₹3,00,000"),("📱","2 મોબાઈલ","₹10,000"),("💰","કુલ","₹9,74,875")]),[v(47.95),v(48.3),v(49.0),v(50.75)],v(53.9)),
        States(T,rows("આરોપીઓ",[("👤","રાહુલ પવાર, 30 વર્ષ","મંદસૌર"),("👤","કુલદીપસિંહ રાજપૂત, 20 વર્ષ","રતલામ")],1300),[v(57.5),v(60.7)],v(64.1)),
        States(T,two("સંયોગ?","🎲","હિસાબ?","🧮"),[v(90.7),v(91.35)],v(93.55))]
c0,c1=(1.0,.5,.5),(1.06,.5,.5)
SC=[("MAP",0,1,0,v(10.3)),("HWY",0,1,v(10.3),v(13.15)),("P1",0,1,v(13.15),v(18.2),(1.35,.12,.45),(1.35,.4,.45)),("CHASE",0,1,v(18.2),v(30.8)),("A",3.2,1,v(30.8),v(33.6),c0,c1),("P2",0,1,v(33.6),v(36.9),(2.2,.62,.62),(3.1,.66,.68)),("DOCS",0,1,v(36.9),v(41.1)),("A",6.6,1,v(41.1),v(44.1),c0,c1),("A",11.0,.95,v(44.1),v(47.85),c0,c1),("P1",0,1,v(47.85),v(53.95),(1.9,.5,.72),(1.25,.5,.62)),
("B",0.4,1,v(53.95),v(56.5),c0,c0),("B",3.6,.55,v(56.5),v(59.55),c0,c0),("P2",0,1,v(59.55),v(64.15),(1.75,.5,.80),(1.5,.5,.80)),("TOLL",0,1,v(64.15),v(71.45)),("DOTS",0,1,v(71.45),v(79.05)),("GAUGE",0,1,v(79.05),v(90.5)),("A",14.6,1,v(90.5),v(93.6),c0,c1),("WHO",0,1,v(93.6),v(99.45)),("CHESS",0,1,v(99.45),v(101.45)),("B",18.2,1,v(101.45),END+.03,c0,c1)] if not V else []
if not V:
    _d0=Image.fromarray(PH["DOC"][0:168,28:692][...,::-1]).resize((1328,336),Image.LANCZOS);_c=shadowed(1368,376,40);ImageDraw.Draw(_c).rounded_rectangle((40,40,1408,416),10,fill="white");_c.paste(_d0,(60,60));DC=np.array(_c.rotate(-1.5,Image.BICUBIC,expand=True))
    DB=cv2.convertScaleAbs(cv2.GaussianBlur(T.fit(PH["P2"],.6,.6,1.8),(0,0),18),alpha=.6);MIC=np.array(emoji("🔬",230));OKK=np.array(emoji("✅",170))
def gscene(k,t,a,b):
    x=t+B0
    if k=="MAP": return ms.frame(t,a,a+1.4)
    if k=="HWY":
        fr=road(x);mid(fr,SG_,760,150)
        if x>12.0: mid(fr,SG2,760,800,ease((x-12.0)/.3))
        for i,X in enumerate((300,1100)): T.blit(fr,CS if i else CP,X+(x-10.3)*(60 if i else 20),310+220*(1-i))
        return fr
    if k=="DOCS":
        fr=DB.copy();i=ease((t-a)/.4);T.blit(fr,DC,110-int((1-i)*900),130+int(4*np.sin(x*1.5)));mid(fr,MIC,760,620,ease((x-37.2)/.3) if x>37.2 else 0)
        if x>39.7: z=ease((x-39.7)/.2);mid(fr,cv2.resize(OKK,None,fx=1.6-.6*z,fy=1.6-.6*z),1010,630,z)
        return fr
    return dict(CHASE=chase,TOLL=toll,DOTS=dots,GAUGE=gauge,WHO=who,CHESS=chess)[k](x)
if V:
    _p=Image.open("acc2.png").convert("RGBA");_p=_p.crop(_p.getbbox()).resize((1040,int(1040*_p.getbbox()[3]/_p.getbbox()[2])),Image.LANCZOS) if 0 else _p.crop(_p.getbbox())
    _p=_p.resize((1010,int(1010*_p.height/_p.width)),Image.LANCZOS);_g=Image.new("RGBA",(_p.width+44,_p.height+44));_m=Image.new("L",_g.size);_m.paste(_p.getchannel("A"),(22,22));_g.paste((255,255,255,255),mask=_m.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(1.5)));_g.alpha_composite(_p,(22,22));ACP=np.array(_g)
    ACB=cv2.convertScaleAbs(cv2.GaussianBlur(T.fit(CL["A"].at(1.6),.5,.45,1.25),(0,0),5),alpha=.75)
def accs(t,a):
    fr=ACB.copy();i=ease((t-a)/.35);T.blit(fr,ACP,(W-ACP.shape[1])//2+int((1-i)*W*.7),1290-ACP.shape[0]-int(10*(t-a)));return fr
G_=("MAP","HWY","CHASE","TOLL","DOTS","GAUGE","WHO","CHESS","DOCS")
def raw(s,t):
    k=s[0];u=max(0,t-s[3])
    if k=="ACC": return accs(t,s[3])
    if k in G_: return gscene(k,t,s[3],s[4])
    f=CL[k].at(s[1]+u*s[2]) if k in CL else PH[k];e=min(1,u/(s[4]-s[3]));z,cx,cy=[s[5][i]+(s[6][i]-s[5][i])*e for i in range(3)];q=T.fit(f,cx,cy,z,0)
    return cv2.convertScaleAbs(q,alpha=1.12,beta=6) if k in CL else q
def over(fr,part,t,s):
    G=t if part=="A" else AL+IN+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G)
    if s[0] not in G_ and s[0]!="ACC": T.watermark(fr,G)
    if part=="A": T.blit(fr,HD,HX,HY)
    else:
        a=v(102.6)
        if t>=a: i=ease((t-a)/.35);T.blit(fr,KP,60-(1-i)*900,50,i);T.blit(fr,RP,420-(1-i)*900,150,i)
        elif s[0] in("HWY","CHASE","TOLL","WHO"): T.blit(fr,LG_,30,30)
        elif s[0]=="DOCS": T.blit(fr,DL,30,30)
    T.cards(fr,LA if part=="A" else L,t)
    if part=="C":
        for q in S_: q.draw(fr,t)
DL=lab("લીમડી પોલીસની યાદી")
def play(S,part,sink):
    prev=None;i=0
    for s in S:
        n=int(round(s[4]*FPS))-i
        for j in range(n):
            t=i/FPS;fr=raw(s,max(t,s[3]))
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            if j>=n-1: last=fr.copy()
            over(fr,part,t,s);sink(fr);i+=1
        prev=last
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);l=Image.open(jb.R+"assets/brand/bharat_setu_logo.png").convert("RGBA");l=l.crop(l.getbbox());l.thumbnail((560,420),Image.LANCZOS);y=60;e.paste(l,((W-l.width)//2,y),l);y+=l.height+60;d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=105
    f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm");y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=68;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm");d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return bgr(e)
if V:
    q=open("short_base.py").read();exec(q[q.index("def shape("):q.index("if YT: QC=")])
    if YT: QC=boxc(1000,170,40,530,"થેલામાં શું નીકળ્યું?",96,RED,"white",24);PL=boxc(860,118,60,1212,"જવાબ અહીં છે, દબાવો!",66,"white",RED,59)
    else: QC=boxc(1000,170,40,530,"લીમડીનો પૂરો વીડિયો જુઓ",96,RED,"white",24);PL=boxc(960,124,60,1225,"YouTube પર: ભારત સેતુ ન્યૂઝ",66,"white",RED,59);BIO=boxc(760,96,160,1410,"લિંક અમારા બાયોમાં છે",54,DK,"white",20)
    exec(q[q.index("def tn():"):q.index("LG=T.ov")].replace("1_YouTube_Long_Thumbnail_Dhoraji_Kachro.jpg","1_YouTube_Long_Limdi_Poshdoda_Thumbnail.jpg"))
    LG=T.ov.copy();LG[H-T.bh:]=0;_f=raw(SA[0],1.);BG=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(_f,(135,240),interpolation=cv2.INTER_AREA),(0,0),4),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.42)
    def endf(t):
        fr=BG.copy();T.logo(fr,QE+t);T.blit(fr,HD,HX,HY);T.blit(fr,QC,0,500)
        if MODE=="ig": T.blit(fr,BIO,0,1380,ease((t-.6)/.3))
        i=ease(t/.35);T.blit(fr,TN,0,680+(1-i)*140,i);r=PB[int(round(6+6*np.sin(t*2*np.pi*1.1)))];T.blit(fr,r,540-r.shape[1]//2,957-r.shape[0]//2,ease((t-.25)/.25));j=ease((t-.35)/.3);T.blit(fr,PL,0,(1182 if YT else 1195)+(1-j)*50,j)
        if YT and t>.65: arrow(fr,ease((t-.65)/.5),0 if t<1.15 else 13*np.sin((t-1.15)*2*np.pi*1.5))
        return fr
if ST:
    o=[]
    for x in ST:
        if V and x>=QE: o.append(endf(x-QE));continue
        part,t=("A",x) if x<AL else ("C",x-AL-IN);S=SA if part=="A" else SC
        if part=="C" and t>=END: o.append(endcard());continue
        s=[s for s in S if s[3]<=t<s[4]][0];fr=raw(s,t);over(fr,part,t,s);o.append(fr)
    n=5 if V else 4;r=[cv2.resize(x,(390,693) if V else (640,360),interpolation=cv2.INTER_AREA) for x in o]
    while len(r)%n: r.append(np.zeros_like(r[0]))
    cv2.imwrite(f"st_{MODE}.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));print(AL+IN,END,TOT);sys.exit()
S=sfx();t_=np.arange(int(1.1*SR))/SR;S["boom"]=st2(np.sin(2*np.pi*(48*t_+14*np.exp(-t_*9)))*np.exp(-t_*4)*.42);M=np.zeros((int(TOT*SR),2),np.float32)
tt_=np.arange(int(.5*SR))/SR;SR_=st2(np.sin(2*np.pi*np.cumsum(np.where(tt_<.25,660,880))/SR)*.06*np.sin(np.pi*tt_/.5)**.3)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)])
def hook():
    put(S["boom"],0)
    for i,(a,_,_) in enumerate(LA[1:]):
        if V and a>QE: continue
        put(S["whoosh"],a);put(S["boom" if i==1 else "ding"],a+.2,.8)
AF="highpass=f=110,afftdn=nr=8:nf=-38,equalizer=f=3000:t=q:w=1.0:g=2,acompressor=threshold=-22dB:ratio=3:attack=8:release=150:makeup=2,loudnorm=I=-16:TP=-1.5"
if V: put(vs(0,7.15),0);put(vs(*VE),QE+.1);put(fade(bed(TOT,.05),.1,.3),0);hook();put(S["whoosh"],QE,.8);put(S["whoosh"],QE+.65,.6);put(S["ding"],QE+1.15,.9)
else:
    O=AL+IN;IR=jb.R+"assets/brand/BharatSetu_RedIntro_16x9.mp4";put(vs(0,8.5),0);put(fade(bed(AL,.05),.1,.3),0);hook();put(load(IR),AL);put(vs(B0,105.3),O)
    put(fade(bed(TOT-O,.05),.4,.6),O);put(load(jb.R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
    for i,(a,_,_) in enumerate(L): put(S["whoosh"],O+a,.8);put(S["ding"],O+a+.25,.8)
    for q in S_:
        many=len(q.times)>6
        for i,x in enumerate(q.times):
            if i==0 or not many: put(S["whoosh"],O+x,.7)
            put(S["ding"],O+x+.1,.12 if many else .45)
    for x,n in((12.0,"ding"),(22.8,"whoosh"),(25.95,"whoosh"),(29.85,"stamp"),(70.3,"ding"),(75.5,"stamp"),(77.0,"stamp"),(80.4,"stamp"),(83.6,"ding"),(87.4,"boom"),(93.7,"boom"),(99.55,"stamp"),(99.75,"stamp"),(100.5,"boom"),(102.6,"whoosh")): put(S[n],O+v(x),.9)
    for x in np.arange(22.9,25.8,.5): put(SR_,O+v(x),.5)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix_{MODE}.wav"],input=M.tobytes())
out={"169":"1_YouTube_Long_Limdi_Poshdoda_16x9.mp4","yt":"2_YouTube_Short_Limdi_Poshdoda_9x16.mp4","ig":"3_Instagram_Limdi_Poshdoda_9x16.mp4","x":"5_X_Limdi_Poshdoda_9x16.mp4"}[MODE]
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","3.6M" if not V else "8M","-bufsize","12M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SA,"A",w)
if V:
    for q in range(int(EL*FPS)): w(endf(q/FPS))
else:
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",IR,"-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout);play(SC,"C",w);E_=endcard()
    for _ in range(int(5.3*FPS)): w(E_)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
