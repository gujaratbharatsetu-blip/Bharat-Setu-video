import sys
from gfx import *
MODE=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=MODE!="169";T=Theme(V,"ટીંબી, જાફરાબાદ, જિ. અમરેલી");W,H=T.W,T.H;C=T.card
IN=4.3;AL=8.8;V0=9.3;A1,A2=29.75,30.25;B1,B2=62.7,63.1;VE=89.62
b1=(19.82,33.5);b2=(64.76,77.42);D1,D2=b1[1]-b1[0],b2[1]-b2[0]
BA=A1-V0+.05;P2=BA+D1+.1;BB=P2+B1-A2+.05;P3=BB+D2+.1;END=P3+VE-B2+.1;TOT=AL+IN+END+5.3
c=lambda v:v-V0 if v<30 else v-A2+P2 if v<62.9 else v-B2+P3
x1=lambda v:BA+v-b1[0]
x2=lambda v:BB+v-b2[0]
# name -> (cx,cy,zoom)->(cx,cy,zoom), label
ST_={k:cv2.imread(f"src/{f}") for k,f in dict(cow="cow1.jpg",face="cowface.jpg",boar="boar1.jpg",boarb="boar2.jpg",scrub="scrub.jpg",shrub="shrub.jpg",thorn="thorn1.jpg",lion="lion2.jpg",leo="leopard.jpg",land="land1.jpg",letq="letq.png",let="let.png",leth="leth.png",doc="doc.png",p854="p854.png",p857="p857.png").items()}
PF="પ્રતીકાત્મક ફોટો";FF="ફાઇલ ફોટો"
LAB=dict(cow=PF,face=PF,boar=PF,boarb=PF,scrub=PF,shrub=PF,thorn=PF,land=PF,lion=FF,leo=FF)
def P(n,a,b,t0,t1,f=0): return dict(k="p",n=n,a=a,b=b,t0=t0,t1=t1,f=f)
def Q(n,ss,a,b,t0,t1): return dict(k="v",n=n,ss=ss,a=a,b=b,t0=t0,t1=t1)
SA=[P("cow",(.42,.62,1.15),(.44,.72,1.75),0,1.4),P("scrub",(.70,.6,1.5),(.62,.6,1.1),1.4,2.62),P("face",(.50,.68,1.0),(.48,.64,1.15),2.62,3.55),P("shrub",(.5,.55,1.6),(.5,.42,1.1),3.55,5.15),P("letq",(.5,.5,1.0),(.5,.40,1.22),5.15,7.5),P("p857",(.55,.50,1.15),(.58,.48,1.35),7.5,AL)]
SC=[dict(k="m",t0=0,t1=c(12.95)),P("cow",(.5,.6,1.05),(.45,.68,1.35),c(12.95),c(15.1)),P("scrub",(.60,.6,1.45),(.55,.58,1.05),c(15.1),c(17.7)),P("land",(.45,.6,1.05),(.6,.6,1.2),c(17.7),c(19.75)),P("thorn",(.5,.62,1.35),(.6,.55,1.05),c(19.75),c(21.55)),P("face",(.50,.68,1.0),(.48,.64,1.15),c(21.55),c(23.2)),P("shrub",(.5,.75,1.35),(.45,.6,1.1),c(23.2),c(26.0)),P("p857",(.60,.45,1.3),(.60,.42,1.8),c(26.0),BA),
Q("bite",b1[0],(.45,.30,1.25),(.45,.30,1.36),BA,x1(22.7)),P("scrub",(.30,.6,1.5),(.72,.6,1.5),x1(22.7),x1(27.9)),P("boarb",(.42,.62,1.2),(.42,.58,1.0),x1(27.9),x1(31.2)),Q("bite",31.2,(.45,.28,1.5),(.45,.28,1.55),x1(31.2),P2),
P("boar",(.42,.35,1.1),(.42,.34,1.45),P2,c(35.1)),P("lion",(.5,.45,1.05),(.50,.40,1.45),c(35.1),c(36.95)),P("leo",(.40,.45,1.15),(.34,.42,1.4),c(36.95),c(38.4)),P("land",(.70,.62,1.5),(.55,.62,1.3),c(38.4),c(41.0)),Q("bite",8,(.5,.40,1.05),(.5,.40,1.12),c(41.0),c(45.0)),
Q("hand",6.4,(.5,.5,1.0),(.5,.5,1.06),c(45.0),c(47.7)),P("p854",(.5,.30,1.0),(.5,.50,1.05),c(47.7),c(52.0)),P("doc",(.5,.35,1.12),(.5,.42,1.18),c(52.0),BB),
Q("bite",b2[0],(.45,.28,1.4),(.45,.28,1.47),BB,x2(68.9)),P("lion",(.50,.40,1.5),(.5,.42,1.2),x2(68.9),x2(71.65)),P("cow",(.42,.66,1.5),(.5,.6,1.1),x2(71.65),x2(74.6)),Q("bite",74.6,(.45,.30,1.25),(.45,.30,1.33),x2(74.6),P3),
P("letq",(.5,.45,1.02),(.5,.38,1.3),P3,c(66.55)),P("let",(.5,.38,1.0),(.58,.24,1.6),c(66.55),c(71.3)),P("leth",(.45,.5,1.0),(.40,.60,1.3),c(71.3),c(74.4)),P("let",(.5,.35,1.4),(.5,.4,1.1),c(74.4),c(77.55)),P("face",(.50,.68,1.0),(.48,.64,1.15),c(77.55),c(79.5)),
Q("hand",4.6,(.5,.5,1.0),(.45,.5,1.08),c(79.5),c(83.8)),P("scrub",(.5,.55,1.0),(.6,.58,1.35),c(83.8),c(88.45)),P("p857",(.55,.5,1.0),(.58,.46,1.3),c(88.45),END)]
LA=[(0,1.38,C("ગૌચર ગાયનું...",[("ટીંબી, ",1),("જાફરાબાદ",0)])),(1.42,2.6,C("રાજ બાવળનું!",[("ગૌચર પર ",0),("કબજો કોનો?",1)])),(2.65,5.1,C("ગાય ભૂખી!",[("ને બાવળ ",0),("તાજોમાજો!",1)])),(5.2,7.46,C("પત્ર કોણે લખ્યો?",[("નામ ",0),("વીડિયોના અંતે",1)])),(7.52,AL+1,C("કોણે લખવો પડ્યો?",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
LC=[(.6,c(12.95)-.02,C("ટીંબી",[("જાફરાબાદ તાલુકો, ",1),("અમરેલી જિલ્લો",0)])),(c(13.05),c(15.05),C("ગૌચર ગાયનું",[("પણ ફક્ત ",0),("કાગળ પર!",1)])),(c(15.2),c(17.65),C("કબજો બાવળનો!",[("પરદેશી ",1),("બાવળનું ઝુંડ",0)])),(c(17.8),c(19.7),C("પહેલાં: ચારો",[("પશુઓનું ",0),("ચરિયાણ",1)])),(c(19.8),c(21.5),C("આજે: કાંટા!",[("ઘાસ ગયું, ",0),("ઝાંખરાં આવ્યાં",1)])),(c(21.65),c(25.95),C("ઘાસ ઓછું, ડર વધારે",[("ગાય-ભેંસને ",0),("ઇજાનો ભય",1)])),
(c(26.2),BA-.05,C("ઘનશ્યામભાઈ ભાલાળા",[("ખેડૂત આગેવાન, ",1),("ટીંબી",0)])),(BA+.05,x1(22.65),C("ઘનશ્યામભાઈ ભાલાળા",[("ખેડૂત આગેવાન, ",1),("ટીંબી",0)])),(x1(22.9),x1(27.85),C("બાવળનાં ઝુંડ વધ્યાં",[("ગૌચર અને ",0),("ખરાબાની જમીનમાં",1)])),(x1(28.0),P2-.1,C("રોઝ, ભૂંડનો વસવાટ",[("બાવળના લીધે, ",0),("એમ આગેવાનનું કહેવું છે",1)])),
(P2+.05,c(35.05),C("ભૂંડની સોસાયટી!",[("ગાય માટે ",0),("જગ્યા નથી",1)])),(c(35.25),c(38.35),C("સિંહ-દીપડાની અવરજવર",[("ગ્રામજનોની ",0),("રજૂઆત મુજબ",1)])),(c(38.55),c(40.95),C("ઊભો પાક બગડે છે",[("ભૂંડનો ",1),("ત્રાસ",0)])),(c(41.15),c(44.95),C("બધા ચિંતામાં",[("ખેડૂત, ખેતમજૂર ",0),("અને માલધારી",1)])),
(c(45.2),c(47.65),C("જાફરાબાદ પહોંચ્યા",[("ગામના ",0),("આગેવાનો",1)])),(c(47.9),c(51.95),C("આવેદનપત્ર આપ્યું",[("મામલતદાર કચેરી અને ",0),("તાલુકા વિકાસ અધિકારીને",1)])),
(BB+.05,x2(68.85),C("ઘનશ્યામભાઈ ભાલાળા",[("ખેડૂત આગેવાન, ",1),("ટીંબી",0)])),(x2(69.0),x2(71.6),C("હુમલા બંધ થાય",[("બાવળ હટે ",0),("તો",1)])),(x2(71.75),P3-.05,C("કુદરતી ચરિયાણ મળે",[("ગાય, ભેંસ, ",0),("ઘેટાં-બકરાંને",1)])),
(P3+.1,c(66.5),C("પત્ર કોણે લખ્યો?",[("હવે ",0),("જવાબ જુઓ",1)])),(c(67.0),c(71.25),C("રમેશભાઈ બાંભણીયા",[("ભાજપના જિલ્લા પંચાયત સભ્ય, ",1),("ટીંબી બેઠક",0)])),(c(71.5),c(74.35),C("તાત્કાલિક હટાવો!",[("સભ્યના ",0),("પત્રમાં માંગ",1)])),(c(74.55),c(77.5),C("સભ્યે પણ પત્ર લખ્યો!",[("તો સામાન્ય માણસનું ",0),("શું?",1)])),(c(77.65),c(79.45),C("ગાય કોને અરજી કરે?",[("બિચારી ",0),("બોલી પણ ન શકે!",1)])),
(c(79.75),c(83.75),C("સાહેબ, આવો!",[("જગ્યા ",0),("અમે બતાવીશું",1)])),(c(88.55),END+1,C("કોમેન્ટમાં લખજો",[("જેસીબી ",1),("કે તારીખ?",0)]))]
def rowcard(title,rows,foot,w,rh,hh,k,e0):
    fT,fA,fB=(F(66),F(56),F(44,0)) if V else (F(54),F(48),F(38,0));fh=66 if V else 54;ht=hh+rh*len(rows)+fh
    im,d,p=base(w,ht);d.rounded_rectangle((p,p,p+w,p+hh+20),22,fill=RED);d.rectangle((p,p+hh,p+w,p+hh+20),fill="white");d.text((p+w/2,p+hh/2+3),title,font=fT,fill="white",anchor="mm")
    for i,(e,a,b) in enumerate(rows[:k]):
        y=p+hh+i*rh+rh/2;hot=i==k-1;x=p+34
        if hot: d.rounded_rectangle((p+12,y-rh/2+7,p+w-12,y+rh/2-5),14,fill=(253,238,239))
        g=emoji(e,e0);im.alpha_composite(g,(int(x+(e0-g.width)/2),int(y-g.height/2)));d.text((x+e0+28,y-rh*.17),a,font=fA,fill=RED if hot else DK,anchor="lm");d.text((x+e0+28,y+rh*.25),b,font=fB,fill=GR,anchor="lm")
    d.line((p+30,p+ht-fh,p+w-30,p+ht-fh),fill=(222,223,228),width=2);d.text((p+w/2,p+ht-fh/2+1),foot,font=F(36 if V else 32,0),fill=GR,anchor="mm");return im
DR=[("🔍","સ્થળ તપાસ કરો","અધિકારીઓ જગ્યા પર આવે"),("📋","બાવળનો સર્વે કરો","કેટલી જમીનમાં ફેલાયો, એ માપો"),("💰","સરકારી ખર્ચે સફાઈ","યોજના અથવા ગ્રાન્ટમાંથી"),("🌱","ત્યાં ઘાસ વાવો","પશુઓને કુદરતી ચારો મળે"),("♻️","બાવળ ફરી ન ઊગે","સમયાંતરે સફાઈ કરો")]
TD=[c(52.1)+.1,c(53.4),c(54.75),c(56.3),c(58.35),c(59.65)]
VR=[("🚜","જેસીબી?","બાવળ હટાવવા"),("📅","તારીખ પર તારીખ?","ફાઈલ આગળ વધારવા")];TV=[c(83.95),c(86.2),c(87.15)]
ST=[States(T,[rowcard("માંગ સાત છે!",DR,"7માંથી મુખ્ય 5 માંગ, સ્રોત: ગ્રામજનોનું આવેદનપત્ર",980 if V else 1180,140 if V else 104,110 if V else 84,k,100 if V else 74) for k in range(6)],TD,BB-.05),States(T,[rowcard("ટીંબીમાં પહેલા શું પહોંચશે?",VR,"તમે શું કહો છો?",980 if V else 1180,180 if V else 150,110 if V else 88,k,130 if V else 108) for k in range(3)],TV,c(88.45))]
def reporter():
    a,b="અહેવાલ","ભારત સેતુ ન્યૂઝ ડેસ્ક";fa,fb=F(40 if V else 34,0),F(56 if V else 48);w=int(tl(b,fb))+75;hh=165 if V else 136;p=24
    im=shadowed(w,hh,p,16,140,10);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+hh),16,fill="white");d.rounded_rectangle((p,p,p+16,p+hh),8,fill=RED);d.text((p+42,p+hh*.27),a,font=fa,fill=RED,anchor="lm");d.text((p+42,p+hh*.66),b,font=fb,fill=DK,anchor="lm");return np.array(im)
RP=reporter();RT=c(79.8)
def chip(t):
    f=F(38 if V else 32,0);w=int(tl(t,f))+44;hh=62 if V else 54;im=Image.new("RGBA",(w,hh));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,hh-1),12,fill=(20,20,26,190));d.text((w/2,hh/2+3),t,font=f,fill="white",anchor="mm");return np.array(im)
CH={t:chip(t) for t in(PF,FF)};ms=MapScene(T)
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
    u=(t-s["t0"])/(s["t1"]-s["t0"]);u=u if s["k"]=="v" else 1-(1-u)**1.5;v=[a+(b-a)*u for a,b in zip(s["a"],s["b"])];return fit(ST_[s["n"]] if s["k"]=="p" else f,v,mute)
def draw(fr,part,t,s):
    T.blit(fr,T.ov,0,0);G=t if part=="A" else AL+IN+t
    if s["k"]!="m": T.watermark(fr,G)
    rp=part=="C" and t>=RT;l=LAB.get(s.get("n")) if s["k"]=="p" else None
    if l: T.blit(fr,CH[l],40,(400 if t>=2.65 else 220) if V else (205 if rp else 40))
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
EC=endcard();O=AL+IN

SH=True;qE=7.5;EL=3.3;TOT=qE+EL;ST_["letq"]=cv2.imread("src/letq9.png")
SA=[P("cow",(.44,.70,1.25),(.44,.72,2.0),0,1.4),P("scrub",(.72,.6,1.5),(.68,.6,1.1),1.4,2.62),P("face",(.50,.55,1.0),(.46,.55,1.2),2.62,3.55),P("thorn",(.5,.62,1.3),(.62,.55,1.05),3.55,5.15),P("letq",(.5,.5,1.0),(.5,.40,1.18),5.15,qE)]
LA=[(0,1.38,C("ગૌચર ગાયનું...",[("ટીંબી, ",1),("જાફરાબાદ",0)])),(1.42,2.6,C("રાજ બાવળનું!",[("ગૌચર પર ",0),("કબજો કોનો?",1)])),(2.65,5.1,C("ગાય ભૂખી!",[("ને બાવળ ",0),("તાજોમાજો!",1)])),(5.2,qE+1,C("પત્ર કોણે લખ્યો?",[("નામ જાણીને ",0),("નવાઈ લાગશે!",1)]))]
def shape(w,h_,fn):
    k=3;im=Image.new("RGBA",(w*k,h_*k));fn(ImageDraw.Draw(im),k);return np.array(im.resize((w,h_),Image.LANCZOS))
if SH:
    def mk():
        im=Image.new("RGBA",(W,H));d=ImageDraw.Draw(im);d.text((W/2,530),"પૂરો વીડિયો જુઓ",font=F(128),fill=RED,anchor="mm",stroke_width=12,stroke_fill="white")
        w,h_=960,540;x,y=60,640;im.alpha_composite(shadowed(w+16,h_+16,40,24,170,18),(x-48,y-48));d=ImageDraw.Draw(im);d.rounded_rectangle((x-8,y-8,x+w+8,y+h_+8),24,fill="white")
        t=Image.open("BharatSetu_Timbi_Gauchar_thumbnail_16x9.jpg").convert("RGB").resize((w,h_),Image.LANCZOS);m=Image.new("L",(w,h_));ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h_-1),18,fill=255);im.paste(t,(x,y),m);return np.array(im)
    EN=mk();f_=F(62,0);t_="નીચે આપેલી લિંક પર ક્લિક કરો" if MODE=="yt" else "YouTube પર, લિંક બાયોમાં છે";w_=int(tl(t_,f_))+100;im=shadowed(w_,124,30,62,130,12);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w_,154),62,fill=RED);d.text((30+w_/2,94),t_,font=f_,fill="white",anchor="mm");PL=np.array(im)
    pb=lambda r:shape(2*r+8,2*r+8,lambda d,k:(d.ellipse((0,0,(2*r+8)*k-1,(2*r+8)*k-1),fill="white"),d.ellipse((6*k,6*k,(2*r+2)*k,(2*r+2)*k),fill=RED),d.polygon([((r+4-r*.28)*k,(r+4-r*.48)*k),((r+4-r*.28)*k,(r+4+r*.48)*k),((r+4+r*.52)*k,(r+4)*k)],fill="white")))
    PB=[pb(r) for r in range(68,81)];AR_=shape(150,80,lambda d,k:(d.line([(14*k,14*k),(75*k,62*k),(136*k,14*k)],fill="white",width=30*k,joint="curve"),d.line([(18*k,16*k),(75*k,60*k),(132*k,16*k)],fill=RED,width=17*k,joint="curve")))
    k_=cv2.resize(fit(ST_["scrub"],(.6,.6,1.1),0),(135,240),interpolation=cv2.INTER_AREA);BG=cv2.addWeighted(cv2.resize(cv2.GaussianBlur(k_,(0,0),5),(W,H),interpolation=cv2.INTER_CUBIC),.3,np.full((H,W,3),255,np.uint8),.7,0)
def endf(t):
    fr=BG.copy();T.blit(fr,T.ov,0,0);i=ease(t/.35);T.blit(fr,EN,0,(1-i)*160,i);r=PB[int(round(6+6*np.sin(t*2*np.pi*1.1)))];T.blit(fr,r,540-r.shape[1]//2,910-r.shape[0]//2,ease((t-.25)/.25))
    j=ease((t-.3)/.3);T.blit(fr,PL,(W-PL.shape[1])//2,1235+(1-j)*60,j)
    if t>.6:
        for n in(0,1): T.blit(fr,AR_,(W-150)//2,1400+n*58+14*np.sin(t*2*np.pi*1.4),ease((t-.6)/.2)*(.55+.45*np.sin(t*2*np.pi*1.4-n*1.1)))
    return fr

def frame(t):
    if t>=qE: return endf(t-qE)
    s=[q for q in SA if q["t0"]<=t<q["t1"]][0];fr=raw(s,None,t,True);draw(fr,"A",t,s)
    if t>=2.65: i=ease((t-2.65)/.4);T.blit(fr,RP,16-(1-i)*700,200,i)
    return fr
if STILL: cv2.imwrite("sts.jpg",np.hstack([cv2.resize(frame(t),(405,720),interpolation=cv2.INTER_AREA) for t in STILL]));sys.exit()
M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx();t_=np.arange(int(1.1*SR))/SR;S["boom"]=st2(np.sin(2*np.pi*(48*t_+14*np.exp(-t_*9)))*np.exp(-t_*4)*.42)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);put(vs(0,qE),0);put(vs(7.5,8.72),qE+.15);put(fade(bed(TOT,.05),.1,.3),0);put(S["boom"],0,1)
for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["boom"],a+.15,.8)
put(S["whoosh"],qE);put(S["stamp"],qE+.3,.8);put(S["ding"],qE+1.6,.9);put(S["ding"],qE+2.2,.6);M=M[:int(TOT*SR)]
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mixs.wav"],input=M.tobytes());out="BharatSetu_Timbi_Gauchar_10sec_"+{"yt":"YouTube","ig":"Instagram"}[MODE]+".mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-i","mixs.wav","-c:v","libx264","-preset","medium","-crf","19","-maxrate","8M","-bufsize","16M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",out],stdin=subprocess.PIPE)
for i in range(int(round(TOT*30))): e.stdin.write(frame(i/30).tobytes())
e.stdin.close();e.wait();print(out,TOT)
