# Jasadhar lion cubs, 23 Dec 2026. Usage: k.py 916|169|yt|ig [still times]
import sys
from gfx import *
MODE=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=MODE!="169";SH=MODE in("yt","ig")
T=Theme(V,"જસાધાર, ગીર સોમનાથ");W,H=T.W,T.H;C=T.card
AL,IN,B0,VE=9.6,4.3,9.98,73.76;END=VE-B0;TOT=AL+IN+END+5.3;b=lambda x:round(x-B0,3)
man=cv2.imread("man_cut.png",cv2.IMREAD_UNCHANGED)
def rd(p,w):
    im=cv2.imread(p);return cv2.resize(im,(w,int(im.shape[0]*w/im.shape[1])),interpolation=cv2.INTER_AREA if im.shape[1]>w else cv2.INTER_LANCZOS4)
m0=cv2.imread("raw/man.jpg");m0=cv2.resize(cv2.bilateralFilter(m0,5,18,3),None,fx=2.6,fy=2.6,interpolation=cv2.INTER_LANCZOS4);m0=cv2.addWeighted(m0,1.35,cv2.GaussianBlur(m0,(0,0),2.5),-.35,0)
SRC={"M":m0,**{f"L{i}":rd(f"raw/L{i}.jpg",2600) for i in range(1,7)}}
def crop(src,cx,cy,z,mute):
    h,w=src.shape[:2];ar=W/H;ch=min(h,w/ar)/z;cw=ch*ar;x=np.clip(cx*w-cw/2,0,w-cw);y=np.clip(cy*h-ch/2,0,h-ch)
    q=cv2.warpAffine(src,np.float32([[W/cw,0,-x*W/cw],[0,H/ch,-y*H/ch]]),(W,H),flags=cv2.INTER_LINEAR if W/cw<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    if mute:q=cv2.addWeighted(q,.68,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.32,-4)
    return q
# views: name -> source, 9:16 (from,to), 16:9 (from,to)
VW={"cub1":("M",(.24,.50,1.75),(.24,.47,2.05),(.25,.44,1.55),(.25,.44,1.85)),"cub2":("M",(.76,.52,1.75),(.76,.49,2.05),(.76,.46,1.55),(.76,.46,1.85)),
"face":("M",(.56,.36,1.45),(.56,.30,1.9),(.55,.22,1.15),(.55,.20,1.5)),"wide":("M",(.52,.5,1.25),(.52,.5,1.02),(.5,.33,1.18),(.5,.30,1.0)),"pan":("M",(.22,.5,1.3),(.78,.5,1.3),(.3,.42,1.3),(.7,.42,1.3)),
"L1":("L1",(.55,.4,1.05),(.55,.38,1.3),(.45,.4,1.05),(.5,.36,1.3)),"L2":("L2",(.66,.5,1.0),(.70,.46,1.2),(.6,.42,1.0),(.66,.42,1.2)),"L3":("L3",(.47,.6,1.05),(.49,.62,1.35),(.45,.6,1.05),(.48,.62,1.35)),
"L4":("L4",(.53,.55,1.0),(.53,.5,1.5),(.52,.5,1.1),(.53,.48,1.6)),"L5":("L5",(.62,.5,1.0),(.70,.42,1.2),(.5,.33,1.0),(.6,.30,1.2)),"L6":("L6",(.5,.45,1.0),(.5,.42,1.3),(.5,.33,1.0),(.5,.36,1.2))}
def view(n,p,mute):
    s,a,c,d,e=VW[n];a,c=(a,c) if V else (d,e);p=1-(1-p)**1.6;return crop(SRC[s],*[x+(y-x)*p for x,y in zip(a,c)],mute)
# ---------- graphic stages
g=np.linspace(0,1,H)[:,None,None];xx=np.abs(np.linspace(-1,1,W))[None,:,None]
WB=np.clip(np.array((252,251,250))-14*g-10*xx**2,0,255).astype(np.uint8)*np.ones((H,W,3),np.uint8)
WB=Image.fromarray(WB[...,::-1]);_x=ImageDraw.Draw(WB)
for k in range(-H,W,90): _x.line((k,H,k+H,0),fill=(240,239,241),width=3)
WB=np.array(WB)[...,::-1].copy()
A=np.array
def scl(a,k): return cv2.resize(a,(max(2,int(a.shape[1]*k)),max(2,int(a.shape[0]*k))),interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_LINEAR)
def pop(fr,a,cx,cy,u,kind="pop"):
    """sprite centred at cx,cy; u = seconds since it appears"""
    if u<0:return
    if kind=="pop": k=1 if u>.4 else max(.05,1+.0-(1-ease(u/.4))*.6+.09*np.sin(min(1,u/.4)*np.pi));o=min(1,u/.12)
    elif kind=="stamp": k=1 if u>.16 else 2.1-1.1*(u/.16);o=min(1,u/.1)
    else: k=1;o=min(1,u/.15);cx+=(1-ease(u/.4))*(W*.5 if kind=="right" else -W*.5)
    s=a if k==1 else scl(a,k);T.blit(fr,s,cx-s.shape[1]/2,cy-s.shape[0]/2,o)
def cut(w):
    c=scl(man,w/man.shape[1]);p=60;o=np.zeros((c.shape[0]+2*p,c.shape[1]+2*p,4),np.uint8);sh=np.zeros(o.shape[:2],np.uint8);sh[p+12:p+12+c.shape[0],p:p+c.shape[1]]=c[...,3];sh=cv2.GaussianBlur(sh,(0,0),16)
    al=c[...,3:]/255.;o[...,3]=(sh*.45).astype(np.uint8);q=o[p:p+c.shape[0],p:p+c.shape[1]];q[...,3]=np.maximum(q[...,3],c[...,3]);q[...,:3]=(c[...,2::-1]*al+110*(1-al)).astype(np.uint8);return o
CUT=cut(930 if V else 700)
def box(w,h,fill="white",r=26,edge=None):
    im=shadowed(w,h,36,r,120,14);d=ImageDraw.Draw(im);d.rounded_rectangle((36,36,36+w,36+h),r,fill=fill,outline=edge,width=5 if edge else 0);return im,d
def fitf(s,z,mw,b_=1):
    while tl(s,F(z,b_))>mw:z-=2
    return F(z,b_)
def chip(s,z=30,fill=(25,25,32,215)):
    f=F(z,0);w=int(tl(s,f))+36;h=int(z*1.75);im=Image.new("RGBA",(w,h));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,h-1),10,fill=fill);d.text((w/2,h/2+2),s,font=f,fill="white",anchor="mm");return A(im)
z_=36 if V else 30;FF=chip("ફાઇલ ફોટો",z_);SY=chip("પ્રતીકાત્મક ગ્રાફિક",z_);SO=chip("સ્ત્રોત: મીડિયા અહેવાલ",z_)
# speech bubble
def bubble():
    w,h=(900,300) if V else (840,300);im,d=box(w,h);d=ImageDraw.Draw(im);d.text((36+w/2,36+90),"“હું તો ભેંસો",font=fitf("“હું તો ભેંસો",96,w-90),fill=DK,anchor="mm");d.text((36+w/2,36+212),"ચરાવતો હતો!”",font=fitf("ચરાવતો હતો!”",96,w-90),fill=RED,anchor="mm");return A(im)
BUB=bubble();BUF=[A(emoji("🐃",s)) for s in((210,250,210) if V else (170,210,170))]
def g_buf(fr,u):
    X=W/2 if V else W*.605;y=600 if V else 300
    if not V: pop(fr,CUT,440,H*.62,u+.3,"left")
    if V: pop(fr,CUT,W/2,1790,u+.3)
    pop(fr,BUB,X,y,u-.1)
    for i,e in enumerate(BUF): pop(fr,e,X+(i-1)*(300 if V else 250)-30*u,(890 if V else 620)+7*np.sin(u*5+i*2),u-.9-.25*i,"right")
# clapper board
def clap():
    w,h=(860,520) if V else (820,440);im,d=box(w,h,(34,34,40));top=105
    x0=36;y0=36
    for t,s,z,c in(("ફિલ્મ","“અંબા”",130,"white"),):
        d.text((x0+w/2,y0+h*.40),t,font=F(54,0),fill=(200,200,206),anchor="mm");d.text((x0+w/2,y0+h*.66),s,font=F(z),fill=c,anchor="mm")
    bar=Image.new("RGBA",(w,96));e=ImageDraw.Draw(bar);e.rounded_rectangle((0,0,w-1,95),14,fill=(34,34,40))
    for k in range(-1,10): e.polygon([(k*110+10,95),(k*110+65,95),(k*110+110,0),(k*110+55,0)],fill="white")
    return A(im),bar,w,h
CL,BAR,cw_,ch_=clap()
RTK=A(C("રિટેક?",[("ફિલ્મમાં ",0),("થાય!",1)]))
def g_clap(fr,u,snap=(1.45,)):
    cx,cy=W/2,(860 if V else 430);pop(fr,CL,cx,cy,u)
    a=24*ease((u-.2)/.4)
    for s in snap:
        if u>s-.12: a=24*max(0,1-(u-s+.12)/.12)
        if u>s+.35: a=24*ease((u-s-.35)/.4)
    c=Image.new("RGBA",(cw_*2,900));c.alpha_composite(BAR,(cw_,450-96));c=c.rotate(a,Image.BILINEAR,center=(cw_+10,450));
    T.blit(fr,A(c),cx-cw_/2-cw_,cy-ch_/2-450+6,min(1,u/.2))
# phone with the viral photo
def phone():
    k=.92 if V else .82;w,h=int(560*k),int(880*k);im=shadowed(w,h,36,60,150,16);d=ImageDraw.Draw(im);d.rounded_rectangle((36,36,36+w,36+h),54,fill=(22,22,28))
    p=Image.fromarray(m0[...,::-1]);pw,ph=w-40,h-150;s=max(pw/p.width,ph/p.height);p=p.resize((int(p.width*s)+1,int(p.height*s)+1));x=(p.width-pw)//2;p=p.crop((x,0,x+pw,ph));im.paste(p,(56,96));d=ImageDraw.Draw(im)
    cx,cy=36+w/2,96+ph*.62;r=52*k;d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(255,255,255,235));d.polygon([(cx-r*.3,cy-r*.5),(cx-r*.3,cy+r*.5),(cx+r*.55,cy)],fill=RED);return A(im)
PH=phone();NT=[A(emoji(e,110 if V else 92)) for e in("❤️","💬","🔁","👁️","❤️")]
def g_phone(fr,u):
    cx,cy=W/2,(845 if V else 400);pop(fr,PH,cx+4*np.sin(u*40)*max(0,1-abs(u-.7)*4),cy,u)
    for i,e in enumerate(NT):
        q=(u-.35-.3*i)
        if q>0: x=cx+(1 if i%2 else -1)*(390 if V else 420);y=cy+260-(q*170)%560;T.blit(fr,e,x-50+25*np.sin(q*3),y,min(1,q/.2,max(0,1.-abs((q*170)%560-280)/300)+.25))
# who is he: chairman
def chair(k):
    w,h=(960,440) if V else (1010,430);im,d=box(w,h);d.rounded_rectangle((36,36,36+w,36+110),26,fill=RED);d.rectangle((36,110,36+w,146),fill=RED);x=36+w/2
    d.text((x,94),"દાનાભાઈ દેવાભાઈ ભરવાડ",font=fitf("દાનાભાઈ દેવાભાઈ ભરવાડ",64,w-60),fill="white",anchor="mm")
    if k>0: d.text((x,204),"ગીર ગઢડા તાલુકા પંચાયત",font=F(56,0),fill=DK,anchor="mm")
    if k>1: d.text((x,282),"સામાજિક ન્યાય સમિતિ",font=F(56,0),fill=GR,anchor="mm")
    if k>2: d.text((x,400),"ચેરમેન!",font=F(118),fill=RED,anchor="mm")
    return A(im)
CH=[chair(k) for k in range(4)]
def g_chair(fr,u):
    pop(fr,CUT,W/2-10 if V else 400,985 if V else 640,u,"left");t=[0,1.45,3.1,4.7];k=max([i for i,x in enumerate(t) if u>=x]+[0]);a=CH[k];X,Y=(W/2,1450) if V else (1240,540)
    if k==3 and u-t[3]<.2: a=scl(a,1.07-.07*(u-t[3])/.2)
    pop(fr,a,X,Y,u-.15 if k==0 else 1,"right")
    if k==0 and u<.15:return
# notice
def notice():
    w,h=(720,760) if V else (640,640);im,d=box(w,h,(253,250,240),14);x=36+w/2;d.rectangle((36,60,36+w,64),fill=RED);d.text((x,150),"તેડું!",font=F(110),fill=DK,anchor="mm")
    for i,y in enumerate(range(240,h-160,46)): d.rounded_rectangle((90,y,36+w-54-(i%3)*70,y+13),6,fill=(214,210,200))
    d.text((x,h-92),"જસાધાર કચેરીએ",font=F(54,0),fill=GR,anchor="mm");d.text((x,h-22),"હાજર થાઓ!",font=F(72),fill=RED,anchor="mm")
    return A(im.rotate(-3,Image.BICUBIC,expand=True))
NO=scl(notice(),1.22 if V else 1.12)
def stamp(s,z):
    f=F(z);w=int(tl(s,f))+90;h=int(z*1.65);im=Image.new("RGBA",(w+20,h+20));d=ImageDraw.Draw(im);d.rounded_rectangle((8,8,w+10,h+10),20,fill=(255,255,255,215),outline=RED,width=12);d.text((w/2+10,h/2+13),s,font=f,fill=RED,anchor="mm");return A(im.rotate(11,Image.BICUBIC,expand=True))
STP=stamp("નોટિસ!",130 if V else 110)
def g_notice(fr,u): X,Y=(W/2,1000) if V else (W/2,540);pop(fr,NO,X,Y,u);pop(fr,STP,X+(20 if V else 30),Y-30,u-.78,"stamp")
# teams
def team(n):
    s=280 if V else 340;im,d=box(s,360 if V else 380,"white" ,28);c=RED;x=36+s/2;d.rounded_rectangle((36,36,36+s,54),9,fill=c)
    for dx,k in((-70,.8),(70,.8),(0,1.05)):
        r=36*k;y=150 if dx else 140;col=(62,92,58) if dx else (38,72,40);d.pieslice((x+dx-r*1.75,y+r*.9,x+dx+r*1.75,y+r*4.2),180,360,fill=col);d.ellipse((x+dx-r,y-r,x+dx+r,y+r),fill=(205,160,120));d.pieslice((x+dx-r*1.1,y-r*1.35,x+dx+r*1.1,y+r*.7),180,360,fill=col);d.rounded_rectangle((x+dx-r*1.35,y-r*.42,x+dx+r*1.35,y-r*.14),4,fill=col)
    d.rectangle((40,228,36+s-4,300),fill="white");d.text((x,330),f"ટીમ {n}",font=F(76),fill=c,anchor="mm");return A(im)
TM=[team(i) for i in(1,2,3)]
def g_team(fr,u):
    for i,a in enumerate(TM): pop(fr,a,W/2+(i-1)*(325 if V else 420),850 if V else 420,u-.05-.32*i)
# love or harassment
def side(e,s,c):
    w,h=(470,520) if V else (600,430);im,d=box(w,h,c);m=emoji(e,210 if V else 200);im.alpha_composite(m,(int(36+w/2-m.width/2),90));d.text((36+w/2,36+h-95),s,font=fitf(s,100,w-60),fill="white",anchor="mm");return A(im)
S1,S2=side("🦁","સિંહપ્રેમ?",(30,110,62)),side("⚠️","પજવણી?",RED);
def g_ask(fr,u): y=980 if V else 560;d=258 if V else 340;pop(fr,S1,W/2-d,y,u,"left");pop(fr,S2,W/2+d,y,u-1.15,"right")
STG={"buf":(g_buf,SY),"clap":(g_clap,SY),"phone":(g_phone,SY),"chair":(g_chair,SO),"notice":(g_notice,SY),"team":(g_team,SY),"ask":(g_ask,None)}
import gfx;gfx.MapScene.PIN=(607,912);ms=MapScene(T)
SA=[("cub1",0,1.45),("cub2",1.45,3.08),("L2",3.08,4.3),("L4",4.3,5.38),("wide",5.38,7.03),("face",7.03,AL)]
SC=[(n,b(x),b(y)) for n,x,y in[("MAP",B0,13.72),("face",13.72,16.05),("pan",16.05,18.25),("buf",18.25,21.13),("cub1",21.13,22.4),("cub2",22.4,23.58),("L5",23.58,25.95),("L2",25.95,28.18),("clap",28.18,32.98),("L3",32.98,34.28),
("L1",34.28,36.3),("cub2",36.3,37.88),("L5",37.88,40.2),("L6",40.2,41.8),("L4",41.8,43.47),("phone",43.47,45.68),("face",45.68,47.9),("chair",47.9,53.45),("notice",53.45,57.7),("team",57.7,59.45),("wide",59.45,61.1),("cub1",61.1,62.8),
("L6",62.8,64.9),("L3",64.9,67.2),("face",67.2,68.43),("ask",68.43,70.95),("wide",70.95,VE)]]
LA=[(0,3.06,C("ખોળામાં સિંહબાળ!",[("એક નહીં, ",0),("બે બે!",1)])),(3.1,7.0,C("પરમિટ? શાની!",[("અહીં તો ",0),("સીધા ખોળામાં!",1)])),(7.05,AL+1,C("આ ભાઈ કોણ?",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
LC=[(b(x),b(y),im) for x,y,im in[(10.9,13.68,C("જસાધાર રેન્જ",[("ઘોડાવડી નેસ, ",1),("ગીર સોમનાથ",0)])),(13.85,18.2,C("દાનાભાઈ ભરવાડ",[("ખોળામાં ",0),("બે સિંહબાળ",1)])),(21.2,23.55,C("“જાતે આવ્યાં!”",[("અવાજ સાંભળીને? ",1),("દાનાભાઈનો દાવો",0)])),
(24.0,28.12,C("3 વર્ષથી વાડીમાં?",[("સિંહણ વિશે ",0),("દાનાભાઈનો દાવો",1)])),(28.75,30.4,C("સાબિતી?",[("ફિલ્મનો ",0),("હવાલો!",1)])),(31.9,32.95,RTK),(33.02,34.25,C("જંગલમાં નહીં!",[("અહીં ",0),("રિટેક નથી",1)])),
(34.5,37.85,C("ઈજા થાય તો?",[("વન્યજીવ પ્રેમીઓની ",0),("ચિંતા",1)])),(37.95,40.15,C("મા ક્યાં છે?",[("વિખૂટાં પડવાનો ",0),("ખતરો",1)])),(40.35,43.42,C("વન વિભાગ ક્યાં?",[("જંગલની ખબર ",0),("જંગલમાંથી નહીં?",1)])),(43.6,45.62,C("વાયરલ થાય, પછી?",[("ખબર ",0),("મોબાઈલથી!",1)])),
(45.8,47.85,C("આ ભાઈ છે કોણ?",[("હવે ",0),("સાંભળો!",1)])),(57.8,59.42,C("3 ટીમ મેદાનમાં",[("વન વિભાગની ",0),("તપાસ",1)])),(59.55,62.75,C("બચ્ચાં ક્યાં છે?",[("એક અહેવાલ મુજબ ",0),("શોધ ચાલુ",1)])),
(62.95,67.15,C("તો ગુનો નોંધાશે!",[("દોષિત ઠરે તો: ",0),("RFO કે.સી. ચૌહાણ",1)])),(67.3,68.4,C("તમે શું કહો છો?",[("તમારો ",0),("મત શું?",1)])),(71.0,VE+1,C("કોમેન્ટમાં લખજો",[("પ્રેમ કે ",0),("પજવણી?",1)]))]]
def reporter():
    a,n="અહેવાલ","રસીદ સુમરા";fa,fb=F(40 if V else 34,0),F(62 if V else 54);w=int(max(tl(n,fb),tl(a,fa)))+75;hh=165 if V else 142;p=24
    im=shadowed(w,hh,p,16,140,10);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+hh),16,fill="white");d.rounded_rectangle((p,p,p+16,p+hh),8,fill=RED);d.text((p+42,p+hh*.27),a,font=fa,fill=RED,anchor="lm");d.text((p+42,p+hh*.66),n,font=fb,fill=DK,anchor="lm");return A(im)
RP=reporter();RT=(7.05 if SH else 1e9,b(67.2))
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((760,580) if V else (560,425),Image.LANCZOS)
    y=360 if V else 50;e.paste(L,((W-L.width)//2,y),L);y+=L.height+(90 if V else 45);d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(56 if V else 52,0),fill=GR,anchor="mm");y+=130 if V else 105
    f=F(64 if V else 58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=170 if V else 125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(46 if V else 42,0),fill=GR,anchor="mm");y+=80 if V else 68;d.text((W/2,y),"9326358974",font=F(76 if V else 64,0),fill=RED,anchor="mm")
    d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return A(e)[...,::-1].copy()
EL=2.7;qE=8.3
def shape(w,h_,fn):
    k=3;im=Image.new("RGBA",(w*k,h_*k));fn(ImageDraw.Draw(im),k);return A(im.resize((w,h_),Image.LANCZOS))
if SH:
    def mk():
        im=Image.new("RGBA",(W,H));d=ImageDraw.Draw(im);d.text((W/2,530),"પૂરો વીડિયો જુઓ",font=F(128),fill=RED,anchor="mm",stroke_width=12,stroke_fill="white")
        w,h_=960,540;x,y=60,640;im.alpha_composite(shadowed(w+16,h_+16,40,24,170,18),(x-48,y-48));d=ImageDraw.Draw(im);d.rounded_rectangle((x-8,y-8,x+w+8,y+h_+8),24,fill="white")
        t=Image.open("thumb_16x9.jpg").convert("RGB").resize((w,h_),Image.LANCZOS);m=Image.new("L",(w,h_));ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h_-1),18,fill=255);im.paste(t,(x,y),m);return A(im)
    EN=mk();f_=F(62,0);t_="નીચે આપેલી લિંક પર ક્લિક કરો" if MODE=="yt" else "YouTube પર, લિંક બાયોમાં છે";w_=int(tl(t_,f_))+100;im=shadowed(w_,124,30,62,130,12);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w_,154),62,fill=RED);d.text((30+w_/2,94),t_,font=f_,fill="white",anchor="mm");PL=A(im)
    pb=lambda r:shape(2*r+8,2*r+8,lambda d,k:(d.ellipse((0,0,(2*r+8)*k-1,(2*r+8)*k-1),fill="white"),d.ellipse((6*k,6*k,(2*r+2)*k,(2*r+2)*k),fill=RED),d.polygon([((r+4-r*.28)*k,(r+4-r*.48)*k),((r+4-r*.28)*k,(r+4+r*.48)*k),((r+4+r*.52)*k,(r+4)*k)],fill="white")))
    PB=[pb(r) for r in range(60,73)];AR=shape(150,80,lambda d,k:(d.line([(14*k,14*k),(75*k,62*k),(136*k,14*k)],fill="white",width=30*k,joint="curve"),d.line([(18*k,16*k),(75*k,60*k),(132*k,16*k)],fill=RED,width=17*k,joint="curve")))
    k_=cv2.resize(view("wide",1,0),(135,240),interpolation=cv2.INTER_AREA);BG=cv2.addWeighted(cv2.resize(cv2.GaussianBlur(k_,(0,0),5),(W,H),interpolation=cv2.INTER_CUBIC),.3,np.full((H,W,3),255,np.uint8),.7,0)
def endf(t):
    fr=BG.copy();T.blit(fr,T.ov,0,0);i=ease(t/.3);T.blit(fr,EN,0,(1-i)*160,i);r=PB[int(round(6+6*np.sin(t*2*np.pi*1.1)))];T.blit(fr,r,540-r.shape[1]//2,1040-r.shape[0]//2,ease((t-.25)/.25))
    j=ease((t-.3)/.3);T.blit(fr,PL,(W-PL.shape[1])//2,1235+(1-j)*60,j)
    if t>.6:
        for n in(0,1): T.blit(fr,AR,(W-150)//2,1400+n*58+14*np.sin(t*2*np.pi*1.4),ease((t-.6)/.2)*(.55+.45*np.sin(t*2*np.pi*1.4-n*1.1)))
    return fr
def frame(part,S,t):
    i=max(k for k,s in enumerate(S) if t>=s[1]-1e-6);n,t0,t1=S[i];mute=part=="A";u=t-t0
    def base(n,u,d,t0,t1):
        if n=="MAP": return ms.frame(t0+u,t0,t1)
        if n in STG: fr=WB.copy();STG[n][0](fr,u);return fr
        return view(n,min(1,u/d),mute)
    fr=base(n,u,t1-t0,t0,t1)
    if i and u<.13 and n not in STG:
        p=S[i-1]
        if p[0] not in STG and p[0]!="MAP": fr=cv2.addWeighted(fr,u/.13*.75+.25,base(p[0],p[2]-p[1],p[2]-p[1],p[1],p[2]),.75-.75*u/.13,0)
    T.blit(fr,T.ov,0,0);G=t if mute else AL+IN+t
    if n!="MAP" and n not in STG: T.watermark(fr,G)
    rt=RT[part=="C"];cp=FF if n[0]=="L" else STG[n][1] if n in STG else None
    if cp is not None: T.blit(fr,cp,40,(225 if V else 40)+((200 if V else 165) if t>=rt else 0))
    T.cards(fr,LA if mute else LC,t)
    if t>=rt: j=ease((t-rt)/.4);T.blit(fr,RP,16-(1-j)*560,200 if V else 24,j)
    return fr
EC=endcard()
if STILL:
    o=[]
    for x in STILL:
        if SH and x>=qE:o.append(endf(x-qE));continue
        if x<AL:o.append(frame("A",SA,x));continue
        t=x-AL-IN;o.append(frame("C",SC,t) if t<END else EC)
    r=[cv2.resize(x,(W//3,H//3),interpolation=cv2.INTER_AREA) for x in o];n=7 if V else 4
    while len(r)%n:r.append(np.zeros_like(r[0]))
    cv2.imwrite(f"st{MODE}.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));sys.exit()
if SH:TOT=qE+EL
M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx();t_=np.arange(int(1.1*SR))/SR;S["boom"]=st2(np.sin(2*np.pi*(48*t_+14*np.exp(-t_*9)))*np.exp(-t_*4)*.42)
c_=np.arange(int(.12*SR))/SR;S["clap"]=st2(np.random.default_rng(3).standard_normal(len(c_))*np.exp(-c_*55)*.35)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,c:fade(vo[int(a*SR):int(c*SR)]);O=AL+IN
def hookfx():
    put(S["boom"],0,1);put(S["whoosh"],1.4,.8)
    for a,_,_ in LA[1:]:put(S["whoosh"],a);put(S["boom"],a+.15,.8)
if SH:
    put(vs(0,8.35),0);put(vs(8.5,9.6),qE+.25);put(fade(bed(TOT,.05),.1,.3),0);hookfx();put(S["whoosh"],qE);put(S["stamp"],qE+.25,.7);put(S["ding"],qE+1.5,.9)
else:
    put(vs(0,9.58),0);put(load(R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4"),AL);put(vs(B0,VE),O);put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
    put(fade(bed(AL,.05),.3,.3),0);put(fade(bed(TOT-O,.05),.4,.6),O);hookfx();B=lambda n,x,g=.8:put(S[n],O+b(x),g)
    for i,(a,_,_) in enumerate(LC):put(S["whoosh"],O+a,.8);put(S["boom" if i in(6,11,14) else "stamp" if i in(4,9) else "ding"],O+a+.28,.8)
    for x in(18.35,19.15,19.4,19.65,28.2,57.75,68.43,69.58):B("whoosh",x,.7)
    B("clap",28.18+1.45,1);B("stamp",28.18+1.45,1);
    for x in(43.85,44.15,44.45,44.75,57.78,58.1,58.42):B("ding",x,.4)
    B("whoosh",48.0);B("ding",49.35,.5);B("ding",51.,.5);B("boom",52.6,1.3);B("ding",52.62,.7);B("whoosh",53.45);B("stamp",54.36,1.5);B("boom",54.33,1);B("whoosh",67.2,.5)
M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix{MODE}.wav"],input=M.tobytes())
out="BharatSetu_Jasadhar_Sinhbal_"+{"916":"9x16","169":"16x9","yt":"10sec_YouTube","ig":"10sec_Instagram"}[MODE]+".mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","4M","-bufsize","8M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(fr.tobytes())
if SH:
    for i in range(int(round(qE*30))):w(frame("A",SA,i/30))
    for i in range(int(EL*30)):w(endf(i/30))
else:
    for i in range(int(AL*30)):w(frame("A",SA,i/30))
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4","-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE).stdout)
    for i in range(int(round(END*30))):w(frame("C",SC,i/30))
    for _ in range(int(5.3*30)):w(EC)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
