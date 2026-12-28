# Rajula cold wave (cattle at a bonfire, 108 staff): 16:9 long video. python3 k.py [preview seconds]
# Needs voice.wav (../voice_clean.sh), a.mp4 b.mp4 (cattle), c.mp4 (108 staff), fog.png (assets/generated/2026-12-13-top5/cold_foggy_morning_symbolic.png)
import sys,os,math,json
from PIL import Image,ImageDraw,ImageFilter
import numpy as np
import jb
def lg(w):
    L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L=L.crop(L.getbbox());L=L.resize((w,int(L.height*w/L.width)),Image.LANCZOS)
    im=Image.new("RGBA",(L.width+24,L.height+24));s=Image.new("RGBA",im.size);s.paste((0,0,0,130),(12,15),L.getchannel("A"));im=Image.alpha_composite(s.filter(ImageFilter.GaussianBlur(5)),im);im.alpha_composite(L,(12,12));return [np.array(im)]
R=jb.R;jb.santa=lg
from gfx import *
STILL=[float(x) for x in sys.argv[1:]];T=Theme(False,"રાજુલા, જિ. અમરેલી");W,H=T.W,T.H;PH=H-T.bh;C_=T.card
AL,IN,V0,VE=8.95,4.3,9.40,98.72;B=lambda v:v-V0;END=B(VE);TOT=AL+IN+END+5.3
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


MapScene.PIN=(727,862);MS=MapScene(T);GT=tag("ગ્રાફિક્સ");FT=tag("પ્રતીકાત્મક ચિત્ર")
KL=box(560,190,lambda im,d,p:(txt(d,p+280,p+72,"રાજુલા",120,RED),txt(d,p+280,p+155,"જિલ્લો અમરેલી",46,GR,0)))
def MAP(t,a,b): fr=MS.frame(t,a-.4,b);pop(fr,KL,W/2+430,H*.46-20,t-a-.35);return fr
_c=lambda c:cv2.cvtColor(np.uint8([[c]]),cv2.COLOR_RGB2BGR)[0,0].tolist()
rng=np.random.default_rng(3);FL=rng.random((70,4))
def snow(fr,t,n=70):
    for x,y,s,p in FL[:n]:
        X=int((x*W+40*math.sin(t*1.3+p*6))%W);Y=int((y+t*(.06+.12*s))%1*PH);cv2.circle(fr,(X,Y),int(3+7*s),(238,214,190),-1,cv2.LINE_AA)
# comic shivering blanket (own drawing)
def blanket():
    k=2;im=Image.new("RGBA",(640*k,560*k));d=ImageDraw.Draw(im);S_=lambda *v:tuple(x*k for x in v)
    d.rounded_rectangle(S_(30,40,610,520),90*k,fill=(170,30,44))
    for i in range(5):
        x=80+i*110;d.rectangle(S_(x,44,x+34,516),fill=(226,178,62) if i%2 else (32,58,120))
    for y in(150,400): d.rectangle(S_(32,y,608,y+18),fill=(245,232,205))
    for i in range(20): d.line(S_(62+i*27,515,58+i*27,552),fill=(245,232,205),width=7*k)
    d.ellipse(S_(170,150,470,430),fill=(252,240,220),outline=(90,20,30),width=6*k)
    for x in(255,385):
        d.ellipse(S_(x-34,220,x+34,300),fill="white",outline=(40,40,46),width=5*k);d.ellipse(S_(x-13,250,x+13,282),fill=(40,40,46))
    d.line(S_(212,206,284,190),fill=(40,40,46),width=8*k);d.line(S_(356,190,428,206),fill=(40,40,46),width=8*k)
    d.line([(q*k,w_*k) for q,w_ in((250,360),(275,342),(300,360),(325,342),(350,360),(375,342),(395,360))],fill=(178,14,28),width=9*k,joint="curve")
    return np.array(im.resize((640,560),Image.LANCZOS))
BK=blanket()
def bub():
    im=shadowed(820,330,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,850,360),50,fill="white",outline=RED+(255,),width=7);txt(d,440,130,"મને ધાબળો",120,DK,mw=760);txt(d,440,270,"ઓઢાડો!",130,RED);return np.array(im)
BU=bub();BH=hd("રાજુલાની ટાઢ")
def BLK(t,a,b):
    fr=WB.copy();fr[...,2]=(fr[...,2]*.93).astype(np.uint8);snow(fr,t);T.blit(fr,BH,-200,0,min(1,(t-a)/.25));u=t-a;T.blit(fr,BK,150+7*math.sin(u*60),340+4*math.sin(u*47),ease(u/.3))
    if t>B(13.2): 
        i=t-B(13.2);cv2.fillPoly(fr,[np.array([[950,590],[950,680],[800,700]],np.int32)],(255,255,255),cv2.LINE_AA) if i>.25 else None;pop(fr,BU,1330,600,i)
    return fr
LINE=multi(hd("શિસ્ત કોની વધારે?"),[(pan("🐂","તાપણે પશુ","શાંતિથી ઊભાં!"),B(22.75)),(pan("🏢","કચેરીની લાઈન","શિસ્ત જડતી નથી!",1),B(23.8))])
NUM1=multi(hd("નંબર ક્યાં આવ્યો?"),[(pan("🏗️","વિકાસમાં?","સાહેબો જાણે!"),B(39.7)),(pan("🥇","ટાઢમાં","પહેલો નંબર!",1),B(42.95))])
p3=lambda e,a,b,h=0:pan(e,a,b,h,540,560)
CALL=multi(hd("108ની ફરજ",RED),[(p3("📞","ફોન","રણકે"),B(53.1)),(p3("🔥","તાપણું","પડતું મૂકે"),B(54.5)),(p3("🚑","દોડે","108!",1),B(55.75))])
SIP=multi(hd("ટાઢમાં બોલવાની રીત"),[(pan("☕","એક ચૂસકી","અંદર જાય"),B(65.75)),(pan("🗣️","ત્યારે શબ્દ","બહાર આવે!",1),B(67.4))])
KAH=multi(hd("કહેવત છે..."),[(pan("🗣️","જે","બોલે"),B(69.7)),(pan("🧺","એનાં બોર","વેચાય!",1),B(70.85))])
TAN=multi(hd("તંત્ર, જવાબ આપો!",RED),[(pan("☕","ગરમ ચાનો કપ","બાજુ પર મૂકો"),B(79.9)),(pan("🎤","હવે","જવાબ આપો!",1),B(82.0))])
QT=multi(hd("સીધો સવાલ",RED),[(pan("🏛️","તંત્રને","પૂછે છે રાજુલા",1,900,600),B(78.0))]) if 0 else None
def TQ(t,a,b): fr=WB.copy();pop(fr,TQP,W//2,PH//2+20,t-a);return fr
TQP=box(1100,700,lambda im,d,p:(d.rounded_rectangle((p,p,p+1100,p+700),22,fill=RED),im.alpha_composite(emoji("🏛️",260),(p+420,p+50)),txt(d,p+550,p+420,"સીધો સવાલ",150,"white"),txt(d,p+550,p+590,"તંત્રને",110,"white",0)))
# thermometer falling to 10.8
TH=hd("ટાઢનો હિસાબ");LB_=box(820,560,lambda im,d,p:(txt(d,p+410,p+75,"અમરેલી",100,RED),txt(d,p+410,p+495,"લઘુત્તમ તાપમાન, 21 ડિસેમ્બર",46,GR,0,mw=760)))
SRC=tag("સ્રોત: સંદેશ, 21 ડિસેમ્બર 2026")
_nc={}
def numi(s,z,c):
    if (s,z,c) not in _nc:
        w=int(tl(s,F(z)))+40;im=Image.new("RGBA",(w,int(z*1.5)));txt(ImageDraw.Draw(im),w/2,z*.75,s,z,c);_nc[s,z,c]=np.array(im)
    return _nc[s,z,c]
def THERM(t,a,b):
    fr=WB.copy();snow(fr,t,45);T.blit(fr,TH,0,0,min(1,(t-a)/.25));u=float(np.clip((t-B(34.3))/(B(36.4)-B(34.3)),0,1));u=u*u*(3-2*u);v=25-(25-10.8)*u;x=430;y0,y1=230,760
    sh=lambda c,g:(cv2.rectangle(fr,(x-46-g,y0),(x+46+g,y1),c,-1),cv2.circle(fr,(x,y0),46+g,c,-1,cv2.LINE_AA),cv2.circle(fr,(x,y1+70),92+g,c,-1,cv2.LINE_AA))
    sh((52,45,45),9);sh((255,255,255),0);Y=int(y1-(v/30)*(y1-y0));col=(28,14,178) if v>16 else (200,110,30);cv2.circle(fr,(x,y1+70),72,col,-1,cv2.LINE_AA);cv2.rectangle(fr,(x-24,Y),(x+24,y1+40),col,-1)
    for g in range(0,31,5): yy=int(y1-g/30*(y1-y0));cv2.line(fr,(x+62,yy),(x+96,yy),(80,75,75),4,cv2.LINE_AA);T.blit(fr,numi(str(g),40,GR),x+100,yy-30)
    pop(fr,LB_,1290,560,t-a-.15);n=numi("%.1f°"%v if t>=B(34.2) else "?",250,(30,110,200) if v<16 else DK);T.blit(fr,n,1290-n.shape[1]//2,560-n.shape[0]//2+10,ease((t-a-.3)/.3));T.blit(fr,SRC,30,PH-60);return fr
CT=[("અમરેલી",10.8),("વડોદરા",11.8),("રાજકોટ",12.0),("પોરબંદર",12.6)];BHD=hd("રાજ્યમાં સૌથી ઠંડું કોણ?")
CN=[numi(n,64,RED if i==0 else DK) for i,(n,_) in enumerate(CT)]
def BARS(t,a,b):
    fr=WB.copy();T.blit(fr,BHD,0,0,min(1,(t-a)/.25))
    for i,(n,v) in enumerate(CT):
        y=250+i*165;e=ease((t-a-.15-i*.18)/.5);w=int(v*78*e);T.blit(fr,CN[i],440-CN[i].shape[1],y+12,e);cv2.rectangle(fr,(470,y),(470+w,y+118),(28,14,178) if i==0 else (190,170,150),-1);q=numi("%.1f°"%v,76,"white" if i==0 else DK);T.blit(fr,q,470+w-q.shape[1]-10,y+4,e)
    pop(fr,SG_,1630,330,t-B(38.4));T.blit(fr,SRC,30,PH-60);return fr
SG_=box(400,150,lambda im,d,p:(d.rounded_rectangle((p,p,p+400,p+150),22,fill=RED),txt(d,p+200,p+80,"સૌથી ઠંડું!",78,"white",mw=360)))
VT=box(800,330,lambda im,d,p:(d.rounded_rectangle((p,p,p+20,p+330),9,fill=RED),txt(d,p+410,p+120,"વીડિયો વાયરલ!",112,RED,mw=730),txt(d,p+410,p+255,"સોશિયલ મીડિયામાં",60,GR,0)))
HRT=[np.array(emoji(c,64)) for c in("❤️","🔥","👀")]
VA=list(frames("a.mp4",3.2,130,1.))
def PHONE(t,a,b):
    fr=WB.copy();w,h=470,860;x,y=300,78;cv2.rectangle(fr,(x-22,y-22),(x+w+22,y+h+22),(35,32,32),-1);f=VA[min(129,int((t-a)*30))];cw=int(576*w/h);fr[y:y+h,x:x+w]=sharp(cv2.resize(f[:,395:395+cw],(w,h),interpolation=cv2.INTER_CUBIC))
    T.blit(fr,VT,930,330,ease((t-a)/.3))
    for i in range(6):
        ph=((t*.6+i*.17)%1);T.blit(fr,HRT[i%3],x+w+50+25*math.sin(t*3+i*2),y+h-90-ph*650,math.sin(ph*math.pi))
    return fr
FG=cv2.imread("fog.png")
def FOG(t,a,b): u=(t-a)/(b-a);fr=cv2.multiply(T.fit(FG,.42+.1*u,.4,1.05+.25*u),(.82,.66,.55,0));T.blit(fr,FT,30,H-T.bh-70);return fr
fn=dict(MAP=MAP,BLK=BLK,LINE=LINE,NUM1=NUM1,CALL=CALL,SIP=SIP,KAH=KAH,TAN=TAN,TQ=TQ,THERM=THERM,BARS=BARS,PHONE=PHONE,FOG=FOG)
g=lambda n,a,b:(n,None,B(a),B(b))
FIRE=dict(a=(430,425),b=(385,445))
def myst(f,c):
    """hide who stands by the fire: only the fire stays sharp"""
    h,w=f.shape[:2];s=cv2.resize(f,(w//8,h//8),interpolation=cv2.INTER_AREA);s=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(s,(0,0),7),(w,h),interpolation=cv2.INTER_CUBIC),alpha=.75)
    if c not in _mm: m=np.zeros((h,w),np.uint8);cv2.ellipse(m,FIRE[c],(108,95),0,0,360,255,-1);_mm[c]=(cv2.GaussianBlur(m,(0,0),26).astype(np.float32)/255)[...,None]
    m=_mm[c];return (f*m+s*(1-m)).astype(np.uint8)
_mm={}
def qmark(z):
    im=Image.new("RGBA",(int(z*1.1),int(z*1.4)));ImageDraw.Draw(im).text((im.width/2,im.height/2),"?",font=F(z),fill=RED+(255,),anchor="mm",stroke_width=int(z*.05),stroke_fill="white");return np.array(im)
QM=qmark(420)
# ("t",(clip,start,speed,zoom0,zoom1,cx,cy,mystery 0/1/2 with ?),a,b)
f_=lambda c,s,v,z0,z1,cx,cy,m,a,b:("t",(c,s,v,z0,z1,cx,cy,m),a,b)
F2=lambda c,s,v,z0,z1,cx,cy,m,a,b:f_(c,s,v,z0,z1,cx,cy,m,B(a),B(b))
SA=[f_("b",.1,.7,2.0,1.6,420,410,1,0,2.75),f_("a",3.2,.8,1.6,1.75,440,430,1,2.75,4.5),f_("b",2.2,.8,1.5,1.65,450,430,2,4.5,6.45),f_("a",5.3,.8,1.6,1.8,480,430,2,6.45,7.45),f_("b",3.6,.7,1.6,2.0,420,410,1,7.45,AL)]
SB=[g("MAP",9.4,11.2),g("BLK",11.2,14.8),F2("b",.6,.6,1.9,1.5,420,410,1,14.8,18.0),F2("a",3.2,.8,1.0,1.1,512,290,0,18.0,20.3),F2("b",.2,.55,1.35,1.15,560,300,0,20.3,22.6),g("LINE",22.6,26.5),g("PHONE",26.5,29.95),
F2("b",2.4,.6,1.7,2.1,420,400,0,29.95,32.1),g("THERM",32.1,37.1),g("BARS",37.1,39.65),g("NUM1",39.65,45.1),F2("c",0.,.9,1.0,1.08,424,240,0,45.1,47.2),F2("c",2.2,.9,1.25,1.35,470,230,0,47.2,49.65),F2("c",4.5,.8,1.9,2.1,410,300,0,49.65,52.9),g("CALL",52.9,56.55),F2("c",7.0,.7,1.6,1.7,560,270,0,56.55,60.2),F2("c",5.6,.8,1.0,1.1,424,240,0,60.2,61.75),
g("FOG",61.75,65.6),g("SIP",65.6,69.35),g("KAH",69.35,72.0),F2("a",4.2,.8,1.45,1.6,620,240,0,72.0,74.45),F2("b",2.6,.6,1.1,1.35,480,320,0,74.45,77.35),g("TQ",77.35,79.35),g("TAN",79.35,82.75),F2("a",5.0,.75,1.0,1.15,512,290,0,82.75,86.1),F2("c",1.5,.9,1.0,1.2,424,240,0,86.1,90.3),F2("b",0.,.6,1.6,1.2,430,400,0,90.3,93.45),F2("a",3.4,.8,1.25,1.3,600,280,0,93.45,94.65),("s",None,B(94.65),END)]
LA=[(0,2.6,C_("રાતે તાપણું સળગ્યું!",[("રાજુલાના ",0),("રસ્તા પર",1)])),(2.85,4.4,C_("તાપવા માણસ નહીં!",[("તો પછી ",0),("કોણ?",1)])),(4.6,6.4,C_("કોઈ બીજું જ આવ્યું!",[("તાપણે ",0),("ઊભું રહી ગયું",1)])),(6.55,7.4,C_("કોણ છે આ?",[("તમે ",0),("ઓળખ્યા?",1)])),(7.55,AL+1,C_("જુઓ પૂરો અહેવાલ",[("જવાબ ",0),("અંદર છે",1)]))]
K=lambda a,b,x,*s:(B(a),B(b),C_(x,list(s)))
LB=[K(15.2,17.7,"રસ્તાની કોરે તાપણું",("રાતનો ",0),("સમય",1)),K(18.3,20.2,"તાપવા ઊભાં છે પશુ!",("માણસ નહીં, ",0),("મૂંગાં પશુ",1)),K(20.4,22.5,"ન ધક્કામુક્કી!",("ન વારાનો ",0),("ઝઘડો",1)),K(30.2,32.0,"ટાઢનો હિસાબ",("હવે ",0),("સાંભળો",1)),
K(47.3,49.55,"108નો સ્ટાફ",("એમ્બ્યુલન્સ સેવા, ",0),("રાજુલા",1)),K(49.8,52.8,"ફરજ પર તૈનાત!",("તાપણે હાથ શેકે, ",0),("પણ તૈયાર",1)),K(56.8,58.1,"ટાઢ એમનેય લાગે",("એ પણ ",0),("માણસ છે",1)),K(58.3,60.1,"ઈમરજન્સીને રજા નહીં",("દિવસ હોય ",0),("કે રાત",1)),K(60.3,61.7,"સલામ છે!",("108ના ",0),("સ્ટાફને",1)),K(62.2,65.5,"ચા-કાવાની દુકાને ભીડ",("રાત પડે ",0),("એટલે",1)),
K(72.2,74.4,"મૂંગાં પશુ!",("બોલી ",0),("શકતાં નથી",1)),K(74.7,77.3,"ભાગે આવ્યું તાપણું!",("એ પણ ",0),("રસ્તાનું",1)),K(82.9,86.0,"આશરો ક્યાં?",("રસ્તા પર ઊભેલાં ",0),("પશુઓ માટે",1)),K(86.4,90.2,"વ્યવસ્થા શું?",("108ના સ્ટાફ માટે ",0),("ટાઢથી બચવાની",1)),K(90.5,93.4,"તાપણાના ભરોસે?",("આખું ",0),("રાજુલા",1)),K(93.55,94.6,"કોમેન્ટમાં લખજો",("તમારો ",0),("જવાબ શું છે?",1)),K(94.8,99.9,"રસીદ સુમરા",("અહેવાલ: ",0),("અમરેલી જિલ્લા રિપોર્ટર",1))]
RIGHT=();HITS=(13.2,22.75,23.8,34.3,36.5,38.4,39.7,42.95,53.1,54.5,55.75,65.75,67.4,69.7,70.85,77.6,79.9,82.0)
def head():
    a,b="રાજુલા","તાલુકો રાજુલા, જિ. અમરેલી";f,g_=F(108),F(38,0);w=int(max(tl(a,f),tl(b,g_)))+70;h=168;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g_,fill=DK,anchor="mm");return np.array(im)
HD=head()
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L=L.crop(L.getbbox());L.thumbnail((640,470),Image.LANCZOS);y=50;e.paste(L,((W-L.width)//2,y),L);y+=L.height+60
    d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=110;f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=72;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm");d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()


def foot(f,p,u,d):
    c,st,sp,z0,z1,cx,cy,m=p;r=min(1,u/d);z=z0+(z1-z0)*r
    if m: f=myst(f,c)
    o=np.zeros((H,W,3),np.uint8);o[:PH]=win(f,W,PH,cx,cy,z)[0]
    if m==2: q=QM if u>.3 else cv2.resize(QM,None,fx=max(.05,ease(u/.3)),fy=max(.05,ease(u/.3)));T.blit(o,q,1230-q.shape[1]/2,370-q.shape[0]/2+8*math.sin(u*6))
    return o
def raw(sc,fs,t,mute):
    n,p,a,b=sc;u=t-a
    if n=="t": q=foot(fs[0],p,u,b-a)
    elif n=="s":
        q=np.full((H,W,3),255,np.uint8);q[:PH,:955]=win(fs[0],955,PH,560,290,1.0)[0];q[:PH,965:]=win(fs[1],955,PH,440,240,1.0)[0]
    else: q=fn[n](t,a,b)
    return q
def draw(fr,part,t,n):
    G=t if part=="A" else AL+IN+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G)
    if n in("s","t","FOG"): T.watermark(fr,G)
    if part=="A": T.blit(fr,HD,6,0)
    if n in RIGHT:
        for a,b,im in LB:
            if a<=t<b: i=ease((t-a)/.35);T.blit(fr,im,CARDX-im.shape[1]//2+(1-i)*500,H-T.bh-im.shape[0]-60,i)
    else: T.cards(fr,LA if part=="A" else LB,t)
def its(sc,off,n):
    k,p=sc[:2]
    if k=="t": r=[frames(p[0]+".mp4",p[1]+off*p[2],n,p[2])]
    elif k=="s": r=[frames("a.mp4",3.2+off*.9,n,.9),frames("c.mp4",4+off*.9,n,.9)]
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
    put(vs(0,8.8),0);put(load(R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"),AL);put(vs(V0,VE),O);put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
    b=bed(AL);put(fade(b,.2,.3),0);put(fade(bed(TOT-O),.4,.6),O);put(S["stamp"],.1,.9)
    for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
    for a,_,_ in LB: put(S["whoosh"],O+a,.9);put(S["ding"],O+a+.28,.8)
    for v in HITS: put(S["whoosh"],O+B(v)-.1,.6);put(S["stamp"],O+B(v)+.1,.8)
    M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix.wav"],input=M.tobytes())
    out="1_YouTube_Long_Rajula_Thandi_16x9.mp4"
    e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i","mix.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","6M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
    w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
    play(SA,"A",w)
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H},tpad=stop_mode=clone:stop_duration=1","-frames:v",str(int(round(IN*30))),"-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
    play(SB,"C",w)
    for _ in range(int(5.3*FPS)): w(EC)
    e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,round(TOT,2))
