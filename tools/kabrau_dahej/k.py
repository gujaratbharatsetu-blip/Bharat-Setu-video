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
V=MODE!="169";YT=MODE=="yt";T=Theme(V,"કબરાઉ, જિ. કચ્છ" if V else "મોગલધામ કબરાઉ, ભચાઉ, કચ્છ");W,H=T.W,T.H;C=T.card
AL,IN=8.7,4.3;B0,BE=14.87,96.1
v=lambda x:x-B0
END=v(BE);QE=6.98;VE=(9.0,13.2) if YT else (7.32,8.52);EL=4.45 if YT else 3.2;TOT=QE+EL if V else AL+IN+END+5.3
class Clip:
    def __init__(s,n): s.p,s.i,s.c=f"c{n}.mp4",-1,None
    def at(s,t):
        n=max(0,int(t*30+.01))
        if s.c is None or n<s.i or n>s.i+90: s.c=cv2.VideoCapture(s.p);s.c.set(cv2.CAP_PROP_POS_FRAMES,n);s.i=n-1
        while s.i<n:
            ok,f=s.c.read();s.i+=1
            if ok:s.f=f
        return s.f
C2B=Clip(2)
CL={n:Clip(n) for n in(1,2,3)}
PH={n:cv2.imread(n+'.jpg') for n in('p6','p7','p8','p9','pB')}
def mutef(q): return cv2.addWeighted(q,.72,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.28,-3)
bgr=lambda im:np.array(im.convert("RGB"))[...,::-1].copy()
def lab(t):
    f=F(38 if V else 32,0);w=int(tl(t,f))+40;l=Image.new("RGBA",(w,62));d=ImageDraw.Draw(l);d.rounded_rectangle((0,0,w-1,61),10,fill=(20,20,26,205));d.text((w/2,33),t,font=f,fill="white",anchor="mm");return np.array(l)
LG_=lab("ગ્રાફિક્સ")
def head():
    a,b=("કબરાઉ","તા. ભચાઉ, જિ. કચ્છ");f,g=(F(165),F(54,0)) if V else (F(100),F(38,0));w=int(max(tl(a,f),tl(b,g)))+70;h=250 if V else 160;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
HD=head();HX,HY=(0,170) if V else (6,0);RP=np.array(rep(.95))
LA=[(0,2.3,C("હાથમાં તલવાર!",[("માથે ",0),("સાફો",1)])),(2.5,4.85,C("મેદાનમાં દીકરીઓ!",[("કચ્છની ",0),("દીકરીઓ",1)])),(5.05,QE if V else 7.1,C("લડાઈ કોની સામે?",[("જવાબ ",0),("ચોંકાવશે!" if 0 else "અંદર છે",1)])),(7.3,AL+1,C("જવાબ અંદર છે!",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
SA=[(1,.1,.8,0,2.4,(1.0,.46,.5) if V else (1.0,.5,.3)),(1,25.3,1,2.4,4.95,(1.0,.36,.5) if V else (1.12,.45,.5)),(1,36.6,1,4.95,QE if V else 7.2,(1.0,.6,.5) if V else (1.15,.62,.5))]+([] if V else [(1,9.2,1,7.2,AL,(1.0,.5,.5))])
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
    gfx.MapScene.PIN=(473,374);ms=MapScene(T);ms.px,ms.py=ms.P+ms.K*473,ms.P+ms.K*374
    y=np.linspace(253,226,H)[:,None,None];GB=np.broadcast_to(y,(H,W,3)).astype(np.uint8).copy()
    def txt(s,f,c,bg=None):
        w=int(tl(s,f))+44;im=Image.new("RGBA",(w,int(f.size*1.7)));d=ImageDraw.Draw(im)
        if bg: d.rounded_rectangle((0,0,w-1,im.height-1),14,fill=bg)
        d.text((w/2,im.height/2+2),s,font=f,fill=c,anchor="mm");return np.array(im)
    _b=T.fit(PH["p8"],.5,.5,1.0);BL=cv2.addWeighted(cv2.resize(cv2.GaussianBlur(cv2.resize(_b,(W//8,H//8),interpolation=cv2.INTER_AREA),(0,0),2.2),(W,H),interpolation=cv2.INTER_CUBIC),.72,np.full((H,W,3),(238,238,240),np.uint8),.28,0)
    TEM=np.array(emoji("🛕",330));Z0=txt("દાન: ₹0",F(230),RED);Z1=txt("મોગલધામમાં એક રૂપિયો પણ નહીં",F(74,0),DK);Z2=txt("માતાજી કંઈ માગતાં નથી!",F(84),DK);ZS=txt("સ્ત્રોત: ગુજરાત સમાચાર અહેવાલ",F(40,0),GR)
    LT=txt("અમુક વેવાઈનું લિસ્ટ",F(84),"white",RED);IT=[("🚗","ગાડી"),("🪙","સોનું"),("💵","રોકડા"),("📺","ટીવી"),("🍳","વાસણ"),("🏍️","બાઈક"),("🛋️","ફર્નિચર"),("➕","હજી બાકી...")]
    def tile(e,s,hot):
        w,h=380,270;im=shadowed(w,h,20,20,90,9);d=ImageDraw.Draw(im);d.rounded_rectangle((20,20,20+w,20+h),20,fill=RED if hot else "white");g=emoji(e,130) if not hot else None
        if hot: d.text((20+w/2,110),"+",font=F(150),fill="white",anchor="mm")
        else: im.alpha_composite(g,(int(20+w/2-g.width/2),38))
        d.text((20+w/2,20+h-52),s,font=F(56),fill="white" if hot else DK,anchor="mm");return np.array(im)
    TL=[tile(e,s,i==7) for i,(e,s) in enumerate(IT)]
    NT=txt("દેશમાં દહેજના કારણે નોંધાયેલાં મોત, 2024",F(68,0),DK);NS=txt("સ્ત્રોત: NCRB, ભારત સરકાર. આંકડો આખા દેશનો છે",F(42,0),GR);NC={}
    QM=txt("?",F(330),RED)
    def num(n):
        if n not in NC: NC[n]=txt(f"{n:,}",F(330),RED)
        return NC[n]
    DY=txt("એટલે કે રોજનાં",F(84,0),DK);D16=txt("લગભગ 16",F(210),RED);CN=np.array(emoji("🕯️",190));MJ=txt("આ મજાક નથી!",F(190),RED)
    K(14.97,16.9,"કચ્છ જિલ્લો",[("ભચાઉ ",0),("તાલુકો",1)]);K(17.15,18.4,"મોગલધામ કબરાઉ",[("ભચાઉ, ",0),("કચ્છ",1)]);K(18.6,20.45,"27 ડિસેમ્બર",[("રવિવાર, ",0),("2026",1)])
    K(20.75,26.1,"દહેજ સામે સંમેલન",[("ક્ષત્રિય સંગઠન અને ",0),("ભવાની માતૃશક્તિ",1)]);K(26.5,28.75,"મોટી સંખ્યા!",[("ભાઈઓ ",0),("અને બહેનો",1)]);K(29.0,31.5,"તલવારબાજીના દાવ!",[("દીકરીઓએ ",0),("બતાવ્યા",1)]);K(31.8,33.7,"આત્મરક્ષણ!",[("હેતુ ",0),("એક જ",1)])
    K(34.0,37.95,"દીકરીઓનું સન્માન",[("પૂજ્ય ",0),("બાપુશ્રીના હાથે",1)])
    K(63.9,65.95,"સંમેલનનો હેતુ",[("સ્પષ્ટ ",0),("અને સીધો",1)]);K(66.2,67.65,"વ્યસનમુક્ત યુવાનો",[("પહેલો ",0),("હેતુ",1)]);K(67.75,70.1,"કુરિવાજો દૂર થાય",[("બીજો ",0),("હેતુ",1)])
    K(70.4,73.95,"શૈલેન્દ્રસિંહ જાડેજા",[("સંગઠનના ",0),("કચ્છ જિલ્લા પ્રમુખ",1)]);K(74.2,78.0,"લક્ષ્ય: આખું કચ્છ",[("દરેક ",0),("તાલુકો અને શહેર",1)])
    K(78.35,80.6,"લડાઈ કોની સામે?",[("આ ",0),("દીકરીઓની",1)]);K(80.9,82.2,"માણસ સામે નહીં",[("કોઈ પણ ",0),("માણસ",1)]);K(82.4,84.3,"દહેજ સામે!",[("દૂષણ ",0),("સામે લડાઈ",1)]);K(84.55,86.2,"ગંભીર સવાલ",[("હવે ",0),("તમને",1)]);K(91.9,92.8,"કોમેન્ટમાં લખજો",[("તમારો ",0),("જવાબ શું?",1)])
    S_=[States(T,two("કાયદો ફાઈલમાં!","📁","દહેજ મંડપમાં!","💰"),[v(58.6),v(61.4)],v(63.7)),States(T,two("દીકરી આપવી?","🏠","જાન પાછી વાળવી?","🐎"),[v(86.5),v(89.35)],v(91.75))]
RT=[]
SC=[("MAP",0,1,0,v(18.45)),("p7",0,1,v(18.45),v(20.6),(1.0,.5,.5)),("p8",0,1,v(20.6),v(23.7),(1.0,.5,.5)),("pB",0,1,v(23.7),v(26.25),(1.0,.5,.33)),(3,12.0,1,v(26.25),v(28.85),(1.0,.5,.5)),(1,23.4,1,v(28.85),v(31.65),(1.0,.5,.5)),("C2",0,1,v(31.65),v(33.8)),("p6",0,1,v(33.8),v(38.1),(1.15,.42,.6)),
("ZERO",0,1,v(38.1),v(44.35)),("LIST",0,1,v(44.35),v(47.15)),("STAT",0,1,v(47.15),v(58.4)),("BL",0,1,v(58.4),v(63.75)),(3,2.6,1,v(63.75),v(67.7),(1.0,.5,.5)),("p8",0,1,v(67.7),v(70.2),(1.15,.6,.6)),("pB",0,1,v(70.2),v(74.02),(1.75,.70,.625)),("p9",0,1,v(74.02),v(78.15),(1.0,.5,.4)),
(1,10.2,1,v(78.15),v(80.7),(1.0,.5,.5)),(1,24.6,1,v(80.7),v(82.3),(1.1,.5,.5)),(1,36.8,1,v(82.3),v(84.4),(1.2,.62,.5)),("C2",16.5,1,v(84.4),v(86.35)),("BL",0,1,v(86.35),v(91.8)),(3,12.6,1,v(91.8),v(92.9),(1.0,.5,.5)),("p7",0,1,v(92.9),END+.03,(1.0,.5,.55))]
def gscene(k,t,a,b,s):
    if k=="MAP": return ms.frame(t,a,b)
    if k=="BL": return BL.copy()
    u=t-a
    if k=="C2":
        fr=np.full((H,W,3),255,np.uint8)
        for i,(o,cx) in enumerate(((0.3,.55),(17.2,.5))):
            f=(CL[2] if i==0 else C2B).at(s[1]*.0+o+(4 if s[1] else 0)*(1 if i else 0)+(29.2 if s[1] and i==0 else 0)+u);h,w=f.shape[:2];cw=w;ch=cw*1080/954;yy=int(min(h-ch,max(0,h*.42-ch/2)));p=cv2.resize(f[yy:yy+int(ch)],(954,1080),interpolation=cv2.INTER_CUBIC);p=cv2.addWeighted(p,1.4,cv2.GaussianBlur(p,(0,0),3),-.4,0);fr[:,i*966:i*966+954]=p
        return fr
    fr=GB.copy()
    def cen(im,y,op=1.,dx=0): T.blit(fr,im,960-im.shape[1]//2+dx,y,op)
    if k=="ZERO":
        i=ease((u-.1)/.35);cen(TEM,60+int((1-i)*60),i);w=v(40.3);cen(Z0,395,ease((t-w)/.2));cen(Z1 if t<v(42.75) else Z2,770,ease((t-w-.35)/.3));cen(ZS,905,ease((t-w-.5)/.3))
    elif k=="LIST":
        T.blit(fr,LT,320,40,ease(u/.3))
        for i,im in enumerate(TL):
            x=v(44.65)+i*.29;e=ease((t-x)/.22)
            if e>0: T.blit(fr,im,110+(i%4)*430,230+(i//4)*335+int((1-e)*70),e)
    else:
        if t<v(48.65): cen(MJ,360,ease(u/.2))
        elif t<v(55.98):
            cen(NT,170,ease((t-v(48.65))/.3));p=min(1,max(0,(t-v(53.4))/1.9));n=int(5737*(1-(1-p)**3))
            if t>=v(53.4): cen(num(5737 if p>=1 else n//37*37+n%7),300)
            else: cen(QM,300,ease((t-v(48.8))/.3))
            cen(NS,900,ease((t-v(49.2))/.3))
        else:
            cen(DY,40,ease((t-v(55.98))/.25));cen(D16,150,ease((t-v(57.1))/.2))
            for i in range(16): T.blit(fr,CN,170+(i%8)*200+(100-CN.shape[1]//2),535+(i//8)*215,ease((t-v(56.2)-i*.07)/.15))
    return fr
def raw(s,t):
    k=s[0];u=max(0,t-s[3])
    if isinstance(k,str): 
        if k in PH: z,cx,cy=s[5];return T.fit(PH[k],cx,cy,z*(1+.07*u/(s[4]-s[3])),0)
        return gscene(k,t,s[3],s[4],s)
    f=CL[k].at(s[1]+u*s[2]);z,cx,cy=s[5];q=T.fit(f,cx,cy,z*(1+(.0 if k==2 else .05)*u/(s[4]-s[3])),0);return mutef(q) if s in SA else q
def over(fr,part,t,s):
    G=t if part=="A" else AL+IN+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G)
    if not isinstance(s[0],str) or s[0] in PH: T.watermark(fr,G)
    if part=="A":
        T.blit(fr,HD,HX,HY)
        if V and t>2.5: i=ease((t-2.5)/.35);T.blit(fr,RP,0-(1-i)*800,470,i)
    else:
        a=v(92.95)
        if t>=a: i=ease((t-a)/.35);T.blit(fr,RP,30-(1-i)*900,30,i)
        elif s[0] in("LIST","ZERO"): T.blit(fr,LG_,36,30)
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
    if YT: QC=boxc(1000,170,40,530,"લડાઈ કોની સામે?",96,RED,"white",24);PL=boxc(860,118,60,1212,"જવાબ અહીં છે, દબાવો!",66,"white",RED,59)
    else: QC=boxc(1000,170,40,530,"કબરાઉનો પૂરો વીડિયો જુઓ",96,RED,"white",24);PL=boxc(960,124,60,1225,"YouTube પર: ભારત સેતુ ન્યૂઝ",66,"white",RED,59);BIO=boxc(760,96,160,1410,"લિંક અમારા બાયોમાં છે",54,DK,"white",20)
    exec(q[q.index("def tn():"):q.index("LG=T.ov")].replace("1_YouTube_Long_Thumbnail_Dhoraji_Kachro.jpg","1_YouTube_Long_Kabrau_Dahej_Virodh_Thumbnail.jpg"))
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
    cv2.imwrite(f"st_{MODE}.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));print(AL+IN,END,TOT);sys.exit()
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
mu=load(jb.R+"assets/music/josh_dhol_beat_75s.mp3");mu=np.concatenate([mu[:int(74*SR)]]*2);mu*=.035/np.sqrt((mu**2).mean())
def bg(T): return fade(mu[:int(T*SR)],.2,.6)
if V: put(vs(0,6.95),0);put(vs(*VE),QE+.1);put(bg(TOT),0);hook();put(S["whoosh"],QE,.8);put(S["whoosh"],QE+.65,.6);put(S["ding"],QE+1.15,.9)
else:
    O=AL+IN;IR=jb.R+"assets/brand/BharatSetu_RedIntro_16x9.mp4";put(vs(0,8.6),0);put(bg(AL),0);hook();put(load(IR),AL);put(vs(B0,BE),O);put(bg(TOT-O),O);put(load(jb.R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
    for i,(a,_,_) in enumerate(L): put(S["whoosh"],O+a,.8);put(S["stamp" if i in(6,15) else "ding"],O+a+.25,.8)
    for w_ in S_:
        for x in w_.times: put(S["whoosh"],O+x,.7);put(S["ding"],O+x+.1,.45)
    for x,n in((40.3,"stamp"),(47.2,"boom"),(55.25,"boom"),(57.1,"stamp")): put(S[n],O+v(x),.9)
    for i in range(8): put(S["ding"],O+v(44.65)+i*.29,.35)
    for x in(38.1,44.35,48.65,55.98,92.95): put(S["whoosh"],O+v(x),.7)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix_{MODE}.wav"],input=M.tobytes())
out={"169":"1_YouTube_Long_Kabrau_Dahej_Virodh_16x9.mp4","yt":"2_YouTube_Short_Kabrau_Dahej_Virodh_9x16.mp4","ig":"3_Instagram_Kabrau_Dahej_Virodh_9x16.mp4"}[MODE]
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","3.6M" if not V else "8M","-bufsize","12M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SA,"A",w)
if V:
    for q in range(int(EL*FPS)): w(endf(q/FPS))
else:
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",IR,"-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout);play(SC,"C",w);E_=endcard()
    for _ in range(int(5.3*FPS)): w(E_)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
