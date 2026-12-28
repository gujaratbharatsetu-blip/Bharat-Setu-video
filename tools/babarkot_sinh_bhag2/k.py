import sys;MODE=sys.argv[1];ST=[float(x) for x in sys.argv[2:]]
import jb,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
def logo0(w):
    l=Image.open(jb.R+"assets/brand/bharat_setu_logo.png").convert("RGBA");l=l.crop(l.getbbox());w=int(w*.80);l=l.resize((w,int(l.height*w/l.width)),Image.LANCZOS)
    im=Image.new("RGBA",(l.width+30,l.height+30));s=Image.new("RGBA",im.size);s.paste((0,0,0,150),(15,18),l.getchannel("A"));im=s.filter(ImageFilter.GaussianBlur(7));im.alpha_composite(l,(15,15));return [np.array(im)]
jb.santa=logo0
from gfx import *
import gfx
V=False;T=Theme(V,"બાબરકોટ, તા. જાફરાબાદ, જિ. અમરેલી");W,H=T.W,T.H;C=T.card;PH_H=H-T.bh
import math
AL,IN=8.2,4.3;B0,BE=8.6,65.4
v=lambda x:x-B0
END=v(BE);TOT=AL+IN+END+5.3
class Clip:
    def __init__(s,p): s.p,s.i,s.c=p,-1,None
    def at(s,t):
        n=max(0,int(t*30+.01))
        if s.c is None or n<s.i or n>s.i+90: s.c=cv2.VideoCapture(s.p);s.c.set(cv2.CAP_PROP_POS_FRAMES,n);s.i=n-1
        while s.i<n:
            ok,f=s.c.read();s.i+=1
            if ok:s.f=f
        return s.f
CL={n:Clip(n+".mp4") for n in("lion","off","p1")}
rd=lambda p,m=2600:(lambda q:cv2.resize(q,None,fx=m/max(q.shape[:2]),fy=m/max(q.shape[:2]),interpolation=cv2.INTER_AREA) if max(q.shape[:2])>m else q)(cv2.imread(p))
G_=jb.R+"assets/graphics/gir_lions/"
PH={"group":cv2.imread("group.jpg"),"sank":rd("sank.jpg"),"face":rd(G_+"lion_face_vivek_doshi.jpg"),"road":rd(G_+"lioness_road_mihir_kalyani.jpg")}
LI=[(0,207,418),(2,232,415),(3,263,392),(4,280,394),(5,279,411),(6,271,415),(7,255,413),(8,247,401),(9,271,404),(10,285,411),(11,261,430),(12,257,437),(13,265,453),(14,287,457),(15.3,303,458)]
lx=lambda t:tuple(float(np.interp(t,[k[0] for k in LI],[k[i] for k in LI])) for i in(1,2))
mutef=lambda q:cv2.addWeighted(q,.72,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.28,-3)
bgr=lambda im:np.array(im.convert("RGB"))[...,::-1].copy()
def lab(t):
    f=F(32,0);w=int(tl(t,f))+40;l=Image.new("RGBA",(w,62));d=ImageDraw.Draw(l);d.rounded_rectangle((0,0,w-1,61),10,fill=(20,20,26,205));d.text((w/2,33),t,font=f,fill="white",anchor="mm");return np.array(l)
LB={"lion":lab("વાયરલ વીડિયો"),"face":lab("ફાઇલ ફોટો"),"road":lab("ફાઇલ ફોટો"),"sank":lab("ગાંધીનગર, ફાઇલ ફોટો")}
def head():
    a,b="બાબરકોટ","તા. જાફરાબાદ, જિ. અમરેલી";f,g=F(100),F(38,0);w=int(max(tl(a,f),tl(b,g)))+70;h=160;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
HD=head();HX,HY=6,0
LA=[(0,1.0,C("યાદ છે આ ભાઈ?",[("બાબરકોટનો ",0),("વાયરલ વીડિયો",1)])),(1.1,3.1,C("સાવજ સામે ધોકો!",[("જંગલના રાજા ",0),("સામે",1)])),(3.25,4.7,C("હાથમાં ધોકો!",[("ત્યારે ",0),("આવો રુઆબ",1)])),(4.85,6.4,C("મોઢા પર રૂમાલ!",[("અને ",0),("આજે...",1)])),(6.5,AL+1,C("કેમ?",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
F_=(1.12,.5,.5)
SA=[("lion",1.1,1,0,1.05,(1.12,.55,.55)),("lion",9.0,.8,1.05,3.2,"L"),("lion",8.4,.6,3.2,4.75,(1.9,.12,.6)),("group",0,1,4.75,6.45,(2.5,.549,.69)),("group",0,1,6.45,AL,(4.2,.549,.60))]
L=[]
def K(a,b,*x): L.append((v(a),v(b),C(*x)))
def tiles(it,w=1640,h=250,z=52):
    n=len(it);cw=w/n;out=[]
    for k in range(1,n+1):
        im,d,p=base(w,h)
        for i,(e,a) in enumerate(it):
            x=p+cw*(i+.5);f=F(z)
            while tl(a,f)>cw-30: f=F(f.size-2)
            if i: d.line((p+cw*i,p+36,p+cw*i,p+h-36),fill=(214,215,220),width=4)
            if i<k: g=emoji(e,112);im.alpha_composite(g,(int(x-g.width/2),p+22));d.text((x,p+h-56),a,font=f,fill=RED if i==k-1 else DK,anchor="mm")
            else: d.text((x,p+h/2),"?",font=F(110),fill=(214,215,220),anchor="mm")
        out.append(im)
    return out
two=lambda *a:tiles(a,w=1240,z=60)
WB=np.full((H,W,3),(250,249,248),np.uint8)
def pop(fr,a,cx,cy,u):
    if u<=0:return
    z=ease(u/.3)*(1+.12*math.sin(min(1,u/.3)*math.pi));q=cv2.resize(a,None,fx=max(.05,z),fy=max(.05,z),interpolation=cv2.INTER_AREA) if u<.32 else a;T.blit(fr,q,cx-q.shape[1]/2,cy-q.shape[0]/2,min(1,u/.15))
def box(w,h,fn,hot=0):
    im,d,p=base(w,h)
    if hot: d.rounded_rectangle((p,p,p+w,p+h),22,fill=RED)
    fn(im,d,p);return np.array(im)
def txt(d,x,y,s,z,c=DK,b=1,mw=None):
    f=F(z,b)
    while mw and tl(s,f)>mw: f=F(f.size-2,b)
    d.text((x,y),s,font=f,fill=c,anchor="mm")
def stamp(t,z,w,h):
    st=Image.new("RGBA",(w,h));d=ImageDraw.Draw(st);d.rounded_rectangle((8,8,w-8,h-8),24,outline=RED,width=14,fill=(255,255,255,240));d.text((w/2,h/2+6),t,font=F(z),fill=RED,anchor="mm");return np.array(st.rotate(8,Image.BICUBIC,expand=True))
def slam(fr,a,cx,cy,u):
    if u<=0:return
    z=1+1.3*(1-ease(u/.18));q=cv2.resize(a,None,fx=z,fy=z) if u<.18 else a;T.blit(fr,q,cx-q.shape[1]/2,cy-q.shape[0]/2,min(1,u/.08))
STP=stamp("ધરપકડ!",190,820,310)
VW,VH=1180,664
FRM=box(VW+24,VH+24,lambda im,d,p:d.rounded_rectangle((p,p,p+VW+24,p+VH+24),22,outline=RED,width=12))
P1=box(480,250,lambda im,d,p:(txt(d,p+240,p+95,"ભાગ 1",130,RED),txt(d,p+240,p+200,"26 ડિસેમ્બર",60,DK,0)))
P2=box(480,300,lambda im,d,p:(txt(d,p+240,p+95,"અમારો સવાલ",70,"white"),txt(d,p+240,p+210,"ક્યારે પકડાશે?",84,"white",mw=440)),1)
def REC(t,a,b):
    fr=WB.copy();x,y=670,235;tt=23.2+(t-a);f=CL["p1"].at(tt);T.blit(fr,FRM,x-42,y-42);fr[y:y+VH,x:x+VW]=cv2.resize(f,(VW,VH),interpolation=cv2.INTER_AREA)
    pop(fr,P1,340,370,t-a+.12 if t-a>.0 else .3);pop(fr,P2,340,710,t-v(12.0));slam(fr,STP,x+VW/2,y+VH/2-30,t-v(17.17));return fr
HE=[np.array(emoji("❤️",z)) for z in(46,62,80)];PW_,PHH=486,858
_r=Image.new("RGBA",(150,54));ImageDraw.Draw(_r).text((4,28),"REC",font=F(40,0),fill="white",anchor="lm");RECT=np.array(_r)
def PHONE(t,a,b):
    u=t-a;f=CL["lion"].at(7.0+u);q=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(f[300:570],(480,270)),(0,0),9),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.5);X,Y=W//2-PW_//2,22
    cv2.rectangle(q,(X-16,Y-8),(X+PW_+16,H),(24,22,20),-1,cv2.LINE_AA);g=cv2.resize(f,(PW_,PHH),interpolation=cv2.INTER_CUBIC);q[Y+10:Y+10+PHH,X:X+PW_]=cv2.addWeighted(g,1.4,cv2.GaussianBlur(g,(0,0),2),-.4,0)
    if int(u*2)%2==0: cv2.circle(q,(X+36,Y+50),13,(40,30,235),-1,cv2.LINE_AA)
    T.blit(q,RECT,X+58,Y+24)
    for i in range(11):
        s=u*1.1-i*.3
        if s>0: s%=3.2;h=HE[i%3];x=(X+PW_+60 if i%2 else X-150)+40*np.sin(s*3+i)+(i*37%130)*(1 if i%2 else -1);T.blit(q,h,x,H-160-s*300,min(1,(3.2-s)))
    return q
pan=lambda e,a_,b_,hot=0,w=720,h=600:box(w,h,lambda im,d,p:(im.alpha_composite(emoji(e,220),(int(p+w/2-110),p+45)),txt(d,p+w/2,p+375,a_,88,"white" if hot else DK,mw=w-50),txt(d,p+w/2,p+500,b_,80,"white" if hot else GR,0,mw=w-50)),hot)
def hd(s,c=DK): im=Image.new("RGBA",(W,H));txt(ImageDraw.Draw(im),800,110,s,110,c,mw=1400);return np.array(im)
SH_=hd("રીલ સ્ટારનું ગીત",RED);S1=pan("👍","લાઈક લેવા","ગ્યા'તા");S2=pan("📁","ને કેસ લઈને","આવ્યા!",1)
def nt(c,s): im=Image.new("RGBA",(s+20,s+30));ImageDraw.Draw(im).text((s//2+10,s//2+15),c,font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",s),fill=RED+(255,),anchor="mm");return np.array(im)
from PIL import ImageFont
NN=[nt("♪",90),nt("♫",100)]
def SONG(t,a,b):
    fr=WB.copy();T.blit(fr,SH_,0,0);bob=lambda p:14*math.sin((t-a)*9+p);pop(fr,S1,540,560+bob(0),t-a+.1);pop(fr,S2,1380,560+bob(1.6),t-v(37.75))
    for i in range(7): ph=((t*.45+i*.143)%1);T.blit(fr,NN[i%2],60+i*285+30*math.sin(t*4+i),PH_H-110-ph*760,.55*math.sin(ph*math.pi))
    return fr
def pframe(img,name,role):
    w,h=700,560;b=16;sh=150;w_,h_=w+2*b,h+2*b+sh;im=shadowed(w_,h_);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w_,30+h_),20,fill="white");im.paste(Image.fromarray(cv2.resize(img,(w,h),interpolation=cv2.INTER_CUBIC)[...,::-1]),(30+b,30+b));y=30+b+h
    d.rounded_rectangle((30,y+8,30+w_,30+h_),20,fill=RED);d.rectangle((30,y+8,30+w_,y+40),fill=RED);txt(d,30+w_/2,y+58,name,70,"white",mw=w_-40);txt(d,30+w_/2,y+125,role,42,"white",0,mw=w_-40);return np.array(im)
_f=CL["lion"].at(9.2).copy();TH_=pframe(_f[300:300+300,20:20+375],"ત્યારે: ધોકો","સાવજ સામે")
NW_=pframe(PH["group"][585:585+272,1255:1255+340],"હવે: કોર્ટ","મોઢા પર રૂમાલ")
CH=lambda t,ok:box(640,120,lambda im,d,p:txt(d,p+320,p+66,t,76,"white" if ok else DK),ok)
C1,C2=CH("ધોકો: નહીં ચાલે",0),CH("જવાબ: આપવો પડે!",1)
def BA(t,a,b):
    fr=WB.copy();pop(fr,TH_,450,430,t-a+.12);pop(fr,NW_,1240,430,t-v(41.35));pop(fr,C1,450,905,t-v(43.2));pop(fr,C2,1240,905,t-v(44.1));return fr
gfx.MapScene.PIN=(692,896);ms=MapScene(T)
K(17.75,19.2,"જાફરાબાદ વનવિભાગ",[("અમરેલી ",0),("જિલ્લો",1)]);K(19.35,21.65,"ઉમેશ સાંખટની ધરપકડ",[("ઉમેશ નાગજીભાઈ સાંખટ, ",0),("આરોપી",1)])
K(21.95,23.8,"રીલનું ચક્કર!",[("આરોપ ",0),("શું છે?",1)]);K(23.95,25.7,"સિંહ સામે ધોકો!",[("ધોકો ઉગામ્યાનો ",0),("આરોપ",1)])
K(30.15,32.75,"સિંહની બોડમાં હાથ?",[("કહેવત: ",0),("ન નખાય!",1)])
K(45.25,47.6,"કોર્ટ તરફ રવાના",[("રજૂ કરવા ",0),("લઈ જવાયો",1)]);K(47.85,50.7,"ફેંસલો કોર્ટ કરશે",[("ગુનો સાબિત થવો ",0),("હજી બાકી",1)])
K(51.0,52.65,"એક જવાબ બાકી!",[("મામલો ",0),("પૂરો નથી",1)]);K(52.9,54.8,"સરકાર, જવાબ આપો!",[("ગાંધીનગરને ",0),("સીધો સવાલ",1)])
K(55.1,58.2,"ધોળા દિવસે!",[("ધોકો લઈને ",0),("સાવજ સુધી",1)]);K(58.45,60.7,"પેટ્રોલિંગ ક્યાં હતું?",[("વનવિભાગ, ",0),("જવાબ આપો",1)])
K(64.5,65.6,"કોમેન્ટમાં લખજો!",[("તમે ",0),("શું માનો છો?",1)])
S_=[States(T,tiles([("📱","વીડિયો વાયરલ"),("📜","RFOનો આદેશ"),("⚖️","ગુનો નોંધાયો")]),[v(25.95),v(27.1),v(28.7)],v(29.9)),
States(T,two(("🦁","સિંહ: જવા દીધો"),("⚖️","કાયદો: ન છોડ્યો!")),[v(33.15),v(34.85)],v(36.2)),
States(T,two(("⚖️","આરોપી: ધરપકડ"),("❓","બેદરકારી: હિસાબ કોનો?")),[v(60.95),v(62.55)],v(64.35))]
SC=[("REC",0,1,0,v(17.65),None),("MAP",0,1,v(17.65),v(19.25),None),("off",6.7,1,v(19.25),v(21.75),(1.05,.45,.5)),("PHONE",0,1,v(21.75),v(25.8),None),("off",.6,1,v(25.8),v(30.0),F_),
("face",0,1,v(30.0),v(33.0),(1.0,.5,.42)),("lion",11.0,1,v(33.0),v(36.3),"R"),("SONG",0,1,v(36.3),v(39.45),None),("BA",0,1,v(39.45),v(45.1),None),
("off",8.1,.85,v(45.1),v(47.7),(1.05,.45,.5)),("group",0,1,v(47.7),v(50.8),(1.1,.5,.5)),("sank",0,1,v(50.8),v(54.9),(1.0,.5,.5)),("lion",5.0,1,v(54.9),v(58.3),"R"),
("road",0,1,v(58.3),v(60.85),(1.0,.5,.5)),("group",0,1,v(60.85),v(62.45),(1.9,.54,.62)),("face",0,1,v(62.45),v(64.4),(1.35,.5,.42)),("lion",13.2,.9,v(64.4),END+.03,(1.0,.5,.52))]
def ring(fr,x,y,r,u):
    g=ease(u/.35);n=(int(r*(1.4-.4*g)),int(r*.72*(1.4-.4*g)))
    for c,w in(((255,255,255),16),((28,14,200),9)): cv2.ellipse(fr,(int(x),int(y)),n,0,-90,-90+360*g,c,w,cv2.LINE_AA)
FN=dict(MAP=lambda t,a,b:ms.frame(t,a,b),REC=REC,PHONE=PHONE,SONG=SONG,BA=BA)
def raw(s,t):
    k=s[0];u=max(0,t-s[3]);p=u/(s[4]-s[3])
    if k in FN: return FN[k](t,s[3],s[4])
    if k in PH: z,cx,cy=s[5];return T.fit(PH[k],cx,cy,z*(1+.07*p),0)
    tc=s[1]+u*s[2];f=CL[k].at(tc);c=s[5]
    if isinstance(c,str):
        X,Y=lx(tc);z=(1.35 if c=="L" else 1.0)*(1+.05*p);cw=480/z;ch=cw*H/W;ccx=X-(70 if c=="L" else 20);ccy=Y+(18 if c=="L" else 30);x0=np.clip(ccx-cw/2,0,480-cw);y0=np.clip(ccy-ch/2,0,848-ch);q=T.fit(f,ccx/480,ccy/848,z,0)
        if c=="R": ring(q,(X-x0)*W/cw,(Y-y0)*W/cw,175 if tc>7 else 120,u-.3) if u>.3 else 0
    else: q=T.fit(f,c[1],c[2],c[0]*(1+.05*p),0)
    return mutef(q) if s in SA else q
def over(fr,part,t,s):
    G=t if part=="A" else AL+IN+t;k=s[0];T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G)
    if k in("lion","face","road","sank"): T.blit(fr,T.wm,*((40,600) if k=="face" else (W-T.wm.shape[1]-40,560)),.75)
    elif k in("off","group"): T.blit(fr,T.wm,40,560 if k=="off" else 130 if part=="C" else 640,.75)
    if k in LB: T.blit(fr,LB[k],20,20 if part=="C" else 215)
    if part=="A": T.blit(fr,HD,HX,HY)
    T.cards(fr,LA if part=="A" else L,t)
    if part=="C":
        for q in S_: q.draw(fr,t)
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
if ST:
    o=[]
    for x in ST:
        
        part,t=("A",x) if x<AL else ("C",x-AL-IN);S=SA if part=="A" else SC
        if part=="C" and t>=END: o.append(endcard());continue
        s=[s for s in S if s[3]<=t<s[4]][0];fr=raw(s,t);over(fr,part,t,s);o.append(fr)
    n=5 if V else 4;r=[cv2.resize(x,(390,693) if V else (640,360),interpolation=cv2.INTER_AREA) for x in o]
    while len(r)%n: r.append(np.zeros_like(r[0]))
    cv2.imwrite(f"st_{MODE}.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));print(AL+IN,END,TOT);sys.exit()
S=sfx();t_=np.arange(int(1.1*SR))/SR;S["boom"]=st2(np.sin(2*np.pi*(48*t_+14*np.exp(-t_*9)))*np.exp(-t_*4)*.42)
t_=np.arange(int(.7*SR))/SR;S["boing"]=st2(np.sin(2*np.pi*(170*t_+(9*np.sin(2*np.pi*7*t_)*np.exp(-t_*4))))*np.exp(-t_*5)*.22);t_=np.arange(int(.16*SR))/SR;S["kick"]=st2(np.sin(2*np.pi*(50*t_+3*np.exp(-t_*40)))*np.exp(-t_*20)*.32)
M=np.zeros((int(TOT*SR),2),np.float32)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)])
mu=load("bed.mp3");mu=np.concatenate([mu[:int(74*SR)]]*2);mu*=.032/np.sqrt((mu**2).mean())
bg=lambda T:fade(mu[:int(T*SR)],.2,.6)
O=AL+IN;IR=jb.R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"
put(vs(0,8.1),0);put(bg(AL),0);put(S["boom"],0)
for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["boom" if a==4.85 else "ding"],a+.2,.8)
put(load(IR),AL);put(vs(B0,BE),O);put(bg(TOT-O),O);put(load(jb.R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
for a,_,_ in L: put(S["whoosh"],O+a,.75);put(S["ding"],O+a+.25,.7)
for w_ in S_:
    for x in w_.times: put(S["whoosh"],O+x,.7);put(S["ding"],O+x+.1,.45)
for x,n in((12.0,"whoosh"),(12.1,"ding"),(17.2,"stamp"),(17.2,"boom"),(22.0,"boing"),(36.4,"boing"),(37.8,"stamp"),(39.2,"boing"),(39.5,"whoosh"),(41.35,"whoosh"),(41.45,"boom"),(43.2,"ding"),(44.1,"stamp"),(52.9,"boom"),(58.5,"boom"),(62.6,"boing")): put(S[n],O+v(x),1.)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix_169.wav"],input=M.tobytes())
out="1_YouTube_Long_Babarkot_Sinh_Bhag2_16x9.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","5M","-bufsize","12M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SA,"A",w)
e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",IR,"-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout);play(SC,"C",w);E_=endcard()
for _ in range(int(5.3*FPS)): w(E_)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
