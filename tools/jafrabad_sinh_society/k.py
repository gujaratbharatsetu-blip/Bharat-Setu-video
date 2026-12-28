# Jafrabad Vivekanand Society lions: 16:9 long video. python3 k.py [preview seconds]. Needs voice.wav (../voice_clean.sh), ab.mp4/bb.mp4 (trk.py, trk2.py, pre.py: kill blurred, tracked)
import sys,os,math,json
from PIL import Image,ImageDraw,ImageFilter
import numpy as np
import jb
def lg(w):
    L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L=L.crop(L.getbbox());L=L.resize((w,int(L.height*w/L.width)),Image.LANCZOS)
    im=Image.new("RGBA",(L.width+24,L.height+24));s=Image.new("RGBA",im.size);s.paste((0,0,0,130),(12,15),L.getchannel("A"));im=Image.alpha_composite(s.filter(ImageFilter.GaussianBlur(5)),im);im.alpha_composite(L,(12,12));return [np.array(im)]
R=jb.R;jb.santa=lg
from gfx import *
STILL=[float(x) for x in sys.argv[1:]];T=Theme(False,"વઢેરા રોડ, જાફરાબાદ, જિ. અમરેલી");W,H=T.W,T.H;PH=H-T.bh;C_=T.card
AL,IN,V0,VE=10.4,4.3,10.7,89.8;B=lambda v:v-V0;END=B(VE);TOT=AL+IN+END+5.3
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

D=json.load(open("track_s.json"));K_=np.hanning(33)[1:-1];K_/=K_.sum()
sm2=lambda a:np.stack([np.convolve(np.pad(np.array(a)[:,j],15,"edge"),K_,"valid") for j in(0,1,2)],1)
TK={"a":sm2(D["a"]),"b":sm2(D["b"])};TF={k:np.array(D[k]) for k in "ab"};FI_={"a":"ab.mp4","b":"bb.mp4"}
MapScene.PIN=(692,896);MS=MapScene(T)
KL=box(560,160,lambda im,d,p:(txt(d,p+280,p+60,"જાફરાબાદ",92,RED),txt(d,p+280,p+130,"જિ. અમરેલી",42,GR,0)))
KT=box(560,170,lambda im,d,p:(d.rounded_rectangle((p,p,p+560,p+170),22,fill=RED),txt(d,p+280,p+62,"વિવેકાનંદ સોસાયટી",66,"white",mw=520),txt(d,p+280,p+130,"વઢેરા રોડ",44,"white",0)))
def MAP(t,a,b): fr=MS.frame(t,a-.4,b);pop(fr,KL,W/2+420,H*.46-60,t-a-.5);pop(fr,KT,W/2+420,H*.46+150,t-B(12.6));return fr
P_=lambda n:cv2.imread(R+n)
PH_={"FACE":P_("assets/graphics/gir_lions/lion_face_vivek_doshi.jpg"),"LION":P_("assets/stock/timbi_gauchar/asiatic_lion_rakesh_arora.jpg")}
for k in PH_:
    q=PH_[k];z=2600/max(q.shape[:2]);PH_[k]=cv2.resize(q,None,fx=z,fy=z,interpolation=cv2.INTER_AREA) if z<1 else q
FT=tag("ફાઇલ ફોટો");GT=tag("ગ્રાફિક્સ")
def PHO(k,z0,z1,cx,cy):
    def f(t,a,b): u=(t-a)/(b-a);fr=T.fit(PH_[k],cx,cy,z0+(z1-z0)*u);T.blit(fr,FT,30,H-T.bh-70);return fr
    return f
GATE=multi(hd("સાવજની એન્ટ્રી"),[(pan("🚧","ગેટ પર એન્ટ્રી?","નથી કરી!"),B(18.4)),(pan("📝","કોઈની મંજૂરી?","નથી લીધી!",1),B(19.65))])
KAH=multi(hd("કહેવત છે..."),[(pan("🦁","સિંહને","કોણ કહે"),B(39.85)),(pan("😷","તારું મોં","ગંધાય?"),B(41.1))])
SAR=multi(hd("જાફરાબાદની નવી કહેવત!",RED),[(pan("🏛️","સરકારને","કોણ કહે"),B(42.7)),(pan("🍽️","સાવજ સોસાયટીમાં","ખાય!",1),B(44.2))])
p3=lambda e,a,b,h=0:pan(e,a,b,h,540,560)
S0=multi(hd("સાવજનું સ્વાગત ગીત",RED),[(p3("🙏","આવો","સાવજ"),B(46.05)),(p3("🪑","બેસો","સાવજ"),B(47.45)),(p3("🏘️","સોસાયટી","તમારી!",1),B(48.65))])
def nt(c,s): im=Image.new("RGBA",(s+20,s+30));ImageDraw.Draw(im).text((s//2+10,s//2+15),c,font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",s),fill=RED+(255,),anchor="mm");return np.array(im)
from PIL import ImageFont
NN=[nt("♪",90),nt("♫",100)]
def SONG(t,a,b):
    fr=S0(t,a,b)
    for i in range(7):
        ph=((t*.45+i*.143)%1);T.blit(fr,NN[i%2],60+i*285+30*math.sin(t*4+i),PH-110-ph*760,.55*math.sin(ph*math.pi))
    return fr
SLP=multi(hd("અને હકીકત?"),[(pan("😨","રહીશો","ફફડે છે"),B(50.35)),(pan("😴","જવાબદારી","ઊંઘે છે!",1),B(51.7))])
DHOL=multi(hd("ગૌરવ કોનું, ઉજાગરા કોના?"),[(pan("🥁","ગૌરવના ઢોલ","સરકાર વગાડે"),B(68.4)),(pan("🌙","રાતના ઉજાગરા","રહીશો કરે?",1),B(70.6))])
GAN=multi(hd("સરકાર અને વનવિભાગ, જવાબ આપો",RED),[(pan("🔢","સાવજ ગણતાં","આવડ્યું"),B(79.45)),(pan("🏘️","સોસાયટી સાચવતાં","ક્યારે આવડશે?",1),B(81.0))])
LI=np.array(emoji("🦁",62));LIG=LI.copy();LIG[...,:3]=LIG[...,:3].mean(2,keepdims=True)*.5+120
def num(y,n,c,w=430,h=300): return box(w,h,lambda im,d,p:(txt(d,p+w/2,p+58,y,62,GR,0),txt(d,p+w/2,p+185,n,190,c)))
N67=num("2020","67",DK);NQ=num("2025","?",RED);NC=[num("2025",str(i),RED) for i in range(67,95)]
P40=box(400,150,lambda im,d,p:(d.rounded_rectangle((p,p,p+400,p+150),22,fill=RED),txt(d,p+200,p+80,"+40%",120,"white")))
HS=layer(lambda im,d:(txt(d,800,75,"રાજુલા, જાફરાબાદ, નાગેશ્રી કાંઠો",84,DK,mw=1450),txt(d,800,165,"સિંહની સંખ્યા, 5 વર્ષમાં કેટલી વધી?",50,RED,0)))
SRC=tag("સ્રોત: સિંહ ગણતરી 2025, ગુજરાત સમાચાર")
def STAT(t,a,b):
    fr=WB.copy();T.blit(fr,HS,0,0,min(1,(t-a)/.25))
    k67=int(np.clip((t-B(55.5))/(B(59.6)-B(55.5)),0,1)*67);n=int(np.clip((t-B(62.5))/.9,0,1)*27)
    for i in range(94):
        x,y=700+(i%13)*88,240+(i//13)*88
        if i<k67: T.blit(fr,LI,x,y)
        elif i>=67 and i-67<n: cv2.circle(fr,(x+31,y+31),42,(28,14,200),-1,cv2.LINE_AA);T.blit(fr,LI,x,y)
    pop(fr,N67,330,400,t-B(59.55))
    if t>=B(62.5): pop(fr,NC[n],330,730,1 if n else .15)
    else: pop(fr,NQ,330,730,t-B(60.5))
    pop(fr,P40,1500,928,t-B(64.3));T.blit(fr,SRC,30,PH-60);return fr
def QUE(t,a,b):
    fr=WB.copy();T.blit(fr,HS,0,0,1);
    pop(fr,Q1,540,600,t-a);pop(fr,Q2,1380,600,t-a-.55);return fr
Q1=box(720,560,lambda im,d,p:(txt(d,p+360,p+80,"2020માં સિંહ",70,GR,0),txt(d,p+360,p+320,"67",330,DK)));Q2=box(720,560,lambda im,d,p:(d.rounded_rectangle((p,p,p+720,p+560),22,fill=RED),txt(d,p+360,p+80,"હવે?",80,"white"),txt(d,p+360,p+320,"?",330,"white")))
_vb=cv2.VideoCapture("bb.mp4");VB=[_vb.read()[1] for _ in range(1020)]
def PHONE(t,a,b):
    fr=WB.copy();w,h=414,870;x,y=330,70;j=int(min(1019,(24.5+(t-a))*30));cv2.rectangle(fr,(x-22,y-22),(x+w+22,y+h+22),(35,32,32),-1);f=VB[j];fr[y:y+h,x:x+w]=cv2.resize(f[70:70+int(576*h/w)],(w,h),interpolation=cv2.INTER_AREA)
    T.blit(fr,VT,850,300,ease((t-a)/.3))
    for i in range(6):
        ph=((t*.6+i*.17)%1);T.blit(fr,HRT[i%3],x+w+60+25*math.sin(t*3+i*2),y+h-90-ph*650,math.sin(ph*math.pi))
    return fr
HRT=[np.array(emoji(c,64)) for c in("😱","📲","👀")]
VT=box(860,330,lambda im,d,p:(d.rounded_rectangle((p,p,p+20,p+330),9,fill=RED),txt(d,p+440,p+120,"વીડિયો વાયરલ!",118,RED,mw=780),txt(d,p+440,p+255,"સોશિયલ મીડિયા પર ચર્ચા",56,GR,0)))
FC=lframe("assets/people/bhupendra_patel_cm_portrait.jpg",(40,20,554,554),660,686,"ભૂપેન્દ્રભાઈ પટેલ","મુખ્યમંત્રી, ગુજરાત")
BGF=cv2.resize(VB[480][330:654],(W,H),interpolation=cv2.INTER_CUBIC);BGF=cv2.GaussianBlur(BGF,(0,0),7)
def CM(t,a,b):
    fr=BGF.copy();i=ease((t-a)/.35);T.blit(fr,FC,90-(1-i)*900,(PH-FC.shape[0])//2,i);return fr
CARDX=1290
fn=dict(MAP=MAP,GATE=GATE,KAH=KAH,SAR=SAR,SONG=SONG,SLP=SLP,DHOL=DHOL,GAN=GAN,STAT=STAT,QUE=QUE,PHONE=PHONE,CM=CM,FACE=PHO("FACE",1.05,1.4,.5,.36),LION=PHO("LION",1.05,1.3,.5,.42))
g=lambda n,a,b:(n,None,a,b)
# ("t",(clip,start,speed,zoom,ring,dy),a,b): footage that follows the tracked lions
f_=lambda c,s,v,z,r,a,b,dy=0:("t",(c,s,v,z,r,dy),a,b)
sp=lambda a,b,x=14.,y=14.:("s",(x,y),a,b)
SA=[f_("b",25.75,.7,1.0,0,0,1.62),f_("b",19.3,.85,1.25,1,1.62,3.5),f_("a",5.0,.9,1.0,0,3.5,5.2),g("FACE",5.2,7.6),g("QUE",7.6,9.02),f_("b",31.2,.9,1.1,0,9.02,AL)]
SB=[g("MAP",0,B(14.85)),f_("b",7.3,.9,1.15,1,B(14.85),B(18.2)),g("GATE",B(18.2),B(20.68)),f_("a",.2,1.,1.05,0,B(20.68),B(21.85)),f_("a",13.2,.9,1.0,0,B(21.85),B(25.1)),sp(B(25.1),B(26.1)),f_("b",12.,.8,1.35,0,B(26.1),B(27.48)),f_("b",25.9,.8,1.0,0,B(27.48),B(28.9)),f_("b",29.2,.85,1.0,0,B(28.9),B(31.4),-128),
f_("a",18.0,.6,1.0,0,B(31.4),B(34.3)),g("PHONE",B(34.3),B(36.5)),f_("b",22.2,.8,1.45,0,B(36.5),B(38.8)),g("KAH",B(38.8),B(42.2)),g("SAR",B(42.2),B(46.0)),g("SONG",B(46.0),B(50.25)),g("SLP",B(50.25),B(53.4)),g("FACE",B(53.4),B(54.7)),g("STAT",B(54.7),B(65.7)),g("LION",B(65.7),B(68.2)),g("DHOL",B(68.2),B(72.6)),
f_("a",13.3,.9,1.0,0,B(72.6),B(75.3)),g("CM",B(75.3),B(79.3)),g("GAN",B(79.3),B(83.0)),f_("a",0.,.95,1.0,0,B(83.0),B(85.55)),f_("b",20.8,.85,1.3,0,B(85.55),B(86.9)),sp(B(86.9),B(88.0),19.,21.),f_("b",31.8,.9,1.05,0,B(88.0),END)]
LA=[(0,1.55,C_("સોસાયટીમાં મહેમાન!",[("જાફરાબાદ, ",0),("વઢેરા રોડ",1)])),(1.7,3.4,C_("એક નહીં, બે સાવજ!",[("વિવેકાનંદ ",0),("સોસાયટીમાં",1)])),(3.6,5.1,C_("રસ્તા વચ્ચે જમણવાર!",[("એક પશુનું ",0),("મારણ",1)])),(5.4,7.5,C_("સાવજ કેટલા વધ્યા?",[("આ પંથકનો ",0),("આંકડો ચોંકાવશે",1)])),(9.1,AL+1,C_("જુઓ પૂરો અહેવાલ",[("આંકડો ",0),("અંત પહેલાં મળશે",1)]))]
LB=[(B(15.1),B(18.1),C_("બે સિંહ ઘૂસી આવ્યા!",[("વિવેકાનંદ સોસાયટી, ",0),("વઢેરા રોડ",1)])),(B(20.75),B(21.8),C_("સીધા અંદર!",[("ન પૂછ્યું, ",0),("ન કહ્યું",1)])),(B(22.1),B(25.0),C_("એક પશુનું મારણ",[("સિંહોએ કર્યું હોવાની ",0),("માહિતી",1)])),(B(26.2),B(27.4),C_("એક સાવજ જમે છે",[("નિરાંતે, ",0),("રસ્તા પર",1)])),(B(27.6),B(28.85),C_("બીજો ચોકી કરે છે!",[("નજર ",0),("ચારેબાજુ",1)])),(B(29.0),B(30.0),C_("પાછળથી વાહન પસાર!",[("આગળ સાવજ, ",0),("પાછળ ટ્રાફિક",1)])),
(B(31.6),B(34.2),C_("વહેલી સવારે આવ્યા?",[("એવી ",0),("આશંકા છે",1)])),(B(36.7),B(38.75),C_("ભયનો માહોલ",[("સ્થાનિક ",0),("રહીશોમાં",1)])),(B(53.5),B(54.65),C_("હવે પેલો આંકડો!",[("સાવજ ",0),("કેટલા વધ્યા?",1)])),(B(65.9),B(68.1),C_("ગુજરાતનું ગૌરવ",[("સાવજ વધે એ ",0),("ખુશીની વાત",1)])),(B(72.75),B(74.05),C_("સાવજનો વાંક નથી",[("તો પછી ",0),("વાંક કોનો?",1)])),(B(74.2),B(75.25),C_("એ તો ભૂખ્યો છે",[("પેટ માટે ",0),("આવ્યો",1)])),(B(75.45),B(76.9),C_("સવાલ વ્યવસ્થાનો!",[("સાવજનો ",0),("નહીં",1)])),(B(77.05),B(79.2),C_("જવાબ આપો!",[("સરકાર ",1),("અને વનવિભાગ",0)])),
(B(83.15),B(85.45),C_("કાલે કોઈ માણસ હશે તો?",[("આજે પશુ, ",0),("કાલે?",1)])),(B(85.65),B(86.85),C_("જવાબદાર કોણ?",[("એક ",0),("ગંભીર પ્રશ્ન",1)])),(B(86.98),B(87.95),C_("કોમેન્ટમાં લખજો",[("તમારો ",0),("જવાબ શું છે?",1)])),(B(88.05),END+1,C_("બ્યુરો રિપોર્ટ",[("ભારત સેતુ, ",0),("જાફરાબાદ",1)]))]
RIGHT=("CM",);HITS=(11.2,12.6,18.4,19.65,34.4,39.85,41.1,42.7,44.2,46.05,47.45,48.65,50.35,51.7,59.55,60.5,62.5,63.4,64.3,68.4,70.6,75.4,79.45,81.0)
def head():
    a,b="જાફરાબાદ","વઢેરા રોડ, જિ. અમરેલી";f,g_=F(108),F(38,0);w=int(max(tl(a,f),tl(b,g_)))+70;h=168;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g_,fill=DK,anchor="mm");return np.array(im)
HD=head()
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L=L.crop(L.getbbox());L.thumbnail((640,470),Image.LANCZOS);y=50;e.paste(L,((W-L.width)//2,y),L);y+=L.height+60
    d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=110;f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=72;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm");d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()

def foot(f,p,u):
    c,st,sp,z,ring,dy=p;z*=1+.02*u;i=int(np.clip((st+u*sp)*30,0,len(TK[c])-1));x,y,s=TK[c][i]
    if c=="b": cx,cy=x+70*s,y-45*s+dy;s_=max(1,s)
    else: cx,cy=(x+80,y-88+dy) if not 8<st+u*sp<12.4 else (288,480)
    q,(ox,oy,k)=win(f,W,PH,cx,cy,z)
    if ring:
        x,y,s=TF[c][i][:3]
        if c=="b": e,ax=(x+72*s,y-32*s),(150*s,88*s)
        else: e,ax=(x+95,y-45),(150,125)
        r=ease(u/.35);m=(int((e[0]-ox)*k),int((e[1]-oy)*k));ax=(int(ax[0]*k*(1.35-.35*r)),int(ax[1]*k*(1.35-.35*r)))
        for co,w in(((255,255,255),16),((28,14,200),9)): cv2.ellipse(q,m,ax,0,-90,-90+360*r,co,w,cv2.LINE_AA)
    o=np.zeros((H,W,3),np.uint8);o[:PH]=q;return o
def raw(sc,fs,t,mute):
    n,p,a,b=sc;u=t-a
    if n=="t": q=foot(fs[0],p,u)
    elif n=="s":
        q=np.full((H,W,3),255,np.uint8);i=[int((s+u)*30) for s in p];A_,B_=TK["a"][i[0]],TK["b"][i[1]];q[:PH,:955]=win(fs[0],955,PH,A_[0]+80,A_[1]-60,1.15)[0];q[:PH,965:]=win(fs[1],955,PH,B_[0]+65,B_[1]-30,1.15)[0]
    else: q=fn[n](t,a,b)
    if mute and n!="QUE": q=cv2.addWeighted(q,.78,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.22,-2)
    return q
def draw(fr,part,t,n):
    G=t if part=="A" else AL+IN+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G)
    if n in("s","t","FACE","LION"): T.watermark(fr,G)
    if part=="A" and n!='QUE': T.blit(fr,HD,6,0)
    if n in RIGHT:
        for a,b,im in LB:
            if a<=t<b: i=ease((t-a)/.35);T.blit(fr,im,CARDX-im.shape[1]//2+(1-i)*500,H-T.bh-im.shape[0]-60,i)
    else: T.cards(fr,LA if part=="A" else LB,t)
def its(sc,off,n):
    k,p=sc[:2]
    if k=="t": r=[frames(FI_[p[0]],p[1]+off*p[2],n,p[2])]
    elif k=="s": r=[frames("ab.mp4",p[0]+off,n),frames("bb.mp4",p[1]+off,n)]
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
    put(vs(0,10.3),0);put(load(R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"),AL);put(vs(V0,VE),O);put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
    b=bed(AL);put(fade(b,.2,.3),0);put(fade(bed(TOT-O),.4,.6),O);put(S["stamp"],.1,.9)
    for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
    for a,_,_ in LB: put(S["whoosh"],O+a,.9);put(S["ding"],O+a+.28,.8)
    for v in HITS: put(S["whoosh"],O+B(v)-.1,.6);put(S["stamp"],O+B(v)+.1,.8)
    M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix.wav"],input=M.tobytes())
    out="1_YouTube_Long_Jafrabad_Sinh_Society_16x9.mp4"
    e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i","mix.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","6M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
    w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
    play(SA,"A",w)
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H},tpad=stop_mode=clone:stop_duration=1","-frames:v",str(int(round(IN*30))),"-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
    play(SB,"C",w)
    for _ in range(int(5.3*FPS)): w(EC)
    e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,round(TOT,2))
