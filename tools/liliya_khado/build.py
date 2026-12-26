import sys,os
from gfx import *
from repcard import rep
V=len(sys.argv)>1 and sys.argv[1]=="916"
T=Theme(V,"લીલીયા, જિ. અમરેલી");W,H=T.W,T.H
AL,IN=10.2,4.3
bA=(16.62,27.2);bB=(43.72,52.06)
J1=14.0;K1=J1+bA[1]-bA[0]+.1;J2=K1+60.62-24.62+.1;K2=J2+bB[1]-bB[0]+.1
def B(v): return v-10.42 if v<24.45 else (K1+v-24.62 if v<60.7 else K2+v-60.75)
RT=B(79.38)+.12;END=RT+1.75;TOT=AL+IN+END+5.3
PH={n:cv2.imread(f"p_{n}.png") for n in "water out street tape warn pull pit1 pit2".split()}
def fitf(s,z,mw,b=1):
    f=F(z,b)
    while tl(s,f)>mw: f=F(f.size-2,b)
    return f
def tx(d,x,y,s,z,mw=9999,c=DK,b=1,an="mm",st=0): d.text((x,y),s,font=fitf(s,z,mw,b),fill=c,anchor=an,stroke_width=st,stroke_fill="white")
def layer(fn):
    im=Image.new("RGBA",(W,H));fn(im);bb=im.getbbox();return np.array(im.crop(bb)),bb[0],bb[1]
def box(im,x,y,w,h,r=22,bar=1,fill="white"):
    im.alpha_composite(shadowed(int(w),int(h),30,r,140,12),(int(x)-30,int(y)-30));d=ImageDraw.Draw(im);d.rounded_rectangle((x,y,x+w,y+h),r,fill=fill)
    if bar: d.rounded_rectangle((x,y,x+18,y+h),9,fill=RED)
    return d
def em(im,c,s,cx,cy): e=emoji(c,s);im.alpha_composite(e,(int(cx-e.width/2),int(cy-e.height/2)))
def show(fr,L,t):
    for a,(im,x,y),k in L:
        if t<a: continue
        i=ease((t-a)/.32)
        if k=="pop":
            z=1.45-.45*i
            if z>1.004: q=cv2.resize(im,None,fx=z,fy=z);T.blit(fr,q,x-(q.shape[1]-im.shape[1])/2,y-(q.shape[0]-im.shape[0])/2,i)
            else: T.blit(fr,im,x,y)
        else: T.blit(fr,im,x+(1-i)*({"R":260,"L":-260,"U":0}[k]),y+((1-i)*160 if k=="U" else 0),i)
def pill(cx,y,s,z,bg=RED,fg="white"):
    def f(im): w=tl(s,F(z))+70;box(im,cx-w/2,y,w,z*1.7,int(z*.5),0,bg);ImageDraw.Draw(im).text((cx,y+z*.88),s,font=F(z),fill=fg,anchor="mm")
    return layer(f)
def card2(x,y,w,h,l1,l2,z1=100,z2=48,c=RED,e=None):
    def f(im):
        d=box(im,x,y,w,h);m=x+w/2+8+(70 if e else 0);mw=w-90-(150 if e else 0)
        if e: em(im,e,110,x+100,y+h/2)
        tx(d,m,y+h*(.38 if l2 else .52),l1,z1,mw,c)
        if l2: tx(d,m,y+h*.78,l2,z2,mw,GR,0)
    return layer(f)
GR_=pill(110,H-T.bh-60,"ગ્રાફિક્સ",26,(60,60,68)) if not V else pill(120,H-T.bh-70,"ગ્રાફિક્સ",32,(60,60,68))
# ---------- section view of the road: pit, depth, symbolic bike
GY,PX0,PX1,PB=520,760,1230,960        # road level, pit, bottom (pit is not to scale)
def section():
    im=Image.new("RGB",(W,H),(18,22,44));d=ImageDraw.Draw(im)
    for y in range(GY): k=y/GY;d.line((0,y,W,y),fill=(int(14+30*k),int(18+30*k),int(42+44*k)))
    r=np.random.default_rng(4)
    for _ in range(90): x,y=r.integers(0,W),r.integers(0,260);d.ellipse((x,y,x+2,y+2),fill=(170,175,205))
    for x,w,h in((0,230,250),(250,180,190),(1380,240,230),(1640,280,290)):
        d.rectangle((x,GY-h,x+w,GY),fill=(34,38,66))
        for i in range(3): d.rectangle((x+30+i*62,GY-h+44,x+62+i*62,GY-h+88),fill=(86,78,66) if i==1 else (48,52,82))
    d.rectangle((0,GY,W,H),fill=(112,82,58))
    for _ in range(1500):
        x,y,s=int(r.integers(0,W)),int(r.integers(GY+44,H)),int(r.integers(3,15));c=int(r.integers(-22,26));d.ellipse((x,y,x+s*1.5,y+s),fill=(112+c,82+c,58+c))
    d.rectangle((0,GY,W,GY+40),fill=(62,64,72));d.line((0,GY,W,GY),fill=(150,152,160),width=5)
    pts=[(PX0,GY-3),(PX1,GY-3)]
    for i in range(1,9): pts.append((PX1-10-r.integers(0,34),GY+(PB-GY)*i/8))
    for i in range(8,0,-1): pts.append((PX0+10+r.integers(0,34),GY+(PB-GY)*i/8))
    d.polygon(pts,fill=(24,18,18));wy=PB-150
    m=Image.new("L",(W,H));ImageDraw.Draw(m).polygon(pts,fill=255);wm=Image.new("L",(W,H));ImageDraw.Draw(wm).rectangle((0,wy,W,H),fill=255);im.paste((74,86,80),mask=Image.fromarray(np.minimum(np.array(m),np.array(wm))))
    d.line((PX0+30,wy,PX1-30,wy),fill=(150,170,160),width=4)
    for x0,x1,c in((PX0-60,PX0+90,(225,228,232)),(PX1-120,PX1+60,(150,132,112))): d.rounded_rectangle((x0,wy-64,x1,wy-16),8,fill=c)
    for cx,sg in((PX0-150,1),(PX1+150,1)): d.polygon([(cx-130,GY),(cx-40,GY-62),(cx+30,GY-74),(cx+130,GY)],fill=(128,98,72))
    return np.array(im)[...,::-1].copy()
SEC=section() if not V else None
def tri_(d,x,y,s,c): d.polygon([(x-14,y),(x+14,y),(x,y+s)],fill=c)
CL_=pill(1520,610,"બાઈટમાં દાવો",44,(60,60,68)) if not V else None
def PIT(t):
    fr=SEC.copy();u=t-S0["PIT"];q=ease((u-.2)/1.3) if u<1.5 else 1;y=int(GY+(PB-GY)*q);x=PX0+235
    for a in(0,1): cv2.line(fr,(x,GY),(x,y),((255,255,255),(28,14,178))[a],(22,12)[a],cv2.LINE_AA)
    cv2.fillPoly(fr,[np.array([[x-34,y-34],[x+34,y-34],[x,y+6]],np.int32)],(28,14,178),cv2.LINE_AA)
    n=max(1,int(round(10*q)));im=NUMS[n];T.blit(fr,im,1290,690)
    show(fr,PTL,t);return fr
def num(n):
    im=Image.new("RGBA",(620,230));im.alpha_composite(shadowed(540,170,30,22,150,12),(0,0));d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,570,200),22,fill="white");d.rounded_rectangle((30,30,48,200),9,fill=RED);d.text((310,118),f"{n} ફૂટ"+("થી વધુ!" if n==10 else ""),font=F(104 if n<10 else 88),fill=RED,anchor="mm");return np.array(im)
NUMS=[num(max(1,n)) for n in range(11)]
def bike():
    k=3;im=Image.new("RGBA",(300*k,250*k));d=ImageDraw.Draw(im);S=lambda *a:[v*k for v in a]
    for x in(66,232):
        d.ellipse(S(x-46,150,x+46,242),fill=(16,16,20));d.ellipse(S(x-31,165,x+31,227),fill=(120,124,134));d.ellipse(S(x-24,172,x+24,220),fill=(30,32,40));d.ellipse(S(x-8,188,x+8,204),fill=(200,202,210))
    d.line(S(66,196,120,140),fill=(200,202,210),width=9*k);d.line(S(232,196,204,112),fill=(200,202,210),width=9*k);d.polygon(S(70,128,150,120,206,116,214,140,150,196,104,190),fill=(24,26,34));d.rounded_rectangle(S(138,112,212,144),12*k,fill=(178,14,28));d.rounded_rectangle(S(56,112,142,128),7*k,fill=(40,42,52));d.line(S(204,112,196,86),fill=(200,202,210),width=7*k)
    for x,c in((84,(66,96,160)),(134,(196,120,40))):
        d.rounded_rectangle(S(x-20,48,x+24,120),16*k,fill=c);d.ellipse(S(x-14,8,x+30,52),fill=(38,40,48));d.rounded_rectangle(S(x+10,22,x+32,36),5*k,fill=(150,190,215));d.line(S(x+6,68,x+50,92),fill=c,width=13*k);d.line(S(x+4,114,x+46,122,x+36,172),fill=(52,56,74),width=16*k,joint="curve")
    d.ellipse(S(222,104,244,128),fill=(255,236,150));return im.resize((300,250),Image.LANCZOS)
BK=bike()
def beam(fr,x,y):
    ov=fr.copy();cv2.fillPoly(ov,[np.array([[x,y-6],[x+330,y-46],[x+330,y+96],[x,y+8]],np.int32)],(150,225,250),cv2.LINE_AA);cv2.addWeighted(ov,.28,fr,.72,0,fr)
QM=[np.array(emoji("❗",s)) for s in range(130,151,4)]
def RIDE(t):
    fr=SEC.copy();u=t-S0["RIDE"];f=B(27.35)-S0["RIDE"]
    if u<f: x=-260+(PX0-190+260)*(u/f)**.9;y=GY-246+3*np.sin(u*26);T.blit(fr,np.array(BK),x,y);beam(fr,int(x+238),int(y+116))
    else:
        q=min(1,(u-f)/.55);p=q*q;x=PX0-190+230*q;y=GY-246+(PB-GY-100)*p;a=-58*q;g=np.array(BK.rotate(a,Image.BICUBIC,expand=True));cx,cy=x+150,y+125;T.blit(fr,g,cx-g.shape[1]/2,cy-g.shape[0]/2)
        wy=PB-150
        if q>=1:
            wv=fr[wy:PB-6,PX0+44:PX1-44];wv[:]=cv2.addWeighted(wv,.5,np.full_like(wv,(80,86,74)),.5,0);s=u-f-.55
            if s<.8:
                for i in range(12): an=np.pi*(i+.5)/12;r=60+330*s;px=int(PX0+235+r*np.cos(an)*.8);py=int(wy-r*np.sin(an)*1.1+520*s*s);cv2.circle(fr,(px,py),max(2,int(13*(1-s))),(170,190,180),-1,cv2.LINE_AA)
            g=QM[int((.5+.5*np.sin(u*9))*5.9)];T.blit(fr,g,PX0+235-g.shape[1]/2,330-g.shape[0]/2,ease(s/.2))
    show(fr,RDL,t);return fr
def tile(cx,e,s,hot=0):
    def f(im): d=box(im,cx-250,300,500,400,24,0,RED if hot else "white");em(im,e,170,cx,430);tx(d,cx,610,s,84,440,"white" if hot else DK)
    return layer(f)
HB=np.full((H,W,3),(243,236,226),np.uint8);HB=cv2.LUT(HB,np.arange(256).astype(np.uint8))
FB=cv2.convertScaleAbs(cv2.GaussianBlur(cv2.resize(T.fit(PH["tape"],.5,.45),(W//4,H//4)),(0,0),6),alpha=.42);FB=cv2.resize(FB,(W,H),interpolation=cv2.INTER_CUBIC)
if not V:
    TRL=[(B(74.65),pill(960,120,"જવાબદાર કોણ?",92),"pop"),(B(76.0),tile(360,"🏛️","તંત્ર?"),"L"),(B(76.75),tile(960,"👷","કોન્ટ્રાક્ટર?"),"U"),(B(77.55),tile(1560,"🎲","કે નસીબ?",1),"R")]
    DML=[(B(65.5),pill(960,110,"લોકોની સીધી માંગ",80),"pop"),(B(67.2),card2(330,310,1260,210,"રોડ પર સલામતી ગોઠવો","",96,48,DK,"🚧"),"L"),(B(68.65),card2(330,570,1260,210,"કામ વહેલી તકે પૂરું કરો","",96,48,DK,"⏱️"),"R")]
def TRI(t): fr=FB.copy();show(fr,TRL,t);return fr
def DEM(t): fr=FB.copy();show(fr,DML,t);return fr
GS=dict(PIT=PIT,RIDE=RIDE,TRI=TRI,DEM=DEM)
MapScene.PIN=(714,700);ms=MapScene(T)
VID=("d1","d2","d3","d4","d5","d6","nig","bite")
SA=[("tape",0,1.38,None,(.5,.40,1.),(.52,.44,1.12)),("street",1.38,2.3,None,(.5,.18,1.1),(.5,.24,1.1)),("water",2.3,4.85,None,(.5,.30,1.),(.52,.53,1.25)),("pull",4.85,7.5,None,(.5,.20,1.),(.5,.66,1.)),("nig",7.5,8.95,(15.2,1),(.5,.48,1.),(.5,.52,1.12)),("warn",8.95,AL,None,(.5,.50,1.),(.47,.54,1.18))]
SC=[("MAP",0,B(13.2)),("d1",B(13.2),B(15.2),(2,1),(.5,.5,1.),(.5,.5,1.06)),("d3",B(15.2),B(17.45),(1,1),(.5,.5,1.),(.48,.5,1.08)),("d5",B(17.45),B(21.2),(.6,1),(.5,.45,1.),(.48,.5,1.12)),("pit1",B(21.2),J1,None,(.5,.35,1.),(.52,.55,1.3)),
("bite",J1,J1+2.7,(bA[0],1),(.5,.5,1.),(.5,.48,1.06)),("PIT",J1+2.7,J1+7.0),("bite",J1+7.0,K1-.05,(bA[0]+7.0,1),(.5,.45,1.12),(.5,.45,1.2)),
("RIDE",K1-.05,B(28.95)),("street",B(28.95),B(32.1),None,(.5,.20,1.),(.5,.26,1.06)),("tape",B(32.1),B(35.75),None,(.5,.44,1.),(.62,.47,1.35)),("tape",B(35.75),B(37.95),None,(.95,.544,2.5),(.95,.544,2.64)),("water",B(37.95),B(41.4),None,(.5,.30,1.),(.55,.52,1.15)),("warn",B(41.4),B(44.05),None,(.5,.22,1.),(.5,.42,1.06)),
("d2",B(44.05),B(46.8),(3,1),(.5,.5,1.),(.5,.52,1.06)),("d4",B(46.8),B(49.05),(.5,1),(.5,.5,1.),(.52,.5,1.08)),("pit2",B(49.05),B(52.25),None,(.5,.70,1.),(.5,.42,1.)),("nig",B(52.25),B(53.55),(15.2,1),(.5,.52,1.1),(.5,.48,1.2)),("nig",B(53.55),B(57.0),(1.0,1),(.5,.5,1.),(.5,.45,1.05)),("pull",B(57.0),J2,None,(.5,.20,1.),(.5,.68,1.)),
("bite",J2,K2-.05,(bB[0],1),(.5,.5,1.),(.5,.46,1.14)),("out",K2-.05,B(62.45),None,(.5,.40,1.),(.5,.46,1.)),("out",B(62.45),B(65.4),None,(.5,.42,1.),(.45,.50,1.2)),("DEM",B(65.4),B(70.95)),("warn",B(70.95),B(74.6),None,(.5,.50,1.),(.47,.56,1.35)),("TRI",B(74.6),B(78.5)),("d1",B(78.5),END,(6,1),(.5,.5,1.),(.5,.48,1.08))]
S0={s[0]:s[1] for s in SC if s[0] in GS}
if not V: RDL=[(B(27.85),pill(960,60,"સીધા ખાડામાં!",96),"pop")];PTL=[(S0["PIT"]+.5,pill(1560,560,"જૈમિન પાઠકનો દાવો",46,(60,60,68)),"pop")]
C=T.card
LA=[(0,1.3,C("રોડ વચ્ચે ખાડો!",[("લીલીયા, ",0),("જિ. અમરેલી",1)])),(1.42,2.25,C("અંધારી રાત...",[("અમરેલી ",0),("રોડ",1)])),(2.38,4.8,C("બે જણા સીધા અંદર!",[("બાઈક ",0),("સાથે",1)])),(4.95,7.45,C("પડવાનું પ્રજાએ?",[("ખાડો ",0),("તંત્રનો",1)])),(7.6,8.9,C("એ બેનું થયું શું?",[("જવાબ ",0),("અંદર છે",1)])),(9.05,AL+1,C("પૂરો અહેવાલ",[("જવાબ માટે ",0),("જુઓ",1)]))]
def L(a,b,h,*s): return (B(a),B(b),C(h,[(x,i%2) for i,x in enumerate(s)]))
LC=[(.35,B(13.1),C("લીલીયા મોટા",[("જિ. ",0),("અમરેલી",1)])),L(13.35,15.1,"મંડળી પાસે જ!","કિસાન સેવા ","સહકારી મંડળી"),L(15.3,17.35,"રોડ ખોદાયો","પાણીની ","લાઇન માટે"),L(17.6,19.2,"ઘરે ક્યારે?","પાણીની ","રાહ"),L(19.45,21.1,"ખાડામાં તો પહોંચ્યું!","પાણી ","હાજર છે"),L(21.45,24.3,"ખાડો કેવો છે?","સાંભળો ","જૈમિન પાઠકને"),
L(24.75,27.2,"બાઈક પર બે જણા","રાતનો ","સમય"),L(29.2,32.0,"આડશ નહોતી?","સ્થાનિકોનો ","આક્ષેપ"),L(32.3,35.65,"બાજુમાં લટકે પટ્ટી!","બાઈક હજી ","ખાડામાં છે"),L(35.95,37.85,"કામ ચાલુ છે!","પટ્ટી પર ","લખ્યું છે"),L(38.15,41.3,"વાહ સાહેબ!","ખાડા સામે ","એક પટ્ટી?"),L(41.55,43.95,"પટ્ટી વાંચવી?","કે અંધારામાં ","બાઈક ચલાવવું"),
L(44.3,46.7,"ક્યારે પૂરું થશે?","કામ ","લાંબા સમયથી ચાલુ"),L(46.95,48.95,"વાહનો ફસાય છે","સ્થાનિકો કહે છે, ","અવારનવાર"),L(49.25,52.1,"ખાડો નવો નથી!","બેદરકારી પણ ","નવી નથી"),L(52.4,53.45,"એ બેનું શું થયું?","હવે ","જવાબ"),L(53.75,55.2,"ગામ દોડ્યું!","તંત્ર ","પહેલાં"),L(55.45,56.95,"બંને બહાર!","લોકોએ ","બચાવ્યા"),L(57.2,60.5,"દોરડાથી ખેંચ્યું!","ભારે જહેમતે ","બાઈક બહાર"),
L(60.85,62.35,"સામાન્ય ઈજા","સદનસીબે ","બંનેને"),L(62.6,65.3,"નસીબે બચાવ્યા!","વ્યવસ્થાએ ","નહીં"),L(71.3,74.5,"કાલે જીવ જાય તો?","ગંભીર ","સવાલ"),(B(78.75),END+1,C("કોમેન્ટમાં લખો",[("જવાબદાર ",0),("કોણ?",1)]))]
RP=np.array(rep(.95))
def lowers():
    def f(im): d=box(im,60,H-T.bh-190,760,160,16);tx(d,448,H-T.bh-190+58,"જૈમિન પાઠક",72,680,RED);tx(d,448,H-T.bh-190+124,"બાઈટ: એડવોકેટ",44,680,DK,0)
    return layer(f)
BN=lowers()
def place(z=1.):
    f,g=F(118*z),F(40*z,0);a,b="લીલીયા","જિ. અમરેલી";w=int(max(tl(a,f),tl(b,g)))+70;h=int(226*z);im=shadowed(w,h,30,24);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),24,fill="white");d.rounded_rectangle((30,30,48,30+h),9,fill=RED);d.text((36+w/2,30+h*.41),a,font=f,fill=RED,anchor="mm");d.text((36+w/2,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
PL_=place()
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);Lg=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");Lg.thumbnail((560,425),Image.LANCZOS)
    y=50;e.paste(Lg,((W-Lg.width)//2,y),Lg);y+=Lg.height+45;d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=105
    f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm");y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=68;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm")
    d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()
def ring(fr,cx,cy,rx,ry,p):
    if p>0:
        for c,w in(((255,255,255),20),((28,14,178),11)): cv2.ellipse(fr,(int(cx),int(cy)),(rx,ry),-8,-90,-90+360*min(1,p),c,w,cv2.LINE_AA)
def draw(fr,part,t,s):
    k=s[0];G_=t if part=="A" else AL+IN+t
    if part=="C" and k=="tape" and s[4][2]>2: ring(fr,1465,540,265,170,(t-s[1]-.25)/.45)
    T.blit(fr,T.ov,0,0)
    if part=="A": T.blit(fr,PL_,10,10)
    if k in("PIT","RIDE"): T.blit(fr,*GR_)
    if k not in GS and k!="MAP": T.watermark(fr,G_)
    T.cards(fr,LA if part=="A" else LC,t)
    if k=="bite": i=ease((t-s[1]-(.25 if s[1] in(J1,J2) else -1))/.35);T.blit(fr,BN[0],BN[1]-(1-i)*900,BN[2],i)
    if part=="C" and t>=RT-.1: i=ease((t-RT+.1)/.35);T.blit(fr,RP,10-(1-i)*700,10,i)
def panel(f,p):
    """tall phone clip: sharp middle, its own blur on both sides"""
    h,w=f.shape[:2];q=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(f[h//4:h*3//4],(240,135),interpolation=cv2.INTER_AREA),(0,0),7),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.75)
    pw=980;cw=w/p[2];ch=cw*H/pw;x=np.clip(p[0]*w-cw/2,0,w-cw);y=np.clip(p[1]*h-ch/2,0,h-ch);k=pw/cw;z=cv2.warpAffine(f,np.float32([[k,0,-x*k],[0,k,-y*k]]),(pw,H),flags=cv2.INTER_CUBIC);z=cv2.addWeighted(z,1.4,cv2.GaussianBlur(z,(0,0),3),-.4,0);X=(W-pw)//2;q[:,X-6:X+pw+6]=255;q[:,X:X+pw]=cv2.convertScaleAbs(z,alpha=1.3,beta=4);return q
def raw(s,f,t,mute):
    k,t0,t1=s[:3];u=min(1,max(0,(t-t0)/(t1-t0)))
    if k=="MAP": return ms.frame(t,t0,t1)
    if k in GS: return GS[k](t)
    a,b=s[4],s[5];p=[a[i]+(b[i]-a[i])*u for i in range(3)];q=T.fit(PH[k] if k in PH else f,*p) if k!="nig" else panel(f,p)
    if mute: g=cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR);q=cv2.addWeighted(q,.8,g,.2,0)
    return q
def play(S,part,sink):
    prev=None;i=0
    for s in S:
        n=int(round(s[2]*FPS))-i;it=frames(f"raw/{s[0]}.mp4",s[3][0],n,s[3][1]) if s[0] in VID else (None for _ in range(n))
        for j,f in enumerate(it):
            t=i/FPS;fr=raw(s,f,max(t,s[1]),part=="A")
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            keep=fr.copy() if j>=n-1 else None;draw(fr,part,t,s);sink(fr);i+=1
            if keep is not None: last=keep
        prev=last
def still(x):
    part,t=("A",x) if x<AL else ("C",x-AL-IN)
    if part=="C" and t>=END: return EC
    for s in(SA if part=="A" else SC):
        if s[1]<=t<s[2]: break
    f=list(frames(f"raw/{s[0]}.mp4",s[3][0]+(t-s[1])*s[3][1],1))[-1] if s[0] in VID else None;fr=raw(s,f,t,part=="A");draw(fr,part,t,s);return fr
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
O=AL+IN
def audio():
    S=sfx();M=np.zeros((int(TOT*SR)+SR,2),np.float32)
    def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
    vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)])
    put(vs(0,10.12),0);put(load(R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"),AL);put(vs(10.42,24.3),O);put(vs(24.62,60.6),O+K1);put(vs(60.75,79.42),O+K2);put(fade(load("rep.wav"),.02,.05),O+RT)
    for b,j in((bA,J1),(bB,J2)): put(fade(load("raw/bite.mp4",*b,BITE_AF),.05,.08),O+j)
    put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
    amb=load("raw/inc.mp4",20,52,"highpass=f=120,loudnorm=I=-26:TP=-4");put(fade(amb[int(15*SR):int(25*SR)],.05,.5),0,.4);put(fade(amb[:int(9*SR)],.3,.4),O+B(52.25),.4)
    put(fade(bed(AL,.05),.3,.3),0);put(fade(bed(TOT-O,.045),.4,.6),O);put(S["stamp"],0,1.)
    for a,_,_ in LA[1:]: put(S["whoosh"],a,.8);put(S["ding"],a+.28,.6)
    for a,_,_ in LC: put(S["whoosh"],O+a,.8);put(S["ding"],O+a+.28,.6)
    for Q in(PTL,TRL,DML,RDL):
        for a,_,k in Q: put(S["stamp" if k=="pop" else "whoosh"],O+a,.9);put(S["ding"],O+a+.2,.35)
    for i in range(10): put(S["ding"],O+S0["PIT"]+.2+1.1*i/10,.13+.02*i)
    put(S["stamp"],O+S0["PIT"]+1.45,1.3);put(S["stamp"],O+B(27.35)+.5,1.6);put(S["whoosh"],O+B(27.35),1.2);put(S["whoosh"],O+B(35.75)+.25);put(S["whoosh"],O+RT-.1)
    M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix.wav"],input=M.tobytes())
OUT="1_YouTube_Long_Liliya_Khado_16x9.mp4"
if __name__=="__main__":
    if sys.argv[1]=="st":
        x=[float(a) for a in sys.argv[2:]] or [s[1]+(s[2]-s[1])*.7 for s in SA]+[O+s[1]+(s[2]-s[1])*.8 for s in SC]+[O+END-.3,O+END+1]
        r=[cv2.resize(still(a),(640,360),interpolation=cv2.INTER_AREA) for a in x]
        while len(r)%5: r.append(np.zeros_like(r[0]))
        cv2.imwrite("st.jpg",np.vstack([np.hstack(r[i:i+5]) for i in range(0,len(r),5)]));print(TOT,END,J1,K1,J2,K2)
    else:
        audio();e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","6M","-bufsize","10M","-pix_fmt","yuv420p","vid.mp4"],stdin=subprocess.PIPE)
        w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SA,"A",w)
        e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H},tpad=stop_mode=clone:stop_duration=1","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
        play(SC,"C",w)
        for _ in range(int(5.3*FPS)): w(EC)
        e.stdin.close();e.wait();subprocess.run(f"ffmpeg -v error -y -i vid.mp4 -i mix.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart {OUT}",shell=True);print("done",TOT)
