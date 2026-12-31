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
STILL=[float(x) for x in sys.argv[1:]];T=Theme(False,"કથીવદર પરા, તા. રાજુલા, જિ. અમરેલી");W,H=T.W,T.H;T.SX,T.SY=1422,8
NAME="Kathivadar_Para"
AL,IN,V0,HE=9.15,4.3,10.15,8.9
C1,C2,VE=44.65,84.35,132.897
VB=(172.0,186.2);MB=(65.9,80.3);GAP=.25
E1=VB[1]-VB[0]+2*GAP;E2=MB[1]-MB[0]+2*GAP
def B(v): return v-V0+(E1 if v>C1 else 0)+(E2 if v>C2 else 0)
BS1=C1-V0+GAP;BS2=C2-V0+E1+GAP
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
MapScene.PIN=(747,868);MS=MapScene(T)
KL=box(720,170,lambda im,d,p:(txt(d,p+360,p+62,"કથીવદર પરા",88,RED),txt(d,p+360,p+136,"તા. રાજુલા, જિ. અમરેલી",40,GR,0)))
def MAP(t,a,b): fr=MS.frame(t,a-.5,b);pop(fr,KL,W/2+430,H*.46-60,t-a-.5);return fr
CAUSE=multi(hd("ઝઘડાનું મૂળ શું?",RED),[(pan("🏠","ઘર પાછળ","ની જગ્યા",0,620),B(14.0)),(pan("🧱","વંડી","બાંધવાની વાત",1,620),B(15.8))],tag("પીડિતના કહેવા મુજબ"))
ACC=multi(hd("પીડિતના આક્ષેપ મુજબ",RED),[(pan("👤","વિપુલભાઈ","આરોપ હેઠળ"),B(33.0)),(pan("👤","રાજુભાઈ","આરોપ હેઠળ"),B(34.0)),(pan("👥","વેલાભાઈ","સહિત પાંચ",1),B(34.9))],tag("આક્ષેપ સાબિત થયા નથી"))
WEAP=multi(hd("શું વપરાયું? (આક્ષેપ)",RED),[(pan("🔩","પાઇપ","અને"),B(39.0)),(pan("🔨","સળિયા",""),B(39.8)),(pan("🪓","ધારિયા","",1),B(40.5))],tag("પીડિતના કહેવા મુજબ"))
LIQ=multi(hd("પોલીસ કેમ નરમ? (આક્ષેપ)",RED),[(pan("🍾","દારૂનો","ધંધો",0,620),B(48.3)),(pan("🪖","હોમગાર્ડ","સાથે જોડાણ",1,620),B(50.8))],tag("પીડિતનો આક્ષેપ, પુષ્ટિ બાકી"))
def num(head,big,sub,note):
    N=layer(lambda im,d:(txt(d,715,160,head,92,DK,mw=1330),txt(d,960,820,sub,82,DK,mw=1700)));NT=tag(note)
    def f(t,a,b,at):
        fr=WB.copy();T.blit(fr,N,0,0,min(1,(t-a)/.25));u=ease((t-at)/1.0)
        if t>=at:
            im=Image.new("RGBA",(1800,360));d=ImageDraw.Draw(im);d.text((900,190),big(u),font=F(235),fill=RED,anchor="mm");T.blit(fr,np.array(im),60,290)
        T.blit(fr,NT,(W-NT.shape[1])//2,930);return fr
    return f
_h=num("પોલીસ સ્ટેશનમાં",lambda u:"1 થી 5","એક ના એક સવાલ","પીડિતના કહેવા મુજબ")
def HRS(t,a,b): return _h(t,a,b,B(67.0))
SONG=[(box(1300,190,lambda im,d,p:txt(d,p+650,p+98,q,96,"white" if h else DK,mw=1220),h),B(t_),h) for q,t_,h in(("વંડી બાંધી, વટ પાડ્યો,",77.7,0),("માર્યું મા ને લાલ,",79.2,1),("પુરાવા લઈ ગરીબ ફરે,",80.7,0),("પોલીસ પૂછે સવાલ!",82.3,1))]
def SNG(t,a,b):
    fr=WB.copy();T.blit(fr,hd("🎵 ભારત સેતુની ટૂંકી",RED) if False else hd("ભારત સેતુની ટકોર",RED),0,0)
    for k,(c,tt,h) in enumerate(SONG):
        if t>=tt: pop(fr,c,960,300+k*190,t-tt)
    return fr
LAW=multi(hd("કાયદો શું કહે છે?",RED),[(pan("🔪","ખતરનાક","હથિયાર"),B(87.0)),(pan("🤕","ગંભીર","ઈજા"),B(88.3)),(pan("⚖️","10 વર્ષથી","આજીવન કેદ",1),B(90.0))],tag("BNS કલમ 118(2) ની જોગવાઈ; લાગુ કલમ પોલીસ/કોર્ટ નક્કી કરે"))
LAW2=multi(hd("અને સાદી ઈજા હોય તોય?",RED),[(pan("🩹","હથિયારથી","ઈજા",0,680),B(93.0)),(pan("⚖️","3 વર્ષ સુધી","કેદ અથવા ₹20,000 દંડ",1,680),B(96.9))],tag("BNS કલમ 118(1); બંને સજા પણ થઈ શકે"))
LAW3=multi(hd("ટોળકીમાં હુમલો?",RED),[(pan("👥","પાંચ કે વધુ","હથિયાર સાથે",0,680),B(103.0)),(pan("⚖️","5 વર્ષ સુધી","કેદ",1,680),B(104.8))],tag("BNS કલમ 191(3)"))
_c=num("ગુજરાત, વર્ષ 2024",lambda u:f"{int(round(839*u))}","હત્યાના પ્રયાસના કેસ","સ્ત્રોત: NCRB 2024 (ગુજરાત સમાચારના અહેવાલ મુજબ)")
def NCRB(t,a,b): return _c(t,a,b,B(110.4))
_q=Image.open(R+"assets/people/harsh_sanghavi_dycm_cutout.png").convert("RGBA");_q=_q.crop(_q.getbbox());_q=_q.resize((int(_q.width*900/_q.height),900),Image.LANCZOS)
HS=layer(lambda im,d:(im.alpha_composite(_q,(max(0,1900-_q.width),H-64-900)),txt(d,620,200,"હર્ષ સંઘવી સાહેબ,",100,RED,mw=1100),txt(d,620,330,"નાયબ મુખ્યમંત્રી અને ગૃહ મંત્રી",50,GR,0,mw=1100)))
SQ=[(box(1000,190,lambda im,d,p:txt(d,p+500,p+98,q,66,"white" if h else DK,mw=940),h),B(t_),h) for q,t_,h in(("તમારી પોલીસ ગરીબ સાથે?",117.4,0),("કે આરોપી સાથે?",118.9,1))]
def SANG(t,a,b):
    fr=WB.copy();T.blit(fr,HS,0,0,min(1,(t-a)/.3))
    for k,(c,tt,h) in enumerate(SQ):
        if t>=tt: pop(fr,c,620,540+k*220,t-tt)
    return fr
SP=multi(hd("પીડિતની માંગ",RED),[(pan("👮","એસ.પી.","પાસે"),B(121.0)),(pan("📍","સ્થળ","તપાસ"),B(122.3)),(pan("⚖️","ન્યાય","અને કડક પગલાં",1),B(123.5))])
fn=dict(MAP=MAP,CAUSE=CAUSE,ACC=ACC,WEAP=WEAP,LIQ=LIQ,HRS=HRS,SNG=SNG,LAW=LAW,LAW2=LAW2,LAW3=LAW3,NCRB=NCRB,SANG=SANG,SP=SP)
s=lambda a,b,c,st,cx=.5,cy=.5,z=1.:("s",(c,st,cx,cy,z),a,b);g=lambda n,a,b:(n,None,a,b)
SA=[s(0,2.9,"399",82.0,.45,.55,1.7),s(2.9,5.5,"401",2.0,.5,.4),s(5.5,AL,"396",0.3,.5,.3)]
X=lambda a,b,c,st,cx=.5,cy=.5,z=1.:s(B(a),B(b),c,st,cx,cy,z);G=lambda n,a,b:g(n,B(a),B(b))
SB=[X(V0,11.8,"399",40,.5,.5,1.25),G("MAP",11.8,13.5),G("CAUSE",13.5,17.9),X(17.9,22.5,"399",45,.55,.55,1.6),
X(22.5,26.8,"399",83,.55,.55,1.8),X(26.8,31.8,"399",52,.55,.55,1.6),G("ACC",31.8,37.6),X(37.6,39.0,"399",86,.45,.55,1.8),G("WEAP",39.0,41.8),X(41.8,C1,"401",1.0,.5,.4),
("v",None,BS1-GAP,BS1-GAP+E1),
X(C1+.001,46.9,"396",0.2,.5,.3),G("LIQ",46.9,55.9),X(55.9,59.4,"399",88,.55,.55,1.6),X(59.4,62.3,"400",5.0),X(62.3,66.2,"398",8.0),
G("HRS",66.2,72.1),X(72.1,75.0,"399",48,.55,.55,1.5),X(75.0,77.6,"401",5.0,.5,.4),G("SNG",77.6,C2),
("m",None,BS2-GAP,BS2-GAP+E2),
X(C2+.001,86.5,"395",0.2),G("LAW",86.5,92.1),G("LAW2",92.1,100.0),G("LAW3",100.0,106.8),G("NCRB",106.8,114.05),G("SANG",114.05,120.7),G("SP",120.7,125.0),
X(125.0,128.8,"399",100,.5,.5,1.2),X(128.8,131.0,"399",84,.55,.55,1.8),s(B(131.0),END,"396",0.5,.5,.3)]
LA=[(0,2.75,C_("વંડી... અને માથાં ફૂટ્યાં!",[("કથીવદર પરામાં ",0),("હુમલાનો આક્ષેપ",1)])),(2.9,5.35,C_("કેમેરા ચાલુ હતો!",[("સી.સી.ટી.વી. પણ ",0),("હતું",1)])),(5.5,AL+1,C_("ફરિયાદ કોની સામે?",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
c=lambda a,b,l,p,q:(B(a),B(b),C_(l,[(p,0),(q,1)]))
LB=[c(10.3,11.7,"કથીવદર પરા","તા. રાજુલા, ","જિ. અમરેલી"),c(18.0,22.3,"પીડિત: ગોવિંદભાઈ સોજિત્ર","કહેવું છે: ","જગ્યા ખોદાતી હતી"),
c(22.7,26.6,"માતાએ વાંધો ઉઠાવ્યો","સામેથી ","તગારાનો ઘા (આક્ષેપ)"),c(27.0,31.6,"મોબાઇલ રેકોર્ડિંગ ચાલુ","કહ્યું: ","ઝઘડો કરવા નથી આવ્યો"),
c(37.7,38.9,"ફળિયામાં ઢસડી ગયા","પીડિતનો ","આક્ષેપ"),c(41.9,42.9,"માથે, પગે, આંખે ઈજા","ભોગ બનનાર ","હોસ્પિટલમાં"),
c(45.4,46.8,"હવે અસલી વાત","સાંભળો ","ધ્યાનથી"),c(56.0,59.3,"ધરપકડ નથી?","આરોપીઓ ","ખુલ્લેઆમ ફરે છે: પીડિત"),
c(59.5,62.2,"જેની લાઠી એની ભેંસ?","અહીં તો ","જેની વર્દી એની વંડી!"),c(62.4,66.0,"શાંતાબા હોસ્પિટલ, અમરેલી","સારવાર હેઠળ ","પીડિત"),
c(72.2,74.9,"રેકોર્ડિંગ અને સીસીટીવી","પુરાવા ","હોવા છતાં"),c(75.1,77.5,"ઊલટી ખોટી ફરિયાદ?","પીડિતનો ","ગંભીર આક્ષેપ"),
c(125.0,128.7,"સામા પક્ષ અને પોલીસ","એમનો જવાબ ","હજી બાકી"),c(128.9,VE+.3,"એસ.પી. સાહેબ, સીસીટીવી જોશો?","તમે શું માનો છો? ","કોમેન્ટમાં લખો")]
LB.append((B(43.0),B(C1),C_("આગળ સાંભળો",[("પોલીસ વિશે ",0),("પીડિત શું કહે છે?",1)])))
def bt(a,b,l,q): return (a,a+5.0,C_(l,[("કથીવદર પરા, ",0),(q,1)]))
LB+= [bt(BS1+.1,0,"ગોવિંદભાઈ સોજિત્ર","પીડિતનો આક્ષેપ"),bt(BS2+.1,0,"ગોવિંદભાઈનાં માતા","પીડિત પરિવારની વાત")]
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L=L.crop(L.getbbox());L.thumbnail((640,470),Image.LANCZOS);y=50;e.paste(L,((W-L.width)//2,y),L);y+=L.height+60
    d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=110;f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=72;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm");d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()
def cover(f,p=(.5,.5,1.)):
    h,w=f.shape[:2]
    if h<=w: return T.fit(f,*p)
    bg=cv2.resize(cv2.GaussianBlur(cv2.resize(f,(90,160)),(0,0),3),(W,int(W*h/w)),interpolation=cv2.INTER_CUBIC);y=(bg.shape[0]-H)//2;bg=cv2.convertScaleAbs(bg[y:y+H],alpha=.45)
    k=H/h*p[2]*1.02;nw,nh=int(w*k),int(h*k);q=cv2.resize(f,(nw,nh),interpolation=cv2.INTER_CUBIC);y0=int(np.clip(p[1]*nh-H/2,0,nh-H));q=q[y0:y0+H];x=(W-nw)//2;bg[:,x:x+nw]=q;return bg
def raw(sc,f,t,mute):
    n,p,a,b=sc
    if n=="s": q=cover(f,(p[2],p[3],p[4]*(1+.012*(t-a))))
    elif n in("v","m"): q=T.fit(f,.5,.5,1.0)
    else: q=fn[n](t,a,b)
    if mute: q=cv2.addWeighted(q,.8,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.2,0)
    return q
HDH=box(520,170,lambda im,d,p:(txt(d,p+260,p+62,"કથીવદર પરા",80,RED,mw=480),txt(d,p+260,p+136,"તા. રાજુલા, જિ. અમરેલી",34,GR,0,mw=480)))
CCTV=tag("સીસીટીવી ફૂટેજ (સ્ક્રીન પરથી)")
def draw(fr,part,t,n,c=None):
    G_=t if part=="A" else AL+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G_)
    if n in("s","v","m"):
        T.watermark(fr,G_) if n=="s" else None
        T.blit(fr,HDH,10,10)
        if c=="399": T.blit(fr,CCTV,40,200)
    T.cards(fr,LA if part=="A" else LB,t)
def its(sc,off,n):
    if sc[0]=="s": return frames(f"c{sc[1][0]}.mp4",sc[1][1]+off,n)
    if sc[0]=="v": return frames("c402.mp4",VB[0]-GAP+off,n)
    if sc[0]=="m": return frames("c403.mp4",MB[0]-GAP+off,n)
    return (None for _ in range(n))
def play(S,part,sink):
    prev=None;i=0
    for sc in S:
        n=int(round(sc[3]*FPS))-i
        for j,f in enumerate(its(sc,0,n)):
            t=i/FPS;fr=raw(sc,f,max(t,sc[2]),part=="A")
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            if j==n-1: last=fr.copy()
            draw(fr,part,t,sc[0],sc[1][0] if sc[1] else None);sink(fr);i+=1
        prev=last
def still(x):
    part,t=("A",x) if x<AL else ("C",x-AL)
    if part=="C" and t>=END+IN: return EC.copy()
    sc=[q for q in(SA if part=="A" else SB) if q[2]<=t<q[3]][0];f=next(iter(its(sc,t-sc[2],1)));fr=raw(sc,f,t,part=="A");draw(fr,part,t,sc[0],sc[1][0] if sc[1] else None);return fr
if __name__=="__main__":
    if STILL:
        r=[cv2.resize(still(x),(480,270),interpolation=cv2.INTER_AREA) for x in STILL]
        while len(r)%3: r.append(np.zeros_like(r[0]))
        cv2.imwrite("st.jpg",np.vstack([np.hstack(r[i:i+3]) for i in range(0,len(r),3)]));print(TOT,AL+BS1,AL+BS2);sys.exit()
    M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx()
    def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
    def fade(x,a=.01,b=.04):
        x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
    vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);O=AL
    put(vs(0,HE),0);put(vs(V0,C1),O);put(vs(C1,C2),O+B(C1+.001));put(vs(C2,VE),O+B(C2+.001))
    af="highpass=f=100,afftdn=nr=10:nf=-32,equalizer=f=3000:t=q:w=1.0:g=2,acompressor=threshold=-22dB:ratio=3:attack=8:release=150:makeup=2,loudnorm=I=-16:TP=-1.5"
    put(fade(load("c402.mp4",VB[0],VB[1],af),.08,.15),O+BS1);put(fade(load("c403.mp4",MB[0],MB[1],af),.08,.15),O+BS2)
    put(load(R+"assets/brand/redlogo.wav"),O+END+.05,.55)
    for part,SS,o in(("A",SA,0),("C",SB,O)):
        for sc in SS:
            if sc[0]=="s" and sc[1][0]!="399": put(fade(load(f"c{sc[1][0]}.mp4",sc[1][1],sc[1][1]+sc[3]-sc[2],"loudnorm=I=-22:TP=-3"),.15,.2),o+sc[2],.18 if part=="A" else .08)
    E0=O+END+IN;cv_=load(R+"assets/brand/closing_voice.wav");rms=lambda x:np.sqrt((x**2).mean());put(cv_,E0,rms(vs(V0,C1))/rms(cv_));put(S["ding"],E0+1.2,.6)
    put(fade(bed(AL),.2,.3),0);put(fade(bed(END),.4,.6),O);put(S["stamp"],.1,.9)
    for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
    for a,_,_ in LB: put(S["whoosh"],O+a,.8);put(S["ding"],O+a+.28,.6)
    for v in(14.0,15.8,33.0,34.0,34.9,39.0,39.8,40.5,48.3,50.8,67.0,77.7,79.2,80.7,82.3,87.0,88.3,90.0,93.0,96.9,103.0,104.8,110.4,117.4,118.9,121.0,122.3,123.5): put(S["whoosh"],O+B(v)-.1,.5);put(S["stamp"],O+B(v)+.1,.6)
    M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix.wav"],input=M.tobytes())
    out=f"1_YouTube_Long_{NAME}_16x9.mp4"
    e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i","mix.wav","-c:v","libx264","-preset","veryfast","-crf","21","-maxrate","5M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
    w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
    play(SA,"A",w);play(SB,"C",w)
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H},tpad=stop_mode=clone:stop_duration=1","-frames:v",str(int(round(IN*30))),"-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
    for _ in range(int(5.3*FPS)): w(EC)
    e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,round(TOT,2))
