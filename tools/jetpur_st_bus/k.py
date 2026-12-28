# Jetpur ST bus accident, long 16:9: python3 k.py 169 [preview seconds]
import sys;MODE=sys.argv[1];ST=[float(x) for x in sys.argv[2:]]
import logo0;logo0.mk(.8)
import jb,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
from gfx import *
import gfx
from sc import *
import repcard
V=False;T=Theme(V,"જેતપુર, જિ. રાજકોટ | રાજકોટ-સોમનાથ હાઈવે");W,H=T.W,T.H;C=T.card
AL,IN=10.55,4.3
BA,BB=20.0,30.2
PC=[("voice",10.9,31.3,.15),("b1",BA,BB,.15),("voice",31.68,89.95,0)]
OF=[];_x=0
for p in PC: OF.append(_x);_x+=p[2]-p[1]+p[3]
END=_x;TOT=AL+IN+END+5.3
def v(x):
    for p,o in zip(PC,OF):
        if p[0]=="voice" and p[1]<=x<=p[2]: return o+x-p[1]
    raise ValueError(x)
b1=lambda x:OF[1]+x-PC[1][1]
class Clip:
    def __init__(s,n): s.p,s.i,s.c=f"v{n}.mp4",-1,None
    def at(s,t):
        n=max(0,int(t*30+.01))
        if s.c is None or n<s.i or n>s.i+90: s.c=cv2.VideoCapture(s.p);s.c.set(cv2.CAP_PROP_POS_FRAMES,n);s.i=n-1
        while s.i<n:
            ok,f=s.c.read();s.i+=1
            if ok:s.f=f
        return s.f
CL={n:Clip(n) for n in(166,168,169,170,171,172,175,176,178,179,180,197,199,201,202)}
WP=[(60,330),(60,600)]
def wmk(fr,t):
    k=t%5;x,y=WP[int(t//5)%2];T.blit(fr,T.wm,x,y,.8*min(1,k/.4,(5-k)/.4))
def mutef(q): return cv2.addWeighted(q,.72,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.28,-3)
bgr=lambda im:np.array(im.convert("RGB"))[...,::-1].copy()
def lab(t):
    f=F(38 if V else 32,0);w=int(tl(t,f))+40;l=Image.new("RGBA",(w,62));d=ImageDraw.Draw(l);d.rounded_rectangle((0,0,w-1,61),10,fill=(20,20,26,205));d.text((w/2,33),t,font=f,fill="white",anchor="mm");return np.array(l)
LG_=lab("ગ્રાફિક્સ")
def head():
    a,b="જેતપુર","જિલ્લો રાજકોટ";f,g=F(118),F(46,0);w=int(max(tl(a,f),tl(b,g)))+90;h=186;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
HD=head();HX,HY=6,0
LA=[(0,3.3,C("14 મુસાફર, દોડતી બસ!",[("ને સામે ",0),("ટેમ્પો!",1)])),(3.6,7.5,C("કારણ ચોંકાવશે!",[("ડ્રાઈવરે ",0),("જે કહ્યું...",1)])),(7.75,8.55,C("વાંક કોનો?",[("જેતપુર ",0),("હાઈવે",1)])),(8.8,AL+1,C("જવાબ અંદર છે!",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
F_=(1.12,.48,.42)
BF=(1.12,.49,.5);SD=(1.0,.5,.5);DR=(1.05,.5,.5)
SA=[(171,.2,.8,0,2.15,SD),(168,2,1,2.15,3.45,(1.1,.45,.45)),(166,29,1,3.45,5.6,DR),(172,1,1,5.6,7.6,SD),(175,3,1,7.6,AL,BF)]
L=[]
def K(a,b,*x): L.append((a,b,C(*x)))
def KV(a,b,*x): K(v(a),v(b),*x)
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
gfx.MapScene.PIN=(550,711);ms=MapScene(T);Z=Sc(T,ms)
def KS(q):
    for a,b,h,g,r in q: KV(a,b,h,[(g+" ",0),(r,1)])
KS([(11.0,12.35,"રાજકોટ-સોમનાથ હાઈવે","અકસ્માતનો","બનાવ"),(12.5,14.5,"જેતપુર નજીક","ધવલ સ્કૂલ","સામે"),(18.05,19.4,"ધડાકાભેર ટક્કર!","એસ.ટી. બસ અને","આઈસર ટેમ્પો"),(25.2,27.7,"હોસ્પિટલ ખસેડાયા","જેતપુરની","સરકારી હોસ્પિટલ"),(28.05,29.2,"બસ અથડાઈ કેમ?","સવાલ","મોટો છે"),(29.45,31.28,"સાંભળો ડ્રાઈવરને","એસ.ટી. બસના ડ્રાઈવર","કિરણકુમાર"),
(31.72,33.0,"બ્રેક ફેલ!","ડ્રાઈવરનું","કહેવું છે"),(33.2,34.4,"આ ડ્રાઈવરની વાત","હજી","સાબિત નથી"),(34.6,36.9,"પોલીસ તપાસ ચાલુ","સાચું કારણ","બહાર આવશે"),(37.4,40.2,"કહેવત બદલવી પડશે!","જો આ વાત","સાચી હોય તો"),(40.5,42.35,"વાર્યા ન વળે...","એ","હાર્યા વળે"),(48.9,52.2,"ભાડાને બ્રેક ક્યાં?","ભાડું વધારવામાં","સરકાર નૉન-સ્ટોપ"),(85.7,89.9,"કોમેન્ટમાં લખજો!","તમારો જવાબ","શું છે?")])
K(b1(BA+.3),b1(24.4),"કિરણકુમાર",[("એસ.ટી. બસના ",0),("ડ્રાઈવર",1)]);K(b1(24.7),b1(BB-.05),"બ્રેક ફેલ થવાથી?",[("અકસ્માતનું કારણ, ",0),("ડ્રાઈવરનું કથન",1)])
S_=[States(T,two("બ્રેકે ન રોકાય","🛑","ટેમ્પે રોકાય!","🚚"),[v(42.7),v(44.55)],v(45.95)),States(T,two("બ્રેક ફેલ?","🛑","ચેકિંગ ફેલ?","📋"),[v(83.4),v(84.4)],v(85.6))]
SC=[("MAP",0,1,0,v(14.62),None),("RT",0,1,v(14.62),v(18.0),2.5),(171,.4,1,v(18.0),v(19.45),SD),("ST",0,1,v(19.45),v(25.1),(21.6-19.45,22.6-19.45,23.5-19.45)),(197,0,.45,v(25.1),v(26.4),SD),(201,1,1,v(26.4),v(27.9),SD),(175,1,1,v(27.9),v(29.35),BF),(166,13.5,1,v(29.35),v(31.3)+.1,DR),(166,BA-.05,1,v(31.3)+.1,v(31.68)-.05,DR),
(175,5,1,v(31.68)-.05,v(33.08),(1.35,.49,.55)),(176,.05,.65,v(33.08),v(36.95),SD) if 0 else (180,.2,.7,v(33.08),v(36.95),(1.0,.4,.5)),(172,.3,1,v(36.95),v(40.35),SD),(178,.5,1,v(40.35),v(42.5),SD),(168,1,1,v(42.5),v(45.95),(1.0,.5,.45)),("FA",0,1,v(45.95),v(48.72),47.75-45.95),(178,2.2,1,v(48.72),v(52.3),(1.12,.55,.42)),("SO",0,1,v(52.3),v(58.35),55.4-52.3),
("PA",0,1,v(58.35),v(72.85),(61.45-58.35,64.8-58.35,67.2-58.35)),("AS",0,1,v(72.85),v(77.95),76.7-72.85),("CH",0,1,v(77.95),v(83.35),80.8-77.95),(175,1,1,v(83.35),v(86.7),BF),(171,.3,.9,v(86.7),END+.03,SD)]
def raw(s,t):
    k=s[0];u=max(0,t-s[3]);D=s[4]-s[3]
    if isinstance(k,str): return dict(MAP=lambda:ms.frame(t,s[3],s[4]),RT=lambda:Z.route(u,s[5]),ST=lambda:Z.seats(u,*s[5]),FA=lambda:Z.fare(u,s[5]),SO=lambda:Z.song(u,s[5]),PA=lambda:Z.past(u,s[5]),AS=lambda:Z.ask(u,s[5]),CH=lambda:Z.check(u,s[5]))[k]()
    f=CL[k].at(s[1]+u*s[2]);z,cx,cy=s[5];q=T.fit(f,cx,cy,z*(1+.05*u/D),0);return mutef(q) if s in SA else q
RP=np.array(repcard.rep());GF={"RT"}
def over(fr,part,t,s):
    G_=t if part=="A" else AL+IN+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G_)
    if s[0] in GF: T.blit(fr,LG_,20,20 if part=="C" else 250)
    elif not isinstance(s[0],str): wmk(fr,G_)
    if part=="A": T.blit(fr,HD,HX,HY)
    T.cards(fr,LA if part=="A" else L,t)
    if part=="C":
        for q in S_: q.draw(fr,t)
        if t>=v(86.75): i=ease((t-v(86.75))/.35);T.blit(fr,RP,20-600*(1-i),30,i)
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
put(vs(0,10.45),0);put(bg(AL),0);put(S["boom"],0)
for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.2,.8)
put(S["boom"],2.2);put(S["boom"],7.7)
put(load(IR),AL);src=dict(voice=vo)
bsrc="/mnt/user-data/uploads/901359df-1000314166.mp4"
rms=lambda x:np.sqrt((x[np.abs(x).max(1)>.02]**2).mean());rv=rms(vo)
for p,o in zip(PC,OF):
    if p[0][0]=="b": x=load(bsrc,p[1],p[2],jb.BITE_AF);x=x*min(3,rv/rms(x))
    else: x=src[p[0]][int(p[1]*SR):int(p[2]*SR)]
    put(fade(x,.02,.05),O+o)
q=bg(TOT-O);t_=np.arange(len(q))/SR;g=np.ones(len(q),np.float32)
for i in(1,): g*=1-.85*np.clip((t_-OF[i]+.3)/.3,0,1)*np.clip((OF[i+1]+.3-t_)/.3,0,1)
put(q*g[:,None],O);put(load(jb.R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
for a,_,_ in L: put(S["whoosh"],O+a,.7);put(S["ding"],O+a+.25,.6)
for w_ in S_:
    for x in w_.times: put(S["whoosh"],O+x,.7);put(S["ding"],O+x+.1,.45)
for x,n in((17.1,"boom"),(18.05,"boom"),(21.6,"stamp"),(22.6,"stamp"),(23.5,"boom"),(31.75,"boom"),(44.6,"boing"),(47.75,"stamp"),(55.4,"whoosh"),(61.45,"whoosh"),(64.8,"whoosh"),(67.2,"whoosh"),(72.9,"whoosh"),(76.7,"boom"),(80.85,"stamp"),(84.4,"stamp")): put(S[n],O+v(x),.9)
for i in range(3): put(S["ding"],O+v(78.85)+i*.35,.35)
for i in range(12): put(S["kick"],O+v(52.4)+i*.5,.7)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix_169.wav"],input=M.tobytes())
import os
if os.environ.get("AUDIO"): sys.exit()
out="1_YouTube_Long_Jetpur_ST_Bus_Akasmat_16x9.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","3.6M" if not V else "8M","-bufsize","12M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SA,"A",w)
e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",IR,"-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout);play(SC,"C",w);E_=endcard()
for _ in range(int(5.3*FPS)): w(E_)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
