# Rajkot Laxminagar speed-breaker story: 16:9 long video. python3 k.py [preview seconds...]
import sys,os,math,subprocess
from PIL import Image,ImageDraw,ImageFilter
import numpy as np,cv2
import jb
LOGO=jb.R+"assets/brand/newyear_2027/logo_toli_both.webm"
def lg(w):
    q=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-c:v","libvpx-vp9","-i",LOGO,"-t","24","-vf","fps=30,scale=490:296:flags=lanczos","-f","rawvideo","-pix_fmt","rgba","-"],capture_output=True).stdout,np.uint8)
    return q.reshape(-1,296,490,4)
jb.santa=lg
from gfx import *
STILL=[float(x) for x in sys.argv[1:]];T=Theme(False,"લક્ષ્મીનગર, રાજકોટ");W,H=T.W,T.H;T.SX,T.SY=1422,8
NAME="Rajkot_SpeedBreaker"
AL,IN,V0,VE=10.4,4.3,10.62,112.05
B=lambda v:v-V0
END=VE-V0;TOT=AL+END+IN+5.3
def _wm(fr,G):
    w=T.wm.shape[1];P=[(50,330),(W-w-50,420),(50,520),(W-w-50,620)];k=G%5;x,y=P[int(G//5)%4];T.blit(fr,T.wm,x,y,.8*min(1,k/.4,(5-k)/.4))
T.watermark=_wm
C_=T.card;WB=np.dstack([np.repeat(np.linspace(255,226,H)[:,None],W,1).astype(np.uint8)]*3)
PH={k:cv2.imread(f"{k}.jpg") for k in("r1","r2","r3","r4","r5","r6","r7","r8","r9")}
def tag(t):
    f=F(32,0);w=int(tl(t,f))+40;im=Image.new("RGBA",(w,54));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,53),9,fill=(25,25,30,215));d.text((w/2,29),t,font=f,fill="white",anchor="mm");return np.array(im)
def txt(d,x,y,s,z,c=DK,b=1,an="mm",mw=None):
    f=F(z,b)
    while mw and d.textlength(s,f)>mw: f=F(f.size-2,b)
    d.text((x,y),s,font=f,fill=c,anchor=an)
def layer(fn): im=Image.new("RGBA",(W,H));fn(im,ImageDraw.Draw(im));return np.array(im)
def pop(fr,a,cx,cy,u):
    if u<=0:return
    z=ease(u/.3)*(1+.12*math.sin(min(1,u/.3)*math.pi));q=cv2.resize(a,None,fx=max(.05,z),fy=max(.05,z),interpolation=cv2.INTER_AREA) if u<.32 else a;T.blit(fr,q,cx-q.shape[1]/2,cy-q.shape[0]/2,min(1,u/.15))
def box(w,h,fn,hot=0):
    im,d,p=base(w,h)
    if hot: d.rounded_rectangle((p,p,p+w,p+h),22,fill=RED)
    fn(im,d,p);return np.array(im)
def pan(e,a_,b_,hot=0,w=560): return box(w,560,lambda im,d,p:(im.alpha_composite(emoji(e,210),(int(p+w/2-105),p+40)),txt(d,p+w/2,p+355,a_,82,"white" if hot else DK,mw=w-50),txt(d,p+w/2,p+470,b_,58,"white" if hot else GR,0,mw=w-50)),hot)
hd=lambda s,c=DK:layer(lambda im,d:txt(d,715,120,s,100,c,mw=1320))
def multi(head,ps,note=None):
    n=len(ps);xs={1:(960,),2:(540,1380),3:(330,960,1590)}[n]
    def f(t,x,y):
        fr=WB.copy();T.blit(fr,head,0,0,min(1,(t-x)/.25))
        for (a,tt),cx in zip(ps,xs): pop(fr,a,cx,590,t-tt)
        if note is not None: T.blit(fr,note,(W-note.shape[1])//2,930,ease((t-x-.3)/.3))
        return fr
    return f
MapScene.PIN=(596,585);MS=MapScene(T)
KL=box(560,170,lambda im,d,p:(txt(d,p+280,p+62,"રાજકોટ",96,RED),txt(d,p+280,p+136,"લક્ષ્મીનગર અંડરબ્રિજ",40,GR,0)))
def MAP(t,a,b): fr=MS.frame(t,a-.3,b);pop(fr,KL,W/2+420,H*.46-60,t-a-.6);return fr

# junction graphic (explanatory, not to scale)
def junction():
    im=Image.new("RGB",(W,H),(232,233,236));d=ImageDraw.Draw(im)
    road=(78,80,88);d.rectangle((0,470,W,690),fill=road);d.rectangle((600,690,790,H),fill=road)
    for x in range(20,W,110): d.rectangle((x,576,x+60,584),fill="white")
    for y in range(720,H,90): d.rectangle((691,y,699,y+50),fill="white")
    def bld(x0,y0,x1,y1,c,e,s):
        d.rounded_rectangle((x0+8,y0+10,x1+8,y1+10),16,fill=(190,192,198));d.rounded_rectangle((x0,y0,x1,y1),16,fill="white",outline=c,width=6)
        a=emoji(e,74);im.paste(a,(x0+18,int((y0+y1)/2-a.height/2)),a);txt(d,(x0+110+x1)/2,(y0+y1)/2+3,s,44,DK,mw=x1-x0-130)
    bld(540,330,980,450,(120,122,130),"🏢","GEB ઑફિસ ગેટ")
    bld(830,715,1230,845,RED,"☕","શ્રી કૃષ્ણ ટી સ્ટોલ")
    bld(1400,715,1800,845,RED,"🪵","બાવીશી પ્લાયવુડ")
    def arrow(x,y,s,sg):
        f=F(40);w=tl(s,f)+90;d.rounded_rectangle((x,y,x+w,y+70),14,fill=DK);d.text((x+(30 if sg>0 else 60),y+38),s,font=f,fill="white",anchor="lm")
        xx=x+w-30 if sg>0 else x+30;d.polygon([(xx-12*sg,y+18),(xx+14*sg,y+35),(xx-12*sg,y+52)],fill="white")
    arrow(40,370,"અંડરબ્રિજ તરફ",-1);arrow(1310,370,"ભક્તિનગર સ્ટેશન તરફ",1);arrow(180,930,"ટાગોર રોડ તરફથી",1)
    txt(d,715,120,"જ્યાં રસ્તા મળે છે",96,DK,mw=1320)
    return np.array(im)[...,::-1].copy()
JN=junction()
NOTE=tag("સમજૂતી માટેનો ગ્રાફિક, માપ મુજબ નથી")
def car(fr,x,y,col,L=110,hh=56):
    x,y=int(x),int(y);cv2.rectangle(fr,(x,y),(x+L,y+hh),col,-1,cv2.LINE_AA);cv2.rectangle(fr,(x+L//3,y+8),(x+L*2//3+10,y+hh-8),(235,235,235),-1,cv2.LINE_AA)
def hump(fr,u,t):
    if u<=0:return
    z=ease(u/.4);x=1305;h=int(220*z)
    for k in range(0,h,28): cv2.rectangle(fr,(x-22,580-h//2+k),(x+22,min(580-h//2+k+28,580+h//2)),(0,200,255) if (k//28)%2==0 else (30,30,30),-1)
    cv2.circle(fr,(x,580),int(70+60*((t*1.2)%1)),(28,14,200),5,cv2.LINE_AA)
BRK=box(620,110,lambda im,d,p:txt(d,p+310,p+58,"માંગેલું સ્પીડ બ્રેકર",56,"white",mw=580),1)
def traffic(fr,t):
    car(fr,(t*520)%2200-150,600,(40,170,240));car(fr,W-((t*430+700)%2200),505,(60,140,40));car(fr,(t*600+1100)%2200-150,600,(200,120,30),90)
    y=H-((t*240)%440)-10
    if y>690: car(fr,615,y,(30,30,190),62,100)
def JUNC(t,a,b):
    fr=JN.copy();traffic(fr,t-a);T.blit(fr,NOTE,1360,940);return fr
def BREAK(t,a,b):
    fr=JN.copy();traffic(fr,t-a);hump(fr,t-B(46.0),t);pop(fr,BRK,1305,280,t-B(46.2));T.blit(fr,NOTE,1360,940);return fr

SONG=[box(1500,170,lambda im,d,p:txt(d,p+750,p+88,s,78,"white" if h else DK,mw=1420),h) for s,h in(("નવો રોડ આવ્યો ભાઈ, નવો રોડ આવ્યો!",0),("બમ્પ પૂછ્યો તો કહે, ફાઈલમાં સમાયો!",1))]
NOTES=[np.array(emoji("🎵",120)),np.array(emoji("🛵",150)),np.array(emoji("📁",160))]
def SNG(t,a,b):
    fr=WB.copy()
    for i,(e,x) in enumerate(((NOTES[0],240),(NOTES[1],960),(NOTES[2],1600))): pop(fr,e,x,250+28*math.sin(t*7+i*2),t-a-i*.25)
    pop(fr,SONG[0],960,520,t-a);pop(fr,SONG[1],960,760,t-B(29.4));return fr
def photo_circle(S=470):
    p=Image.open("manoj.jpg").convert("RGB").resize((S,S),Image.LANCZOS);m=Image.new("L",(S,S));ImageDraw.Draw(m).ellipse((0,0,S-1,S-1),fill=255);return p,m
def mcard():
    p,m=photo_circle();im,d,pd=base(640,780);d.ellipse((pd+75,pd+35,pd+565,pd+525),fill=RED);im.paste(p,(pd+85,pd+45),m)
    txt(d,pd+320,pd+600,"મનોજભાઈ અમરેલીયા",62,RED,mw=600);txt(d,pd+320,pd+680,"પ્રમુખ, વોર્ડ નં. 13",46,DK,0);txt(d,pd+320,pd+738,"આમ આદમી પાર્ટી, રાજકોટ",42,GR,0);return np.array(im)
MC=mcard();AP=[pan("📝","લેખિત","અરજી આપી",0,520),pan("👷","સિટી એન્જિનિયર","સેન્ટ્રલ ઝોન, મનપા",1,620)]
def MAN(t,a,b):
    fr=WB.copy();pop(fr,MC,400,560,t-a);T.blit(fr,hd_m,0,0);pop(fr,AP[0],1100,600,t-B(37.4));pop(fr,AP[1],1600,600,t-B(36.3));return fr
hd_m=layer(lambda im,d:txt(d,1100,140,"અરજી કોણે કરી?",92,DK,mw=640))
# letter
LT=Image.open("letter.jpg").convert("RGB")
def lpage():
    q=LT.resize((int(LT.width*900/LT.height),900),Image.LANCZOS);im=shadowed(q.width+20,920);ImageDraw.Draw(im).rectangle((30,30,30+q.width+20,950),fill="white");im.paste(q,(40,40));return np.array(im)
LP=lpage()
def crop_card(bx,w,title):
    c=LT.crop(bx);c=c.resize((w,int(c.height*w/c.width)),Image.LANCZOS);c=c.filter(ImageFilter.UnsharpMask(2,110,2))
    return box(w+40,c.height+110,lambda im,d,p:(txt(d,p+w/2+20,p+45,title,48,RED),im.paste(c,(p+20,p+90))))
STAMP=crop_card((225,1020,640,1180),780,"ઑફિસનો સિક્કો")
SUBJ=crop_card((90,380,735,428),1000,"અરજીનો વિષય")
INW=box(900,170,lambda im,d,p:txt(d,p+450,p+90,"ઇન્વર્ડ નં. 2052 • 29/12",80,"white",mw=840),1)
Q1=box(1050,150,lambda im,d,p:txt(d,p+525,p+78,"રસ્તાને બમ્પ ક્યારે મળશે?",76,DK,mw=990))
def LET(t,a,b):
    fr=WB.copy();pop(fr,LP,350,515,t-a)
    pop(fr,SUBJ,1270,420,t-a-.4 if t<B(53.4) else 0)
    pop(fr,STAMP,1270,500,t-B(53.4));(pop(fr,Q1,1270,820,t-B(57.4)) if t>=B(57.4) else pop(fr,INW,1270,820,t-B(54.6)))
    T.blit(fr,hd_l,0,0);return fr
hd_l=layer(lambda im,d:txt(d,1000,110,"અરજી નોંધાઈ ગઈ",92,DK,mw=780))
# numbers
def num2():
    N=layer(lambda im,d:txt(d,715,130,"આખા રાજકોટ શહેરના અકસ્માત",84,DK,mw=1330));NT=tag("સ્ત્રોત: ગુજરાત ફર્સ્ટ અહેવાલ • ઑગસ્ટ 2025 થી જુલાઈ 2026 • આ એક સ્થળના આંકડા નથી")
    P=[box(720,520,lambda im,d,p:(txt(d,p+360,p+440,l,70,"white" if h else DK),),h) for l,h in(("અકસ્માત",0),("મોત",1))]
    def f(t,a,b):
        fr=WB.copy();T.blit(fr,N,0,0,min(1,(t-a)/.25))
        for c,(v,tt),x,h in zip(P,((470,B(68.1)),(158,B(70.0))),(510,1410),(0,1)):
            pop(fr,c,x,570,t-a-.2)
            u=min(1,max(0,(t-tt)/1.0))
            if t>=tt:
                im=Image.new("RGBA",(700,330));d=ImageDraw.Draw(im);d.text((350,175),str(int(round(v*ease(u)))),font=F(230),fill="white" if h else RED,anchor="mm");T.blit(fr,np.array(im),x-350,330)
            else: pop(fr,EM[h],x,500,t-a-.3)
        T.blit(fr,NT,(W-NT.shape[1])//2,930);return fr
    return f
EM=[np.array(emoji("💥",210)),np.array(emoji("🕯️",210))]
NUM=num2()
AVG=multi(hd("સરેરાશ હિસાબ",RED),[(pan("📅","દર 2-3","દિવસે",0,620),B(72.2)),(pan("👨‍👩‍👧","1 પરિવાર","વિખાય છે",1,620),B(74.2))],tag("158 મોત ÷ 365 દિવસ, આખા શહેરની સરેરાશ"))
def seats():
    N=layer(lambda im,d:txt(d,715,130,"રાજકોટ મનપા, 2026 ચૂંટણી",88,DK,mw=1330));NT=tag("72 બેઠક: ભાજપ 65, કૉંગ્રેસ 7")
    ic=Image.new("RGBA",(W,H));
    def f(t,a,b):
        fr=WB.copy();T.blit(fr,N,0,0,min(1,(t-a)/.25));n=int(72*min(1,max(0,(t-a-.3)/1.8)))
        for i in range(n):
            x=150+(i%18)*92;y=300+(i//18)*110;c=(28,120,245) if i<65 else (60,150,40)
            cv2.circle(fr,(x+28,y+18),20,c,-1,cv2.LINE_AA);cv2.ellipse(fr,(x+28,y+82),(34,40),0,180,360,c,-1,cv2.LINE_AA)
        if B(80.0)<=t<B(82.0): pop(fr,Q2[0],960,830,t-B(80.0))
        if t>=B(82.0): pop(fr,Q2[1],960,830,t-B(82.0))
        T.blit(fr,NT,(W-NT.shape[1])//2,950);return fr
    return f
Q2=[box(1300,150,lambda im,d,p:txt(d,p+650,p+78,"બહુમતી ફુલ સ્પીડમાં!",84,DK)),box(1300,150,lambda im,d,p:txt(d,p+650,p+78,"કામની સ્પીડ ક્યાં અટકી?",84,"white"),1)]
SEAT=seats()
PRV=multi(hd("કહેવત છે..."),[(pan("💧","પાણી પહેલાં","પાળ બાંધવી",0,720),B(84.4)),(pan("📁","તંત્ર કહે:","પહેલાં ફાઈલ!",1,720),B(87.0))])
IRC=multi(hd("નિયમ શું કહે છે?",RED),[(pan("🔀","જંક્શન","બાજુના રસ્તે",0,520),B(90.3)),(pan("⚠️","ચેતવણી","બોર્ડ સાથે",0,520),B(94.4)),(pan("🚧","રોડ હમ્પ","ની જોગવાઈ",1,520),B(96.0))],tag("ઇન્ડિયન રોડ્સ કોંગ્રેસ, IRC 99-2018 • બસ રૂટ પર ભલામણ નથી"))
ASK=multi(hd("જવાબ આપો, સાહેબ!",RED),[(pan("🏛️","મેયર","ડૉ. નેહલ શુક્લ",0,560),B(98.0)),(pan("👷","સિટી એન્જિનિયર","સ્થળ તપાસ ક્યારે?",0,560),B(98.7)),(pan("👮","ટ્રાફિક પોલીસ","ઝડપ પર નજર કોની?",1,560),B(101.6))])
WHEN=multi(hd("તમે શું કહો છો?"),[(pan("🚧","બમ્પ પહેલાં","અકસ્માત અટકે",0,720),B(104.9)),(pan("🚑","કે અકસ્માત પછી?","કોમેન્ટમાં લખજો",1,720),B(106.6))])
fn=dict(MAP=MAP,JUNC=JUNC,BREAK=BREAK,SNG=SNG,MAN=MAN,LET=LET,NUM=NUM,AVG=AVG,SEAT=SEAT,PRV=PRV,IRC=IRC,ASK=ASK,WHEN=WHEN)
# photo scenes: (photo, a, b, cx0,cy0,z0, cx1,cy1,z1)
s=lambda a,b,k,p0,p1:("s",(k,p0,p1),a,b);g=lambda n,a,b:(n,None,a,b)
SA=[s(0,3.2,"r6",(.45,.5,1.0),(.55,.5,1.12)),s(3.2,6.9,"r9",(.6,.5,1.0),(.6,.55,1.18)),s(6.9,8.9,"r3",(.75,.45,1.2),(.82,.42,1.45)),s(8.9,AL,"r7",(.45,.5,1.05),(.5,.55,1.15))]
X=lambda a,b,k,p0,p1:s(B(a),B(b),k,p0,p1);G=lambda n,a,b:g(n,B(a),B(b))
SB=[G("MAP",V0,13.3),X(13.3,17.05,"r4",(.4,.5,1.0),(.6,.5,1.15)),G("JUNC",17.05,22.5),X(22.5,26.5,"r7",(.55,.5,1.2),(.45,.55,1.0)),G("SNG",26.5,32.45),
G("MAN",32.45,39.0),X(39.0,42.5,"r5",(.65,.55,1.3),(.4,.55,1.1)),G("BREAK",42.5,50.3),G("LET",50.3,59.55),X(59.55,62.15,"r8",(.45,.5,1.0),(.6,.5,1.25)),
G("NUM",62.15,71.7),G("AVG",71.7,75.8),G("SEAT",75.8,83.65),G("PRV",83.65,88.95),G("IRC",88.95,97.8),G("ASK",97.8,104.75),G("WHEN",104.75,108.75),X(108.75,VE,"r2",(.4,.5,1.0),(.55,.5,1.15))]
c=lambda a,b,l,p,q,chip=None:(a,b,C_(l,[(p,0),(q,1)],chip))
LA=[c(.05,3.3,"રસ્તો નવો... પણ ખતરો?","લક્ષ્મીનગર, ","રાજકોટ"),c(3.45,6.85,"“કોકનો જીવ જઈ શકે!”","અરજદારની ","ચેતવણી"),c(7.0,8.85,"તંત્ર કોની રાહ જુએ છે?","રાજકોટ ","મનપા?"),c(9.0,AL+1,"જુઓ પૂરો અહેવાલ","ભારત સેતુ ","ન્યૂઝ")]
cb=lambda a,b,l,p,q:c(B(a),B(b),l,p,q)
LB=[cb(13.5,16.9,"સ્ટેશન તરફનો નવો રોડ","લક્ષ્મીનગર અંડરબ્રિજથી ","ભક્તિનગર"),cb(22.8,26.4,"રસ્તા મળે, વાહનો મળે...","બસ, ","બ્રેક નથી મળતી!"),
cb(39.2,42.4,"“વાહનો પૂરઝડપે નીકળે છે”","અરજદારની ","રજૂઆત"),cb(59.7,62.1,"અસલી આંકડો હજી બાકી છે!","ધ્યાનથી ","સાંભળજો")]
def rep():
    f,g_=F(44,0),F(48);t="નયનભાઈ રાવરાણી, રાજકોટ જિલ્લા રિપોર્ટર";a=int(tl("અહેવાલ",f)+50);w=a+int(tl(t,g_)+60);h=112;p=30;im=shadowed(w,h,p,16);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),16,fill="white");d.rounded_rectangle((p,p,p+a,p+h),16,fill=RED);d.rectangle((p+a-18,p,p+a,p+h),fill=RED)
    d.text((p+a/2,p+h/2+3),"અહેવાલ",font=f,fill="white",anchor="mm");d.text((p+a+(w-a)/2,p+h/2+4),t,font=g_,fill=DK,anchor="mm");return np.array(im)
RP=rep();RT=B(108.8)
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L=L.crop(L.getbbox());L.thumbnail((640,470),Image.LANCZOS);y=50;e.paste(L,((W-L.width)//2,y),L);y+=L.height+60
    d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=110;f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=72;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm");d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()
def raw(sc,t):
    n,p,a,b=sc
    if n=="s":
        u=min(1,max(0,(t-a)/(b-a)));q=[p[1][i]+(p[2][i]-p[1][i])*u for i in range(3)];return T.fit(PH[p[0]],*q)
    return fn[n](t,a,b)
HDH=box(420,170,lambda im,d,p:(txt(d,p+210,p+62,"રાજકોટ",84,RED),txt(d,p+210,p+136,"લક્ષ્મીનગર, સેન્ટ્રલ ઝોન",34,GR,0,mw=380)))
def draw(fr,part,t,n):
    G_=t if part=="A" else AL+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G_)
    if n=="s":
        T.watermark(fr,G_)
        if part=="A" or t<RT: T.blit(fr,HDH,10,10)
    T.cards(fr,LA if part=="A" else LB,t)
    if part=="C" and t>=RT: i=ease((t-RT)/.35);T.blit(fr,RP,20-(1-i)*1300,20,i)
def play(S,part,sink):
    prev=None;i=0
    for sc in S:
        n=int(round(sc[3]*FPS))-i
        for j in range(n):
            t=i/FPS;fr=raw(sc,max(t,sc[2]))
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            if j==n-1: last=fr.copy()
            draw(fr,part,t,sc[0]);sink(fr);i+=1
        prev=last
def still(x):
    part,t=("A",x) if x<AL else ("C",x-AL)
    if part=="C" and t>=END+IN: return EC.copy()
    sc=[q for q in(SA if part=="A" else SB) if q[2]<=t<q[3]][0];fr=raw(sc,t);draw(fr,part,t,sc[0]);return fr
if __name__=="__main__":
    if STILL:
        r=[cv2.resize(still(x),(640,360),interpolation=cv2.INTER_AREA) for x in STILL]
        while len(r)%3: r.append(np.zeros_like(r[0]))
        cv2.imwrite("st.jpg",np.vstack([np.hstack(r[i:i+3]) for i in range(0,len(r),3)]));print(TOT);sys.exit()
    M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx()
    def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
    def fade(x,a=.01,b=.04):
        x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
    vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);O=AL
    put(vs(0,AL),0);put(vs(V0,VE),O)
    put(load(R+"assets/brand/redlogo.wav"),O+END+.05,.55)
    E0=O+END+IN;cv_=load(R+"assets/brand/closing_voice.wav");rms=lambda x:np.sqrt((x**2).mean());put(cv_,E0,rms(vs(V0,VE))/rms(cv_));put(S["ding"],E0+1.2,.6)
    put(fade(bed(AL),.2,.3),0);put(fade(bed(END),.4,.6),O);put(S["stamp"],.1,.9)
    for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
    for a,_,_ in LB: put(S["whoosh"],O+a,.8);put(S["ding"],O+a+.28,.6)
    for v in(11.3,29.4,36.3,37.4,46.2,53.4,54.6,57.4,68.1,70.0,72.2,74.2,80.0,82.0,84.4,87.0,92.6,94.4,96.0,98.0,98.7,101.6,104.9,106.6): put(S["whoosh"],O+B(v)-.1,.5);put(S["stamp"],O+B(v)+.1,.5)
    put(S["whoosh"],O+RT);M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix.wav"],input=M.tobytes())
    out=f"1_YouTube_Long_{NAME}_16x9.mp4"
    e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i","mix.wav","-c:v","libx264","-preset","veryfast","-crf","21","-maxrate","5M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
    w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
    play(SA,"A",w);play(SB,"C",w)
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H},tpad=stop_mode=clone:stop_duration=1","-frames:v",str(int(round(IN*30))),"-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
    for _ in range(int(5.3*FPS)): w(EC)
    e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,round(TOT,2))
