import sys;MODE=sys.argv[1];ST=[float(x) for x in sys.argv[2:]]
import jb,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
def logo0(w):
    l=Image.open(jb.R+"assets/brand/bharat_setu_logo.png").convert("RGBA");l=l.crop(l.getbbox());w=int(w*.80);l=l.resize((w,int(l.height*w/l.width)),Image.LANCZOS)
    im=Image.new("RGBA",(l.width+30,l.height+30));s=Image.new("RGBA",im.size);s.paste((0,0,0,150),(15,18),l.getchannel("A"));im=s.filter(ImageFilter.GaussianBlur(7));im.alpha_composite(l,(15,15));return [np.array(im)]
jb.santa=logo0
from gfx import *
import gfx
from sc import *
V=False;T=Theme(V,"અરબવાડા મસ્જિદ, અમરેલી");W,H=T.W,T.H;C=T.card
AL,IN=11.95,4.3;B0,BE=14.8,87.95
v=lambda x:x-B0
END=v(BE);TOT=AL+IN+END+5.3
class Clip:
    def __init__(s,n): s.p,s.i,s.c=f"v{n}.mp4",-1,None
    def at(s,t):
        n=max(0,int(t*30+.01))
        if s.c is None or n<s.i or n>s.i+90: s.c=cv2.VideoCapture(s.p);s.c.set(cv2.CAP_PROP_POS_FRAMES,n);s.i=n-1
        while s.i<n:
            ok,f=s.c.read();s.i+=1
            if ok:s.f=f
        return s.f
CL={n:Clip(n) for n in(561,562,563,564,565,567,569,573,575,581,584,585)}
p1,p2=cv2.imread("p1.jpg"),cv2.imread("p2.jpg")
p2[850:1015,685:1100]=cv2.GaussianBlur(p2[850:1015,685:1100],(0,0),9)
_c=cv2.VideoCapture("v573.mp4");_c.set(1,int(6.0*30));NUM=_c.read()[1]
PH={"p1":p1[640:1316],"p2":p2,"num":NUM}
SH=Show(T)
def mutef(q): return cv2.addWeighted(q,.72,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.28,-3)
bgr=lambda im:np.array(im.convert("RGB"))[...,::-1].copy()
def lab(t):
    f=F(38 if V else 32,0);w=int(tl(t,f))+40;l=Image.new("RGBA",(w,62));d=ImageDraw.Draw(l);d.rounded_rectangle((0,0,w-1,61),10,fill=(20,20,26,205));d.text((w/2,33),t,font=f,fill="white",anchor="mm");return np.array(l)
LG_=lab("ગ્રાફિક્સ")
def head():
    a,b="અમરેલી","અરબવાડા મસ્જિદ, જિ. અમરેલી";f,g=F(100),F(38,0);w=int(max(tl(a,f),tl(b,g)))+70;h=160;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
HD=head();HX,HY=6,0
LA=[(0,1.6,C("એક નહીં, બે નહીં...",[("મસ્જિદમાં ",0),("શું થયું?",1)])),(1.75,4.1,C("11 વરરાજા!",[("એક જ ",0),("મસ્જિદમાં",1)])),(4.35,7.35,C("જરા કાન ખોલજો!",[("દેવું કરીને ",0),("વટ પાડનારા",1)])),(7.6,10.45,C("શું સલાહ આપી?",[("પીર સાહેબે ",0),("વરરાજાઓને",1)])),(10.65,AL+1,C("જવાબ અંદર છે!",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
SA=[(573,4.2,1,0,1.65,(1.1,.5,.5)),("p1",0,1,1.65,4.2,(1.05,.55,.4)),("DJ",0,1,4.2,7.45,None),(581,8.0,1,7.45,10.5,(1.0,.5,.5)),(563,14.6,1,10.5,AL,(1.0,.5,.5))]
L=[]
def K(a,b,*x): L.append((v(a),v(b),C(*x)))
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
gfx.MapScene.PIN=(681,746);ms=MapScene(T);ms.px,ms.py=ms.P+ms.K*681,ms.P+ms.K*746
def tiles(it):
    w,h=1500,250;cw=w/3;out=[]
    for k in range(1,4):
        im,d,p=base(w,h)
        for i,(e,s) in enumerate(it):
            x=p+cw*(i+.5)
            if i: d.line((p+cw*i,p+36,p+cw*i,p+h-36),fill=(214,215,220),width=4)
            if i<k: g=emoji(e,112);im.alpha_composite(g,(int(x-g.width/2),p+22));d.text((x,p+h-56),s,font=F(60),fill=RED if i==k-1 else DK,anchor="mm")
            else: d.text((x,p+h/2),"?",font=F(110),fill=(214,215,220),anchor="mm")
        out.append(im)
    return out
K(14.95,16.65,"અરબવાડા મસ્જિદ",[("સ્થળ: ",0),("અમરેલી",1)]);K(16.95,19.2,"ફૂલોના સહેરા!",[("એક નહીં, ",0),("આખી હરોળ",1)]);K(19.45,21.15,"હાથે નંબર લગાવ્યા!",[("વરરાજા ",0),("એટલા બધા",1)])
K(21.45,23.75,"ઝાઝા હાથ રળિયામણા",[("જૂની ",0),("કહેવત",1)]);K(25.3,27.4,"ઝાઝા વરરાજા રળિયામણા!",[("અમરેલીની ",0),("નવી કહેવત",1)])
K(27.75,28.65,"કાઠિયાવાડ એકેડમી",[("આયોજક: ",0),("અમરેલી",1)]);K(28.75,30.15,"નુરાની માનવ સેવા",[("સાથે મળીને ",0),("આયોજન",1)]);K(30.3,32.3,"સમૂહ નિકાહ",[("બે સંસ્થાનો ",0),("સંયુક્ત ઉપક્રમ",1)])
K(39.3,41.75,"સાચવવી મોંઘી!",[("કંકોત્રી, વાંચવા ",0),("કરતાં",1)]);K(42.4,44.4,"વરરાજા પરણે...",[("ડીજે ",0),("ધમધમે",1)]);K(44.55,45.95,"પડોશી દવા શોધે!",[("વરઘોડો ",0),("આવી ગયો",1)])
K(46.5,48.35,"જમણવાર: 1 કલાક",[("મહેમાન ",0),("જમીને રવાના",1)]);K(48.8,50.95,"હપ્તા: વર્ષો સુધી!",[("ભરે ",0),("કોણ? બાપ!",1)])
K(58.2,62.3,"સાદગીથી શરૂઆત!",[("11 યુગલોની ",0),("નવી જિંદગી",1)]);K(62.9,66.35,"ખુત્બા-એ-નિકાહ",[("પઢાવનાર: ",0),("પીર સય્યદ મેહબૂબબાપુ કાદરી અહમદી",1)]);K(66.6,69.6,"સુખી જીવનની દુઆ",[("નવદંપતીઓ ",0),("માટે",1)])
K(69.95,71.4,"બાપુની સલાહ શું?",[("હવે ",0),("જવાબ",1)]);K(76.1,77.1,"વાત સીધી છે",[("સાદગી, ",0),("ખર્ચ નહીં",1)]);K(77.35,79.0,"ગળે ઊતરશે?",[("સમાજના ",0),("સવાલ એ છે",1)]);K(79.35,82.3,"લગ્નમાં લાખો ખર્ચાય!",[("હવે સવાલ ",0),("તમને",1)]);K(86.65,88.5,"સાચું લખજો!",[("કોમેન્ટમાં ",0),("તમારો જવાબ",1)])
S_=[States(T,tiles([("💍","11 યુગલો"),("🕌","એક જ પ્રસંગ"),("🌿","સાદગી")]),[v(32.6),v(33.75),v(35.0)],v(36.35)),States(T,two("સાદગીથી શરૂઆત કરો","🌿","ફોગટ ખર્ચથી બચો","💸"),[v(71.65),v(74.2)],v(75.95)),States(T,two("દીકરા-દીકરીની ખુશી?","❤️","લોકો શું કહેશે?","🗣️"),[v(82.5),v(84.4)],v(86.5))]
F_=(1.0,.5,.5)
SC=[("MAP",0,1,0,v(16.75),None),(561,3.4,.8,v(16.75),v(19.35),(1.05,.5,.5)),("num",0,1,v(19.35),v(21.25),(1.35,.45,.62)),(581,11.0,1,v(21.25),v(23.85),F_),(584,3.0,1,v(23.85),v(27.45),(1.12,.5,.7)),
(564,5.6,1,v(27.45),v(28.7),F_),(563,13.6,1,v(28.7),v(30.25),F_),(563,5.0,1,v(30.25),v(32.4),F_),(573,1.5,1,v(32.4),v(36.35),F_),
("TITLE",0,1,v(36.35),v(38.3),None),("KANK",0,1,v(38.3),v(41.8),None),("DJ",0,1,v(41.8),v(46.05),None),("HAPTA",0,1,v(46.05),v(51.0),None),("GUEST",0,1,v(51.0),v(57.4),None),
(584,18.5,1,v(57.4),v(59.9),(1.12,.5,.6)),(561,8.0,1,v(59.9),v(62.5),F_),(562,1.0,1,v(62.5),v(66.45),F_),("p2",0,1,v(66.45),v(69.7),(1.05,.4,.55)),
(567,3.0,1,v(69.7),v(71.5),F_),(581,30.5,1,v(71.5),v(76.0),F_),(569,5.0,1,v(76.0),v(79.05),(1.1,.45,.8)),(564,.4,1,v(79.05),v(82.4),F_),(584,8.0,1,v(82.4),v(86.5),(1.1,.5,.7)),(561,5.0,1,v(86.5),END+.03,F_)]
def ring(fr,x,y,r,u):
    g=ease(u/.35);n=(int(r*(1.4-.4*g)),)*2
    for c,w in(((255,255,255),16),((28,14,200),9)): cv2.ellipse(fr,(int(x),int(y)),n,0,-90,-90+360*g,c,w,cv2.LINE_AA)
def raw(s,t):
    k=s[0];u=max(0,t-s[3])
    if k in PH:
        z,cx,cy=s[5];Z=z*(1+.06*u/(s[4]-s[3]));q=T.fit(PH[k],cx,cy,Z,0)
        if k=="num":
            h,w=PH[k].shape[:2];ch=h/Z;cw=ch*W/H;ox=np.clip(cx*w-cw/2,0,w-cw);oy=np.clip(cy*h-ch/2,0,h-ch)
            for i,(a,b) in enumerate(NP):
                if u>.25+.3*i: ring(q,(a-ox)*W/cw,(b-oy)*W/cw,78,u-.25-.3*i)
        return q
    if isinstance(k,str):
        return dict(MAP=lambda:ms.frame(t,s[3],s[4]),TITLE=lambda:SH.title(u),KANK=lambda:SH.kank(u),DJ=lambda:SH.dj(u,s in SA),HAPTA=lambda:SH.hapta(u),GUEST=lambda:SH.guest(u,v(55.5)-s[3]))[k]()
    f=CL[k].at(s[1]+u*s[2]);z,cx,cy=s[5];q=T.fit(f,cx,cy,z*(1+.05*u/(s[4]-s[3])),0);return mutef(q) if s in SA else q
NP=((137,371),(598,231))
def over(fr,part,t,s):
    G=t if part=="A" else AL+IN+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G)
    if not isinstance(s[0],str) or s[0] in PH: T.watermark(fr,G)
    elif s[0]!="MAP": T.blit(fr,LG_,20,20 if part=="C" else 250)
    if part=="A": T.blit(fr,HD,HX,HY)
    T.cards(fr,LA if part=="A" else L,t)
    if part=="C":
        for q in S_: q.draw(fr,t)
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
mu=load(jb.R+"assets/music/lokdayro_instrumental_90s.mp3");mu=np.concatenate([mu[:int(74*SR)]]*2);mu*=.032/np.sqrt((mu**2).mean())
bg=lambda T:fade(mu[:int(T*SR)],.2,.6)
O=AL+IN;IR=jb.R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"
put(vs(0,11.78),0);put(bg(AL),0);put(S["boom"],0)
for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["boom" if a==1.75 else "ding"],a+.2,.8)
for i in range(6): put(S["kick"],4.2+i*.5,.8)
put(load(IR),AL);put(vs(B0,BE),O);put(bg(TOT-O),O);put(load(jb.R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
for a,_,_ in L:
    x=a+B0;q=57.5<x<69.8;put(S["whoosh"],O+a,.35 if q else .8);put(S["stamp" if 25<x<26 else "ding"],O+a+.25,.35 if q else .8)
for w_ in S_:
    for x in w_.times: put(S["whoosh"],O+x,.7);put(S["ding"],O+x+.1,.45)
for i in range(8): put(S["kick"],O+v(41.8)+i*.5,.9)
for x,n in((36.9,"boom"),(40.4,"stamp"),(19.7,"ding"),(20.0,"ding"),(44.6,"boing"),(48.3,"boing"),(55.5,"boing")): put(S[n],O+v(x),1.)
for i in range(9): put(S["ding"],O+v(48.6)+i*.24,.2)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix_169.wav"],input=M.tobytes())
out="1_YouTube_Long_Amreli_Samuh_Nikah_16x9.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","3.6M" if not V else "8M","-bufsize","12M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SA,"A",w)
e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",IR,"-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout);play(SC,"C",w);E_=endcard()
for _ in range(int(5.3*FPS)): w(E_)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
