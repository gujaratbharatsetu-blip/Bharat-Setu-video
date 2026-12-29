# Amreli Congress 142nd foundation day, long 16:9: python3 k.py 169 [preview seconds]
import sys;MODE=sys.argv[1];ST=[float(x) for x in sys.argv[2:]]
import logo0;logo0.mk(.8)
import jb,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
from gfx import *
import gfx
from sc import *
import repcard
V=False;T=Theme(V,"અમરેલી, જિ. અમરેલી");W,H=T.W,T.H;C=T.card
AL,IN=7.0,4.3
BA,BB=63.65,77.3
PC=[("voice",7.10,33.6,.1),("b1",BA,BB,.1),("voice",33.68,88.2,.15)]
OF=[];_x=0
for p in PC: OF.append(_x);_x+=p[2]-p[1]+p[3]
END=_x;TOT=AL+IN+END+5.3
def v(x):
    for p,o in zip(PC,OF):
        if p[0]=="voice" and p[1]<=x<=p[2]: return o+x-p[1]
    raise ValueError(x)
b1=lambda x:OF[1]+x-BA
rp=lambda x:v(85.1)+x
class Clip:
    def __init__(s,n): s.p,s.i,s.c=f"v{n}.mp4",-1,None
    def at(s,t):
        n=max(0,int(t*30+.01))
        if s.c is None or n<s.i or n>s.i+90: s.c=cv2.VideoCapture(s.p);s.c.set(cv2.CAP_PROP_POS_FRAMES,n);s.i=n-1
        while s.i<n:
            ok,f=s.c.read();s.i+=1
            if ok:s.f=f
        return s.f
def mutef(q): return cv2.addWeighted(q,.72,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.28,-3)
bgr=lambda im:np.array(im.convert("RGB"))[...,::-1].copy()
def tag(t):
    f=F(38 if V else 32,0);w=int(tl(t,f))+40;l=Image.new("RGBA",(w,62));d=ImageDraw.Draw(l);d.rounded_rectangle((0,0,w-1,61),10,fill=(20,20,26,205));d.text((w/2,33),t,font=f,fill="white",anchor="mm");return np.array(l)
LG_=tag("ગ્રાફિક્સ")
def head():
    a,b="અમરેલી","તા. અમરેલી, જિ. અમરેલી";f,g=F(100),F(38,0);w=int(max(tl(a,f),tl(b,g)))+70;h=160;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
def ticks(items):
    w,rh,hh=1000,72,92;h=hh+rh*len(items)+16;out=[]
    for k in range(len(items)+1):
        im,d,p=base(w,h);d.rounded_rectangle((p,p,p+w,p+hh),22,fill=RED);d.rectangle((p,p+50,p+w,p+hh),fill=RED);d.text((p+w/2,p+hh/2+3),"આગેવાનોએ કાર્યકરોને કહ્યું",font=F(52),fill="white",anchor="mm")
        for i,t in enumerate(items):
            y=p+hh+8+i*rh+rh/2;hot=i==k-1
            if i<k: d.ellipse((p+30,y-22,p+74,y+22),fill=RED if hot else (120,122,130));d.text((p+52,y+2),str(i+1),font=F(30),fill="white",anchor="mm");d.text((p+100,y+3),t,font=F(46,0),fill=RED if hot else DK,anchor="lm")
            else: d.ellipse((p+30,y-22,p+74,y+22),outline=(205,206,212),width=4)
        out.append(im)
    return out


HD=head();HX,HY=6,0
CL={n:Clip(n) for n in("b","g","n","r")}
IM={f"p{i}":cv2.imread(f"p{i}.jpg") for i in range(1,7)}
SH=SC_(T)
LA=[(0,3.3,C("ખુરશીઓની થપ્પી!",[("અમરેલી કોંગ્રેસની ",0),("ઓફિસમાં",1)])),(3.45,5.65,C("એ ખુરશી ક્યાં ગઈ?",[("જે ખુરશી ",0),("જોઈએ છે",1)])),(5.75,AL+1,C("જવાબ અંદર છે!",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
CH_=(4.0,.068,.75)
SA=[("p3",0,1,0,3.35,(2.6,.06,.86)),("p1",0,1,3.35,5.7,(1.55,.82,.42)),("r",.3,1,5.7,AL,(1.05,.5,.5))]
L=[]
def K(a,b,*x): L.append((a,b,C(*x)))
def KV(a,b,*x): K(v(a),v(b),*x)
gfx.MapScene.PIN=(681,746);ms=MapScene(T)
KV(7.3,9.6,"અમરેલી",[("28 ડિસેમ્બર, સવારે ",0),("9 વાગ્યે",1)]);KV(11.7,15.2,"142મો સ્થાપના દિવસ",[("ભારતીય રાષ્ટ્રીય ",0),("કોંગ્રેસ",1)]);KV(15.35,17.45,"સેવાદળનો પણ દિવસ",[("બે ઉજવણી ",0),("એકસાથે",1)])
KV(17.7,20.95,"કોનું આયોજન?",[("અમરેલી શહેર અને તાલુકા ",0),("કોંગ્રેસ સમિતિ",1)]);KV(21.1,22.2,"ધ્વજવંદન",[("કોંગ્રેસ કાર્યાલય, ",0),("અમરેલી",1)]);KV(22.3,23.6,"વંદે માતરમ",[("સૌએ ",0),("સાથે ગાયું",1)]);KV(23.75,26.05,"મુઠ્ઠી ઊંચી!",[("અને ",0),("નારા લાગ્યા",1)])
for a,b,n in((26.2,27.05,"મહાત્મા ગાંધી"),(27.12,28.15,"સરદાર પટેલ"),(28.25,29.05,"જવાહરલાલ નહેરુ"),(29.15,30.4,"દાદાભાઈ નવરોજી"),(30.5,31.35,"ઇન્દિરા ગાંધી"),(31.45,33.5,"રાજીવ ગાંધી")): KV(a,b,n,[("ભાવપૂર્વક ",0),("સ્મરણ",1)])
K(b1(BA+.3),b1(BB-.1),"કોંગ્રેસ આગેવાન",[("કાર્યક્રમમાં ",0),("શું બોલ્યા? સાંભળો",1)])
KV(41.75,42.8,"વાત સાચી!",[("પણ એક ",0),("સવાલ છે",1)]);KV(42.95,45.2,"પાયો હલ્યો ક્યારે?",[("એ પણ ",0),("જોઈ લઈએ",1)])
KV(52.15,54.7,"થપ્પી અકબંધ!",[("ઓફિસની ",0),("ખુરશીઓ",1)]);KV(54.9,57.7,"ખુરશીઓ સરકી ગઈ!",[("વિધાનસભાની ",0),("હાથમાંથી",1)])
KV(64.0,66.1,"બહુ મલકાશો નહીં!",[("ભાજપને પણ ",0),("સવાલ છે",1)]);KV(74.6,75.9,"સવાલ બંનેને!",[("કોંગ્રેસ અને ",0),("સરકાર",1)])
KV(76.1,78.7,"ગામડાં સુધી પહોંચશે?",[("કોંગ્રેસનો ",0),("આ જોશ",1)]);KV(78.85,81.55,"કે ઓફિસમાં જ રહેશે?",[("આવતા ",0),("સ્થાપના દિવસ સુધી",1)]);KV(81.9,85.0,"ચૂંટણી પહેલાં કે પછી?",[("સરકાર જવાબ ",0),("ક્યારે આપશે?",1)]);KV(85.3,88.1,"સાચો અવાજ કોણ?",[("અમરેલીનો જવાબ ",0),("કોમેન્ટમાં લખો",1)])
S_=[States(T,ticks(["જનતાના પ્રશ્નોને વાચા આપો","ખેડૂતો માટે લડો","સંગઠનને પાયાથી મજબૂત કરો"]),[v(34.0),v(35.65),v(37.8),v(39.4)],v(41.5))]
F_=(1.03,.5,.5)
SC=[("MAP",0,1,0,v(9.72),None),("p4",0,1,v(9.72),v(15.2),(1.0,.5,.4)),("g",24.0,1,v(15.2),v(17.5),F_),("p6",0,1,v(17.5),v(21.0),(1.0,.5,.6)),("p6",0,1,v(21.0),v(22.2),(1.7,.5,.45)),("g",5.0,1,v(22.2),v(23.65),F_),("n",.2,1,v(23.65),v(26.12),F_),("WALL",0,1,v(26.12),b1(BA),None),
("b",BA,1,b1(BA),v(33.68),(1.06,.5,.5)),("p2",0,1,v(33.68),v(41.6),(1.0,.5,.5)),("p5",0,1,v(41.6),v(42.9),(1.2,.75,.4)),("SHAKE",0,1,v(42.9),v(45.35),None),("S17",0,1,v(45.35),v(49.6),None),("S22",0,1,v(49.6),v(52.0),None),("p3",0,1,v(52.0),v(54.8),(2.4,.06,.9)),("SLIP",0,1,v(54.8),v(57.85),None),("PROV",0,1,v(57.85),v(63.85),None),
("SMIRK",0,1,v(63.85),v(66.25),None),("BJP",0,1,v(66.25),v(70.08),None),("RC",0,1,v(70.08),v(74.48),None),("p2",0,1,v(74.48),v(76.0),(1.15,.5,.45)),("p1",0,1,v(76.0),v(78.75),(1.12,.7,.4)),("p3",0,1,v(78.75),v(81.7),(1.02,.5,.5)),("GOV",0,1,v(81.7),v(85.1),None),("g",50.0,1,v(85.1),END+.03,F_)]
WP=[(26.12,.492,.170),(27.1,.387,.155),(28.2,.657,.175),(29.1,.52,.17),(30.45,.270,.145),(31.4,.52,.17)]
def wall(t):
    x=t+7.10+.28;i=max([k for k,p in enumerate(WP) if x>=p[0]] or [0]);z=[4.2,4.2,4.2,2.0,4.2,1.7];a=WP[max(0,i-1)];b=WP[i];q=ease((x-b[0])/.45) if i else 1;m=lambda j:a[j]+(b[j]-a[j])*q;zz=z[max(0,i-1)]+(z[i]-z[max(0,i-1)])*q
    return T.fit(IM["p6"],m(1),m(2)+.0+.12/zz,zz*(1+.012*(x-b[0])),0)
def raw(s,t):
    k=s[0];u=max(0,t-s[3]);D=s[4]-s[3]
    if k in IM: z,cx,cy=s[5];q=T.fit(IM[k],cx,cy,z*(1+.07*u/D),0);return mutef(q) if s in SA else q
    if k=="SHAKE": a=9*max(0,1-u/D);return T.fit(IM["p4"],.5+a*.0012*np.sin(u*41),.4+a*.002*np.sin(u*53),1.1,0)
    if k.isupper():
        r=lambda x:v(x)-s[3]
        return dict(MAP=lambda:ms.frame(t,s[3],s[4]),WALL=lambda:wall(t),S17=lambda:SH.seats(u,"inc",r(47.4),.2),S22=lambda:SH.gone(u,r(51.2)),SLIP=lambda:SH.slip(u,D),PROV=lambda:SH.prov(u,r(60.65)),SMIRK=lambda:SH.gov(u,D,sm=1),BJP=lambda:SH.seats(u,"bjp",r(68.4),.2),RC=lambda:SH.gov(u,D,rep=r(73.0)),GOV=lambda:SH.gov(u,D))[k]()
    f=CL[k].at(s[1]+u*s[2]);z,cx,cy=s[5];q=T.fit(f,cx,cy,z*(1+.05*u/D),0);return mutef(q) if s in SA else q
RP=np.array(repcard.rep());GF={"S17","S22","SLIP","PROV","BJP","RC","SMIRK"}
def wmark(fr,g,b=0):
    P=[(660,24),(1080,96),(660,96),(1080,24)];P=P;k=g%5;x,y=P[int(g//5)%4];T.blit(fr,T.wm,x,y,.8*min(1,k/.4,(5-k)/.4))
def over(fr,part,t,s):
    G=t if part=="A" else AL+IN+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G)
    if s[0] in GF: T.blit(fr,LG_,20,930)
    elif s[0] in("b","g","n","r"): T.blit(fr,T.wm,1180,944,.75)
    if part=="A": T.blit(fr,HD,HX,HY)
    T.cards(fr,LA if part=="A" else L,t)
    if part=="C":
        for q in S_: q.draw(fr,t)
        if t>=rp(-.1): i=ease((t-rp(-.1))/.35);T.blit(fr,RP,20-700*(1-i),30,i)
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
bg=lambda T:fade(bed(T,.05),.2,.6)  # the usual news bed; the owner disliked the dhol beat here
O=AL+IN;IR=jb.R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"
put(vs(0,6.98),0);put(bg(AL),0);put(S["boom"],0)
for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.2,.8)
put(load(IR),AL);src=dict(voice=vo)
rms=lambda x:np.sqrt((x[np.abs(x).max(1)>.02]**2).mean());rv=rms(vo)
for p,o in zip(PC,OF):
    if p[0][0]=="b": x=load("/mnt/user-data/uploads/1000315194.mp4",p[1],p[2],jb.BITE_AF);x=x*min(3,rv/rms(x))
    else: x=src[p[0]][int(p[1]*SR):int(p[2]*SR)]
    put(fade(x,.02,.05),O+o)
q=bg(TOT-O);t_=np.arange(len(q))/SR;g=1-.85*np.clip((t_-OF[1]+.3)/.3,0,1)*np.clip((OF[2]+.3-t_)/.3,0,1)
put(q*g[:,None],O);put(load(jb.R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
quiet=(v(26.1),v(33.55))
for a,_,_ in L:
    if quiet[0]<=a<=quiet[1]: continue
    put(S["whoosh"],O+a,.7);put(S["ding"],O+a+.25,.6)
for z_ in S_:
    for x in z_.times: put(S["whoosh"],O+x,.7);put(S["ding"],O+x+.1,.45)
for x,n in [(47.4+.2*i,"ding") for i in range(5)]+[(68.4+.2*i,"ding") for i in range(5)]+[(42.95,"boom"),(45.35,"whoosh"),(49.85,"whoosh"),(51.2,"stamp"),(51.25,"boing"),(55.1,"whoosh"),(56.4,"boing"),(57.9,"whoosh"),(60.65,"whoosh"),(63.4,"boing"),(63.9,"whoosh"),(66.3,"whoosh"),(70.2,"whoosh"),(73.0,"boom"),(81.8,"whoosh"),(85.1,"whoosh")]: put(S[n],O+v(x),.9)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix_169.wav"],input=M.tobytes())
import os
if os.environ.get("AUDIO"): sys.exit()
out="1_YouTube_Long_Amreli_Congress_Khurshi_16x9.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","5M","-bufsize","12M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SA,"A",w)
e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",IR,"-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout);play(SC,"C",w);E_=endcard()
for _ in range(int(5.3*FPS)): w(E_)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
