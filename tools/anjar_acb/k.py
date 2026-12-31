# Anjar ACB trap story: 16:9 long video. python3 k.py [preview seconds...]
import sys,os,math,subprocess
from PIL import Image,ImageDraw,ImageFilter
import numpy as np,cv2
import jb
LOGO=jb.R+"assets/brand/newyear_2027/logo_toli_both.webm"
def lg(w):
    q=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-c:v","libvpx-vp9","-i",LOGO,"-t","24","-vf","fps=30,scale=490:296:flags=lanczos","-f","rawvideo","-pix_fmt","rgba","-"],capture_output=True).stdout,np.uint8)
    return q.reshape(-1,296,490,4)
jb.santa=lg
from gfx import *
STILL=[float(x) for x in sys.argv[1:]];T=Theme(False,"અંજાર, કચ્છ");W,H=T.W,T.H;T.SX,T.SY=1422,8
NAME="Anjar_ACB"
AL,IN,V0,VE=5.9,4.3,6.0,100.5
B=lambda v:v-V0
END=VE-V0;TOT=AL+END+IN+5.3
def _wm(fr,G):
    w=T.wm.shape[1];P=[(50,330),(W-w-50,420),(50,520),(W-w-50,620)];k=G%5;x,y=P[int(G//5)%4];T.blit(fr,T.wm,x,y,.8*min(1,k/.4,(5-k)/.4))
T.watermark=_wm
C_=T.card;WB=np.dstack([np.repeat(np.linspace(255,226,H)[:,None],W,1).astype(np.uint8)]*3)
PH={k:cv2.imread(f"{k}.jpg") for k in("st1","st2","st3","acc")}
def tag(t):
    f=F(32,0);w=int(tl(t,f))+40;im=Image.new("RGBA",(w,54));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,53),9,fill=(25,25,30,215));d.text((w/2,29),t,font=f,fill="white",anchor="mm");return np.array(im)
def txt(d,x,y,s,z,c=DK,b=1,an="mm",mw=None):
    f=F(z,b)
    while mw and d.textlength(s,f)>mw: f=F(f.size-2,b)
    d.text((x,y),s,font=f,fill=c,anchor=an)
def layer(fn): im=Image.new("RGBA",(W,H));fn(im,ImageDraw.Draw(im));return np.array(im)
def pop(fr,a,cx,cy,u):
    if u<=0:return
    z=ease(u/.3)*(1+.12*math.sin(min(1,u/.3)*math.pi));q=cv2.resize(a,None,fx=max(.05,z),fy=max(.05,z),interpolation=cv2.INTER_AREA) if u<.32 else a;T.blit(fr,q,cx-q.shape[1]/2,cy-q.shape[0]/2,min(1,u/.15))
def box(w,h,fn,hot=0):
    im,d,p=base(w,h)
    if hot: d.rounded_rectangle((p,p,p+w,p+h),22,fill=RED)
    fn(im,d,p);return np.array(im)
def pan(e,a_,b_,hot=0,w=560): return box(w,560,lambda im,d,p:(im.alpha_composite(emoji(e,210),(int(p+w/2-105),p+40)),txt(d,p+w/2,p+355,a_,82,"white" if hot else DK,mw=w-50),txt(d,p+w/2,p+470,b_,58,"white" if hot else GR,0,mw=w-50)),hot)
hd=lambda s,c=DK:layer(lambda im,d:txt(d,715,120,s,100,c,mw=1320))
def multi(head,ps,note=None):
    n=len(ps);xs={1:(960,),2:(540,1380),3:(330,960,1590)}[n]
    def f(t,x,y):
        fr=WB.copy();T.blit(fr,head,0,0,min(1,(t-x)/.25))
        for (a,tt),cx in zip(ps,xs): pop(fr,a,cx,590,t-tt)
        if note is not None: T.blit(fr,note,(W-note.shape[1])//2,930,ease((t-x-.3)/.3))
        return fr
    return f
MapScene.PIN=(596,585);MS=MapScene(T)
KL=box(560,170,lambda im,d,p:(txt(d,p+280,p+62,"રાજકોટ",96,RED),txt(d,p+280,p+136,"લક્ષ્મીનગર અંડરબ્રિજ",40,GR,0)))
def MAP(t,a,b): fr=MS.frame(t,a-.3,b);pop(fr,KL,W/2+420,H*.46-60,t-a-.6);return fr


hd=lambda s,c=DK:layer(lambda im,d:txt(d,715,130,s,92,c,mw=1320))
def multi(head,ps,note=None,y=590):
    n=len(ps);xs={1:(960,),2:(540,1380),3:(330,960,1590)}[n]
    def f(t,x,y_):
        fr=WB.copy();T.blit(fr,head,0,0,min(1,(t-x)/.25))
        for (a,tt),cx in zip(ps,xs): pop(fr,a,cx,y,t-tt)
        if note is not None: T.blit(fr,note,(W-note.shape[1])//2,930,ease((t-x-.3)/.3))
        return fr
    return f
def pan(e,a_,b_,hot=0,w=560,z=82): return box(w,560,lambda im,d,p:(im.alpha_composite(emoji(e,210),(int(p+w/2-105),p+40)),txt(d,p+w/2,p+355,a_,z,"white" if hot else DK,mw=w-50),txt(d,p+w/2,p+470,b_,54,"white" if hot else GR,0,mw=w-50)),hot)
def bar(s,w=1300,h=150,z=76,hot=0): return box(w,h,lambda im,d,p:txt(d,p+w/2,p+h/2+4,s,z,"white" if hot else DK,mw=w-60),hot)
MapScene.PIN=(434,411);MS=MapScene(T)
def klbox(a,b_): return box(620,170,lambda im,d,p:(txt(d,p+310,p+62,a,88,RED,mw=570),txt(d,p+310,p+136,b_,40,GR,0,mw=570)))
KL=klbox("અંજાર","કચ્છ જિલ્લો");KL2=klbox("કળશ સર્કલ","અંજાર બાયપાસ પાસે")
def MAP(t,a,b): fr=MS.frame(t,a-.3,b);pop(fr,KL,W/2+430,H*.46-60,t-a-.6);return fr
def MAP2(t,a,b):
    fr=MS.frame(t,a-1.6,b);pop(fr,KL2,W/2+430,H*.46-60,t-a-.3);pop(fr,D30,W/2-520,H*.46-60,t-B(45.4));return fr
D30=klbox("30 ડિસેમ્બર","એ.સી.બી.નું છટકું")
# hook price teaser
def QZ(t,a,b):
    fr=WB.copy();pop(fr,Z1,830,330,t-a);pop(fr,Z2,960,700,t-a-.45);return fr
Z1=bar("અંજારમાં માર ન ખાવાનો",1060,190,84);Z2=box(1100,330,lambda im,d,p:txt(d,p+550,p+175,"ભાવ: ₹ ??",170,"white",mw=1040),1)
# package
PK=bar("હેરાનગતિથી બચવાનું ‘પેકેજ’",1400,180,92);PR=box(1200,330,lambda im,d,p:(txt(d,p+600,p+80,"ભાવ",64,"white"),txt(d,p+600,p+215,"₹25,00,000",180,"white")),1)
QM=box(1200,330,lambda im,d,p:(txt(d,p+600,p+80,"ભાવ",64,GR),txt(d,p+600,p+215,"₹ ??,??,???",170,RED)))
def PACK(t,a,b):
    fr=WB.copy();T.blit(fr,hd_p,0,0);pop(fr,PK,960,390,t-a-.2);pop(fr,QM if t<B(13.4) else PR,960,720,t-(B(12.4) if t<B(13.4) else B(13.4)));return fr
hd_p=layer(lambda im,d:txt(d,715,130,"એ.સી.બી. કહે છે...",92,RED,mw=1320))
CASE=multi(hd("12 ડિસેમ્બર: અંજાર પોલીસ સ્ટેશન"),[(pan("📦","40 ટન","કોપર પ્લેટ",0,520),B(19.0)),(pan("📄","છેતરપિંડી","નો ગુનો નોંધાયો",0,520),B(20.8)),(pan("👤","એક વ્યક્તિ","આરોપી તરીકે",1,520),B(22.7))])
# accused
def person(n,name,who):
    p=Image.open(n+"_c.png").convert("RGBA")
    k=470/p.height;p=p.resize((int(p.width*k),470),Image.LANCZOS)
    def f(im,d,pd):
        d.rounded_rectangle((pd+30,pd+24,pd+670,pd+500),18,fill=(232,234,238));im.alpha_composite(p,(int(pd+350-p.width/2),pd+30))
        d.rectangle((pd+30,pd+500,pd+670,pd+506),fill=RED);txt(d,pd+350,pd+562,name,56,RED,mw=640);txt(d,pd+350,pd+634,who,40,DK,0,mw=640)
    return box(700,670,f)
P1=person("mamad","મામદ સલેમામદ કુંભાર","ઉંમર 39, અંજાર • આરોપી");P2=person("zahir","ઝાહિર અબ્બાસ બાયડ","ઉંમર 47, ભુજ • આરોપી")
DEM=bar("“માર ન ખાવો હોય, તો PSIને ₹25 લાખ”",1500,150,72,1)
NT_A=tag("એ.સી.બી.ના કહેવા મુજબ • આરોપ કોર્ટમાં સાબિત થવાનો બાકી")
def ACC(t,a,b):
    fr=WB.copy();up=ease((t-B(31.4))/.4);y=520-70*up
    pop(fr,P1,520,y,t-(B(27.3)));pop(fr,P2,1400,y,t-B(29.0))
    if t<B(27.3): pop(fr,WHO,960,520,t-a)
    pop(fr,DEM,960,912,t-B(33.0))
    pass
    T.blit(fr,NT_A,(W-NT_A.shape[1])//2,40 if t>=B(27.3) else 940);return fr
WHO=bar("કોણે માંગ્યા પૈસા?",1100,220,110)
# bill
def bill():
    def f(im,d,p):
        txt(d,p+450,p+75,"માર ન ખાવાનું બિલ",76,RED);d.line((p+40,p+140,p+860,p+140),fill=(150,150,155),width=4)
        for i,(l,r) in enumerate((("હેરાનગતિ નહીં","પેકેજમાં"),("માર નહીં","પેકેજમાં"),("હક","વેચાણ માટે?"))):
            txt(d,p+70,p+205+i*85,l,50,DK,0,"lm");txt(d,p+830,p+205+i*85,r,50,DK,0,"rm")
        d.line((p+40,p+450,p+860,p+450),fill=(150,150,155),width=4);txt(d,p+70,p+525,"કુલ",70,DK,1,"lm");txt(d,p+830,p+525,"₹25,00,000",90,RED,1,"rm")
    return box(900,600,f)
BL=bill();STP=np.array(emoji("🧾",230))
def BILL(t,a,b):
    fr=WB.copy();pop(fr,BL,960,500,t-a);pop(fr,STP,300,450,t-a-.5);pop(fr,np.array(emoji("😮",230)),1620,450,t-B(38.6));T.blit(fr,NT_B,(W-NT_B.shape[1])//2,930);return fr
NT_B=tag("સમજૂતી માટેનો કટાક્ષ ગ્રાફિક, આ કોઈ અસલી બિલ નથી")
GO=multi(hd("પણ ફરિયાદીએ શું કર્યું?"),[(pan("🙅","પૈસા","આપવા નહોતા",0,720),B(41.6)),(pan("🏛️","એ.સી.બી.","પાસે પહોંચ્યા",1,720),B(43.5))])
TRAP=multi(hd("છટકામાં શું થયું?",RED),[(pan("🚙","સ્કોર્પિયો","ફરિયાદીની",0,520),B(49.9)),(pan("💰","₹25 લાખ","લીધા, એ.સી.બી. મુજબ",0,520),B(51.1)),(pan("🚔","બંને","રંગે હાથ ઝડપાયા",1,520),B(52.8))])
def TRAP2(t,a,b):
    fr=TRAP(t,a,b);pop(fr,ST1,960,955,t-B(54.8));return fr
ST1=bar("પૂરી રકમ કબજે",900,120,70,1)
def PSI(t,a,b):
    fr=WB.copy();pop(fr,H1,960,200,t-a)
    pop(fr,P_SIL,560,620,t-a-.3);pop(fr,H2,560,930,t-a-.6)
    if t<B(65.4): pop(fr,Q_[0],1330,480,t-B(61.9));pop(fr,Q_[1],1330,720,t-B(63.6))
    else: pop(fr,Q_[2],1330,480,t-B(65.5));pop(fr,Q_[3],1330,720,t-B(67.4))
    return fr
H1=bar("નામ PSIનું, ને હાથ દલાલનો!",1300,170,88,1)
P_SIL=box(520,470,lambda im,d,p:(d.ellipse((p+185,p+60,p+335,p+210),fill=(70,72,82)),d.pieslice((p+95,p+225,p+425,p+600),180,360,fill=(70,72,82)),txt(d,p+260,p+135,"?",100,"white")))
H2=bar("PSI (નામ વપરાયું)",520,100,50)
Q_=[bar("PSIને ખબર હતી?",800,170,74),bar("કે ખાલી નામ વટાવાયું?",800,170,68),bar("ઝડપાયા: બે ખાનગી માણસ",800,170,62),bar("PSI સામે આરોપ સાબિત નથી",800,170,60,1)]
def SNG(t,a,b):
    fr=WB.copy();pop(fr,HS,480,560,t-a);T.blit(fr,hd_s,0,0);pop(fr,HQ[0],1350,430,t-a-.5);pop(fr,HQ[1],1350,700,t-B(74.0));return fr
def sanghvi():
    p=Image.open(R+"assets/people/harsh_sanghavi_dycm_cutout.png").convert("RGBA");p=p.crop(p.getbbox());k=560/p.height;p=p.resize((int(p.width*k),560),Image.LANCZOS)
    if p.width>640: p=p.crop(((p.width-640)//2,0,(p.width+640)//2,560))
    def f(im,d,pd):
        d.rounded_rectangle((pd+30,pd+24,pd+670,pd+590),18,fill=(232,234,238));im.alpha_composite(p,(int(pd+350-p.width/2),pd+30))
        d.rectangle((pd+30,pd+590,pd+670,pd+596),fill=RED);txt(d,pd+350,pd+650,"હર્ષ સંઘવી",62,RED);txt(d,pd+350,pd+722,"નાયબ મુખ્યમંત્રી • ગૃહ વિભાગ",40,DK,0,mw=640)
    return box(700,760,f)
HS=sanghvi()
hd_s=layer(lambda im,d:txt(d,1060,140,"ગૃહ વિભાગને સવાલ",84,DK,mw=620))
HQ=[box(900,220,lambda im,d,p:(txt(d,p+450,p+70,"લોકોને કેમ લાગે છે કે",56,DK,0),txt(d,p+450,p+158,"પૈસા આપો તો જ...",70,DK))),box(900,220,lambda im,d,p:txt(d,p+450,p+115,"...માર ન પડે?",100,"white"),1)]
def nums(title,note,cards,times):
    N=layer(lambda im,d:txt(d,715,130,title,80,DK,mw=1330));NT=tag(note)
    P=[box(720,520,lambda im,d,p,l=l,h=h:txt(d,p+360,p+440,l,62,"white" if h else DK,mw=680),h) for _,l,h,_e in cards]
    E=[np.array(emoji(c[3],200)) for c in cards]
    def f(t,a,b):
        fr=WB.copy();T.blit(fr,N,0,0,min(1,(t-a)/.25))
        for i,(c,(v,_,h,_e),tt,x) in enumerate(zip(P,cards,times,(510,1410))):
            pop(fr,c,x,570,t-a-.2)
            if t>=tt:
                u=min(1,(t-tt)/1.0);im=Image.new("RGBA",(700,330));d=ImageDraw.Draw(im);d.text((350,175),str(int(round(v*ease(u)))),font=F(220),fill="white" if h else RED,anchor="mm");T.blit(fr,np.array(im),x-350,330)
            else: pop(fr,E[i],x,500,t-a-.3)
        T.blit(fr,NT,(W-NT.shape[1])//2,930);return fr
    return f
SRC="ગુજરાત એ.સી.બી.ના આંકડા • સ્ત્રોત: Vibes of India અહેવાલ"
NUM=nums("આ વર્ષે, 9 ડિસેમ્બર સુધી",SRC,((193,"એ.સી.બી.ના કેસ",0,"📂"),(128,"ખાનગી આરોપી",1,"👤")),(B(81.4),B(83.7)))
NUM2=nums("છેલ્લા પાંચ વર્ષ, કોર્ટમાં",SRC,((1475,"કેસ કોર્ટમાં",0,"⚖️"),(187,"માત્ર આટલામાં સજા",1,"🔒")),(B(88.0),B(90.3)))
ASK=multi(hd("તમે શું કહો છો?",RED),[(pan("🔍","PSIના નામની","તપાસ થશે?",0,720,70),B(92.7)),(pan("📁","કે ફાઈલ પણ","‘પેકેજ’માં બંધ?",1,720,70),B(94.6))],None,540)
CMT=bar("કોમેન્ટમાં લખજો",800,120,62,1)
def ASK2(t,a,b):
    fr=ASK(t,a,b);pop(fr,CMT,960,950,t-B(96.9));return fr
fn=dict(MAP=MAP,MAP2=MAP2,QZ=QZ,PACK=PACK,CASE=CASE,ACC=ACC,BILL=BILL,GO=GO,TRAP=TRAP2,PSI=PSI,SNG=SNG,NUM=NUM,NUM2=NUM2,ASK=ASK2)
s=lambda a,b,k,p0,p1:("s",(k,p0,p1),a,b);g=lambda n,a,b:(n,None,a,b)
SA=[s(0,1.65,"st3",(.45,.5,1.0),(.55,.5,1.14)),g("QZ",1.65,4.45),s(4.45,AL,"acc",(.5,.5,1.0),(.5,.45,1.1))]
X=lambda a,b,k,p0,p1:s(B(a),B(b),k,p0,p1);G=lambda n,a,b:g(n,B(a),B(b))
SB=[G("MAP",V0,10.0),G("PACK",10.0,15.2),X(15.2,18.8,"st2",(.45,.5,1.0),(.55,.5,1.14)),G("CASE",18.8,25.4),G("ACC",25.4,36.6),G("BILL",36.6,41.3),G("GO",41.3,45.2),G("MAP2",45.2,49.7),
G("TRAP",49.7,56.4),X(56.4,58.75,"st1",(.5,.5,1.0),(.5,.5,1.2)),G("PSI",58.75,69.5),G("SNG",69.5,78.4),G("NUM",78.4,85.8),G("NUM2",85.8,92.5),G("ASK",92.5,98.2),X(98.2,VE,"st3",(.55,.5,1.1),(.45,.5,1.0))]
c=lambda a,b,l,p,q,chip=None:(a,b,C_(l,[(p,0),(q,1)],chip))
LA=[c(.05,1.6,"ખાખીના નામે વેપાર!","અંજાર, ","કચ્છ"),c(4.5,AL+1,"જુઓ પૂરો અહેવાલ","ભારત સેતુ ","ન્યૂઝ")]
cb=lambda a,b,l,p,q:c(B(a),B(b),l,p,q)
LB=[cb(15.4,18.7,"12 ડિસેમ્બરનો કેસ","અંજાર ","પોલીસ સ્ટેશન"),cb(56.6,58.7,"અસલી વાત હજી બાકી છે!","ધ્યાનથી ","સાંભળજો")]
def rep():
    f,g_=F(44,0),F(48);t="ભારત સેતુ ન્યૂઝ ડેસ્ક";a=int(tl("અહેવાલ",f)+50);w=a+int(tl(t,g_)+60);h=112;p=30;im=shadowed(w,h,p,16);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),16,fill="white");d.rounded_rectangle((p,p,p+a,p+h),16,fill=RED);d.rectangle((p+a-18,p,p+a,p+h),fill=RED)
    d.text((p+a/2,p+h/2+3),"અહેવાલ",font=f,fill="white",anchor="mm");d.text((p+a+(w-a)/2,p+h/2+4),t,font=g_,fill=DK,anchor="mm");return np.array(im)
RP=rep();RT=B(98.3)
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L=L.crop(L.getbbox());L.thumbnail((640,470),Image.LANCZOS);y=50;e.paste(L,((W-L.width)//2,y),L);y+=L.height+60
    d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=110;f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=72;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm");d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()
def raw(sc,t):
    n,p,a,b=sc
    if n=="s":
        u=min(1,max(0,(t-a)/(b-a)));q=[p[1][i]+(p[2][i]-p[1][i])*u for i in range(3)];return T.fit(PH[p[0]],*q)
    return fn[n](t,a,b)
HDH=box(420,170,lambda im,d,p:(txt(d,p+210,p+62,"અંજાર",84,RED),txt(d,p+210,p+136,"કચ્છ જિલ્લો",36,GR,0,mw=380)))
def draw(fr,part,t,n):
    G_=t if part=="A" else AL+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G_)
    if n=="s":
        T.watermark(fr,G_)
        if part=="A" or t<RT: T.blit(fr,HDH,10,10)
    T.cards(fr,LA if part=="A" else LB,t)
    if part=="C" and t>=RT: i=ease((t-RT)/.35);T.blit(fr,RP,20-(1-i)*1300,20,i)
def play(S,part,sink):
    prev=None;i=0
    for sc in S:
        n=int(round(sc[3]*FPS))-i
        for j in range(n):
            t=i/FPS;fr=raw(sc,max(t,sc[2]))
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            if j==n-1: last=fr.copy()
            draw(fr,part,t,sc[0]);sink(fr);i+=1
        prev=last
def still(x):
    part,t=("A",x) if x<AL else ("C",x-AL)
    if part=="C" and t>=END+IN: return EC.copy()
    sc=[q for q in(SA if part=="A" else SB) if q[2]<=t<q[3]][0];fr=raw(sc,t);draw(fr,part,t,sc[0]);return fr
if __name__=="__main__":
    if STILL:
        r=[cv2.resize(still(x),(640,360),interpolation=cv2.INTER_AREA) for x in STILL]
        while len(r)%3: r.append(np.zeros_like(r[0]))
        cv2.imwrite("st.jpg",np.vstack([np.hstack(r[i:i+3]) for i in range(0,len(r),3)]));print(TOT);sys.exit()
    M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx()
    def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
    def fade(x,a=.01,b=.04):
        x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
    vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);O=AL
    put(vs(0,AL),0);put(vs(V0,VE),O)
    put(load(R+"assets/brand/redlogo.wav"),O+END+.05,.55)
    E0=O+END+IN;cv_=load(R+"assets/brand/closing_voice.wav");rms=lambda x:np.sqrt((x**2).mean());put(cv_,E0,rms(vs(V0,VE))/rms(cv_));put(S["ding"],E0+1.2,.6)
    put(fade(bed(AL),.2,.3),0);put(fade(bed(END),.4,.6),O);put(S["stamp"],.1,.9)
    for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
    for a,_,_ in LB: put(S["whoosh"],O+a,.8);put(S["ding"],O+a+.28,.6)
    for v in(12.6,13.4,19.0,20.8,22.7,27.3,29.0,33.0,36.7,38.6,41.6,43.5,45.4,49.9,51.1,52.8,54.8,58.9,61.9,63.6,65.5,67.4,74.0,81.4,83.7,88.0,90.3,92.7,94.6,96.9): put(S["whoosh"],O+B(v)-.1,.5);put(S["stamp"],O+B(v)+.1,.5)
    put(S["whoosh"],O+RT);M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix.wav"],input=M.tobytes())
    out=f"1_YouTube_Long_{NAME}_16x9.mp4"
    e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i","mix.wav","-c:v","libx264","-preset","veryfast","-crf","21","-maxrate","5M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
    w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
    play(SA,"A",w);play(SB,"C",w)
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H},tpad=stop_mode=clone:stop_duration=1","-frames:v",str(int(round(IN*30))),"-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
    for _ in range(int(5.3*FPS)): w(EC)
    e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,round(TOT,2))
