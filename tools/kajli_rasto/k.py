import sys;MODE=sys.argv[1];ST=[float(x) for x in sys.argv[2:]]
import jb,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
def logo0(w):
    l=Image.open(jb.R+"assets/brand/bharat_setu_logo.png").convert("RGBA");l=l.crop(l.getbbox());w=int(w*.80);l=l.resize((w,int(l.height*w/l.width)),Image.LANCZOS)
    im=Image.new("RGBA",(l.width+30,l.height+30));s=Image.new("RGBA",im.size);s.paste((0,0,0,150),(15,18),l.getchannel("A"));im=s.filter(ImageFilter.GaussianBlur(7));im.alpha_composite(l,(15,15));return [np.array(im)]
jb.santa=logo0
from gfx import *
import gfx
from repcard import rep
V=MODE!="169";YT=MODE=="yt";T=Theme(V,"કાજલી, ગીર સોમનાથ" if V else "કાજલી, જિ. ગીર સોમનાથ");W,H=T.W,T.H;C=T.card
AL,IN=9.5,4.3;B0,BC,B2=9.85,55.95,56.02;BS=(31.66,44.5);BL=BS[1]-BS[0]
BT=BC-B0+.1;O2=BT+BL+.1-B2;END=68.05+O2
v=lambda x:x-B0 if x<=BC else x+O2
QE=8.33;VE=(68.1,70.96) if YT else (8.36,9.5);EL=4.1 if YT else 3.2;TOT=QE+EL if V else AL+IN+END+5.3
class Clip:
    def __init__(s,n): s.p,s.i,s.c=f"c{n}.mp4",-1,None
    def at(s,t):
        n=max(0,int(t*30+.01))
        if s.c is None or n<s.i or n>s.i+90: s.c=cv2.VideoCapture(s.p);s.c.set(cv2.CAP_PROP_POS_FRAMES,n);s.i=n-1
        while s.i<n:
            ok,f=s.c.read();s.i+=1
            if ok:s.f=f
        return s.f
CL={n:Clip(n) for n in(1,2)}
def mutef(q): return cv2.addWeighted(q,.72,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.28,-3)
bgr=lambda im:np.array(im.convert("RGB"))[...,::-1].copy()
def lab(t):
    f=F(38 if V else 32,0);w=int(tl(t,f))+40;l=Image.new("RGBA",(w,62));d=ImageDraw.Draw(l);d.rounded_rectangle((0,0,w-1,61),10,fill=(20,20,26,205));d.text((w/2,33),t,font=f,fill="white",anchor="mm");return np.array(l)
LG_=lab("ગ્રાફિક્સ")
def head():
    a,b=("કાજલી","તા. વેરાવળ, ગીર સોમનાથ");f,g=(F(165),F(54,0)) if V else (F(100),F(38,0));w=int(max(tl(a,f),tl(b,g)))+70;h=250 if V else 160;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
HD=head();HX,HY=(0,170) if V else (6,0);RP=np.array(rep(.95))
LA=[(0,1.9,C("સોમનાથ જાઓ છો?",[("પહેલાં ",0),("આ જુઓ",1)])),(2.05,4.4,C("પથ્થરનાં દર્શન!",[("રસ્તા વચ્ચે ",0),("ઢગલા",1)])),(4.6,6.1,C("રસ્તો ખોદ્યો!",[("એ તો ",0),("યાદ રહ્યું",1)])),(6.25,QE if V else 8.4,C("એક વસ્તુ ભુલાઈ!",[("બોલો, ",0),("કઈ?",1)])),(8.5,AL+1,C("જવાબ અંદર છે!",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
SA=[(1,20.6,1,0,2.05,(1.0,.33,.5) if V else (1.02,.4,.5)),(1,40.5,1,2.05,4.6,(1.0,.45,.5)),(1,12.6,1,4.6,6.2,(1.0,.25,.5) if V else (1.1,.4,.4)),(1,75.6,1,6.2,QE if V else 8.45,(1.0,.5,.5))]+([] if V else [(1,86,1,8.45,AL,(1.0,.5,.5))])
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
    ms=None;gfx.MapScene.PIN=(518,896);ms=MapScene(T);ms.px,ms.py=ms.P+ms.K*518,ms.P+ms.K*896
    y=np.linspace(253,226,H)[:,None,None];GB=np.broadcast_to(y,(H,W,3)).astype(np.uint8).copy()
    def txt(s,f,c,bg=None):
        w=int(tl(s,f))+44;im=Image.new("RGBA",(w,int(f.size*1.7)));d=ImageDraw.Draw(im)
        if bg: d.rounded_rectangle((0,0,w-1,im.height-1),14,fill=bg)
        d.text((w/2,im.height/2+2),s,font=f,fill=c,anchor="mm");return np.array(im)
    # route sketch: right = Kodinar side, left = Somnath
    YR=600;PO=np.array([(x,YR) for x in range(1760,239,-4)],float)
    u=np.linspace(0,1,240)[:,None];Q=[np.array(q,float) for q in((1330,YR),(1200,120),(420,40),(300,YR-30))];PF=(1-u)**3*Q[0]+3*u*(1-u)**2*Q[1]+3*u*u*(1-u)*Q[2]+u**3*Q[3]
    RB=GB.copy()
    def road(fr,P,w,c): cv2.polylines(fr,[(P*16).astype(np.int32)],False,c,w,cv2.LINE_AA,4)
    for P,w in((PF,64),(PO,64)): road(RB,P,w+12,(160,158,156))
    for P,w in((PF,64),(PO,64)): road(RB,P,w,(84,80,78))
    for P,st in((PF,9),(PO,12)):
        for a in range(0,len(P)-5,st*2): road(RB,P[a:a+max(3,st-3)],5,(245,245,245))
    for e,z,x,yy in(("🛕",190,235,YR-10),("🌉",120,810,238)):
        im=Image.fromarray(RB[...,::-1]).convert("RGBA");g=emoji(e,z);im.alpha_composite(g,(x-g.width//2,yy-g.height//2-20));RB=np.array(im.convert("RGB"))[...,::-1].copy()
    for a,x,yy in((txt("સોમનાથ",F(62),"white",RED),235,YR+110),(txt("કાજલી",F(56),"white",(24,44,92)),1330,YR+92),(txt("કોડીનાર તરફ",F(44,0),DK),1690,YR-85),(txt("ફોરટ્રેક: લાંબો ફેરો",F(50,0),DK,"white"),810,75),(txt("જૂનો હાઈવે: ટૂંકો રસ્તો",F(48,0),RED,"white"),555,YR-88)): T.blit(RB,a,x-a.shape[1]//2,yy-a.shape[0]//2)
    CAR=emoji("🚗",150);CL_=np.array(CAR);CR_=np.array(CAR.transpose(Image.FLIP_LEFT_RIGHT));ROCK=np.array(emoji("🪨",120));CONE=np.array(emoji("🚧",130));XX=np.array(emoji("❌",120));ANG=np.array(emoji("😡",110))
    def money(n):
        return txt("₹%s કરોડ"%n,F(230),RED)
    MN=[money(x) for x in("1","2","3","4")];MT=txt("રસ્તાના કામનો અંદાજિત ખર્ચ",F(72,0),DK);MS=txt("સ્ત્રોત: GSTV અહેવાલ, 19 ડિસેમ્બર 2026",F(42,0),GR)
    def sign(real):
        im=Image.new("RGBA",(1000,760));d=ImageDraw.Draw(im)
        for x in(300,680): d.rectangle((x,330,x+26,760),fill=(120,122,128))
        q=(40,40,960,440)
        if real:
            d.rounded_rectangle(q,28,fill=(250,196,20),outline=(25,25,28),width=14);d.text((500,155),"ડાયવર્ઝન",font=F(150),fill=(20,20,24),anchor="mm")
            d.rectangle((250,318,640,356),fill=(20,20,24));d.polygon([(640,275),(760,337),(640,399)],fill=(20,20,24))
        else:
            for a in range(0,92,6):
                for e in((40+a*10,40),(40+a*10,440)): d.line((e[0],e[1],e[0]+34,e[1]),fill=RED,width=9)
            for a in range(0,40,6):
                for e in((40,40+a*10),(960,40+a*10)): d.line((e[0],e[1],e[0],e[1]+34),fill=RED,width=9)
            d.text((500,250),"?",font=F(330),fill=RED,anchor="mm")
        return np.array(im)
    S0,S1=sign(0),sign(1);TQ=txt("ભુલાયું શું?",F(110),RED)
    K(10.0,11.3,"ગીર સોમનાથ",[("જિલ્લાની ",0),("વાત",1)]);K(11.65,14.2,"કાજલીથી સોમનાથ",[("જૂનો ",0),("હાઈવે",1)]);K(14.5,16.6,"રસ્તો નવો બને છે",[("સારી ",1),("વાત છે",0)]);K(16.9,21.3,"વાંધો રીત સામે!",[("વિકાસ સામે ",0),("નહીં",1)])
    K(21.7,23.8,"ફોરટ્રેક બની ગયો",[("કોડીનારથી ",0),("સોમનાથ",1)]);K(32.35,36.4,"અચાનક ઢગલા!",[("ડામરના પોપડા, ",0),("પથ્થર",1)]);K(37.55,40.7,"ગાડી પાછી વાળો!",[("જ્યાંથી આવ્યા, ",0),("ત્યાં જ",1)]);K(40.9,43.9,"સમય, પેટ્રોલ, મગજ",[("ત્રણેય ",0),("બળે!",1)])
    K(24.3,30.1,"સૌ પકડે ટૂંકો રસ્તો",[("લાંબો ફેરો ",0),("કોણ ફરે?",1)])
    K(51.45,55.75,"ડાયવર્ઝન જ નથી!",[("મુસાફરોનો ",0),("આક્ષેપ",1)])
    L.append((BT+.3,BT+5.2,C("મુસાફરની વ્યથા",[("બાઈટ: ",1),("મુસાફર",0)])));L.append((BT+6.6,BT+BL-.05,C("ડાયવર્ઝન મૂકો!",[("મુસાફરની ",0),("માંગ",1)])))
    K(60.2,63.2,"રાતનો મુસાફર",[("ઢગલા સાથે ",0),("અથડાય તો?",1)]);K(63.35,64.5,"જવાબદાર કોણ?",[("ગંભીર ",1),("સવાલ",0)]);K(64.62,65.7,"કોમેન્ટમાં લખજો",[("તમારો ",0),("જવાબ શું?",1)])
    S_=[States(T,two("₹4 કરોડનું કામ","💰","એક પાટિયું મોંઘું?","🪧"),[v(56.1),v(57.9)],v(60.0))]
RT=[]
SC=[("MAP",0,1,0,v(14.3)),(1,12.4,1,v(14.3),v(16.8),(1.0,.5,.5)),(1,20.4,1,v(16.8),v(21.5),(1.0,.5,.5)),(1,28.3,1,v(21.5),v(23.95),(1.0,.5,.5)),("ROUTE",0,1,v(23.95),v(32.3)),(1,48.2,1,v(32.3),v(34.6),(1.0,.5,.5)),(1,66,1,v(34.6),v(36.6),(1.0,.5,.5)),(1,74.3,1,v(36.6),v(40.75),(1.0,.5,.5)),(1,84.3,1,v(40.75),v(44.05),(1.0,.5,.5)),("MONEY",0,1,v(44.05),v(48.9)),("SIGN",0,1,v(48.9),v(51.3)),(1,3.2,1,v(51.3),v(53.6),(1.3,.72,.62)),(1,24.6,1,v(53.6),BT,(1.05,.3,.6)),
(2,BS[0],1,BT,BT+5.6,(1.0,.5,.5)),(1,90.2,1,BT+5.6,BT+8.4,(1.0,.5,.5)),(2,BS[0]+8.4,1,BT+8.4,BT+BL,(1.0,.5,.5)),(1,15.2,1,BT+BL,v(60.05),(1.0,.5,.5)),(1,42.2,1,v(60.05),v(63.3),(1.12,.4,.62)),(1,64.4,1,v(63.3),v(65.72),(1.05,.5,.5)),(1,57,1,v(65.72),END+.03,(1.0,.5,.5))]
def gscene(k,t,a,b):
    if k=="MAP": return ms.frame(t,a,b)
    u=t-a
    if k=="ROUTE":
        fr=RB.copy();p=ease(max(0,(t-v(30.4))/1.75));g=min(1,max(0,(t-v(24.1))/2.6))
        n=int(len(PF)*g)
        if n>3 and t<v(30.3):
            ov=fr.copy();road(ov,PF[:n],20,(28,14,178));cv2.addWeighted(ov,.85,fr,.15,0,fr)
        x0=1650-300*ease((t-v(26.6))/2.2);x=x0-(x0-1075)*p;yy=YR-120+4*np.sin(u*14)
        r=ease((t-v(31.4))/.3)
        for i,(dx,dy) in enumerate(((0,-60),(-40,10),(30,20))): T.blit(fr,ROCK,790+dx,YR-60+dy,r)
        T.blit(fr,CONE,890,YR-150,r);T.blit(fr,CL_,x-75,yy);return fr
    fr=GB.copy()
    if k=="MONEY":
        i=ease(u/.35);T.blit(fr,MT,960-MT.shape[1]//2,190,i);w=v(46.9)
        if t>=w-.6: m=MN[min(3,max(0,int((t-w+.6)/.2)))];T.blit(fr,m,960-m.shape[1]//2,330)
        T.blit(fr,MS,960-MS.shape[1]//2,790,ease((u-.6)/.3))
    else:
        T.blit(fr,TQ,960-TQ.shape[1]//2,40,ease(u/.3));q=ease((t-v(50.34))/.25);T.blit(fr,S0,460,245,ease(u/.3)*(1-q));T.blit(fr,S1,460,245-60*(1-q),q)
    return fr
def raw(s,t):
    k=s[0];u=max(0,t-s[3])
    if isinstance(k,str): return gscene(k,t,s[3],s[4])
    f=CL[k].at(s[1]+u*s[2]);z,cx,cy=s[5];q=T.fit(f,cx,cy,z*(1+(.0 if k==2 else .05)*u/(s[4]-s[3])),0);return mutef(q) if s in SA else q
def over(fr,part,t,s):
    G=t if part=="A" else AL+IN+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G)
    if not isinstance(s[0],str): T.watermark(fr,G)
    if part=="A": T.blit(fr,HD,HX,HY)
    else:
        a=v(65.78)
        if t>=a: i=ease((t-a)/.35);T.blit(fr,RP,30-(1-i)*900,30,i)
        elif s[0] in("ROUTE",): T.blit(fr,LG_,36,30)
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
    if YT: QC=boxc(1000,170,40,530,"ભુલાયેલી વસ્તુ કઈ?",96,RED,"white",24);PL=boxc(860,118,60,1212,"જવાબ આ વિડિયોમાં છે!",66,"white",RED,59)
    else: QC=boxc(1000,170,40,530,"કાજલીનો પૂરો વીડિયો જુઓ",96,RED,"white",24);PL=boxc(960,124,60,1225,"YouTube પર: ભારત સેતુ ન્યૂઝ",66,"white",RED,59);BIO=boxc(760,96,160,1410,"લિંક અમારા બાયોમાં છે",54,DK,"white",20)
    exec(q[q.index("def tn():"):q.index("LG=T.ov")].replace("1_YouTube_Long_Thumbnail_Dhoraji_Kachro.jpg","1_YouTube_Long_Kajli_Somnath_Rasto_Thumbnail.jpg"))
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
if V: put(vs(0,8.33),0);put(vs(*VE),QE+.05);put(fade(bed(TOT,.05),.1,.3),0);hook();put(S["whoosh"],QE,.8);put(S["whoosh"],QE+.65,.6);put(S["ding"],QE+1.15,.9)
else:
    O=AL+IN;IR=jb.R+"assets/brand/BharatSetu_RedIntro_16x9.mp4";put(vs(0,9.5),0);put(fade(bed(AL,.05),.1,.3),0);hook();put(load(IR),AL);put(vs(B0,BC),O);put(fade(load("c2.mp4",*BS,"highpass=f=100,afftdn=nr=8:nf=-38,equalizer=f=3000:t=q:w=1.0:g=2,acompressor=threshold=-22dB:ratio=3:attack=8:release=150:makeup=2,loudnorm=I=-16:TP=-1.5"),.03,.06),O+BT);put(vs(B2,68.05),O+v(B2));put(fade(bed(TOT-O,.05),.4,.6),O);put(load(jb.R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
    for i,(a,_,_) in enumerate(L): put(S["whoosh"],O+a,.8);put(S["stamp" if i in(5,9,13) else "ding"],O+a+.25,.8)
    for q in S_:
        for x in q.times: put(S["whoosh"],O+x,.7);put(S["ding"],O+x+.1,.45)
    for x,n in((v(31.4),"boom"),(v(46.9),"stamp"),(v(50.34),"boom")): put(S[n],O+x,.9)
    for x in RT: put(S["whoosh"],O+x,.7);put(S["stamp"],O+x+.2,.8)
    for x in(BT+BL,v(23.95),v(44.05),v(48.9),v(65.78)): put(S["whoosh"],O+x,.7)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix_{MODE}.wav"],input=M.tobytes())
out={"169":"1_YouTube_Long_Kajli_Somnath_Rasto_16x9.mp4","yt":"2_YouTube_Short_Kajli_Somnath_Rasto_9x16.mp4","ig":"3_Instagram_Kajli_Somnath_Rasto_9x16.mp4"}[MODE]
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","3.6M" if not V else "8M","-bufsize","12M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SA,"A",w)
if V:
    for q in range(int(EL*FPS)): w(endf(q/FPS))
else:
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",IR,"-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout);play(SC,"C",w);E_=endcard()
    for _ in range(int(5.3*FPS)): w(E_)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
