# Chhatariya (Dhari, Amreli) police complaint and plot dispute (30 Dec 2026): 16:9 long video. python3 k.py [preview seconds...]
import sys,os,math
from PIL import Image,ImageDraw,ImageFilter
import numpy as np
import jb
def lg(w):
    L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L=L.crop(L.getbbox());L=L.resize((w,int(L.height*w/L.width)),Image.LANCZOS)
    im=Image.new("RGBA",(L.width+24,L.height+24));s=Image.new("RGBA",im.size);s.paste((0,0,0,130),(12,15),L.getchannel("A"));im=Image.alpha_composite(s.filter(ImageFilter.GaussianBlur(5)),im);im.alpha_composite(L,(12,12));return [np.array(im)]
R=jb.R;jb.santa=lg
from gfx import *
STILL=[float(x) for x in sys.argv[1:]];T=Theme(False,"છતરીયા, તા. ધારી, જિ. અમરેલી");W,H=T.W,T.H
NAME="Chhatariya_Police";REP="અસ્લમ ગાહા, અમરેલી"
AL,IN,V0,VE=7.0,4.3,7.75,118.45
B=lambda v:v-V0
END=B(VE);TOT=AL+END+IN+5.3
def _wm(fr,G):
    w=T.wm.shape[1];P=[(50,830),(W-w-50,850),(50,880),(W-w-50,820)];k=G%5;x,y=P[int(G//5)%4];T.blit(fr,T.wm,x,y,.8*min(1,k/.4,(5-k)/.4))
T.watermark=_wm
C_=T.card;WB=np.dstack([np.repeat(np.linspace(255,226,H)[:,None],W,1).astype(np.uint8)]*3)
def tag(t):
    f=F(30,0);w=int(tl(t,f))+36;im=Image.new("RGBA",(w,50));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,49),9,fill=(25,25,30,205));d.text((w/2,27),t,font=f,fill="white",anchor="mm");return np.array(im)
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
def pan(e,a_,b_,hot=0,w=720): return box(w,600,lambda im,d,p:(im.alpha_composite(emoji(e,220),(int(p+w/2-110),p+45)),txt(d,p+w/2,p+375,a_,88,"white" if hot else DK,mw=w-50),txt(d,p+w/2,p+500,b_,72,"white" if hot else GR,0,mw=w-50)),hot)
hd=lambda s,c=DK:layer(lambda im,d:txt(d,800,110,s,110,c,mw=1400))
big=lambda s,c=DK,z=84:layer(lambda im,d:txt(d,960,915,s,z,c,mw=1700))
def multi(head,ps,note=None,nt=None):
    """white graphic: heading, 2 or 3 panels that pop at their voice times, optional line at the bottom"""
    n=len(ps);xs={1:(960,),2:(540,1380),3:(330,960,1590)}[n]
    def f(t,x,y):
        fr=WB.copy();T.blit(fr,head,0,0,min(1,(t-x)/.25))
        for (a,tt),cx in zip(ps,xs): pop(fr,a,cx,545,t-tt)
        if note is not None:
            if note.shape[1]==W: T.blit(fr,note,0,0,ease((t-(nt or x+.3))/.3))
            else: T.blit(fr,note,(W-note.shape[1])//2,925,ease((t-(nt or x+.3))/.3))
        return fr
    return f
P3=lambda e,a,b,h=0:pan(e,a,b,h,560)
MapScene.PIN=(638,808);MS=MapScene(T)
P3=lambda e,a,b,h=0:pan(e,a,b,h,560)
KL=box(560,170,lambda im,d,p:(txt(d,p+280,p+62,"છતરીયા",92,RED),txt(d,p+280,p+136,"તા. ધારી, જિ. અમરેલી",40,GR,0)))
def MAP(t,a,b): fr=MS.frame(t,a-.9,b);pop(fr,KL,W/2+420,H*.46-30,t-a-.4);return fr
NM=names(T,"આશ્વાસન આપવા ગયેલા ચાર યુવાનો",[("ચિરાગ ઝાલા","આગેવાનો મુજબ"),("પિન્ટુ કોળી","આગેવાનો મુજબ"),("દિલીપ વાઘેલા","‘દિલાનો ઘોડો’ તરીકે જાણીતા"),("અન્ય એક યુવાન","આગેવાનો મુજબ")])
NS=States(T,NM,[B(20.6),B(21.0),B(21.9),B(23.6),B(25.3)],B(28.0))
def NAMES(t,a,b):
    fr=WB.copy();k=max([0]+[i for i,x in enumerate(NS.times) if t>=x]);im=NS.ims[k];im=cv2.resize(im,None,fx=1.22,fy=1.22,interpolation=cv2.INTER_CUBIC);T.blit(fr,im,(W-im.shape[1])//2,(H-im.shape[0])//2-20,min(1,(t-a)/.25));return fr
FLOW=multi(hd("આક્ષેપ શું છે?",RED),[(pan("🤝","દીકરીને","આશ્વાસન આપવા ગયા"),B(28.1)),(pan("📄","ફરિયાદ","એ જ ચાર પર!",1),B(29.6))],tag("સમાજના આગેવાનોના આક્ષેપ મુજબ"))
ABS=multi(hd("સ્ટેશને પહોંચ્યા, પછી?"),[(P3("📨","નોટિસ","મળી"),B(54.5)),(P3("🚶","યુવાનો","હાજર"),B(55.2)),(P3("🪑","અધિકારી","ગેરહાજર!",1),B(56.6))])
IG=multi(hd("કારણ?",RED),[(pan("🎖️","આઈ.જી. સાહેબની","ઈન્સ્પેક્શન પરેડ"),B(58.3)),(pan("🚪","એટલે અધિકારી","સ્ટેશને નહીં",1),B(59.6))])
PROV=multi(hd("આને કહેવાય..."),[(pan("💌","નોતરું","દઈને"),B(61.3)),(pan("🔒","ઘરે","તાળું!",1),B(62.4))])
HC=multi(hd("હવે વાત કોર્ટ સુધી"),[(pan("⚖️","હાઈકોર્ટના દ્વાર","પણ ખખડાવ્યા"),B(73.3))],tag("આગેવાનોના જણાવ્યા મુજબ"))
def person(p,h):
    q=Image.open(R+p).convert("RGBA");q=q.crop(q.getbbox());return np.array(q.resize((int(q.width*h/q.height),h),Image.LANCZOS))
CMP=person("assets/people/bhupendra_patel_cm_cutout.png",760);HSP=person("assets/people/harsh_sanghavi_topi_cutout.png",760)
def card2(a,b,c,hot=0): return box(1060,230,lambda im,d,p:(txt(d,p+530,p+72,a,70,"white" if hot else RED,mw=990),txt(d,p+530,p+165,b,c,"white" if hot else DK,0,mw=990)),hot)
C1=card2("15 ઓગસ્ટ, અમરેલી","મુખ્યમંત્રી ભૂપેન્દ્ર પટેલની જાહેરાત",52);C2=card2("ગામડાંના પાત્ર પરિવારોને","મફત પ્લોટ આપવાની જાહેરાત",56);C3=card2("સરકારી જમીન ઓછી પડે તો?","ખાનગી જમીન ખરીદીને પણ આપીશું",56,1)
def CM(t,a,b):
    fr=WB.copy();i=ease((t-a)/.4);T.blit(fr,CMP,int(1920-CMP.shape[1]-40+(1-i)*500),H-T.bh-CMP.shape[0])
    for k,(c,tt) in enumerate([(C1,B(76.9)),(C2,B(87.0)),(C3,B(82.2))]): pop(fr,c,620,[250,740,500][k],t-tt)
    return fr
def CNT(t,a,b):
    fr=WB.copy();u=ease((t-a)/1.1);im=Image.new("RGBA",(W,H));d=ImageDraw.Draw(im);txt(d,960,230,"જાહેરાતને થયા",90);txt(d,960,520,f"{int(round(137*u))} દિવસ",250,RED);txt(d,960,800,"એ જ જિલ્લામાં પ્લોટની માંગ!",84,DK,mw=1600);T.blit(fr,np.array(im),0,0);return fr
DEM=multi(hd("આગેવાનોની ચીમકી",RED),[(P3("📄","ખોટી ફરિયાદો","પાછી ખેંચો"),B(96.2)),(P3("🏠","હકદાર ગરીબોને","પ્લોટ આપો"),B(97.6)),(P3("🚩","નહીં તો લડત","ગાંધીનગર સુધી",1),B(99.6))],tag("આગેવાનોની માંગ"))
Q0=card2("ગૃહ મંત્રી હર્ષ સંઘવી સાહેબ,","જવાબ આપો",52);Q1=card2("દીકરીને હેરાન કરવાનો આક્ષેપ","તમારી પોલીસે શું કર્યું?",64);Q2=card2("નોટિસ આપી, અધિકારી ન મળ્યા","ધક્કાનો હિસાબ કોણ આપશે?",64,1)
def ASK(t,a,b):
    fr=WB.copy();i=ease((t-a)/.4);T.blit(fr,HSP,int(1920-HSP.shape[1]-60+(1-i)*500),H-T.bh-HSP.shape[0])
    for k,(c,tt) in enumerate([(Q0,B(104.8)),(Q1,B(106.8)),(Q2,B(110.4))]): pop(fr,c,620,[220,500,780][k],t-tt)
    return fr
fn=dict(MAP=MAP,NAMES=NAMES,FLOW=FLOW,ABS=ABS,IG=IG,PROV=PROV,HC=HC,CM=CM,CNT=CNT,DEM=DEM,ASK=ASK)
CL={k:"c"+k+".mp4" for k in("697","698","700","701","702","707","708","709","710")}
s=lambda a,b,c,st,cx=.5,cy=.5,z=1.:("s",(c,st,cx,cy,z),a,b);g=lambda n,a,b:(n,None,a,b)
SA=[s(0,2.6,"698",.2,.5,.55,1.1),s(2.6,4.6,"700",2),s(4.6,AL,"697",1)]
X=lambda a,b,c,st,**k:s(B(a),B(b),c,st,**k)
SB=[X(7.75,10.9,"698",3),g("MAP",B(10.9),B(14.3)),X(14.3,17.5,"710",0),X(17.5,20.6,"701",6),g("NAMES",B(20.6),B(28.0)),g("FLOW",B(28.0),B(31.3)),X(31.3,33.8,"702",1),X(33.8,37.8,"709",0),X(37.8,41.2,"710",6.5),
X(41.2,46.6,"700",4),X(46.6,49.6,"698",6),X(49.6,52.6,"697",4),X(52.6,54.4,"708",.2),g("ABS",B(54.4),B(58.0)),g("IG",B(58.0),B(61.0)),g("PROV",B(61.0),B(64.0)),X(64.0,68.6,"707",1),X(68.6,72.9,"707",6),g("HC",B(72.9),B(75.6)),
g("CM",B(75.6),B(89.0)),g("CNT",B(89.0),B(92.0)),X(92.0,95.7,"698",1),g("DEM",B(95.7),B(101.6)),X(101.6,104.7,"700",7),g("ASK",B(104.7),B(114.8)),X(114.8,116.0,"701",9,z=1.0),s(B(116.0),END,"702",5)]
LA=[(0,2.55,C_("ફરિયાદ ચાર પર!",[("છતરીયાનો ",0),("મામલો",1)])),(2.7,4.75,C_("હાજર આખું ટોળું!",[("ધારી ",0),("પોલીસ સ્ટેશન",1)])),(4.9,AL+1,C_("એવું તે શું બન્યું?",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
c=lambda a,b,l,p,q:(B(a),B(b),C_(l,[(p,0),(q,1)]))
LB=[c(7.8,10.8,"મામલો છતરીયાનો","તા. ધારી, ","જિ. અમરેલી"),c(14.4,17.4,"આગેવાનો શું કહે છે?","સમાજનો ","આક્ષેપ"),c(17.6,20.5,"દીકરીને હેરાનગતિ?","અસામાજિક તત્વો સામે ","આક્ષેપ"),c(31.4,33.7,"“ફરિયાદ ખોટી છે”","આગેવાનોનો ","દાવો"),
c(34.0,41.1,"મહિલા PSI પર આક્ષેપ","દિલીપ વાઘેલાને ","અપમાનજનક શબ્દો કહ્યાનો"),c(41.4,46.5,"ધારી પોલીસ સ્ટેશન","નોટિસ મળી, ","જવાબ લખાવવા પહોંચ્યા"),c(46.8,52.5,"એકલા નહીં!","કોળી અને દલિત સમાજના ","હજારો લોકો (આગેવાનો મુજબ)"),c(52.7,54.3,"અસલી ટ્વિસ્ટ હવે","સ્ટેશનની અંદર ","શું થયું?"),
c(64.2,68.5,"વારંવાર નોટિસ?","હેરાનગતિનો ","આક્ષેપ"),c(68.8,72.8,"લેખિત પહોંચ આપો","“અમે હાજર થયા હતા” ","એનો પુરાવો"),c(92.1,95.6,"માંગ: ગરીબોને પ્લોટ","એ જ ","અમરેલી જિલ્લામાં"),c(101.8,104.6,"પોલીસનો પક્ષ બાકી","આ આક્ષેપો પર હજી ","જવાબ સામે આવ્યો નથી"),c(115.0,115.9,"કોમેન્ટમાં લખજો","જવાબ ","કોણ આપશે?")]
def rep():
    f,g_=F(44,0),F(48);t=REP;a=int(tl("અહેવાલ",f)+50);w=a+int(tl(t,g_)+60);h=112;p=30;im=shadowed(w,h,p,16);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),16,fill="white");d.rounded_rectangle((p,p,p+a,p+h),16,fill=RED);d.rectangle((p+a-18,p,p+a,p+h),fill=RED)
    d.text((p+a/2,p+h/2+3),"અહેવાલ",font=f,fill="white",anchor="mm");d.text((p+a+(w-a)/2,p+h/2+4),t,font=g_,fill=DK,anchor="mm");return np.array(im)
RP=rep();RT=B(116.0)
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L=L.crop(L.getbbox());L.thumbnail((640,470),Image.LANCZOS);y=50;e.paste(L,((W-L.width)//2,y),L);y+=L.height+60
    d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=110;f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=72;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm");d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()
def raw(sc,f,t,mute):
    n,p,a,b=sc
    if n=="s": q=T.fit(f,p[2],p[3],p[4]*(1+.012*(t-a)))
    else: q=fn[n](t,a,b)
    if mute: q=cv2.addWeighted(q,.72,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.28,-3)
    return q
HDH=box(470,170,lambda im,d,p:(txt(d,p+235,p+62,"છતરીયા",92,RED),txt(d,p+235,p+136,"તા. ધારી, જિ. અમરેલી",36,GR,0)))
def draw(fr,part,t,n):
    G=t if part=="A" else AL+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G)
    if n=="s":
        T.watermark(fr,G)
        if part=="A" or t<RT: T.blit(fr,HDH,10,10)
    T.cards(fr,LA if part=="A" else LB,t)
    if part=="C" and t>=RT: i=ease((t-RT)/.35);T.blit(fr,RP,20-(1-i)*900,20,i)
def its(sc,off,n): return frames(CL[sc[1][0]],sc[1][1]+off,n) if sc[0]=="s" else (None for _ in range(n))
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
    if part=="C" and t>=END: return np.zeros((H,W,3),np.uint8)
    sc=[q for q in(SA if part=="A" else SB) if q[2]<=t<q[3]][0];f=next(iter(its(sc,t-sc[2],1)));fr=raw(sc,f,t,part=="A");draw(fr,part,t,sc[0]);return fr
if __name__=="__main__":
    if STILL:
        r=[cv2.resize(still(x),(480,270),interpolation=cv2.INTER_AREA) for x in STILL]
        while len(r)%3: r.append(np.zeros_like(r[0]))
        cv2.imwrite("st.jpg",np.vstack([np.hstack(r[i:i+3]) for i in range(0,len(r),3)]));print(TOT);sys.exit()
    M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx()
    def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
    def fade(x,a=.01,b=.04):
        x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
    vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);O=AL
    put(vs(0,6.95),0);put(vs(V0,VE),O);put(load(R+"assets/brand/redlogo.wav"),O+END+.05,.55)
    for part,SS,o in(("A",SA,0),("C",SB,O)):
        for sc in SS:
            if sc[0]=="s": put(fade(load(CL[sc[1][0]],sc[1][1],sc[1][1]+sc[3]-sc[2],"loudnorm=I=-20:TP=-2"),.15,.2),o+sc[2],.2 if part=="A" else .09)
    E0=O+END+IN;put(load(R+"assets/brand/closing_voice.wav"),E0,1.9);put(S["ding"],E0+1.2,.6)
    put(fade(bed(AL),.2,.3),0);put(fade(bed(END),.4,.6),O);put(S["stamp"],.1,.9)
    for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
    for a,_,_ in LB: put(S["whoosh"],O+a,.9);put(S["ding"],O+a+.28,.7)
    for v in(20.6,28.1,29.6,54.5,55.2,56.6,58.3,61.3,62.4,73.3,76.9,82.2,87.0,89.0,96.2,97.6,99.6,104.8,106.8,110.4): put(S["whoosh"],O+B(v)-.1,.6);put(S["stamp"],O+B(v)+.1,.8)
    put(S["whoosh"],O+RT);M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix.wav"],input=M.tobytes())
    out=f"1_YouTube_Long_{NAME}_16x9.mp4"
    e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i","mix.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","6M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
    w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
    play(SA,"A",w)
    play(SB,"C",w)
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H},tpad=stop_mode=clone:stop_duration=1","-frames:v",str(int(round(IN*30))),"-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
    
    for _ in range(int(5.3*FPS)): w(EC)
    e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,round(TOT,2))
