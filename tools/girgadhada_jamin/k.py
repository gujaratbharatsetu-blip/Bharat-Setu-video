# Gir Gadhada lion cubs case, part 3 (bail rejected), long 16:9: python3 k.py [preview seconds...]
import sys,os;ST=[float(x) for x in sys.argv[1:]]
import logo0;logo0.mk(.8)
import jb,numpy as np,cv2,subprocess
from PIL import Image,ImageDraw,ImageFilter
from gfx import *
import gfx,gs
V=False;T=Theme(V,"ગીર ગઢડા, જિ. ગીર સોમનાથ");W,H=T.W,T.H;C=T.card
AL,IN=9.05,4.3;B0,B1,B2,B3=9.2,47.82,47.98,127.95;BT=5.45  # voice pieces and bite length
BS=B1-B0+.3;P2=BS+BT+.3;END=P2+B3-B2;TOT=AL+IN+END+5.3
def v(x): return x-B0 if x<B1+.05 else x-B2+P2
A_=jb.R+"assets/"
SRC={"B":"clip_b.mp4","A":"clip_a.mp4","CB":"court_building.jpg","BD":"court_board.jpg","LN":A_+"graphics/gir_lions/lioness_portrait_vivek_doshi.jpg","L2":A_+"graphics/gir_lions/lioness_side_vivek_doshi.jpg","AR1":"ar1.mp4","AR2":"ar2.mp4","AR3":"ar3.mp4","AR4":"ar4.mp4","DF":"df1.jpg","DC":"dc.jpg"}
class Clip:
    def __init__(s,p):
        s.p,s.i,s.c=p,-1,None;s.st=None if p.endswith("mp4") else cv2.imread(p)
        if s.st is not None and s.st.shape[1]<1900: k=1920/s.st.shape[1];s.st=cv2.resize(s.st,None,fx=k,fy=k,interpolation=cv2.INTER_LANCZOS4)
    def at(s,t):
        if s.st is not None: return s.st
        n=max(0,int(t*30+.01))
        if s.c is None or n<s.i or n>s.i+90: s.c=cv2.VideoCapture(s.p);s.c.set(cv2.CAP_PROP_POS_FRAMES,n);s.i=n-1
        while s.i<n:
            ok,f=s.c.read();s.i+=1
            if ok:s.f=f
        return s.f
def mutef(q): return cv2.addWeighted(q,.72,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.28,-3)
def pfit(f,z=1.0):
    """portrait clip on a 16:9 frame: blurred fill behind, the whole clip upright in the middle"""
    bg=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(f,(96,54)),(0,0),5),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.55)
    h=int((H-T.bh)*z);w=int(f.shape[1]*h/f.shape[0]);q=cv2.resize(f,(w,h),interpolation=cv2.INTER_CUBIC);q=cv2.addWeighted(q,1.4,cv2.GaussianBlur(q,(0,0),3),-.4,0)
    y0=(h-(H-T.bh))//2;q=q[y0:y0+H-T.bh];x=150;bg[0:H-T.bh,x-6:x+w+6]=255;bg[0:H-T.bh,x:x+w]=q;return bg
def lab(t):
    f=F(32,0);w=int(tl(t,f))+40;l=Image.new("RGBA",(w,62));d=ImageDraw.Draw(l);d.rounded_rectangle((0,0,w-1,61),10,fill=(20,20,26,205));d.text((w/2,33),t,font=f,fill="white",anchor="mm");return np.array(l)
LG_=lab("ગ્રાફિક્સ");LF=lab("ફાઇલ ફોટો");LV=lab("વાયરલ વીડિયો");LO=lab("અગાઉના દૃશ્યો")
def head():
    a,b="ગીર ગઢડા","જિ. ગીર સોમનાથ";f,g=F(100),F(38,0);w=int(max(tl(a,f),tl(b,g)))+70;h=160;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
def desk(z=1.0):
    N,P="રજાક નાયા","જિલ્લા પત્રકાર, ગીર સોમનાથ";f=F(50*z,0);g=F(50*z);k=F(38*z,0);a=int(tl("અહેવાલ",f)+56*z);w=a+int(max(tl(N,g),tl(P,k))+64*z);h=int(150*z);p=30
    im=shadowed(w,h,p,16);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),16,fill="white");d.rounded_rectangle((p,p,p+a,p+h),16,fill=RED);d.rectangle((p+a-18,p,p+a,p+h),fill=RED)
    x=p+a+(w-a)/2;d.text((p+a/2,p+h/2+3),"અહેવાલ",font=f,fill="white",anchor="mm");d.text((x,p+h*.36),N,font=g,fill=DK,anchor="mm");d.text((x,p+h*.76),P,font=k,fill=RED,anchor="mm");return np.array(im)
HD=head();RP=desk();CL={n:Clip(p) for n,p in SRC.items()}
# hook
LA=[(0,2.5,C("પોતે નામ બોલે, ગામ બોલે!",[("વાયરલ ",0),("વીડિયોમાં",1)])),(2.6,5.75,C("દલીલ: વીડિયો AIનો?",[("ગીર ગઢડા ",0),("કોર્ટમાં",1)])),(5.85,7.4,C("જજે શું જવાબ આપ્યો?",[("સિંહબાળ ",0),("કેસ",1)])),(7.5,AL+1,C("જુઓ પૂરો અહેવાલ",[("ભારત સેતુ ",0),("ન્યૂઝ",1)]))]
SA=[("B",0,1,0,2.56,(1.0,.5,.5)),("CB",0,1,2.56,5.82,(1.0,.5,.3)),("BD",0,1,5.82,7.45,(1.0,.5,.5)),("A",0,.9,7.45,AL,(1.0,.5,.4))]
L=[]
def KV(a,b,*x,**k): L.append((v(a),v(b),C(*x,**k)))
KV(9.3,11.1,"ગીર ગઢડા",[("જિલ્લો ",0),("ગીર સોમનાથ",1)]);KV(11.2,14.15,"સિંહબાળ કેસ: ભાગ 3",[("ઘોડાવડી ",0),("નેસ",1)])
KV(18.7,19.85,"ગીર ગઢડા કોર્ટ",[("જ્યુડિશિયલ મેજિસ્ટ્રેટ ",0),("ફર્સ્ટ ક્લાસ",1)])
KV(29.9,33.4,"આરોપ",[("રાહવાળા વિસ્તાર, ",0),("ગીર અભયારણ્ય",1)]);KV(33.5,36.0,"બે સિંહબાળ ઉપાડ્યાં?",[("હાથમાં ",0),("રમાડ્યાં (આરોપ)",1)])
KV(36.1,37.55,"23 ડિસેમ્બર: ધરપકડ",[("વન વિભાગની ",0),("કાર્યવાહી",1)]);KV(37.7,39.85,"26 સુધી રિમાન્ડ",[("વન વિભાગની ",0),("કસ્ટડી",1)]);KV(94.8,97.05,"વન વિભાગ, તમારો વારો!",[("હવે સવાલ ",0),("તમને",1)]);KV(39.9,41.8,"બચાવ પક્ષની દલીલ",[("કોર્ટમાં ",0),("શું કહ્યું?",1)])
L.append((BS+.1,BS+BT-.1,C("પોતે જ નામ બોલે છે!",[("વાયરલ વીડિયોનો ",0),("અવાજ",1)],chip="સાંભળો")))
KV(106.4,108.55,"રિમાન્ડમાં મળ્યું શું?",[("3 દિવસના ",0),("રિમાન્ડ",1)]);KV(108.65,113.5,"બોર્ડથી બચ્ચાં સચવાય?",[("\"સિંહ ગુજરાતનું ",0),("ગૌરવ\"",1)])
KV(121.6,125.35,"જામીન નામંજૂર",[("ગીર ગઢડા કોર્ટ, ",0),("29 ડિસેમ્બર 2026",1)]);KV(125.45,B3,"ભાગ 4 ક્યારે?",[("ફોલો કરો: ",0),("ભારત સેતુ ન્યૂઝ",1)])
gfx.MapScene.PIN=(607,912);ms=MapScene(T)
G={"PREV":gs.prev(),"ORD":gs.order(),"TL":gs.timeline(),"ARG":gs.arg(),"AIQ":gs.aiq(),"DUHA":gs.duha(),"CRT":gs.crt(),"LAW":gs.law(),"PROV":gs.prov(),"ASK":gs.ask(),"MIN":gs.minister()}
def g(k,a,b,*x): return (k,0,1,v(a),v(b),x)
def c_(k,s0,sp,a,b,z=(1.0,.5,.5)): return (k,s0,sp,v(a),v(b),z)
SC=[g("MAP",B0,11.15),c_("DC",0,1,11.15,14.2,(1.0,.5,.42)),g("PREV",14.2,18.6,14.2,15.8,17.2),c_("CB",0,1,18.6,19.88,(1.0,.5,.3)),g("ORD",19.88,26.7,19.88,19.9,22.1,25.3),
g("TL",26.7,29.84,26.7),c_("B",12.0,1,29.84,36.06),("AR1",0,.68,v(36.06),v(39.88),(1.0,.5,.5)),("A",0,.55,v(39.88),v(41.85),(1.0,.5,.4)),g("ARG",41.85,B1+.04,41.85,43.5,45.1,45.9),
("B",0,1,BS,BS+BT+.3,(1.0,.5,.5)),
g("AIQ",B2,57.4,B2,49.9,51.3,52.45,54.2),g("DUHA",57.4,73.25,57.4,59.2,61.9,65.5,69.2),g("CRT",73.25,82.3,73.25,74.8,77.3,80.9),g("LAW",82.3,88.2,82.3,83.6,85.3),
g("PROV",88.2,94.72,88.2,90.68,93.0),("AR2",.4,.7,v(94.72),v(97.1),(1.0,.5,.5)),g("ASK",97.1,106.38,97.1,98.46,101.08,103.56),("AR4",0,1,v(106.38),v(108.6),(1.0,.5,.5)),c_("L2",0,1,108.6,113.55,(1.0,.5,.5)),
g("MIN",113.55,121.52,113.55,116.86,118.66,120.44),("AR3",0,.9,v(121.52),v(125.42),(1.0,.5,.5)),c_("DF",0,1,125.42,B3+.05,(1.0,.5,.5))]
def raw(s,t):
    k=s[0];u=max(0,t-s[3]);D=s[4]-s[3]
    if k=="MAP": return ms.frame(t,s[3],s[4])
    if k in G:
        q=[v(x)-s[3] if x>=B0 else 0 for x in s[5]];q=[max(0,x) for x in q];i=max(j for j,x in enumerate(q) if u>=x-1e-6);a=G[k][STATE0.get(id(s),0)+i];w=u-q[i]
        return cv2.addWeighted(a,w/.2,G[k][STATE0.get(id(s),0)+i-1],1-w/.2,0) if i and w<.2 else a.copy()
    f=CL[k].at(s[1]+u*s[2])
    if k=="B": q=pfit(f,1+.04*u/D)
    else: z,cx,cy=s[5];q=T.fit(f,cx,cy,z*(1+.06*u/D),0)
    return mutef(q) if s in SA else q
STATE0={}
for s in SC:
    if s[0]=="TL" and abs(s[3]-v(36.06))<.01: STATE0[id(s)]=1
RT=v(121.6)
def wmark(fr,g,R=0):
    k=g%5;x,y=[(40+R,300),(40+R,420)][int(g//5)%2];T.blit(fr,T.wm,x,y,.8*min(1,k/.4,(5-k)/.4))
def over(fr,part,t,s):
    G_=t if part=="A" else AL+IN+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G_)
    if s[0] in G: T.blit(fr,LG_,20,20)
    elif s[0]!="MAP":
        if not s[0].startswith('AR'): wmark(fr,G_,1300 if s[0]=='B' else 0)
        else: T.blit(fr,LO,20,H-T.bh-80)
        if s[0] in("LN","L2"): T.blit(fr,LF,20,H-T.bh-80)
        if s[0]=="B" and part=="C": T.blit(fr,LV,20,H-T.bh-80)
    if part=="A": T.blit(fr,HD,6,0)
    T.cards(fr,LA if part=="A" else L,t)
    if part=="C" and RT<=t<v(125.42): i=ease((t-RT)/.35);T.blit(fr,RP,20-600*(1-i),30,i)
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
put(vs(0,8.95),0);put(bg(AL),0);put(S["boom"],0)
for x,_,_ in LA[1:]: put(S["whoosh"],x);put(S["ding"],x+.2,.8)
put(load(IR),AL);put(vs(B0,B1),O);put(vs(B2,B3),O+P2)
bt=fade(load("clip_b.mp4",0,BT,jb.BITE_AF),.05,.25);put(bt,O+BS,min(1.3,r(vo)/max(r(bt),1e-4)))
put(bg(v(57.4)),O);put(bg(TOT-O-v(73.2)),O+v(73.2))
du=fade(load(jb.R+"assets/music/lokdayro_instrumental_90s.mp3",4,4+16.4,"loudnorm=I=-16:TP=-1.5"),.5,1.0);put(du,O+v(57.2),.26*r(vo)/max(r(du),1e-4))
put(load(jb.R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
for a,_,_ in L: put(S["whoosh"],O+a,.7);put(S["ding"],O+a+.25,.6)
for x,n in [(14.2,"whoosh"),(15.8,"ding"),(17.2,"stamp"),(19.9,"whoosh"),(22.1,"ding"),(25.3,"stamp"),(25.35,"boom"),(26.7,"whoosh"),(36.06,"ding"),(37.64,"ding"),(41.85,"whoosh"),(43.5,"ding"),(45.1,"ding"),(45.9,"boing"),(B2,"whoosh"),(49.9,"ding"),(51.3,"ding"),(52.45,"ding"),(54.2,"stamp"),(54.25,"boing"),(57.4,"whoosh"),(73.25,"whoosh"),(74.8,"ding"),(77.3,"ding"),(80.9,"stamp"),(82.3,"whoosh"),(83.6,"boom"),(85.3,"stamp"),(88.2,"whoosh"),(90.68,"whoosh"),(93.0,"stamp"),(93.05,"boing"),(94.72,"boom"),(98.46,"ding"),(101.08,"ding"),(103.56,"stamp"),(113.55,"whoosh"),(116.86,"ding"),(118.66,"stamp"),(120.44,"ding")]: put(S[n],O+v(x),.9)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix_169.wav"],input=M.tobytes())
if os.environ.get("AUDIO"): sys.exit()
out="1_YouTube_Long_GirGadhada_Sinhbal_Bhag3_16x9.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i","mix_169.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","5M","-bufsize","12M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SA,"A",w)
e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",IR,"-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout);play(SC,"C",w);E_=endcard()
for _ in range(int(5.3*FPS)): w(E_)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
