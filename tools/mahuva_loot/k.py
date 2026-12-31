# Sanjeli (Dahod) wrong signboard story: 16:9 long video. python3 k.py [preview seconds...]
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
STILL=[float(x) for x in sys.argv[1:]];T=Theme(False,"બગદાણા, ભાવનગર");W,H=T.W,T.H;T.SX,T.SY=1422,8
NAME="Bagdana_Loot"
AL,IN,V0,VE=7.35,4.3,7.35,88.7
B=lambda v:v-V0
END=VE-V0;TOT=AL+END+IN+5.3
def _wm(fr,G):
    w=T.wm.shape[1];P=[(50,330),(W-w-50,420),(50,520),(W-w-50,620)];k=G%5;x,y=P[int(G//5)%4];T.blit(fr,T.wm,x,y,.8*min(1,k/.4,(5-k)/.4))
T.watermark=_wm
C_=T.card;WB=np.dstack([np.repeat(np.linspace(255,226,H)[:,None],W,1).astype(np.uint8)]*3)
PH={"court":cv2.imread(jb.R+"assets/places/gujarat/court_building_lawn_from_owner.jpg")}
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
def pan(e,a_,b_,hot=0,w=560): return box(w,560,lambda im,d,p:(im.alpha_composite(emoji(e,210),(int(p+w/2-105),p+40)),txt(d,p+w/2,p+355,a_,82,"white" if hot else DK,mw=w-50),txt(d,p+w/2,p+470,b_,58,"white" if hot else GR,0,mw=w-50)),hot)
hd=lambda s,c=DK:layer(lambda im,d:txt(d,715,120,s,100,c,mw=1320))
def multi(head,ps,note=None):
    n=len(ps);xs={1:(960,),2:(540,1380),3:(330,960,1590)}[n]
    def f(t,x,y):
        fr=WB.copy();T.blit(fr,head,0,0,min(1,(t-x)/.25))
        for (a,tt),cx in zip(ps,xs): pop(fr,a,cx,590,t-tt)
        if note is not None: T.blit(fr,note,(W-note.shape[1])//2,930,ease((t-x-.3)/.3))
        return fr
    return f
MapScene.PIN=(1262,392);MS=MapScene(T)
KL=box(560,170,lambda im,d,p:(txt(d,p+280,p+62,"સંજેલી",96,RED),txt(d,p+280,p+136,"દાહોદ જિલ્લો, કોટા પંચાયત સામે",40,GR,0)))
def MAP(t,a,b): fr=MS.frame(t,a-.3,b);pop(fr,KL,W/2-520,H*.46-60,t-a-.6);return fr



M_=jb.R+"assets/photos/bagdana_loot/"
_C={}
def vid(n,start,speed=1.0):
    def f(t,a,b):
        k=(n,start,a,b)
        if k not in _C: _C[k]=list(frames(M_+f"b{n}.mp4",start,int((b-a)*30)+8,speed))
        L=_C[k];i=min(len(L)-1,max(0,int((t-a)*30)));return T.fit(L[i],.5,.5,1.0+.05*(t-a)/(b-a))
    return f
def with_(f,pops):
    def g(t,a,b):
        fr=f(t,a,b)
        for im_,tt,x,y in pops: pop(fr,im_,x,y,t-tt)
        return fr
    return g
MapScene.PIN=(785,835);MS=MapScene(T)
KL=box(620,180,lambda im,d,p:(txt(d,p+310,p+66,"બગદાણા",100,RED),txt(d,p+310,p+146,"તા. મહુવા, જિ. ભાવનગર",42,GR,0)))
def MAP(t,a,b): fr=MS.frame(t,a-.3,b);pop(fr,KL,W/2-560,H*.46-40,t-a-.6);return fr
def card(a_,b_,hot=0,w=760): return box(w,220,lambda im,d,p:(txt(d,p+w/2,p+76,a_,82,"white" if hot else DK,mw=w-50),txt(d,p+w/2,p+168,b_,52,"white" if hot else GR,0,mw=w-50)),hot)
REC=tag("ઘટના સ્થળે રી-કન્સ્ટ્રક્શન")
V1=with_(vid(3,2.0),[(REC,10.6,260,330),(card("11 ડિસેમ્બર","ફરિયાદ મુજબ હુમલો"),11.4,520,800),(card("₹6,500ની લૂંટ","હોવાની ફરિયાદ",1),15.0,1400,800)])
FIR=multi(hd("ફરિયાદ શું છે?",RED),[(pan("🧾","ફરિયાદી","ભરતભાઈ શિયાળ",0,720),17.0),(pan("👮","3 સામે","ફરિયાદ નોંધાઈ",1,720),18.2)])
DH=hd("પોલીસની શોધ ચાલુ...",DK);DTAG=tag("ગ્રાફિક્સ • 11 ડિસેમ્બરથી")
def DAY(t,a,b):
    fr=WB.copy();T.blit(fr,DH,0,0,min(1,(t-a)/.3))
    n,tt=("1",21.6) if t<22.9 else ("2",22.9) if t<23.8 else ("5",23.8) if t<24.5 else ("15+",24.5)
    if t>=21.6:
        big=box(640,520,lambda im,d,p:(txt(d,p+320,p+200,n,300 if n!="15+" else 270,"white" if n=="15+" else RED),txt(d,p+320,p+430,"દિવસ",110,"white" if n=="15+" else DK)),n=="15+")
        pop(fr,big,960,590,t-tt)
    else: pop(fr,emo_cal,960,590,t-a-.2)
    T.blit(fr,DTAG,(W-DTAG.shape[1])//2,945);return fr
emo_cal=np.array(emoji("📅",330))
PRV=multi(hd("કહેવત છે...",RED),[(pan("🥭","ધીરજનાં ફળ","મીઠાં!",0,720),27.1),(pan("👮","પણ સાહેબ,","આટલી ધીરજ?",1,720),29.5)])
V2=with_(vid(4,0.3),[(card("PI કે. કે. રાઠોડ","બગદાણા પોલીસ: ધરપકડનાં ચક્રો ગતિમાન",0,900),33.1,960,800)])
KAM=multi(hd("પકડાયા ક્યાંથી?",RED),[(pan("📍","સુરતના","કામરેજથી",0,720),36.0),(pan("🚓","5 ઝડપાયા","આશરો આપનાર સહિત",1,720),37.4)])
SH=multi(hd("આશરો આપવાનો આરોપ",DK),[(pan("🏠","ગૌતમ","સોલંકી",0,720),39.0),(pan("🏠","મેરાભાઈ","ગ્રામભડિયા",0,720),40.6)])
MIN=multi(hd("કાયદાના સંઘર્ષમાં",DK),[(pan("⚖️","1 આરોપી સગીર","રાજકોટ મોકલાયો",0,900),43.8)],tag("કાયદા મુજબ સગીરની ઓળખ જાહેર કરાતી નથી"))
V3=vid(2,0.0)
V3b=with_(vid(1,4.0),[(card("હવે કોર્ટમાં રજૂ કરવાની","તજવીજ",0,900),50.9,960,800)])
CT=tag("પ્રતીકાત્મક તસવીર")
def court(pops):
    def f(t,a,b):
        fr=T.fit(PH["court"],.5,.5,1.0+.08*(t-a)/(b-a))
        for im_,tt,x,y in pops: pop(fr,im_,x,y,t-tt)
        T.blit(fr,CT,40,930);return fr
    return f
def law(sec,what,pun,sub): return box(1100,400,lambda im,d,p:(txt(d,p+550,p+70,sec,62,GR,0),txt(d,p+550,p+165,what,80,DK,mw=1040),txt(d,p+550,p+262,pun,70,RED,mw=1040),txt(d,p+550,p+348,sub,48,GR,0,mw=1040)))
TEAS=court([(card("કાયદો શું કહે છે?","અસલી વાત હજી બાકી",1,900),53.1,960,780)])
L1=court([(law("BNS કલમ 309(6)","લૂંટ વખતે ઈજા","આજીવન કેદ અથવા 10 વર્ષ સુધી","સખત કેદ + દંડ • સાબિત થાય તો • પુખ્ત આરોપી"),57.0,960,700)])
L2=court([(law("BNS કલમ 249","આરોપીને આશરો","3 વર્ષ સુધી કેદ + દંડ","જાણી જોઈને આશરો આપ્યાનું સાબિત થાય તો"),64.6,960,700)])
NH=hd("ગુજરાતમાં લૂંટના કેસ",DK);NT=tag("સ્ત્રોત: NCRB, ક્રાઇમ ઇન ઇન્ડિયા 2023")
def NC(t,a,b):
    fr=WB.copy();T.blit(fr,NH,0,0,min(1,(t-a)/.3));u=ease((t-a-.5)/3.0)
    im=Image.new("RGBA",(1600,620));d=ImageDraw.Draw(im);d.text((800,230),f"{int(541*u)}",font=F(330),fill=RED,anchor="mm");d.text((800,500),"વર્ષ 2023માં નોંધાયેલા",font=F(70),fill=DK,anchor="mm");T.blit(fr,np.array(im),160,270);T.blit(fr,NT,(W-NT.shape[1])//2,950);return fr
def person(f,name,r1,r2):
    p=Image.open(f).convert("RGB");s=min(p.size);p=p.crop(((p.width-s)//2,0,(p.width+s)//2,s)).resize((470,470),Image.LANCZOS);m=Image.new("L",(470,470));ImageDraw.Draw(m).ellipse((0,0,469,469),fill=255)
    im,d,pd=base(700,780);d.ellipse((pd+105,pd+35,pd+595,pd+525),fill=RED);im.paste(p,(pd+115,pd+45),m)
    txt(d,pd+350,pd+600,name,62,RED,mw=650);txt(d,pd+350,pd+678,r1,46,DK,0,mw=650);txt(d,pd+350,pd+736,r2,42,GR,0,mw=650);return np.array(im)
HS=person(jb.R+"assets/people/harsh_sanghavi_topi_portrait.jpg","હર્ષ સંઘવી","નાયબ મુખ્યમંત્રી","ગૃહ વિભાગ")
def HM(t,a,b):
    fr=WB.copy();pop(fr,HS,470,540,t-a);pop(fr,card("આરોપી પકડવાની","ઝડપ ક્યારે વધશે?",1,860),1390,540,t-a-.8);return fr
CM=box(1300,230,lambda im,d,p:(txt(d,p+650,p+75,"15 દિવસ... તો મોટી લૂંટમાં કેટલા?",76,DK,mw=1220),txt(d,p+650,p+172,"કોમેન્ટમાં લખજો",64,RED)))
V4=with_(vid(1,14.0),[(CM,82.3,960,820)])
X=lambda f,a,b:("f",f,a,b)
def G(n,f,a,b):
    fn[n]=lambda t,a_,b_:f(t+V0,a,b);return (n,None,a-V0,b-V0)
fn={}
def GA(n,f,a,b): fn[n]=f;return (n,None,a,b)
SA=[GA("A1",with_(vid(4,6.0),[]),0,2.6),GA("A2",vid(3,8.0),2.6,4.9),GA("A3",vid(2,1.0),4.9,AL)]
SB=[G("MAP",MAP,V0,10.4),G("V1",V1,10.4,16.9),G("FIR",FIR,16.9,19.6),G("DAY",DAY,19.6,26.7),G("PRV",PRV,26.7,32.4),G("V2",V2,32.4,35.7),G("KAM",KAM,35.7,38.7),G("SH",SH,38.7,43.4),G("MIN",MIN,43.4,46.9),
G("V3",V3,46.9,50.3),G("V3b",V3b,50.3,52.9),G("TEAS",TEAS,52.9,56.7),G("L1",L1,56.7,64.2),G("L2",L2,64.2,71.3),G("NC",NC,71.3,78.1),G("HM",HM,78.1,81.8),G("V4",V4,81.8,VE)]
c=lambda a,b,l,p,q,chip=None:(a,b,C_(l,[(p,0),(q,1)],chip))
LA=[c(.05,4.3,"₹6,500ની લૂંટ!","પકડવામાં ","15 દિવસથી વધુ"),c(4.4,AL+1,"પકડાયા ક્યાંથી?","જુઓ ","પૂરો અહેવાલ")]
LB=[]
def rep():
    f,g_=F(44,0),F(48);t="ભારત સેતુ ન્યૂઝ ડેસ્ક";a=int(tl("અહેવાલ",f)+50);w=a+int(tl(t,g_)+60);h=112;p=30;im=shadowed(w,h,p,16);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),16,fill="white");d.rounded_rectangle((p,p,p+a,p+h),16,fill=RED);d.rectangle((p+a-18,p,p+a,p+h),fill=RED)
    d.text((p+a/2,p+h/2+3),"અહેવાલ",font=f,fill="white",anchor="mm");d.text((p+a+(w-a)/2,p+h/2+4),t,font=g_,fill=DK,anchor="mm");return np.array(im)
RP=rep();RT=82.0-V0
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L=L.crop(L.getbbox());L.thumbnail((640,470),Image.LANCZOS);y=50;e.paste(L,((W-L.width)//2,y),L);y+=L.height+60
    d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=110;f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=72;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm");d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()
def raw(sc,t):
    n,p,a,b=sc
    return fn[n](t,a,b)
HDH=box(440,170,lambda im,d,p:(txt(d,p+220,p+62,"બગદાણા",80,RED),txt(d,p+220,p+136,"તા. મહુવા, જિ. ભાવનગર",34,GR,0,mw=400)))
def draw(fr,part,t,n):
    G_=t if part=="A" else AL+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G_)
    if n.startswith(("V","A")):
        T.watermark(fr,G_)
        if part=="A" or t<RT: T.blit(fr,HDH,10,10)
    T.cards(fr,LA if part=="A" else LB,t)
    if part=="C" and t>=RT: i=ease((t-RT)/.35);T.blit(fr,RP,20-(1-i)*1300,20,i)
def play(S,part,sink):
    prev=None;i=0
    for sc in S:
        n=int(round(sc[3]*FPS))-i
        for j in range(n):
            t=i/FPS;fr=raw(sc,max(t,sc[2]))
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            if j==n-1: last=fr.copy()
            draw(fr,part,t,sc[0]);sink(fr);i+=1
        prev=last
def still(x):
    part,t=("A",x) if x<AL else ("C",x-AL)
    if part=="C" and t>=END+IN: return EC.copy()
    sc=[q for q in(SA if part=="A" else SB) if q[2]<=t<q[3]][0];fr=raw(sc,t);draw(fr,part,t,sc[0]);return fr
if __name__=="__main__":
    if STILL:
        r=[cv2.resize(still(x),(640,360),interpolation=cv2.INTER_AREA) for x in STILL]
        while len(r)%3: r.append(np.zeros_like(r[0]))
        cv2.imwrite("st.jpg",np.vstack([np.hstack(r[i:i+3]) for i in range(0,len(r),3)]));print(TOT);sys.exit()
    M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx()
    def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
    def fade(x,a=.01,b=.04):
        x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
    vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);O=AL
    put(vs(0,AL),0);put(vs(V0,VE),O)
    put(load(R+"assets/brand/redlogo.wav"),O+END+.05,.55)
    E0=O+END+IN;cv_=load(R+"assets/brand/closing_voice.wav");rms=lambda x:np.sqrt((x**2).mean());put(cv_,E0,rms(vs(V0,VE))/rms(cv_));put(S["ding"],E0+1.2,.6)
    put(fade(bed(AL),.2,.3),0);put(fade(bed(END),.4,.6),O);put(S["stamp"],.1,.9)
    for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
    for a,_,_ in LB: put(S["whoosh"],O+a,.8);put(S["ding"],O+a+.28,.6)
    for v in(11.4,15.0,17.0,18.2,21.6,22.9,23.8,24.5,27.1,29.5,33.1,36.0,37.4,39.0,40.6,43.8,50.9,53.1,57.0,64.6,71.8,78.1,78.9,82.3): put(S["whoosh"],O+B(v)-.1,.5);put(S["stamp"],O+B(v)+.1,.4)
    put(S["whoosh"],O+RT);M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix.wav"],input=M.tobytes())
    out=f"1_YouTube_Long_{NAME}_16x9.mp4"
    e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i","mix.wav","-c:v","libx264","-preset","veryfast","-crf","21","-maxrate","5M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
    w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
    play(SA,"A",w);play(SB,"C",w)
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H},tpad=stop_mode=clone:stop_duration=1","-frames:v",str(int(round(IN*30))),"-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
    for _ in range(int(5.3*FPS)): w(EC)
    e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,round(TOT,2))
