# Bhavnagar (Kaliyabid) rent-car extortion, long 16:9: python3 k.py [preview seconds...]
import sys,os;ST=[float(x) for x in sys.argv[1:]]
import logo0;logo0.mk(.8)
import jb,numpy as np,cv2,subprocess
from PIL import Image,ImageDraw,ImageFilter
from gfx import *
import gfx,gs
V=False;T=Theme(V,"ભાવનગર શહેર");W,H=T.W,T.H;C=T.card
AL,IN=9.75,4.3;B0,B1,B2,B3=10.25,67.75,67.95,110.6;BT=13.2  # voice pieces and bite length
BS=B1-B0+.3;P2=BS+BT+.3;END=P2+B3-B2;TOT=AL+IN+END+5.3
def v(x): return x-B0 if x<B1+.05 else x-B2+P2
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
def lab(t):
    f=F(32,0);w=int(tl(t,f))+40;l=Image.new("RGBA",(w,62));d=ImageDraw.Draw(l);d.rounded_rectangle((0,0,w-1,61),10,fill=(20,20,26,205));d.text((w/2,33),t,font=f,fill="white",anchor="mm");return np.array(l)
LG_=lab("ગ્રાફિક્સ")
def head():
    a,b="ભાવનગર","કાળીયાબીડ વિસ્તાર";f,g=F(100),F(38,0);w=int(max(tl(a,f),tl(b,g)))+70;h=160;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
def desk(z=1.0):
    N,P="ભારત સેતુ ન્યુઝ ડેસ્ક","ભાવનગર";f=F(50*z,0);g=F(50*z);k=F(38*z,0);a=int(tl("અહેવાલ",f)+56*z);w=a+int(max(tl(N,g),tl(P,k))+64*z);h=int(150*z);p=30
    im=shadowed(w,h,p,16);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),16,fill="white");d.rounded_rectangle((p,p,p+a,p+h),16,fill=RED);d.rectangle((p+a-18,p,p+a,p+h),fill=RED)
    x=p+a+(w-a)/2;d.text((p+a/2,p+h/2+3),"અહેવાલ",font=f,fill="white",anchor="mm");d.text((x,p+h*.36),N,font=g,fill=DK,anchor="mm");d.text((x,p+h*.76),P,font=k,fill=RED,anchor="mm");return np.array(im)
HD=head();RP=desk();CL={n:Clip(n) for n in(63,64,65,66,67,68,69)}
# hook
LA=[(0,2.8,C("ઓફિસમાં ઘૂસીને છરી!",[("વેપારીની જ ",0),("ઓફિસમાં",1)])),(2.95,4.7,C("ગુનો શું?",[("પોતાની જ ",0),("ગાડી પાછી માંગી!",1)])),(4.85,8.45,C("કાયદો ભાડે ગયો?",[("ગાડી તો ",0),("ભાડે ગઈ...",1)])),(8.6,AL+1,C("જુઓ પૂરો અહેવાલ",[("ભારત સેતુ ",0),("ન્યૂઝ",1)]))]
Z64=(1.5,.62,.74)
SA=[(64,.4,.8,0,2.9,Z64),(63,.5,.8,2.9,4.8,(1.0,.5,.5)),(66,0,.8,4.8,8.5,(1.05,.6,.5)),(69,1,.8,8.5,AL,(1.0,.5,.5))]
L=[]
def KV(a,b,*x,**k): L.append((v(a),v(b),C(*x,**k)))
KV(10.4,12.75,"ભાવનગર",[("કાળીયાબીડ ",0),("વિસ્તાર",1)]);KV(13.0,17.1,"જીગર સિધ્ધપુરા",[("ગાડી ભાડે આપવાનો ",0),("ધંધો",1)])
KV(42.6,44.3,"ગાડી પાછી માંગી",[("જીગરભાઈએ ",0),("પોતાની ગાડી",1)]);KV(52.75,54.1,"ના પાડી!",[("બીજાનું દેવું ",0),("કેમ ભરે?",1)])
KV(54.4,57.2,"₹2 લાખની ખંડણી!",[("આરોપ ",0),("મુજબ",1)]);KV(57.45,60.3,"છરીના ઘા!",[("તેમની જ ",0),("ઓફિસમાં",1)])
KV(60.65,64.6,"6થી 7 શખ્સો?",[("અહેવાલો મુજબ, ",0),("પાઈપ પણ વપરાઈ",1)]);KV(64.85,67.7,"સારવાર હેઠળ",[("ઈજાગ્રસ્ત જીગરભાઈ ",0),("હોસ્પિટલમાં",1)])
L.append((BS+.1,BS+BT-.1,C("જીગરભાઈ",[("ઈજાગ્રસ્ત, ",0),("હોસ્પિટલના બિછાનેથી",1)],chip="બાઈટ")))
KV(99.65,102.25,"ફોટા બહુ પડ્યા!",[("વ્યાજખોરો સામે ",0),("ઝુંબેશના",1)]);KV(102.7,105.3,"ઓફિસમાં પણ અસલામત!",[("વેપારી ",0),("ક્યાં જાય?",1)])
KV(105.65,109.3,"ઝુંબેશ કાગળ પર?",[("કે કાળીયાબીડ ",0),("પહોંચી જ નહીં?",1)]);KV(109.75,110.6,"કોમેન્ટમાં લખજો",[("તમારો ",0),("જવાબ",1)])
gfx.MapScene.PIN=(884,679);ms=MapScene(T)
G={"FLOW":gs.flow(),"PROV":gs.proverb(),"LAW":gs.rows("કાયદો શું કહે છે?",None,[("ખંડણી માટે ઈજા","BNS કલમ 119(1)","10 વર્ષ સુધી જેલ"),("મોતની બીક બતાવી ખંડણીની માંગ","BNS કલમ 308(4)","7 વર્ષ"),("છરીથી ઈજા","BNS કલમ 118(1)","3 વર્ષ"),("નોંધણી વગર વ્યાજનો ધંધો","ગુજરાત નાણાં ધીરધાર અધિનિયમ, કલમ 42","2 વર્ષ + ₹25,000")],"લાગુ પડી શકે તેવી કલમો. પોલીસે કઈ કલમો લગાવી તેની માહિતી મળી નથી."),
"MET":gs.meter(),"ASK":gs.rows("ભાવનગર પોલીસને સીધા સવાલ",None,[("કઈ કલમો લગાવી?",None,None),("કેટલા પકડાયા?",None,None),("20% વ્યાજનો ધંધો કોની નોંધણીથી ચાલે છે?",None,None),("જીગરભાઈની ગાડી અત્યારે ક્યાં છે?",None,None)],None,True)}
M0,M1=gs.money(None),gs.money(240000,1);CT=(47.25,48.45)
def g(k,a,b,*x): return (k,0,1,v(a),v(b),x)
def c_(k,s0,sp,a,b,z=(1.0,.5,.5)): return (k,s0,sp,v(a),v(b),z)
SC=[g("MAP",B0,12.9),c_(66,3.0,.8,12.9,17.3,(1.05,.6,.5)),g("FLOW",17.3,35.9,17.3,19.3,23.2,25.8,28.24,29.14,30.17,31.38,32.25),g("PROV",35.9,42.3,35.9,38.6,40.2),c_(69,0,.8,42.3,44.4),g("MONEY",44.4,52.6),c_(67,0,.9,52.6,54.2),
c_(65,0,.8,54.2,57.3),c_(64,3.4,.8,57.3,60.4,Z64),c_(63,2.5,.8,60.4,64.7),(67,3.0,.9,v(64.7),BS,(1.0,.5,.5)),
(68,0,1,BS,BS+BT+.3,(1.0,.5,.5)),
g("LAW",B2,83.5,B2,69.53,72.93,76.27,78.19),g("MET",83.5,89.2,83.5,85.57,86.99,88.22),g("ASK",89.2,99.3,89.2,91.62,92.86,93.9,96.92),c_(69,3.0,.9,99.3,102.5),c_(66,6.2,.9,102.5,105.5,(1.05,.6,.5)),c_(67,1.5,.9,105.5,B3+.05)]
def raw(s,t):
    k=s[0];u=max(0,t-s[3]);D=s[4]-s[3]
    if k=="MAP": return ms.frame(t,s[3],s[4])
    if k=="MONEY":
        a,b=v(CT[0])-s[3],v(CT[1])-s[3]
        if u<a: return M0
        if u<b: return gs.money(round(240000*ease((u-a)/(b-a))/1000)*1000)
        if u<v(49.0)-s[3]: return gs.money(240000)
        return M1
    if k in G:
        q=[v(x)-s[3] for x in s[5]];i=max(j for j,x in enumerate(q) if u>=x-1e-6);a=G[k][i];w=u-q[i]
        return cv2.addWeighted(a,w/.2,G[k][i-1],1-w/.2,0) if i and w<.2 else a.copy()
    f=CL[k].at(s[1]+u*s[2]);z,cx,cy=s[5];q=T.fit(f,cx,cy,z*(1+.05*u/D),0)
    return mutef(q) if s in SA else q
RT=v(105.65)
def wmark(fr,g):
    k=g%5;x,y=[(40,300),(40,420)][int(g//5)%2];T.blit(fr,T.wm,x,y,.8*min(1,k/.4,(5-k)/.4))
def over(fr,part,t,s):
    G_=t if part=="A" else AL+IN+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G_)
    if isinstance(s[0],str) and s[0]!="MAP": T.blit(fr,LG_,20,20)
    elif s[0] in(66,67,69,64,65,63): wmark(fr,G_)
    if part=="A": T.blit(fr,HD,6,0)
    T.cards(fr,LA if part=="A" else L,t)
    if part=="C" and t>=RT: i=ease((t-RT)/.35);T.blit(fr,RP,20-600*(1-i),30,i)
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
    f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm");y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=68;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm");d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
if ST:
    o=[]
    for x in ST:
        part,t=("A",x) if x<AL else ("C",x-AL-IN);S=SA if part=="A" else SC
        if part=="C" and t>=END: o.append(endcard());continue
        s=[s for s in S if s[3]<=t<s[4]][0];fr=raw(s,t);over(fr,part,t,s);o.append(fr)
    n=4;r=[cv2.resize(x,(640,360),interpolation=cv2.INTER_AREA) for x in o]
    while len(r)%n: r.append(np.zeros_like(r[0]))
    cv2.imwrite("st.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]),[cv2.IMWRITE_JPEG_QUALITY,82]);print(AL+IN,END,TOT);sys.exit()
S=sfx();t_=np.arange(int(1.1*SR))/SR;S["boom"]=st2(np.sin(2*np.pi*(48*t_+14*np.exp(-t_*9)))*np.exp(-t_*4)*.42)
t_=np.arange(int(.7*SR))/SR;S["boing"]=st2(np.sin(2*np.pi*(170*t_+(9*np.sin(2*np.pi*7*t_)*np.exp(-t_*4))))*np.exp(-t_*5)*.22)
M=np.zeros((int(TOT*SR),2),np.float32)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);r=lambda x:np.sqrt((x**2).mean())
bg=lambda d:fade(bed(d,.05),.2,.6);O=AL+IN;IR=jb.R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"
put(vs(0,9.62),0);put(bg(AL),0);put(S["boom"],0)
for x,_,_ in LA[1:]: put(S["whoosh"],x);put(S["ding"],x+.2,.8)
put(load(IR),AL);put(vs(B0,B1),O);put(vs(B2,B3),O+P2)
bt=fade(load("bite_raw.wav",0,BT,"highpass=f=100,afftdn=nr=8:nf=-38,equalizer=f=3000:t=q:w=1.0:g=2,acompressor=threshold=-22dB:ratio=3:attack=8:release=150:makeup=2,loudnorm=I=-16:TP=-1.5"),.05,.25);put(bt,O+BS,min(1.3,r(vo)/max(r(bt),1e-4)))
put(bg(TOT-O),O);put(load(jb.R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
for a,_,_ in L: put(S["whoosh"],O+a,.7);put(S["ding"],O+a+.25,.6)
for x,n in [(17.3,"whoosh"),(19.3,"ding"),(23.2,"ding"),(25.8,"stamp"),(28.24,"whoosh"),(29.14,"ding"),(30.17,"whoosh"),(31.38,"ding"),(32.25,"stamp"),(35.9,"whoosh"),(38.6,"whoosh"),(40.2,"boing"),(40.2,"stamp"),(44.4,"whoosh"),(48.45,"stamp"),(49.0,"boing"),(57.45,"stamp"),(B2,"whoosh"),(69.53,"ding"),(72.93,"ding"),(76.27,"ding"),(78.19,"ding"),(83.5,"whoosh"),(85.57,"ding"),(86.99,"whoosh"),(88.22,"stamp"),(88.3,"boing"),(89.2,"boom"),(91.62,"ding"),(92.86,"ding"),(93.9,"ding"),(96.92,"ding"),(105.65,"whoosh")]: put(S[n],O+v(x),.9)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix_169.wav"],input=M.tobytes())
if os.environ.get("AUDIO"): sys.exit()
out="1_YouTube_Long_Bhavnagar_Khandani_16x9.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i","mix_169.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","5M","-bufsize","12M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SA,"A",w)
e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",IR,"-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout);play(SC,"C",w);E_=endcard()
for _ in range(int(5.3*FPS)): w(E_)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
