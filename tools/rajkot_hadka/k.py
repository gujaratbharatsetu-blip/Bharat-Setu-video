import sys
from gfx import *
MODE=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=MODE!="169";T=Theme(V,"સોખડા, રાજકોટ");W,H=T.W,T.H;C=T.card
IN=4.3;AL=8.75;V0=9.27;END=79.5-V0;TOT=AL+IN+END+5.3;O=AL+IN
c=lambda v:v-V0
ST_={k:cv2.imread(f"src/{k}.jpg") for k in "bone jcb bull cows skull face rmc rmcf".split()}
PF="પ્રતીકાત્મક ફોટો";FF="ફાઇલ ફોટો";LAB={k:PF for k in "bone jcb bull cows skull face".split()};LAB.update(rmc=FF,rmcf=FF)
def P(n,a,b,t0,t1): return dict(k="p",n=n,a=a,b=b,t0=t0,t1=t1)
def Q(ss,a,b,t0,t1): return dict(k="v",n="me",ss=ss,a=a,b=b,t0=t0,t1=t1)
MapScene.PIN=(594,586)
FV=(.42,.46,1.12) if V else (.5,.52,1.1)
SA=[P("face",(.55,.55,1.0),(.48,.55,1.3),0,2.05),Q(9.0,(.45,.26,1.1),(.45,.26,1.2),2.05,3.5),Q(16.6,(.35,.28,1.25),(.35,.28,1.35),3.5,4.85),P("bone",(.5,.5,1.7),(.5,.5,1.05),4.85,7.6),Q(26.2,(.55,.52,1.2),(.6,.52,1.3),7.6,AL)]
SC=[dict(k="m",t0=0,t1=c(11.9)),Q(0,(.5,.45,1.0),(.5,.42,1.2),c(11.9),c(14.0)),P("jcb",(.55,.55,1.0),(.62,.58,1.35),c(14.0),c(17.85)),
Q(20,(.5,.45,1.0),(.5,.45,1.12),c(17.85),c(19.2)),Q(9.0,(.45,.26,1.05),(.45,.26,1.15),c(19.2),c(20.6)),Q(5.2,(.58,.48,1.1),(.55,.44,1.2),c(20.6),c(21.85)),Q(14.6,(.45,.32,1.15),(.45,.32,1.2),c(21.85),c(23.65)),
P("bone",(.35,.5,1.5),(.6,.5,1.2),c(23.65),c(26.75)),Q(6.2,(.55,.45,1.2),(.55,.40,1.35),c(26.75),c(28.1)),Q(24.6,(.48,.55,1.1),(.52,.52,1.15),c(28.1),c(29.8)),
dict(k="r",t0=c(29.8),t1=c(34.3)),P("skull",(.5,.52,1.0),(.52,.6,1.35),c(34.3),c(37.4)),Q(23.5,(.45,.54,1.05),(.55,.50,1.2),c(37.4),c(42.95)),
P("rmcf",(.52,.40,1.0),(.52,.30,1.4),c(42.95),c(48.05)),Q(29.8,(.45,.26,1.1),(.55,.24,1.2),c(48.05),c(50.9)),P("rmc",(.50,.25,1.0),(.46,.20,1.2),c(50.9),c(52.75)),
Q(5.0,(.58,.48,1.1),(.55,.42,1.2),c(52.75),c(55.65)),P("rmc",(.48,.22,1.15),(.48,.30,1.0),c(55.65),c(58.95)),P("bone",(.5,.5,1.0),(.5,.5,1.6),c(58.95),c(64.5)),P("cows",(.5,.45,1.0),(.55,.40,1.35),c(64.5),c(68.1)),P("face",(.55,.58,1.0),(.48,.52,1.25),c(68.1),c(70.35)),
P("bull",(.60,.62,1.0),(.58,.66,1.3),c(70.35),c(75.7)),Q(4.9,(.58,.46,1.15),(.55,.40,1.0),c(75.7),END)]
LA=[(0,2.0,C("શાંતિ નહીં!",[("મર્યા પછી પણ ",1),("ગાયને",0)])),(2.1,4.8,C("ખોદી કોણ ગયું?",[("દાટે ",0),("મનપા",1)])),(4.9,7.55,C("ભાવ કેટલો?",[("સાંભળશો તો ",0),("ચોંકી જશો!",1)])),(7.62,AL+1,C("હાડકાંનો વેપાર?",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
LC=[(.5,c(11.85),C("સોખડા",[("રાજકોટ ",1),("મહાનગરપાલિકાની સાઇટ",0)])),(c(11.95),c(13.95),C("અહીં દટાય છે",[("મૃત ",0),("ગૌવંશ",1)])),(c(14.15),c(17.8),C("દાટેલું ટકતું નથી?",[("ગંભીર ",0),("આક્ષેપ",1)])),
(c(17.95),c(19.15),C("જુઓ આ દૃશ્યો",[("સોખડા ",1),("સાઇટનો વીડિયો",0)])),(c(19.3),c(20.55),C("જેસીબી",[("મેદાનની ",0),("વચ્ચે",1)])),(c(20.7),c(21.8),C("રિક્ષા",[("બાજુમાં ",0),("ઊભી છે",1)])),(c(21.95),c(23.6),C("ફરતા માણસો",[("વીડિયોમાં ",0),("દેખાય છે",1)])),
(c(23.8),c(26.7),C("હાડકાં બહાર!",[("આરોપ: દાટેલા પશુઓનાં ",0),("હાડકાં કઢાય છે",1)])),(c(26.85),c(28.05),C("કોથળામાં ભર્યાં",[("એવો ",0),("આરોપ",1)])),(c(28.2),c(29.75),C("રિક્ષામાં રવાના",[("એવો ",0),("આરોપ",1)])),
(c(30.0),c(34.2),C("સફર લાંબી છે!",[("રાજકોટથી ",0),("સુરેન્દ્રનગર",1)])),(c(34.4),c(37.35),C("બોનમીલ સુધી?",[("માલ પહોંચતો હોવાની ",0),("આશંકા",1)])),
(c(43.2),c(46.4),C("કમિશનરને જાણ કરાઈ",[("એવો ",0),("આક્ષેપ",1)])),(c(46.5),c(48.0),C("કાર્યવાહી નહીં?",[("એવો ",0),("આક્ષેપ",1)])),(c(48.2),c(50.85),C("જેસીબીનો અવાજ",[("આખા ",0),("મેદાને સાંભળ્યો",1)])),(c(51.0),c(52.7),C("કચેરીએ નહીં?",[("અવાજ ",0),("ક્યાં અટક્યો?",1)])),
(c(52.9),c(55.6),C("વીડિયો વાયરલ!",[("હવે ",0),("તંત્ર જાગ્યું",1)])),(c(59.05),c(60.6),C("હવે સાંભળો ભાવ!",[("જવાબ ",0),("આ રહ્યો",1)])),
(c(64.7),c(68.05),C("જીવતી ગાય રઝળે",[("કોઈ ",0),("ભાવ પૂછતું નથી",1)])),(c(68.25),c(70.25),C("કિલોના ભાવે!",[("મર્યા પછી ",0),("વેચાય",1)])),(c(75.85),END+1,C("કોમેન્ટમાં લખજો",[("તમને ",0),("શું લાગે છે?",1)]))]
def rowcard(title,rows,foot,w,rh,hh,k,e0):
    fT,fA,fB=(F(66),F(56),F(44,0)) if V else (F(54),F(48),F(38,0));fh=66 if V else 54;ht=hh+rh*len(rows)+fh
    im,d,p=base(w,ht);d.rounded_rectangle((p,p,p+w,p+hh+20),22,fill=RED);d.rectangle((p,p+hh,p+w,p+hh+20),fill="white");d.text((p+w/2,p+hh/2+3),title,font=fT,fill="white",anchor="mm")
    for i,(e,a,b) in enumerate(rows[:k]):
        y=p+hh+i*rh+rh/2;hot=i==k-1;x=p+34
        if hot: d.rounded_rectangle((p+12,y-rh/2+7,p+w-12,y+rh/2-5),14,fill=(253,238,239))
        g=emoji(e,e0);im.alpha_composite(g,(int(x+(e0-g.width)/2),int(y-g.height/2)));d.text((x+e0+28,y-rh*.17),a,font=fA,fill=RED if hot else DK,anchor="lm");d.text((x+e0+28,y+rh*.25),b,font=fB,fill=GR,anchor="lm")
    d.line((p+30,p+ht-fh,p+w-30,p+ht-fh),fill=(222,223,228),width=2);d.text((p+w/2,p+ht-fh/2+1),foot,font=F(36 if V else 32,0),fill=GR,anchor="mm");return im
def reporter():
    a,b="અહેવાલ","ઇન્દ્રજીત સાયરીયા";fa,fb=F(40 if V else 34,0),F(56 if V else 48);w=int(tl(b,fb))+75;hh=165 if V else 136;p=24
    im=shadowed(w,hh,p,16,140,10);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+hh),16,fill="white");d.rounded_rectangle((p,p,p+16,p+hh),8,fill=RED);d.text((p+42,p+hh*.27),a,font=fa,fill=RED,anchor="lm");d.text((p+42,p+hh*.66),b,font=fb,fill=DK,anchor="lm");return np.array(im)
def chip(t):
    f=F(38 if V else 32,0);w=int(tl(t,f))+44;hh=62 if V else 54;im=Image.new("RGBA",(w,hh));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,hh-1),12,fill=(20,20,26,190));d.text((w/2,hh/2+3),t,font=f,fill="white",anchor="mm");return np.array(im)
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((760,580) if V else (560,425),Image.LANCZOS)
    y=360 if V else 50;e.paste(L,((W-L.width)//2,y),L);y+=L.height+(90 if V else 45);d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(56 if V else 52,0),fill=GR,anchor="mm");y+=130 if V else 105
    f=F(64 if V else 58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=170 if V else 125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(46 if V else 42,0),fill=GR,anchor="mm");y+=80 if V else 68;d.text((W/2,y),"9326358974",font=F(76 if V else 64,0),fill=RED,anchor="mm")
    d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
def fit(src,v,mute): 
    h,w=src.shape[:2];cx,cy,z=v;ar=W/H;ch=h/z;cw=ch*ar
    if cw>w/z: cw=w/z;ch=cw/ar
    x=min(max(cx*w-cw/2,0),w-cw);y=min(max(cy*h-ch/2,0),h-ch);k=W/cw;M=np.float32([[k,0,-x*k],[0,k,-y*k]]);q=cv2.warpAffine(src,M,(W,H),flags=cv2.INTER_AREA if k<.7 else cv2.INTER_LINEAR if k<1.3 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    if k>1.3: q=cv2.addWeighted(q,1.45,cv2.GaussianBlur(q,(0,0),2.5),-.45,0)
    if mute: q=cv2.addWeighted(q,.62,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.38,-4)
    return q
def raw(s,f,t,mute):
    if s["k"]=="m": return ms.frame(t,s["t0"],s["t1"])
    if s["k"]=="r": return route(t-s["t0"],s["t1"]-s["t0"])
    u=(t-s["t0"])/(s["t1"]-s["t0"]);u=u if s["k"]=="v" else 1-(1-u)**1.5;v=[a+(b-a)*u for a,b in zip(s["a"],s["b"])];return fit(ST_[s["n"]] if s["k"]=="p" else cv2.convertScaleAbs(f,alpha=1.38,beta=-72),v,mute)
def draw(fr,part,t,s):
    T.blit(fr,T.ov,0,0);G=t if part=="A" else AL+IN+t
    if s["k"] not in "mr": T.watermark(fr,G)
    rp=part=="C" and t>=RT;l=LAB.get(s.get("n")) if s["k"]=="p" else None
    if l: T.blit(fr,CH[l],40,(400 if rp or MODE in("yt","ig") and t>=5 else 220) if V else (205 if rp else 40))
    T.cards(fr,LA if part=="A" else LC,t)
    if part=="C":
        for q in ST: q.draw(fr,t)
    if rp: i=ease((t-RT)/.4);T.blit(fr,RP,16-(1-i)*700,200 if V else 24,i)
def clip(s,n): return frames(f"raw/{s['n']}.mp4",s["ss"],n) if s["k"]=="v" else (None for _ in range(n))
def play(S,part,sink):
    prev=None;i=0
    for s in S:
        n=int(round(s["t1"]*FPS))-i
        for j,f in enumerate(clip(s,n)):
            t=i/FPS;fr=raw(s,f,t,part=="A")
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            if j>=n-1: last=fr.copy()
            draw(fr,part,t,s);sink(fr);i+=1
        prev=last

def rowst(title,rows,foot,times,t1): return States(T,[rowcard(title,rows,foot,980 if V else 1180,180 if V else 150,110 if V else 88,k,130 if V else 108) for k in range(len(rows)+1)],times,t1)
def price(k):
    w,h=(980,470) if V else (1200,330);im,d,p=base(w,h);hh=100 if V else 78;d.rounded_rectangle((p,p,p+w,p+hh+20),22,fill=RED);d.rectangle((p,p+hh,p+w,p+hh+20),fill="white");d.text((p+w/2,p+hh/2+3),"1 કિલો હાડકાંનો ભાવ",font=F(62 if V else 50),fill="white",anchor="mm")
    y=p+hh+(h-hh)*.40;d.text((p+w/2,y),"₹600 થી ₹800" if k else "₹ ?",font=F(150 if V else 128),fill=RED,anchor="mm");d.text((p+w/2,p+h-(52 if V else 36)),"આક્ષેપ મુજબ, સત્તાવાર પુષ્ટિ બાકી",font=F(46 if V else 38,0),fill=GR,anchor="mm");return im
def stamp():
    f=F(120 if V else 104);t="તપાસના આદેશ";w=int(tl(t,f))+110;h=int(f.size*2.35);im=Image.new("RGBA",(w+60,h+60));d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),24,fill=(255,255,255,240),outline=RED,width=12);d.rounded_rectangle((50,50,10+w,10+h),14,outline=RED,width=4);d.text((30+w/2,30+h*.42),t,font=f,fill=RED,anchor="mm");d.text((30+w/2,30+h*.80),"અહેવાલો મુજબ, મનપા તરફથી",font=F(44 if V else 38,0),fill=GR,anchor="mm");return im.rotate(4,Image.BICUBIC,expand=True)
T1=[c(38.0),c(38.3),c(40.95)];T2=[c(70.5),c(71.7),c(73.6)];TP=[c(60.75),c(62.45)];TS=[c(57.2)]
ST=[rowst("રાજકોટનું ટાઇમટેબલ",[("🚌","સિટી બસ","ક્યારેક મળે, ક્યારેક નહીં"),("🛺","હાડકાંની સવારી","એકદમ સમયસર!")],"કટાક્ષ",T1,c(42.9)),rowst("તપાસનું શું થશે?",[("🔍","મૂળ સુધી પહોંચશે?","જવાબદારો સામે આવશે"),("🚜","કે દાટી દેવાશે?","સોખડાની જમીનમાં જ")],"તમે શું કહો છો?",T2,c(75.65)),States(T,[price(0),price(1)],TP,c(64.4)),States(T,[stamp()],TS,c(58.9))]
RP=reporter();RT=c(76.95);CH={t:chip(t) for t in(PF,FF)};ms=MapScene(T)
def lab(t,hot):
    f=F(54 if V else 48,0);w=int(tl(t,f))+44;h=86 if V else 76;im=shadowed(w,h,16,14,110,7);d=ImageDraw.Draw(im);d.rounded_rectangle((16,16,16+w,16+h),14,fill=RED if hot else "white");d.text((16+w/2,16+h/2+3),t,font=f,fill="white" if hot else DK,anchor="mm");return np.array(im)
L1,L2=lab("રાજકોટ",0),lab("સુરેન્દ્રનગર",1);RK=emoji("🛺",96 if V else 84);RK=np.array(RK.transpose(Image.FLIP_LEFT_RIGHT))
def route(t,D):
    K,Pd=ms.K,ms.P;A=np.array((Pd+K*594,Pd+K*586),float);B=np.array((Pd+K*769,Pd+K*488),float);m=(A+B)/2;k=(1.75 if V else 1.9)*(1+.05*t/D);ax,ay=(W*.5,H*.42) if V else (W*.5,H*.36)
    fr=cv2.warpAffine(ms.map,np.float32([[k,0,ax-m[0]*k],[0,k,ay-m[1]*k]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(250,249,248))
    g=lambda q:np.array((ax+(q[0]-m[0])*k,ay+(q[1]-m[1])*k));a,b=g(A),g(B);n=np.array((0,-90.));bz=lambda u:(1-u)**2*a+2*u*(1-u)*((a+b)/2+n*1.6)+u*u*b
    u=min(1,max(0,(t-.6)/2.7));u=u*u*(3-2*u)
    for i in range(26):
        if i/26<u: x0,x1=bz(i/26),bz(min(u,(i+.58)/26));cv2.line(fr,tuple(int(z) for z in x0),tuple(int(z) for z in x1),(28,14,178),13,cv2.LINE_AA)
    for q,s in((a,1),(b,ease((u-.9)/.1))):
        if s>0: cv2.circle(fr,(int(q[0]),int(q[1])),int(20*s),(28,14,178),-1,cv2.LINE_AA);cv2.circle(fr,(int(q[0]),int(q[1])),int(9*s),(255,255,255),-1,cv2.LINE_AA)
    T.blit(fr,L1,a[0]-L1.shape[1]/2,a[1]+26,ease(t/.3));T.blit(fr,L2,b[0]-L2.shape[1]/2,b[1]+26,ease((u-.85)/.15))
    q=bz(u);T.blit(fr,RK,q[0]-RK.shape[1]/2,q[1]-RK.shape[0]-8,1);return fr

if MODE in("yt","ig"):
    SH=True;qE=7.5;EL=3.3;TOT=qE+EL;SA=[q for q in SA if q["t0"]<7.5];SA[-1]=dict(SA[-1],t1=qE);LA=LA[:3]
    VF={id(s):list(frames("raw/me.mp4",s["ss"],int((s["t1"]-s["t0"])*30)+3)) for s in SA if s["k"]=="v"}
    def shape(w,h_,fn):
        k=3;im=Image.new("RGBA",(w*k,h_*k));fn(ImageDraw.Draw(im),k);return np.array(im.resize((w,h_),Image.LANCZOS))
    if SH:
        def mk():
            im=Image.new("RGBA",(W,H));d=ImageDraw.Draw(im);d.text((W/2,530),"પૂરો વીડિયો જુઓ",font=F(128),fill=RED,anchor="mm",stroke_width=12,stroke_fill="white")
            w,h_=960,540;x,y=60,640;im.alpha_composite(shadowed(w+16,h_+16,40,24,170,18),(x-48,y-48));d=ImageDraw.Draw(im);d.rounded_rectangle((x-8,y-8,x+w+8,y+h_+8),24,fill="white")
            t=Image.open("BharatSetu_Rajkot_Hadka_thumbnail_16x9.jpg").convert("RGB").resize((w,h_),Image.LANCZOS);m=Image.new("L",(w,h_));ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h_-1),18,fill=255);im.paste(t,(x,y),m);return np.array(im)
        EN=mk();f_=F(62,0);t_="નીચે આપેલી લિંક પર ક્લિક કરો" if MODE=="yt" else "YouTube પર, લિંક બાયોમાં છે";w_=int(tl(t_,f_))+100;im=shadowed(w_,124,30,62,130,12);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w_,154),62,fill=RED);d.text((30+w_/2,94),t_,font=f_,fill="white",anchor="mm");PL=np.array(im)
        pb=lambda r:shape(2*r+8,2*r+8,lambda d,k:(d.ellipse((0,0,(2*r+8)*k-1,(2*r+8)*k-1),fill="white"),d.ellipse((6*k,6*k,(2*r+2)*k,(2*r+2)*k),fill=RED),d.polygon([((r+4-r*.28)*k,(r+4-r*.48)*k),((r+4-r*.28)*k,(r+4+r*.48)*k),((r+4+r*.52)*k,(r+4)*k)],fill="white")))
        PB=[pb(r) for r in range(68,81)];AR_=shape(150,80,lambda d,k:(d.line([(14*k,14*k),(75*k,62*k),(136*k,14*k)],fill="white",width=30*k,joint="curve"),d.line([(18*k,16*k),(75*k,60*k),(132*k,16*k)],fill=RED,width=17*k,joint="curve")))
        k_=cv2.resize(fit(ST_["rmc"],(.6,.6,1.1),0),(135,240),interpolation=cv2.INTER_AREA);BG=cv2.addWeighted(cv2.resize(cv2.GaussianBlur(k_,(0,0),5),(W,H),interpolation=cv2.INTER_CUBIC),.3,np.full((H,W,3),255,np.uint8),.7,0)
    def endf(t):
        fr=BG.copy();T.blit(fr,T.ov,0,0);i=ease(t/.35);T.blit(fr,EN,0,(1-i)*160,i);r=PB[int(round(6+6*np.sin(t*2*np.pi*1.1)))];T.blit(fr,r,540-r.shape[1]//2,910-r.shape[0]//2,ease((t-.25)/.25))
        j=ease((t-.3)/.3);T.blit(fr,PL,(W-PL.shape[1])//2,1235+(1-j)*60,j)
        if t>.6:
            for n in(0,1): T.blit(fr,AR_,(W-150)//2,1400+n*58+14*np.sin(t*2*np.pi*1.4),ease((t-.6)/.2)*(.55+.45*np.sin(t*2*np.pi*1.4-n*1.1)))
        return fr
    
    def frame(t):
        if t>=qE: return endf(t-qE)
        s=[q for q in SA if q["t0"]<=t<q["t1"]][0];fr=raw(s,VF[id(s)][min(len(VF[id(s)])-1,int((t-s["t0"])*30))] if s["k"]=="v" else None,t,True);draw(fr,"A",t,s)
        if t>=5.0: i=ease((t-5.0)/.4);T.blit(fr,RP,16-(1-i)*700,200,i)
        return fr
    if STILL: cv2.imwrite("sts.jpg",np.hstack([cv2.resize(frame(t),(405,720),interpolation=cv2.INTER_AREA) for t in STILL]));sys.exit()
    M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx();t_=np.arange(int(1.1*SR))/SR;S["boom"]=st2(np.sin(2*np.pi*(48*t_+14*np.exp(-t_*9)))*np.exp(-t_*4)*.42)
    def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
    def fade(x,a=.01,b=.04):
        x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
    vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);put(vs(0,qE),0);put(vs(7.72,8.74),qE+.15);put(fade(bed(TOT,.05),.1,.3),0);put(S["boom"],0,1)
    for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["boom"],a+.15,.8)
    put(S["whoosh"],qE);put(S["stamp"],qE+.3,.8);put(S["ding"],qE+1.6,.9);put(S["ding"],qE+2.2,.6);M=M[:int(TOT*SR)]
    subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mixs.wav"],input=M.tobytes());out="BharatSetu_Rajkot_Hadka_10sec_"+{"yt":"YouTube","ig":"Instagram"}[MODE]+".mp4"
    e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-i","mixs.wav","-c:v","libx264","-preset","medium","-crf","19","-maxrate","8M","-bufsize","16M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",out],stdin=subprocess.PIPE)
    for i in range(int(round(TOT*30))): e.stdin.write(frame(i/30).tobytes())
    e.stdin.close();e.wait();print(out,TOT)
    
    sys.exit()
EC=endcard()
if STILL or len(sys.argv)==2 and MODE=="x":
    o=[]
    for x in STILL:
        part,t=("A",x) if x<AL else ("C",x-O)
        if part=="C" and t>=END: o.append(EC);continue
        s=[q for q in(SA if part=="A" else SC) if q["t0"]<=t<q["t1"]][0];f=list(frames(f"raw/{s['n']}.mp4",s["ss"]+t-s["t0"],1))[0] if s["k"]=="v" else None;fr=raw(s,f,t,part=="A");draw(fr,part,t,s);o.append(fr)
    r=[cv2.resize(x,(W//3,H//3),interpolation=cv2.INTER_AREA) for x in o];n=7 if V else 4
    while len(r)%n: r.append(np.zeros_like(r[0]))
    cv2.imwrite(f"st{MODE}.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));sys.exit()
print("TOT",round(TOT,2),"END",round(O+END,2),flush=True)
M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx();t_=np.arange(int(1.1*SR))/SR;S["boom"]=st2(np.sin(2*np.pi*(48*t_+14*np.exp(-t_*9)))*np.exp(-t_*4)*.42)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);RI=R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4"
put(vs(0,AL-.02),0);put(load(RI),AL);put(vs(V0,79.5),O)
put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6);put(fade(bed(AL,.05),.3,.3),0);put(fade(bed(TOT-O,.05),.4,.6),O);put(S["boom"],0,1)
for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["boom"],a+.15,.8)
for i,(a,_,_) in enumerate(LC): put(S["whoosh"],O+a);put(S["boom" if i in(2,17) else "stamp" if i in(7,13,15,19) else "ding"],O+a+.28,.9)
for tt in(T1,T2,TP):
    put(S["whoosh"],O+tt[0])
    for x in tt[1:]: put(S["ding"],O+x,.8)
put(S["whoosh"],O+RT,.7);put(S["stamp"],O+TS[0],1.6);put(S["boom"],O+TP[1],1);put(S["ding"],O+c(33.0),.8)
M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix{MODE}.wav"],input=M.tobytes())
out="BharatSetu_Rajkot_Hadka_"+{"916":"9x16","169":"16x9"}[MODE]+".mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","5M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(fr.tobytes())
play(SA,"A",w);e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",RI,"-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE).stdout);play(SC,"C",w)
for _ in range(int(5.3*FPS)): w(EC)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
