import sys,os,math
from PIL import Image,ImageDraw,ImageFilter
import numpy as np
import jb
def lg(w):
    L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L=L.crop(L.getbbox());L=L.resize((w,int(L.height*w/L.width)),Image.LANCZOS)
    im=Image.new("RGBA",(L.width+24,L.height+24));s=Image.new("RGBA",im.size);s.paste((0,0,0,130),(12,15),L.getchannel("A"));im=Image.alpha_composite(s.filter(ImageFilter.GaussianBlur(5)),im);im.alpha_composite(L,(12,12));return [np.array(im)]
from PIL import Image,ImageDraw,ImageFilter
import numpy as np
R=jb.R;jb.santa=lg
from gfx import *
STILL=[float(x) for x in sys.argv[1:]];T=Theme(False,"એકલધામ, ભરૂડિયા, કચ્છ");W,H=T.W,T.H;PH=H-T.bh
AL,IN,V0=6.6,4.3,11.1;BA,BZ=53.42,63.08;BT=36.5-V0;BE=BT+BZ-BA
B=lambda v:v-V0 if v<=36.55 else v-36.68+BE+.2
END=B(87.65);TOT=AL+IN+END+5.3
WHT=(250,249,248);C_=T.card
def cvr(p,k=None): im=cv2.imread(p);return im[k[1]:k[3],k[0]:k[2]] if k else im
P={"tri":cvr("trishul.jpg"),"post":cvr("src/6403919a-image.jpg"),"face":cvr("src/02fdc225-image.jpg",(0,0,480,430)),"mand":cvr("src/90113d15-image.jpg",(0,130,415,739)),"int":cvr("src/889d3d52-image.jpg")}
CR={"tri":"ફિલ્મની પ્રચાર તસવીર","post":"ફિલ્મનું પોસ્ટર","face":"ફિલ્મનું પોસ્ટર","mand":"એકલધામ, ભરૂડિયા","int":"એકલધામ, ભરૂડિયા"}
def tag(t):
    f=F(30,0);w=int(tl(t,f))+36;im=Image.new("RGBA",(w,50));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,49),9,fill=(25,25,30,205));d.text((w/2,27),t,font=f,fill="white",anchor="mm");return np.array(im)
TG={k:tag(v) for k,v in CR.items()};TG["g"]=tag("ગ્રાફિક્સ")
_c={}
def sized(n,h):
    if (n,h) not in _c:
        q=P[n];k=h/q.shape[0];q=cv2.resize(q,None,fx=k,fy=k,interpolation=cv2.INTER_LANCZOS4);_c[n,h]=cv2.addWeighted(q,1.45,cv2.GaussianBlur(q,(0,0),2.5),-.45,0)
    return _c[n,h]
def bg(n):
    if ("b",n) not in _c:
        q=P[n];h,w=q.shape[:2];c=int(w*9/16);y=max(0,(h-c)//2);e=cv2.resize(q[y:y+c],(240,135),interpolation=cv2.INTER_AREA);_c["b",n]=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(e,(0,0),6),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.6)
    return _c["b",n].copy()
def framed(fr,q,x,y,z=1,cx=.5,cy=.5):
    h,w=q.shape[:2];x,y=int(x),int(y)
    if z!=1: q=cv2.warpAffine(q,np.float32([[z,0,w*cx*(1-z)],[0,z,h*cy*(1-z)]]),(w,h),flags=cv2.INTER_LINEAR)
    cv2.rectangle(fr,(x-9,y-9),(x+w+8,y+h+8),(255,255,255),-1);x0,x1,y0,y1=max(x,0),min(x+w,W),max(y,0),min(y+h,H)
    if x1>x0 and y1>y0: fr[y0:y1,x0:x1]=q[y0-y:y1-y,x0-x:x1-x]
def photo(n,u,h=770,z0=1,rate=.02,cx=.5,cy=.5):
    fr=bg(n);q=sized(n,h);x=(W-q.shape[1])//2;framed(fr,q,x,30,z0+rate*u,cx,cy);T.blit(fr,TG[n],x+14,44);return fr
def full(n,u,cy=.5,z=1.,rate=.03,cx=.5):
    fr=T.fit(P[n],cx,cy,z*(1+rate*u));T.blit(fr,TG[n],30,30);return fr
b=Image.open("bapu.png");k=860/b.height;BP=np.array(b.resize((int(b.width*k),860),Image.LANCZOS))
gr=np.repeat(np.linspace(255,226,H)[:,None],W,1).astype(np.uint8);WB=np.dstack([gr,gr,gr])
def txt(d,x,y,s,z,c=DK,b=1,an="mm",mw=None):
    f=F(z,b)
    while mw and d.textlength(s,f)>mw: f=F(f.size-2,b)
    d.text((x,y),s,font=f,fill=c,anchor=an)
def layer(fn,w=W,h=H):
    im=Image.new("RGBA",(w,h));fn(im,ImageDraw.Draw(im));return np.array(im)
def pop(fr,a,cx,cy,u):
    if u<=0:return
    z=ease(u/.3)*(1+.12*math.sin(min(1,u/.3)*math.pi));q=cv2.resize(a,None,fx=max(.05,z),fy=max(.05,z),interpolation=cv2.INTER_AREA) if u<.32 else a;T.blit(fr,q,cx-q.shape[1]/2,cy-q.shape[0]/2,min(1,u/.15))
def box(w,h,fn,hot=0):
    im,d,p=base(w,h)
    if hot: d.rounded_rectangle((p,p,p+w,p+h),22,fill=RED)
    fn(im,d,p);return np.array(im)
# map
MapScene.PIN=(515,305);MS=MapScene(T);T.V=False
KL=box(260,100,lambda im,d,p:txt(d,p+130,p+54,"કચ્છ",70,RED))
def MAP(t,a,bb):
    fr=MS.frame(t-.0,a-.35,bb);u=t-a-.75
    pop(fr,KL,W/2-270,H*.46+60,t-a-.5)
    if u>0: q=sized("mand",640);i=ease(u/.4);x=1080+(1-i)*800;framed(fr,q,x,70);T.blit(fr,TG["mand"],x+12,82)
    return fr
# censor desk: question
eye=box(560,560,lambda im,d,p:(im.alpha_composite(emoji("👀",300),(p+130,p+50)),txt(d,p+280,p+470,"જોતું હતું?",84,GR)))
slp=box(560,560,lambda im,d,p:(im.alpha_composite(emoji("😴",300),(p+130,p+50)),txt(d,p+280,p+470,"ઝોકાં ખાતું હતું?",72,RED,mw=520)))
CT=layer(lambda im,d:(txt(d,800,110,"સેન્સર બોર્ડ",130,DK),))
def CENS(t,a,bb):
    fr=WB.copy();T.blit(fr,CT,0,0);pop(fr,eye,520,560,t-a-.15);pop(fr,slp,1180,560,t-a-(1.35 if bb-a<2.95 else .8));return fr
Q1=box(1240,360,lambda im,d,p:(txt(d,p+620,p+130,"શું કર્યું હતું?",150,"white"),txt(d,p+620,p+280,"મંજૂરી પહેલાંની વાત",60,"white",0)),1)
def CENQ(t,a,bb): fr=WB.copy();T.blit(fr,CT,0,20);pop(fr,Q1,W/2,520,t-a-.3);return fr
# timeline
def tl_(k):
    def f(im,d):
        txt(d,760,95,"ફિલ્મની બહારની ફિલ્મ!",92,RED);xs=[340,960,1580];d.line((340,430,340+1240*(k-1)/2 if k>1 else 341,430),fill=RED,width=14)
        for i,(e,a_,b_) in enumerate((("🎬","24 ડિસેમ્બર","‘કિંગ’ રિલીઝ"),("📢","25 ડિસેમ્બર","વિરોધ અને નોટિસ"),("✂️","26 ડિસેમ્બર","સીન કપાયો!"))):
            if i<k: d.ellipse((xs[i]-135,295,xs[i]+135,565),fill="white",outline=RED,width=12);q=emoji(e,150);im.alpha_composite(q,(int(xs[i]-q.width/2),int(430-q.height/2)));txt(d,xs[i],660,a_,68,DK);txt(d,xs[i],765,b_,62,RED if i==2 else GR,0)
    return layer(f)
TL=[tl_(k) for k in(1,2,3)]
def TIME(t,a,bb):
    fr=WB.copy();ts=[a,B(48.75),B(52.5)];k=sum(t>=x for x in ts)-1;u=t-ts[k];
    if k and u<.25: T.blit(fr,TL[k-1],0,0)
    T.blit(fr,TL[k],0,0,min(1,u/.25));return fr
# scissors cutting the film strip
SC_=np.array(emoji("✂️",230).transpose(Image.FLIP_LEFT_RIGHT))
def strip():
    q=sized("tri",620);h,w=q.shape[:2];s=np.zeros((800,W+400,4),np.uint8);s[...,3]=255;s[...,:3]=(28,28,32)
    for x in range(20,W+400,80):
        for y in(22,728): cv2.rectangle(s,(x,y),(x+44,y+50),(240,240,240,255),-1)
    for i in range(-1,4):
        x=(W+400)//2-w//2+i*(w+24);x0,x1=max(0,x),min(W+400,x+w)
        if x1>x0: s[90:90+h,x0:x1,:3]=(q if i==1 or i==0 else q)[:,x0-x:x1-x,::-1]
    return s
ST=strip();CUTX=(W+400)//2
def CUT(t,a,bb):
    fr=WB.copy();u=t-a;c=B(54.15)-a;y=105;g=ease((u-c)/.5)*150;L,R_=ST[:,:CUTX],ST[:,CUTX:]
    T.blit(fr,L,-200-g,y);T.blit(fr,R_,CUTX-200+g,y);p=min(1,max(0,u/c))
    if u<c+.25: T.blit(fr,np.rot90(SC_).copy(),W/2-115,860-p*860)
    cv2.line(fr,(W//2,int(980-p*860)),(W//2,905),(28,14,178),5) if g<1 else None
    return fr
QT=box(1500,470,lambda im,d,p:(d.rectangle((p,p+40,p+16,p+430),fill=RED),txt(d,p+90,p+95,"સિદ્ધાર્થ આનંદ",84,RED,1,"lm"),txt(d,p+1430,p+100,"દિગ્દર્શક, ‘કિંગ’",50,GR,0,"rm"),txt(d,p+750,p+240,"કોઈની લાગણી દુભાવવાનો",92,DK),txt(d,p+750,p+365,"ઇરાદો નહોતો",100,DK)))
def QUOTE(t,a,bb): fr=bg("post");pop(fr,QT,W/2,560,t-a-.25);return fr
def pan(e,a_,b_,hot,w=700): return box(w,600,lambda im,d,p:(im.alpha_composite(emoji(e,220),(int(p+w/2-110),p+45)),txt(d,p+w/2,p+375,a_,88,"white" if hot else DK,mw=w-50),txt(d,p+w/2,p+500,b_,72,"white" if hot else GR,0,mw=w-50)),hot)
M1,M2=pan("✅","મૂર્તિ","હટી ગઈ",0),pan("⚠️","ફાઈટ","રહી ગઈ!",1);MH=layer(lambda im,d:txt(d,800,105,"બોર્ડે પહેલાં જ ફેરફાર કરાવ્યો!",96,DK,mw=1400))
def CHG(t,a,bb):
    fr=WB.copy();T.blit(fr,MH,0,0,min(1,(t-a)/.3));pop(fr,M1,560,560,t-B(69.2));pop(fr,M2,1360,560,t-B(70.2))
    if t<B(69.2): pop(fr,DOC,W/2,560,t-a-.35)
    return fr
DOC=box(1000,560,lambda im,d,p:(im.alpha_composite(emoji("📋",230),(p+60,p+150)),txt(d,p+640,p+190,"પ્રમાણપત્ર પહેલાં",74,GR,0),txt(d,p+640,p+320,"સીનમાં સુધારો",88,RED,mw=640),txt(d,p+640,p+440,"(અહેવાલો મુજબ)",50,GR,0)))
S1,S2=pan("💨","ધુમાડો","દેખાયો",0),pan("🔥","આગ","ન દેખાઈ!",1)
def SMOKE(t,a,bb): fr=WB.copy();pop(fr,S1,560,560,t-a-.4);pop(fr,S2,1360,560,t-B(73.0));return fr
D2=layer(lambda im,d:(txt(d,840,115,"ગંભીર પ્રશ્ન",100,RED),txt(d,960,470,"2 દિવસ",300,DK),txt(d,960,730,"રિલીઝ પછી આટલામાં સીન કપાયો",70,GR,0)));D3=layer(lambda im,d:(txt(d,840,115,"ગંભીર પ્રશ્ન",100,RED),txt(d,960,430,"પહેલાં જ",220,DK),txt(d,960,690,"કેમ ન કપાયો?",220,RED)))
def DAYS(t,a,bb):
    fr=WB.copy();x=B(78.2);T.blit(fr,D2,0,0,min(1,(t-a)/.3)*(1-ease((t-x)/.2)))
    if t>x: T.blit(fr,D3,0,0,ease((t-x)/.25))
    return fr
W1,W2=pan("🎬","ફિલ્મ","બનાવનાર?",0),pan("📋","મંજૂરી","આપનાર?",1);WH=layer(lambda im,d:txt(d,800,105,"જવાબદાર કોણ?",130,RED))
def WHO(t,a,bb): fr=WB.copy();T.blit(fr,WH,0,0,min(1,(t-a)/.25));pop(fr,W1,540,570,t-B(81.3));pop(fr,W2,1340,570,t-B(82.3));return fr
def FACE(t,a,bb):
    fr=WB.copy();q=sized("post",690);i=ease((t-a)/.4);framed(fr,q,250-(1-i)*900,40);T.blit(fr,BP,760+(1-i)*1200,PH-860);return fr
fn={"MAP":MAP,"CENS":CENS,"CENQ":CENQ,"TIME":TIME,"CUT":CUT,"QUOTE":QUOTE,"CHG":CHG,"SMOKE":SMOKE,"DAYS":DAYS,"WHO":WHO,"FACE":FACE,
"TRI":lambda t,a,b:full("tri",t-a,.30,1.0,.03),"TRI2":lambda t,a,b:full("tri",t-a,.40,1.35,.04,.25),"INT":lambda t,a,b:full("int",t-a,.42),"MAN":lambda t,a,b:photo("mand",t-a),"POST":lambda t,a,b:full("post",t-a,.52),"FC":lambda t,a,b:full("face",t-a,.36)}
SA=[("CENS",0,0,2.93,1),("bp",8.6,2.93,5.08,1.15),("TRI",0,5.08,AL,1)]
SC=[("MAP",0,0,B(13.3),1),("bp",0.9,B(13.3),B(14.0),1.0),("FACE",0,B(14.0),B(17.1),1),("TRI",0,B(17.1),B(20.4),1),("TRI2",0,B(20.4),B(23.7),1),("bp",27.1,B(23.7),B(27.3),1.0),("bp",31,B(27.3),B(30.0),1.18),("bp",68,B(30.0),B(33.4),1.0),("CENQ0",0,B(33.4),BT,1),
("bp",BA,BT,BT+4.6,1.0),("bp",BA+4.6,BT+4.6,BE+.2,1.16),("FACE",0,BE+.2,B(39.9),1),("INT",0,B(39.9),B(42.0),1),("MAN",0,B(42.0),B(44.2),1),("POST",0,B(44.2),B(46.6),1),("TIME",0,B(46.6),B(53.2),1),("CUT",0,B(53.2),B(55.05),1),
("QUOTE",0,B(55.05),B(59.95),1),("FC",0,B(59.95),B(63.0),1),("CENQ",0,B(63.0),B(65.1),1),("CHG",0,B(65.1),B(71.25),1),("SMOKE",0,B(71.25),B(74.3),1),("DAYS",0,B(74.3),B(80.0),1),("WHO",0,B(80.0),B(83.5),1),("bp",100.8,B(83.5),END,1.0)]
SQ=box(1300,360,lambda im,d,p:(txt(d,p+650,p+130,"સીધો સવાલ",170,"white"),txt(d,p+650,p+285,"શું એને ખબર નહોતી?",70,"white",0)),1)
def CENQ0(t,a,bb): fr=WB.copy();T.blit(fr,CT,0,20);pop(fr,SQ,W/2,520,t-B(35.0));return fr
fn["CENQ0"]=CENQ0
LA=[(3.0,5.0,C_("કચ્છના મહંત",[("સેન્સર બોર્ડને ",0),("સીધો સવાલ",1)])),(5.2,AL+1,C_("જુઓ પૂરો અહેવાલ",[("‘કિંગ’ ",1),("ફિલ્મનો વિવાદ",0)]))]
LC=[(B(13.4),B(17.0),C_("‘કિંગ’ સામે મોરચો",[("યોગી દેવનાથ બાપુ, ",1),("મહંત, એકલધામ",0)])),(B(17.3),B(20.3),C_("વાંધો શેનો?",[("દુર્ગા પૂજાના માહોલમાં ",0),("ફાઈટ",1)])),(B(20.6),B(23.6),C_("હાથમાં ત્રિશૂળ",[("મહિલાઓ સામે ",0),("હીરો",1)])),
(B(23.9),B(29.9),C_("માતાજીનું અપમાન",[("મહંતનો ",0),("આક્ષેપ",1)])),(B(30.2),B(33.3),C_("કડક કાર્યવાહી કરો",[("મહંતની ",0),("માંગ",1)])),(BT+.2,BE+.1,C_("યોગી દેવનાથ બાપુ",[("મહંત, એકલધામ, કચ્છ",0)],"બાઈટ")),
(B(36.9),B(39.8),C_("પહેલો વિરોધ નથી!",[("શાહરુખની ફિલ્મ સામે ",0),("ફરી મોરચો",1)])),(B(40.1),B(44.1),C_("2022: ‘પઠાણ’",[("બહિષ્કારની ",0),("જાહેરાત કરી હતી",1)])),(B(44.5),B(46.5),C_("ફિલ્મની બહારની ફિલ્મ!",[("હવે ",0),("જુઓ",1)])),
(B(60.1),B(62.9),C_("સીન હટાવાયો",[("શાહરુખ ખાને પણ ",0),("વાત સ્વીકારી",1)])),(B(83.7),B(87.6),C_("કોમેન્ટમાં લખજો",[("જવાબદાર ",0),("કોણ?",1)]))]
def rep():
    f,g=F(44,0),F(48);t="એન. વિશ્વકર્મા, કચ્છ જિલ્લા પત્રકાર";a=int(tl("અહેવાલ",f)+50);w=a+int(tl(t,g)+60);h=112;p=30;im=shadowed(w,h,p,16);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),16,fill="white");d.rounded_rectangle((p,p,p+a,p+h),16,fill=RED);d.rectangle((p+a-18,p,p+a,p+h),fill=RED)
    d.text((p+a/2,p+h/2+3),"અહેવાલ",font=f,fill="white",anchor="mm");d.text((p+a+(w-a)/2,p+h/2+4),t,font=g,fill=DK,anchor="mm");return np.array(im)
RP=rep();RT=B(84.7)
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L=L.crop(L.getbbox());L.thumbnail((640,470),Image.LANCZOS);y=50;e.paste(L,((W-L.width)//2,y),L);y+=L.height+60
    d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=110;f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=72;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm");d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()
NW={'FACE','MAP','CENS','CENQ0','CENQ','TIME','CUT','QUOTE','CHG','SMOKE','DAYS','WHO'}
def draw(fr,part,t):
    sc=[s[0] for s in(SA if part=='A' else SC) if s[2]<=t+1e-6<s[3]+.05][0]
    G=t if part=="A" else AL+IN+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G);(sc in NW) or T.watermark(fr,G);T.cards(fr,LA if part=="A" else LC,t)
    if part=="C" and t>=RT: i=ease((t-RT)/.35);T.blit(fr,RP,20-(1-i)*900,20,i)
def raw(s,f,t,mute):
    if s[0]=="bp": q=T.fit(f,.5,.42,s[4]*(1+.035*(t-s[2])/(s[3]-s[2])))
    else: q=fn[s[0]](t,s[2],s[3])
    if mute and s[0]!="CENS": q=cv2.addWeighted(q,.75,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.25,-3)
    return q
def play(S,part,sink):
    prev=None;i=0
    for s in S:
        n=int(round(s[3]*FPS))-i;it=frames("bapu.mp4",s[1],n) if s[0]=="bp" else (None for _ in range(n))
        for j,f in enumerate(it):
            t=i/FPS;fr=raw(s,f,t,part=="A")
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            if j==n-1: last=fr.copy()
            draw(fr,part,t);sink(fr);i+=1
        prev=last
if STILL:
    o=[]
    for x in STILL:
        part,t=("A",x) if x<AL else ("C",x-AL-IN)
        if part=="C" and t>=END: o.append(EC);continue
        s=[s for s in(SA if part=="A" else SC) if s[2]<=t<s[3]][0];f=list(frames("bapu.mp4",s[1]+t-s[2],1))[-1] if s[0]=="bp" else None;fr=raw(s,f,t,part=="A");draw(fr,part,t);o.append(fr)
    r=[cv2.resize(x,(640,360),interpolation=cv2.INTER_AREA) for x in o]
    while len(r)%3: r.append(np.zeros_like(r[0]))
    cv2.imwrite("st.jpg",np.vstack([np.hstack(r[i:i+3]) for i in range(0,len(r),3)]));sys.exit()
M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx()
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);O=AL+IN
put(vs(0,6.56),0);put(load(R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"),AL);put(vs(V0,36.5),O);put(vs(36.68,87.65),O+BE+.2)
put(fade(load("bapu.mp4",BA,BZ,jb.BITE_AF),.03,.08),O+BT);put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
b=bed(AL);put(fade(b,.2,.3),0);put(fade(bed(TOT-O),.4,.6),O);put(S["stamp"],.15,.9);put(S["stamp"],1.35,.9)
for a,_,_ in LA: put(S["whoosh"],a);put(S["ding"],a+.28)
for a,_,_ in LC: put(S["whoosh"],O+a,.9);put(S["ding"],O+a+.28,.8)
for v in(11.85,35.0,48.75,52.5,54.15,55.3,63.3,65.45,69.2,70.2,71.65,73.0,74.4,78.2,81.3,82.3): put(S["whoosh"],O+B(v)-.1,.7);put(S["stamp"],O+B(v)+.1,.9)
put(S["whoosh"],O+RT)
M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix.wav"],input=M.tobytes())
out="1_YouTube_Long_King_Ekaldham_16x9.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i","mix.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","6M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
play(SA,"A",w)
e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H},tpad=stop_mode=clone:stop_duration=1","-frames:v",str(int(round(IN*30))),"-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
play(SC,"C",w)
for _ in range(int(5.3*FPS)): w(EC)
e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,round(TOT,2))
