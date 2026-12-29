# Jesawada (Garbada, Dahod) bogus doctor, long 16:9: python3 k.py 169 [preview seconds]
import sys;MODE=sys.argv[1];ST=[float(x) for x in sys.argv[2:]]
import logo0;logo0.mk(.8)
import jb,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
from gfx import *
import gfx
from sc import *
import repcard
V=False;T=Theme(V,"જેસાવાડા, જિ. દાહોદ");W,H=T.W,T.H;C=T.card

AL,IN=11.62,4.3
# the new law and police part (voice2.wav) replaces voice.wav 97.98-115.2; its times are written as 1000+t
PC=[("voice",12.05,97.95,.1),("voice2",0,46.88,.12),("voice",115.18,118.02,.06)]
OF=[];_x=0
for p in PC: OF.append(_x);_x+=p[2]-p[1]+p[3]
END=_x;TOT=AL+IN+END+5.3
def v(x): return OF[1]+x-1000 if x>=1000 else OF[2]+x-115.18 if x>=115 else x-12.05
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
def lab(t):
    f=F(38 if V else 32,0);w=int(tl(t,f))+40;l=Image.new("RGBA",(w,62));d=ImageDraw.Draw(l);d.rounded_rectangle((0,0,w-1,61),10,fill=(20,20,26,205));d.text((w/2,33),t,font=f,fill="white",anchor="mm");return np.array(l)
LG_=lab("ગ્રાફિક્સ")
def head():
    a,b="જેસાવાડા","તા. ગરબાડા, જિ. દાહોદ";f,g=F(100),F(38,0);w=int(max(tl(a,f),tl(b,g)))+70;h=160;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
HD=head();HX,HY=6,0
CL={n:Clip(n) for n in("cl","sog")}
IM={"sw":cv2.imread(jb.R+"assets/places/gandhinagar/swarnim_sankul_1.jpg"),"meet":cv2.imread("meet.jpg")}
SH=SC(T)
LA=[(0,3.8,C("બધું ડોક્ટરનું!",[("ખુરશી, ટેબલ, ",0),("દવાનો ઢગલો",1)])),(3.95,5.6,C("ડિગ્રી ગાયબ!",[("બસ, એ જ ",0),("નહોતી",1)])),(5.75,8.35,C("દંડ કેટલો?",[("પકડાયો તો ખરો, ",0),("પણ કાયદામાં...",1)])),(8.5,10.2,C("તાવ ચડી જશે!",[("આંકડો ",0),("સાંભળીને",1)])),(10.35,AL+1,C("જવાબ અંદર છે!",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
F_=(1.0,.5,.5)
SA=[("cl",1.0,.7,0,3.9,None),("CERT",0,1,3.9,5.7,None),("sog",6.0,.9,5.7,8.45,(1.1,.42,.5)),("sog",3.9,.6,8.45,10.3,F_),("sog",17.9,1,10.3,AL,F_)]
L=[]
def KV(a,b,*x): L.append((v(a),v(b),C(*x)))
gfx.MapScene.PIN=(1299,487);ms=MapScene(T)
KV(12.3,14.45,"જેસાવાડા",[("તા. ગરબાડા, ",0),("જિ. દાહોદ",1)]);KV(14.75,17.0,"ક્લિનિક ધમધમતું!",[("મેઈન બજારના ",0),("મકાનમાં",1)])
KV(31.5,32.8,"એસ.ઓ.જી.ની રેઈડ",[("પોલીસના ",0),("કહેવા મુજબ",1)]);KV(32.95,36.75,"કાલીદાસ હલદર",[("આરોપ: ડિગ્રી વગર ",0),("સારવાર",1)])
KV(51.95,55.3,"₹9,776નો મુદ્દામાલ",[("દવાઓ અને સાધનો ",0),("કબજે",1)])
KV(63.7,64.8,"સવાલ સરકારને!",[("આરોગ્ય ખાતું ",0),("જવાબ આપે",1)]);KV(65.2,66.5,"ભરબજારે ક્લિનિક!",[("કોઈને ",0),("દેખાયું નહીં?",1)])
KV(72.8,74.2,"પહેલો કિસ્સો નથી!",[("આંકડા ",0),("જુઓ",1)]);KV(74.45,76.1,"સરકારે જ કહ્યું!",[("વિધાનસભામાં ",0),("આપેલા આંકડા",1)])
KV(84.7,85.5,"હવે પેલો જવાબ!",[("ધ્યાનથી ",0),("સાંભળજો",1)]);KV(1044.6,1045.85,"તમે શું કહો છો?",[("કડક કલમ ",0),("લાગવી જોઈએ?",1)]);KV(1045.95,1046.8,"કોમેન્ટમાં લખજો",[("તમારો ",0),("જવાબ",1)])
S_=[]
def g(k,a,b,*x): return (k,0,1,v(a),v(b),x)
def c_(k,s0,sp,a,b,z=F_): return (k,s0,sp,v(a),v(b),z)
SC_=[g("MAP",12.05,14.6),c_("cl",2.2,.75,14.6,17.2,None),g("STEP",17.2,19.75,17.2,18.38,19.12),g("DEG",19.75,23.2,22.0),g("TEAM",23.2,31.42,24.4,26.75,29.0,30.4),c_("sog",12.0,1,31.42,32.9),c_("sog",6.0,.65,32.9,34.8,(1.1,.42,.5)),c_("cl",3.9,.8,34.8,36.75,None),
g("CHECK",36.75,41.55,37.15,38.2,38.95,40.2),g("SONG",41.55,46.6,44.2),g("MOFF",46.6,48.95),g("ITEM",48.95,51.75,49.0,49.7,50.28,51.16),c_("sog",2.7,.7,51.75,55.4),g("PROV",55.4,63.45,57.75,59.45,60.8,61.75),("meet",0,1,v(63.45),v(65.05),(1.0,.5,.4)),c_("cl",1.2,.8,65.05,66.72,None),g("SEEN",66.72,70.4,68.5),g("EYE",70.4,72.75),
("sw",0,1,v(72.75),v(76.2),(1.02,.5,.42)),g("STAT",76.2,84.35,81.78),c_("sog",9.0,1,84.35,85.7),g("LAW",85.7,89.0),g("ASKF",89.0,92.0,90.85),g("FIVE",92.0,95.25),g("SCALE",95.25,98.05),g("BNS2",1000,1009.7,1003.3,1004.7,1006.75,1008.55),g("DP",1009.7,1016.55,1011.8,1013.6,1015.3),g("COMP",1016.55,1024.8,1019.0,1022.55),g("TIGER",1024.8,1027.25,1025.9),g("NMC",1027.25,1032.6,1028.9,1030.3,1031.8),g("CPL",1032.6,1038.5,1032.62,1035.75,1036.2,1037.5),g("ANS",1038.5,1044.6,1041.85,1042.9),c_("cl",1.2,.8,1044.6,115.13,None),c_("sog",16.5,1,115.13,118.02+.09)]
SC=SC_
def clinic(f,u,D):
    h=538;y0=60+30*u/D;p=f[int(y0):int(y0)+h];p=cv2.resize(p,(960,1080),interpolation=cv2.INTER_CUBIC);p=cv2.addWeighted(p,1.4,cv2.GaussianBlur(p,(0,0),2.5),-.4,0)
    b=cv2.resize(f[150:420],(192,108),interpolation=cv2.INTER_AREA);b=cv2.resize(cv2.GaussianBlur(b,(0,0),3),(W,H),interpolation=cv2.INTER_CUBIC);b=cv2.convertScaleAbs(b,alpha=.62);b[:,480:1440]=p;b[:,474:480]=255;b[:,1440:1446]=255;return b
def raw(s,t):
    k=s[0];u=max(0,t-s[3]);D=s[4]-s[3]
    if k in IM: z,cx,cy=s[5];return T.fit(IM[k],cx,cy,z*(1+.09*u/D),0)
    if k=="CERT": return SH.degree(u,.75,1)
    if k not in CL:
        if k=="MAP": return ms.frame(t,s[3],s[4])
        q=[v(x)-s[3] for x in s[5]];return dict(STEP=lambda:SH.steps(u,q),DEG=lambda:SH.degree(u,*q),TEAM=lambda:SH.team(u,q),CHECK=lambda:SH.check(u,*q),SONG=lambda:SH.song(u,*q),ITEM=lambda:SH.items(u,q),PROV=lambda:SH.prov(u,*q),SEEN=lambda:SH.seen(u,*q),EYE=lambda:SH.eye(u),STAT=lambda:SH.stat(u,*q),LAW=lambda:SH.law(u),ASKF=lambda:SH.ask(u,*q),FIVE=lambda:SH.five(u),SCALE=lambda:SH.scale(u),BNS2=lambda:SH.bail_(u,q[:3],q[3]),DP=lambda:SH.dp(u,*q,D),COMP=lambda:SH.comp(u,*q),TIGER=lambda:SH.tiger(u,*q),NMC=lambda:SH.nmc(u,*q),CPL=lambda:SH.comp2(u,q[:3],q[3]),ANS=lambda:SH.ans(u,*q,D),MOFF=lambda:SH.moff(u),SICK=lambda:SH.sick(u))[k]()
    f=CL[k].at(s[1]+u*s[2])
    if k=="cl": q=clinic(f,u,D)
    else: z,cx,cy=s[5];q=T.fit(f,cx,cy,z*(1+.05*u/D),0)
    return mutef(q) if s in SA else q
RT=v(115.2);RP=np.array(repcard.rep());GF={"STEP","DEG","TEAM","CHECK","SONG","ITEM","PROV","SEEN","EYE","LAW","ASKF","FIVE","SCALE","BNS2","COMP","TIGER","NMC","CPL","MOFF"}
def wmark(fr,g,b=0):
    P=[(660,24),(1080,96),(660,96),(1080,24)];P=[(40,600)]*4 if b else [(40,700)]*4;k=g%5;x,y=P[int(g//5)%4];T.blit(fr,T.wm,x,y,.8*min(1,k/.4,(5-k)/.4))
def over(fr,part,t,s):
    G=t if part=="A" else AL+IN+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G)
    if s[0] in GF: T.blit(fr,LG_,20,20)
    elif s[0] in("cl","sog","sw"): wmark(fr,G,s[0]=="sog")
    if part=="A": T.blit(fr,HD,HX,HY)
    T.cards(fr,LA if part=="A" else L,t)
    if part=="C":
        for q in S_: q.draw(fr,t)
        if t>=RT: i=ease((t-RT)/.35);T.blit(fr,RP,20-600*(1-i),30,i)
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
put(vs(0,11.6),0);put(bg(AL),0);put(S["boom"],0)
for x,_,_ in LA[1:]: put(S["whoosh"],x);put(S["ding"],x+.2,.8)
put(S["stamp"],4.65,1.4)
put(load(IR),AL);v2=load('voice2.wav')
for p,o in zip(PC,OF): put(fade((vo if p[0]=='voice' else v2)[int(p[1]*SR):int(p[2]*SR)]),O+o)
put(bg(TOT-O),O);put(load(jb.R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
for a,_,_ in L: put(S["whoosh"],O+a,.7);put(S["ding"],O+a+.25,.6)
for x,n in [(17.2,"ding"),(18.38,"ding"),(19.12,"ding"),(19.75,"whoosh"),(22.0,"stamp"),(23.2,"whoosh"),(24.4,"ding"),(26.75,"ding"),(29.0,"ding"),(30.4,"whoosh"),(36.75,"whoosh"),(37.15,"stamp"),(38.2,"stamp"),(38.95,"whoosh"),(40.2,"boing"),(46.65,"whoosh"),(49.0,"ding"),(49.7,"ding"),(50.28,"ding"),(51.16,"ding"),(55.4,"whoosh"),(57.75,"boing"),(59.45,"whoosh"),(60.8,"ding"),(61.75,"boing"),(66.72,"ding"),(68.5,"stamp"),(70.4,"whoosh"),(78.1,"whoosh"),(79.7,"ding"),(81.78,"stamp"),(85.7,"whoosh"),(86.2,"stamp"),(89.0,"whoosh"),(90.85,"boing"),(92.65,"boom"),(92.65,"stamp"),(95.6,"whoosh"),(1003.3,"ding"),(1004.7,"ding"),(1006.75,"ding"),(1008.55,"stamp"),(1009.7,"whoosh"),(1011.8,"ding"),(1013.6,"whoosh"),(1015.3,"stamp"),(1016.55,"whoosh"),(1019.0,"stamp"),(1022.55,"whoosh"),(1024.8,"whoosh"),(1025.9,"boing"),(1027.25,"whoosh"),(1028.9,"ding"),(1030.3,"stamp"),(1031.8,"ding"),(1032.6,"whoosh"),(1035.75,"ding"),(1036.2,"ding"),(1037.5,"stamp"),(1038.5,"boom"),(1041.85,"stamp"),(1042.9,"whoosh"),(1043.6,"stamp"),(115.2,"whoosh")]+[(41.6+.55*i,"kick") for i in range(9)]: put(S[n],O+v(x),.9)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix_169.wav"],input=M.tobytes())
import os
if os.environ.get("AUDIO"): sys.exit()
out="1_YouTube_Long_Jesawada_Bogus_Doctor_16x9.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","5M","-bufsize","12M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SA,"A",w)
e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",IR,"-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout);play(SC,"C",w);E_=endcard()
for _ in range(int(5.3*FPS)): w(E_)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
