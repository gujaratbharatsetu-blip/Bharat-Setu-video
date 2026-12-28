# Mohabatpara lion: 16:9 long video. python3 k.py [preview seconds...]  (voice.wav by ../voice_clean.sh, a.mp4 = canal bank clip, b.mp4 = facing clip, track.json by track.py)
import sys,os,math,json
from PIL import Image,ImageDraw,ImageFilter
import numpy as np
import jb
def lg(w):
    L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L=L.crop(L.getbbox());L=L.resize((w,int(L.height*w/L.width)),Image.LANCZOS)
    im=Image.new("RGBA",(L.width+24,L.height+24));s=Image.new("RGBA",im.size);s.paste((0,0,0,130),(12,15),L.getchannel("A"));im=Image.alpha_composite(s.filter(ImageFilter.GaussianBlur(5)),im);im.alpha_composite(L,(12,12));return [np.array(im)]
R=jb.R;jb.santa=lg
from gfx import *
STILL=[float(x) for x in sys.argv[1:]];T=Theme(False,"મોહબતપરા, જિ. ગીર સોમનાથ");W,H=T.W,T.H;PH=H-T.bh;C_=T.card
AL,IN,V0,VE=7.6,4.3,8.39,91.5;B=lambda v:v-V0;END=B(VE);TOT=AL+IN+END+5.3
WB=np.dstack([np.repeat(np.linspace(255,226,H)[:,None],W,1).astype(np.uint8)]*3);RAW="a.mp4"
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

TR={k:np.array(v) for k,v in json.load(open("track.json")).items()}
GD=R+"assets/graphics/gir_lions/";FACE=cv2.imread(GD+"lion_face_vivek_doshi.jpg");FACE=cv2.resize(FACE,None,fx=2600/max(FACE.shape),fy=2600/max(FACE.shape),interpolation=cv2.INTER_AREA)
LF=tag("ફાઇલ ફોટો");GT=tag("ગ્રાફિક્સ");V_=B
MapScene.PIN=(618,872);MS=MapScene(T)
KL=box(640,190,lambda im,d,p:(txt(d,p+320,p+72,"મોહબતપરા",104,RED,mw=600),txt(d,p+320,p+152,"જિલ્લો ગીર સોમનાથ",46,GR,0)))
KT=box(640,170,lambda im,d,p:(d.rounded_rectangle((p,p,p+640,p+170),22,fill=RED),txt(d,p+320,p+62,"સવારે 8:30 વાગ્યે",76,"white",mw=600),txt(d,p+320,p+132,"28 ડિસેમ્બર 2026, આશરે",38,"white",0,mw=600)))
def MAP(t,a,b): fr=MS.frame(t,a-.4,b);pop(fr,KL,W/2+440,H*.46-50,t-a-.9);pop(fr,KT,W/2+440,H*.46+165,t-B(12.0));return fr
def tick(d,x,y,b,c=RED): d.line([(x-b,y),(x-b*.25,y+b*.75),(x+b*1.1,y-b*.9)],fill=c,width=int(b*.45),joint="curve")
# inspection note beside the walking lion
IT=[("કેનાલ જોઈ લીધી",21.0),("રસ્તો તપાસી લીધો",22.5),("સમયસર આવ્યા!",25.4),("ચાલીને આવ્યા!",27.25)]
def note(k):
    w,h=1060,730
    def f(im,d,p):
        d.rounded_rectangle((p,p,p+w,p+140),22,fill=RED);d.rectangle((p,p+70,p+w,p+140),fill=RED);txt(d,p+w/2,p+74,"કેનાલ ઇન્સ્પેક્શન",92,"white",mw=w-80);txt(d,p+w/2,p+192,"સાહેબ: શ્રી સાવજ, જંગલના રાજા",44,GR,0)
        for i,(s,_) in enumerate(IT):
            y=p+280+i*114;d.line((p+40,y+57,p+w-40,y+57),fill=(222,223,228),width=3);d.rounded_rectangle((p+60,y-36,p+132,y+36),10,outline=(120,122,130),width=5)
            if i<k: tick(d,p+94,y-2,34);d.text((p+175,y+4),s,font=F(74),fill=RED if i>1 else DK,anchor="lm")
    return box(w,h,f)
NT=[note(k) for k in range(5)]
def side(fr,f,cx,cy,z,x0=70,w=640,h=930,y0=42):
    q=win(f,w,h,cx,cy,z)[0];cv2.rectangle(fr,(x0-12,y0-12),(x0+w+12,y0+h+12),(255,255,255),-1);cv2.rectangle(fr,(x0-13,y0-13),(x0+w+13,y0+h+13),(205,206,210),2);fr[y0:y0+h,x0:x0+w]=q
def lionxy(c,ts): return TR[c][int(np.clip(ts*30,0,len(TR[c])-1))]
def INSP(t,a,b,f,ts):
    fr=WB.copy();x,y=lionxy("a",ts);side(fr,f,x,y+70,1.75);k=sum(t>=B(v) for _,v in IT);im=NT[k];i=ease((t-a)/.35);T.blit(fr,im,775+(1-i)*500,215,i);return fr
def phone(w,h):
    k=2;im=Image.new("RGBA",(w*k,h*k));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w*k-1,h*k-1),56*k,fill=(28,29,34));d.rounded_rectangle((16*k,16*k,(w-16)*k,(h-16)*k),42*k,fill=(0,0,0,0));return np.array(im.resize((w,h),Image.LANCZOS))
PHN=phone(552,960);VB=box(940,300,lambda im,d,p:(txt(d,p+470,p+110,"વીડિયો વાયરલ!",130,RED,mw=880),txt(d,p+470,p+228,"સોશિયલ મીડિયામાં ફરતો વીડિયો",50,GR,0,mw=880)))
def bub(s,c,fg): return box(int(tl(s,F(66)))+110,140,lambda im,d,p:(d.rounded_rectangle((p,p,p+int(tl(s,F(66)))+110,p+140),44,fill=c),txt(d,p+int(tl(s,F(66)))/2+55,p+74,s,66,fg)))
BU=[(bub("સિંહ? રસ્તા પર?","white",DK),1230,655,30.95),(bub("હા, ધોળા દિવસે!",RED,"white"),1440,825,31.75)]
def PHONE(t,a,b,f,ts):
    fr=WB.copy();X,Y=170,30;fr[Y+16:Y+944,X+16:X+536]=win(f,520,928,239,425,1.0)[0];T.blit(fr,PHN,X,Y);pop(fr,VB,1290,400,t-a-.1)
    for q,x,y,v in BU: pop(fr,q,x,y,t-B(v))
    for i in range(7):
        u=((t-a)*.55+i*.37)%1.9
        if u<1.3: T.blit(fr,HE[i%2],700+18*math.sin(u*6+i)+(i%3)*22,900-u*560,min(1,u/.15)*max(0,1-u/1.3))
    return fr
HE=[np.array(emoji("❤️",62)),np.array(emoji("😮",62))]
# census counter and comparison
HC=hd("ગુજરાતમાં કેટલા સિંહ?");SRC=tag("સ્રોત: વન વિભાગની ગણતરી, 2020 અને 2025")
def barc(n,h,c,yr,lbl):
    w=470;im=Image.new("RGBA",(w+60,800));d=ImageDraw.Draw(im);d.rounded_rectangle((60,690-h,w,690),20,fill=c);txt(d,265,690-h-92,str(n),170,c);txt(d,265,745,yr,62,DK);return np.array(im)
B5=[barc(int(891*(1-(1-i/24)**2)),max(24,int(430*(1-(1-i/24)**2))),RED,"2025","") for i in range(25)];B0_=[barc(int(674*(1-(1-i/16)**2)),max(24,int(325*(1-(1-i/16)**2))),(120,122,132),"2020","") for i in range(17)]
EL_=np.array(emoji("🦁",300))
def BAR(t,a,b):
    fr=WB.copy();T.blit(fr,HC,0,0,min(1,(t-a)/.25));pop(fr,EL_,330,560,t-a-.2);u=t-B(37.1)
    if u>0: T.blit(fr,B5[min(24,int(u*20))],1230,175)
    u=t-B(39.9)
    if u>0: T.blit(fr,B0_[min(16,int(u*18))],670,175)
    T.blit(fr,SRC,60,945);return fr
HO=hd("અડધાથી વધુ સિંહ...")
def half(k):
    w,h=1640,430
    def f(im,d,p):
        x0,x1=p+60,p+w-60;y0,y1=p+60,p+250;m=x0+(x1-x0)*.442;d.rounded_rectangle((x0,y0,x1,y1),20,fill=(232,232,236));d.rounded_rectangle((x0,y0,m-6,y1),20,fill=(92,94,104));e=m+(x1-m)*k
        if k>.05: d.rounded_rectangle((m,y0,e,y1),20,fill=RED)
        txt(d,(x0+m)/2,(y0+y1)/2+4,"ગીરમાં",84,"white")
        if k>=1: txt(d,(x1+m)/2,(y0+y1)/2+6,"ગીરની બહાર!",120,"white")
        txt(d,p+w/2,p+345,"સિંહ હવે ગામ, ખેતર અને રસ્તા સુધી",62,DK,0)
    return box(w,h,f)
HF=[half(i/12) for i in range(13)]
def HALF(t,a,b): fr=WB.copy();T.blit(fr,HO,0,0,min(1,(t-a)/.25));pop(fr,HF[int(np.clip((t-B(42.0))*14,0,12))],W/2,560,t-a);T.blit(fr,SRC,60,945);return fr
CLAP=multi(hd("સરકારનું કામ પૂરું?"),[(pan("🔢","સિંહ ગણ્યા","થઈ ગયું!"),B(45.7)),(pan("👏","તાળીઓ પડી","વાહ!",1),B(47.05))])
def PHF(t,a,b): fr=T.fit(FACE,.5,.30,1.05+.05*(t-a));T.blit(fr,LF,30,30);return fr
GRD=multi(hd("રાજા એકલા નીકળ્યા?",RED),[(pan("🦁","સાવજ","હાજર"),B(55.6)),(pan("💂","ચોકીદાર","ક્યાં?",1),B(57.1))])
DEM=multi(hd("લોકોની સીધી અપેક્ષા"),[(pan("🌳","તકેદારી રાખો","વન વિભાગ"),B(60.95)),(pan("📢","ગામોને ચેતવો","આસપાસનાં ગામ",1),B(63.1))])
SAFE=multi(hd("તમે પણ મર્યાદા રાખજો",RED),[(pan("🦁","સિંહથી","દૂર રહો"),B(76.0)),(pan("🤳","વીડિયો માટે","નજીક ન જતા!",1),B(77.3))])
# attendance register
def reg(k):
    w,h=1660,720
    def f(im,d,p):
        d.rounded_rectangle((p,p,p+w,p+150),22,fill=(42,43,51));d.rectangle((p,p+75,p+w,p+150),fill=(42,43,51));txt(d,p+w/2,p+80,"હાજરી પત્રક: 28 ડિસેમ્બર",92,"white")
        for i,(e,n,v,c) in enumerate((("🦁","સાવજ","8:30, હાજર",(24,130,70)),("🏢","વન વિભાગની ચેતવણી","ક્યારે?",RED))):
            y=p+290+i*280
            if i==0: d.line((p+40,y+140,p+w-40,y+140),fill=(215,216,222),width=4)
            im.alpha_composite(emoji(e,150),(p+60,y-75));d.text((p+250,y+5),n,font=F(82),fill=DK,anchor="lm")
            if k>i: txt(d,p+w-300,y+5,v,112,c,mw=520)
    return box(w,h,f)
RG=[reg(k) for k in range(3)];BIG=box(520,160,lambda im,d,p:None)
def REG(t,a,b): fr=WB.copy();k=(t>=B(82.7))+(t>=B(84.9));pop(fr,RG[k],W/2,605,t-a);T.blit(fr,GT,40,40);return fr
RC=box(960,470,lambda im,d,p:(d.rounded_rectangle((p,p,p+960,p+130),22,fill=RED),d.rectangle((p,p+65,p+960,p+130),fill=RED),txt(d,p+480,p+70,"અહેવાલ",84,"white"),txt(d,p+480,p+235,"રજાક નાયા",150,DK,mw=880),txt(d,p+480,p+375,"જિલ્લા પત્રકાર, ગીર સોમનાથ",62,RED,0,mw=880)))
def REP(t,a,b,f,ts):
    fr=WB.copy();x,y=lionxy("a",ts);side(fr,f,x,y+70,1.75);i=ease((t-a)/.35);T.blit(fr,RC,850+(1-i)*600,300,i);return fr
def PORT(t,a,b,f,ts):
    bg=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(f,(192,108)),(0,0),4),(W,H)),alpha=.6);w=860;q=win(f,w,PH,239,440,1.0)[0];x=(W-w)//2;bg[:PH,x-6:x+w+6]=255;bg[:PH,x:x+w]=q;return bg
fn=dict(MAP=MAP,BAR=BAR,HALF=HALF,CLAP=CLAP,PHF=PHF,GRD=GRD,DEM=DEM,SAFE=SAFE,REG=REG);fv=dict(INSP=INSP,PHONE=PHONE,PORT=PORT,REP=REP)
g=lambda n,a,b:(n,None,B(a),B(b));v=lambda n,c,st,sp,a,b:(n,(c,st,sp),B(a),B(b))
# ("t",(clip,start,speed,zoom,ring[,dx,dy]),a,b) footage | ("s",(st_a,st_b,speed),a,b) both clips side by side
SA=[("t",("a",.35,1.,1.15,0,0,10),0,1.62),("t",("a",2.6,.9,1.5,1,0,5),1.62,3.32),("PORT",("b",2.2,.8),3.32,4.98),("t",("b",11.0,.8,2.0,1,0,15),4.98,AL)]
F_=lambda c,st,sp,z,r,dx,dy,a,b:("t",(c,st,sp,z,r,dx,dy),B(a),B(b))
SB=[g("MAP",V0,13.72),F_("a",2.0,.75,1.1,1,0,10,13.72,17.45),F_("a",4.3,.5,1.6,0,10,0,17.45,20.5),v("INSP","a",.4,.7,20.5,28.3),v("PHONE","b",6.5,1.,28.3,32.72),("s",(3.4,8.0,.9),B(32.72),B(34.82)),
g("BAR",34.82,41.47),g("HALF",41.47,45.33),g("CLAP",45.33,47.94),F_("b",7.6,.9,1.55,1,0,20,47.94,51.83),g("PHF",51.83,55.2),g("GRD",55.2,58.76),("s",(4.2,3.0,.8),B(58.76),B(60.85)),g("DEM",60.85,65.05),F_("b",9.4,.75,1.8,1,0,15,65.05,68.93),
F_("b",11.9,.85,1.75,1,0,20,68.93,70.65),F_("b",13.36,.85,1.12,0,-10,30,70.65,73.83),F_("a",6.95,.8,1.5,0,0,0,73.83,75.88),g("SAFE",75.88,79.38),F_("b",4.6,.9,1.15,1,0,55,79.38,81.55),g("REG",81.55,86.56),("s",(1.4,10.8,.9),B(86.56),B(87.62)),v("REP","a",2.0,.8,87.62,VE)]
LA=[(0,1.58,C_("આ કોણ નીકળ્યું?",[("મોર્નિંગ વૉક, ",0),("સવારે 8:30",1)])),(1.75,3.28,C_("જંગલનો રાજા પોતે!",[("મોહબતપરાની ",0),("કેનાલ પાસે",1)])),(3.45,4.94,C_("સામે માણસ ઊભા હતા!",[("વચ્ચે ખાલી ",0),("ધૂળિયો રસ્તો",1)])),(5.15,6.3,C_("સિંહે શું કર્યું?",[("જવાબ ",0),("અંત સુધી જુઓ",1)])),(6.4,AL+1,C_("જુઓ પૂરો અહેવાલ",[("મોહબતપરા, ",0),("ગીર સોમનાથ",1)]))]
cd=lambda a,b,s,q:(B(a),B(b),C_(s,q))
LB=[cd(14.1,17.4,"કેનાલ પર સાવજ!",[("જંગલ બોર્ડર ",0),("પાસેની કેનાલ",1)]),cd(17.6,20.45,"ન ઉતાવળ, ન બીક!",[("ચાલ તો જુઓ, ",0),("રાજા જેવી",1)]),cd(32.85,34.78,"ધોળા દિવસે સાવજ!",[("ગામેગામ ",0),("એક જ ચર્ચા",1)]),cd(48.35,51.8,"ગામને ચેતવશે કોણ?",[("સિંહ ગામના ",0),("રસ્તે આવે ત્યારે",1)]),cd(52.4,54.35,"સિંહનાં ટોળાં ન હોય",[("કહેવત ",0),("સાચી છે",1)]),
cd(59.0,60.8,"લોકો શું માગે છે?",[("વન વિભાગ પાસે ",0),("એક જ અપેક્ષા",1)]),cd(65.5,67.0,"હવે મૂળ સવાલ!",[("સિંહ ",0),("સામે આવ્યો...",1)]),cd(67.1,68.9,"પછી શું થયું?",[("ધ્યાનથી ",0),("જુઓ",1)]),cd(69.25,70.55,"સામે જોયું...",[("રાજાની ",0),("નજર",1)]),cd(70.7,71.65,"રસ્તો બદલ્યો!",[("અને ",0),("વળી ગયો",1)]),cd(71.85,73.8,"ઝાડીમાં ગાયબ!",[("શાંતિથી ",0),("ચાલ્યો ગયો",1)]),cd(74.2,75.85,"મર્યાદા રાખી!",[("સિંહે ",0),("પોતાની",1)]),
cd(79.75,81.5,"વન વિભાગ, જવાબ આપો",[("સીધો ",0),("સવાલ",1)]),cd(86.6,87.6,"કોમેન્ટમાં લખજો",[("તમારો ",0),("જવાબ શું?",1)])]
HITS=(9.3,12.0,21.0,22.5,25.4,27.25,28.45,30.95,31.75,37.1,38.3,39.9,42.9,45.7,47.05,56.1,57.1,60.95,63.1,76.0,77.3,81.7,82.7,84.9,87.8)
def head():
    a,b="મોહબતપરા","જિ. ગીર સોમનાથ";f,g_=F(108),F(38,0);w=int(max(tl(a,f),tl(b,g_)))+70;h=168;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g_,fill=DK,anchor="mm");return np.array(im)
HD=head()
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L=L.crop(L.getbbox());L.thumbnail((640,470),Image.LANCZOS);y=50;e.paste(L,((W-L.width)//2,y),L);y+=L.height+60
    d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=110;f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=72;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm");d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()


def foot(f,p,u,ts):
    c,st,sp,z,ring,dx,dy=p;z*=1+.02*u;x,y=lionxy(c,ts);q,(ox,oy,s)=win(f,W,PH,x+dx,y+dy,z)
    if ring and ts*30<len(TR[c]):
        k=(np.interp(ts,[0,6,10,13,14.6],[13,20,30,42,62]) if c=="b" else 78);ry=k*(1.25 if c=="b" and ts<13.4 else .8 if c=="b" else .62)
        e=((x-ox)*s,(y-oy)*s);r=ease(u/.35);al=1-ease((u-1.6)/.4)
        if al>0:
            o=q.copy();cc=(int(e[0]),int(e[1]));ax=(int(k*s*(1.4-.4*r)),int(ry*s*(1.4-.4*r)));cv2.ellipse(o,cc,ax,0,-90,-90+360*r,(255,255,255),16,cv2.LINE_AA);cv2.ellipse(o,cc,ax,0,-90,-90+360*r,(28,14,200),9,cv2.LINE_AA);q=cv2.addWeighted(o,al,q,1-al,0)
    o=np.zeros((H,W,3),np.uint8);o[:PH]=q;return o
def raw(sc,fs,t,mute):
    n,p,a,b=sc;u=t-a
    if n=="t": q=foot(fs[0],p,u,p[1]+u*p[2])
    elif n=="s":
        q=np.full((H,W,3),255,np.uint8);xa,ya=lionxy("a",p[0]+u*p[2]);xb,yb=lionxy("b",p[1]+u*p[2])
        q[:PH,:955]=win(fs[0],955,PH,xa,ya+60,1.25)[0];q[:PH,965:]=win(fs[1],955,PH,xb,yb+60,1.7)[0]
    elif n in fv: q=fv[n](t,a,b,fs[0],p[1]+u*p[2])
    else: q=fn[n](t,a,b)
    if mute: q=cv2.addWeighted(q,.75,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.25,-3)
    return q
def draw(fr,part,t,n):
    G=t if part=="A" else AL+IN+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G)
    if n in("s","t","PORT"): T.watermark(fr,G)
    if part=="A": T.blit(fr,HD,6,0)
    T.cards(fr,LA if part=="A" else LB,t)
def its(sc,off,n):
    k,p=sc[:2]
    if p is None: return (None for _ in range(n))
    if k=="s": return zip(frames("a.mp4",p[0]+off*p[2],n,p[2]),frames("b.mp4",p[1]+off*p[2],n,p[2]))
    return ((f,) for f in frames(p[0]+".mp4",p[1]+off*p[2],n,p[2]))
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
    put(vs(0,7.5),0);put(load(R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"),AL);put(vs(V0,VE),O);put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
    b=bed(AL);put(fade(b,.2,.3),0);put(fade(bed(TOT-O),.4,.6),O);put(S["stamp"],.1,.9)
    for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
    for a,_,_ in LB: put(S["whoosh"],O+a,.9);put(S["ding"],O+a+.28,.8)
    for v in HITS: put(S["whoosh"],O+B(v)-.1,.6);put(S["stamp"],O+B(v)+.1,.8)
    M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix.wav"],input=M.tobytes())
    out="1_YouTube_Long_Mohabatpara_Sinh_16x9.mp4"
    e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i","mix.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","6M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
    w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
    play(SA,"A",w)
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H},tpad=stop_mode=clone:stop_duration=1","-frames:v",str(int(round(IN*30))),"-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
    play(SB,"C",w)
    for _ in range(int(5.3*FPS)): w(EC)
    e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,round(TOT,2))
