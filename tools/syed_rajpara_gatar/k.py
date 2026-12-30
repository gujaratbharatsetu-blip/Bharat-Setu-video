# Syed Rajpara (Una, Gir Somnath) sewage story: 16:9 long video. python3 k.py [preview seconds...]
import sys,os,math,subprocess
from PIL import Image,ImageDraw,ImageFilter
import numpy as np,cv2
import jb
LOGO=jb.R+"assets/brand/newyear_2027/logo_toli_both.webm"
def lg(w):
    q=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-c:v","libvpx-vp9","-i",LOGO,"-t","24","-vf","fps=30,scale=490:296:flags=lanczos","-f","rawvideo","-pix_fmt","rgba","-"],capture_output=True).stdout,np.uint8)
    return q.reshape(-1,296,490,4)
jb.santa=lg
from gfx import *
STILL=[float(x) for x in sys.argv[1:]];T=Theme(False,"સૈયદ રાજપરા, તા. ઉના, જિ. ગીર સોમનાથ");W,H=T.W,T.H;T.SX,T.SY=1422,8
NAME="Syed_Rajpara_Gatar"
AL,IN,V0=7.0,4.3,7.35
BITE=(57.9,68.7);BD=BITE[1]-BITE[0];CUT=31.95;VE=116.3;GAP=.25
EX=BD+2*GAP
def B(v): return v-V0+(EX if v>CUT else 0)
BS=CUT-V0+GAP;BE=BS+BD
END=B(VE);TOT=AL+END+IN+5.3
def _wm(fr,G):
    w=T.wm.shape[1];P=[(50,830),(W-w-50,850),(50,880),(W-w-50,820)];k=G%5;x,y=P[int(G//5)%4];T.blit(fr,T.wm,x,y,.8*min(1,k/.4,(5-k)/.4))
T.watermark=_wm
C_=T.card;WB=np.dstack([np.repeat(np.linspace(255,226,H)[:,None],W,1).astype(np.uint8)]*3)
def tag(t):
    f=F(32,0);w=int(tl(t,f))+40;im=Image.new("RGBA",(w,54));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,53),9,fill=(25,25,30,215));d.text((w/2,29),t,font=f,fill="white",anchor="mm");return np.array(im)
def txt(d,x,y,s,z,c=DK,b=1,an="mm",mw=None):
    f=F(z,b)
    while mw and d.textlength(s,f)>mw: f=F(f.size-2,b)
    d.text((x,y),s,font=f,fill=c,anchor=an)
def layer(fn): im=Image.new("RGBA",(W,H));fn(im,ImageDraw.Draw(im));return np.array(im)
def pop(fr,a,cx,cy,u):
    if u<=0:return
    z=ease(u/.3)*(1+.12*math.sin(min(1,u/.3)*math.pi));q=cv2.resize(a,None,fx=max(.05,z),fy=max(.05,z),interpolation=cv2.INTER_AREA) if u<.32 else a;T.blit(fr,q,cx-q.shape[1]/2,cy-q.shape[0]/2,min(1,u/.15))
def box(w,h,fn,hot=0):
    im,d,p=base(w,h)
    if hot: d.rounded_rectangle((p,p,p+w,p+h),22,fill=RED)
    fn(im,d,p);return np.array(im)
def pan(e,a_,b_,hot=0,w=560): return box(w,560,lambda im,d,p:(im.alpha_composite(emoji(e,210),(int(p+w/2-105),p+40)),txt(d,p+w/2,p+355,a_,82,"white" if hot else DK,mw=w-50),txt(d,p+w/2,p+470,b_,62,"white" if hot else GR,0,mw=w-50)),hot)
hd=lambda s,c=DK:layer(lambda im,d:txt(d,715,120,s,104,c,mw=1320))
def multi(head,ps,note=None):
    n=len(ps);xs={1:(960,),2:(540,1380),3:(330,960,1590)}[n]
    def f(t,x,y):
        fr=WB.copy();T.blit(fr,head,0,0,min(1,(t-x)/.25))
        for (a,tt),cx in zip(ps,xs): pop(fr,a,cx,590,t-tt)
        if note is not None: T.blit(fr,note,(W-note.shape[1])//2,930,ease((t-x-.3)/.3))
        return fr
    return f
MapScene.PIN=(667,928);MS=MapScene(T)
KL=box(720,170,lambda im,d,p:(txt(d,p+360,p+62,"સૈયદ રાજપરા",88,RED),txt(d,p+360,p+136,"તા. ઉના, જિ. ગીર સોમનાથ",40,GR,0)))
def MAP(t,a,b): fr=MS.frame(t,a-.5,b);pop(fr,KL,W/2+430,H*.46-60,t-a-.5);return fr
HEALTH=multi(hd("ગામને શું તકલીફ?",RED),[(pan("👃","દુર્ગંધ","ગલીએ ગલીએ"),B(17.0)),(pan("🗑️","ગંદકી","રસ્તા પર પાણી"),B(17.8)),(pan("🧒","આરોગ્યની","ચિંતા",1),B(19.2))])
REP2=multi(hd("રજૂઆત ક્યાં કરી?"),[(pan("🏛️","સરપંચ","મૌખિક રજૂઆત"),B(27.4)),(pan("📒","તલાટી","અનેક વખત",1),B(28.6))],tag("ગ્રામજનોના જણાવ્યા મુજબ"))
ETV=multi(hd("જૂની ફાઈલ: જુલાઈ 2024",RED),[(pan("🏫","2011","માધ્યમિક શાળા મંજૂર"),B(37.6)),(pan("🧱","મકાન","ત્યારે નહોતું",1),B(43.4)),(pan("🛖","શેલ્ટર હાઉસ","માં ભણતાં બાળકો"),B(45.8))],tag("સ્ત્રોત: ETV ભારત, 10 જુલાઈ 2024"))
POL=multi(hd("સરકાર ધારે તો!"),[(pan("👮","પોલીસ સ્ટેશન","મંજૂર",0,760),B(49.3))],tag("સ્ત્રોત: જય હિન્દ, 21 સપ્ટેમ્બર 2026"))
def num(head,big,sub,note):
    N=layer(lambda im,d:(txt(d,715,160,head,92,DK,mw=1330),txt(d,960,820,sub,82,DK,mw=1700)));NT=tag(note)
    def f(t,a,b,at):
        fr=WB.copy();T.blit(fr,N,0,0,min(1,(t-a)/.25));u=ease((t-at)/1.0)
        if t>=at:
            im=Image.new("RGBA",(1800,360));d=ImageDraw.Draw(im);d.text((900,190),big(u),font=F(235),fill=RED,anchor="mm");T.blit(fr,np.array(im),60,290)
        T.blit(fr,NT,(W-NT.shape[1])//2,930);return fr
    return f
_n=num("આ જ તાલુકાનું નવાબંદર",lambda u:f"{int(round(11*u))} દિવસ","પીવાનું પાણી બંધ","ફેબ્રુઆરી 2026ના અહેવાલ મુજબ (ETV ભારત)")
def NAVA(t,a,b): return _n(t,a,b,B(61.6))
BOTH=multi(hd("બે ગામ, બે દુઃખ",RED),[(pan("🚰","નવાબંદર","પાણી આવતું નથી",0,680),B(66.9)),(pan("🚽","સૈયદ રાજપરા","પાણી જતું નથી",1,680),B(68.9))])
_m=num("ગામડાંના ગંદા પાણી માટે",lambda u:f"₹{int(round(50*u))} કરોડ","નવી જોગવાઈ (2026-27)","ગુજરાત બજેટ 2026-27")
def BUD(t,a,b): return _m(t,a,b,B(73.0))
_g=num("ગુજરાતનાં ગામ",lambda u:f"{int(round(17973*u)):,}","એટલાં ગામમાં વહેંચો તો?","સ્ત્રોત: ભારત સરકાર (PIB), ફેબ્રુઆરી 2026")
def VIL(t,a,b): return _g(t,a,b,B(76.8))
_p=num("ગામ દીઠ સરેરાશ",lambda u:f"આશરે ₹{int(round(28*u))},000","એમાં ગટર બને કે ફક્ત ઢાંકણું?","અંદાજ: ફક્ત નવી ₹50 કરોડની જોગવાઈ ÷ 17,973 ગામ")
def PER(t,a,b): return _p(t,a,b,B(81.0))
LAW=multi(hd("કાયદો શું કહે છે?",RED),[(pan("🏗️","ગટર","બનાવવી",0,620),B(87.4)),(pan("🧹","સાફ","રાખવી",0,620),B(88.5)),(pan("⚖️","ફરજ","મહેરબાની નહીં",1,620),B(90.4))],tag("ગુજરાત પંચાયત અધિનિયમ, 1993 (અનુસૂચિ 1): ગ્રામ પંચાયત"))
def neta(i,name,post):
    q=Image.open(f"m{i}.webp").convert("RGB").resize((360,360),Image.LANCZOS);m=Image.new("L",(360,360));ImageDraw.Draw(m).ellipse((0,0,359,359),fill=255)
    def fn(im,d,p): d.ellipse((p+90,p+30,p+470,p+410),fill=RED);im.paste(q,(p+100,p+40),m);txt(d,p+280,p+480,name,64,RED,mw=520);txt(d,p+280,p+560,post,40,DK,0,mw=520)
    return box(560,610,fn)
NT3=[(neta(22,"ઋષિકેશ પટેલ","પંચાયત મંત્રી"),B(99.2)),(neta(72,"કુંવરજી બાવળિયા","ગ્રામ વિકાસ મંત્રી"),B(100.9)),(neta(93,"કાળુભાઈ રાઠોડ","ધારાસભ્ય, ઉના"),B(103.1))]
Q=[(box(1500,150,lambda im,d,p:txt(d,p+750,p+78,a,70,"white" if h else DK,mw=1420),h),B(t),h) for a,t,h in(("આ પાણીમાં ચાલીને એક વાર આવશો?",105.2,0),("કાયમી ઉકેલની તારીખ આપશો?",107.3,1),("તમારા ગામની ગટરની શું હાલત છે? કોમેન્ટમાં લખજો",109.2,0))]
def ASK(t,a,b):
    fr=WB.copy();T.blit(fr,hd("જવાબ આપો, સાહેબ!",RED),0,0)
    for (c,tt),cx in zip(NT3,(330,960,1590)): pop(fr,c,cx,505,t-tt)
    cur=[c for c,tt,h in Q if t>=tt]
    if cur: T.blit(fr,cur[-1],(W-cur[-1].shape[1])//2,795)
    return fr
fn=dict(MAP=MAP,HEALTH=HEALTH,REP2=REP2,ETV=ETV,POL=POL,NAVA=NAVA,BOTH=BOTH,BUD=BUD,VIL=VIL,PER=PER,LAW=LAW,ASK=ASK)
s=lambda a,b,c,st,cx=.5,cy=.5,z=1.:("s",(c,st,cx,cy,z),a,b);g=lambda n,a,b:(n,None,a,b)
SA=[s(0,2.6,"415",4.2,.5,.55,1.1),s(2.6,4.7,"414",2.0),s(4.7,AL,"417",1.0)]
X=lambda a,b,c,st,**k:s(B(a),B(b),c,st,**k);G=lambda n,a,b:g(n,B(a),B(b))
SB=[X(V0,9.6,"415",2.0),G("MAP",9.6,12.7),X(12.7,14.6,"416",1.0),X(14.6,16.8,"414",0.3),G("HEALTH",16.8,21.0),X(21.0,23.6,"417",0.2),X(23.6,26.2,"415",8.5),
G("REP2",26.2,30.8),X(30.8,CUT,"417",136),("bite",None,CUT-V0,CUT-V0+EX),
s(B(CUT+.001),B(36.7),"414",10.5),G("ETV",36.7,48.6),G("POL",48.6,54.3),X(54.3,57.8,"415",11.5),X(57.8,60.1,"417",3.0),
G("NAVA",60.1,66.8),G("BOTH",66.8,70.4),X(70.4,72.2,"414",7.5),G("BUD",72.2,76.5),G("VIL",76.5,80.2),G("PER",80.2,85.8),G("LAW",85.8,92.0),
X(92.0,95.0,"415",6.0),X(95.0,98.9,"417",138),G("ASK",98.9,112.3),X(112.3,114.5,"416",12),s(B(114.5),END,"417",4.5)]
LA=[(0,2.55,C_("રસ્તો છે કે નદી?",[("સૈયદ રાજપરાની ",0),("ગલી",1)])),(2.7,4.9,C_("રજૂઆત કરી, તોય?",[("સરપંચ-તલાટીને ",0),("કહ્યું",1)])),(5.05,AL+1,C_("પાણી હજી કેમ?",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
c=lambda a,b,l,p,q:(B(a),B(b),C_(l,[(p,0),(q,1)]))
LB=[c(7.5,9.5,"આ નદી નથી સાહેબ!","આ ગામની ","ગલી છે"),c(12.8,16.7,"ગટરો વારંવાર ઉભરાય","ગંદું પાણી ","રસ્તા પર"),
c(21.2,26.1,"ગટર છલકાય, ગામ કંટાળી જાય","સાહેબને ફાઈલ દેખાય, ","ગલી ન દેખાય!"),c(30.8,31.9,"સાંભળો","ગ્રામજનો ","શું કહે છે?"),
c(32.6,36.6,"અસલી વાત હજી બાકી છે","આ તકલીફની ફાઈલ ","નવી નથી"),c(54.4,57.7,"તો ગટરનો વારો ક્યારે?","કામ થાય છે, ","પણ ક્યાં?"),c(57.9,60.0,"પાણી સામે F.I.R.?","નોંધાવવી ","પડશે?"),
c(70.4,72.1,"હવે પૈસાનો હિસાબ","ગણતરી ","સાંભળજો"),c(92.1,94.9,"બોલે તેના બોર વેચાય","આ છે ","જૂની કહેવત"),c(95.1,98.8,"બોલે તોય ગટર જ છલકાય!","સૈયદ રાજપરાની ","નવી કહેવત")]
bt=lambda a,b:(a,b,C_("ગ્રામજન મહિલાઓની વાત",[("સૈયદ રાજપરા, ",0),("તા. ઉના",1)]))
LB.append(bt(BS+.1,BS+4.0))
def rep():
    f,g_=F(44,0),F(48);t="રજાક નાયા, જિલ્લા પત્રકાર, ગીર સોમનાથ";a=int(tl("અહેવાલ",f)+50);w=a+int(tl(t,g_)+60);h=112;p=30;im=shadowed(w,h,p,16);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),16,fill="white");d.rounded_rectangle((p,p,p+a,p+h),16,fill=RED);d.rectangle((p+a-18,p,p+a,p+h),fill=RED)
    d.text((p+a/2,p+h/2+3),"અહેવાલ",font=f,fill="white",anchor="mm");d.text((p+a+(w-a)/2,p+h/2+4),t,font=g_,fill=DK,anchor="mm");return np.array(im)
RP=rep();RT=B(112.4)
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L=L.crop(L.getbbox());L.thumbnail((640,470),Image.LANCZOS);y=50;e.paste(L,((W-L.width)//2,y),L);y+=L.height+60
    d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=110;f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=72;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm");d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()
def raw(sc,f,t,mute):
    n,p,a,b=sc
    if n in("s","bite"):
        q=T.fit(f,p[2],p[3],p[4]*(1+.012*(t-a))) if n=="s" else T.fit(f,.5,.5,1.0)
    else: q=fn[n](t,a,b)
    if mute: q=cv2.addWeighted(q,.72,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.28,-3)
    return q
HDH=box(520,170,lambda im,d,p:(txt(d,p+260,p+62,"સૈયદ રાજપરા",80,RED,mw=480),txt(d,p+260,p+136,"તા. ઉના, જિ. ગીર સોમનાથ",34,GR,0,mw=480)))
def draw(fr,part,t,n):
    G_=t if part=="A" else AL+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G_)
    if n in("s","bite"):
        T.watermark(fr,G_) if n=="s" else None
        if part=="A" or t<RT: T.blit(fr,HDH,10,10)
    T.cards(fr,LA if part=="A" else LB,t)
    if part=="C" and t>=RT: i=ease((t-RT)/.35);T.blit(fr,RP,20-(1-i)*1200,20,i)
def its(sc,off,n):
    if sc[0]=="s": return frames(f"c{sc[1][0]}.mp4",sc[1][1]+off,n)
    if sc[0]=="bite": return frames("c417.mp4",BITE[0]-GAP+off,n)
    return (None for _ in range(n))
def play(S,part,sink):
    prev=None;i=0
    for sc in S:
        n=int(round(sc[3]*FPS))-i
        for j,f in enumerate(its(sc,0,n)):
            t=i/FPS;fr=raw(sc,f,max(t,sc[2]),part=="A")
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            if j==n-1: last=fr.copy()
            draw(fr,part,t,sc[0]);sink(fr);i+=1
        prev=last
def still(x):
    part,t=("A",x) if x<AL else ("C",x-AL)
    if part=="C" and t>=END+IN: return EC.copy()
    sc=[q for q in(SA if part=="A" else SB) if q[2]<=t<q[3]][0];f=next(iter(its(sc,t-sc[2],1)));fr=raw(sc,f,t,part=="A");draw(fr,part,t,sc[0]);return fr
if __name__=="__main__":
    if STILL:
        r=[cv2.resize(still(x),(480,270),interpolation=cv2.INTER_AREA) for x in STILL]
        while len(r)%3: r.append(np.zeros_like(r[0]))
        cv2.imwrite("st.jpg",np.vstack([np.hstack(r[i:i+3]) for i in range(0,len(r),3)]));print(TOT,AL+BS);sys.exit()
    M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx()
    def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
    def fade(x,a=.01,b=.04):
        x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
    vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);O=AL
    put(vs(0,6.6),0);put(vs(V0,CUT),O);put(vs(CUT,VE),O+B(CUT+.001))
    bx=load("c417.mp4",BITE[0],BITE[1],"highpass=f=100,afftdn=nr=10:nf=-32,equalizer=f=3000:t=q:w=1.0:g=2,acompressor=threshold=-22dB:ratio=3:attack=8:release=150:makeup=2,loudnorm=I=-16:TP=-1.5");put(fade(bx,.08,.12),O+BS)
    put(load(R+"assets/brand/redlogo.wav"),O+END+.05,.55)
    for part,SS,o in(("A",SA,0),("C",SB,O)):
        for sc in SS:
            if sc[0]=="s": put(fade(load(f"c{sc[1][0]}.mp4",sc[1][1],sc[1][1]+sc[3]-sc[2],"loudnorm=I=-22:TP=-3"),.15,.2),o+sc[2],.18 if part=="A" else .08)
    E0=O+END+IN;cv_=load(R+"assets/brand/closing_voice.wav");rms=lambda x:np.sqrt((x**2).mean());put(cv_,E0,rms(vs(V0,CUT))/rms(cv_));put(S["ding"],E0+1.2,.6)
    put(fade(bed(AL),.2,.3),0);put(fade(bed(END),.4,.6),O);put(S["stamp"],.1,.9)
    for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
    for a,_,_ in LB: put(S["whoosh"],O+a,.8);put(S["ding"],O+a+.28,.6)
    for v in(17.0,17.8,19.2,27.4,28.6,40.3,43.4,45.8,51.0,64.6,66.9,68.9,74.9,76.8,81.0,87.4,88.5,90.4,99.2,100.9,103.1,105.2,107.3,109.2): put(S["whoosh"],O+B(v)-.1,.5);put(S["stamp"],O+B(v)+.1,.6)
    put(S["whoosh"],O+RT);M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix.wav"],input=M.tobytes())
    out=f"1_YouTube_Long_{NAME}_16x9.mp4"
    e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i","mix.wav","-c:v","libx264","-preset","veryfast","-crf","21","-maxrate","5M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
    w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
    play(SA,"A",w);play(SB,"C",w)
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H},tpad=stop_mode=clone:stop_duration=1","-frames:v",str(int(round(IN*30))),"-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
    for _ in range(int(5.3*FPS)): w(EC)
    e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,round(TOT,2))
