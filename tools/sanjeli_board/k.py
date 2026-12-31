# Sanjeli (Dahod) wrong signboard story: 16:9 long video. python3 k.py [preview seconds...]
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
STILL=[float(x) for x in sys.argv[1:]];T=Theme(False,"સંજેલી, દાહોદ");W,H=T.W,T.H;T.SX,T.SY=1422,8
NAME="Sanjeli_Board"
AL,IN,V0,VE=5.75,4.3,5.9,90.2
B=lambda v:v-V0
END=VE-V0;TOT=AL+END+IN+5.3
def _wm(fr,G):
    w=T.wm.shape[1];P=[(50,330),(W-w-50,420),(50,520),(W-w-50,620)];k=G%5;x,y=P[int(G//5)%4];T.blit(fr,T.wm,x,y,.8*min(1,k/.4,(5-k)/.4))
T.watermark=_wm
C_=T.card;WB=np.dstack([np.repeat(np.linspace(255,226,H)[:,None],W,1).astype(np.uint8)]*3)
PH={k:cv2.imread(f"{k}.jpg") for k in("p1","p2","p3","p4")}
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
MapScene.PIN=(1262,392);MS=MapScene(T)
KL=box(560,170,lambda im,d,p:(txt(d,p+280,p+62,"સંજેલી",96,RED),txt(d,p+280,p+136,"દાહોદ જિલ્લો, કોટા પંચાયત સામે",40,GR,0)))
def MAP(t,a,b): fr=MS.frame(t,a-.3,b);pop(fr,KL,W/2-520,H*.46-60,t-a-.6);return fr


# ---- video clips (portrait phone video, centred on a blurred copy) ----
_C={}
def clip(start,dur,speed):
    k=(start,dur,speed)
    if k not in _C: _C[k]=list(frames("v.mp4",start,int(dur*30)+8,speed))
    return _C[k]
def portrait(src):
    h,w=src.shape[:2];bg=cv2.resize(src[int(h*.3):int(h*.3)+int(w*9/16)],(240,135));bg=cv2.GaussianBlur(bg,(0,0),3);fr=cv2.convertScaleAbs(cv2.resize(bg,(W,H),interpolation=cv2.INTER_CUBIC),alpha=.55)
    nw=int(w*H/h);q=cv2.resize(src,(nw,H),interpolation=cv2.INTER_CUBIC);q=cv2.addWeighted(q,1.35,cv2.GaussianBlur(q,(0,0),2),-.35,0);x=(W-nw)//2;fr[:,x-6:x]=255;fr[:,x+nw:x+nw+6]=255;fr[:,x:x+nw]=q;return fr
SIDE1=box(520,230,lambda im,d,p:(txt(d,p+260,p+75,"સામે શું છે?",70,RED),txt(d,p+260,p+165,"નજર ડાબે...",54,DK,0)))
SIDE2=box(520,230,lambda im,d,p:(txt(d,p+260,p+75,"કાર ધોવાનો",70,RED),txt(d,p+260,p+165,"ઓટલો અને ખેતર!",56,DK)))
def vid(start,speed,side=None,sd=0):
    def f(t,a,b):
        L=clip(start,b-a,speed);i=min(len(L)-1,max(0,int((t-a)*30)));fr=portrait(L[i])
        if side is not None: pop(fr,side,330,520,t-a-.3)
        return fr
    return f
# ---- the signboard, drawn large ----
def arrowimg(d,x,y,left,c):
    if left: d.line((x+50,y,x-30,y),fill=c,width=20);d.polygon([(x-55,y),(x-18,y-34),(x-18,y+34)],fill=c)
    else: d.line((x,y+48,x,y-28),fill=c,width=20);d.polygon([(x,y-55),(x-34,y-18),(x+34,y-18)],fill=c)
def board(k):
    im=Image.new("RGBA",(960,780));d=ImageDraw.Draw(im)
    for i,(name,left) in enumerate((("સંતરામપુર",0),("ગોઠીબ, બટકવાડા",0),("નેનકી, વાણીયા ઘાટી",1))):
        y=20+i*250;hot=(k==i) or (k==3 and i==2);red=(k==3 and i==2)
        d.rounded_rectangle((20,y,940,y+230),18,fill=RED if red else ((255,236,150) if hot else (255,255,255)),outline=(20,20,20),width=10)
        c=(255,255,255) if red else (25,25,25);arrowimg(d,130,y+115,left,c);txt(d,585,y+118,name,92,c,mw=680)
    return np.array(im)
BD=[board(k) for k in(0,1,2,3)];BH=layer(lambda im,d:(txt(d,400,420,"બોર્ડ પર",110,DK),txt(d,400,560,"લખ્યું છે",110,RED)))
def BOARD(t,a,b):
    fr=WB.copy();T.blit(fr,BH,0,0,min(1,(t-a)/.3));k=3 if t>=17.7 else 2 if t>=16.0 else 1 if t>=14.0 else 0
    pop(fr,cv2.resize(BD[k],None,fx=.85,fy=.85,interpolation=cv2.INTER_AREA),1140,635,t-a);return fr
# ---- "1 km away" explanatory graphic ----
def kmbg():
    im=Image.new("RGB",(W,H),(232,233,236));d=ImageDraw.Draw(im);road=(78,80,88)
    d.rectangle((0,560,W,740),fill=road)
    for x in range(20,W,110): d.rectangle((x,646,x+60,654),fill="white")
    d.rectangle((1180,230,1320,560),fill=road)
    for y in range(250,540,90): d.rectangle((1246,y,1254,y+50),fill="white")
    return np.array(im)[...,::-1].copy()
KM=kmbg()
KH=layer(lambda im,d:txt(d,715,120,"સાચો રસ્તો ક્યાં છે?",100,DK,mw=1320))
K1=box(520,200,lambda im,d,p:(txt(d,p+260,p+65,"બોર્ડ અહીં",76,"white"),txt(d,p+260,p+148,"કોટા પંચાયત સામે",42,"white",0)),1)
K2=box(560,160,lambda im,d,p:(txt(d,p+280,p+55,"સાચો રસ્તો",68,(20,110,40)),txt(d,p+280,p+122,"નેનકી, વાણીયા ઘાટી",42,DK,0)))
K3=box(520,130,lambda im,d,p:txt(d,p+260,p+68,"આશરે 1 કિ.મી.",72,DK))
KN=tag("સમજૂતી માટેનો ગ્રાફિક, દિશા અને માપ મુજબ નથી")
def pin(fr,x,y,c):
    cv2.fillPoly(fr,[np.array([[x-30,y-45],[x+30,y-45],[x,y]],np.int32)],c,cv2.LINE_AA);cv2.circle(fr,(x,y-62),35,c,-1,cv2.LINE_AA);cv2.circle(fr,(x,y-62),14,(255,255,255),-1,cv2.LINE_AA)
def KMS(t,a,b):
    fr=KM.copy();T.blit(fr,KH,0,0);u=t-a
    pin(fr,330,570,(28,14,178));pop(fr,K1,340,390,u)
    g=ease((u-1.0)/2.6)
    for x in range(330,int(330+920*g),52): cv2.circle(fr,(x,775),10,(20,150,240),-1,cv2.LINE_AA)
    if g>.02: cv2.circle(fr,(int(330+920*g),700),22,(0,200,255),-1,cv2.LINE_AA)
    pop(fr,K3,790,870,u-2.0)
    if g>.98: pin(fr,1250,300,(40,130,30))
    pop(fr,K2,900,400,u-3.4);T.blit(fr,KN,1250,950);return fr
# ---- confused driver ----
CQ=[np.array(emoji(e,s)) for e,s in(("❓",150),("🚗",220),("🤷",220))]
CB=box(1000,150,lambda im,d,p:txt(d,p+500,p+78,"નેનકી કઈ બાજુ, ભાઈ?",80,DK,mw=950))
def CONF(t,a,b):
    fr=T.fit(PH["p3"],.45,.6,1.0+.1*(t-a)/(b-a),1)
    for i,(x,y) in enumerate(((330,330),(1300,360),(1650,500))): pop(fr,CQ[0],x,y+24*math.sin(t*6+i*2),t-a-.3-i*.35)
    pop(fr,CQ[1],330,640,t-a-.2);pop(fr,CQ[2],1600,700,t-a-.5);pop(fr,CB,960,180,t-a-.8);return fr
PRV=multi(hd("કહેવત બદલાઈ ગઈ!",RED),[(pan("📖","પૂછતાં પૂછતાં","પંડિત થવાય",0,720),37.3),(pan("🪧","બોર્ડ વાંચતાં વાંચતાં","ભૂલા પડાય!",1,720),41.0)])
SONG=[box(1500,170,lambda im,d,p:txt(d,p+750,p+88,s_,86,"white" if h else DK,mw=1420),h) for s_,h in(("ડાબે વળો, ભાઈ ડાબે વળો,",0),("રસ્તો ન મળે તો ગાડી ધોઈ લો!",1))]
NOTES=[np.array(emoji("🎵",130)),np.array(emoji("🚗",180)),np.array(emoji("🚿",170))]
def SNG(t,a,b):
    fr=WB.copy()
    for i,(e,x) in enumerate(zip(NOTES,(330,830,1280))): pop(fr,e,x,280+30*math.sin(t*7+i*2),t-a-i*.25)
    pop(fr,SONG[0],960,560,t-a);pop(fr,SONG[1],960,800,t-47.9);return fr
def person(f,name,r1,r2):
    p=Image.open(f).convert("RGB").resize((470,470),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,80,2));m=Image.new("L",(470,470));ImageDraw.Draw(m).ellipse((0,0,469,469),fill=255)
    im,d,pd=base(700,780);d.ellipse((pd+105,pd+35,pd+595,pd+525),fill=RED);im.paste(p,(pd+115,pd+45),m)
    txt(d,pd+350,pd+600,name,62,RED,mw=650);txt(d,pd+350,pd+678,r1,46,DK,0,mw=650);txt(d,pd+350,pd+736,r2,42,GR,0,mw=650);return np.array(im)
KT=person("m129.webp","રમેશભાઈ કટારા","ધારાસભ્ય, ફતેપુરા","રાજ્યમંત્રી, ગુજરાત સરકાર")
CM=person("m41.webp","ભૂપેન્દ્ર પટેલ","મુખ્યમંત્રી, ગુજરાત","માર્ગ-મકાન વિભાગ")
def who(card,head,cards):
    def f(t,a,b):
        fr=WB.copy();pop(fr,card,390,560,t-a);T.blit(fr,head,0,0,min(1,(t-a)/.3))
        for im_,tt,y in cards: pop(fr,im_,1370,y,t-tt)
        return fr
    return f
def hd2(s_,c=DK): return layer(lambda im,d:txt(d,1060,170,s_,86,c,mw=660))
def inf(a_,b_,hot=0): return box(800,200,lambda im,d,p:(txt(d,p+400,p+68,a_,66,"white" if hot else DK,mw=750),txt(d,p+400,p+148,b_,50,"white" if hot else GR,0,mw=750)),hot)
MLA=who(KT,hd2("આ વિસ્તાર કોનો?"),[(inf("ફતેપુરા વિધાનસભા","સંજેલી વિસ્તાર આ બેઠકમાં"),54.0,480),(inf("ધારાસભ્ય પોતે મંત્રી!","રમેશભાઈ કટારા",1),58.3,740)])
RB=who(CM,hd2("રસ્તા ખાતું કોની પાસે?",RED),[(inf("માર્ગ અને મકાન","વિભાગ"),61.0,480),(inf("ખુદ મુખ્યમંત્રી પાસે!","ભૂપેન્દ્ર પટેલ",1),63.1,740)])
def money():
    H1=layer(lambda im,d:(txt(d,715,130,"ડિસેમ્બર 2026ની મંજૂરી",92,DK,mw=1320),txt(d,960,330,"દાહોદ અને ગરબાડા તાલુકા",70,GR,0)))
    MN=tag("સ્ત્રોત: ધ હન્સ ઇન્ડિયા, 24 ડિસેમ્બર 2026 • રસ્તા-પુલનાં 62 કામ");CAP=box(900,150,lambda im,d,p:txt(d,p+450,p+78,"રસ્તા અને પુલનાં કામ મંજૂર",66,"white",mw=850),1)
    def f(t,a,b):
        fr=WB.copy();T.blit(fr,H1,0,0,min(1,(t-a)/.3));u=min(1,max(0,(t-66.6)/1.6))
        if t>=66.6:
            im=Image.new("RGBA",(1600,330));d=ImageDraw.Draw(im);d.text((800,175),f"₹{133.54*ease(u):.2f} કરોડ",font=F(210),fill=RED,anchor="mm");T.blit(fr,np.array(im),160,420)
        else:
            for i,x in enumerate((640,960,1280)): pop(fr,MON[i],x,580,t-a-.2-i*.2)
        pop(fr,CAP,960,830,t-70.0);T.blit(fr,MN,(W-MN.shape[1])//2,950);return fr
    return f
MON=[np.array(emoji(e,210)) for e in("🛣️","🌉","💰")];MNY=money()
DM=multi(hd("લોકોની માંગ",RED),[(pan("🪧","બોર્ડ","અહીંથી હટાવી",0,720),78.6),(pan("✅","સાચા વળાંક પર","લગાવો!",1,720),79.8)])
def small(f,name,role):
    p=Image.open(f).convert("RGB").resize((330,330),Image.LANCZOS);m=Image.new("L",(330,330));ImageDraw.Draw(m).ellipse((0,0,329,329),fill=255)
    im,d,pd=base(520,540);d.ellipse((pd+85,pd+25,pd+435,pd+375),fill=RED);im.paste(p,(pd+95,pd+35),m);txt(d,pd+260,pd+430,name,52,RED,mw=480);txt(d,pd+260,pd+495,role,36,DK,0,mw=480);return np.array(im)
S1=small("m129.webp","રમેશભાઈ કટારા","રાજ્યમંત્રી");S2=small("m41.webp","ભૂપેન્દ્ર પટેલ","મુખ્યમંત્રી")
QB=box(1500,150,lambda im,d,p:txt(d,p+750,p+78,"બોર્ડ લગાવતાં પહેલાં રસ્તો જોયો હતો?",74,"white",mw=1420),1)
QH=layer(lambda im,d:txt(d,715,120,"જવાબ આપો, સાહેબ!",100,RED,mw=1320))
def ASK(t,a,b):
    fr=WB.copy();T.blit(fr,QH,0,0);pop(fr,S1,610,510,t-81.9);pop(fr,S2,1310,510,t-82.6);pop(fr,QB,960,860,t-84.0);return fr
CM1=box(1500,170,lambda im,d,p:txt(d,p+750,p+88,"તમારે ત્યાં આવું બોર્ડ ક્યાં છે?",92,DK,mw=1420))
CM2=box(820,130,lambda im,d,p:txt(d,p+410,p+68,"કોમેન્ટમાં લખજો",72,"white"),1)
def COM(t,a,b):
    fr=T.fit(PH["p1"],.45,.62,1.0+.12*(t-a)/(b-a),1);pop(fr,CM1,960,760,t-a);pop(fr,CM2,960,930,t-a-.6);pop(fr,CQ[0],1700,200,t-a-.8);return fr
fn=dict(MAP=MAP,BOARD=BOARD,VA=vid(3.0,1.0,SIDE1),VB=vid(6.0,.55,SIDE2),KMS=KMS,CONF=CONF,PRV=PRV,SNG=SNG,MLA=MLA,RB=RB,MNY=MNY,DM=DM,ASK=ASK,COM=COM,VH=vid(0.0,1.0),VP=vid(5.0,.8))
s=lambda a,b,k,p0,p1:("s",(k,p0,p1),a,b);g=lambda n,a,b:(n,None,a,b)
SA=[s(0,1.9,"p2",(.42,.66,1.0),(.42,.66,1.25)),g("VP",1.9,4.2),s(4.2,AL,"p3",(.45,.65,1.3),(.45,.65,1.05))]
X=lambda a,b,k,p0,p1:s(B(a),B(b),k,p0,p1)
def G(n,a,b):
    f=fn[n];fn[n+"_"]=lambda t,a_,b_:f(t+V0,a,b) ;return g(n+"_",B(a),B(b))
SB=[G("MAP",V0,7.8),X(7.8,12.5,"p2",(.42,.66,1.0),(.4,.66,1.3)),G("BOARD",12.5,19.85),G("VA",19.85,23.2),G("VB",23.2,27.95),G("KMS",27.95,33.8),G("CONF",33.8,37.2),
G("PRV",37.2,44.6),G("SNG",44.6,51.15),X(51.15,53.45,"p4",(.55,.62,1.0),(.55,.62,1.3)),G("MLA",53.45,60.3),G("RB",60.3,64.65),G("MNY",64.65,72.4),
X(72.4,78.35,"p1",(.55,.6,1.0),(.45,.62,1.3)),G("DM",78.35,81.65),G("ASK",81.65,87.0),G("COM",87.0,VE)]
c=lambda a,b,l,p,q,chip=None:(a,b,C_(l,[(p,0),(q,1)],chip))
LA=[c(.05,4.1,"રસ્તો ક્યાં ગયો?","સંજેલી, ","દાહોદ"),c(4.2,AL+1,"જુઓ પૂરો અહેવાલ","ભારત સેતુ ","ન્યૂઝ")]
cb=lambda a,b,l,p,q:c(B(a),B(b),l,p,q)
LB=[cb(8.1,12.4,"નવું ચકચકાટ બોર્ડ!","કોટા પંચાયત ","સામે"),cb(51.3,53.4,"અસલી વાત હજી બાકી!","ધ્યાનથી ","સાંભળજો"),cb(72.7,78.2,"કરોડોના રસ્તા સારી વાત...","પણ બોર્ડ તો ","સાચું લગાવો!")]
def rep():
    f,g_=F(44,0),F(48);t="ભારત સેતુ ન્યૂઝ ડેસ્ક";a=int(tl("અહેવાલ",f)+50);w=a+int(tl(t,g_)+60);h=112;p=30;im=shadowed(w,h,p,16);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),16,fill="white");d.rounded_rectangle((p,p,p+a,p+h),16,fill=RED);d.rectangle((p+a-18,p,p+a,p+h),fill=RED)
    d.text((p+a/2,p+h/2+3),"અહેવાલ",font=f,fill="white",anchor="mm");d.text((p+a+(w-a)/2,p+h/2+4),t,font=g_,fill=DK,anchor="mm");return np.array(im)
RP=rep();RT=B(87.0)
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
HDH=box(420,170,lambda im,d,p:(txt(d,p+210,p+62,"સંજેલી",84,RED),txt(d,p+210,p+136,"તા. સંજેલી, જિ. દાહોદ",34,GR,0,mw=380)))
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
    for v in(12.7,14.0,16.0,17.7,29.0,31.4,34.1,37.3,41.0,44.6,47.9,54.0,58.3,61.0,63.1,66.6,70.0,78.6,79.8,81.9,82.6,84.0,87.0,87.6): put(S["whoosh"],O+B(v)-.1,.5);put(S["stamp"],O+B(v)+.1,.45)
    put(S["whoosh"],O+RT);M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix.wav"],input=M.tobytes())
    out=f"1_YouTube_Long_{NAME}_16x9.mp4"
    e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i","mix.wav","-c:v","libx264","-preset","veryfast","-crf","21","-maxrate","5M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
    w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
    play(SA,"A",w);play(SB,"C",w)
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H},tpad=stop_mode=clone:stop_duration=1","-frames:v",str(int(round(IN*30))),"-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
    for _ in range(int(5.3*FPS)): w(EC)
    e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,round(TOT,2))
