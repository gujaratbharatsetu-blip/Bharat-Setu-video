# Luwara (Savarkundla) lion family: 16:9 long video. python3 k.py [preview seconds...]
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
STILL=[float(x) for x in sys.argv[1:]];T=Theme(False,"લુવારા, સાવરકુંડલા");W,H=T.W,T.H;T.SX,T.SY=1422,8
NAME="Luwara_Sinh"
AL,IN,V0,VE=7.5,4.3,7.8,95.0
B=lambda v:v-V0
END=VE-V0;TOT=AL+END+IN+5.3
def _wm(fr,G):
    w=T.wm.shape[1];P=[(50,330),(W-w-50,420),(50,520),(W-w-50,620)];k=G%5;x,y=P[int(G//5)%4];T.blit(fr,T.wm,x,y,.8*min(1,k/.4,(5-k)/.4))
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
MapScene.PIN=(733,845);MS=MapScene(T)
KL=box(560,170,lambda im,d,p:(txt(d,p+280,p+62,"લુવારા",96,RED),txt(d,p+280,p+136,"તા. સાવરકુંડલા, જિ. અમરેલી",40,GR,0,mw=520)))
def MAP(t,a,b): fr=MS.frame(t,a-.3,b);pop(fr,KL,W/2-520,H*.46-60,t-a-.6);return fr
_C={}
def clip(start,dur,speed):
    k=(start,dur,speed)
    if k not in _C: _C[k]=list(frames("v.mp4",start,int(dur*30)+8,speed))
    return _C[k]
def vid(c0,c1,z0,z1,rings=(),chip=None,dim=0):
    """clip c0..c1 (source seconds) fitted to the scene; z=(cx,cy,zoom) on the source"""
    def f(t,a,b):
        L=clip(c0,b-a,(c1-c0)/(b-a));u=min(1,max(0,(t-a)/(b-a)));i=min(len(L)-1,max(0,int((t-a)*30)))
        q=[z0[j]+(z1[j]-z0[j])*u for j in range(3)];fr=T.fit(L[i],*q)
        if dim: fr=cv2.convertScaleAbs(fr,alpha=dim)
        if chip is not None: pop(fr,chip,W/2,900,t-a-.4)
        return fr
    return f
def chipb(a_,hot=1,w=900): return box(w,120,lambda im,d,p:txt(d,p+w/2,p+63,a_,64,"white" if hot else DK,mw=w-50),hot)
hd=lambda s_,c=DK:layer(lambda im,d:txt(d,715,120,s_,96,c,mw=1320))
def multi(head_,ps,note=None,bg=None):
    n=len(ps);xs={1:(960,),2:(540,1380),3:(330,960,1590)}[n]
    def f(t,x,y):
        fr=WB.copy();T.blit(fr,head_,0,0,min(1,(t-x)/.25))
        for (a_,tt),cx in zip(ps,xs): pop(fr,a_,cx,590,t-V0-tt+V0 if False else t-tt)
        if note is not None: T.blit(fr,note,(W-note.shape[1])//2,930,ease((t-x-.3)/.3))
        return fr
    return f
SONG=[box(1300,150,lambda im,d,p:txt(d,p+650,p+78,s_,76,"white" if h else DK,mw=1220),h) for s_,h in(("રાત પડે ને રાજા આવે,",0),("ભેગો આખો પરિવાર લાવે...",0),("ગામ બિચારું જાગતું રહે,",0),("તંત્ર નિરાંતે ઊંઘી જાવે!",1))]
NOTE=np.array(emoji("🎵",140));ZZ=np.array(emoji("😴",180));VS=vid(71.0,79.5,(.45,.5,1.35),(.45,.5,1.15),dim=.55)
def SNG(t,a,b):
    fr=VS(t,a,b);j=0 if t<32.6 else 1
    pop(fr,NOTE,200,250+25*math.sin(t*7),t-a);pop(fr,NOTE,1150,260+25*math.sin(t*7+2),t-a-.3)
    if j==0: pop(fr,SONG[0],960,600,t-28.6);pop(fr,SONG[1],960,800,t-30.5)
    else: pop(fr,SONG[2],960,600,t-32.6);pop(fr,SONG[3],960,800,t-34.7);pop(fr,ZZ,1660,800,t-34.9)
    return fr
GN=tag("ગ્રાફિક્સ (પ્રતીકાત્મક)")
def CALF(t,a,b):
    fr=WB.copy();T.blit(fr,CH,0,0,min(1,(t-a)/.3));pop(fr,E["cow"],520,600,t-39.4);pop(fr,E["lion"],1360,600+10*math.sin(t*5),t-41.0)
    pop(fr,CA,960,860,t-43.3);T.blit(fr,GN,(W-GN.shape[1])//2,950);return fr
CH=hd("2 દિવસ પહેલાં જ...",RED);E={k:np.array(emoji(v,330)) for k,v in(("cow","🐄"),("lion","🦁"))}
CA=box(1150,130,lambda im,d,p:txt(d,p+575,p+68,"વાછરડાને ખેંચી ગયો સિંહ",70,"white",mw=1080),1)
def num(d,x,y,s_,z,c): d.text((x,y),s_,font=F(z),fill=c,anchor="mm")
def LIONS(t,a,b):
    fr=WB.copy();T.blit(fr,LH,0,0,min(1,(t-a)/.3));u=min(1,max(0,(t-50.9)/1.6))
    for x,yr,v,c,t0 in((540,"2020",674,DK,47.6),(1380,"2025",int(674+217*ease(u)),RED,50.6)):
        if t>=t0:
            im=Image.new("RGBA",(700,520));d=ImageDraw.Draw(im);num(d,350,90,yr,100,GR);num(d,350,300,str(v),260,c);num(d,350,470,"સિંહ",70,DK);pop(fr,np.array(im),x,570,t-t0)
    T.blit(fr,N1,(W-N1.shape[1])//2,930);return fr
LH=hd("ગુજરાતમાં સિંહ વધ્યા");N1=tag("સ્ત્રોત: સિંહ વસ્તી ગણતરી 2025, ગુજરાત સરકાર")
MH=hd("અમરેલી, વર્ષ 2025: વળતર");N2=tag("સ્ત્રોત: વિધાનસભામાં અપાયેલા આંકડા (દેશગુજરાત, 12 માર્ચ 2026)")
def card(a_,b_,hot=0,w=640):
    return box(w,400,lambda im,d,p:(txt(d,p+w/2,p+150,a_,130,"white" if hot else RED,mw=w-40),txt(d,p+w/2,p+300,b_,56,"white" if hot else DK,0,mw=w-40)),hot)
C1,C2,C3=card("965","પશુમાલિકો"),card("₹69.40 લાખ","કુલ વળતર"),card("₹7,200","આશરે સરેરાશ, એક માલિકને",1,900)
ASKC=box(1100,160,lambda im,d,p:txt(d,p+550,p+83,"સાહેબ, આટલામાં ગાય આવે?",80,DK,mw=1040))
def MNY(t,a,b):
    fr=WB.copy();T.blit(fr,MH,0,0,min(1,(t-a)/.3))
    if t<66.0: pop(fr,C1,540,580,t-56.5);pop(fr,C2,1380,580,t-60.0)
    else: pop(fr,C3,960,500,t-66.1);pop(fr,ASKC,960,820,t-66.5)
    T.blit(fr,N2,(W-N2.shape[1])//2,950);return fr
def person(f,name,r1,r2):
    p=Image.open(f).convert("RGBA");p=p.crop(p.getbbox());k=520/p.width;p=p.resize((520,int(p.height*k)),Image.LANCZOS).crop((0,0,520,520))
    bg=Image.new("RGBA",(520,520),(235,236,240,255));bg.alpha_composite(p);m=Image.new("L",(520,520));ImageDraw.Draw(m).ellipse((0,0,519,519),fill=255)
    im,d,pd=base(700,800);d.ellipse((pd+80,pd+20,pd+620,pd+560),fill=RED);im.paste(bg,(pd+90,pd+30),m)
    txt(d,pd+350,pd+630,name,62,RED,mw=650);txt(d,pd+350,pd+706,r1,48,DK,0,mw=650);txt(d,pd+350,pd+760,r2,40,GR,0,mw=650);return np.array(im)
AM=person("am.png","અર્જુન મોઢવાડિયા","વન અને પર્યાવરણ મંત્રી","ગુજરાત સરકાર")
def inf(a_,b_,hot=0): return box(800,200,lambda im,d,p:(txt(d,p+400,p+68,a_,66,"white" if hot else DK,mw=750),txt(d,p+400,p+148,b_,50,"white" if hot else GR,0,mw=750)),hot)
I1,I2,I3,I4=inf("સિંહ વધ્યા, તાળીઓ પડી!","674 થી 891"),inf("પેટ્રોલિંગ ક્યારે વધશે?","લુવારા પૂછે છે",1),inf("કહેવત હતી...","જાગતા નર સદા સુખી"),inf("અહીં તો...","ખેડૂત જાગે ને તંત્ર સુખી!",1)
def MIN(t,a,b):
    fr=WB.copy();pop(fr,AM,410,540,t-a);T.blit(fr,hd2("વનમંત્રી સાહેબ!"),0,0,min(1,(t-a)/.3))
    if t<74.2: pop(fr,I1,1370,460,t-70.0);pop(fr,I2,1370,730,t-72.2)
    else: pop(fr,I3,1370,460,t-74.3);pop(fr,I4,1370,730,t-77.0)
    return fr
_H={}
def hd2(s_):
    if s_ not in _H: _H[s_]=layer(lambda im,d:txt(d,1060,170,s_,86,RED,mw=660))
    return _H[s_]
def pan(e,a_,b_,hot=0,w=560): return box(w,560,lambda im,d,p:(im.alpha_composite(emoji(e,210),(int(p+w/2-105),p+40)),txt(d,p+w/2,p+355,a_,82,"white" if hot else DK,mw=w-50),txt(d,p+w/2,p+470,b_,58,"white" if hot else GR,0,mw=w-50)),hot)
DM=multi(hd("સ્થાનિકોની માંગ",RED),[(pan("🏡","ગામની સીમ","અને વાડી વિસ્તાર"),82.3),(pan("🛣️","આસપાસના","રસ્તાઓ"),83.7),(pan("🔦","સઘન","પેટ્રોલિંગ!",1),85.0)])
CM1=box(1500,170,lambda im,d,p:txt(d,p+750,p+88,"ઘટના બને પછી જ જાગશો?",96,DK,mw=1420))
CM2=box(820,130,lambda im,d,p:txt(d,p+410,p+68,"કોમેન્ટમાં લખજો",72,"white"),1)
VC=vid(75.0,79.5,(.45,.55,1.3),(.45,.55,1.1))
def COM(t,a,b): fr=VC(t,a,b);pop(fr,CM1,960,790,t-a);pop(fr,CM2,960,950,t-a-.6);return fr
def ring(src_fit):
    return src_fit
fn=dict(MAP=MAP,
 VCOW=vid(12.0,23.0,(.5,.5,1.15),(.55,.55,1.35),chip=chipb("શેરીમાં ગાયોની દોડાદોડ!")),
 VL=vid(33.0,37.0,(.5,.4,1.6),(.5,.45,2.1),chip=chipb("પાછળ પધાર્યા વનરાજા")),
 VF=vid(68.5,73.5,(.52,.42,1.7),(.5,.45,1.5),chip=chipb("સિંહ, સિંહણ અને 4 બચ્ચાં (અહેવાલ મુજબ)",w=1200)),
 VG=vid(73.5,79.3,(.45,.55,1.25),(.45,.55,1.5),chip=chipb("આખી હિલચાલ CCTVમાં કેદ")),
 SNG=SNG,CALF=CALF,LIONS=LIONS,MNY=MNY,MIN=MIN,DM=DM,COM=COM,
 VR=vid(72.0,80.5,(.55,.5,1.2),(.6,.55,1.5)),
 A1=vid(16.5,21.0,(.6,.6,1.2),(.65,.65,1.55)),A2=vid(12.5,15.5,(.45,.3,2.0),(.45,.25,2.8)),A3=vid(20.0,23.0,(.5,.45,1.4),(.45,.35,2.2),dim=.6))
g=lambda n,a,b:(n,None,a,b)
SA=[g("A1",0,3.3),g("A2",3.3,6.0),g("A3",6.0,AL)]
def G(n,a,b):
    f=fn[n];fn[n+"_"]=lambda t,a_,b_:f(t+V0,a,b);return g(n+"_",a-V0,b-V0)
SB=[G("MAP",V0,11.2),G("VCOW",11.2,17.6),G("VL",17.6,19.5),G("VF",19.5,25.8),G("VG",25.8,28.4),G("SNG",28.4,37.1),G("CALF",37.1,45.8),G("LIONS",45.8,53.6),
G("MNY",53.6,68.2),G("MIN",68.2,79.9),G("DM",79.9,86.4),G("COM",86.4,90.7),G("VR",90.7,VE)]
B=lambda v:v-V0
c=lambda a,b,l,p,q,chip=None:(a,b,C_(l,[(p,0),(q,1)],chip))
LA=[c(.05,3.3,"રાત્રે 3 વાગ્યે!","ગાયો કેમ ","ભાગી?"),c(3.4,AL+1,"એ એકલું નહોતું!","જુઓ ","પૂરો અહેવાલ")]
cb=lambda a,b,l,p,q:c(B(a),B(b),l,p,q)
LB=[cb(13.5,17.4,"લુવારા: આખું ગામ ઊંઘમાં","આજે વહેલી સવારે, ","CCTV દૃશ્યો")]
SFX_T=(11.2,17.6,19.5,28.6,30.5,32.6,34.7,39.4,41.0,43.3,47.6,50.6,56.5,60.0,66.1,70.0,72.2,74.3,77.0,82.3,83.7,85.0,86.4)
def rep():
    f,g_=F(44,0),F(48);t="પત્રકાર રસીદ સુમરા, જાફરાબાદ";a=int(tl("અહેવાલ",f)+50);w=a+int(tl(t,g_)+60);h=112;p=30;im=shadowed(w,h,p,16);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),16,fill="white");d.rounded_rectangle((p,p,p+a,p+h),16,fill=RED);d.rectangle((p+a-18,p,p+a,p+h),fill=RED)
    d.text((p+a/2,p+h/2+3),"અહેવાલ",font=f,fill="white",anchor="mm");d.text((p+a+(w-a)/2,p+h/2+4),t,font=g_,fill=DK,anchor="mm");return np.array(im)
RP=rep();RT=B(91.0)
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L=L.crop(L.getbbox());L.thumbnail((640,470),Image.LANCZOS);y=50;e.paste(L,((W-L.width)//2,y),L);y+=L.height+60
    d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=110;f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=72;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm");d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()
def raw(sc,t):
    n,p,a,b=sc
    if n=="s":
        u=min(1,max(0,(t-a)/(b-a)));q=[p[1][i]+(p[2][i]-p[1][i])*u for i in range(3)];return T.fit(PH[p[0]],*q)
    return fn[n](t,a,b)
HDH=box(420,170,lambda im,d,p:(txt(d,p+210,p+62,"લુવારા",84,RED),txt(d,p+210,p+136,"તા. સાવરકુંડલા, જિ. અમરેલી",34,GR,0,mw=380)))
def draw(fr,part,t,n):
    G_=t if part=="A" else AL+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G_)
    if n=="s":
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
    for v in SFX_T: put(S["whoosh"],O+B(v)-.1,.5);put(S["stamp"],O+B(v)+.1,.45)
    put(S["whoosh"],O+RT);M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix.wav"],input=M.tobytes())
    out=f"1_YouTube_Long_{NAME}_16x9.mp4"
    e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i","mix.wav","-c:v","libx264","-preset","veryfast","-crf","21","-maxrate","5M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
    w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
    play(SA,"A",w);play(SB,"C",w)
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H},tpad=stop_mode=clone:stop_duration=1","-frames:v",str(int(round(IN*30))),"-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
    for _ in range(int(5.3*FPS)): w(EC)
    e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,round(TOT,2))
