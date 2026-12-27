import sys;MODE=sys.argv[1];ST=[float(x) for x in sys.argv[2:]]
import jb,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
def logo0(w):
    l=Image.open(jb.R+"assets/brand/bharat_setu_logo.png").convert("RGBA");l=l.crop(l.getbbox());w=int(w*.80);l=l.resize((w,int(l.height*w/l.width)),Image.LANCZOS)
    im=Image.new("RGBA",(l.width+30,l.height+30));s=Image.new("RGBA",im.size);s.paste((0,0,0,150),(15,18),l.getchannel("A"));im=s.filter(ImageFilter.GaussianBlur(7));im.alpha_composite(l,(15,15));return [np.array(im)]
jb.santa=logo0
from gfx import *
import gfx
V=MODE!="169";YT=MODE=="yt";T=Theme(V,"લાઠી, જિ. અમરેલી");W,H=T.W,T.H;C=T.card
AL,IN=12.15,4.3;B0,BC,B2=12.44,57.12,57.3;BS=(0.0,17.45);BL=BS[1]-BS[0]
BT=BC-B0+.1;O2=BT+BL+.1-B2;END=89.35+O2
v=lambda x:x-B0 if x<=BC else x+O2
QE=10.68;VE=(89.42,92.6) if YT else (10.74,12.1);EL=4.2 if YT else 3.2;TOT=QE+EL if V else AL+IN+END+5.3
class Clip:
    def __init__(s,n): s.p,s.i,s.c=f"c{n}.mp4",-1,None
    def at(s,t):
        n=max(0,int(t*30+.01))
        if s.c is None or n<s.i or n>s.i+90: s.c=cv2.VideoCapture(s.p);s.c.set(cv2.CAP_PROP_POS_FRAMES,n);s.i=n-1
        while s.i<n:
            ok,f=s.c.read();s.i+=1
            if ok:s.f=f
        return s.f
CL={n:Clip(n) for n in range(1,10)}
def mutef(q): return cv2.addWeighted(q,.72,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.28,-3)
bgr=lambda im:np.array(im.convert("RGB"))[...,::-1].copy()
def lab(t):
    f=F(38 if V else 32,0);w=int(tl(t,f))+40;l=Image.new("RGBA",(w,62));d=ImageDraw.Draw(l);d.rounded_rectangle((0,0,w-1,61),10,fill=(20,20,26,205));d.text((w/2,33),t,font=f,fill="white",anchor="mm");return np.array(l)
LG_=lab("ગ્રાફિક્સ")
def head():
    a,b=("લાઠી","જિલ્લો અમરેલી");f,g=(F(165),F(54,0)) if V else (F(100),F(38,0));w=int(max(tl(a,f),tl(b,g)))+70;h=250 if V else 160;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
HD=head();HX,HY=(0,170) if V else (6,0)
LA=[(0,2.62,C("50-60 લોકો ચાલતા!",[("રોજ સવારે ",0),("ગાર્ડનમાં",1)])),(2.75,4.4,C("આજે ગણીને થોડા!",[("કડકડતી ઠંડી, ",0),("ખાલી રસ્તો",1)])),(4.55,8.75,C("ઠંડીનો કર્ફ્યુ!",[("કોઈએ ",0),("જાહેર જ નથી કર્યો",1)])),(8.92,QE if V else 10.6,C("પહોંચ્યા કેટલા?",[("આજે ",0),("ગાર્ડનમાં",1)])),(10.78,AL+1,C("જવાબ અંદર છે!",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
SA=[(2,0,1,0,2.68,(1.0,.74,.5) if V else (1.02,.6,.5)),(1,1.6,1,2.68,4.45,(1.0,.5,.5)),(5,.3,1,4.45,6.95,(1.0,.55,.5)),(7,3,1,6.95,8.85,(1.0,.62,.5)),(1,4.6,1,8.85,QE if V else 10.72,(1.0,.52,.5))]+([] if V else [(8,4,1,10.72,AL,(1.0,.5,.5))])
L=[];S_=[]
def K(a,b,*x): L.append((v(a),v(b),C(*x)))
def two(l,le,r,re):
    w,h=1300,290;out=[]
    for k in(1,2):
        im,d,p=base(w,h);m=p+w/2;f=F(60)
        while max(tl(l,f),tl(r,f))>w/2-60: f=F(f.size-2)
        if k==2: d.rounded_rectangle((m,p,p+w,p+h),22,fill=RED);d.rectangle((m,p,m+30,p+h),fill=RED)
        else: d.line((m,p+40,m,p+h-40),fill=(214,215,220),width=4)
        e=emoji(le,130);im.alpha_composite(e,(int(p+w/4-e.width/2),p+26));d.text((p+w/4,p+h-62),l,font=f,fill=DK,anchor="mm")
        if k==2: e=emoji(re,130);im.alpha_composite(e,(int(p+w*3/4-e.width/2),p+26));d.text((p+w*3/4,p+h-62),r,font=f,fill="white",anchor="mm")
        else: d.text((p+w*3/4,p+h/2),"?",font=F(120),fill=(214,215,220),anchor="mm")
        out.append(im)
    return out
if not V:
    ms=None;gfx.MapScene.PIN=(719,717);ms=MapScene(T);ms.px,ms.py=ms.P+ms.K*719,ms.P+ms.K*717
    y=np.linspace(253,226,H)[:,None,None];GB=np.broadcast_to(y,(H,W,3)).astype(np.uint8).copy()
    def txt(s,f,c,bg=None):
        w=int(tl(s,f))+44;im=Image.new("RGBA",(w,int(f.size*1.7)));d=ImageDraw.Draw(im)
        if bg: d.rounded_rectangle((0,0,w-1,im.height-1),14,fill=bg)
        d.text((w/2,im.height/2+2),s,font=f,fill=c,anchor="mm");return np.array(im)
    KK=lambda lon,lat:(594+212*(lon-70.80),586+226*(22.30-lat))
    WK=emoji("🚶",104);WKA=np.array(WK);g=WK.convert("LA").convert("RGBA");g.putalpha(WK.getchannel("A").point(lambda q:int(q*.22)));WKG=np.array(g)
    GP=[(288+(i%12)*112,150+(i//12)*122) for i in range(60)]
    LIVE=[13,17,22,26,31,34,41,45,38,20]
    BED=np.array(emoji("🛌",430));CLK=emoji("⏰",210);ZZ=np.array(emoji("💤",150));ICE=np.array(emoji("❄️",150));ICS=np.array(emoji("❄️",92))
    T1=txt("આજની સૌથી અઘરી કસરત",F(92),RED);T2=txt("આગામી 3 થી 4 દિવસ",F(100),RED);T3=txt("સ્ત્રોત: હવામાન વિભાગની આગાહી, 28-29 ડિસેમ્બર",F(38,0),GR,"white")
    TN_=[txt("દિવસ %d"%n,F(52),DK) for n in(1,2,3,4)]
    def tile(dash):
        im=shadowed(320,330,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,350,360),24,fill="white");d.rounded_rectangle((30,30,350,58),12,fill=(150,152,160) if dash else RED);return np.array(im)
    TA,TB=tile(0),tile(1);SM=ms.map.copy()
    PL_=[("કચ્છ",KK(69.67,23.35)),("મોરબી",KK(70.83,22.82)),("સુરેન્દ્રનગર",KK(71.65,22.73)),("રાજકોટ",(594,586))]
    PLT=[txt(n,F(36,0),"white",(24,44,92)) for n,_ in PL_]
    K(12.7,15.1,"અમરેલીનું લાઠી",[("શિયાળાની ",0),("વાત",1)]);K(15.4,17.6,"કડકડતી ઠંડી!",[("શિયાળો ",0),("આવી ગયો",1)]);K(17.95,19.4,"ભવાની ગાર્ડન",[("લાઠી ",0),("શહેર",1)]);K(19.8,23.7,"50 થી 60 લોકો",[("રોજ સવારે ",0),("ચાલવા અને કસરત",1)])
    K(24.15,25.6,"રસ્તો ખાલી!",[("પણ ",0),("આજે?",1)]);K(25.75,26.75,"બાંકડા ખાલી!",[("બેસનાર ",0),("કોઈ નહીં",1)]);K(26.95,28.9,"સાધનો રાહ જુએ!",[("કસરત ",0),("કોણ કરે?",1)]);K(32.3,34.2,"બહાર નીકળવું!",[("ગોદડામાંથી ",1),("હિંમત જોઈએ",0)])
    K(34.7,38.3,"બહાર નીકળવાનું ટાળ્યું",[("વહેલી ",0),("સવારે",1)]);K(38.8,41.1,"સરનામું બદલાયું!",[("જે ",0),("નીકળ્યા, એમનું",1)]);K(41.45,43.0,"ગાર્ડન નહીં, તાપણું!",[("નવું ",0),("સરનામું",1)]);K(43.5,47.3,"તાપણાંનો સહારો",[("લાઠીના ",0),("અલગ અલગ વિસ્તાર",1)]);K(47.8,50.3,"ગરમાવો + પંચાત!",[("એક તાપણે ",0),("બે ફાયદા",1)])
    K(50.8,53.8,"ઠંડી પણ હારી ગઈ!",[("કેટલાક ",0),("સ્વાસ્થ્યપ્રેમી",1)]);K(54.3,57.0,"એહમદભાઈ શેખ",[("લાઠીના ",0),("વેપારી",1)])
    L.append((BT+.3,BT+6.6,C("એહમદભાઈ શેખ",[("બાઈટ: ",1),("વેપારી, લાઠી",0)])));L.append((BT+12.0,BT+BL-.05,C("એહમદભાઈ શેખ",[("બાઈટ: ",1),("વેપારી, લાઠી",0)])))
    K(57.45,58.5,"હવે જવાબ!",[("કેટલા ",0),("પહોંચ્યા?",1)]);K(58.75,61.4,"50-60 ની સામે?",[("આજે ",0),("કેટલા આવ્યા?",1)]);K(61.6,63.6,"માત્ર 8 થી 10!",[("50-60 ",0),("ની સામે",1)]);K(63.8,65.6,"ધાબળા પેક ન કરતા!",[("ઠંડી ",0),("હજી બાકી છે",1)]);K(67.6,70.2,"ઠંડી યથાવત",[("રહેવાની ",0),("શક્યતા",1)]);K(73.4,75.95,"કોલ્ડવેવની ચેતવણી",[("સૌરાષ્ટ્ર અને કચ્છ, ",0),("કેટલાક ભાગ",1)])
    K(76.45,78.7,"ઘર છે, ગોદડું છે!",[("આપણી ",0),("પાસે તો",1)]);K(79.1,81.4,"જેની પાસે છત નથી?",[("એનું ",0),("શું?",1)]);K(81.9,84.5,"ખુલ્લામાં રાત",[("તમારા ",0),("વિસ્તારમાં કેટલા?",1)]);K(88.45,89.6,"કોમેન્ટમાં લખજો",[("તમારો ",0),("જવાબ શું?",1)])
    S_=[States(T,two("કોઈ વ્યવસ્થા કરી?","🏠","કે તંત્ર ગોદડામાં?","🛌"),[v(84.66),v(86.6)],v(88.3))]
RT=[]
M_=(1.0,.5,.5);SC=[("MAP",0,1,0,v(15.2)),(5,2.6,1,v(15.2),v(17.7),M_),(2,2.6,1,v(17.7),v(19.55),M_),("CROWD",0,1,v(19.55),v(23.95)),(1,1.0,1,v(23.95),v(25.66),M_),(1,0,.7,v(25.66),v(26.8),(1.75,.95,.95)),(4,3,1,v(26.8),v(29.1),(1.95,.12,.75)),("BED",0,1,v(29.1),v(34.35)),(1,2.7,1,v(34.35),v(38.5),M_),(8,.5,1,v(38.5),v(41.3),M_),(5,.2,1,v(41.3),v(43.15),(1.15,.5,.6)),(7,.3,1,v(43.15),v(45.4),M_),(8,3.6,1,v(45.4),v(47.55),M_),(6,1,1,v(47.55),v(50.5),M_),(3,.3,1,v(50.5),v(54.0),(1.1,.5,.6)),(4,.3,1,v(54.0),BT,M_),
(9,BS[0],1,BT,BT+6.7,M_),(3,3.6,1,BT+6.7,BT+9.3,M_),(2,5.4,1,BT+9.3,BT+11.9,M_),(9,BS[0]+11.9,1,BT+11.9,BT+BL,M_),(2,0,1,BT+BL,v(58.55),(1.05,.6,.5)),("FEW",0,1,v(58.55),v(63.7)),(7,5,1,v(63.7),v(65.75),M_),("DAYS",0,1,v(65.75),v(70.3)),("COLD",0,1,v(70.3),v(76.05)),(6,4.2,1,v(76.05),v(78.85),M_),("NIGHT",0,1,v(78.85),v(88.35)),(8,5.6,1,v(88.35),END+.03,M_)]
def gscene(k,t,a,b):
    if k=="MAP": return ms.frame(t,a,b)
    u=t-a
    if k=="NIGHT":
        f=CL[1].at(u*.70);q=T.fit(f,.5,.5,1+.06*u/(b-a),0);q=cv2.addWeighted(q,.5,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.5,0);return cv2.multiply(q,(.62,.44,.32,0))
    fr=GB.copy()
    if k in("CROWD","FEW"):
        for i,(x,y) in enumerate(GP):
            if k=="CROWD":
                q=ease((u-.15-((i*37)%60)*.03)/.25);T.blit(fr,WKA,x+(1-q)*40+4*np.sin(t*7+i),y,q)
            else:
                q=ease((t-v(60.1)-((i*37)%60)*.022)/.25) if i not in LIVE else 0
                if i in LIVE[8:]: q=.5-.5*np.cos((t-v(62))*5) if t>v(62) else 0
                T.blit(fr,WKA,x+4*np.sin(t*7+i)*(1-q),y,1-q);T.blit(fr,WKG,x,y,q)
    elif k=="BED":
        T.blit(fr,T1,960-T1.shape[1]//2,90,ease(u/.35));T.blit(fr,BED,745,270+3*np.sin(u*2.5),ease(u/.3))
        r=np.array(CLK.rotate(9*np.sin(u*38)*(1 if (u%1.0)<.6 else .1),Image.BICUBIC));T.blit(fr,r,430,360,ease((u-.5)/.3))
        for j in range(3): p=((u*.45+j/3)%1);T.blit(fr,ZZ,1180+90*p,420-230*p,min(1,p*4)*(1-p))
    elif k=="DAYS":
        T.blit(fr,T2,960-T2.shape[1]//2,110,ease(u/.35))
        for j in range(4):
            q=ease((u-.4-j*.4)/.3);x=170+j*400;y=300+(1-q)*80;T.blit(fr,TB if j==3 else TA,x,y,q);T.blit(fr,ICE,x+190-ICE.shape[1]//2,y+80+5*np.sin(u*3+j),q*(.55 if j==3 else 1));T.blit(fr,TN_[j],x+190-TN_[j].shape[1]//2,y+252,q)
    elif k=="COLD":
        z=1.0+.04*u/(b-a);kk=.80*1080/1120*1.42/ms.K*z;ax,ay=960,470;cx,cy=ms.P+ms.K*560,ms.P+ms.K*560
        M=np.float32([[kk,0,ax-cx*kk],[0,kk,ay-cy*kk]]);fr=cv2.warpAffine(ms.map,M,(W,H),flags=cv2.INTER_AREA,borderValue=(250,249,248))
        for j,(n,(x,y)) in enumerate(PL_):
            q=ease((t-v(71.7)-j*.4)/.3);X=ax+(ms.P+ms.K*x-cx)*kk;Y=ay+(ms.P+ms.K*y-cy)*kk;hw=PLT[j].shape[1]/2;T.blit(fr,ICS,X+hw+4 if j==2 else X-hw-96,Y+4*np.sin(u*3+j),q);T.blit(fr,PLT[j],X-PLT[j].shape[1]//2,Y+16,q)
        T.blit(fr,T3,36,24,ease((t-v(72.2))/.3))
    return fr
def raw(s,t):
    k=s[0];u=max(0,t-s[3])
    if isinstance(k,str): return gscene(k,t,s[3],s[4])
    f=CL[k].at(s[1]+u*s[2]);z,cx,cy=s[5];q=T.fit(f,cx,cy,z*(1+(.0 if k==9 else .05)*u/(s[4]-s[3])),0);return mutef(q) if s in SA else q
def over(fr,part,t,s):
    G=t if part=="A" else AL+IN+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G)
    if not isinstance(s[0],str) or s[0]=="NIGHT": T.watermark(fr,G)
    if part=="A": T.blit(fr,HD,HX,HY)
    else:
        if s[0] in("CROWD","FEW","BED"): T.blit(fr,LG_,36,30)
    T.cards(fr,LA if part=="A" else L,t)
    if part=="C":
        for q in S_: q.draw(fr,t)
def play(S,part,sink):
    prev=None;i=0
    for s in S:
        n=int(round(s[4]*FPS))-i
        for j in range(n):
            t=i/FPS;fr=raw(s,max(t,s[3]))
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            if j>=n-1: last=fr.copy()
            over(fr,part,t,s);sink(fr);i+=1
        prev=last
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);l=Image.open(jb.R+"assets/brand/bharat_setu_logo.png").convert("RGBA");l=l.crop(l.getbbox());l.thumbnail((560,420),Image.LANCZOS);y=60;e.paste(l,((W-l.width)//2,y),l);y+=l.height+60;d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=105
    f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm");y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=68;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm");d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return bgr(e)
if V:
    q=open("short_base.py").read();exec(q[q.index("def shape("):q.index("if YT: QC=")])
    if YT: QC=boxc(1000,170,40,530,"ગાર્ડનમાં કેટલા પહોંચ્યા?",96,RED,"white",24);PL=boxc(860,118,60,1212,"સાચો આંકડો અહીં છે, દબાવો!",66,"white",RED,59)
    else: QC=boxc(1000,170,40,530,"લાઠીનો પૂરો વીડિયો જુઓ",96,RED,"white",24);PL=boxc(960,124,60,1225,"YouTube પર: ભારત સેતુ ન્યૂઝ",66,"white",RED,59);BIO=boxc(760,96,160,1410,"લિંક અમારા બાયોમાં છે",54,DK,"white",20)
    exec(q[q.index("def tn():"):q.index("LG=T.ov")].replace("1_YouTube_Long_Thumbnail_Dhoraji_Kachro.jpg","1_YouTube_Long_Lathi_Thandi_Bhavani_Garden_Thumbnail.jpg"))
    LG=T.ov.copy();LG[H-T.bh:]=0;_f=raw(SA[0],1.);BG=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(_f,(135,240),interpolation=cv2.INTER_AREA),(0,0),4),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.42)
    def endf(t):
        fr=BG.copy();T.logo(fr,QE+t);T.blit(fr,HD,HX,HY);T.blit(fr,QC,0,500)
        if not YT: T.blit(fr,BIO,0,1380,ease((t-.6)/.3))
        i=ease(t/.35);T.blit(fr,TN,0,680+(1-i)*140,i);r=PB[int(round(6+6*np.sin(t*2*np.pi*1.1)))];T.blit(fr,r,540-r.shape[1]//2,957-r.shape[0]//2,ease((t-.25)/.25));j=ease((t-.35)/.3);T.blit(fr,PL,0,(1182 if YT else 1195)+(1-j)*50,j)
        if YT and t>.65: arrow(fr,ease((t-.65)/.5),0 if t<1.15 else 13*np.sin((t-1.15)*2*np.pi*1.5))
        return fr
if ST:
    o=[]
    for x in ST:
        if V and x>=QE: o.append(endf(x-QE));continue
        part,t=("A",x) if x<AL else ("C",x-AL-IN);S=SA if part=="A" else SC
        if part=="C" and t>=END: o.append(endcard());continue
        s=[s for s in S if s[3]<=t<s[4]][0];fr=raw(s,t);over(fr,part,t,s);o.append(fr)
    n=5 if V else 4;r=[cv2.resize(x,(390,693) if V else (640,360),interpolation=cv2.INTER_AREA) for x in o]
    while len(r)%n: r.append(np.zeros_like(r[0]))
    cv2.imwrite(f"st_{MODE}.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));print(AL+IN,BT,BL,END,TOT);sys.exit()
S=sfx();t_=np.arange(int(1.1*SR))/SR;S["boom"]=st2(np.sin(2*np.pi*(48*t_+14*np.exp(-t_*9)))*np.exp(-t_*4)*.42);M=np.zeros((int(TOT*SR),2),np.float32)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)])
def hook():
    put(S["boom"],0)
    for i,(a,_,_) in enumerate(LA[1:]):
        if V and a>QE: continue
        put(S["whoosh"],a);put(S["boom" if i==1 else "ding"],a+.2,.8)
if V: put(vs(0,10.66),0);put(vs(*VE),QE+.05);put(fade(bed(TOT,.05),.1,.3),0);hook();put(S["whoosh"],QE,.8);put(S["whoosh"],QE+.65,.6);put(S["ding"],QE+1.15,.9)
else:
    O=AL+IN;IR=jb.R+"assets/brand/BharatSetu_RedIntro_16x9.mp4";put(vs(0,12.14),0);put(fade(bed(AL,.05),.1,.3),0);hook();put(load(IR),AL);put(vs(B0,BC),O);put(fade(load("c9.mp4",*BS,"highpass=f=100,afftdn=nr=8:nf=-38,equalizer=f=3000:t=q:w=1.0:g=2,acompressor=threshold=-22dB:ratio=3:attack=8:release=150:makeup=2,loudnorm=I=-16:TP=-1.5"),.03,.06),O+BT);put(vs(B2,89.33),O+v(B2));put(fade(bed(TOT-O,.05),.4,.6),O);put(load(jb.R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
    for i,(a,_,_) in enumerate(L): put(S["whoosh"],O+a,.8);put(S["stamp" if i in(7,12,17) else "ding"],O+a+.25,.8)
    for q in S_:
        for x in q.times: put(S["whoosh"],O+x,.7);put(S["ding"],O+x+.1,.45)
    for x,n in((v(32.2),"boom"),(v(61.5),"boom"),(v(74.0),"stamp"),(v(78.95),"boom")): put(S[n],O+x,.9)
    for j in range(4): put(S["ding"],O+v(65.75)+.45+j*.4,.6);put(S["stamp"],O+v(71.75)+j*.4,.5)
    for j in range(6): put(S["ding"],O+v(29.6)+j*.12,.35)
    for x in(BT+BL,v(19.55),v(29.1),v(58.55),v(60.1),v(65.75),v(70.3)): put(S["whoosh"],O+x,.7)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix_{MODE}.wav"],input=M.tobytes())
out={"169":"1_YouTube_Long_Lathi_Thandi_Bhavani_Garden_16x9.mp4","yt":"2_YouTube_Short_Lathi_Thandi_Bhavani_Garden_9x16.mp4","ig":"3_Instagram_Lathi_Thandi_Bhavani_Garden_9x16.mp4"}[MODE]
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","3.6M" if not V else "8M","-bufsize","12M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SA,"A",w)
if V:
    for q in range(int(EL*FPS)): w(endf(q/FPS))
else:
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",IR,"-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout);play(SC,"C",w);E_=endcard()
    for _ in range(int(5.3*FPS)): w(E_)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
