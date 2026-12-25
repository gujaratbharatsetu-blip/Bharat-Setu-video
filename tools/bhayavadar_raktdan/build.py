import sys,os
from gfx import *
from repcard import rep
FMT=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=FMT=="916";T=Theme(V,"ભાયાવદર" if V else "ભાયાવદર, જિ. રાજકોટ");W,H=T.W,T.H
AL,IN=6.72,4.3;V0=6.87
C1,C2=32.03,53.82;b1=(0,63.6);b2=(.95,60.1);G=.12
J1=C1-V0+G;K1=J1+b1[1]-b1[0]+G;J2=K1+C2-C1-.0+G;K2=J2+b2[1]-b2[0]+G
def B(v): return v-V0 if v<=C1 else (K1+v-C1 if v<=C2 else K2+v-C2)
def X(s): return J1+s-b1[0]          # bite 1 clip time -> body time
def Y(s): return J2+s-b2[0]          # bite 2 clip time -> body time
END=B(64.4)+.1;TOT=AL+IN+END+5.3
RAW=("33","34","35","36","37","39","41","44","57","42","45")
def cvt(im): return cv2.cvtColor(np.array(im),cv2.COLOR_RGBA2BGRA if im.mode=="RGBA" else cv2.COLOR_RGB2BGR)
P0=Image.open("h3.png").convert("RGB")
# ---- portrait of Hemaniba: framed photo over a soft flower background
def portrait():
    p=P0.crop((440,36,594,255));h=800 if V else 800;w=int(h*p.width/p.height);p=p.resize((w,h),Image.LANCZOS).filter(ImageFilter.UnsharpMask(3,60,2));q=Image.new("RGBA",(w+36,h+36),"white");q.paste(p,(18,18))
    s=Image.new("RGBA",(q.width+100,q.height+100));m=Image.new("L",s.size);m.paste(150,(50,60,50+q.width,60+q.height));s.putalpha(m.filter(ImageFilter.GaussianBlur(20)));s.alpha_composite(q,(50,50));return np.array(s.rotate(1.2,Image.BICUBIC))
PT=portrait()
_f=cv2.resize(cvt(P0.crop((600,60,720,300))),(W//8,H//8),interpolation=cv2.INTER_AREA);FB=cv2.resize(cv2.GaussianBlur(_f,(0,0),7),(W,H),interpolation=cv2.INTER_CUBIC);FB=cv2.addWeighted(FB,.62,np.full_like(FB,255),.38,0)
_r=np.random.default_rng(5);PE=[(_r.uniform(0,W),_r.uniform(0,H),_r.uniform(45,95),_r.uniform(12,24),_r.uniform(0,6.3)) for _ in range(26)]
def petals(fr,t):
    for x,y,v,r,p in PE:
        yy=int((y+v*t)%(H+60)-30);xx=int(x+36*np.sin(t*1.1+p));cv2.ellipse(fr,(xx,yy),(int(r),int(r*(.45+.25*abs(np.sin(t*1.7+p))))),np.degrees(p+t*.7),0,360,(178,140,236) if p<4 else (244,236,250),-1,cv2.LINE_AA)
def PIC(t,t0,t1):
    u=t-t0;fr=cv2.resize(FB[int(6*u):H-int(6*u),int(10*u):W-int(10*u)],(W,H));petals(fr,t);k=(.94+.05*ease(u/.5))*(1+.012*u);a=cv2.resize(PT,None,fx=k,fy=k,interpolation=cv2.INTER_LINEAR)
    T.blit(fr,a,W/2-a.shape[1]/2,(935 if V else 505)-a.shape[0]/2);return fr
# ---- blood drop that fills up while the number runs 0 -> 208
S0,S1=B(46.95),B(49.55)
BGW=np.full((H,W,3),(248,247,246),np.uint8)
for q in range(-H,W,64): cv2.line(BGW,(q,H),(q+H,0),(241,240,238),18,cv2.LINE_AA)
DH=760 if V else 760;DW=int(DH*.72)
def drop():
    k=2;w,h=DW*k,DH*k;m=Image.new("L",(w,h));d=ImageDraw.Draw(m);r=w*.47;cy=h-r-6;pts=[]
    import math
    al=math.acos(r/(cy-4));
    for i in range(121):
        a=-math.pi/2+al+(2*math.pi-2*al)*i/120;pts.append((w/2+r*math.cos(a),cy+r*math.sin(a)))
    d.polygon([(w/2,4)]+pts,fill=255);return np.array(m.resize((DW,DH),Image.LANCZOS))
DM=drop();ED=cv2.dilate(DM,np.ones((15,15)));NF=F(300 if V else 270)
NUM={}
def num(n,z=1.):
    if n not in NUM:
        im=Image.new("RGBA",(900,420));ImageDraw.Draw(im).text((450,215),str(n),font=NF,fill="white",anchor="mm",stroke_width=14,stroke_fill=(120,6,18));NUM[n]=np.array(im)
    a=NUM[n];return a if z==1 else cv2.resize(a,None,fx=z,fy=z)
def drp(t,t0,t1):
    fr=BGW.copy();u=t-t0;e=ease(u/.4);cx=W//2;y0=(430 if V else 40)-int((1-e)*200);x0=cx-DW//2;p=min(1,max(0,(t-S0)/(S1-S0)));p=p*p*(3-2*p);lv=.12+.80*p
    if t>S1: 
        for j in range(3):
            q=((t-S1)*.8+j/3)%1;o=fr.copy();cv2.circle(o,(cx,y0+int(DH*.62)),int(300+500*q),(60,40,200),8,cv2.LINE_AA);cv2.addWeighted(o,.55*(1-q),fr,1-.55*(1-q),0,fr)
    xs=np.arange(DW);sf=DH*(1-lv)+9*np.sin(xs*.022+t*5)+5*np.sin(xs*.05-t*7);yy=np.arange(DH)[:,None];f=np.clip(yy-sf[None,:],0,1).astype(np.float32)[...,None]
    g=np.linspace(0,1,DH,dtype=np.float32)[:,None,None];bl=np.array((46,24,214),np.float32)*(1-g)+np.array((22,8,138),np.float32)*g;c=np.array((236,234,244),np.float32)*(1-f)+bl*f
    m=(DM.astype(np.float32)/255)[...,None];o=(ED.astype(np.float32)/255)[...,None];r=fr[max(0,y0):y0+DH,x0:x0+DW];z=max(0,-y0)
    r[:]=(r*(1-o[z:])+np.array((60,40,190),np.float32)*o[z:]).astype(np.uint8);r[:]=(r*(1-m[z:])+c[z:]*m[z:]).astype(np.uint8)
    cv2.ellipse(fr,(x0+int(DW*.27),y0+int(DH*.62)),(16,70),18,0,360,(250,246,255),-1,cv2.LINE_AA)
    n=int(round(208*p)) if t>=S0 else None
    if n is None:
        a=NUM.setdefault("?",None)
        if a is None: im=Image.new("RGBA",(900,420));ImageDraw.Draw(im).text((450,215),"?",font=NF,fill="white",anchor="mm",stroke_width=14,stroke_fill=(120,6,18));NUM["?"]=a=np.array(im)
        s=1+.06*np.sin(t*7);a=cv2.resize(a,None,fx=s,fy=s)
    else: a=num(n,1+.55*(1-ease((t-S1)/.3)) if t>=S1 else 1)
    T.blit(fr,a,cx-a.shape[1]/2,y0+DH*.62-a.shape[0]/2,e);return fr
MapScene.PIN=(466,691);ms=MapScene(T)
# (kind,t0,t1,(source start,speed),(cx0,cy0,zoom0),(cx1,cy1,zoom1))
N=(.5,.5)
SA=[("PIC",0,1.86),("35",1.86,4.6,(4.9,1),(.45,.5,1.0),(.42,.45,1.3)),("34",4.6,5.36,(3.5,1),(.5,.5,1.05),(.5,.5,1.1)),("57",5.36,AL,(3.0,1),(.5,.5,1.02),(.5,.5,1.1))]
bt=lambda a,b,z0=1.04,z1=1.1,cx=.42:("42",X(a),X(b),(a,1),(cx,.42,z0),(cx,.42,z1))
bw=lambda a,b,z0=1.02,z1=1.08,cx=.5:("45",Y(a),Y(b),(a,1),(cx,.45,z0),(cx,.45,z1))
SC=[("MAP",0,B(8.72)),("57",B(8.72),B(11.88),(3.0,1),(.35,.55,1.15),(.6,.55,1.02)),("PIC",B(11.88),B(15.15)),
("34",B(15.15),B(20.72),(9.8,1),(.5,.45,1.15),(.6,.45,1.02)),("35",B(20.72),B(24.55),(8.05,1),(.6,.5,1.02),(.72,.55,1.3)),("34",B(24.55),B(27.2),(4,1),(.5,.5,1.02),(.5,.55,1.12)),
("35",B(27.2),B(28.65),(5.2,1),(.35,.5,1.35),(.33,.5,1.55)),("42",B(28.65),J1,(27.5,1),(.42,.42,1.02),(.42,.42,1.08)),
bt(0,8.3),("34",X(8.3),X(13.0),(9.5,1),(.5,.5,1.02),(.5,.5,1.12)),("36",X(13.0),X(17.2),(.3,1),(.5,.5,1.12),(.62,.5,1.02)),("41",X(17.2),X(20.6),(.1,1),(.5,.5,1.02),(.5,.5,1.08)),("41",X(20.6),X(26.2),(10.2,.73),(.5,.45,1.05),(.55,.45,1.12)),
bt(26.2,37.6,1.12,1.02),("35",X(37.6),X(41.4),(8.1,1),(.35,.45,1.2),(.6,.5,1.02)),bt(41.4,49.0,1.02,1.16),("35",X(49.0),X(52.6),(.4,1),(.3,.55,1.02),(.28,.55,1.25)),bt(52.6,b1[1]+G,1.1,1.02),
("33",B(32.05),B(33.9),(1,1.3),(.5,.5,1.02),(.6,.5,1.08)),("44",B(33.9),B(36.95),(4.5,1),(.7,.5,1.05),(.8,.45,1.2)),("37",B(36.95),B(41.4),(6.55,1),(.5,.45,1.02),(.55,.42,1.1)),("41",B(41.4),B(43.6),(20.4,1),(.5,.45,1.02),(.52,.45,1.12)),
("DROP",B(43.6),B(50.65)),("35",B(50.65),J2,(9.0,1),(.62,.5,1.25),(.5,.5,1.02)),
bw(b2[0],15.6,1.02,1.12),("37",Y(15.6),Y(20.6),(.2,1),(.45,.5,1.02),(.55,.5,1.1)),bw(20.6,25.6,1.12,1.04),("33",Y(25.6),Y(30.2),(6.8,1),(.5,.5,1.02),(.5,.5,1.1)),("39",Y(30.2),Y(33.7),(4.2,1),(.45,.5,1.02),(.5,.45,1.1)),("41",Y(33.7),Y(38.2),(14.4,.6),(.45,.45,1.05),(.52,.45,1.12)),
bw(38.2,52.0,1.02,1.16),("57",Y(52.0),Y(56.3),(3.4,1),(.4,.55,1.1),(.6,.55,1.02)),bw(56.3,b2[1]+G,1.08,1.02),
("36",B(53.85),B(55.2),(4.5,1),(.5,.5,1.02),(.55,.5,1.08)),("35",B(55.2),B(57.55),(9.2,1),(.7,.55,1.3),(.68,.55,1.5)),("36",B(57.55),B(59.9),(6.0,1),(.5,.5,1.12),(.45,.5,1.02)),("34",B(59.9),END,(.5,1),(.5,.5,1.02),(.45,.5,1.2))]
C=T.card
LA=[(0,1.78,C("દીકરી ગઈ...",[("10 વર્ષ ",1),("પહેલાં",0)])),(1.9,4.5,C("જીવ બચાવે છે!",[("પણ ",0),("આજેય",1),(" લોકોના",0)])),(4.64,5.3,C("કેવી રીતે?",[("જવાબ ",0),("વીડિયોમાં",1)])),(5.4,AL+1,C("પૂરો અહેવાલ",[("જવાબ માટે ",0),("જુઓ",1)]))]
SP=lambda a,b:(a,b,C("રાજેન્દ્રસિંહ ચુડાસમા",[("બાઈટ: ",1),("DIG, જૂનાગઢ રેન્જ",0)]))
VI=lambda a,b:(a,b,C("વિરમદેવસિંહ ચુડાસમા",[("બાઈટ: ",1),("ક્ષત્રિય સમાજના કેમ્પમાંથી",0)]))
LC=[(.6,B(8.65),C("ભાયાવદર",[("તા. ઉપલેટા, ",0),("જિ. રાજકોટ",1)])),(B(9.0),B(11.8),C("ઇન્દ્રવિજયસિંહ ચુડાસમા",[("પ્રમુખ, ",1),("ક્ષત્રિય સમાજ, ભાયાવદર",0)])),(B(12.7),B(15.05),C("હેમાનીબા ચુડાસમા",[("10મી ",1),("પુણ્યતિથિ",0)])),
(B(21.1),B(24.4),C("નસોમાં વહેતી યાદ",[("દીકરીની યાદમાં ",0),("રક્તદાન",1)])),(B(24.75),B(27.1),C("દર વર્ષે રક્તદાન કેમ્પ",[("ક્ષત્રિય સમાજ, ",0),("ભાયાવદર",1)])),(B(27.4),B(28.6),C("લોહીની કિંમત?",[("સાંભળો ",0),("પોલીસ પાસેથી",1)])),
SP(X(.5),X(8.2)),(X(8.6),X(12.9),C("મહા રક્તદાન કેમ્પ",[("મોટી સંખ્યામાં ",0),("રક્તદાતાઓ",1)])),(X(17.6),X(26.0),C("સર્વ રોગ નિદાન કેમ્પ",[("રાજકોટ, ઉપલેટાના ",0),("ડૉક્ટરોની ટીમ",1)])),(X(28.2),X(32.0),C("રક્તદાન શ્રેષ્ઠ દાન",[("DIG ",1),("રાજેન્દ્રસિંહ ચુડાસમા",0)])),
(X(35.1),X(41.3),C("ગોલ્ડન અવર",[("અકસ્માત પછી ",0),("લોહીની તાતી જરૂર",1)])),(X(41.8),X(48.9),C("1 યુનિટ = 1 જિંદગી",[("તમારું લોહી ",0),("કોઈનો જીવ",1)])),SP(X(53.0),X(62.6)),
(B(32.2),B(33.8),C("વાત અહીં અટકી નહીં!",[("લોહી ",1),("પછી શું?",0)])),(B(34.1),B(36.85),C("ડૉક્ટરો આવ્યા ગામમાં",[("રાજકોટ અને ",0),("ઉપલેટાથી",1)])),(B(41.55),B(43.5),C("બધું એક જ જગ્યાએ!",[("સર્વ રોગ ",1),("નિદાન કેમ્પ",0)])),
(B(43.75),B(46.75),C("કેટલી બોટલ?",[("હવે ",0),("એ આંકડો",1)])),(S1,B(50.6),C("208 બોટલ લોહી!",[("એક ",0),("દીકરીની યાદમાં",1)])),(B(50.8),B(53.7),C("શ્રી રામ બ્લડ બેન્ક",[("પોરબંદરને ",1),("અપાયું આ લોહી",0)])),
VI(Y(1.4),Y(10)),(Y(20.8),Y(25.5),C("200થી વધુ બોટલ",[("વિરમદેવસિંહ ",1),("ચુડાસમા",0)])),(Y(30.4),Y(38.0),C("મેડિકલ કેમ્પનો લાભ",[("ડૉક્ટરોએ આપ્યો ",0),("પોતાનો સમય",1)])),VI(Y(38.6),Y(45)),(Y(52.2),Y(59.6),C("અમે પણ શીખીશું",[("ત્યાં પણ ",0),("આવું કાર્ય કરીએ",1)])),
(B(54.05),B(55.1),C("હવે સવાલ તમને!",[("જવાબ ",0),("સાચો આપજો",1)])),(B(55.4),B(57.45),C("છેલ્લે ક્યારે?",[("તમે ",0),("રક્તદાન કર્યું?",1)])),(B(57.7),B(59.8),C("કે ખાલી સ્ટેટસ?",[("ફોટો મૂક્યો ને ",0),("વાત પૂરી",1)])),(B(60.0),B(61.6),C("કોમેન્ટમાં લખજો",[("પણ ",0),("સાચું!",1)]))]
def pair(title,items,k0=0,hide="•"):
    n=len(items);w,h=1300,300;out=[]
    for k in range(n+1):
        im,d,p=base(w,h);d.rounded_rectangle((p,p,p+20,p+h),9,fill=RED);d.text((p+w/2,p+44),title,font=F(48),fill=RED,anchor="mm")
        for i,(e,a) in enumerate(items):
            x=p+20+(w-20)*(1+2*i)/(2*n)
            if i<k:
                g=emoji(e,100);im.alpha_composite(g,(int(x-g.width/2),p+92));f=F(46)
                while tl(a,f)>w/n-26: f=F(f.size-2)
                d.text((x,p+h-46),a,font=f,fill=RED if i==k-1 else DK,anchor="mm")
            else: d.ellipse((x-12,p+145,x+12,p+169),fill=(214,215,220))
        out.append(im)
    return out
ST=[States(T,pair("આપણે ત્યાં યાદ એટલે?",[("🖼","એક ફોટો"),("📱","એક સ્ટેટસ"),("💨","24 કલાકમાં ગાયબ!")]),[B(15.4),B(16.9),B(17.7),B(18.7)],B(20.6)),
States(T,pair("નિષ્ણાત ડૉક્ટરોની તપાસ",[("👁","આંખ"),("🩺","પેટ"),("👂","કાન-નાક-ગળું"),("🖐","ચામડી"),("🧠","ન્યુરો"),("🎗","કેન્સર")]),[B(37.0),B(37.12),B(37.7),B(38.3),B(39.4),B(39.95),B(40.65)],B(41.4))]
RP=np.array(rep(1.0));RT=B(61.75)
def place():
    f,g=F(150 if V else 118),F(46 if V else 38,0);a,b="ભાયાવદર","તા. ઉપલેટા, જિ. રાજકોટ";w=int(max(tl(a,f),tl(b,g)))+70;h=290 if V else 226
    im=shadowed(w,h,30,24);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),24,fill="white");d.rounded_rectangle((30,30,48,30+h),9,fill=RED)
    d.text((30+w/2+6,30+h*.41),a,font=f,fill=RED,anchor="mm");d.text((30+w/2+6,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
PL_=place()
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((760,580) if V else (560,425),Image.LANCZOS)
    y=360 if V else 50;e.paste(L,((W-L.width)//2,y),L);y+=L.height+45;d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=105
    f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=68;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm")
    d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()
def draw(fr,part,t):
    G_=t if part=="A" else AL+IN+t;T.blit(fr,T.ov,0,0)
    if part=="A": T.blit(fr,PL_,10,10)
    if not(part=="C" and t<SC[0][2]): T.watermark(fr,G_)
    T.cards(fr,LA if part=="A" else LC,t)
    if part=="C":
        for s in ST: s.draw(fr,t)
        if t>=RT: i=ease((t-RT)/.35);T.blit(fr,RP,(W-RP.shape[1])//2-(1-i)*900,H-T.bh-RP.shape[0]-22,i)
def raw(s,f,t,mute):
    k,t0,t1=s[:3];u=min(1,max(0,(t-t0)/(t1-t0)))
    if k=="MAP": return ms.frame(t,t0,t1)
    if k=="PIC": return PIC(t,t0,t1)
    if k=="DROP": return drp(t,t0,t1)
    a,b=s[4],s[5];return T.fit(f,*[a[i]+(b[i]-a[i])*u for i in range(3)],0) if not mute else cv2.addWeighted(T.fit(f,*[a[i]+(b[i]-a[i])*u for i in range(3)],0),.7,T.fit(f,*[a[i]+(b[i]-a[i])*u for i in range(3)],1),.3,0)
def play(S,part,sink):
    prev=None;i=0
    for s in S:
        n=int(round(s[2]*FPS))-i;it=frames(f"raw/{s[0]}.mp4",s[3][0],n,s[3][1]) if s[0] in RAW else (None for _ in range(n))
        for j,f in enumerate(it):
            t=i/FPS;fr=raw(s,f,max(t,s[1]),part=="A")
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            keep=fr.copy() if j>=n-1 else None;draw(fr,part,t);sink(fr);i+=1
            if keep is not None: last=keep
        prev=last
if STILL:
    o=[]
    if STILL==[-1]: STILL=[(s[1]+s[2])/2 for s in SA]+[AL+IN+s[1]+(s[2]-s[1])*.62 for s in SC]+[AL+IN+END+1]
    for x in STILL:
        part,t=("A",x) if x<AL else ("C",x-AL-IN)
        if part=="C" and t>=END: o.append(EC);continue
        for s in(SA if part=="A" else SC):
            if s[1]<=t<s[2]: break
        f=list(frames(f"raw/{s[0]}.mp4",s[3][0]+(t-s[1])*s[3][1],1))[-1] if s[0] in RAW else None;fr=raw(s,f,t,part=="A");draw(fr,part,t);o.append(fr)
    k=4;r=[cv2.resize(x,(W//k,H//k),interpolation=cv2.INTER_AREA) for x in o];n=6 if V else 4
    while len(r)%n: r.append(np.zeros_like(r[0]))
    cv2.imwrite(f"st{FMT}.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));sys.exit()
S=sfx();O=AL+IN
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
def audio():
    M=np.zeros((int(TOT*SR)+SR,2),np.float32)
    def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
    vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)])
    put(vs(0,6.7),0);put(load(R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"),AL);put(vs(V0,C1),O);put(vs(C1,C2),O+B(C1+1e-6));put(vs(C2,64.4),O+B(C2+1e-6))
    put(fade(load("raw/42.mp4",*b1,BITE_AF),.05,.1),O+J1);put(fade(load("raw/45.mp4",*b2,BITE_AF),.05,.1),O+J2)
    put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
    b=bed(AL,.05);k=int(.3*SR);b[:k]*=np.linspace(0,1,k)[:,None];put(fade(b,.01,.3),0);put(fade(bed(TOT-O,.045),.4,.6),O);put(S["stamp"],0,.9)
    for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
    for a,_,_ in LC: q=J1<=a<K1 or J2<=a<K2;put(S["whoosh"],O+a,.45 if q else 1);put(S["ding"],O+a+.28,.35 if q else .9)
    put(S["stamp"],O+.8,.8)
    for s in ST:
        put(S["whoosh"],O+s.times[0])
        for x in s.times[1:]: put(S["ding"],O+x,.6);put(S["stamp"],O+x,.6)
    for i in range(14): put(S["ding"],O+S0+(S1-S0)*i/14,.10+.02*i)      # number running up
    put(S["stamp"],O+S1,1.5);put(S["ding"],O+S1+.05,1.1)
    for i in range(3): h=O+B(43.75)+i*1.0;put(S["stamp"],h,.9);put(S["stamp"],h+.22,.6)   # heartbeat
    put(S["whoosh"],O+RT);put(S["ding"],O+RT+.28)
    M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix169.wav"],input=M.tobytes())
if __name__=="__main__" and not V:
    audio();print("TOT",round(TOT,2),"END",round(END,2),flush=True)
    if os.environ.get("AUD"): sys.exit()
    ENC=lambda o:subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","6M","-bufsize","10M","-pix_fmt","yuv420p",o],stdin=subprocess.PIPE)
    e=ENC("vid.mp4");w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
    play(SA,"A",w)
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
    play(SC,"C",w)
    for _ in range(int(5.3*FPS)): w(EC)
    e.stdin.close();e.wait()
    subprocess.run("ffmpeg -v error -y -i vid.mp4 -i mix169.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart 1_YouTube_Long_Bhayavadar_Raktdan_16x9.mp4",shell=True);print("done")
