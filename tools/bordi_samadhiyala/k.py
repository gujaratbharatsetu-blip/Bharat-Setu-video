# Bordi Samadhiyala CC road, long 16:9: python3 k.py 169 [preview seconds]
import sys;MODE=sys.argv[1];ST=[float(x) for x in sys.argv[2:]]
import logo0;logo0.mk(.8)
import jb,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
from gfx import *
import gfx
from sc import *
import gs
import repcard
V=False;T=Theme(V,"બોરડી સમઢિયાળા, તા. જેતપુર, જિ. રાજકોટ");W,H=T.W,T.H;C=T.card
AL,IN=11.65,4.3
BA,BB=50.72,66.56
# body audio pieces: (file, from, to, gap after)
PC=[("voice",11.95,51.3,.15),("b1",BA,BB,.15),("voice",51.55,118.3,0)]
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
CL={n:Clip(n) for n in(894,916,917,918,919,920,924)}
X=XR(T);M_=More(T);G=gs.make(0)
WP=[(60,330),(60,600)]
def wmk(fr,t):
    k=t%5;x,y=WP[int(t//5)%2];T.blit(fr,T.wm,x,y,.8*min(1,k/.4,(5-k)/.4))
def mutef(q): return cv2.addWeighted(q,.72,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.28,-3)
bgr=lambda im:np.array(im.convert("RGB"))[...,::-1].copy()
def lab(t):
    f=F(38 if V else 32,0);w=int(tl(t,f))+40;l=Image.new("RGBA",(w,62));d=ImageDraw.Draw(l);d.rounded_rectangle((0,0,w-1,61),10,fill=(20,20,26,205));d.text((w/2,33),t,font=f,fill="white",anchor="mm");return np.array(l)
LG_=lab("ગ્રાફિક્સ")
def head():
    a,b="બોરડી સમઢિયાળા","તાલુકો જેતપુર, જિલ્લો રાજકોટ";f,g=F(88),F(42,0);w=int(max(tl(a,f),tl(b,g)))+70;h=160;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
HD=head();HX,HY=6,0
LA=[(0,4.15,C("સાવધાન!",[("આ રોડ નીચે ",0),("કંઈક છુપાયું છે",1)])),(4.5,7.45,C("ઉપવાસ પર બેઠા!",[("પંચાયત કચેરીના ",0),("આંગણે",1)])),(7.75,10.1,C("ભૂત કે ભ્રષ્ટાચાર?",[("રોડમાં ",0),("છે શું?",1)])),(10.25,AL+1,C("જવાબ અંદર છે!",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
F_=(1.12,.48,.42)
SA=[("GH",0,1,0,4.3,(1.0,3.1)),(916,1.0,1,4.3,7.62,(1.35,.48,.36)),("GH",0,1,7.62,AL,(-1,.1))]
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
gfx.MapScene.PIN=(550,711);ms=MapScene(T)
def KS(q):
    for a,b,h,g,r in q: KV(a,b,h,[(g+" ",0),(r,1)])
KS([(12.1,15.5,"બોરડી સમઢિયાળા","તાલુકો જેતપુર, જિલ્લો","રાજકોટ"),(15.8,17.5,"CC રોડ બન્યો","આંગણવાડી","પાસે"),(18.0,20.8,"દેવશીભાઈ રાઠોડ","ગામના","સ્થાનિક અગ્રણી"),(21.0,22.8,"રોડમાં ભ્રષ્ટાચાર?","દેવશીભાઈનો","આક્ષેપ"),(25.1,27.9,"તાલુકા પંચાયત, જેતપુર","સીધા પહોંચ્યા","કચેરીના આંગણે"),(28.1,29.9,"પ્રતીક ઉપવાસ","શરૂ કર્યા","પંચાયતમાં જ"),(30.1,32.1,"ન માઈક, ન બેનર","હાથમાં","કશું નહીં"),(32.4,33.4,"બસ, એક પૂંઠું!","દેવશીભાઈનું","હથિયાર"),(33.7,36.3,"રોડનો એક્સ-રે!","પૂંઠા પર","આખો હિસાબ"),
(36.8,39.3,"ખોદાણ જ નથી થયું?","રોડ નીચે,","આક્ષેપ મુજબ"),(39.6,41.7,"સિમેન્ટ ક્યાં ગયો?","એસ્ટીમેટ મુજબ નથી,","એવો આક્ષેપ"),(42.1,44.5,"વચ્ચે ઝોલ!","બંને બાજુ ઊંચો,","એવો આક્ષેપ"),(44.95,47.4,"તિરાડો પડી ગઈ!","પાણી પૂરું ન છંટાયાનો","આક્ષેપ"),(47.8,51.3,"નીચેની રામ જાણે!","ઉપરથી","રોડ રૂપાળો"),
(51.75,55.5,"કોર કટિંગ એટલે?","અંદરનો માલ","તપાસવો"),(55.95,58.3,"રિપોર્ટ જ નથી અપાયો","દેવશીભાઈ","કહે છે"),(58.7,61.6,"શરમ શાની?","રોડ ચોખ્ખો હોય, તો","બતાવોને!"),(62.0,64.0,"પંચરોજકામ કરો!","વારંવાર","માંગણી"),(64.4,68.4,"મળ્યા ઉડાઉ જવાબ?","જવાબદાર અધિકારી (SO) સામે","આક્ષેપ"),
(78.3,79.4,"હવે ચીમકી!","નિરાકરણ","નહીં આવે તો"),(79.5,82.0,"આમરણાંત અનશન!","પ્રતીક ઉપવાસ","પછી"),(82.5,84.7,"TDOએ આપી ખાતરી","તાલુકા વિકાસ અધિકારી,","જેતપુર"),(84.9,87.3,"સ્થળ તપાસ થશે","આગામી 8 દિવસમાં,","TDOની ખાતરી"),(87.6,91.3,"જવાબદારો સામે કાર્યવાહી","કોન્ટ્રાક્ટર","સહિત"),
(91.7,93.7,"ભૂત તો ન નીકળ્યું!","રોડ","નીચેથી"),(94.0,96.2,"ખોદાણ જ ગાયબ!","આક્ષેપ","મુજબ"),(96.5,98.6,"સાચું શું?","તપાસ","કહેશે"),(100.0,103.9,"ભૂખ્યા બેસવું પડે?","રોડ તપાસવા માટે,","માણસે"),(108.4,109.8,"સીધો સવાલ, તમને!","હવે","જવાબ આપો"),(113.7,118.3,"કોમેન્ટમાં લખજો!","તમારો જવાબ","શું છે?")])
K(b1(BA+.3),b1(BA+5.5),"દેવશીભાઈ રાઠોડ",[("ઉપવાસ ",0),("આંદોલનકારી",1)]);K(b1(57.3),b1(61.4),"ખોદાણ? પાણી?",[("દેવશીભાઈના ",0),("આક્ષેપ",1)]);K(b1(61.6),b1(63.3),"સિમેન્ટ?",[("બરાબર વપરાયો નથી, ",0),("એવો આક્ષેપ",1)]);K(b1(63.9),b1(66.4),"કોર કટિંગ રિપોર્ટ?",[("નથી આપ્યો, ",0),("એવો આક્ષેપ",1)])
S_=[States(T,two("માલ ઓછો?","🧱","મસાલો વધારે?","🌶️"),[v(69.75),v(71.3)],v(72.9)),States(T,two("રોડ ખોદાશે?","⛏️","ફરિયાદ દટાશે?","📂"),[v(110.15),v(112.2)],v(113.55))]
BZ=(1.12,.57,.45);O2=(1.0,.5,.5);P2=(1.32,.47,.40)
SC=[("MAP",0,1,0,v(15.6),None),("XR",0,1,v(15.6),v(17.7),(99,99,99,99)),(894,3,1,v(17.7),v(20.95),BZ),(917,1,1,v(20.95),v(22.95),P2),(919,.5,1,v(22.95),v(24.95),F_),(920,.3,1,v(24.95),v(28.0),O2),(918,1,1,v(28.0),v(29.95),O2),(916,4.5,1,v(29.95),v(32.25),P2),(924,.5,1,v(32.25),v(36.5),(1.5,.47,.42)),
("XR",0,1,v(36.5),v(47.65),[x-36.5 for x in(36.75,39.5,41.95,44.9)]),("GH",0,1,v(47.65),v(51.3)+.1,(-.5,2.5)),(894,BA-.1,1,v(51.3)+.1,v(51.55)-.05,BZ),("CO",0,1,v(51.55)-.05,v(55.75),54.1-51.5),("RP",0,1,v(55.75),v(61.75),57.7-55.75),(919,3,1,v(61.75),v(64.2),P2),(920,2.5,1,v(64.2),v(68.6),O2),(918,4,1,v(68.6),v(72.95),O2),
("SO",0,1,v(72.95),v(78.05),75.75-72.95),(916,2,1,v(78.05),v(82.25),P2),(920,1,1,v(82.25),v(84.7),O2),("DY",0,1,v(84.7),v(91.5),.55),("GH",0,1,v(91.5),v(93.85),(-2,99)),("XR",0,1,v(93.85),v(96.35),(.1,99,99,99)),(924,3,1,v(96.35),v(98.8),(1.3,.47,.5)),(917,4,1,v(98.8),v(101.2),F_),(919,5,.9,v(101.2),v(104.15),P2),
("AS",0,1,v(104.15),v(109.95),106.1-104.15),("GH",0,1,v(109.95),v(113.6),(98,99)),(918,1,1,v(113.6),v(115.1),O2),(920,1.5,1,v(115.1),END+.03,O2)]
def gh(u,m,D):
    a,b=m
    if a==-2: return G.road(u,.55*(1-ease((u-1.5)/.8)) if u>1.5 else .55*ease(u/.35),900,1.02+.01*u,0)
    if a==98: return G.road(u,0,900,1+.02*u,0)
    if a==-1: return G.road(u,.3+.5*ease((u-b)/.8),900,1.0+.09*ease(u/D),14*np.exp(-u*4))
    if a==-.5: return G.road(u,.42*ease((u-b)/.6) if u>b else 0,120+u*330,1+.02*u,10*np.exp(-(u-b)*5) if u>b else 0)
    r=.33*ease((u-a)/.6) if u>a else 0
    if u>b: r+=.42*ease((u-b)/.6)
    return G.road(u,r,80+u*300,1+.02*u,12*np.exp(-(u-b)*5) if u>b else 5*np.exp(-u*4))
def raw(s,t):
    k=s[0];u=max(0,t-s[3]);D=s[4]-s[3]
    if isinstance(k,str):
        return dict(MAP=lambda:ms.frame(t,s[3],s[4]),GH=lambda:gh(u,s[5],D),XR=lambda:X.xray(u,s[5]),CO=lambda:X.core(u,s[5]),RP=lambda:M_.report(u,s[5]),SO=lambda:M_.song(u,s[5]),DY=lambda:M_.days(u,s[5]),AS=lambda:M_.ask(u,s[5]))[k]()
    f=CL[k].at(s[1]+u*s[2]);z,cx,cy=s[5];q=T.fit(f,cx,cy,z*(1+.05*u/D),0);return mutef(q) if s in SA else q
RP=np.array(repcard.rep());GF={"GH","XR","CO","RP"}
def over(fr,part,t,s):
    G_=t if part=="A" else AL+IN+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G_)
    if s[0] in GF: T.blit(fr,LG_,20,20 if part=="C" else 250)
    elif not isinstance(s[0],str): wmk(fr,G_)
    if part=="A": T.blit(fr,HD,HX,HY)
    T.cards(fr,LA if part=="A" else L,t)
    if part=="C":
        for q in S_: q.draw(fr,t)
        if t>=v(114.9): i=ease((t-v(114.9))/.35);T.blit(fr,RP,20-600*(1-i),30,i)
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
put(vs(0,11.42),0);put(bg(AL),0);put(S["boom"],0)
for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.2,.8)
SP=load("spook.wav");put(fade(SP[:int(4.3*SR)],.01,.3),0,.55);put(fade(SP[:int(4*SR)],.01,.5),7.62,.6);put(S["boom"],1.0);put(S["boom"],3.1);put(S["boom"],7.7)
put(load(IR),AL);src=dict(voice=vo)
bsrc="/mnt/user-data/uploads/0955adb2-1000313894.mp4"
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
for a,l in((47.65,3.6),(91.5,2.3)): put(fade(SP[:int(l*SR)],.05,.3),O+v(a),.35)
for x,n in((36.8,"boom"),(39.7,"stamp"),(42.0,"boom"),(45.6,"stamp"),(50.15,"boom"),(54.1,"boing"),(57.85,"stamp"),(93.1,"boing"),(95.2,"boom"),(104.2,"boom"),(106.1,"whoosh"),(112.2,"stamp")): put(S[n],O+v(x),.9)
for i in range(8): put(S["ding"],O+v(85.25)+i*.13,.22)
for i in range(10): put(S["kick"],O+v(73.0)+i*.5,.7)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix_169.wav"],input=M.tobytes())
import os
if os.environ.get("AUDIO"): sys.exit()
out="1_YouTube_Long_Bordi_Samadhiyala_CC_Road_16x9.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","3.6M" if not V else "8M","-bufsize","12M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SA,"A",w)
e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",IR,"-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout);play(SC,"C",w);E_=endcard()
for _ in range(int(5.3*FPS)): w(E_)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
