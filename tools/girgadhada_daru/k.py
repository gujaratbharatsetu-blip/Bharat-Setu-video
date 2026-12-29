# Gir Gadhada liquor car (Jhankhiya checkpost), 29 Dec 2026: 16:9 long video. python3 k.py [preview seconds]
# Needs voice.wav (bash ../voice_clean.sh voice.mp3 voice.wav), a.mp4 (reporter's clip, 720x1280) and team_photo.jpg (police photo)
# Law part: court photos full screen with one medium card at a time (owner's rule, 29 Dec 2026)
import sys,os,math
from PIL import Image,ImageDraw,ImageFilter,ImageOps
import numpy as np
import jb
def lg(w):
    L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L=L.crop(L.getbbox());L=L.resize((w,int(L.height*w/L.width)),Image.LANCZOS)
    im=Image.new("RGBA",(L.width+24,L.height+24));s=Image.new("RGBA",im.size);s.paste((0,0,0,130),(12,15),L.getchannel("A"));im=Image.alpha_composite(s.filter(ImageFilter.GaussianBlur(5)),im);im.alpha_composite(L,(12,12));return [np.array(im)]
R=jb.R;jb.santa=lg
from gfx import *
STILL=[float(x) for x in sys.argv[1:]];T=Theme(False,"ગીરગઢડા, જિ. ગીર સોમનાથ");W,H=T.W,T.H;PH=H-T.bh;C_=T.card
AL,IN,V0,VE=9.5,4.3,9.83,97.75;B=lambda v:v-V0;END=B(VE);TOT=AL+IN+END+5.3
sharp=lambda q,a=.4:cv2.addWeighted(q,1+a,cv2.GaussianBlur(q,(0,0),2.5),-a,0)
def win(f,w,h,cx,cy,z):
    fh,fw=f.shape[:2];cw=fw/z;ch=cw*h/w
    if ch>fh: ch=fh;cw=ch*w/h
    x=np.clip(cx-cw/2,0,fw-cw);y=np.clip(cy-ch/2,0,fh-ch);k=w/cw;return sharp(cv2.warpAffine(f,np.float32([[k,0,-x*k],[0,k,-y*k]]),(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),.5),(x,y,k)
def txt(d,x,y,s,z,c=DK,b=1,an="mm",mw=None):
    f=F(z,b)
    while mw and d.textlength(s,f)>mw: f=F(f.size-2,b)
    d.text((x,y),s,font=f,fill=c,anchor=an)
def layer(fn): im=Image.new("RGBA",(W,H));fn(im,ImageDraw.Draw(im));return np.array(im)
def pop(fr,a,cx,cy,u):
    if u<=0:return
    z=ease(u/.3)*(1+.12*math.sin(min(1,u/.3)*math.pi));q=cv2.resize(a,None,fx=max(.05,z),fy=max(.05,z),interpolation=cv2.INTER_AREA) if u<.32 else a;T.blit(fr,q,cx-q.shape[1]/2,cy-q.shape[0]/2,min(1,u/.15))
def slide(fr,a,cy,u):
    """card rising into the lower part of the frame"""
    if u<=0:return
    i=ease(u/.3);T.blit(fr,a,(W-a.shape[1])/2,cy-a.shape[0]/2+(1-i)*70,i)
def box(w,h,fn,hot=0):
    im,d,p=base(w,h)
    if hot: d.rounded_rectangle((p,p,p+w,p+h),22,fill=RED)
    else: d.rounded_rectangle((p,p,p+20,p+h),9,fill=RED)
    fn(im,d,p);return np.array(im)
def pan(e,a_,b_,hot=0,w=640,h=600): return box(w,h,lambda im,d,p:(im.alpha_composite(emoji(e,220),(int(p+w/2-110),p+45)),txt(d,p+w/2,p+375,a_,88,"white" if hot else DK,mw=w-60),txt(d,p+w/2,p+500,b_,72,"white" if hot else GR,0,mw=w-60)),hot)
hd=lambda s,c=DK:layer(lambda im,d:txt(d,960,110,s,110,c,mw=1500))
def tag(t):
    f=F(30,0);w=int(tl(t,f))+36;im=Image.new("RGBA",(w,50));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,49),9,fill=(25,25,30,205));d.text((w/2,27),t,font=f,fill="white",anchor="mm");return np.array(im)
def bgr(p,box_=None):
    p=ImageOps.exif_transpose(Image.open(p)).convert("RGB");return np.array(p.crop(box_) if box_ else p)[...,::-1].copy()
TM=bgr("team_photo.jpg")                                   # 1280x1252 police photo
CB=cv2.resize(bgr(R+"assets/places/gujarat/court_building_lawn_from_owner.jpg"),None,fx=3,fy=3,interpolation=cv2.INTER_LANCZOS4)
C2=bgr(R+"assets/stock/manthan_bhakti/court2_Michael_D_Beckwith.jpg");C8=bgr(R+"assets/stock/manthan_bhakti/court8_Dragon_White_Munthe.jpg");GV=bgr(R+"assets/stock/unsplash/gavel.jpg")
def wash(a,al=.80):
    q=cv2.GaussianBlur(cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA),(0,0),14);return cv2.addWeighted(q,1-al,np.full_like(q,255),al,0)
BXB=wash(TM[430:1107,0:1280]);WT=lambda:BXB.copy()
BAR=np.full((H-PH,W,3),255,np.uint8)
def photo(img,p0,p1,mute=0):
    """full-screen still with a slow move: p=(cx,cy,zoom)"""
    def f(t,a,b):
        u=min(1,max(0,(t-a)/(b-a)));u=u*u*(3-2*u);c=[p0[i]+(p1[i]-p0[i])*u for i in range(3)];q=win(img,W,PH,*c)[0]
        if mute: q=cv2.addWeighted(q,.5,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.5,-6)
        return np.vstack([q,BAR])
    return f
MapScene.PIN=(607,912);MS=MapScene(T);GT=tag("ગ્રાફિક્સ");SYM=tag("પ્રતીકાત્મક તસવીર");PJ=tag("પોલીસના જણાવ્યા મુજબ")
KL=box(640,190,lambda im,d,p:(txt(d,p+330,p+72,"ગીરગઢડા",116,RED,mw=580),txt(d,p+330,p+155,"જિલ્લો ગીર સોમનાથ",46,GR,0)))
def MAP(t,a,b): fr=MS.frame(t,a-.4,b);pop(fr,KL,W/2-470,H*.46-20,t-a-.3);return fr
em=lambda c,s:np.array(emoji(c,s))
_nc={}
def numi(s,z,c):
    if (s,z,c) not in _nc:
        w=int(tl(s,F(z)))+60;im=Image.new("RGBA",(w,int(z*1.5)));txt(ImageDraw.Draw(im),w/2,z*.75,s,z,c);_nc[s,z,c]=np.array(im)
    return _nc[s,z,c]
def inr(n):
    x=str(int(n));return x if len(x)<4 else x[:-3]+","+x[-3:] if len(x)<6 else x[:-5]+","+x[-5:-3]+","+x[-3:]
def roll(t,a,b,n): u=float(np.clip((t-a)/(b-a),0,1));return inr(round(n*(1-(1-u)**3)))
NB=box(720,230,lambda im,d,p:None);NBR=box(720,230,lambda im,d,p:None,1)
def nbox(fr,cx,cy,n,lab,u,hot=0):
    if u<=0:return
    i=ease(u/.3);T.blit(fr,NBR if hot else NB,cx-390,cy-145+(1-i)*60,i);c="white" if hot else RED;a=numi(n,118,c);T.blit(fr,a,cx-a.shape[1]//2,cy-122+(1-i)*60,i);l=numi(lab,54,"white" if hot else DK);T.blit(fr,l,cx-l.shape[1]//2,cy+30+(1-i)*60,i)
# ---------- medium cards for the lower part of the frame (one figure at a time)
def lawcard(chip,big,small,hot=0,w=1240,h=300):
    def fn(im,d,p):
        f=F(40,0);cw=int(tl(chip,f))+50;d.rounded_rectangle((p+50,p+26,p+50+cw,p+90),14,fill="white" if hot else RED);d.text((p+50+cw/2,p+60),chip,font=f,fill=RED if hot else "white",anchor="mm")
        txt(d,p+w/2+10,p+166,big,128,"white" if hot else RED,mw=w-90);txt(d,p+w/2+10,p+256,small,50,"white" if hot else GR,0,mw=w-90)
    return box(w,h,fn,hot)
def itemcard(e,lab,val,hot=0,w=1240,h=210): return box(w,h,lambda im,d,p:(im.alpha_composite(emoji(e,130),(p+56,p+40)),txt(d,p+230,p+h/2+6,lab,84,"white" if hot else DK,an="lm"),txt(d,p+w-50,p+h/2+6,val,124,"white" if hot else RED,an="rm")),hot)
CY=PH-190                                                   # centre of the lower cards
L0=lawcard("પ્રોહિબિશન એક્ટ","કાયદો કડક છે","ગુજરાત નશાબંધી કાયદો")
L1=lawcard("કલમ 65","10 વર્ષ સુધીની જેલ","દારૂની હેરાફેરી અને કબજા માટે");L2=lawcard("કલમ 65","₹5 લાખ સુધીનો દંડ","જેલની સાથે દંડ પણ",1)
L3=lawcard("કલમ 119","બિનજામીનપાત્ર ગુનો","કલમ 65નો ગુનો");L4=lawcard("કલમ 98(2)","કાર પણ જપ્ત!","દારૂ 20 લિટરથી વધુ હોય તો");L5=lawcard("કલમ 98(2)","ચુકાદા પહેલાં હરાજી","2024ના સુધારા મુજબ થઈ શકે",1)
def law(img,p0,p1,cards,sym=1):
    g=photo(img,p0,p1)
    def f(t,a,b):
        fr=g(t,a,b)
        if sym: T.blit(fr,SYM,30,PH-70)
        k=[c for c in cards if t>=B(c[1])-.05]
        if k: slide(fr,k[-1][0],CY,t-B(k[-1][1])+.05)
        return fr
    return f
LAW0=law(CB,(960,640,1.0),(960,600,1.12),[(L0,35.07)]);LAW1=law(C2,(1100,436,1.0),(1100,400,1.18),[(L1,36.5),(L2,39.15)])
LAW2=law(C8,(1100,700,1.05),(1100,640,1.25),[(L3,41.3)]);LAW4=law(GV,(1150,680,1.05),(1250,700,1.3),[(L5,46.55)])
# the car in the reporter's own clip, with the section card
def CAR(fs,t,a,b):
    u=(t-a)/(b-a);fr=np.vstack([win(fs,W,PH,495,585,1.45+.2*u)[0],BAR]);slide(fr,L4,CY,t-B(43.0));return fr
# ---------- the account
TOTB=box(1240,270,lambda im,d,p:txt(d,p+630,p+62,"કુલ મુદ્દામાલ",62,GR,0))
I_CAR,I_MOB=itemcard("🚗","કાર","₹50,000"),itemcard("📱","મોબાઈલ","₹60,000")
I_D0,I_D1=itemcard("🍾","અને દારૂ?","₹ ?"),itemcard("🍾","દારૂ ફક્ત","₹26,520",1)
I_L=lawcard("હિસાબ","150 બોટલ = 27 લિટર","180 ML × 150 બોટલ")
P_W=photo(TM,(640,600,1.0),(640,620,1.14));P_CAR=photo(TM,(950,760,1.7),(960,760,1.95));P_ACC=photo(TM,(500,800,2.0),(495,770,2.35));P_BAG=photo(TM,(430,940,2.2),(440,960,2.7));P_SIGN=photo(TM,(750,200,1.55),(750,160,1.72))
def TOTAL(t,a,b):
    fr=P_W(t,a,b);u=t-B(50.2)
    if u>0:
        slide(fr,TOTB,CY-20,u);i=ease(u/.3);q=numi("₹"+roll(t,B(50.85),B(52.5),136520),150,RED);T.blit(fr,q,W/2+10-q.shape[1]/2,CY-70+(1-i)*70,i)
    return fr
def item(pf,c,s):
    def f(t,a,b): fr=pf(t,a,b);slide(fr,c,CY,t-B(s));return fr
    return f
MCAR=item(P_CAR,I_CAR,53.95);MMOB=item(P_ACC,I_MOB,55.72);MLIT=item(P_BAG,I_L,64.72)
def MDAR(t,a,b):
    fr=P_BAG(t,a,b)
    if t<B(58.0): slide(fr,I_D0,CY,t-B(57.2))
    else: T.blit(fr,I_D0,(W-I_D0.shape[1])/2,CY-I_D0.shape[0]/2,max(0,1-(t-B(58.0))/.15));pop(fr,I_D1,W/2,CY,t-B(58.0))
    return fr
def multi(head,its,note=None,w=640):
    n=len(its);X=[540,1380] if n==2 else [330,960,1590]
    def f(t,a,b):
        fr=WT();T.blit(fr,head,0,0,min(1,(t-a)/.25))
        for x,(q,s) in zip(X,its): pop(fr,q,x,565,t-s)
        if note is not None: T.blit(fr,note,(W-note.shape[1])//2,925,ease((t-a-.3)/.3))
        return fr
    return f
CMP=multi(hd("મુદ્દામાલમાં સૌથી મોંઘું શું?"),[(pan("🚗","₹50,000","કાર",0,560),B(60.45)),(pan("📱","₹60,000","સૌથી મોંઘો!",1,560),B(61.5)),(pan("🍾","₹26,520","સૌથી સસ્તો દારૂ",0,560),B(63.1))])
KH1=multi(hd("કહેવત હતી..."),[(pan("⛰️","ખોદ્યો","ડુંગર"),B(68.7)),(pan("🐭","નીકળ્યો","ઉંદર!"),B(69.6))])
KH2=multi(hd("ગીરગઢડાની નવી કહેવત!",RED),[(pan("🌙","કરી","કોમ્બિંગ નાઈટ"),B(71.15)),(pan("🍾","નીકળ્યાં","150 ક્વાર્ટર!",1),B(72.4))])
def BOT(t,a,b):
    fr=P_BAG(t,a,b);nbox(fr,430,180,"180 ML","વિદેશી દારૂ",t-B(19.0));nbox(fr,1230,180,roll(t,B(20.4),B(21.6),150),"સીલબંધ બોટલ",t-B(20.35),1);return fr
def ACC(t,a,b): fr=P_ACC(t,a,b);T.blit(fr,PJ,30,30,ease((t-a)/.3));return fr
# ---------- who sent it
def face(): return Image.fromarray(cv2.resize(TM[664:824,398:558],(300,300),interpolation=cv2.INTER_CUBIC)[...,::-1])
def node(img,s,hot):
    w,h=500,560;im,d,p=base(w,h)
    if hot: d.rounded_rectangle((p,p,p+w,p+h),22,fill=RED)
    if img: m=Image.new("L",(900,900));ImageDraw.Draw(m).ellipse((0,0,899,899),fill=255);im.paste(img,(p+100,p+50),m.resize((300,300),Image.LANCZOS))
    else: d.ellipse((p+100,p+50,p+400,p+350),fill="white");txt(d,p+250,p+205,"?",280,RED)
    txt(d,p+250,p+425,s,72,"white" if hot else DK,mw=450);txt(d,p+250,p+505,"નામ નથી!" if hot else "પકડાયો",58,"white" if hot else GR,0);return np.array(im)
N1,N2,N3=node(None,"દારૂ આપનાર",1),node(face(),"લઈ જનાર",0),node(None,"દારૂ મંગાવનાર",1);CHH=hd("પ્રેસનોટમાં આ બે નામ નથી!",RED)
def CHAIN(t,a,b):
    fr=WT();T.blit(fr,CHH,0,0,min(1,(t-a)/.2))
    for x,s in((620,77.9),(1230,79.4)):
        if t>B(s): cv2.arrowedLine(fr,(x,560),(x+75,560),(28,14,178),16,cv2.LINE_AA,tipLength=.45)
    pop(fr,N2,960,565,t-a-.1);pop(fr,N1,340,565,t-B(77.9));pop(fr,N3,1580,565,t-B(79.4));return fr
def lframe(p,w,h,name,role):
    p=p.resize((w,h),Image.LANCZOS);p=Image.fromarray(sharp(np.array(p),.3));b=16;sh=150;w_,h_=w+2*b,h+2*b+sh;im=shadowed(w_,h_);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w_,30+h_),20,fill="white");im.paste(p,(30+b,30+b));y=30+b+h
    d.rounded_rectangle((30,y+8,30+w_,30+h_),20,fill=RED);d.rectangle((30,y+8,30+w_,y+40),fill=RED);txt(d,30+w_/2,y+58,name,62,"white",mw=w_-40);txt(d,30+w_/2,y+122,role,38,"white",0,mw=w_-40);return np.array(im)
PG=lambda n,b:Image.open(R+"assets/people/"+n).convert("RGB").crop(b)
HSA=lframe(PG("harsh_sanghavi_mic_speech_2.jpg",(140,0,560,480)),525,600,"હર્ષભાઈ સંઘવી","નાયબ મુખ્યમંત્રી, ગૃહ વિભાગ")
HSB=lframe(PG("harsh_sanghavi_topi_portrait.jpg",(120,40,810,829)),525,600,"હર્ષભાઈ સંઘવી","નાયબ મુખ્યમંત્રી, ગૃહ વિભાગ")
PSF=lframe(Image.fromarray(TM[...,::-1]).crop((390,0,1130,846)),525,600,"ગીરગઢડા પોલીસ","જિલ્લો ગીર સોમનાથ")
row=lambda e,s,hot=0,w=1040,h=200,z=96:box(w,h,lambda im,d,p:(im.alpha_composite(emoji(e,120),(p+40,p+h//2-60)),txt(d,p+(w+140)/2,p+h/2+6,s,z,"white" if hot else DK,mw=w-240)),hot)
def lead(ph,its):
    ys={1:[500],2:[400,690],3:[350,580,810]}[len(its)]
    def f(t,a,b):
        fr=WT();i=ease((t-a)/.35);T.blit(fr,ph,70-(1-i)*500,85,i)
        for (q,s),y in zip(its,ys): pop(fr,q,1250,y,t-B(s))
        return fr
    return f
QH1=lead(HSA,[(row("🎤","હર્ષભાઈ, સીધો સવાલ"),81.35),(row("🚫","દારૂબંધીવાળું ગુજરાત!",1),83.6)])
QH2=lead(HSB,[(row("🌳","ગીરના જંગલની ચેકપોસ્ટ"),85.7),(row("❓","બોટલ પહોંચી કેવી રીતે?",1),87.2)])
QPS=lead(PSF,[(row("🚗","લઈ જનાર પકડાયો"),90.2),(row("❓","મોકલનાર ક્યારે?",1,z=120),91.6)])
# ---------- hook (part A clock)
def qmark(z):
    im=Image.new("RGBA",(int(z*1.1),int(z*1.4)));ImageDraw.Draw(im).text((im.width/2,im.height/2),"?",font=F(z),fill=RED+(255,),anchor="mm",stroke_width=int(z*.05),stroke_fill="white");return np.array(im)
QM=qmark(380)
HA=photo(TM,(640,590,1.0),(640,610,1.15),1);HB_=photo(TM,(430,930,1.9),(440,950,2.3),1)
def HK2(t,a,b):
    fr=HB_(t,a,b);z=1+.05*math.sin(t*9);q=cv2.resize(QM,None,fx=z,fy=z);T.blit(fr,q,W/2-q.shape[1]/2,330-q.shape[0]/2,ease((t-a)/.25));return fr
def mini(e,hot=0): return box(440,400,lambda im,d,p:(im.alpha_composite(emoji(e,190),(p+125,p+36)),txt(d,p+220,p+315,"₹ ?",110,"white" if hot else RED)),hot)
M3=[mini("🚗"),mini("📱"),mini("🍾")]
def HK3(t,a,b):
    fr=WT()
    for i,(m,x) in enumerate(zip(M3,(400,960,1520))): pop(fr,m,x,440+10*math.sin(t*5+i),t-a-.05-i*.25)
    return fr
_g=next(frames("a.mp4",5,1));GB_=cv2.convertScaleAbs(cv2.GaussianBlur(win(_g,W,H,360,560,1.0)[0],(0,0),18),alpha=.6)
def HK4(t,a,b): fr=GB_.copy();z=1.0+.1*(t-a)/(b-a);q=cv2.resize(QM,None,fx=z,fy=z);T.blit(fr,q,W/2-q.shape[1]/2,330-q.shape[0]/2+10*math.sin(t*6),ease((t-a)/.25));return fr
fn=dict(MAP=MAP,BOT=BOT,ACC=ACC,SIGN=P_SIGN,LAW0=LAW0,LAW1=LAW1,LAW2=LAW2,LAW4=LAW4,PW=P_W,TOTAL=TOTAL,MCAR=MCAR,MMOB=MMOB,MDAR=MDAR,CMP=CMP,MLIT=MLIT,KH1=KH1,KH2=KH2,PACC=P_ACC,CHAIN=CHAIN,QH1=QH1,QH2=QH2,QPS=QPS,HA=HA,HK2=HK2,HK3=HK3,HK4=HK4)
PHOTO=("BOT","ACC","SIGN","PW","TOTAL","MCAR","MMOB","MDAR","MLIT","PACC","HA","HK2","LAW0","LAW1","LAW2","LAW4")
g=lambda n,a,b:(n,None,B(a),B(b))
F2=lambda s,v,z0,z1,cx,cy,a,b:("t",("a",s,v,z0,z1,cx,cy,0),B(a),B(b))
SA=[("HA",None,0,3.65),("HK2",None,3.65,5.9),("HK3",None,5.9,8.0),("HK4",None,8.0,AL)]
SB=[g("MAP",9.83,13.85),F2(.3,.9,1.0,1.12,380,540,13.85,18.0),g("BOT",18.0,23.0),g("ACC",23.0,30.75),g("SIGN",30.75,35.0),
g("LAW0",35.0,36.4),g("LAW1",36.4,41.2),g("LAW2",41.2,42.85),("c",("a",6.0,.8),B(42.85),B(46.45)),g("LAW4",46.45,48.8),
g("PW",48.8,50.1),g("TOTAL",50.1,53.8),g("MCAR",53.8,55.6),g("MMOB",55.6,57.1),g("MDAR",57.1,60.3),g("CMP",60.3,64.6),g("MLIT",64.6,67.6),
g("KH1",67.6,70.6),g("KH2",70.6,74.2),g("PACC",74.2,76.25),g("CHAIN",76.25,80.95),g("QH1",80.95,85.55),g("QH2",85.55,88.75),g("QPS",88.75,93.15),g("PW",93.15,94.3),F2(9.5,.55,1.0,1.1,360,540,94.3,VE)]
LA=[(0,3.6,C_("₹1.36 લાખનો મુદ્દામાલ!",[("ગીરગઢડા પોલીસે ",0),("પકડ્યો",1)])),(3.8,5.85,C_("એમાં દારૂ કેટલાનો?",[("પણ ",0),("ઊભા રહો...",1)])),(6.05,7.95,C_("સૌથી મોંઘી ચીજ કઈ?",[("જવાબ ",0),("ચોંકાવશે!",1)])),(8.15,AL+1,C_("જુઓ પૂરો અહેવાલ",[("જવાબ ",0),("અંદર છે",1)]))]
K=lambda a,b,x,*s:(B(a),B(b),C_(x,list(s)))
LB=[K(14.0,17.9,"ઝાંખીયા ફોરેસ્ટ ચેકપોસ્ટ",("વાહન ચેકિંગમાં ",0),("કાર રોકાઈ",1)),K(23.2,30.65,"આફતાબ હનીફભાઈ બ્લોચ",("આરોપી, ઉં.વ. 22, ",0),("ખડિયા, જૂનાગઢ",1)),K(30.95,34.9,"ગુનો નોંધાયો",("પ્રોહિબિશન એક્ટ, ",0),("ગીરગઢડા પોલીસ સ્ટેશન",1)),
K(48.9,50.05,"હવે હિસાબ જુઓ!",("મુદ્દામાલનો ",0),("સાચો હિસાબ",1)),K(74.35,76.2,"યુવક તો પકડાયો",("ઉંમર ",0),("22 વર્ષ",1)),K(93.2,94.25,"કોમેન્ટમાં લખજો",("તમારો ",0),("જવાબ શું છે?",1)),K(94.4,99,"રજાક નાયા",("અહેવાલ: ",0),("જિલ્લા પત્રકાર, ગીર સોમનાથ",1))]
HITS=(19.0,20.35,35.07,36.5,39.15,41.3,43.0,46.55,50.2,53.95,55.72,57.2,58.0,60.45,61.5,63.1,64.72,68.7,69.6,71.15,72.4,77.9,79.4,81.35,83.6,85.7,87.2,90.2,91.6)
def head():
    a,b="ગીરગઢડા","તા. ગીરગઢડા, જિ. ગીર સોમનાથ";f,g_=F(104),F(36,0);w=int(max(tl(a,f),tl(b,g_)))+70;h=168;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g_,fill=DK,anchor="mm");return np.array(im)
HD=head()
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L=L.crop(L.getbbox());L.thumbnail((640,470),Image.LANCZOS);y=50;e.paste(L,((W-L.width)//2,y),L);y+=L.height+60
    d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=110;f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=72;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm");d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()
def wmark(fr,G,x,y):
    k=G%5;T.blit(fr,T.wm,x,y+(0 if int(G//5)%2 else 70),.8*min(1,k/.4,(5-k)/.4))     # placed per scene so it never sits on a face
WMP=dict(t=(56,600),c=(56,600),SIGN=(56,560),BOT=None)
def raw(sc,fs,t):
    n,p,a,b=sc
    if n=="t": c,st,sp,z0,z1,cx,cy,m=p;r=min(1,(t-a)/(b-a));return np.vstack([win(fs[0],W,PH,cx,cy,z0+(z1-z0)*r)[0],BAR])
    if n=="c": return CAR(fs[0],t,a,b)
    return fn[n](t,a,b)
def draw(fr,part,t,n):
    G=t if part=="A" else AL+IN+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G)
    if n in("t","c") or n in PHOTO:
        q=WMP.get(n,(760,20))
        if q: wmark(fr,G,*q)
    if part=="A": T.blit(fr,HD,6,0)
    T.cards(fr,LA if part=="A" else LB,t)
def its(sc,off,n):
    k,p=sc[:2]
    if k in("t","c"): return zip(frames(p[0]+".mp4",p[1]+off*p[2],n,p[2]))
    return (None for _ in range(n))
def play(S,part,sink):
    prev=None;i=0
    for sc in S:
        n=int(round(sc[3]*FPS))-i
        for j,fs in enumerate(its(sc,0,n)):
            t=i/FPS;fr=raw(sc,fs,max(t,sc[2]))
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            if j==n-1: last=fr.copy()
            draw(fr,part,t,sc[0]);sink(fr);i+=1
        prev=last
def still(x):
    part,t=("A",x) if x<AL else ("C",x-AL-IN)
    if part=="C" and t>=END: return EC.copy()
    sc=[q for q in(SA if part=="A" else SB) if q[2]<=t<q[3]][0];fs=next(iter(its(sc,t-sc[2],1)));fr=raw(sc,fs,t);draw(fr,part,t,sc[0]);return fr
def comic():
    """short falling 'wah-wah' for the twisted proverb"""
    o=[]
    for f0,f1 in((392,330),(330,233)):
        t=np.arange(int(.34*SR))/SR;f=f0+(f1-f0)*(t/t[-1])**1.5;ph=2*np.pi*np.cumsum(f)/SR;x=(np.sin(ph)+.5*np.sin(2*ph)+.25*np.sin(3*ph))*(1+.25*np.sin(2*np.pi*11*t))*np.minimum(1,t/.02)*np.exp(-t*2.2);o.append(x)
    x=np.concatenate(o);return st2(x*.16/abs(x).max())
if __name__=="__main__":
    if STILL:
        r=[cv2.resize(still(x),(640,360),interpolation=cv2.INTER_AREA) for x in STILL]
        while len(r)%3: r.append(np.zeros_like(r[0]))
        cv2.imwrite("st.jpg",np.vstack([np.hstack(r[i:i+3]) for i in range(0,len(r),3)]));print(TOT);sys.exit()
    M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx()
    def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
    def fade(x,a=.01,b=.04):
        x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
    vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);O=AL+IN
    put(vs(0,9.45),0);put(load(R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"),AL);put(vs(V0,VE),O);put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
    put(fade(bed(AL),.2,.3),0);put(fade(bed(TOT-O),.4,.6),O);put(S["stamp"],.1,.9);put(comic(),O+B(73.92),1)
    for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
    for a,_,_ in LB: put(S["whoosh"],O+a,.9);put(S["ding"],O+a+.28,.8)
    for v in HITS: put(S["whoosh"],O+B(v)-.1,.6);put(S["stamp"],O+B(v)+.1,.8)
    M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix.wav"],input=M.tobytes())
    out="1_YouTube_Long_GirGadhada_Daru_16x9.mp4"
    e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i","mix.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","6M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
    w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
    play(SA,"A",w)
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H},tpad=stop_mode=clone:stop_duration=1","-frames:v",str(int(round(IN*30))),"-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
    play(SB,"C",w)
    for _ in range(int(5.3*FPS)): w(EC)
    e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,round(TOT,2))
