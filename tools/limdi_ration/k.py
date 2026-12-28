# Govind Guru Limdi ration dealers, long 16:9: python3 k.py 169 [preview seconds]
import sys;MODE=sys.argv[1];ST=[float(x) for x in sys.argv[2:]]
import logo0;logo0.mk(.8)
import jb,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
from gfx import *
import gfx
from sl import *
import repcard
V=False;T=Theme(V,"ગોવિંદ ગુરુ લીમડી, જિ. દાહોદ");W,H=T.W,T.H;C=T.card
AL,IN=10.6,4.3
PC=[("voice",11.36,16.38,.1),("n",8.62,11.02,.1),("voice",16.54,49.4,.12),("b1",25.1,43.9,.12),("voice",50.4,111.0,.1)]
OF=[];_x=0
for p in PC: OF.append(_x);_x+=p[2]-p[1]+p[3]
END=_x;TOT=AL+IN+END+5.3
def v(x):
    for p,o in zip(PC,OF):
        if p[0]=="voice" and p[1]<=x<=p[2]: return o+x-p[1]
    raise ValueError(x)
b1=lambda x:OF[3]+x-PC[3][1]
class Clip:
    def __init__(s,n): s.p,s.i,s.c=f"v{n}.mp4",-1,None
    def at(s,t):
        n=max(0,int(t*30+.01))
        if s.c is None or n<s.i or n>s.i+90: s.c=cv2.VideoCapture(s.p);s.c.set(cv2.CAP_PROP_POS_FRAMES,n);s.i=n-1
        while s.i<n:
            ok,f=s.c.read();s.i+=1
            if ok:s.f=f
        return s.f
CL={n:Clip(n) for n in("b1","b2","b3","nara","avedan")}
WP=[(60,640),(60,880)]
def wmk(fr,t):
    k=t%5;x,y=WP[int(t//5)%2];T.blit(fr,T.wm,x,y,.8*min(1,k/.4,(5-k)/.4))
def mutef(q): return cv2.addWeighted(q,.72,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.28,-3)
bgr=lambda im:np.array(im.convert("RGB"))[...,::-1].copy()
def lab(t):
    f=F(38 if V else 32,0);w=int(tl(t,f))+40;l=Image.new("RGBA",(w,62));d=ImageDraw.Draw(l);d.rounded_rectangle((0,0,w-1,61),10,fill=(20,20,26,205));d.text((w/2,33),t,font=f,fill="white",anchor="mm");return np.array(l)
LG_=lab("ગ્રાફિક્સ")
def head():
    a,b="લીમડી","તા. ગોવિંદ ગુરુ લીમડી, જિ. દાહોદ";f,g=F(118),F(36,0);w=int(max(tl(a,f),tl(b,g)))+90;h=186;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
HD=head();HX,HY=6,0
LA=[(0,1.45,C("10 કિલો અનાજ?",[("લેવું ",0),("છે?",1)])),(4.35,6.75,C("આખો હિસાબ!",[("લીમડીના દુકાનદારે ",0),("માંડી દીધો",1)])),(6.95,9.1,C("કિલોએ કેટલા?",[("ખાલી ",0),("રિચાર્જનો ખર્ચ",1)])),(9.25,AL+1,C("જવાબ અંદર છે!",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
SD=(1.0,.5,.5);BF=(1.12,.5,.45)
SA=[("b1",57.0,1,0,1.5,(1.05,.42,.45)),("GET",0,1,1.5,4.3,(.05,1.5)),("nara",2.3,1,4.3,6.85,SD),("b1",36.6,1,6.85,9.1,(1.2,.38,.4)),("avedan",15,1,9.1,AL,(1.35,.66,.42))]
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
gfx.MapScene.PIN=(1291,451);ms=MapScene(T);Z=Show3(T)
def KS(q):
    for a,b,h,g,r in q: KV(a,b,h,[(g+" ",0),(r,1)])
KS([(12.5,14.0,"ગોવિંદ ગુરુ લીમડી","જિલ્લો","દાહોદ"),(14.4,16.36,"નારા ગૂંજ્યા!","મામલતદાર","કચેરીમાં"),(16.6,19.25,"આવેદન લઈને પહોંચ્યા","સસ્તા અનાજના","દુકાનદારો"),(19.5,20.95,"સાથે ચીમકી!","ગોવિંદ ગુરુ લીમડી","તાલુકો"),(26.15,28.7,"વર્ષો જૂની માંગ!","માંગણીઓ","નવી નથી"),(45.42,47.35,"કેટલામાં પડે?","ગરીબને ડિજિટલ","રૂપિયો"),(47.75,49.38,"સાંભળો!","દુકાનદારના જ","મોઢે"),
(50.95,53.15,"હવે ગણિત!","દુકાનદારના જ","આંકડે"),(89.78,92.2,"એક માંગ આ પણ!","લીમડીના","દુકાનદારોની"),(92.48,95.0,"દબાણ, ધાકધમકી નહીં","કચેરી સામે","રજૂઆત"),(95.45,99.0,"આવું પણ લખવું પડે?","હક માંગવા આવેલા","માણસે"),(106.48,107.9,"કોમેન્ટમાં લખજો!","તમારો જવાબ","શું છે?")])
K(OF[1]+.05,OF[2]-.12,"માંગણી પૂરી કરો!",[("કચેરીમાં દુકાનદારોના ",0),("નારા",1)])
K(b1(25.3),b1(29.6),"દુકાનદારની વાત",[("સસ્તા અનાજના ",0),("દુકાનદાર, લીમડી",1)]);K(b1(29.8),b1(31.9),"સ્માર્ટફોન લાવવો પડે",[("બે વ્યક્તિના ",0),("રેશનકાર્ડમાં પણ",1)]);K(b1(32.1),b1(36.5),"દર મહિને ₹350",[("મોબાઈલનું ",0),("રિચાર્જ",1)]);K(b1(36.7),b1(43.8),"10 કિલો અનાજ માટે?",[("બજાર ભાવ કરતાં ",0),("મોંઘું પડે",1)])
S_=[]
HB=(1.08,.42,.45)
SC=[("MAP",0,1,0,v(14.1),None),("nara",.2,1,v(14.1),OF[1],SD),("nara",8.62,1,OF[1],OF[2],SD),("avedan",2,1,v(16.54),v(21.2),(1.05,.5,.5)),("D31",0,1,v(21.2),v(25.95),v(23.8)-v(21.2)),("b2",12,1,v(25.95),v(28.78),SD),("DEM",0,1,v(28.78),v(40.8),[v(x)-v(28.78) for x in(28.83,31.04,33.56,35.64,38.69)]),("COIN",0,1,v(40.8),v(45.2),None),("b3",12,1,v(45.2),v(47.55),SD),("b1",10,1,v(47.55),b1(25.1),HB),
("b1",25.1,1,b1(25.1),OF[4],HB),("b1",45.5,1,OF[4],v(53.3),(1.15,.42,.42)),("MATH",0,1,v(53.3),v(61.3),[v(x)-v(53.3) for x in(54.7,56.3,57.1,59.55)]),("SCALE",0,1,v(61.3),v(68.55),[v(x)-v(61.3) for x in(65.95,63.1,66.7)]),("SONG",0,1,v(68.55),v(79.1),[v(x)-v(68.55) for x in(68.7,71.1,73.62,76.08)]),
("CM",0,1,v(79.1),v(82.4),None),("TALK",0,1,v(82.4),v(86.4),v(85.15)-v(82.4)),("K17",0,1,v(86.4),v(89.6),None),("avedan",14,1,v(89.6),v(95.25),(1.12,.5,.45)),("avedan",24,1,v(95.25),v(99.15),(1.25,.62,.42)),("MIN",0,1,v(99.15),v(102.8),v(101.5)-v(99.15)),("OTP",0,1,v(102.8),v(106.3),(v(104.5)-v(102.8),v(105.55)-v(102.8))),("b2",20,1,v(106.3),v(108.0),SD),("nara",3.6,.7,v(108.0),END+.03,SD)]
def raw(s,t):
    k=s[0];u=max(0,t-s[3]);D=s[4]-s[3]
    if k not in CL: return dict(GET=lambda:Z.get(u,s[5]),MAP=lambda:ms.frame(t,s[3],s[4]),D31=lambda:Z.d31(u,s[5]),DEM=lambda:Z.dem(u,s[5]),COIN=lambda:Z.coin(u),MATH=lambda:Z.math(u,s[5]),SCALE=lambda:Z.scale(u,*s[5]),SONG=lambda:Z.song(u,s[5]),CM=lambda:Z.cm_(u,D),TALK=lambda:Z.talk(u,s[5]),K17=lambda:Z.k17(u,D),MIN=lambda:Z.min_(u,s[5]),OTP=lambda:Z.otp(u,*s[5]))[k]()
    f=CL[k].at(s[1]+u*s[2]);z,cx,cy=s[5];q=T.fit(f,cx,cy,z*(1+.05*u/D),0);return mutef(q) if s in SA else q
RP=np.array(repcard.rep());GF={"GET","COIN","MATH","SCALE","SONG","TALK","K17"}
def over(fr,part,t,s):
    G_=t if part=="A" else AL+IN+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G_)
    if s[0] in GF: T.blit(fr,LG_,20,20 if part=="C" else 250)
    elif s[0] in CL: wmk(fr,G_)
    if part=="A": T.blit(fr,HD,HX,HY)
    T.cards(fr,LA if part=="A" else L,t)
    if part=="C":
        for q in S_: q.draw(fr,t)
        if t>=v(108.05): i=ease((t-v(108.05))/.35);T.blit(fr,RP,20-600*(1-i),30,i)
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
if ST and min(ST)<0: ST=[(AL+IN+v(-x) if x<0 else x) for x in ST]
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
put(vs(0,10.4),0);put(bg(AL),0);put(S["boom"],0)
for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.2,.8)
put(S["stamp"],1.55,.9);put(S["stamp"],3.0,.9);put(S["boom"],6.9)
put(load(IR),AL);src=dict(voice=vo)
bsrc=dict(b1="/mnt/user-data/uploads/3ae64099-1000314430.mp4",n="/mnt/user-data/uploads/8edf5784-1000314431.mp4")
rms=lambda x:np.sqrt((x[np.abs(x).max(1)>.02]**2).mean());rv=rms(vo)
for p,o in zip(PC,OF):
    if p[0]!="voice": x=load(bsrc[p[0]],p[1],p[2],jb.BITE_AF);x=x*min(3,rv/rms(x))*(.8 if p[0]=="n" else 1)
    else: x=src[p[0]][int(p[1]*SR):int(p[2]*SR)]
    put(fade(x,.02,.05),O+o)
q=bg(TOT-O);t_=np.arange(len(q))/SR;g=np.ones(len(q),np.float32)
for i in(1,3): g*=1-.85*np.clip((t_-OF[i]+.3)/.3,0,1)*np.clip((OF[i+1]+.3-t_)/.3,0,1)
put(q*g[:,None],O);put(load(jb.R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
for a,_,_ in L: put(S["whoosh"],O+a,.7);put(S["ding"],O+a+.25,.6)
for w_ in S_:
    for x in w_.times: put(S["whoosh"],O+x,.7);put(S["ding"],O+x+.1,.45)
for x,n in((21.3,"whoosh"),(23.8,"stamp"),(28.83,"stamp"),(31.04,"stamp"),(33.56,"stamp"),(35.64,"stamp"),(38.69,"stamp"),(40.9,"whoosh"),(54.7,"stamp"),(56.3,"whoosh"),(57.12,"boom"),(59.6,"boing"),(61.4,"whoosh"),(63.2,"boing"),(65.95,"whoosh"),(66.8,"boing"),(79.7,"whoosh"),(85.2,"boom"),(87.45,"stamp"),(99.3,"whoosh"),(101.5,"boom"),(104.55,"whoosh"),(105.6,"stamp"),(108.05,"whoosh")): put(S[n],O+v(x),.9)
# light manjira and soft tap under the song, no dhol
t_=np.arange(int(.35*SR))/SR;mj=st2(sum(a*np.sin(2*np.pi*f*t_) for f,a in((4180,.5),(5630,.35),(7120,.2)))*np.exp(-t_*16)*.035);P=.6175
for i in range(17):
    x=O+v(68.75)+i*P;put(S["kick"],x,.55 if i%2==0 else .3);put(mj,x,1.);put(mj,x+P/2,.5)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix_169.wav"],input=M.tobytes())
import os
if os.environ.get("AUDIO"): sys.exit()
out="1_YouTube_Long_Limdi_Ration_Recharge_16x9.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","3.6M" if not V else "8M","-bufsize","12M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SA,"A",w)
e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",IR,"-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout);play(SC,"C",w);E_=endcard()
for _ in range(int(5.3*FPS)): w(E_)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
