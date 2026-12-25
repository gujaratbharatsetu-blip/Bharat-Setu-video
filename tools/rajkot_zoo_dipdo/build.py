import sys,os
from gfx import *
from repcard import rep
FMT=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=FMT=="916";T=Theme(V,"રાજકોટ" if V else "પ્રદ્યુમન પાર્ક ઝૂ, રાજકોટ");W,H=T.W,T.H
AL,IN=8.95,4.3;V0=9.34;BS,BE=129.5,138.1;CUT=58.74;RES=58.95;BT0=CUT+.2-V0;BT1=BT0+BE-BS;SH=BT1+.12-(RES-V0)
B=lambda v:v-V0+(SH if v>58.85 else 0)
END=B(97.15);TOT=AL+IN+END+5.3
I=lambda n:cv2.imread(n)
PH={"L1":I("leo1.jpg"),"L2":I("leo2.jpg"),"DE":I("deer.jpg"),"PO":I("pond.jpg"),"RO":I("road.jpg")};VID=("cga","cgb","int")
CUTL=cv2.cvtColor(np.array(Image.open("leo_cut.png")),cv2.COLOR_RGBA2BGRA)
def aff(src,cx,cy,z,hh=None):
    h,w=src.shape[:2];ar=W/H;ch=h/z;cw=ch*ar
    if cw>w/z: cw=w/z;ch=cw/ar
    x=np.clip(cx*w-cw/2,0,w-cw);y=np.clip(cy*h-ch/2,0,h-ch);s_=W/cw
    return np.float32([[s_,0,-x*s_],[0,s_,-y*s_]])
def lab(t,c=(20,20,26,205)):
    f=F(38 if V else 32,0);w=int(tl(t,f))+40;l=Image.new("RGBA",(w,62));d=ImageDraw.Draw(l);d.rounded_rectangle((0,0,w-1,61),10,fill=c);d.text((w/2,33),t,font=f,fill="white",anchor="mm");return np.array(l)
LF,LG=lab("ફાઇલ તસવીર"),lab("પ્રતીકાત્મક ગ્રાફિક")
def tone(q,m):
    return cv2.addWeighted(q,.6,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.4,-4) if m else q
def photo(k,u,a,b):
    """still photo with a slow camera move; the wide leopard photo also gets depth"""
    e=u*u*(3-2*u)*.5+u*.5;cx,cy,z=[a[i]+(b[i]-a[i])*e for i in range(3)];im=PH[k];M=aff(im,cx,cy,z)
    q=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_AREA if M[0,0]<.7 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    if k=="L2":
        g=1.0+.045*e;px,py=1050,1160;D=np.float32([[g,0,px*(1-g)],[0,g,py*(1-g)],[0,0,1]]);c=cv2.warpAffine(CUTL,(np.vstack([M,[0,0,1]])@D)[:2].astype(np.float32),(W,H),flags=cv2.INTER_LINEAR)
        al=cv2.merge([c[...,3]]*3);q=cv2.add(cv2.multiply(q,255-al,scale=1/255),cv2.multiply(c[...,:3],al,scale=1/255))
    return q
_yy,_xx=np.mgrid[0:H//4,0:W//4].astype(np.float32)
def light(fr,x,y,r,amb=.10,gain=1.12):
    d=np.sqrt((_xx-x/4)**2+(_yy-y/4)**2)/(r/4);m=np.clip(1.25-d,0,1);m=m*m*(3-2*m);m=cv2.resize((amb+(gain-amb)*m)*200,(W,H)).clip(0,255).astype(np.uint8)
    n=fr.copy();n=cv2.multiply(n,cv2.merge([m,m,m]),scale=1/200);b=cv2.merge([255-m,np.zeros_like(m),np.zeros_like(m)]);return cv2.addWeighted(n,1,b,.06,0)
def TOR(t,t0,t1):
    """night: a torch searches the bushes, then finds the leopard"""
    u=t-t0;rv=B(38.72)-t0;q=photo("L2",min(1,u/(t1-t0)),(.5 if not V else .3,.45,1.02),(.5 if not V else .3,.45,1.06))
    P=[(0,.97,.12),(1.1,.62,.05),(2.2,.95,.14),(3.2,.68,.06),(rv-.25,.90,.1),(rv,.27 if not V else .42,.33)] ;x=np.interp(u,[p[0] for p in P],[p[1] for p in P])*W;y=np.interp(u,[p[0] for p in P],[p[2] for p in P])*H
    r=(300 if u<rv else 300+560*ease((u-rv)/.45))*(1.2 if V else 1);fr=light(q,x+6*np.sin(u*9),y+5*np.sin(u*7),r,.085);T.blit(fr,LG,40,230 if V else 30);return fr
def NIT(t,t0,t1):
    u=t-t0;q=photo("RO",u/(t1-t0),(.5,.4,1.05),(.52,.36,1.22));fr=light(q,W*(.5+.33*np.sin(u*1.15)),H*(.42+.05*np.sin(u*2)),430,.15);T.blit(fr,LG,40,230 if V else 30);return fr
def pawim(s,k=3):
    n=s*k;im=Image.new("RGBA",(n,n));d=ImageDraw.Draw(im);c=(58,38,24,255);e=lambda x,y,a,b:d.ellipse(((x-a)*n,(y-b)*n,(x+a)*n,(y+b)*n),fill=c)
    e(.5,.66,.23,.17);e(.36,.75,.12,.10);e(.64,.75,.12,.10);e(.5,.77,.10,.09)
    for x,y in((.20,.46),(.39,.27),(.61,.27),(.80,.46)): e(x,y,.095,.125)
    return im.resize((s,s),Image.LANCZOS)
def soil():
    r=np.random.default_rng(3);g=np.zeros((H//4,W//4),np.float32)
    for k,a in((60,26),(14,14),(3,9)): z=r.standard_normal((H//4//k+3,W//4//k+3)).astype(np.float32);g+=cv2.resize(z,(W//4,H//4),interpolation=cv2.INTER_CUBIC)*a*.5
    g=cv2.resize(g,(W,H),interpolation=cv2.INTER_CUBIC);f=r.standard_normal((H,W)).astype(np.float32)*7;f=cv2.GaussianBlur(f,(0,0),1.1)*1.8;b=np.array((96,136,172),np.float32);o=np.clip(b+(g+f)[...,None]*np.array((.8,.95,1.)),0,255).astype(np.uint8)
    return light(o,W/2,H*.45,W*.75,.45,1.05)
SO=soil();PWS=[]
for i in range(7):
    s=(170 if not V else 190);p=pawim(s).rotate(-72+6*np.sin(i),Image.BICUBIC,expand=True);h=Image.new("RGBA",p.size,(236,214,186,0));h.putalpha(p.getchannel("A").point(lambda v:v//3));c=Image.new("RGBA",(p.width+8,p.height+8));c.alpha_composite(h,(6,7));c.alpha_composite(Image.merge("RGBA",(*p.split()[:3],p.getchannel("A").point(lambda v:int(v*.82)))),(0,0));PWS.append((np.array(c),W*(.05+.128*i),H*((.26 if i%2 else .47)-.012*i)))
def PAW(t,t0,t1):
    u=t-t0;z=1+.05*u/(t1-t0);fr=SO.copy()
    for i,(p,x,y) in enumerate(PWS):
        k=ease((u-.12-.24*i)/.16)
        if k>0: T.blit(fr,p,x,y,k)
    fr=cv2.warpAffine(fr,np.float32([[z,0,W/2*(1-z)],[0,z,H/2*(1-z)]]),(W,H));T.blit(fr,LG,40,30 if not V else 230);return fr
MapScene.PIN=(585,597);ms=MapScene(T)
a43,z1=(.5,.5),1.02
# (kind, t0, t1, a, b)  photo: start/end (cx,cy,zoom); clip: (source start, speed), (cx,cy,zoom)
SA=[("L2",0,2.62,(.36,.40,1.25),(.30,.36,1.5)),("PO",2.62,3.78,(.45,.6,1.1),(.5,.6,1.2)),("cga",3.78,5.12,(1.5,1),(.53,.45,1.5)),("L1",5.12,7.17,(.45,.4,1.05),(.42,.36,1.4)),("L1",7.17,AL,(.43,.38,1.75),(.42,.38,1.95))]
SC=[("MAP",0,B(13.1),0,0),("RO",B(13.1),B(15.55),(.5,.5,1.02),(.5,.42,1.18)),("L2",B(15.55),B(18.3),(.62,.5,1.12),(.40,.42,1.22)),
("PO",B(18.3),B(20.7),(.35,.6,1.05),(.6,.55,1.15)),("cgb",B(20.7),B(23.0),(.5,1),(1.0,.55,2.0)),("PAW",B(23.0),B(25.82),0,0),("RO",B(25.82),B(27.85),(.5,.4,1.3),(.5,.45,1.08)),("L1",B(27.85),B(29.65),(.45,.42,1.1),(.42,.38,1.5)),
("NIT",B(29.65),B(34.2),0,0),("TOR",B(34.2),B(41.02),0,0),("L2",B(41.02),B(42.12),(.22,.32,1.9),(.21,.31,2.1)),("PO",B(42.12),B(47.0),(.65,.55,1.18),(.45,.55,1.04)),
("cga",B(47.0),B(50.72),(.3,1),(.5,.5,1.05)),("cgb",B(50.72),B(53.48),(4,1),(.45,.45,1.6)),("L1",B(53.48),B(55.68),(.5,.45,1.03),(.45,.4,1.2)),("int",B(55.68),BT0,(20.5,1),(.5,.3,1.02)),
("int",BT0,BT1,(BS,1),(.5,.3,1.1)),("L1",BT1,B(62.35),(.42,.40,1.35),(.5,.45,1.05)),("L2",B(62.35),B(64.3),(.45,.45,1.05),(.38,.42,1.18)),("cga",B(64.3),B(66.2),(6.5,1),(.53,.45,1.35)),
("DE",B(66.2),B(70.05),(.5,.6,1.02),(.55,.62,1.12)),("DE",B(70.05),B(72.15),(.68,.70,1.7),(.67,.70,2.05)),("cgb",B(72.15),B(75.45),(1.5,1),(.43,.45,1.25)),
("DE",B(75.45),B(81.05),(.62,.62,1.35),(.5,.58,1.05)),("RO",B(81.05),B(84.95),(.5,.45,1.03),(.5,.42,1.16)),("L2",B(84.95),B(88.62),(.55,.48,1.03),(.45,.45,1.14)),("PO",B(88.62),B(90.35),(.4,.6,1.15),(.35,.6,1.25)),
("L1",B(90.35),B(94.6),(.43,.40,1.2),(.45,.42,1.04)),("cga",B(94.6),END,(8,1),(.5,.45,1.15))]
C=T.card
LA=[(0,2.6,C("નવો મહેમાન આવ્યો!",[("રાજકોટના ",0),("ઝૂમાં",1)])),(2.7,3.75,C("ટિકિટ? લીધી નથી!",[("સીધી ",0),("મફત એન્ટ્રી",1)])),(3.85,5.1,C("પાંજરું? ના ભાઈ!",[("રહેવું છે તો ",0),("ખુલ્લામાં",1)])),(5.22,7.1,C("બહાર જવું નથી!",[("મહેમાન ",0),("જામી ગયા",1)])),(7.24,7.82,C("કારણ?",[("જવાબ ",0),("મજાનો છે",1)])),(7.88,AL+1,C("પૂરો અહેવાલ",[("જવાબ માટે ",0),("જુઓ",1)]))]
LC=[(.15,B(11.0),C("પ્રદ્યુમન પાર્ક ઝૂ",[("શહેર ",0),("રાજકોટ",1)])),(B(11.2),B(13.0),C("137 એકર",[("આટલું મોટું ",0),("ઝૂ",1)])),(B(13.35),B(15.45),C("ટિકિટ લઈને જોવા",[("લોકો આવે ",0),("દીપડો જોવા",1)])),(B(15.8),B(18.2),C("દીપડો પોતે આવ્યો!",[("આ વખતે ",0),("ઝૂ જોવા",1)])),
(B(18.5),B(20.6),C("ગઈકાલે સાંજે",[("માછલીઘરની ",0),("પાછળ",1)])),(B(20.85),B(22.9),C("ફ્રૂટ ગાર્ડન",[("મજૂરો ",0),("પાણી પાતા હતા",1)])),(B(23.95),B(25.7),C("આ પગલાં કોનાં?",[("જમીન પર ",0),("જંગલી પ્રાણીનાં પગલાં",1)])),(B(26.0),B(27.75),C("ટીમ દોડી",[("વેટરનરી ઓફિસરની ",0),("સ્થળ તપાસ",1)])),(B(28.35),B(29.55),C("દીપડો?",[("શંકા ",0),("એક જ!",1)])),
(B(34.45),B(36.5),C("રાત્રે 11:30 થી 12",[("શોધખોળ ",0),("ચાલુ",1)])),(B(36.65),B(38.55),C("ટોર્ચ પડી...",[("શાહમૃગના વિભાગ ",0),("પાછળ",1)])),(B(38.76),B(40.9),C("સામે દીપડો!",[("શંકા ",0),("પૂરી",1)])),(B(41.05),B(42.05),C("દોડધામ શરૂ!",[("દીપડાની હાજરીની ",0),("પુષ્ટિ થઈ",1)])),
(B(42.25),B(44.15),C("ઝૂને તાળું!",[("સવાર ",0),("પડતાં જ",1)])),(B(44.3),B(46.9),C("મુલાકાતીઓ માટે બંધ",[("અનિશ્ચિત ",0),("મુદત સુધી",1)])),(B(50.9),B(53.4),C("મહેમાનની રાહ છે!",[("પાંજરાં ",0),("તૈયાર છે",1)])),(B(53.6),B(55.6),C("જાતે કેમ નહીં જાય?",[("દીપડો ",0),("બહાર",1)])),
(B(55.9),BT1-.1,C("ડો. રાકેશ હીરપરા",[("ઝૂ સુપ્રિટેન્ડન્ટ, ",0),("રાજકોટ",1)])),(B(62.5),B(64.2),C("કોણ જાય?",[("આવી સગવડ ",0),("છોડીને",1)])),(B(64.45),B(66.1),C("હસવા જેવી નથી",[("પણ ",0),("વાત",1)])),
(B(66.35),B(69.9),C("ફેબ્રુઆરી 2020",[("આ જ ઝૂમાં ",0),("દીપડો ઘૂસ્યો હતો",1)])),(B(70.15),B(72.0),C("હરણનો શિકાર",[("ત્યારે એક ",0),("હરણ માર્યું ગયું",1)])),(B(72.4),B(75.3),C("પછી પાંજરે પુરાયો",[("દિવસોની ",0),("જહેમત પછી",1)])),
(B(76.6),B(80.95),C("બધાં પ્રાણી સલામત",[("તંત્ર કહે છે: ",0),("કોઈ જાનહાનિ નથી",1)])),(B(81.2),B(84.85),C("અવરજવર ટાળો",[("પાર્ક આસપાસ ",0),("બિનજરૂરી",1)])),(B(88.75),B(90.25),C("બંધ કેમ ન થયો?",[("એ ",0),("રસ્તો",1)]))]
def pair(title,items,mark="❓"):
    w,h=(980,440) if V else (1240,290);out=[]
    for k in range(len(items)+1):
        im,d,p=base(w,h);d.text((p+w/2,p+(54 if V else 40)),title,font=F(56 if V else 46),fill=DK,anchor="mm");n=len(items)
        for i,(e,a) in enumerate(items):
            x=p+w*(1+2*i)/(2*n);g=emoji(e if i<k else mark,160 if V else 104);im.alpha_composite(g,(int(x-g.width/2),p+(120 if V else 80)))
            if i<k:
                f=F(58 if V else 48)
                while tl(a,f)>w/n-40: f=F(f.size-2)
                d.text((x,p+h-(66 if V else 46)),a,font=f,fill=RED,anchor="mm")
            if i: d.line((p+w*i/n,p+(112 if V else 80),p+w*i/n,p+h-30),fill=(214,215,220),width=4)
        out.append(im)
    return out
def cages():
    """eight small cages appear one by one"""
    w,h=1240,300;out=[]
    for k in range(9):
        im,d,p=base(w,h);d.rounded_rectangle((p,p,p+20,p+h),9,fill=RED);d.text((p+w/2,p+58),"7 થી 8 પાંજરાં ગોઠવાયાં",font=F(64),fill=RED if k>6 else DK,anchor="mm")
        for i in range(8):
            x=p+80+i*140;y=p+125;c=(178,14,28) if i<k else (214,215,220)
            if i==7 and k>7: c=(214,130,136)
            d.rounded_rectangle((x,y,x+104,y+112),8,outline=c,width=8)
            for j in range(1,5): d.line((x+j*21,y+6,x+j*21,y+106),fill=c,width=6)
        d.text((p+w/2,p+h-28),"વન વિભાગ અને ઝૂની સંયુક્ત ટીમ",font=F(34,0),fill=GR,anchor="mm");out.append(im)
    return out
ST=[States(T,pair("પહેરો ડબલ!",[("💂","બે-બે ગાર્ડ"),("🚙","આખી રાત પેટ્રોલિંગ")]),[B(29.8),B(31.7),B(32.95)],B(34.1)),
States(T,cages(),[B(47.15)]+[B(47.7)+.22*i for i in range(8)],B(50.6)),
States(T,pair("દીપડાની સગવડ",[("🍖","જમવાનું"),("💧","પાણી"),("🏡","રહેવાનું")])+pair("દીપડાની સગવડ: બધું મફત!",[("🍖","જમવાનું"),("💧","પાણી"),("🏡","રહેવાનું")])[-1:],[B(59.0),B(59.35),B(60.05),B(60.85),B(61.3)],B(62.25)),
States(T,pair("6 વર્ષ પહેલાં રસ્તો બતાવી ગયો!",[("🐾","2020: ઘૂસ્યો"),("🐆","2026: ફરી દીપડો")]),[B(85.1),B(86.1),B(87.3)],B(88.55)),
States(T,pair("તમને શું લાગે છે?",[("🐆","દીપડો હોશિયાર?"),("😴","તંત્ર ઊંઘમાં?")])+pair("કોમેન્ટમાં લખજો!",[("🐆","દીપડો હોશિયાર?"),("😴","તંત્ર ઊંઘમાં?")])[-1:],[B(90.45),B(91.5),B(92.5),B(93.7)],B(94.5))]
RP=np.array(rep(1.0));RT=B(94.75)
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/BharatSetu_Logo_MerryChristmas_SantaHat.png").convert("RGBA");L=L.crop(L.getbbox());L.thumbnail((800,640) if V else (600,480),Image.LANCZOS)
    y=330 if V else 34;e.paste(L,((W-L.width)//2,y),L);y+=L.height+(90 if V else 45);d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(56 if V else 52,0),fill=GR,anchor="mm");y+=130 if V else 105
    f=F(64 if V else 58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=170 if V else 120;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(46 if V else 42,0),fill=GR,anchor="mm");y+=80 if V else 68;d.text((W/2,y),"9326358974",font=F(76 if V else 64,0),fill=RED,anchor="mm")
    d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()
def draw(fr,part,t):
    G=t if part=="A" else AL+IN+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G)
    if not(part=="C" and t<SC[0][2]): T.watermark(fr,G)
    T.cards(fr,LA if part=="A" else LC,t)
    if part=="C":
        for s in ST: s.draw(fr,t)
        if t>=RT:
            i=ease((t-RT)/.35)
            T.blit(fr,RP,(W-RP.shape[1])//2-(1-i)*900,H-T.bh-RP.shape[0]-22,i)
def raw(s,f,t,mute):
    k,t0,t1,a,b=s;u=(t-t0)/(t1-t0)
    if k=="MAP": return ms.frame(t,t0,t1)
    if k in("TOR","NIT","PAW"): return globals()[k](t,t0,t1)
    if k in PH:
        q=tone(photo(k,u,a,b),mute)
        T.blit(q,LF,40,565 if V else 30);return q
    return tone(T.fit(f,b[0],b[1],b[2]*(1+.05*u),0),mute)
def play(S,part,sink):
    prev=None;i=0
    for s in S:
        n=int(round(s[2]*FPS))-i;it=frames(f"raw/{s[0]}.mp4",s[3][0],n,s[3][1]) if s[0] in VID else (None for _ in range(n))
        for j,f in enumerate(it):
            t=i/FPS;fr=raw(s,f,max(t,s[1]),part=="A")
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            keep=fr.copy() if j>=n-1 else None;draw(fr,part,t);sink(fr);i+=1
            if keep is not None: last=keep
        prev=last
if STILL:
    o=[]
    for x in STILL:
        part,t=("A",x) if x<AL else ("C",x-AL-IN)
        if part=="C" and t>=END: o.append(EC);continue
        for s in(SA if part=="A" else SC):
            if s[1]<=t<s[2]: break
        f=list(frames(f"raw/{s[0]}.mp4",s[3][0]+(t-s[1])*s[3][1],1))[-1] if s[0] in VID else None;fr=raw(s,f,t,part=="A");draw(fr,part,t);o.append(fr)
    k=3;r=[cv2.resize(x,(W//k,H//k),interpolation=cv2.INTER_AREA) for x in o];n=6 if V else 4
    while len(r)%n: r.append(np.zeros_like(r[0]))
    cv2.imwrite(f"st{FMT}.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));sys.exit()
M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx()
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);O=AL+IN
put(vs(0,8.88),0);put(load(R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"),AL);put(vs(V0-.03,CUT),O-.03);put(vs(RES,97.15),O+B(RES))
put(fade(load("raw/int.mp4",BS,BE,BITE_AF),.04,.08),O+BT0,.95)
put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
b=bed(AL,.05);k=int(.3*SR);b[:k]*=np.linspace(0,1,k)[:,None];put(fade(b,.01,.3),0);put(fade(bed(TOT-O,.05),.4,.6),O);put(S["stamp"],0,.9)
for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
for i,(a,_,_) in enumerate(LC): put(S["whoosh"],O+a);put(S["stamp" if i in(3,8,11,13,21,25) else "ding"],O+a+.28,.9)
for q in range(7): put(S["stamp"],O+B(23.0)+.14+.24*q,.55)
for n,s in enumerate(ST):
    put(S["whoosh"],O+s.times[0])
    for x in s.times[1:]: put(S["stamp"],O+x,.5 if n==1 else 1);put(S["ding"],O+x,.3 if n==1 else .5)
put(S["whoosh"],O+RT);put(S["ding"],O+RT+.28)
M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix{FMT}.wav"],input=M.tobytes())
out="1_YouTube_Long_Rajkot_Zoo_Dipdo_16x9.mp4"
if os.environ.get("AUD"): sys.exit()
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix{FMT}.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","6M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
play(SA,"A",w)
e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
play(SC,"C",w)
for _ in range(int(5.3*FPS)): w(EC)
e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,round(TOT,2))
