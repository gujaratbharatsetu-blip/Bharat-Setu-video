import sys;MODE=sys.argv[1];ST=[float(x) for x in sys.argv[2:]]
import jb,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
def logo0(w):
    l=Image.open(jb.R+"assets/brand/bharat_setu_logo.png").convert("RGBA");l=l.crop(l.getbbox());w=int(w*.80);l=l.resize((w,int(l.height*w/l.width)),Image.LANCZOS)
    im=Image.new("RGBA",(l.width+30,l.height+30));s=Image.new("RGBA",im.size);s.paste((0,0,0,150),(15,18),l.getchannel("A"));im=s.filter(ImageFilter.GaussianBlur(7));im.alpha_composite(l,(15,15));return [np.array(im)]
jb.santa=logo0
from gfx import *
import gfx
from sc import *
V=False;T=Theme(V,"બગદાણા, તા. મહુવા, જિ. ભાવનગર");W,H=T.W,T.H;C=T.card
AL,IN=10.2,4.3;B0,BE=10.5,99.68
v=lambda x:x-B0
END=v(BE);TOT=AL+IN+END+5.3
class Clip:
    def __init__(s,n): s.p,s.i,s.c=f"v{n}.mp4",-1,None
    def at(s,t):
        n=max(0,int(t*30+.01))
        if s.c is None or n<s.i or n>s.i+90: s.c=cv2.VideoCapture(s.p);s.c.set(cv2.CAP_PROP_POS_FRAMES,n);s.i=n-1
        while s.i<n:
            ok,f=s.c.read();s.i+=1
            if ok:s.f=f
        return s.f
CL={n:Clip(n) for n in(799,802,805,806,831,832,835,836,841,842,843,"r1","r2","r3","r4")}
PH={"ps":cv2.imread("/mnt/user-data/uploads/350bd9bf-image.jpg")}
SH=Show(T)
def mutef(q): return cv2.addWeighted(q,.72,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.28,-3)
bgr=lambda im:np.array(im.convert("RGB"))[...,::-1].copy()
def lab(t):
    f=F(38 if V else 32,0);w=int(tl(t,f))+40;l=Image.new("RGBA",(w,62));d=ImageDraw.Draw(l);d.rounded_rectangle((0,0,w-1,61),10,fill=(20,20,26,205));d.text((w/2,33),t,font=f,fill="white",anchor="mm");return np.array(l)
LG_=lab("ગ્રાફિક્સ");RL=lab("બગદાણા આસપાસના રસ્તા, 25 ડિસેમ્બર")
def head():
    a,b="બગદાણા","તા. મહુવા, જિ. ભાવનગર";f,g=F(100),F(38,0);w=int(max(tl(a,f),tl(b,g)))+70;h=160;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
HD=head();HX,HY=6,0
LA=[(0,1.6,C("ખાખીનો કાફલો!",[("આખું બગદાણા ",0),("જોતું રહ્યું",1)])),(1.8,3.4,C("લાખોની ભીડ!",[("બાપાના ધામમાં ",0),("મહોત્સવ",1)])),(3.6,4.65,C("પોલીસ તૈયાર!",[("પણ ",0),("વાત બીજી છે",1)])),(4.85,7.55,C("પાર્કિંગની માથાકૂટ!",[("આ જ ગામમાં ",0),("શું થયું?",1)])),(7.7,8.85,C("કોની બદલી?",[("એક માથાકૂટ, ",0),("એક બદલી",1)])),(9.0,AL+1,C("જવાબ અંદર છે!",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
LA[0]=(0,1.6,C("ખાખીનો કાફલો!",[("બગદાણા પહોંચી ",0),("ભાવનગર પોલીસ",1)]))
SA=[(836,1.8,1,0,1.75,(1.0,.5,.5)),(832,4.6,1,1.75,3.5,(1.0,.5,.5)),(832,6.8,.8,3.5,4.75,(1.35,.62,.45)),("PARK",0,1,4.75,8.9,None),(802,5.0,1,8.9,AL,(1.0,.5,.5))]
L=[]
def K(a,b,*x): L.append((v(a),v(b),C(*x)))
def tiles(it,hots=(),w=1640,h=250,z=52):
    n=len(it);cw=w/n;out=[]
    for k in range(1,n+1):
        im,d,p=base(w,h)
        for i,(e,a) in enumerate(it):
            x=p+cw*(i+.5);f=F(z)
            while tl(a,f)>cw-30: f=F(f.size-2)
            if i: d.line((p+cw*i,p+36,p+cw*i,p+h-36),fill=(214,215,220),width=4)
            if i<k: g=emoji(e,112);im.alpha_composite(g,(int(x-g.width/2),p+22));d.text((x,p+h-56),a,font=f,fill=RED if i==k-1 else DK,anchor="mm")
            else: d.text((x,p+h/2),"?",font=F(110),fill=(214,215,220),anchor="mm")
        out.append(im)
    return out
two=lambda *a:tiles(a,w=1240,z=60)
def rep():
    a,n,q="અહેવાલ","અબ્બાસ રવજાણી","મહુવા તાલુકા પત્રકાર";f,g,k=F(58,0),F(66),F(46,0);A=int(tl(a,f))+60;w=A+int(max(tl(n,g),tl(q,k)))+80;im,d,p=base(w,180);d.rounded_rectangle((p,p,p+A,p+180),22,fill=RED);d.rectangle((p+A-24,p,p+A,p+180),fill=RED);x=p+A+(w-A)/2
    d.text((p+A/2,p+94),a,font=f,fill="white",anchor="mm");d.text((x,p+66),n,font=g,fill=DK,anchor="mm");d.text((x,p+138),q,font=k,fill=RED,anchor="mm");return np.array(im)
gfx.MapScene.PIN=(833,810);ms=MapScene(T)
K(10.7,14.0,"યાત્રાધામ બગદાણા",[("તા. મહુવા, ",0),("જિ. ભાવનગર",1)]);K(14.25,18.3,"50મી પુણ્યતિથિ",[("પૂજ્ય બજરંગદાસ બાપાનો ",0),("અર્ધશતાબ્દી મહોત્સવ",1)]);K(18.55,20.4,"20 થી 25 જાન્યુઆરી",[("મહોત્સવની ",0),("તારીખ",1)]);K(20.75,22.05,"કોણ પહોંચ્યું?",[("તૈયારી ",0),("જોવા",1)])
K(28.95,31.4,"ઝાઝા હાથ રળિયામણા",[("જૂની ",0),("કહેવત",1)]);K(31.65,33.85,"ઝાઝી ખાખી રળિયામણી!",[("બગદાણાની ",0),("નવી કહેવત",1)])
K(39.75,41.0,"જોવું જ પડે!",[("કારણ કે ",0),("ભીડ લાખોની",1)]);K(42.2,45.1,"ભક્તોનો અંદાજ",[("1 આકૃતિ = 10 હજાર ભક્તો, ",0),("સ્ત્રોત: સંદેશ",1)]);K(45.35,47.6,"એક જ દિવસે!",[("મુખ્ય પુણ્યતિથિ, ",0),("સ્ત્રોત: સંદેશ",1)])
K(48.2,50.1,"પાર્કિંગવાળી વાત",[("હવે ",0),("જવાબ",1)]);K(50.35,53.1,"ગયા મહિને, બગદાણા",[("પાર્કિંગની ",0),("માથાકૂટ",1)]);K(53.3,57.1,"ગાળાગાળીના સમાચાર",[("કોન્સ્ટેબલ સામે આક્ષેપ, ",0),("સ્ત્રોત: Gujarat First, અકિલા",1)]);K(57.3,59.1,"સાથે 13 વર્ષની દીકરી",[("ભક્ત સાથે ",0),("હતી",1)]);K(59.4,60.65,"વિડિયો વાયરલ!",[("આખા ",0),("ગુજરાતમાં",1)]);K(60.85,61.7,"એસ.પી.એ શું કર્યું?",[("વિડિયો ",0),("જોયા પછી",1)]);K(61.85,63.3,"એસ.પી.ની કાર્યવાહી",[("કોન્સ્ટેબલની ",0),("તરત બદલી",1)])
L[-3]=(v(59.4),v(60.65),C("વિડિયો વાયરલ!",[("સોશિયલ ",0),("મીડિયા પર",1)]))
K(63.7,66.25,"પાર્કિંગ ભલે દોરો!",[("સાહેબ, ",0),("નકશામાં",1)]);K(66.55,68.85,"બે મીઠા બોલ!",[("સ્ટાફને એ પણ ",0),("શીખવજો",1)])
K(72.8,74.25,"તમે ક્યાં છો?",[("ગુજરાત ",0),("સરકાર",1)]);K(74.45,75.65,"પોલીસ પહોંચી ગઈ!",[("સમયસર ",0),("હાજર",1)]);K(75.8,77.9,"સમારકામ ક્યારે?",[("રસ્તાનું ",0),("શું થયું?",1)]);K(78.2,81.8,"રસ્તો બિસમાર",[("રોહિશાથી બગદાણા, ",0),("સ્ત્રોત: સંદેશ",1)])
K(87.75,88.55,"સીધો સવાલ",[("હવે ",0),("તંત્રને",1)]);K(94.05,95.1,"કોમેન્ટમાં લખજો!",[("તમે ",0),("શું માનો છો?",1)]);L.append((v(95.3),v(98.4),rep()))
S_=[States(T,tiles([("🚔","ભાવનગર એસ.પી."),("👮","ડીવાયએસપી રિમાબા ઝાલા"),("🏠","બગદાણા પી.આઈ."),("🤝","મહુવા પોલીસ સ્ટાફ")]),[v(22.4),v(23.8),v(25.7),v(27.2)],v(28.8)),
States(T,tiles([("🛡️","સુરક્ષા"),("🚦","ટ્રાફિક"),("🚗","પાર્કિંગ"),("🚰","યાત્રિક સુવિધા")]),[v(34.9),v(36.1),v(37.05),v(37.75)],v(39.6)),
States(T,two(("🚗","ગાડી: પાર્ક થઈ જશે"),("👅","જીભ: પાર્ક કરવી અઘરી!")),[v(69.2),v(70.7)],v(72.55)),
States(T,two(("🚦","ટ્રાફિક: પોલીસ"),("🕳️","ખાડા: કોણ?")),[v(84.4),v(86.05)],v(87.55)),
States(T,two(("🛣️","રસ્તો બનશે?"),("👮","ખાડામાં બંદોબસ્ત?")),[v(90.5),v(91.75)],v(93.9))]
F_=(1.0,.5,.5)
SC=[("MAP",0,1,0,v(14.1),None),(842,1.5,1,v(14.1),v(18.45),F_),(835,5.4,1,v(18.45),v(20.55),F_),(836,.2,1,v(20.55),v(22.15),F_),(832,1.5,1,v(22.15),v(28.8),F_),
(806,3.0,1,v(28.8),v(31.55),F_),("ps",0,1,v(31.55),v(33.95),(1.25,.45,.55)),(841,4.0,1,v(33.95),v(36.0),F_),(802,1.0,1,v(36.0),v(39.65),F_),(799,8.5,1,v(39.65),v(42.1),F_),("CROWD",0,1,v(42.1),v(47.75),None),
(802,.2,1,v(47.75),v(50.2),F_),("PARK",0,1,v(50.2),v(59.15),None),("VIRAL",0,1,v(59.15),v(61.77),None),("MOVE",0,1,v(61.77),v(63.45),None),
("ps",0,1,v(63.45),v(66.35),(2.5,.84,.62)),(799,11.0,.9,v(66.35),v(69.05),F_),(802,5.5,1,v(69.05),v(72.65),F_),
("CM",0,1,v(72.65),v(74.3),None),(836,2.6,1,v(74.3),v(75.7),F_),("r1",0,1,v(75.7),v(78.05),F_),("r4",0,.9,v(78.05),v(81.8),F_),("DAYS",0,1,v(81.8),v(84.2),None),("r2",0,.52,v(84.2),v(87.6),F_),
(831,6.0,1,v(87.6),v(88.6),F_),("r3",0,.9,v(88.6),v(91.6),F_),("r1",0,1,v(91.6),v(94.0),F_),(806,6.5,1,v(94.0),v(95.2),F_),(841,6.0,1,v(95.2),v(98.4),F_),(842,8.0,.9,v(98.4),END+.03,F_)]
def ring(fr,x,y,r,u):
    g=ease(u/.35);n=(int(r*(1.4-.4*g)),)*2
    for c,w in(((255,255,255),16),((28,14,200),9)): cv2.ellipse(fr,(int(x),int(y)),n,0,-90,-90+360*g,c,w,cv2.LINE_AA)
def raw(s,t):
    k=s[0];u=max(0,t-s[3])
    if k in PH:
        z,cx,cy=s[5];Z=z*(1+.06*u/(s[4]-s[3]));q=T.fit(PH[k],cx,cy,Z,0)
        if k=="num":
            h,w=PH[k].shape[:2];ch=h/Z;cw=ch*W/H;ox=np.clip(cx*w-cw/2,0,w-cw);oy=np.clip(cy*h-ch/2,0,h-ch)
            for i,(a,b) in enumerate(NP):
                if u>.25+.3*i: ring(q,(a-ox)*W/cw,(b-oy)*W/cw,78,u-.25-.3*i)
        return q
    if isinstance(k,str) and k[0]!="r":
        return dict(MAP=lambda:ms.frame(t,s[3],s[4]),PARK=lambda:SH.park(u,2.95 if s in SA else 99),VIRAL=lambda:SH.viral(u),MOVE=lambda:SH.move(u),CROWD=lambda:SH.crowd(u,45.35-42.1),DAYS=lambda:SH.days(u),CM=lambda:SH.cm(CL["r3"].at(.5+u),u))[k]()
    f=CL[k].at(s[1]+u*s[2]);z,cx,cy=s[5];q=T.fit(f,cx,cy,z*(1+.05*u/(s[4]-s[3])),0);return mutef(q) if s in SA else q
def over(fr,part,t,s):
    G=t if part=="A" else AL+IN+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G)
    if not isinstance(s[0],str) or s[0] in PH or s[0][0]=="r": T.watermark(fr,G)
    elif s[0] not in("MAP","CM"): T.blit(fr,LG_,20,20 if part=="C" else 250)
    if isinstance(s[0],str) and s[0][0]=="r": T.blit(fr,RL,20,20)
    if part=="A": T.blit(fr,HD,HX,HY)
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
S=sfx();t_=np.arange(int(1.1*SR))/SR;S["boom"]=st2(np.sin(2*np.pi*(48*t_+14*np.exp(-t_*9)))*np.exp(-t_*4)*.42)
t_=np.arange(int(.7*SR))/SR;S["boing"]=st2(np.sin(2*np.pi*(170*t_+(9*np.sin(2*np.pi*7*t_)*np.exp(-t_*4))))*np.exp(-t_*5)*.22);t_=np.arange(int(.16*SR))/SR;S["kick"]=st2(np.sin(2*np.pi*(50*t_+3*np.exp(-t_*40)))*np.exp(-t_*20)*.32)
M=np.zeros((int(TOT*SR),2),np.float32)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)])
mu=load(jb.R+"assets/music/lokdayro_instrumental_90s.mp3");mu=np.concatenate([mu[:int(74*SR)]]*2);mu*=.032/np.sqrt((mu**2).mean())
bg=lambda T:fade(mu[:int(T*SR)],.2,.6)
O=AL+IN;IR=jb.R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"
put(vs(0,10.12),0);put(bg(AL),0);put(S["boom"],0)
for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["boom" if a==4.85 else "ding"],a+.2,.8)
for i in range(5): put(S["kick"],5.8+i*.45,.8)
put(S["boing"],7.7,.9)
put(load(IR),AL);put(vs(B0,BE),O);put(bg(TOT-O),O);put(load(jb.R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
for a,_,_ in L:
    x=a+B0;q=14<x<18.5;put(S["whoosh"],O+a,.35 if q else .8);put(S["stamp" if 31.6<x<31.7 or 61.8<x<61.9 else "ding"],O+a+.25,.35 if q else .8)
for w_ in S_:
    for x in w_.times: put(S["whoosh"],O+x,.7);put(S["ding"],O+x+.1,.45)
dh=load(jb.R+"assets/music/josh_dhol_beat_75s.mp3");e_=np.abs(dh[:SR*20]).max(1);k0=int(np.argmax(e_>.5*e_.max()));dh=fade(dh[k0:k0+int(.75*SR)],.005,.3)*.45
put(dh,O+v(33.88));put(dh,O+v(72.15),.8)
for x,n in((51.0,"boing"),(56.0,"boing"),(62.68,"stamp"),(62.68,"boom"),(70.75,"boing"),(72.8,"boom"),(81.95,"stamp"),(86.1,"boing"),(45.4,"boom")): put(S[n],O+v(x),1.)
for i in range(8): put(S["ding"],O+v(42.2)+i*.13,.22)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix_169.wav"],input=M.tobytes())
out="1_YouTube_Long_Bagdana_Police_Bandobast_16x9.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","3.6M" if not V else "8M","-bufsize","12M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SA,"A",w)
e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",IR,"-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout);play(SC,"C",w);E_=endcard()
for _ in range(int(5.3*FPS)): w(E_)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
