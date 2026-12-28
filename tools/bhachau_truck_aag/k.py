# Bhachau Nandgam truck fire: 16:9 long video. python3 k.py [preview seconds...]  (voice.wav from ../voice_clean.sh, raw.mp4 and rawv.mp4 = reporter clips, ph.jpg = photo)
import sys,os,math,json
from PIL import Image,ImageDraw,ImageFilter
import numpy as np
import jb
def lg(w):
    L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L=L.crop(L.getbbox());L=L.resize((w,int(L.height*w/L.width)),Image.LANCZOS)
    im=Image.new("RGBA",(L.width+24,L.height+24));s=Image.new("RGBA",im.size);s.paste((0,0,0,130),(12,15),L.getchannel("A"));im=Image.alpha_composite(s.filter(ImageFilter.GaussianBlur(5)),im);im.alpha_composite(L,(12,12));return [np.array(im)]
R=jb.R;jb.santa=lg
from gfx import *
STILL=[float(x) for x in sys.argv[1:]];T=Theme(False,"નંદગામ, તા. ભચાઉ, જિ. કચ્છ");W,H=T.W,T.H;PH=H-T.bh;C_=T.card
AL,IN,V0,VE=6.3,4.3,6.35,86.86;B=lambda v:v-V0;END=B(VE);TOT=AL+IN+END+5.3
WB=np.dstack([np.repeat(np.linspace(255,226,H)[:,None],W,1).astype(np.uint8)]*3);RAW="raw.mp4"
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
def box(w,h,fn,hot=0):
    im,d,p=base(w,h)
    if hot: d.rounded_rectangle((p,p,p+w,p+h),22,fill=RED)
    fn(im,d,p);return np.array(im)
def pan(e,a_,b_,hot=0,w=720,h=600): return box(w,h,lambda im,d,p:(im.alpha_composite(emoji(e,220),(int(p+w/2-110),p+45)),txt(d,p+w/2,p+375,a_,88,"white" if hot else DK,mw=w-50),txt(d,p+w/2,p+500,b_,72,"white" if hot else GR,0,mw=w-50)),hot)
hd=lambda s,c=DK:layer(lambda im,d:txt(d,800,110,s,110,c,mw=1400))
def tag(t):
    f=F(30,0);w=int(tl(t,f))+36;im=Image.new("RGBA",(w,50));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,49),9,fill=(25,25,30,205));d.text((w/2,27),t,font=f,fill="white",anchor="mm");return np.array(im)
def multi(head,its,note=None):
    n=len(its);X=[540,1380] if n==2 else [340,960,1580]
    def f(t,a,b):
        fr=WB.copy();T.blit(fr,head,0,0,min(1,(t-a)/.25))
        for x,(q,s) in zip(X,its): pop(fr,q,x,565,t-s)
        if note is not None: T.blit(fr,note,(W-note.shape[1])//2,935,ease((t-a-.3)/.3))
        return fr
    return f
rd=lambda p:cv2.imread(R+p)
def lframe(img,box_,w,h,name,role):
    p=Image.open(R+img).convert("RGB")
    if box_: p=p.crop(box_)
    p=p.resize((w,h),Image.LANCZOS);p=Image.fromarray(sharp(np.array(p),.3));b=16;sh=150;w_,h_=w+2*b,h+2*b+sh;im=shadowed(w_,h_);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w_,30+h_),20,fill="white");im.paste(p,(30+b,30+b));y=30+b+h
    d.rounded_rectangle((30,y+8,30+w_,30+h_),20,fill=RED);d.rectangle((30,y+8,30+w_,y+40),fill=RED);txt(d,30+w_/2,y+58,name,62,"white",mw=w_-40);txt(d,30+w_/2,y+122,role,38,"white",0,mw=w_-40);return np.array(im)
V_="rawv.mp4";PH_=cv2.imread("ph.jpg")
# follow the burnt cabin door in raw.mp4 (1.0-5.2 s)
if not os.path.exists("track.json"):
    fr=list(frames(RAW,1.0,128));k0=42;t0=fr[k0][100:240,270:450];p=[]
    for f in fr: _,v,_,l=cv2.minMaxLoc(cv2.matchTemplate(f,t0,cv2.TM_CCOEFF_NORMED));p.append((l[0]+90,l[1]+70,v))
    a=np.array(p);k=np.hanning(7);k/=k.sum()
    for j in(0,1): a[:,j]=np.convolve(np.pad(a[:,j],3,"edge"),k,"valid")
    json.dump(a.tolist(),open("track.json","w"))
TR=np.array(json.load(open("track.json")))
MapScene.PIN=(495,366);MS=MapScene(T)
KL=box(560,160,lambda im,d,p:(txt(d,p+280,p+60,"નંદગામ",92,RED),txt(d,p+280,p+130,"તા. ભચાઉ, જિ. કચ્છ",42,GR,0)))
KT=box(560,170,lambda im,d,p:(d.rounded_rectangle((p,p,p+560,p+170),22,fill=RED),txt(d,p+280,p+60,"સવારે 6 વાગ્યે",74,"white",mw=520),txt(d,p+280,p+132,"28 ડિસેમ્બર 2026, આસપાસનો સમય",32,"white",0,mw=520)))
def MAP(t,a,b): fr=MS.frame(t,a-.4,b);pop(fr,KL,W/2+390,H*.46-40,t-a-.9);pop(fr,KT,W/2+390,H*.46+170,t-B(8.7));return fr
def PHO(z0,z1,cx,cy):
    def f(t,a,b):
        u=(t-a)/(b-a);z=z0+(z1-z0)*u;fr=T.fit(PH_,cx,cy,z);return fr
    return f
def fire(s): return np.array(emoji("🔥",s))
TRK=np.array(emoji("🚛",185));FI=[fire(x) for x in range(120,150,2)];FS=[fire(x) for x in range(70,86)]
GT=tag("ગ્રાફિક્સ")
def cnt(k): return box(420,230,lambda im,d,p:(txt(d,p+210,p+95,"10+" if k>=10 else str(k),150,RED),txt(d,p+210,p+192,"ટ્રક આજુબાજુ",44,GR,0)))
CN=[cnt(k) for k in range(11)]
P=[(330+i*240,330) for i in range(5)]+[(330+i*240,760) for i in range(5)];MIDT=(810,545)
def TRUCKS(t,a,b):
    fr=WB.copy();u=t-a;q=B(23.45)
    T.blit(fr,TRK,MIDT[0]-92,MIDT[1]-TRK.shape[0]//2);k=int(7+7*math.sin(t*9));f=FI[k];T.blit(fr,f,MIDT[0]-f.shape[1]//2,MIDT[1]-150-(f.shape[0]-130)//2)
    n=0
    for i,(x,y) in enumerate(P):
        s=.15+i*.17;pop(fr,TRK,x,y,u-s);n+=u>s
    if t>q:
        for i,(x,y) in enumerate(P):
            dly=.25+(abs(x-MIDT[0])/240)*.35;w=t-q-dly
            if w>0: g=FS[int(8+7*math.sin(t*9+i))];T.blit(fr,g,x-g.shape[1]//2,y-125,.55*min(1,w/.3))
        pop(fr,TO,1610,780,t-B(25.4))
    pop(fr,CN[n],1610,450 if t>q else 540,1);T.blit(fr,GT,30,30);return fr
TO=box(420,300,lambda im,d,p:(d.rounded_rectangle((p,p,p+420,p+300),22,fill=RED),txt(d,p+210,p+165,"...તો?",150,"white",mw=390)))
PF_=multi(hd("પંપ પર શું ચાલે છે?"),[(pan("⛽","પેટ્રોલ","બંધ"),B(18.2)),(pan("🅿️","પાર્કિંગ","ફુલ!",1),B(19.95))])
CALL=multi(hd("ફાયર ટીમને કોલ"),[(pan("📞","કોલ મળ્યો","ભચાઉ નગરપાલિકાને"),B(26.2)),(pan("🚒","ટીમ દોડી","તરત રવાના",1),B(27.35))])
def nt(n,o):
    w,h=520,310;im,d,p=base(w,h);e=emoji("👨‍🚒",140);im.alpha_composite(e,(int(p+w/2-e.width/2),p+18));txt(d,p+w/2,p+205,n,58,RED,mw=w-30);txt(d,p+w/2,p+268,o,38,GR,0);return np.array(im)
NT=[nt("પ્રવીણ દાફડા","ભચાઉ ફાયર"),nt("શક્તિસિંહ","ભચાઉ ફાયર"),nt("રમેશભાઈ","કંડલા ટીમ્બર"),nt("રાજેશભાઈ","કંડલા ટીમ્બર"),nt("કૌશિકભાઈ","કંડલા ટીમ્બર"),nt("કલ્પેશભાઈ","કંડલા ટીમ્બર")];NTT=(41.4,42.44,44.1,44.9,45.6,46.5);HN=hd("આગ સામે લડ્યા આ જવાનો")
def NAMES(t,a,b):
    fr=WB.copy();T.blit(fr,HN,0,0,min(1,(t-a)/.25))
    for i,q in enumerate(NT): pop(fr,q,400+(i%3)*560,425+(i//3)*340,t-B(NTT[i])+.1)
    return fr
def news(big,sub,src,dt):
    w,h=1180,640;im,d,p=base(w,h);d.rectangle((p,p+40,p+w,p+150),fill=(42,43,51));txt(d,p+w/2,p+97,dt,62,"white",mw=w-60);txt(d,p+w/2,p+290,big,112,RED,mw=w-80);txt(d,p+w/2,p+430,sub,70,DK,mw=w-80);d.line((p+60,p+520,p+w-60,p+520),fill=(210,211,216),width=4);txt(d,p+w/2,p+580,src,40,GR,0,mw=w-60);return np.array(im.rotate(-1.5,Image.BICUBIC,expand=True))
N1=news("ગેસ ટેન્કર ફાટ્યું","6થી 7 વાહનો બળી ગયાં","સ્રોત: ગુજરાત સમાચાર, 1 ડિસેમ્બર 2025","ડિસેમ્બર 2025, ભચાઉ પાસે");N2=news("ટ્રક સળગી","ભચાઉ સામખિયાળી હાઇવે","સ્રોત: સંદેશ, 2026","2026, ફરી ભચાઉ")
HQ=hd("અખબારી અહેવાલો કહે છે...")
def OLD(n,v):
    def f(t,a,b): fr=WB.copy();T.blit(fr,HQ,0,0);pop(fr,n,W/2,580,t-B(v));return fr
    return f
KAH=multi(hd("કહેવત છે..."),[(pan("🔥","આગ લાગે","ત્યારે"),B(62.4)),(pan("⛏️","કૂવો ખોદવા","ન જવાય"),B(63.6))])
SAR=multi(hd("સરકારી કહેવત!",RED),[(pan("🔥","આગ લાગે","ત્યારે"),B(66.6)),(pan("📁","કૂવાની ફાઇલ","ખોલાય!",1),B(67.95))])
WHO=multi(hd("સરકાર જવાબ આપે",RED),[(pan("🅿️","ટ્રકોનાં","પાર્કિંગ"),B(76.6)),(pan("🧯","આગથી સલામતી","કોણ તપાસે છે?",1),B(78.6))])
LUCK=multi(hd("દર વખતે ડ્યૂટી પર કોણ?",RED),[(pan("🏛️","સરકાર?","તપાસ ક્યાં છે?"),B(80.5)),(pan("🍀","કે પછી","સદભાગ્ય જ?",1),B(81.5))])
FC=lframe("assets/people/bhupendra_patel_cm_portrait.jpg",(40,20,554,554),660,686,"ભૂપેન્દ્રભાઈ પટેલ","મુખ્યમંત્રી, ગુજરાત");FR=lframe("../bh/nar.png",None,600,700,"એન. વિશ્વકર્મા","કચ્છ જિલ્લા પત્રકાર")
_c=cv2.VideoCapture(RAW);_c.set(0,9000);_,ENG=_c.read()
def lead(ph,bg,cx,cy=.45,z=1.,blur=0):
    def f(t,a,b):
        fr=T.fit(bg,cx,cy,z+.015*(t-a))
        if blur: fr=cv2.GaussianBlur(fr,(0,0),blur)
        i=ease((t-a)/.35);T.blit(fr,ph,90-(1-i)*900,(PH-ph.shape[0])//2,i);return fr
    return f
SHX=cv2.copyMakeBorder(PH_[60:960],0,0,900,0,cv2.BORDER_REFLECT);CM=lead(FC,SHX,.75,.4,1.15);REP=lead(FR,ENG,.6,.6,1.15,3);CARDX=1290
fn=dict(MAP=MAP,TRUCKS=TRUCKS,PF=PF_,CALL=CALL,NAMES=NAMES,N1=OLD(N1,53.2),N2=OLD(N2,58.6),KAH=KAH,SAR=SAR,WHO=WHO,LUCK=LUCK,CM=CM,REP=REP,PA=PHO(1.0,1.18,.5,.33),PB=PHO(1.35,1.12,.55,.36))
g=lambda n,a,b:(n,None,a,b)
# ("t",(start,speed,zoom,cx,cy,ring),a,b) footage | ("s",(start1,cy1,start2,cy2,speed),a,b) two portrait panels
SA=[("t",(15.75,.9,1.1,.62,.45,0),0,.94),g("PA",.94,2.06),("t",(2.3,.8,1.3,.5,.5,1),2.06,3.52),g("PB",3.52,4.96),("t",(13.4,.9,1.05,.4,.5,0),4.96,AL)]
SB=[g("MAP",0,B(11.58)),("t",(15.65,.55,1.05,.6,.5,0),B(11.58),B(13.55)),g("PA",B(13.55),B(16.2)),("t",(2.0,1.,1.25,.5,.5,1),B(16.2),B(18.1)),g("PF",B(18.1),B(20.95)),g("TRUCKS",B(20.95),B(26.1)),g("CALL",B(26.1),B(28.05)),
("t",(7.2,.95,1.25,.62,.75,0),B(28.05),B(29.5)),("t",(8.75,.78,1.2,.4,.7,0),B(29.5),B(32.25)),("t",(18.9,.8,1.0,.5,.5,0),B(32.25),B(35.55)),("s",(2.45,430,8.0,430,.6),B(35.55),B(37.32)),("t",(20.3,.92,1.15,.4,.5,0),B(37.32),B(40.75)),g("NAMES",B(40.75),B(47.42)),("t",(13.2,1.1,1.1,.4,.5,0),B(47.42),B(48.6)),
g("CM",B(48.6),B(51.5)),g("N1",B(51.5),B(58.4)),g("N2",B(58.4),B(61.55)),g("KAH",B(61.55),B(64.9)),g("SAR",B(64.9),B(69.3)),("t",(1.15,.72,1.25,.5,.95,0),B(69.3),B(74.8)),g("CM",B(74.8),B(76.5)),g("WHO",B(76.5),B(80.35)),g("LUCK",B(80.35),B(83.0)),("s",(2.5,430,8.6,430,.7),B(83.0),B(84.1)),g("REP",B(84.1),END)]
LA=[(0,1.95,C_("પંપ બંધ... આગ ચાલુ!",[("નંદગામ, ભચાઉમાં ",0),("આ શું થયું?",1)])),(2.1,3.45,C_("અંદર ડ્રાઇવર સૂતો હતો!",[("આ જ ",0),("કેબિનમાં",1)])),(3.6,4.9,C_("બહાર નીકળ્યો કે નહીં?",[("જવાબ ",0),("અંત સુધી જુઓ",1)])),(5.05,AL+1,C_("જુઓ પૂરો અહેવાલ",[("નંદગામ, ",0),("ભચાઉ",1)]))]
LB=[(B(11.7),B(13.5),C_("પેટ્રોલ પંપ હાલ બંધ",[("નંદગામ, ",0),("તા. ભચાઉ",1)])),(B(13.7),B(16.1),C_("ટેન્કર ટ્રકમાં આગ!",[("પંપના ",0),("પાર્કિંગમાં",1)])),(B(16.35),B(18.0),C_("અંદર ડ્રાઇવર સૂતો હતો!",[("આગ વખતે ",0),("કેબિનમાં",1)])),
(B(28.2),B(29.45),C_("ભચાઉ ફાયર ટીમ દોડી",[("કોલ મળતાં જ ",0),("રવાના",1)])),(B(29.7),B(32.15),C_("કંડલા ટીમ્બરને જાણ",[("નજીકની ટીમ પણ ",0),("મદદે",1)])),(B(33.3),B(35.45),C_("પાણી અને ફોમનો મારો",[("ટીમ્બરની ટીમે ",0),("લડત શરૂ કરી",1)])),(B(35.7),B(37.25),C_("ભચાઉની ટીમ જોડાઈ",[("બંને ટીમ ",0),("એકસાથે",1)])),(B(37.5),B(40.65),C_("1 કલાકથી વધુની લડત",[("પછી આગ ",0),("કાબૂમાં",1)])),(B(47.5),B(48.55),C_("સલામ!",[("આગ સામે લડનારા ",0),("જવાનોને",1)])),
(B(49.0),B(51.4),C_("સરકારને એક સવાલ",[("સલામ કરતાં ",0),("પહેલાં",1)])),(B(69.5),B(70.35),C_("અને પેલો ડ્રાઇવર?",[("આખરે ",0),("શું થયું?",1)])),(B(70.5),B(72.4),C_("બચાવી લેવાયો!",[("સદભાગ્યે ",0),("જીવ બચ્યો",1)])),(B(72.6),B(74.7),C_("થોડો દાઝ્યો છે",[("પણ ",0),("જીવ બચી ગયો",1)])),(B(74.95),B(76.45),C_("હવે જવાબ આપો!",[("હાઇવે પર ",0),("સલામતી ક્યાં?",1)])),(B(83.1),B(84.0),C_("કોમેન્ટમાં લખજો",[("તમારો ",0),("જવાબ શું છે?",1)])),(B(84.3),B(86.8),C_("અહેવાલ",[("નંદગામ, ભચાઉ, ",0),("કચ્છ",1)]))]
RIGHT=("CM","REP");HITS=(7.9,8.8,18.2,19.95,21.1,22.6,25.4,26.2,27.35,*NTT,53.2,58.6,62.4,63.6,66.6,67.95,76.6,78.6,80.5,81.5,84.15)
def head():
    a,b="નંદગામ","તા. ભચાઉ, જિ. કચ્છ";f,g_=F(108),F(38,0);w=int(max(tl(a,f),tl(b,g_)))+70;h=168;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g_,fill=DK,anchor="mm");return np.array(im)
HD=head()
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L=L.crop(L.getbbox());L.thumbnail((640,470),Image.LANCZOS);y=50;e.paste(L,((W-L.width)//2,y),L);y+=L.height+60
    d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=110;f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=72;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm");d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()

def foot(f,p,u):
    st,sp,z,cx,cy,ring=p;z*=1+.02*u
    if not ring: return T.fit(f,cx,cy,z)
    k=int(np.clip((st-1+u*sp)*30,0,len(TR)-1));x,y=TR[k][:2];q,(ox,oy,s)=win(f,W,PH,x+40,y+125,z);c=(int((x+35-ox)*s),int((y+100-oy)*s));r=ease(u/.35)
    ax=(int(95*s*(1.4-.4*r)),int(82*s*(1.4-.4*r)));cv2.ellipse(q,c,ax,0,-90,-90+360*r,(255,255,255),18,cv2.LINE_AA);cv2.ellipse(q,c,ax,0,-90,-90+360*r,(28,14,200),10,cv2.LINE_AA);o=np.zeros((H,W,3),np.uint8);o[:PH]=q;return o
def raw(sc,fs,t,mute):
    n,p,a,b=sc;u=t-a
    if n=="t": q=foot(fs[0],p,u)
    elif n=="s":
        q=np.full((H,W,3),255,np.uint8);q[:PH,:955]=win(fs[0],955,PH,239,p[1],1+.02*u)[0];q[:PH,965:]=win(fs[1],955,PH,239,p[3],1+.02*u)[0]
    else: q=fn[n](t,a,b)
    if mute: q=cv2.addWeighted(q,.72,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.28,-3)
    return q
def draw(fr,part,t,n):
    G=t if part=="A" else AL+IN+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G)
    if n in("s","t","PA","PB"): T.watermark(fr,G)
    if part=="A": T.blit(fr,HD,6,0)
    if n in RIGHT:
        for a,b,im in LB:
            if a<=t<b: i=ease((t-a)/.35);T.blit(fr,im,CARDX-im.shape[1]//2+(1-i)*500,H-T.bh-im.shape[0]-60,i)
    else: T.cards(fr,LA if part=="A" else LB,t)
def its(sc,off,n):
    k,p=sc[:2]
    if k=="t": r=[frames(RAW,p[0]+off*p[1],n,p[1])]
    elif k=="s": r=[frames(V_,p[0]+off*p[4],n,p[4]),frames(V_,p[2]+off*p[4],n,p[4])]
    else: return (None for _ in range(n))
    return zip(*r)
def play(S,part,sink):
    prev=None;i=0
    for sc in S:
        n=int(round(sc[3]*FPS))-i
        for j,fs in enumerate(its(sc,0,n)):
            t=i/FPS;fr=raw(sc,fs,max(t,sc[2]),part=="A")
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            if j==n-1: last=fr.copy()
            draw(fr,part,t,sc[0]);sink(fr);i+=1
        prev=last
def still(x):
    part,t=("A",x) if x<AL else ("C",x-AL-IN)
    if part=="C" and t>=END: return EC.copy()
    sc=[q for q in(SA if part=="A" else SB) if q[2]<=t<q[3]][0];fs=next(iter(its(sc,t-sc[2],1)));fr=raw(sc,fs,t,part=="A");draw(fr,part,t,sc[0]);return fr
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
    put(vs(0,6.2),0);put(load(R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"),AL);put(vs(V0,VE),O);put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
    b=bed(AL);put(fade(b,.2,.3),0);put(fade(bed(TOT-O),.4,.6),O);put(S["stamp"],.1,.9)
    for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
    for a,_,_ in LB: put(S["whoosh"],O+a,.9);put(S["ding"],O+a+.28,.8)
    for v in HITS: put(S["whoosh"],O+B(v)-.1,.6);put(S["stamp"],O+B(v)+.1,.8)
    M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix.wav"],input=M.tobytes())
    out="1_YouTube_Long_Bhachau_Truck_Aag_16x9.mp4"
    e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i","mix.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","6M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
    w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
    play(SA,"A",w)
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H},tpad=stop_mode=clone:stop_duration=1","-frames:v",str(int(round(IN*30))),"-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
    play(SB,"C",w)
    for _ in range(int(5.3*FPS)): w(EC)
    e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,round(TOT,2))
