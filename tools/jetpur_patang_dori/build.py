import sys,json
from gfx import *
from kite import Kite
FMT=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=FMT=="916";T=Theme(V,"બાપુની વાડી, જેતપુર" if V else "બાપુની વાડી, જેતપુર, જિલ્લો રાજકોટ");W,H=T.W,T.H
AL,IN=10.6,4.3;V0=10.8;C1=32.1;BI,BO=4.02,14.36;G1=BO-BI+.12
def B(v): return v-V0+(G1 if v>C1+.001 else 0)
END=B(63.1);TOT=AL+IN+END+5.3;B1=B(C1)+.1
PV=dict(z8332=.44,z8333=.36,z8334=.36,z8335=.42,z8336=.42,z8338=.42,z8340=.5)
def view(clip,tc): return (PV["z"+clip[:4]] if V else .5),.5,1.0
GFX=("MAP","MAP2","KITE","MANJA")
SA=[("8332",.3,1,0,1.75),("8335",.3,1,1.75,3.2),("8334",.2,1,3.2,5.1),("8336",.3,1,5.1,7.3),("8333",.2,.9,7.3,AL)]
HIT=B(23.95)
SC=[("MAP",0,1,0,B(13.95)),("8338",0,1,B(13.95),B(18.4)),("KITE",0,1,B(18.4),B(24.9)),("8332",2.3,.75,B(24.9),B(29.0)),("8335",2.2,1,B(29.0),B(C1)+.03),
("8340",BI,1,B(C1)+.03,B(32.25)),("MANJA",0,1,B(32.25),B(36.45)),("MAP2",0,1,B(36.45),B(40.95)),("8334",3.2,1,B(40.95),B(44.2)),("8333",3.1,.8,B(44.2),B(48.45)),
("8336",4,1,B(48.45),B(49.8)),("8335",4.4,.78,B(49.8),B(54.6)),("8332",5.6,.9,B(54.6),B(57.05)),("8338",4.5,1,B(57.05),B(59.45)),("8333",5.6,.55,B(59.45),END)]
C=T.card
LA=[(0,1.72,C("સ્કૂલેથી ઘરે જતો હતો",[("જેતપુરનો ",1),("12 વર્ષનો ગૌરવ",0)])),(1.87,3.1,C("હોસ્પિટલ પહોંચ્યો!",[("રસ્તામાં ",0),("શું થયું?",1)])),(3.4,5.0,C("પતંગ કોઈનો...",[("ચગાવ્યો ",0),("કોઈએ",1)])),(5.05,7.25,C("હાથ ચિરાયો ગૌરવનો!",[("ઉંમર ફક્ત ",0),("12 વર્ષ",1)])),(7.45,AL+1,C("કેટલી ગંભીર ઈજા?",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
LC=[(.25,B(12.35),C("જેતપુર",[("જિલ્લો ",0),("રાજકોટ",1)])),(B(12.6),B(13.85),C("બાપુની વાડી",[("વિસ્તાર, ",0),("જેતપુર",1)])),(B(14.1),B(18.3),C("ગૌરવ મકવાણા",[("ઉંમર 12 વર્ષ, ",1),("સ્કૂલેથી ઘરે જતો હતો",0)])),
(B(18.6),B(20.7),C("ના પતંગ, ના ફીરકી",[("બસ ખભે ",0),("દફતર",1)])),(B(20.95),B(23.1),C("અચાનક આવી દોરી!",[("રસ્તે ચાલતા ",0),("વિદ્યાર્થી પર",1)])),(B(23.2),B(24.8),C("સીધી હાથમાં વાગી!",[("પતંગની દોરીથી ",0),("ઈજા",1)])),
(B(29.2),B(32.0),C("પિતા શું કહે છે?",[("સાંભળો ",0),("ભરતભાઈને",1)])),(B1+.25,B(32.2),C("ભરતભાઈ મકવાણા",[("બાઈટ: ",1),("ગૌરવના પિતા",0)])),
(B(36.7),B(40.85),C("દહેગામમાં પણ!",[("દોરીથી યુવાનના ગળે ",0),("ઊંડો ઘા",1)])),(B(41.1),B(44.1),C("કઈ દોરી વાગી?",[("હજી ",0),("સ્પષ્ટ નથી",1)])),(B(44.4),B(48.35),C("તપાસ ક્યારે થશે?",[("ઉતરાણ પહેલાં, ",0),("કે પછી?",1)])),
(B(48.7),B(49.75),C("ગૌરવનો હાથ?",[("હવે ",0),("જવાબ",1)])),(B(50.0),B(53.2),C("ઈજા ગંભીર!",[("સારવાર: ",1),("જેતપુર સરકારી હોસ્પિટલ",0)])),(B(53.3),B(54.5),C("ટાંકા લેવા પડ્યા!",[("જેતપુર ",0),("સરકારી હોસ્પિટલ",1)])),(B(54.75),B(56.95),C("મજા કોઈની,",[("ટાંકા ",1),("ગૌરવને!",0)])),
(B(57.2),B(59.4),C("જોખમી દોરી વેચાય છે?",[("તમારા ",0),("વિસ્તારમાં",1)])),(B(59.55),END+1,C("કોમેન્ટમાં લખજો",[("ગામ અને વિસ્તારનું ",0),("નામ સાથે",1)]))]
STAMP=(3,5,8,13)
def cal():
    w,h=(860,560) if V else (820,400);out=[]
    for k in range(2):
        im,d,p=base(w,h);hh=110 if V else 84;d.rounded_rectangle((p,p,p+w,p+hh+20),22,fill=RED);d.rectangle((p,p+hh,p+w,p+hh+20),fill="white");d.text((p+w/2,p+hh/2+3),"જાન્યુઆરી",font=F(70 if V else 54),fill="white",anchor="mm")
        for q in(.18,.82): d.rounded_rectangle((p+w*q-12,p-18,p+w*q+12,p+34),10,fill=(60,60,68))
        d.text((p+w/2,p+hh+(h-hh)*.40),"14",font=F(230 if V else 170),fill=DK,anchor="mm");d.text((p+w/2,p+h-(62 if V else 48)),("ઉતરાણ હજી બાકી છે!","દોરીને કોણ સમજાવે?")[k],font=F(64 if V else 54),fill=(GR,RED)[k],anchor="mm");out.append(im)
    return out
def ban():
    w,h=(980,440) if V else (1300,290);out=[]
    for k in range(5):
        im,d,p=base(w,h);bw=(w-60)/2;f=F(58 if V else 60)
        for i,t in enumerate(("ચાઈનીઝ દોરી","કાચ પાયેલી દોરી")):
            x=p+20+i*(bw+20);on=k>i;d.rounded_rectangle((x,p+22,x+bw,p+h-(170 if V else 130)),16,fill=(253,232,234) if on else (238,239,243))
            if on:
                g=emoji("🚫",72);f=F(50);tw=tl(t,f)+90;X=x+bw/2-tw/2;Y=p+22+(h-152)/2;im.alpha_composite(g,(int(X),int(Y-36)));d.text((X+90,Y+2),t,font=f,fill=RED,anchor="lm")
        if k>=3: d.text((p+w/2,p+h-(88 if V else 66)),"પ્રતિબંધ છે!" if k==3 else "પ્રતિબંધ છે... કાગળ પર!",font=F(80 if V else 72),fill=DK if k==3 else RED,anchor="mm")
        out.append(im)
    return out
ST=[States(T,cal(),[B(25.1),B(26.75)],B(28.95)),States(T,ban(),[B(32.35),B(32.55),B(33.35),B(34.5),B(35.65)],B(36.4))]
def lab(t):
    f=F(36 if V else 30,0);w=int(tl(t,f))+36;im=Image.new("RGBA",(w,62 if V else 52));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,im.height-1),10,fill=(20,20,26,180));d.text((w/2,im.height/2+2),t,font=f,fill="white",anchor="mm");return np.array(im)
LB=[(B(18.4),B(24.9),lab("ગ્રાફિક્સ")),(B(32.25),B(36.45),lab("પ્રતીકાત્મક તસવીર")),(B(36.45),B(40.95),lab("સ્ત્રોત: DeshGujarat, 22 ડિસેમ્બર 2026"))]
def crop(a,x,y,w):
    h=w*H/W;M=np.float32([[W/w,0,-(x-w/2)*W/w],[0,H/h,-(y-h/2)*H/h]]);return cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
MJ=cv2.imread("manja.png");KT=Kite(T)
def manja(t,s): z=1+.04*(t-s[3]);return crop(MJ,1010,790,(380 if V else 1240)/z)
def mla(*a): pass
MapScene.PIN=(550,711);ms=MapScene(T);MapScene.PIN=(1027,402);ms2=MapScene(T)
def reporter():
    a,b="અહેવાલ","ચિરાગ સોલંકી, જેતપુર";fa,fb=F(40 if V else 34,0),F(62 if V else 54);w=int(tl(b,fb))+75;h=165 if V else 142;p=24
    im=shadowed(w,h,p,16,140,10);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),16,fill="white");d.rounded_rectangle((p,p,p+16,p+h),8,fill=RED);d.text((p+42,p+h*.27),a,font=fa,fill=RED,anchor="lm");d.text((p+42,p+h*.66),b,font=fb,fill=DK,anchor="lm");return np.array(im)
RP=reporter();RT=B(60.55)
def rpt(fr,t):
    if t>=RT: i=ease((t-RT)/.4);T.blit(fr,RP,16-(1-i)*560,200 if V else 24,i)
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((760,580) if V else (560,425),Image.LANCZOS)
    y=360 if V else 50;e.paste(L,((W-L.width)//2,y),L);y+=L.height+(90 if V else 45);d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(56 if V else 52,0),fill=GR,anchor="mm");y+=130 if V else 105
    f=F(64 if V else 58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=170 if V else 125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(46 if V else 42,0),fill=GR,anchor="mm");y+=80 if V else 68;d.text((W/2,y),"9326358974",font=F(76 if V else 64,0),fill=RED,anchor="mm")
    d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()
def draw(fr,part,t):
    T.blit(fr,T.ov,0,0);G=t if part=="A" else AL+IN+t
    if not(part=="C" and any(x[0] in GFX and x[3]<=t<x[4] for x in SC)): T.watermark(fr,G)
    T.cards(fr,LA if part=="A" else LC,t)
    if part=="C":
        for s in ST: s.draw(fr,t)
        rpt(fr,t)
        for a,b,im in LB:
            if a<=t<b: T.blit(fr,im,24,200 if V else 28,min(1,(t-a)/.3))
def raw(cl,f,tc,t,s,mute):
    if cl=="MAP": return ms.frame(t,s[3],s[4])
    if cl=="MAP2": return ms2.frame(t,s[3],s[4])
    if cl=="KITE": return KT.frame(t,s[3],HIT,s[4])
    if cl=="MANJA": return manja(t,s)
    return T.fit(f,*view(cl,tc),mute)
def play(S,part,sink):
    prev=None;N=int(round(S[-1][4]*FPS));i=0
    for s in S:
        cl,ss,sp,t0,t1=s;n=int(round(t1*FPS))-i;it=frames(f"raw/{cl[:4]}.mp4",ss,n,sp) if cl not in GFX else (None for _ in range(n))
        for j,f in enumerate(it):
            t=i/FPS;fr=raw(cl,f,ss+j/FPS*sp,t,s,part=="A")
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            keep=fr.copy() if j>=n-1 else None;draw(fr,part,t);sink(fr);i+=1
            if keep is not None: last=keep
        prev=last
if STILL:
    o=[]
    for x in STILL:
        part,t=("A",x) if x<AL else ("C",x-AL-IN)
        if part=="C" and t>=END: o.append(EC);continue
        for s in(SA if part=="A" else SC):
            if s[3]<=t<s[4]: break
        cl,ss,sp,t0,t1=s;tc=ss+(t-t0)*sp;f=None if cl in GFX else list(frames(f"raw/{cl[:4]}.mp4",max(0,tc-.05),2))[-1];fr=raw(cl,f,tc,t,s,part=="A");draw(fr,part,t);o.append(fr)
    r=[cv2.resize(x,(W//4,H//4),interpolation=cv2.INTER_AREA) for x in o];n=8 if V else 4
    while len(r)%n: r.append(np.zeros_like(r[0]))
    cv2.imwrite(f"st{FMT}.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));sys.exit()
# ---- sound
M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx()
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);O=AL+IN
BAF="highpass=f=110,afftdn=nr=8:nf=-38,equalizer=f=3000:t=q:w=1.0:g=2,acompressor=threshold=-22dB:ratio=3:attack=8:release=150:makeup=2,loudnorm=I=-16:TP=-1.5"
put(vs(0,10.5),0);put(load(R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4"),AL)
put(vs(V0,C1),O);put(vs(C1+.2,63.1),O+B(C1+.2))
bw=load("raw/8340.mp4",None,None,BAF);put(fade(bw[int(BI*SR):int(BO*SR)],.03,.05),O+B1,1.0)
amb=lambda f,a,b,t,g:put(fade(load(f"raw/{f}.mp4",a,b,"highpass=f=120,loudnorm=I=-24:TP=-3"),.15,.4),t,g)
amb("8335",0,8,0,.12);put(S["stamp"],O+HIT,1.0);put(S["whoosh"],O+HIT-.35,1.3)
put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
b=bed(AL,.05);k=int(.3*SR);b[:k]*=np.linspace(0,1,k)[:,None];put(fade(b,.01,.3),0);put(fade(bed(TOT-O,.05),.4,.6),O)
put(S["stamp"],0,.9)
for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
for i,(a,_,_) in enumerate(LC): put(S["whoosh"],O+a);put(S["stamp" if i in STAMP else "ding"],O+a+.28)
for j,s in enumerate(ST):
    put(S["whoosh"],O+s.times[0])
    if len(s.times)<8:
        for x in s.times[1:]: put(S["stamp"],O+x,.8)
    else: put(S["stamp"],O+s.times[-1]);put(S["ding"],O+s.times[-1],.7)
put(S["whoosh"],O+RT,.7)
M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix{FMT}.wav"],input=M.tobytes())
out=f"1_YouTube_Long_Jetpur_Patang_Dori_{'9x16' if V else '16x9'}.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix{FMT}.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","5M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(fr.tobytes())
play(SA,"A",w)
w2=subprocess.run(["ffmpeg","-v","error","-i",R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4","-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE).stdout;e.stdin.write(w2)
play(SC,"C",w)
for _ in range(int(5.3*FPS)): w(EC)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
