# Dwarka museum roof, long 16:9: python3 k.py 169 [preview seconds]
import sys;MODE=sys.argv[1];ST=[float(x) for x in sys.argv[2:]]
import logo0;logo0.mk(.8)
import jb,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
from gfx import *
import gfx
from sc import *
import repcard
V=False;T=Theme(V,"દ્વારકા, જિ. દેવભૂમિ દ્વારકા");W,H=T.W,T.H;C=T.card
AL,IN=8.1,4.3
PC=[("voice",8.75,41.6,.08),("b1",28.38,34.38,.1),("voice",42.12,90.45,.08),("b2",86.70,96.62,.1),("voice",90.85,103.86,.15)]
OF=[];_x=0
for p in PC: OF.append(_x);_x+=p[2]-p[1]+p[3]
END=_x;TOT=AL+IN+END+5.3
def v(x):
    for p,o in zip(PC,OF):
        if p[0]=="voice" and p[1]-.6<=x<=p[2]+.1: return o+x-p[1]
    raise ValueError(x)
rp=lambda x:v(101.6)+x
class Clip:
    def __init__(s,n): s.p,s.i,s.c=f"{n}.mp4",-1,None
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
LG_=tag("ગ્રાફિક્સ (પ્રતીકાત્મક)")
def head():
    a,b="દ્વારકા","જિ. દેવભૂમિ દ્વારકા";f,g=F(100),F(38,0);w=int(max(tl(a,f),tl(b,g)))+70;h=160;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
HD=head();HX,HY=6,0
CL={n:Clip(n) for n in("ext","fall","load","top","vpal")}
IM={n:cv2.imread(n+".jpg") for n in("kamal_front","kamal_close","temple","sankul")}
SH=SC_(T)
def nm(n,p):
    f,g=F(54),F(40,0);w=int(max(tl(n,f),tl(p,g)))+80;h=140;im=shadowed(w,h,20,16);d=ImageDraw.Draw(im);d.rounded_rectangle((20,20,20+w,20+h),16,fill="white");d.rounded_rectangle((20,20,38,20+h),8,fill=RED);d.text((62,20+46),n,font=f,fill=RED,anchor="lm");d.text((62,20+104),p,font=g,fill=DK,anchor="lm");return np.array(im)
NP=nm("પાલ આંબલિયા","કોંગ્રેસ નેતા")
LA=[(0,1.62,C("93 કરોડની છત!",[("દ્વારકાનું ",0),("શ્રીકૃષ્ણ મ્યુઝિયમ",1)])),(1.72,3.85,C("રિબિન પહેલાં છત કપાઈ!",[("લોકાર્પણ ",0),("બાકી હતું",1)])),(3.95,6.65,C("અંદર ચાલતું શું હતું?",[("છત પડી ",0),("ત્યારે",1)])),(6.77,AL+1,C("જવાબ અંદર છે!",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
SA=[("ext",2.0,1,0,1.68,(1,.5,.5)),("fall",.55,1,1.68,3.95,(1,.5,.5)),("top",3.0,1,3.95,6.7,(1.1,.5,.5)),("fall",3.6,1,6.7,AL,(1,.5,.5))]
L=[];NMS=[]
def KV(a,b,*x): L.append((v(a),v(b),C(*x)))
gfx.MapScene.PIN=(222,592);ms=MapScene(T)
KV(8.85,10.6,"દ્વારકા",[("દેવભૂમિ દ્વારકા ",1),("જિલ્લો",0)]);KV(10.8,12.6,"શ્રીકૃષ્ણ મ્યુઝિયમ",[("ભગવાન ",0),("શ્રીકૃષ્ણના નામે",1)]);KV(12.85,14.95,"93 કરોડ",[("આશરે ખર્ચ: ",0),("92.70 કરોડ રૂપિયા",1)])
KV(17.2,19.05,"લોકાર્પણ બાકી!",[("રિબિન પણ ",0),("તૈયાર",1)]);KV(19.3,20.95,"છતને ઉતાવળ!",[("નેતાજી ",0),("પાછળ રહી ગયા",1)]);KV(23.25,25.1,"નેતાજી આવે છે?",[("એ પહેલાં ",0),("છત આવી ગઈ!",1)]);KV(25.3,27.65,"છતનો એક ભાગ પડ્યો",[("એટ્રિયમની છતનું ",0),("માળખું",1)]);KV(27.85,31.1,"જાનહાનિ ટળી",[("ત્યારે ત્યાં ",0),("કોઈ નહોતું",1)])
KV(37.5,41.5,"સરકારને સીધો સવાલ",[("પાલ આંબલિયા, ",0),("કોંગ્રેસ નેતા",1)])
L.append((OF[1]+.15,OF[1]+5.9,C("કમલમની છત કેમ નહીં?",[("પાલ આંબલિયાનો ",0),("સવાલ",1)])))
KV(42.4,47.7,"શ્રી દ્વારકેશ કમલમ્",[("ભાજપ કાર્યાલય, ",0),("દેવભૂમિ દ્વારકા જિલ્લો",1)]);KV(48.15,51.3,"છત પણ અડીખમ!",[("થાંભલા પણ ",0),("અડીખમ",1)]);KV(51.55,53.6,"સિમેન્ટ જાય છે ક્યાં?",[("મજબૂત ",1),("સિમેન્ટ",0)])
KV(53.85,59.2,"40% થી 60% ભ્રષ્ટાચાર?",[("પાલ આંબલિયાનો ",0),("આક્ષેપ",1)]);KV(64.3,65.9,"સમિતિઓ ઘણી!",[("તપાસ પર ",0),("તપાસ",1)]);KV(66.05,67.45,"પકડાયા કેટલા?",[("પાલ આંબલિયાનો ",0),("સવાલ",1)])
KV(67.8,69.85,"આ આક્ષેપ છે",[("પાલ ",0),("આંબલિયાના",1)]);KV(69.98,73.05,"ભાજપનો જવાબ?",[("હજી અમારા ",0),("ધ્યાનમાં આવ્યો નથી",1)]);KV(73.45,76.4,"ચાલતું શું હતું?",[("છત પડી ",0),("ત્યારે",1)])
KV(76.75,80.6,"ભાર ખમવાની ચકાસણી!",[("અહેવાલો મુજબ, ",0),("ત્યારે જ છત પડી",1)]);KV(83.3,84.8,"દેખરેખ નાપાસ!",[("પરીક્ષા ",0),("છતની હતી",1)]);KV(85.2,87.7,"સાચું કારણ?",[("હજી ",0),("જાહેર થયું નથી",1)]);KV(87.95,90.4,"ગાંધીનગરથી ટીમ",[("તપાસ માટે ",0),("નીકળી",1)])
L.append((OF[3]+.4,OF[3]+9.8,C("ભાજપ સરકારની છત?",[("પાલ આંબલિયાના ",0),("પ્રહાર",1)])))
KV(90.95,93.4,"મુખ્યમંત્રીને સવાલ",[("ભૂપેન્દ્ર પટેલ ",1),("જવાબ આપે",0)]);KV(93.6,96.0,"જવાબદાર કોણ?",[("93 કરોડની ",0),("છતનો",1)]);KV(96.2,97.6,"નામ જાહેર થશે?",[("કે પછી ",0),("ભીનું સંકેલાશે?",1)]);KV(98.0,100.2,"રિપોર્ટ પણ દબાશે?",[("કાટમાળ ",1),("નીચે",0)])
SC=[]
def S(k,a,b,src=0,sp=1,z=(1,.5,.5)): SC.append((k,src,sp,a,b,z))
def SV(k,a,b,*r): S(k,max(0,v(a)),v(b),*r)
SV("MAP",8.75,10.7);SV("temple",10.7,12.75,0,1,(1.0,.5,.36));SV("ext",12.75,15.05,0);SV("PCT",15.05,17.1);SV("ext",17.1,19.2,5.6,1,(1.45,.5,.62));SV("fall",19.2,21.05,0);SV("CLOCK",21.05,23.2);SV("ext",23.2,25.2,2.4);SV("top",25.2,27.75,.05);SV("fall",27.75,31.25,3.0)
SV("P1",31.25,37.2);SV("vpal",37.2,41.68,35.6,1,(1.35,.5,.42));S("vpal",OF[1],OF[2],28.38,1,(1.12,.52,.45))
SV("kamal_front",42.12,47.9,0,1,(1.0,.5,.4));SV("kamal_close",47.9,51.45,0,1,(1.05,.5,.45));SV("CEM",51.45,53.7);SV("vpal",53.7,59.3,40.2,1,(1.35,.5,.42));SV("GAU",59.3,62.9);SV("FILE",62.9,67.6);SV("kamal_front",67.6,73.2,0,1,(1.25,.5,.35));SV("top",73.2,76.5,3.0);SV("load",76.5,80.75,.3);SV("EXAM",80.75,84.95);SV("fall",84.95,87.75,3.6);SV("sankul",87.75,90.53,0,1,(1.0,.5,.42));S("vpal",OF[3],OF[4],86.70,1,(1.12,.52,.45))
SV("GOV",90.85,97.75);SV("BURY",97.75,100.35);SV("SAY",100.35,101.45);SV("ext",101.45,103.9,4)
SC[-1]=SC[-1][:4]+(END,)+SC[-1][5:]
S_=[]
def raw(s,t):
    k=s[0];u=max(0,t-s[3]);D=s[4]-s[3]
    if k in IM: z,cx,cy=s[5];return T.fit(IM[k],cx,cy,z*(1+.07*u/D),0)
    if k.isupper():
        r=lambda x:v(x)-s[3]
        return dict(MAP=lambda:ms.frame(t,s[3]-.3,s[4]),PCT=lambda:SH.pct(u,D),CLOCK=lambda:SH.clock(u,D),P1=lambda:SH.two(SH.p,u,r(33.95)),CEM=lambda:SH.cement(u,D),GAU=lambda:SH.two(SH.g,u,1.7,SH.gs),FILE=lambda:SH.files(u,r(66.05)),EXAM=lambda:SH.examf(u,r(82.75)),GOV=lambda:SH.gov(u,D),BURY=lambda:SH.bury(u,D),SAY=lambda:SH.say(u,D))[k]()
    f=CL[k].at(s[1]+u*s[2]);z,cx,cy=s[5];q=T.fit(f,cx,cy,z*(1+(.04*u/D if k=="vpal" else 0)),0);return mutef(q) if s in SA else q
RP=np.array(repcard.rep());GF={"ext","fall","load","top","PCT","CLOCK","P1","CEM","GAU","FILE","EXAM","BURY"}
def over(fr,part,t,s):
    G=t if part=="A" else AL+IN+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G)
    if s[0] in GF: T.blit(fr,LG_,20,930)
    if s[0]!="MAP": T.blit(fr,T.wm,1500,944,.7)
    if part=="A" or (s[0] in("ext","fall","top","load") and t<rp(-.3)): T.blit(fr,HD,HX,HY)
    if s[0]=="vpal": T.blit(fr,NP,20,20,ease((t-s[3])/.3))
    T.cards(fr,LA if part=="A" else L,t)
    if part=="C" and t>=rp(-.1): i=ease((t-rp(-.1))/.35);T.blit(fr,RP,20-700*(1-i),30,i)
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
def crash(d=2.2):
    g=np.random.default_rng(4);n=int(d*SR);t=np.arange(n)/SR;w=g.standard_normal(n);lo=np.convolve(w,np.ones(220)/220,"same");md=np.convolve(w,np.ones(24)/24,"same")
    x=lo/abs(lo).max()*np.exp(-t*2.2)*.55+md/abs(md).max()*np.exp(-t*5)*.35
    for f in(430,690,1130,1710): x+=.05*np.sin(2*np.pi*f*t)*np.exp(-t*6)
    for q in g.uniform(.1,1.4,26): k=int(q*SR);m=min(900,n-k);x[k:k+m]+=g.standard_normal(m)*np.exp(-np.arange(m)/120)*.16*np.exp(-q*1.5)
    return st2(x*.75)
def creak(d=.8):
    t=np.arange(int(d*SR))/SR;return st2(np.sign(np.sin(2*np.pi*(90*t+30*t*t)))*np.sin(2*np.pi*310*t)*np.sin(np.pi*t/d)**2*.07)
S["crash"]=crash();S["creak"]=creak()
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)])
bg=lambda T:fade(bed(T,.05),.2,.6)
O=AL+IN;IR=jb.R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"
put(vs(0,8.05),0);put(bg(AL),0);put(S["boom"],0);put(S["creak"],1.6);put(S["crash"],3.05,.6)
for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.2,.8)
put(load(IR),AL);rms=lambda x:np.sqrt((x[np.abs(x).max(1)>.02]**2).mean());rv=rms(vo)
for p,o in zip(PC,OF):
    if p[0][0]=="b": x=load("/mnt/user-data/uploads/634a2ad4-1000315476.mp4",p[1],p[2],jb.BITE_AF);x=x*min(3,rv/rms(x))
    else: x=vo[int(p[1]*SR):int(p[2]*SR)]
    put(fade(x,.02,.05),O+o)
put(bg(TOT-O),O);put(load(jb.R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
for a,_,_ in L: put(S["whoosh"],O+a,.7);put(S["ding"],O+a+.25,.5)
for x,n,g in [(15.1,"whoosh",.8),(16.2,"ding",.8),(18.9,"creak",1),(20.1,"crash",.35),(21.6,"ding",.9),(26.6,"crash",.55),(31.3,"whoosh",.8),(33.95,"boing",1),(35.9,"stamp",.8),(47.95,"stamp",.8),(50.6,"boing",.8),(52.6,"boing",1),(59.3,"whoosh",.8),(61.0,"stamp",.8),(66.05,"boom",.7),(66.4,"boing",.9),(76.95,"stamp",.8),(77.45,"stamp",.8),(77.95,"stamp",.8),(78.45,"stamp",.8),(78.95,"stamp",.8),(79.2,"creak",1),(80.35,"crash",.5),(80.8,"whoosh",.8),(82.75,"stamp",1),(82.85,"boing",.9),(90.9,"boom",.9),(98.4,"stamp",.8),(98.8,"stamp",.8),(99.2,"stamp",.8),(100.4,"ding",.9),(101.6,"whoosh",.8)]: put(S[n],O+max(0,v(x)),g)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix_169.wav"],input=M.tobytes())
import os
if os.environ.get("AUDIO"): sys.exit()
out="1_YouTube_Long_Dwarka_Museum_Chhat_16x9.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","5M","-bufsize","12M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SA,"A",w)
e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",IR,"-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout);play(SC,"C",w);E_=endcard()
for _ in range(int(5.3*FPS)): w(E_)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
