import sys,os
from gfx import *
from repcard import rep
V=0;T=Theme(V,"ગોંડલ, જિ. રાજકોટ");W,H=T.W,T.H
AL,IN=13.0,4.3;V0,C1,C2=13.2,38.97,39.05;b1=(38.48,54.7);G=.12
J1=C1-V0+G;K1=J1+b1[1]-b1[0]+G
def B(v): return v-V0 if v<=C1 else K1+v-C2
END=B(63.45)+.45;TOT=AL+IN+END+5.3
def cvt(im): return cv2.cvtColor(np.array(im),cv2.COLOR_RGB2BGR)
_yy,_xx=np.mgrid[0:H,0:W].astype(np.float32);_v=1-.28*(((_xx-W/2)/W)**2+((_yy-H/2)/H)**2)*2
HB=(np.array((224,236,243),np.float32)[None,None]*_v[...,None]).clip(0,255).astype(np.uint8)
_n=np.random.default_rng(3).normal(0,4,(H//2,W//2)).astype(np.float32);HB=np.clip(HB.astype(np.float32)+cv2.resize(_n,(W,H))[...,None],0,255).astype(np.uint8)
GN=(20,122,62)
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
def person(p,h,left,crop=None):
    p=Image.open(p);p=p.resize((int(p.width*h/p.height),h),Image.LANCZOS)
    def f(im):
        x=left;y=H-T.bh-h;g=Image.new("L",(W,H));g.paste(p.getchannel("A"),(x,y+6));s=Image.new("RGBA",(W,H));s.putalpha(g.filter(ImageFilter.GaussianBlur(16)).point(lambda v:int(v*.5)));im.alpha_composite(s);im.paste(p,(x,y),p)
    return layer(f)
def nplate(cx,y,n,r,w=700):
    def f(im): d=box(im,cx-w/2,y,w,138,16);tx(d,cx+8,y+50,n,66,w-70,RED);tx(d,cx+8,y+106,r,42,w-70,DK,0)
    return layer(f)
def pill(cx,y,s,z,bg=RED,fg="white"):
    def f(im): w=tl(s,F(z))+70;d=box(im,cx-w/2,y,w,z*1.7,int(z*.5),0,bg);d.text((cx,y+z*.88),s,font=F(z),fill=fg,anchor="mm")
    return layer(f)
def card2(x,y,w,h,l1,l2,z1=100,z2=48,c=RED,e=None):
    def f(im):
        d=box(im,x,y,w,h);m=x+w/2+8+(70 if e else 0);mw=w-90-(150 if e else 0)
        if e: em(im,e,110,x+100,y+h/2)
        tx(d,m,y+h*(.38 if l2 else .52),l1,z1,mw,c)
        if l2: tx(d,m,y+h*.78,l2,z2,mw,GR,0)
    return layer(f)
GR_=pill(100,H-T.bh-60,"ગ્રાફિક્સ",26,(60,60,68));DG={}
def digits(fr,s,cx,cy,z,c):
    k=(s,z,c)
    if k not in DG:
        f=F(z);w=int(tl(s,f))+40;im=Image.new("RGBA",(w,int(z*1.7)));ImageDraw.Draw(im).text((w/2,z*.85),s,font=f,fill=c,anchor="mm");DG[k]=np.array(im)
    a=DG[k];T.blit(fr,a,cx-a.shape[1]/2,cy-a.shape[0]/2)
def comma(n):
    s=str(n)
    if len(s)<=3:return s
    h,t=s[:-3],s[-3:];p=[]
    while h: p.insert(0,h[-2:]);h=h[:-2]
    return ",".join(p)+","+t
def cnt(t,a,b,n): p=min(1,max(0,(t-a)/(b-a)));p=1-(1-p)**3;return int(round(n*p))
# --- scenes: Gondal school, photo session in the cold
_c=np.array((250,226,200),np.float32);CB=(np.linspace(1.02,.86,H)[:,None,None]*_c[None,None]).clip(0,255).astype(np.uint8).repeat(W,1)
_r=np.random.default_rng(11);FL=[np.array(emoji("❄️",z)) for z in(34,52,74)];SN=[(_r.uniform(0,W),_r.uniform(0,H),_r.uniform(60,150),i%3) for i in range(34)]
def snow(fr,t):
    for x,y,v,k in SN: T.blit(fr,FL[k],(x+30*np.sin(t+x))%W,(y+v*t)%(H+80)-80,.75)
def kid(e,c):
    im=Image.new("RGBA",(230,400));d=ImageDraw.Draw(im);d.rounded_rectangle((62,300,102,398),12,fill=(50,56,84));d.rounded_rectangle((128,300,168,398),12,fill=(50,56,84));d.rounded_rectangle((36,168,194,322),44,fill=c);d.polygon([(100,170),(130,170),(122,250),(115,262),(108,250)],fill=RED);h=emoji(e,170);im.alpha_composite(h,(115-h.width//2,8));return np.array(im)
KA=[kid(e,(74,120,190)) for e in("👧","👦","🧒")];KB=kid("🥶",(74,120,190))
def kids(fr,t,tc,y=520,n=6):
    for i in range(n):
        x=190+i*215;cold=t>tc+i*.09;dx=5*np.sin(t*42+i*1.7) if cold else 0;T.blit(fr,KB if cold else KA[i%3],x+dx,y)
COL=[(B(19.45),pill(850,60,"ફોટો સેશન માટે",80),"pop"),(B(20.9),card2(330,230,1040,200,"ખુલ્લા ગ્રાઉન્ડમાં!","",110,48,RED,"📸"),"U"),(B(22.45),pill(1610,395,"એ પણ ઠંડીમાં!",60,(24,84,170)),"pop")]
def COLD(t,_):
    fr=CB.copy();cv2.rectangle(fr,(0,890),(W,H),(120,170,150),-1);snow(fr,t);kids(fr,t,B(22.4));show(fr,COL,t)
    d=t-B(20.0)
    if 0<=d<.22: fr=cv2.addWeighted(fr,.25+d*3.4,np.full_like(fr,255),.75-d*3.4,0)
    return fr
NUL=[(B(23.75),pill(850,90,"ઠંડી લાગતાં",70,(24,84,170)),"pop"),(B(24.5),card2(330,240,1040,340,"3થી 4 વિદ્યાર્થીઓ","બીમાર પડ્યાં હોવાની માહિતી",150,66),"U")]+[(B(25.6)+i*.25,layer(lambda im,i=i:em(im,"🤒",190,500+i*235,760)),"pop") for i in range(4)]
def NUM(t,_): fr=HB.copy();show(fr,NUL,t);return fr
def frame_(im):
    im.alpha_composite(shadowed(820,640,30,12,150,16),(410,180));d=ImageDraw.Draw(im);d.rectangle((440,210,1260,850),fill=(150,98,40));d.rectangle((470,240,1230,820),fill=(206,232,250))
SML=[(B(31.2),layer(frame_),"U"),(B(31.65),pill(850,70,"સ્માઈલ પ્લીઝ!",90),"pop"),(B(33.0),card2(300,865,1100,130,"પછી ભલે બાળક ધ્રૂજે!","",84),"U")]
KG=np.array(Image.fromarray(kid("😁",(74,120,190))).resize((345,600)));KC=np.array(Image.fromarray(KB).resize((345,600)));CAM=np.array(emoji("📸",240))
def SMILE(t,_):
    fr=CB.copy();snow(fr,t);show(fr,SML,t)
    if t>B(31.45):
        c=t>B(32.9);k=KC if c else KG;T.blit(fr,k[:575],680+(8*np.sin(t*44) if c else 0),245);T.blit(fr,CAM,1330,430)
    for x in(B(31.6),B(33.2)):
        d=t-x
        if 0<=d<.22: fr=cv2.addWeighted(fr,.25+d*3.4,np.full_like(fr,255),.75-d*3.4,0)
    return fr
DUL=[(B(39.15),pill(850,50,"વાલીનો સીધો સવાલ",64),"pop"),(B(41.15),card2(110,230,660,420,"ફોટો સેશન","સ્કૂલનું",104,80,DK),"L"),(B(41.3),layer(lambda im:em(im,"📸",150,440,205)),"pop"),(B(42.7),layer(lambda im:tx(ImageDraw.Draw(im),850,440,"તો",120,c=RED)),"pop"),(B(43.0),card2(930,230,660,420,"દવાખાનું","બાળકોને લઈ જવાં",104,66,DK),"R"),(B(43.2),layer(lambda im:em(im,"🏥",150,1260,205)),"pop"),(B(44.2),card2(400,720,900,220,"ફરજ કોની?","",170),"U")]
def DUTY(t,_): fr=HB.copy();show(fr,DUL,t);return fr
def phone(w=430,h=800):
    im=Image.new("RGBA",(w+60,h+60));im.alpha_composite(shadowed(w,h,30,56,170,14));d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),56,fill=(24,24,30));d.rounded_rectangle((46,46,14+w,14+h),44,fill=(38,52,92));c=30+w/2
    d.rounded_rectangle((c-60,62,c+60,84),11,fill=(24,24,30));tx(d,c,150,"ઇનકમિંગ કોલ",40,360,(200,210,235),0);d.ellipse((c-95,210,c+95,400),fill="white");e=emoji("🏫",130);im.alpha_composite(e,(int(c-e.width/2),305-e.height//2));tx(d,c,470,"સ્કૂલ",92,360,"white")
    for x,cl in((c-95,(214,40,50)),(c+95,(32,160,84))): d.ellipse((x-58,630,x+58,746),fill=cl);d.arc((x-30,668,x+30,728),200,340,fill="white",width=16)
    return Image.fromarray(np.array(im))
PH=phone();PHR=[np.array(PH.rotate(a,Image.BICUBIC,expand=False)) for a in(-4,-2,0,2,4)]
def pcard(y,l,z,c): return card2(760,y,850,210,l,"",z,48,c)
PHA=[(1.5,card2(1000,360,800,210,"દીકરી ખૂબ રડે છે!","",92,48,DK),"R"),(3.0,card2(1000,620,800,210,"તેડી જાઓ!","",140,48,RED),"pop")]
PHC=[(B(46.65),pcard(330,"\"તેડી જાઓ!\"",130,DK),"R"),(B(47.7),pcard(620,"જવાબદારી પૂરી?",106,RED),"pop")]
def PHONE(t,A):
    fr=(CB if A else HB).copy();u=t if A else t-B(45.4);r=(u%1.55)<1.1 and u<3.2;k=int(2+2*np.sin(u*2*np.pi*9)) if r else 2
    if r:
        for j in range(3): cv2.circle(fr,(460 if not A else 705,560),int(330+((u*1.6+j/3)%1)*260),(28,14,178),5,cv2.LINE_AA)
    T.blit(fr,PHR[k],215 if not A else 460,130 if not A else 140);show(fr,PHA if A else PHC,t);return fr
VSL=[(B(54.4),pill(850,50,"સ્કૂલ માટે મોટું શું?",88),"pop"),(B(57.1),card2(100,250,640,480,"","બાળકની તબિયત",80,78),"L"),(B(57.2),layer(lambda im:em(im,"🤒",230,428,430)),"pop"),(B(58.15),layer(lambda im:tx(ImageDraw.Draw(im),850,490,"કે",130,c=RED)),"pop"),(B(58.3),card2(960,250,640,480,"","સારો ફોટો?",80,78),"R"),(B(58.45),layer(lambda im:em(im,"🖼️",230,1288,430)),"pop"),(B(59.35),card2(420,790,860,170,"કોમેન્ટમાં લખજો","",96,48,RED,"💬"),"U")]
def VS(t,_): fr=HB.copy();show(fr,VSL,t);return fr
GS=dict(COLD=COLD,NUM=NUM,SMILE=SMILE,DUTY=DUTY,PHONE=PHONE,VS=VS)
# parent panel: portrait clip kept sharp on the right, points on the left
_g=cv2.VideoCapture("raw/g1.mp4").read()[1];PB_=cv2.addWeighted(cv2.GaussianBlur(T.fit(_g,.5,.47,1.),(0,0),22),.55,np.full((H,W,3),(60,40,30),np.uint8),.45,0)
PX=950
WHO=nplate(480,820,"વાલી","ધોરણ 6ની વિદ્યાર્થિનીના પિતા",800)
def lc(y,h,l1,l2,z1,c=RED,z2=52): return card2(60,y,840,h,l1,l2,z1,z2,c)
PA_=[(6.0,lc(400,250,"દીકરીએ કારણ કહ્યું","અને વાલી સીધા...",84,DK,56),"L"),(8.2,lc(690,250,"આચાર્યની ઓફિસે!","",100),"L")]
PC_=[(B(28.05),lc(330,280,"વાલીનો દાવો","આંકડો આનાથી પણ...",110,DK,60),"L"),(B(30.4),lc(660,230,"મોટો છે!","",140),"pop"),
(B(35.0),lc(400,290,"સ્કૂલને સવાલ","દીકરીના પિતાનો",120,RED,60),"L"),(B(35.6),WHO,"U"),(J1+.4,WHO,"U"),(J1+.6,lc(250,220,"ફોટો સેશન સ્કૂલનું","",92,DK),"L"),(J1+6.8,lc(510,250,"તો જવાબદારી કોની?","",96),"L")]
EDG=[(B(28),B(31.27)),(B(31.27),B(39)),(J1,K1)]
def PAR(f,t,A):
    fr=PB_.copy();cv2.rectangle(fr,(PX-10,0),(PX+618,H),(255,255,255),-1);fr[:,PX:PX+608]=f[:H]
    L=PA_ if A else [x for x in PC_ if any(a-.05<=x[0]<b and a-.05<=t<b for a,b in((B(28),B(31.2)),(B(34.7),J1),(J1,K1)))]
    show(fr,L,t);return fr
MapScene.PIN=(592,664);ms=MapScene(T);RAW=("g1","g2","fa")
N1,N2,N3=(.5,.475,1.),(.5,.47,1.18),(.42,.49,1.5)
SA=[("PHONE",0,3.75),("g1",3.75,5.75,(0,1),N1,N2),("fa",5.75,9.45,(35.0,1)),("g2",9.45,11.6,(0,.75),(.5,.745,1.),(.5,.74,1.25)),("g1",11.6,AL,(2.5,1),N2,N1)]
SC=[("MAP",0,B(16.3)),("g1",B(16.3),B(19.2),(1.,1),N1,N3),("COLD",B(19.2),B(23.6)),("NUM",B(23.6),B(27.85)),("fa",B(27.85),B(31.1),(8.1,1)),("SMILE",B(31.1),B(34.8)),("fa",B(34.8),J1,(22.5,1)),("fa",J1,K1,(b1[0],1)),
("DUTY",K1,B(45.25)),("PHONE",B(45.25),B(48.95)),("g2",B(48.95),B(52.4),(0,.6),(.5,.75,1.),(.5,.74,1.2)),("g1",B(52.4),B(54.3),(3.,1),N2,N1),("VS",B(54.3),B(60.3)),("g1",B(60.3),END,(0,1),N1,N2)]
C=T.card
LA=[(3.9,5.7,C("વાલી સ્કૂલે પહોંચ્યા",[("ફોન આવતાં જ ",0),("તાત્કાલિક",1)])),(9.6,11.55,C("એવું તે શું થયું?",[("આ ",0),("બાળકો સાથે",1)])),(11.75,AL+1,C("પૂરો અહેવાલ",[("જવાબ માટે ",0),("જુઓ",1)]))]
LC=[(.4,B(16.25),C("ગોંડલ",[("જિ. ",0),("રાજકોટ",1)])),(B(16.5),B(19.15),C("નામ મોટું, પણ...",[("વાલીનો ",0),("આક્ષેપ સાંભળો",1)])),(B(49.1),B(52.3),C("સ્કૂલનો પક્ષ?",[("હજી અમને ",0),("મળ્યો નથી",1)])),(B(52.55),B(54.25),C("મળશે તો બતાવીશું",[("સ્કૂલનો ",0),("જવાબ પણ",1)])),(B(60.5),END+1,C("જવાબ કોણ આપશે?",[("બાળકોની ",0),("જવાબદારી કોની",1)]))]
RP=np.array(rep(.9));RT=B(60.35)
def place():
    f,g=F(118),F(38,0);a,b="ગોંડલ","જિ. રાજકોટ";w=int(tl(a,f))+70;h=226;im=shadowed(w,h,30,24);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),24,fill="white");d.rounded_rectangle((30,30,48,30+h),9,fill=RED);d.text((30+w/2+6,30+h*.41),a,font=f,fill=RED,anchor="mm");d.text((30+w/2+6,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
PL_=place()
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/BharatSetu_Logo_MerryChristmas_SantaHat.png").convert("RGBA");L=L.crop(L.getbbox());L.thumbnail((600,480),Image.LANCZOS)
    y=30;e.paste(L,((W-L.width)//2,y),L);y+=L.height+45;d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=105
    f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm");y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=68;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm")
    d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()
def draw(fr,part,t,k):
    G_=t if part=="A" else AL+IN+t;T.blit(fr,T.ov,0,0);T.logo(fr,G_)
    if part=="A": T.blit(fr,PL_,10,10)
    if k in GS: T.blit(fr,GR_[0],GR_[1],GR_[2])
    elif k not in("MAP","fa"): T.watermark(fr,G_)
    T.cards(fr,LA if part=="A" else LC,t)
    if part=="C" and t>=RT: i=ease((t-RT)/.35);T.blit(fr,RP,10-(1-i)*700,10,i)
def raw(s,f,t,mute):
    k,t0,t1=s[:3];u=min(1,max(0,(t-t0)/(t1-t0)))
    if k=="MAP": return ms.frame(t,t0,t1)
    if k in GS: return GS[k](t,mute)
    if k=="fa": return PAR(f,t,mute)
    a,b=s[4],s[5];return T.fit(f,*[a[i]+(b[i]-a[i])*u for i in range(3)])
def play(S,part,sink):
    prev=None;i=0
    for s in S:
        n=int(round(s[2]*FPS))-i;it=frames(f"raw/{s[0]}.mp4",s[3][0],n,s[3][1]) if s[0] in RAW else (None for _ in range(n))
        for j,f in enumerate(it):
            t=i/FPS;fr=raw(s,f,max(t,s[1]),part=="A")
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            keep=fr.copy() if j>=n-1 else None;draw(fr,part,t,s[0]);sink(fr);i+=1
            if keep is not None: last=keep
        prev=last
def still(x):
    part,t=("A",x) if x<AL else ("C",x-AL-IN)
    if part=="C" and t>=END: return EC
    for s in(SA if part=="A" else SC):
        if s[1]<=t<s[2]: break
    f=list(frames(f"raw/{s[0]}.mp4",s[3][0]+(t-s[1])*s[3][1],1))[-1] if s[0] in RAW else None;fr=raw(s,f,t,part=="A");draw(fr,part,t,s[0]);return fr
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
O=AL+IN
def crackle(n):
    r=np.random.default_rng(5);m=int(n*SR);z=np.convolve(r.standard_normal(m),np.ones(60)/60,"same")*.5
    for p in r.integers(0,m-900,int(n*16)): z[p:p+700]+=r.standard_normal(700)*np.exp(-np.arange(700)/90)*r.uniform(.3,1)
    return fade(st2(z*.06),.1,.3)
def ring(n):
    t=np.arange(int(n*SR))/SR;return fade(st2((np.sin(2*np.pi*1050*t)+np.sin(2*np.pi*1320*t))*(np.sin(2*np.pi*11*t)>0)*.05),.02,.1)
def shut():
    r=np.random.default_rng(3);x=np.zeros(int(.2*SR))
    for p in(0,.09): i=int(p*SR);n=int(.05*SR);x[i:i+n]+=r.standard_normal(n)*np.exp(-np.arange(n)/300)*.16
    return st2(x)
def audio():
    S=sfx();M=np.zeros((int(TOT*SR)+SR,2),np.float32)
    def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
    vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)])
    put(vs(0,12.98),0);put(load(R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"),AL);put(vs(V0,C1),O);put(vs(C2,63.6),O+B(C2+1e-6))
    put(fade(load("/mnt/user-data/uploads/5f28814a-1000310881.mp4",*b1,BITE_AF),.05,.1),O+J1);put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
    put(fade(bed(AL,.05),.3,.3),0);put(fade(bed(TOT-O,.045),.4,.6),O);put(S["stamp"],0,.9)
    for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28,.7)
    for a,_,_ in LC: q=J1<=a<K1;put(S["whoosh"],O+a,.45 if q else .9);put(S["ding"],O+a+.28,.35 if q else .7)
    for L,o in((PHA,0),(PA_,0),(COL,O),(NUL,O),(PC_,O),(SML,O),(DUL,O),(PHC,O),(VSL,O)):
        for a,_,k in L: q=o==O and J1<=a<K1;g=.4 if q else 1;put(S["stamp" if k=="pop" else "whoosh"],o+a,g*(.9 if k=="pop" else .7));put(S["ding"],o+a+.2,g*.35)
    for x in(0,.0+1.55): put(ring(1.1),x,.5)
    put(ring(1.1),O+B(45.4),.45)
    for x in(B(20.0),B(31.6),B(33.2)): put(shut(),O+x,.8)
    put(S["whoosh"],O+RT)
    M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix.wav"],input=M.tobytes())
OUT="1_YouTube_Long_Gondal_School_Thandi_16x9.mp4"
if __name__=="__main__":
    if sys.argv[1]=="st":
        x=[float(a) for a in sys.argv[2:]] or [.6,2.8,4.8,8.5,10.8,12.4]+[O+s[1]+(s[2]-s[1])*.92 for s in SC]+[O+END+1]
        r=[cv2.resize(still(a),(640,360),interpolation=cv2.INTER_AREA) for a in x]
        while len(r)%4: r.append(np.zeros_like(r[0]))
        cv2.imwrite("st.jpg",np.vstack([np.hstack(r[i:i+4]) for i in range(0,len(r),4)]));print(TOT,END,J1,K1)
    else:
        audio();e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","6M","-bufsize","10M","-pix_fmt","yuv420p","vid.mp4"],stdin=subprocess.PIPE)
        w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SA,"A",w)
        e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H},tpad=stop_mode=clone:stop_duration=1","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
        play(SC,"C",w)
        for _ in range(int(5.3*FPS)): w(EC)
        e.stdin.close();e.wait();subprocess.run(f"ffmpeg -v error -y -i vid.mp4 -i mix.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart {OUT}",shell=True);print("done",TOT)
