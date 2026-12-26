import sys;MODE=sys.argv[1];ST=[float(x) for x in sys.argv[2:]]
from gfx import *
from desk import desk
import numpy as np
from jb import RED,GR,DK,F
V=MODE!="169";YT=MODE=="yt";T=Theme(V,"રાજુલા, અમરેલી" if V else "રાજુલા, જિ. અમરેલી");W,H=T.W,T.H;C=T.card
AL,IN,B0=9.95,4.3,10.14;ENDV=74.15;END=ENDV-B0
QE=8.46;VE=(74.36,78.15) if YT else (8.55,9.9);EL=4.0 if YT else 3.1
TOT=QE+EL if V else AL+IN+END+5.3
PH={"RK":cv2.imread("riksha.jpg")}
class Clip:
    def __init__(s,p): s.p,s.i,s.c=p,-1,None
    def at(s,t):
        n=max(0,int(t*30+.01))
        if s.c is None or n<s.i or n>s.i+60: s.c=cv2.VideoCapture(s.p);s.c.set(cv2.CAP_PROP_POS_FRAMES,n);s.i=n-1
        while s.i<n:
            ok,f=s.c.read();s.i+=1
            if ok:s.f=f
        return s.f
_CL={}
def clip(n,k): return _CL.setdefault((n,k),Clip(f"raw/{n}.mp4"))
KA=[(6.4,70,690),(7,195,600),(7.5,268,480),(8,309,410),(8.5,370,365),(9,383,355),(10,378,317),(11,347,317),(12,297,305),(13,277,305),(14,280,317),(15,308,358),(16,325,400),(17,263,400),(18,242,442),(19,207,483),(20,227,525),(21,223,558),(22,240,640)]
KR=[(6.4,125),(8,112),(9,100),(12,95),(15,100),(18,112),(20,122),(22,140)]
at=lambda t:tuple(float(np.interp(t,[k[0] for k in KA],[k[i] for k in KA])) for i in(1,2))
def grade(q,mute):
    q=cv2.addWeighted(q,1.4,cv2.GaussianBlur(q,(0,0),4),-.4,0)
    return cv2.addWeighted(q,.65,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.35,-4) if mute else q
def win(f,w,h,cx,cy,z):
    fh,fw=f.shape[:2];cw=fw/z;ch=cw*h/w
    if ch>fh/z: ch=fh/z;cw=ch*w/h
    x=np.clip(cx*fw-cw/2,0,fw-cw);y=np.clip(cy*fh-ch/2,0,fh-ch);k=w/cw
    return cv2.warpAffine(f,np.float32([[k,0,-x*k],[0,k,-y*k]]),(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),x,y,k
def chase(tc,u,z,mute,ring,cxy=None):
    f=clip("A","a").at(tc)
    if cxy: cx,cy=cxy
    else:
        p=np.mean([at(tc+d) for d in(-.6,-.3,0,.3,.6)],0);cx,cy=p[0]/564,(p[1]+(0 if V else 12))/850
        if V: z*=1.3;cy=p[1]/850+.10/z
    q,x,y,k=win(f,W,H,cx,cy,z*(1+.02*u));q=grade(q,mute)
    if ring:
        X,Y=at(tc);r=float(np.interp(tc,[k_[0] for k_ in KR],[k_[1] for k_ in KR]))*(1+.04*np.sin(u*6));p=(int((X-x)*k),int((Y-y)*k));a=.92*ease((u-.1)/.25);o=q.copy()
        for c,w in(((255,255,255),13),((28,14,200),7)): cv2.ellipse(o,p,(int(r*.62*k),int(r*k)),0,0,360,c,w,cv2.LINE_AA)
        cv2.addWeighted(o,a,q,1-a,0,q)
    return q
def one(n,tc,u,d,a,b,mute):
    e=min(1,u/d);e=e*e*(3-2*e);cx,cy,z=[a[i]+(b[i]-a[i])*e for i in range(3)];return grade(win(clip(n,"o").at(tc),W,H,cx,cy,z)[0],mute)
def tri(ps,u,mute):
    q=np.full((H,W,3),255,np.uint8);n=len(ps);g=10;w=(W-g*(n-1))//n
    for i,(c,t0,sp,cx,cy,z) in enumerate(ps):
        f=PH["RK"] if c=="RK" else clip(c,i).at(t0+u*sp);p=win(f,w,H,cx,cy,z*(1+.012*u))[0];p=p if c=="RK" else grade(p,mute);o=int((1-ease((u-i*.12)/.35))*H)*(1 if i%2 else -1);x=i*(w+g)
        if o>=0: q[o:,x:x+w]=p[:H-o]
        else: q[:H+o,x:x+w]=p[-o:]
    return q
def lab(t):
    f=F(38 if V else 32,0);w=int(tl(t,f))+40;l=Image.new("RGBA",(w,62));d=ImageDraw.Draw(l);d.rounded_rectangle((0,0,w-1,61),10,fill=(20,20,26,205));d.text((w/2,33),t,font=f,fill="white",anchor="mm");return np.array(l)
LF,LVV=lab("ગ્રાફિક્સ"),lab("સીસીટીવી")
def photo(k,u,a,b,mute=0):
    e=u*u*(3-2*u)*.5+u*.5;cx,cy,z=[a[i]+(b[i]-a[i])*e for i in range(3)];im=PH[k];h,w=im.shape[:2];ch=h/z;cw=ch*W/H
    if cw>w/z: cw=w/z;ch=cw*H/W
    x=np.clip(cx*w-cw/2,0,w-cw);y=np.clip(cy*h-ch/2,0,h-ch);s=W/cw;q=cv2.warpAffine(im,np.float32([[s,0,-x*s],[0,s,-y*s]]),(W,H),flags=cv2.INTER_AREA if s<.8 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    if k=="FACE" and mute: q=cv2.addWeighted(q,.72,np.zeros_like(q),0,-8)
    if k=="FARM":   # night with a moving torch
        X,Y=W*(.5+.2*np.sin(u*5)),H*.56;yy,xx=np.mgrid[0:H//4,0:W//4].astype(np.float32);m=np.clip(1.2-np.hypot(xx-X/4,(yy-Y/4)*1.3)/150,0,1);m=cv2.resize((.34+1.0*m*m)*200,(W,H)).clip(0,255).astype(np.uint8);q=cv2.multiply(q,cv2.merge([m,m,m]),scale=1/200);q=cv2.add(q,np.full_like(q,(16,5,3)))
    return q
v=lambda x:x-B0
RKA,RKB=(.5,.42,1.0),(.5,.40,1.3)
FACE=(.5,.19,1.0),(.5,.17,1.18);BOX=(.42,.70,1.0),(.42,.70,1.25)
SA=[("C",0,3.35,7.05,1,1.0,1,1),("C",3.35,5.2,7.1,.55,1.35,1,1),("RK",5.2,6.8,RKA,RKB,1),("O",6.8,AL if not V else QE,"W",3.6,.8,(.47,.42,1.35),(.47,.42,1.6),1)]
if not V: SA[3]=("O",6.8,AL,"B",0,.5,(.5,.21,1.0),(.5,.18,1.2),1)
SC=[("O",0,v(14.62),"G",.5,1,(.5,.36,1.0),(.5,.38,1.12),0),("MAP",v(14.62),v(16.38)),("C",v(16.38),v(18.0),3.7,1,1.0,0,0,(.6,.42)),("RK",v(18.0),v(19.55),(.5,.62,1.0),(.5,.40,1.0),0),("C",v(19.55),v(22.5),6.45,1,1.0,0,1),("C",v(22.5),v(25.5),9.4,.8,1.25,0,1),("C",v(25.5),v(27.2),13.2,1,1.0,0,1),("C",v(27.2),v(29.85),14.9,1,1.25,0,1),
("O",v(29.85),v(32.2),"B",.55,.4,*FACE,0),("ROUTE",v(32.2),v(36.5)),("O",v(36.5),v(38.45),"B",.2,.5,*BOX,0),("RK",v(38.45),v(41.28),(.5,.40,1.25),(.5,.42,1.0),0),
("TRI",v(41.28),v(45.8),[("RK",0,1,.5,.4,1.0),("B",.3,.4,.45,.45,1.0),("W",2.0,1,.45,.4,1.0)],0),("C",v(45.8),v(49.2),26.4,.8,1.02,0,0,(.5,.52)),("TRI",v(49.2),v(52.9),[("W",4.4,.8,.45,.45,1.25),("G",0,1,.5,.42,1.1),("A",26.5,1,.45,.45,1.1)],0),("O",v(52.9),v(54.7),"B",.8,.5,*BOX,0),
("C",v(54.7),v(57.95),27.4,.5,1.02,0,0,(.5,.36)),("O",v(57.95),v(60.2),"B",1.2,.5,(.42,.70,1.25),(.42,.70,1.0),0),("TRI",v(60.2),v(63.0),[("B",6.5,.5,.45,.4,1.0),("W",3,1,.45,.4,1.1)],0),("RK",v(63.0),v(66.35),(.5,.40,1.3),(.5,.42,1.0),0),("O",v(66.35),v(68.85),"B",1.4,.6,(.42,.69,1.0),(.45,.55,1.0),0),("C",v(68.85),v(72.15),17.6,.95,1.0,0,0),("O",v(72.15),END+.02,"G",2.5,1,(.5,.38,1.1),(.5,.36,1.0),0)]
LA=[(0,3.2,C("રિક્ષા રોકાઈ, ભાગ્યો!",[("ઊભી બજારે ",0),("દોટ!",1)])),(3.4,5.1,C("પોલીસ પાછળ!",[("શખ્સ ",0),("આગળ",1)])),(5.25,6.7,C("રિક્ષામાં શું હતું?",[("એવું તે ",0),("શું?",1)])),(6.85,AL+1,C("કોને આપવાનું હતું?",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
L=[]
def K(a,b,*x): L.append((v(a),v(b),C(*x)))
if not V:
    K(10.3,14.5,"બગાસું ખાતાં પતાસું!",[("રાજુલા પોલીસે ",1),("કહેવત સાચી પાડી",0)]);K(15.25,16.3,"રાજુલા",[("અમરેલી ",1),("જિલ્લો",0)]);K(16.5,17.95,"ટ્રાફિક ડ્રાઇવ",[("રાજુલા પોલીસનું ",0),("ચેકિંગ",1)]);K(18.1,19.5,"રોકાઈ એક રિક્ષા",[("ચેકિંગ ",0),("શરૂ",1)]);K(19.7,22.4,"દોટ મૂકી!",[("ચેકિંગ ચાલતું હતું, ",0),("ત્યાં જ",1)])
    K(22.7,25.4,"ઉપર સીસીટીવી!",[("ભાઈ ",0),("ભૂલી ગયા",1)]);K(25.6,27.1,"પાછળ પોલીસ!",[("પીછો ",0),("શરૂ",1)]);K(27.4,29.75,"દબોચી લીધો!",[("ભાગવાનો પ્રયાસ ",0),("નિષ્ફળ",1)])
    K(30.05,32.1,"શાહનવાઝ રફાઈ",[("આરોપી, ",1),("પોલીસના હાથે ઝડપાયો",0)]);K(32.4,36.4,"ઊનાથી રાજુલા",[("ઓટો રિક્ષામાં ગાંજો, ",1),("પોલીસના જણાવ્યા મુજબ",0)])
    K(46.0,49.1,"ડિલિવરી કોને?",[("હવે ",0),("અસલી સવાલ",1)]);K(49.45,52.8,"જશીબેન ચૌહાણ",[("રાજુલાના મકાને ",0),("પહોંચી પોલીસ",1)]);K(53.1,54.6,"ત્યાંથી પણ ગાંજો!",[("મકાનમાંથી ",0),("ઝડપાયો",1)])
    K(63.2,66.25,"ગંભીર પ્રશ્ન",[("ટ્રાફિક ડ્રાઇવ ",0),("ન હોત તો?",1)]);K(66.5,68.75,"કોના દીકરાના હાથમાં?",[("આ ગાંજો ",0),("પહોંચત",1)]);K(69.0,70.9,"કેટલું મોટું નેટવર્ક?",[("બીજો ",0),("ગંભીર પ્રશ્ન",1)]);K(71.1,80,"કોમેન્ટમાં લખજો",[("તમારો ",0),("જવાબ શું?",1)])
def versus(q1,a,ea,b,eb):
    w,h=1240,300;out=[];f=F(66)
    for k in(1,2):
        im,d,p=base(w,h);m=p+w/2
        if k==2: d.rounded_rectangle((m,p,p+w,p+h),22,fill=RED);d.rectangle((m,p,m+30,p+h),fill=RED)
        else: d.line((m,p+40,m,p+h-40),fill=(214,215,220),width=4)
        e=emoji(ea,130);im.alpha_composite(e,(int(p+w/4-e.width/2),p+28));d.text((p+w/4,p+h-68),a,font=f,fill=DK,anchor="mm")
        if k==2: e=emoji(eb,130);im.alpha_composite(e,(int(p+w*3/4-e.width/2),p+28));d.text((p+w*3/4,p+h-68),b,font=f,fill="white",anchor="mm")
        d.ellipse((m-44,p+h/2-44,m+44,p+h/2+44),fill="white",outline=RED,width=5);d.text((m,p+h/2+4),q1,font=F(44),fill=RED,anchor="mm");out.append(im)
    return out
def money(n,t):
    w,h=1000,270;im,d,p=base(w,h);d.rounded_rectangle((p,p,p+20,p+h),9,fill=RED);d.text((p+w/2,p+54),t,font=F(54,0),fill=GR,anchor="mm")
    x=str(n);x=x if len(x)<4 else (x[:-3]+","+x[-3:] if len(x)<6 else x[:-5]+","+x[-5:-3]+","+x[-3:]);d.text((p+w/2,p+172),"₹"+x,font=F(150),fill=RED,anchor="mm");return im
def cnt(n,t,a,b): N=12;S_.append(States(T,[money(int(round(n*(1-(1-i/N)**2)/1000))*1000 if i<N else n,t) for i in range(1,N+1)],[v(a)]+[v(a)+.3+i*.07 for i in range(N-1)],v(b)))
def vsw(q,a,ea,b,eb,t0,t1,t2): S_.append(States(T,versus(q,a,ea,b,eb),[v(t0),v(t1)],v(t2)))
S_=[]
if not V:
    cnt(15000,"ગાંજાની કિંમત",36.55,38.4);cnt(150000,"રિક્ષા સાથે કુલ મુદ્દામાલ",38.65,41.2);cnt(43000,"કુલ ગાંજો જપ્ત",58.1,60.15)
    vsw("કે","સવારી?","🛺","ગાંજો!","📦",41.5,43.4,45.75);vsw("પણ","ગાંજો હાજર","🏠","જશીબેન ફરાર","🏃‍♀️",54.85,56.4,57.9);vsw("+","1 અટકાયત","🚔","1 ની શોધખોળ","🔍",60.35,61.3,62.95);ms=MapScene(T)
P1,P2=(643,911),(726,864);RKE=np.array(emoji("🛺",120).transpose(Image.FLIP_LEFT_RIGHT)) if not V else None
def tag(t,c):
    f=F(56);w=int(tl(t,f))+50;im=Image.new("RGBA",(w,92));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,91),16,fill=c);d.text((w/2,49),t,font=f,fill="white",anchor="mm");return np.array(im)
TU,TR=tag("ઊના",(30,42,92)),tag("રાજુલા",RED)
def route(u,d):
    k=(4.4+.25*u)/ms.K;q=lambda p:np.array((ms.P+ms.K*p[0],ms.P+ms.K*p[1]));A,B=q(P1),q(P2);c=(A+B)/2+np.array((0,55));fr=cv2.warpAffine(ms.map,np.float32([[k,0,W/2-c[0]*k],[0,k,H*.44-c[1]*k]]),(W,H),flags=cv2.INTER_LINEAR,borderValue=(250,249,248))
    s=lambda p:(np.array(p)-c)*k+np.array((W/2,H*.44));a,b=s(A),s(B);m=(a+b)/2+np.array((-30,-110));n=np.linspace(0,1,120)[:,None];cv=(1-n)**2*a+2*n*(1-n)*m+n*n*b;e=min(1,max(0,(u-.4)/2.6));e=e*e*(3-2*e);j=max(2,int(120*e))
    for i in range(0,119,8): cv2.line(fr,tuple(map(int,cv[i])),tuple(map(int,cv[min(119,i+4)])),(190,186,184),8,cv2.LINE_AA)
    cv2.polylines(fr,[cv[:j].astype(np.int32)],False,(28,14,190),14,cv2.LINE_AA)
    for p_,col in((a,(92,42,30)),(b,(28,14,178))): p_=tuple(map(int,p_));cv2.circle(fr,p_,26,(255,255,255),-1,cv2.LINE_AA);cv2.circle(fr,p_,19,col,-1,cv2.LINE_AA)
    T.blit(fr,TU,a[0]-TU.shape[1]/2,a[1]+40);T.blit(fr,TR,b[0]+40,b[1]-46);p=cv[j-1];T.blit(fr,RKE,p[0]-60,p[1]-105+4*np.sin(u*22));return fr
def plate():
    a,b=("રાજુલા","જિ. અમરેલી");f,g=(F(138),F(50,0)) if V else (F(96),F(38,0));w=int(max(tl(a,f),tl(b,g)))+70;h=250 if V else 160;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
HD=plate();HX,HY=(0,170) if V else (6,0)
_i=Image.new("RGBA",(1000,160));desk(ImageDraw.Draw(_i),6,6);RP=np.array(_i.crop(_i.getbbox()))
CAM=()
def raw(s,t):
    k=s[0];u=max(0,t-s[1]);d=s[2]-s[1]
    if k=="MAP": return ms.frame(t,s[1],s[2])
    if k=="ROUTE": return route(u,d)
    if k=="C": return chase(s[3]+u*s[4],u,s[5],s[6],s[7],s[8] if len(s)>8 else None)
    if k=="O": return one(s[3],s[4]+u*s[5],u,d,s[6],s[7],s[8])
    if k=="TRI": return tri(s[3],u,s[4])
    return photo("RK",min(1,u/d),s[3],s[4],s[5])
def over(fr,part,t,s):
    G=t if part=="A" else AL+IN+t;T.blit(fr,T.ov,0,0);T.logo(fr,G);k=s[0]
    if k not in("MAP","ROUTE"): T.watermark(fr,G)
    top=(480 if V else 215) if part=="A" else 30
    if part=="A": T.blit(fr,HD,HX,HY)
    rt=v(72.2)
    if part=="C" and t>=rt: i=ease((t-rt)/.35);T.blit(fr,RP,30-(1-i)*800,30,i)
    elif k=="C": T.blit(fr,LVV,36,top)
    elif k=="ROUTE": T.blit(fr,LF,36,top)
    if V and 3.4<=t<6.7: i=ease((t-3.4)/.35);T.blit(fr,RP,36-(1-i)*800,560,i)
    T.cards(fr,LA if part=="A" else L,t)
    if part=="C":
        for q in S_: q.draw(fr,t)
def play(S,part,sink):
    prev=None;i=0
    for s in S:
        n=int(round(s[2]*FPS))-i
        for j in range(n):
            t=i/FPS;fr=raw(s,max(t,s[1]))
            if prev is not None and j<5 and s[0]!="TRI": fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            if j>=n-1: last=fr.copy()
            over(fr,part,t,s);sink(fr);i+=1
        prev=last
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);l=Image.open(R+"assets/brand/BharatSetu_Logo_MerryChristmas_SantaHat.png").convert("RGBA");l=l.crop(l.getbbox());l.thumbnail((560,440),Image.LANCZOS);y=50;e.paste(l,((W-l.width)//2,y),l);y+=l.height+50;d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=105
    f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm");y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=68;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm");d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
if V:
    src=open("/home/claude/repo/tools/dhoraji_kachro_bhag2/short.py").read()
    exec(src[src.index("def shape("):src.index("if YT: QC=")])
    if YT: QC=boxc(1000,170,40,530,"ગાંજો કોને આપવાનો હતો?",96,RED,"white",24);PL=boxc(860,118,60,1212,"નામ અહીં છે, દબાવો!",66,"white",RED,59)
    else: QC=boxc(1000,170,40,530,"રાજુલાનો પૂરો વિડિયો જુઓ",96,RED,"white",24);PL=boxc(960,124,60,1225,"YouTube પર: ભારત સેતુ ન્યૂઝ",66,"white",RED,59);BIO=boxc(760,96,160,1410,"લિંક અમારા બાયોમાં છે",54,DK,"white",20)
    exec(src[src.index("def tn():"):src.index("LG=T.ov")].replace("1_YouTube_Long_Thumbnail_Dhoraji_Kachro.jpg","1_YouTube_Long_Rajula_Ganjo_Thumbnail.jpg"))
    LG=T.ov.copy();LG[H-T.bh:]=0;_f=photo("RK",0,(.5,.42,1.1),(.5,.42,1.1));BG=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(_f,(135,240),interpolation=cv2.INTER_AREA),(0,0),4),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.42)
    def endf(t):
        fr=BG.copy();T.blit(fr,LG,0,0);T.logo(fr,QE+t);T.blit(fr,HD,HX,HY);T.blit(fr,QC,0,500)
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
        s=[s for s in S if s[1]<=t<s[2]][0];fr=raw(s,t);over(fr,part,t,s);o.append(fr)
    n=6 if V else 3;r=[cv2.resize(x,(330,587) if V else (640,360),interpolation=cv2.INTER_AREA) for x in o]
    while len(r)%n: r.append(np.zeros_like(r[0]))
    cv2.imwrite(f"st_{MODE}.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));sys.exit()
S=sfx();t_=np.arange(int(1.1*SR))/SR;S["boom"]=st2(np.sin(2*np.pi*(48*t_+14*np.exp(-t_*9)))*np.exp(-t_*4)*.42);M=np.zeros((int(TOT*SR),2),np.float32)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)])
def hook():
    put(S["boom"],0)
    for i,(a,_,_) in enumerate(LA[1:]): put(S["whoosh"],a);put(S["boom" if i>1 else "ding"],a+.2,.8)
if V: put(vs(0,8.46),0);put(vs(*VE),QE+.12);put(fade(bed(TOT,.05),.1,.3),0);hook();put(S["whoosh"],QE,.8);put(S["whoosh"],QE+.65,.6);put(S["ding"],QE+1.15,.9)
else:
    O=AL+IN;IR=R+"assets/brand/BharatSetu_RedIntro_16x9.mp4";put(vs(0,9.95),0);put(fade(bed(AL,.05),.1,.3),0);hook();put(load(IR),AL);put(vs(B0,74.13),O);put(fade(bed(TOT-O,.05),.4,.6),O);put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
    for i,(a,_,_) in enumerate(L): put(S["whoosh"],O+a);put(S["boom" if i in(5,7,12,13) else "stamp" if i in(4,6,8,11) else "ding"],O+a+.25,.9)
    for q in S_:
        put(S["whoosh"],O+q.times[0]);many=len(q.times)>4
        for x in q.times[1:]: put(S["ding"],O+x,.16 if many else .45)
        if many: put(S["boom"],O+q.times[-1]+.07)
    put(S["whoosh"],O+v(72.2),.7)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix_{MODE}.wav"],input=M.tobytes())
out={"169":"1_YouTube_Long_Rajula_Ganjo_16x9.mp4","yt":"2_YouTube_Short_Rajula_Ganjo_9x16.mp4","ig":"3_Instagram_Rajula_Ganjo_9x16.mp4","x":"5_X_Rajula_Ganjo_9x16.mp4"}[MODE]
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","4.6M" if not V else "8M","-bufsize","12M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SA,"A",w)
if V:
    for q in range(int(EL*FPS)): w(endf(q/FPS))
else:
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",IR,"-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout);play(SC,"C",w);E_=endcard()
    for _ in range(int(5.3*FPS)): w(E_)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
