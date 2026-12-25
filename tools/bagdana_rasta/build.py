import sys,os
from gfx import *
from repcard import rep
FMT=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=FMT=="916";T=Theme(V,"બગદાણા | મહુવા" if V else "બગદાણા, તા. મહુવા, જિ. ભાવનગર");W,H=T.W,T.H
AL,IN=9.85,4.3;V0=10.2
C1,C2=51.72,69.65;b1=(.3,20.12);b2=(1.5,14.5);G=.12
J1=C1-V0+G;K1=J1+b1[1]-b1[0]+G;J2=K1+C2-C1+G;K2=J2+b2[1]-b2[0]+G
def B(v): return v-V0 if v<=C1 else (K1+v-C1 if v<=C2 else K2+v-C2)
def X(s): return J1+s-b1[0]
def Y(s): return J2+s-b2[0]
END=B(82.85)+.1;TOT=AL+IN+END+5.3
RAW=("286","291","292","293","295","323","324","325","b1","b2");EXT=lambda n:"raw/"+n+(".mkv" if n[0]=="b" else ".mp4")
def cvt(im): return cv2.cvtColor(np.array(im),cv2.COLOR_RGBA2BGRA if im.mode=="RGBA" else cv2.COLOR_RGB2BGR)
BGW=np.full((H,W,3),(248,247,246),np.uint8)
for q in range(-H,W,64): cv2.line(BGW,(q,H),(q+H,0),(241,240,238),18,cv2.LINE_AA)
TR=np.load("track.npz")
def circ(f,n,st,u):
    """red ring that stays on the pothole"""
    f=f.copy();h,w=f.shape[:2];P=TR[n];x,y=P[min(len(P)-1,int(st*float(TR[n+"f"])))];x-=.04*(n=="324");e=ease(u/.35);a=int(360*e);r=(.135+.006*np.sin(u*7))*w
    for c,k in(((255,255,255),.0135),((28,14,205),.0085)): cv2.ellipse(f,(int(x*w),int(y*h)),(int(r),int(r*.5)),0,-90,-90+a,c,max(3,int(k*w)),cv2.LINE_AA)
    return f
# ---- 250 people = 25 lakh devotees
PS=62 if V else 54
def man(c):
    k=4;s=PS;im=Image.new("RGBA",(s*k,s*k));d=ImageDraw.Draw(im);d.ellipse((s*k*.34,s*k*.06,s*k*.66,s*k*.38),fill=c);d.pieslice((s*k*.16,s*k*.42,s*k*.84,s*k*1.42),180,360,fill=c);return np.array(im.resize((s,s),Image.LANCZOS))
MR,MG,MB=man((190,20,34)),man((214,215,220)),man((20,40,140))
P0_,P1_,P2_=B(23.6),B(25.6),B(26.75)
def ppl(t,t0,t1):
    fr=BGW.copy();n=25;x0=(W-n*PS*1.18)/2 if not V else 0;p=min(1,max(0,(t-P0_)/(P1_-P0_)));p=p*p*(3-2*p);k=int(250*p);y0=252
    for i in range(250):
        x,y=x0+(i%n)*PS*1.18,y0+(i//n)*PS*.87
        T.blit(fr,MR if i<k else MG,x,y-(8*np.sin(t*6+i*.7) if i<k else 0))
    s=TX(f"{25*p:.0f} લાખ ભક્તો",128,(190,20,34));z=1+.35*(1-ease((t-P1_)/.3)) if t>P1_ else 1
    if z!=1: s=cv2.resize(s,None,fx=z,fy=z)
    T.blit(fr,s,W/2-s.shape[1]/2,107-s.shape[0]/2);return fr
_tx={}
def TX(s,z,c,b=1):
    q=(s,z,c,b)
    if q not in _tx:
        f=F(z,b);w=int(tl(s,f))+60;im=Image.new("RGBA",(w,int(z*1.9)));ImageDraw.Draw(im).text((w/2,z*.95),s,font=f,fill=c,anchor="mm",stroke_width=max(3,int(z*.05)),stroke_fill="white");_tx[q]=np.array(im)
    return _tx[q]
# ---- two broken roads out of Bagdana (schematic)
def bez(a,b,c,d,n=90):
    u=np.linspace(0,1,n)[:,None];return ((1-u)**3*np.array(a)+3*(1-u)**2*u*np.array(b)+3*(1-u)*u*u*np.array(c)+u**3*np.array(d))
R1=bez((390,560),(760,260),(1000,500),(1460,300));R2=bez((390,560),(760,860),(1100,520),(1560,790))
def road(fr,P,p,t,holes):
    m=max(2,int(len(P)*p));q=P[:m].astype(np.int32)
    cv2.polylines(fr,[q],False,(205,208,212),112,cv2.LINE_AA);cv2.polylines(fr,[q],False,(92,90,88),92,cv2.LINE_AA)
    for i in range(3,m-2,6): cv2.line(fr,tuple(map(int,P[i])),tuple(map(int,P[i+2])),(240,240,240),6,cv2.LINE_AA)
    for h in holes:
        if p>h:
            x,y=P[int(h*(len(P)-1))];e=ease((p-h)/.12);y+=14*(1 if int(h*100)%2 else -1)
            cv2.ellipse(fr,(int(x),int(y)),(int(44*e),int(25*e)),0,0,360,(120,150,175),-1,cv2.LINE_AA);cv2.ellipse(fr,(int(x),int(y)+3),(int(35*e),int(18*e)),0,0,360,(38,46,58),-1,cv2.LINE_AA);cv2.ellipse(fr,(int(x)-4,int(y)+5),(int(20*e),int(8*e)),0,0,360,(170,160,140),-1,cv2.LINE_AA)
def tag(s,z,c): 
    f=F(z);w=int(tl(s,f))+64;h=int(z*1.7);im=shadowed(w,h,30,20);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),20,fill=c,outline="white",width=5);d.text((30+w/2,30+h/2+2),s,font=f,fill="white",anchor="mm");return np.array(im)
TGS=[tag("બગદાણા",64,(190,14,28)),tag("રોહિશા",56,(20,40,120)),tag("ડુંગરપર",56,(20,40,120))]
CAR=np.array(emoji("🛵",92))[:,::-1]
HO=(.18,.33,.47,.6,.74,.86)
def route(t,t0,t1):
    fr=BGW.copy();a,b=B(34.4),B(35.95);p=[min(1,max(0,(t-q)/1.25)) for q in(a,b)]
    for P,q in((R1,p[0]),(R2,p[1])):
        if q>0: road(fr,P,q,t,HO)
    for P,q,g in((R1,p[0],TGS[1]),(R2,p[1],TGS[2])):
        if q>=.85: T.blit(fr,g,P[-1][0]-g.shape[1]/2,P[-1][1]-g.shape[0]/2+(20 if P is R1 else 0),ease((q-.85)/.15))
    for P,s in((R1,a+.5),(R2,b+.5)):
        if t>s: 
            u=min(.86,(t-s)*.24);x,y=P[int(u*(len(P)-1))];j=min(abs(u-h) for h in HO);T.blit(fr,CAR,x-50,y-92+(18*(1-j/.04) if j<.04 else 0)+3*np.sin(t*22))
    g=TGS[0];T.blit(fr,g,390-g.shape[1]/2,560-g.shape[0]/2);T.blit(fr,TX("પ્રતીકાત્મક ગ્રાફિક",30,(110,110,118),0),40,40);return fr
# ---- days left
D0,D1=B(63.3),B(64.7)
def cal(mon,day,c):
    w,h=400,430;im=shadowed(w,h,40,28,150,16);d=ImageDraw.Draw(im);p=40;d.rounded_rectangle((p,p,p+w,p+h),28,fill="white");d.rounded_rectangle((p,p,p+w,p+130),28,fill=c);d.rectangle((p,p+90,p+w,p+130),fill=c)
    d.text((p+w/2,p+68),mon,font=F(56),fill="white",anchor="mm");d.text((p+w/2,p+280),day,font=F(210),fill=DK,anchor="mm")
    for x in(110,290): d.rounded_rectangle((p+x-9,p-22,p+x+9,p+30),9,fill=(90,90,98))
    return np.array(im)
CA,CZ=cal("ડિસેમ્બર","25",(20,40,120)),cal("જાન્યુઆરી","20",(190,14,28))
def days(t,t0,t1):
    fr=BGW.copy();e=ease((t-t0)/.35);T.blit(fr,CA,130-(1-e)*400,190);T.blit(fr,CZ,W-130-CZ.shape[1]+(1-e)*400,190);p=min(1,max(0,(t-D0)/(D1-D0)));n=int(round(26*p));z=1+.4*(1-ease((t-D1)/.3)) if t>D1 else 1
    cv2.line(fr,(620,420),(int(620+680*p),420),(28,14,190),10,cv2.LINE_AA)
    a=TX(str(n),260,(190,14,28));a=cv2.resize(a,None,fx=z,fy=z) if z!=1 else a;T.blit(fr,a,W/2-a.shape[1]/2,395-a.shape[0]/2);b=TX("દિવસ બાકી",74,(45,45,52));T.blit(fr,b,W/2-b.shape[1]/2,560);return fr
import math
MapScene.PIN=(833,810);ms=MapScene(T)
c0=(.5,.5,1.02)
SA=[("324",0,2.72,(2.3,1),(.5,.55,1.0),(.52,.58,1.1)),("325",2.72,5.55,(.3,1,1),(.5,.72,1.15),(.51,.72,1.5)),("292",5.55,8.6,(1.2,1),(.45,.55,1.02),(.5,.58,1.22)),("323",8.6,AL,(5.7,1),(.45,.5,1.0),(.45,.55,1.08))]
bt=lambda a,b,z0=1.04,z1=1.1:("b1",X(a),X(b),(a,1),(.47,.42,z0),(.47,.42,z1))
bw=lambda a,b,z0=1.02,z1=1.1:("b2",Y(a),Y(b),(a,1),(.5,.42,z0),(.5,.42,z1))
SC=[("MAP",0,B(14.95)),("286",B(14.95),B(18.2),(5.6,1),(.5,.55,1.12),(.45,.5,1.02)),("295",B(18.2),B(22.2),(.2,1),(.45,.55,1.02),(.4,.6,1.15)),
("PPL",B(22.2),B(29.5)),("323",B(29.5),B(32.1),(5.2,1),(.45,.5,1.02),(.45,.55,1.08)),("325",B(32.1),B(34.2),(3.4,1,1),(.5,.78,1.2),(.51,.76,1.5)),
("ROUTE",B(34.2),B(39.2)),("292",B(39.2),B(40.7),(5.2,1,1),(.5,.62,1.15),(.5,.62,1.35)),("324",B(40.7),B(44.1),(3.0,1),(.52,.55,1.02),(.55,.58,1.1)),
("286",B(44.1),B(46.05),(1.0,1),(.4,.65,1.05),(.42,.75,1.35)),("292",B(46.05),B(48.55),(7.0,1),(.3,.6,1.35),(.55,.58,1.1)),("b1",B(48.55),J1,(17.0,1),(.47,.42,1.02),(.47,.42,1.1)),
bt(b1[0],4.3),("293",X(4.3),X(6.9),(3.6,1),(.45,.5,1.02),(.42,.6,1.12)),bt(6.9,13.1,1.1,1.02),("291",X(13.1),X(17.2),(5.6,1),(.5,.6,1.02),(.5,.65,1.12)),bt(17.2,b1[1]+G,1.02,1.14),
("324",B(51.75),B(54.95),(6.2,1,1),(.55,.8,1.15),(.58,.74,1.4)),("323",B(54.95),B(58.25),(6.6,1),(.4,.55,1.02),(.42,.55,1.1)),("295",B(58.25),B(60.1),(4.0,1),(.3,.65,1.1),(.25,.65,1.25)),("293",B(60.1),B(63.1),(5.0,1),(.4,.6,1.02),(.35,.65,1.2)),
("DAYS",B(63.1),B(65.7)),("292",B(65.7),B(68.1),(2.4,1),(.5,.55,1.2),(.48,.55,1.02)),("b2",B(68.1),J2,(0,1),(.5,.42,1.02),(.5,.42,1.06)),
bw(b2[0],b2[1]+G,1.02,1.2),
("325",B(69.75),B(74.15),(0,1),(.5,.55,1.05),(.5,.6,1.25)),("286",B(74.15),B(77.2),(3.0,1),(.45,.6,1.02),(.42,.65,1.15)),("324",B(77.2),B(79.25),(5.0,1,1),(.55,.85,1.25),(.58,.8,1.5)),("291",B(79.25),END,(1.0,1),(.5,.6,1.05),(.5,.65,1.15))]
C=T.card
LA=[(0,2.62,C("લાખો ભક્તો આવશે!",[("બાપાના ",0),("દર્શને",1)])),(2.85,5.45,C("દર્શન ખાડાના!",[("પણ પહેલાં ",0),("થશે...",1)])),(5.75,8.5,C("કોને પ્રાર્થના કરી?",[("રસ્તા માટે ",1),("લોકોએ છેલ્લે",0)])),(8.65,AL+1,C("પૂરો અહેવાલ",[("જવાબ માટે ",0),("જુઓ",1)]))]
KA=lambda a,b:(a,b,C("ગોહિલ કનકસિંહ",[("બાઈટ: ",1),("મોણપર",0)]))
RA=lambda a,b:(a,b,C("શિયાળ રાઘવભાઈ",[("બાઈટ: ",1),("સ્થાનિક",0)]))
LC=[(.6,B(12.4),C("બગદાણા",[("તા. મહુવા, ",0),("જિ. ભાવનગર",1)])),(B(12.5),B(14.85),C("બજરંગદાસ બાપાનું ધામ",[("યાત્રાધામ ",0),("બગદાણા",1)])),(B(15.3),B(18.1),C("50મી તિથિ",[("મહાપરિનિર્વાણ તિથિ, ",0),("બજરંગદાસ બાપા",1)])),(B(18.45),B(22.05),C("20 થી 25 જાન્યુઆરી",[("ભવ્ય ",0),("અર્ધશતાબ્દી મહોત્સવ",1)])),
(B(22.45),B(26.2),C("ભક્તોનો અંદાજ",[("1 આકૃતિ = 10 હજાર ભક્તો  |  ",0),("સ્ત્રોત: ગુજરાત સમાચાર",1)])),(P2_,B(29.35),C("45,000 સ્વયંસેવકો",[("મહોત્સવની ",0),("સેવામાં",1)])),
(B(37.75),B(39.1),C("બંને માર્ગ બિસ્માર",[("રોહિશા અને ",0),("ડુંગરપર",1)])),(B(39.45),B(40.65),C("ઠેર ઠેર ખાડા!",[("બચવું તો ",0),("ક્યાંથી?",1)])),(B(40.95),B(43.95),C("અકસ્માતનો ભય",[("વાહનચાલકો ",0),("હેરાન",1)])),
(B(44.3),B(46.0),C("રસ્તામાં ખાડા નથી...",[("તો ",0),("શું છે?",1)])),(B(46.25),B(48.5),C("ખાડામાં રસ્તો છે!",[("એ પણ ",0),("ક્યાંક ક્યાંક",1)])),(B(49.35),J1,C("શું કહે છે લોકો?",[("સાંભળો ",0),("કનકસિંહને",1)])),
KA(X(.4),X(4.2)),(X(4.45),X(6.85),C("બંને રસ્તા ખરાબ",[("ગોહિલ ",1),("કનકસિંહ, મોણપર",0)])),KA(X(7.2),X(13.0)),(X(13.3),X(17.1),C("સરકારને અપીલ",[("બંને રસ્તા ",0),("બનાવો",1)])),KA(X(17.4),X(20)),
(B(52.0),B(54.85),C("ત્યારે શું થશે?",[("લાખો ભક્તો ",1),("આવશે",0)])),(B(56.1),B(58.1),C("ટ્રાફિક વધશે",[("અને ",0),("મુશ્કેલી પણ!",1)])),(B(58.45),B(60.0),C("માંગ સીધી છે",[("સ્થાનિક ",0),("લોકોની",1)])),(B(60.3),B(63.0),C("બંને રસ્તા નવા બનાવો",[("મહોત્સવ ",0),("પહેલાં!",1)])),
(D0+.3,B(65.6),C("એક મહિનો પણ નથી!",[("મહોત્સવ ",0),("20 જાન્યુઆરીથી",1)])),(B(65.9),B(68.0),C("પ્રાર્થના કોને કરી?",[("હવે મળશે ",0),("જવાબ",1)])),(B(68.3),J2,C("સાંભળો!",[("શિયાળ ",0),("રાઘવભાઈને",1)])),
RA(Y(1.7),Y(6.0)),(Y(6.3),Y(12.2),C("વહેલી તકે પૂરો કરો!",[("બાપાને પ્રાર્થના, ",0),("તંત્રને વિનંતી",1)])),(Y(12.45),Y(14.5),C("બાપા સીતારામ",[("શિયાળ ",1),("રાઘવભાઈ",0)])),
(B(74.35),B(75.3),C("તમને શું લાગે છે?",[("જવાબ ",0),("આપજો",1)])),(B(79.4),B(80.4),C("કોમેન્ટમાં લખજો",[("તમારો ",0),("જવાબ",1)]))]
def tick(k):
    w,h=1300,300;im,d,p=base(w,h);d.rounded_rectangle((p,p,p+20,p+h),9,fill=RED)
    for i,(e,a,g) in enumerate([("🙏","ભક્તો",1),("🤝","સ્વયંસેવકો",1),("🛣","રસ્તો",0)]):
        x=p+20+(w-20)*(1+2*i)/6;q=emoji(e,110);im.alpha_composite(q,(int(x-q.width/2-52),p+34));d.text((x,p+190),a,font=F(52),fill=DK,anchor="mm")
        cx,cy=x+68,p+88
        if i<k:
            c=(30,140,60) if g else RED;d.ellipse((cx-44,cy-44,cx+44,cy+44),fill=c)
            if g: d.line([(cx-22,cy+2),(cx-6,cy+19),(cx+24,cy-18)],fill="white",width=11,joint="curve")
            else: d.line((cx-20,cy-20,cx+20,cy+20),fill="white",width=11);d.line((cx-20,cy+20,cx+20,cy-20),fill="white",width=11)
            d.text((x,p+252),"તૈયાર" if g else "તૈયાર નથી!",font=F(48),fill=c,anchor="mm")
        else: d.ellipse((cx-44,cy-44,cx+44,cy+44),outline=(205,206,212),width=6)
    return im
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
ST=[States(T,[tick(k) for k in range(4)],[B(29.65),B(30.2),B(31.5),B(33.4)],B(34.2)),
States(T,pair("કામ કોનું, પ્રાર્થના કોને?",[("🏛","રસ્તો: તંત્રનું કામ"),("🙏","પ્રાર્થના: બાપાને!")]),[B(70.3),B(71.2),B(73.2)],B(74.1)),
States(T,pair("મહોત્સવ પહેલાં શું થશે?",[("🛣","રસ્તો બનશે?"),("🕳","ખાડા સ્વાગત કરશે?")]),[B(75.4),B(76.4),B(78.3)],B(79.3))]
RP=np.array(rep(1.0));RT=B(80.5)
def place():
    f,g=F(150 if V else 118),F(46 if V else 38,0);a,b="બગદાણા","તા. મહુવા, જિ. ભાવનગર";w=int(max(tl(a,f),tl(b,g)))+70;h=290 if V else 226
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
    if k=="PPL": return ppl(t,t0,t1)
    if k=="ROUTE": return route(t,t0,t1)
    if k=="DAYS": return days(t,t0,t1)
    if len(s[3])>2: f=circ(f,k,s[3][0]+(t-t0)*s[3][1],t-t0-.25) if t-t0>.25 else f
    a,b=s[4],s[5];z=[a[i]+(b[i]-a[i])*u for i in range(3)];q=T.fit(f,*z,0)
    return q if not mute else cv2.addWeighted(q,.85,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.15,0)
def play(S,part,sink):
    prev=None;i=0
    for s in S:
        n=int(round(s[2]*FPS))-i;it=frames(EXT(s[0]),s[3][0],n,s[3][1]) if s[0] in RAW else (None for _ in range(n))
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
        f=list(frames(EXT(s[0]),s[3][0]+(t-s[1])*s[3][1],1))[-1] if s[0] in RAW else None;fr=raw(s,f,t,part=="A");draw(fr,part,t);o.append(fr)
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
    put(vs(0,9.84),0);put(load(R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"),AL);put(vs(V0,C1),O);put(vs(C1,C2),O+B(C1+1e-6));put(vs(C2,82.95),O+B(C2+1e-6))
    put(fade(load(EXT("b1"),*b1,BITE_AF),.05,.1),O+J1);put(fade(load(EXT("b2"),*b2,BITE_AF),.05,.1),O+J2)
    put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
    b=bed(AL,.05);put(fade(b,.3,.3),0);put(fade(bed(TOT-O,.045),.4,.6),O);put(S["stamp"],0,.9)
    for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
    for a,_,_ in LC: q=J1<=a<K1 or J2<=a<K2;put(S["whoosh"],O+a,.45 if q else 1);put(S["ding"],O+a+.28,.35 if q else .9)
    put(S["stamp"],O+.8,.8)
    for s in ST:
        put(S["whoosh"],O+s.times[0])
        for x in s.times[1:]: put(S["ding"],O+x,.6);put(S["stamp"],O+x,.8)
    for i in range(16): put(S["ding"],O+P0_+(P1_-P0_)*i/16,.08+.015*i)
    put(S["stamp"],O+P1_,1.4);put(S["ding"],O+P1_+.05,1)
    for q in(B(34.4),B(35.95)):
        put(S["whoosh"],O+q)
        for h in HO: put(S["stamp"],O+q+1.25*h,.55)
    for i in range(12): put(S["ding"],O+D0+(D1-D0)*i/12,.08+.02*i)
    put(S["stamp"],O+D1,1.4)
    for L,o,q in((SA,0,1),(SC,O,1)):
        for s in L:
            if len(s)>3 and len(s[3])>2: put(S["stamp"],o+s[1]+.3,.6)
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
    subprocess.run("ffmpeg -v error -y -i vid.mp4 -i mix169.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart 1_YouTube_Long_Bagdana_Rasta_16x9.mp4",shell=True);print("done")
