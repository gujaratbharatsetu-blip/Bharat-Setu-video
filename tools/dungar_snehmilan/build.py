import sys,json
from gfx import *
FMT=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=FMT=="916";T=Theme(V,"ડુંગર, રાજુલા" if V else "ડુંગર, તાલુકો રાજુલા, જિલ્લો અમરેલી");W,H=T.W,T.H
AL,IN=10.45,4.3;V0=10.65;C1=68.2;SB=(53.95,61.9);G1=SB[1]-SB[0]+.25
def B(v): return v-V0+(G1 if v>C1+.001 else 0)
END=B(89.28);TOT=AL+IN+END+5.3;B1=B(C1)+.05
IMG={"GRP":cv2.imread("grp.jpg")[40:]}
for k,n in dict(HIL="16.5",SUN="19.5",SCH="17.5",BUI="21",OFF="22.5").items():
    a=cv2.imread(f"s/r{n}.png");IMG[k]=a[293:556] if k=="BUI" else a[249:601]
GFX=("MAP",)+tuple(IMG)
# (clip,start,speed,t0,t1[,cx,cy]) cx,cy = crop centre
SA=[("rel",42.0,.74,0,3.85),("ree",2,1,3.85,5.95,.45,.72),("vid",125.7,1,5.95,8.1,.58,.5),("ree",9.3,1,8.1,AL,.5,.68)]
SC=[("MAP",0,1,0,B(13.45)),("GRP",0,1,B(13.45),B(17.0)),("ree",5,1,B(17.0),B(20.4),.5,.7),("rel",41.95,.52,B(20.4),B(26.0)),("rel",23.75,1.2,B(26.0),B(28.6)),("SUN",0,1,B(28.6),B(32.15)),("ree",8.3,1,B(32.15),B(34.95),.5,.7),
("rel",42.0,1,B(34.95),B(36.6)),("rel",36.15,1,B(36.6),B(39.45)),("GRP",1,1,B(39.45),B(43.3)),("HIL",0,1,B(43.3),B(47.45)),
("ree",28.5,.95,B(47.45),B(54.0),.5,.62),("rel",23.75,.95,B(54.0),B(57.35)),("BUI",0,1,B(57.35),B(60.2)),("SCH",0,1,B(60.2),B(63.65)),
("vid",.1,1,B(63.65),B(C1)+.05,.62,.5),("vid",59.2,1,B(C1)+.05,B(68.3),.6,.5),("vib",38.9,1,B(68.3),B(77.0),.5,.5),("vid",116.6,1,B(77.0),B(82.15),.4,.5),("rel",36.15,.75,B(82.15),B(86.95)),("GRP",0,1,B(86.95),END)]
C=T.card
LA=[(0,3.75,C("35 વર્ષે ફરી ક્લાસ!",[("સફેદ વાળવાળા ",0),("વિદ્યાર્થીઓ",1)])),(4.2,5.8,C("હોદ્દા વધ્યા!",[("ઉંમર ",0),("પણ વધી",1)])),(6.1,7.95,C("માથાં ઝૂકી ગયાં!",[("પણ અહીં ",0),("બધાનાં",1)])),(8.3,AL+1,C("કોની સામે?",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
LC=[(.3,B(13.35),C("ડુંગર ગામ",[("તાલુકો રાજુલા, ",1),("જિલ્લો અમરેલી",0)])),(B(13.6),B(15.95),C("જે. એન. મહેતા હાઈસ્કૂલ",[("ડુંગરની ",0),("ઐતિહાસિક શાળા",1)])),(B(16.1),B(20.2),C("35 વર્ષે પહેલી વાર!",[("ભૂતપૂર્વ વિદ્યાર્થીઓનું ",0),("સ્નેહમિલન",1)])),
(B(26.2),B(28.45),C("દેશ-વિદેશથી આવ્યા!",[("મિત્રો ",0),("ફરી ભેગા",1)])),(B(32.4),B(34.8),C("સીધા સ્કૂલે જ!",[("મેસેજ નહીં, ",0),("હાજરી",1)])),(B(35.1),B(36.5),C("વર્ગખંડની મસ્તી",[("યાદો ",0),("તાજી થઈ",1)])),(B(36.75),B(39.3),C("રિસેસની રમૂજ",[("બધું ",0),("ફરી તાજું!",1)])),
(B(39.6),B(43.15),C("ડુંગરનાં દીકરી",[("આ જ શાળાનાં ",0),("ભૂતપૂર્વ વિદ્યાર્થીની",1)])),(B(43.4),B(47.3),C("ભાવનાબેન મકવાણા",[("ભૂતપૂર્વ ધારાસભ્ય, ",0),("મહુવા",1)])),
(B(47.6),B(49.6),C("મહેનત કોની?",[("બધાને ",0),("ભેગા કરવાની",1)])),(B(63.95),B(65.95),C("હવે જવાબ!",[("માથાં ",0),("કોની સામે ઝૂક્યાં?",1)])),(B(66.1),B(C1)+.05,C("ગુરુજનોનું માન!",[("35 વર્ષ પછી ",0),("પણ એ જ આદર",1)])),(B1+.3,B1+G1-.3,C("ગુરુર્બ્રહ્મા...",[("કાર્યક્રમનો ",0),("અસલ અવાજ",1)]))]
def timeline(T):
    R_=[("1989","ધોરણ 8"),("1990","ધોરણ 9"),("1991","ધોરણ 10")];w,h=(980,330) if V else (1240,240);out=[]
    for k in range(4):
        im,d,p=base(w,h);y=p+h*.62;xs=[p+w*(1+2*i)/6 for i in range(3)];d.line((xs[0],y,xs[2],y),fill=(214,215,220),width=10)
        if k>1: d.line((xs[0],y,xs[k-1],y),fill=RED,width=10)
        for i,(a,b) in enumerate(R_):
            on=i<k;r=20 if V else 16;d.ellipse((xs[i]-r,y-r,xs[i]+r,y+r),fill=RED if on else (205,206,211))
            if on: d.text((xs[i],y-(88 if V else 66)),a,font=F(98 if V else 78),fill=RED,anchor="mm");d.text((xs[i],y+(66 if V else 48)),b,font=F(58 if V else 46,0),fill=DK,anchor="mm")
        out.append(im)
    return out
def chat(T):
    w,h=(980,450) if V else (1240,300);out=[];f=F(56 if V else 44,0);g=F(40 if V else 32,0)
    for k in range(3):
        im,d,p=base(w,h);hh=84 if V else 62;d.rounded_rectangle((p,p,p+w,p+hh+20),22,fill=RED);d.rectangle((p,p+hh,p+w,p+hh+20),fill="white");e=emoji("👥",56 if V else 42);im.alpha_composite(e,(p+30,p+int(hh/2-e.height/2)));d.text((p+110,p+hh/2+3),"સ્કૂલના જૂના મિત્રો",font=F(46 if V else 36),fill="white",anchor="lm")
        s="ચાલો, આ વખતે તો મળીએ!";bw=tl(s,f)+60;y=p+hh+(34 if V else 22);bh=110 if V else 80
        if k>0: d.rounded_rectangle((p+36,y,p+36+bw,y+bh),20,fill=(236,238,242));d.text((p+66,y+bh/2+3),s,font=f,fill=DK,anchor="lm")
        if k>1:
            y2=y+bh+(28 if V else 18);s="બધાએ વાંચ્યું, જવાબ કોઈનો નહીં!";e=emoji("👀",70 if V else 54);im.alpha_composite(e,(p+44,int(y2)));d.text((p+140,y2+(36 if V else 28)),s,font=F(54 if V else 44),fill=RED,anchor="lm")
        out.append(im)
    return out
def goog(T):
    w,h=(980,400) if V else (1240,270);out=[];f=F(56 if V else 48);es=165 if V else 115
    for k in(1,2):
        im,d,p=base(w,h);m=p+w/2
        if k==2: d.rounded_rectangle((m,p,p+w,p+h),22,fill=RED);d.rectangle((m,p,m+30,p+h),fill=RED)
        else: d.line((m,p+40,m,p+h-40),fill=(214,215,220),width=4)
        y=p+h-(80 if V else 54);a=emoji("🔍",es);im.alpha_composite(a,(int(p+w/4-a.width/2),p+(48 if V else 28)));d.text((p+w/4,y),"ગૂગલ: જવાબ",font=f,fill=GR,anchor="mm")
        if k==2: b=emoji("👂",es);im.alpha_composite(b,(int(p+w*3/4-b.width/2),p+(48 if V else 28)));d.text((p+w*3/4,y),"ગુરુ: સાચો રસ્તો",font=f,fill="white",anchor="mm")
        else: d.text((p+w*3/4,p+h/2),"?",font=F(150 if V else 110),fill=(214,215,220),anchor="mm")
        out.append(im)
    return out
def ask(T):
    w,h=(980,330) if V else (1240,230);out=[]
    for k in(0,1):
        im,d,p=base(w,h);s="“મળીએ, મળીએ”";d.text((p+w/2,p+h*.28),s,font=F(104 if V else 80),fill=RED,anchor="mm");s="તમારા ગ્રુપમાં કેટલાં વર્ષથી ચાલે છે?";d.text((p+w/2,p+h*.57),s,font=F(54 if V else 46,0),fill=DK,anchor="mm")
        if k: d.text((p+w/2,p+h*.83),"કોમેન્ટમાં લખજો",font=F(56 if V else 44),fill=RED,anchor="mm")
        out.append(im)
    return out
O1=[("સુનિલભાઈ દોષી","મુંબઈ"),("હરેશભાઈ વાણિયા","વડોદરા"),("ફિરોઝ અજમેરી","સુરત"),("વાલજીભાઈ વાણિયા","અમદાવાદ")]
O2=[("પિયુષભાઈ મહેતા","આયોજક"),("દીપાબેન સાગર","આયોજક"),("ડૉ. જસ્મિન પડિયા","પ્રોફેસર, જીએલએસ યુનિવર્સિટી")]
TE=[("અરવિંદ જોશી","ભૂતપૂર્વ શિક્ષક"),("અશ્વિન રાજ્યગુરુ","ભૂતપૂર્વ શિક્ષક"),("ભટ્ટ સાહેબ","ભૂતપૂર્વ શિક્ષક"),("જોરૂ સાહેબ","વર્તમાન આચાર્ય")]
ST=[States(T,timeline(T),[B(20.5),B(20.75),B(22.4),B(23.75)],B(25.9)),States(T,chat(T),[B(28.75),B(29.4),B(30.3)],B(32.05)),
States(T,names(T,"બધાને ભેગા કરનારા મિત્રો",O1),[B(49.75),B(50.3),B(52.2),B(54.1),B(55.95)],B(57.25)),States(T,names(T,"બધાને ભેગા કરનારા મિત્રો",O2),[B(57.35),B(57.55),B(58.75),B(61.9)],B(63.55)),
States(T,names(T,"ગુરુજનો",TE),[B(69.05),B(69.4),B(70.6),B(71.9),B(74.2)],B(76.85)),States(T,goog(T),[B(77.15),B(80.0)],B(82.0)),States(T,ask(T),[B(82.35),B(86.0)],B(86.95))]
def photo(k,t,s,mute):
    a=IMG[k];h,w=a.shape[:2];z=1.02+.018*(t-s[3])
    if k=="GRP":
        u=min(1,(t-s[3])/4);cx=.5;cy=.30+.14*u if s[1]==0 else .26
        if s[1]: z=1.25+.02*(t-s[3]);cx=.45
        return T.fit(a,cx,cy,z,mute)
    return wide(a,mute,z)
def wide(a,mute,z=1.):
    """small landscape source: full bleed in 16:9, large band over its own blur in 9:16"""
    if not V: return T.fit(a,.5,.5,z,mute)
    h,w=a.shape[:2];bg=cv2.resize(cv2.GaussianBlur(cv2.resize(a[:,w//4:-w//4],(135,240),interpolation=cv2.INTER_AREA),(0,0),6),(W,H),interpolation=cv2.INTER_CUBIC);bg=cv2.convertScaleAbs(bg,alpha=.62)
    bh=1000;cw=h*W/bh;cw/=z;ch=h/z;x,y=(w-cw)/2,(h-ch)/2;k=W/cw
    q=cv2.warpAffine(a,np.float32([[k,0,-x*k],[0,k,-y*k]]),(W,bh),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);q=cv2.addWeighted(q,1.45,cv2.GaussianBlur(q,(0,0),3),-.45,0)
    bg[330:330+bh]=q
    if mute: bg=cv2.addWeighted(bg,.5,cv2.cvtColor(cv2.cvtColor(bg,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.5,-6)
    return bg
MapScene.PIN=(753,867);ms=MapScene(T)
def reporter():
    a,b="અહેવાલ","ભારત સેતુ ન્યૂઝ ડેસ્ક";fa,fb=F(40 if V else 34,0),F(56 if V else 50);w=int(tl(b,fb))+75;h=165 if V else 142;p=24
    im=shadowed(w,h,p,16,140,10);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),16,fill="white");d.rounded_rectangle((p,p,p+16,p+h),8,fill=RED);d.text((p+42,p+h*.27),a,font=fa,fill=RED,anchor="lm");d.text((p+42,p+h*.66),b,font=fb,fill=DK,anchor="lm");return np.array(im)
RP=reporter();RT=B(87.0)
def rpt(fr,t):
    if t>=RT: i=ease((t-RT)/.4);T.blit(fr,RP,16-(1-i)*700,200 if V else 24,i)
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((760,580) if V else (560,425),Image.LANCZOS)
    y=360 if V else 50;e.paste(L,((W-L.width)//2,y),L);y+=L.height+(90 if V else 45);d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(56 if V else 52,0),fill=GR,anchor="mm");y+=130 if V else 105
    f=F(64 if V else 58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=170 if V else 125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(46 if V else 42,0),fill=GR,anchor="mm");y+=80 if V else 68;d.text((W/2,y),"9326358974",font=F(76 if V else 64,0),fill=RED,anchor="mm")
    d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()
def draw(fr,part,t):
    T.blit(fr,T.ov,0,0);G=t if part=="A" else AL+IN+t
    if not(part=="C" and t<B(13.45)): T.watermark(fr,G)
    T.cards(fr,LA if part=="A" else LC,t)
    if part=="C":
        for s in ST: s.draw(fr,t)
        rpt(fr,t)
def raw(cl,f,tc,t,s,mute):
    if cl=="MAP": return ms.frame(t,s[3],s[4])
    if cl in IMG: return photo(cl,t,s,mute)
    if cl=="rel": return wide(f[293:556],mute)
    if cl=="vib": q=T.fit(f,.5,.5,1.0,mute);k=cv2.resize(q,(W//8,H//8),interpolation=cv2.INTER_AREA);return cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(k,(0,0),4),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.85)
    cx,cy=s[5:7];return T.fit(f,cx if cl=="vid" and V else .5,.5 if V else cy,1.0,mute)
def src(cl): return "raw/vid.mp4" if cl[:2]=="vi" else "raw/ree.mp4"
def play(S,part,sink):
    prev=None;i=0
    for s in S:
        cl,ss,sp,t0,t1=s[:5];n=int(round(t1*FPS))-i;it=frames(src(cl),ss,n,sp) if cl not in GFX else (None for _ in range(n))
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
        cl,ss,sp,t0,t1=s[:5];tc=ss+(t-t0)*sp;f=None if cl in GFX else list(frames(src(cl),max(0,tc-.05),2))[-1];fr=raw(cl,f,tc,t,s,part=="A");draw(fr,part,t);o.append(fr)
    r=[cv2.resize(x,(W//3,H//3),interpolation=cv2.INTER_AREA) for x in o];n=8 if V else 4
    while len(r)%n: r.append(np.zeros_like(r[0]))
    cv2.imwrite(f"st{FMT}.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));sys.exit()
M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx()
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);O=AL+IN
AMB="highpass=f=110,afftdn=nr=8:nf=-38,acompressor=threshold=-22dB:ratio=3:attack=8:release=150:makeup=2,loudnorm=I=-17:TP=-1.5"
put(vs(0,10.4),0);put(load(R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4"),AL)
put(vs(V0,C1),O);put(vs(C1,89.28),O+B(C1+.01)-.01)
x=load("raw/vid.mp4",SB[0]-1,SB[1]+.3,AMB);put(fade(x[SR:int((1+SB[1]-SB[0])*SR)],.15,.4),O+B1,1.)
put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
b=bed(AL,.05);k=int(.3*SR);b[:k]*=np.linspace(0,1,k)[:,None];put(fade(b,.01,.3),0);put(fade(bed(TOT-O,.05),.4,.6),O)
put(S["stamp"],0,.9)
for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
for i,(a,_,_) in enumerate(LC): put(S["whoosh"],O+a);put(S["stamp" if i in(2,4,11) else "ding"],O+a+.28)
for s in ST:
    put(S["whoosh"],O+s.times[0])
    for x in s.times[1:]: put(S["stamp"],O+x,.8);put(S["ding"],O+x,.5)
put(S["whoosh"],O+RT,.7)
M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix{FMT}.wav"],input=M.tobytes())
out=f"BharatSetu_Dungar_Snehmilan_{'9x16' if V else '16x9'}.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix{FMT}.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","4M","-bufsize","8M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(fr.tobytes())
play(SA,"A",w)
e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4","-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE).stdout)
play(SC,"C",w)
for _ in range(int(5.3*FPS)): w(EC)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
