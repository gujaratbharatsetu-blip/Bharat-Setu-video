import sys,json
from drift import *
FMT=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=FMT=="916";T=Theme(V,"શિયાળબેટ, જાફરાબાદ" if V else "શિયાળબેટ, તાલુકો જાફરાબાદ, જિલ્લો અમરેલી");W,H=T.W,T.H
AL,IN=9.7,4.3;V0=9.95;C1=33.42;C2=54.28;SB=(39.85,52.5);OB=(54.82,61.35);G1=SB[1]-SB[0]+.2;G2=OB[1]-OB[0]+.25
def B(v): return v-V0+(G1 if v>C1+.001 else 0)+(G2 if v>C2+.001 else 0)
END=B(85.95);TOT=AL+IN+END+5.3;B1=B(C1)+.05;B2=B(C2)+.08
IMG={k:cv2.imread(k+".png") for k in("BED","BE2","PIP","TAP","PAN")};GFX=("MAP","DRF")+tuple(IMG)
def view(clip,tc): return ({"sar":.525,"adh":.47,"sea":.42}[clip[:3]] if V else .5),(.5 if V or clip!="sar" else .5),1.0
SA=[("sea",0,1,0,2.84),("sar",20.6,1,2.84,4.8),("PIP",0,1,4.8,7.1),("TAP",0,1,7.1,AL)]
SC=[("MAP",0,1,0,B(13.7)),("sea",0,1,B(13.7),B(20.2)),("TAP",0,1,B(20.2),B(22.15)),("BED",0,1,B(22.15),B(27.3)),("BE2",0,1,B(27.3),B(29.0)),("PAN",0,1,B(29.0),B(30.75)),("sar",26,1,B(30.75),B(C1)+.05),
("sar",SB[0],1,B(C1)+.05,B(33.5)),("PIP",0,1,B(33.5),B(42.5)),("sea",5.8,1,B(42.5),B(47.9)),("PIP",0,1,B(47.9),B(51.3)),("adh",44.2,1,B(51.3),B(C2)+.05),("adh",OB[0]-.03,1,B(C2)+.05,B(54.36)),
("DRF",0,1,B(54.36),B(60.2)),("sea",5,1,B(60.2),B(64.6)),("adh",80.5,1,B(64.6),B(69.95)),("BED",0,1,B(69.95),B(72.75)),("PAN",0,1,B(72.75),B(77.4)),("PIP",0,1,B(77.4),B(79.25)),("sea",.5,1,B(79.25),B(84.6)),("sar",10,1,B(84.6),END)]
C=T.card
LA=[(0,2.8,C("ટીપું પાણી નહીં!",[("ચારે બાજુ ",0),("દરિયો જ દરિયો",1)])),(2.95,4.7,C("15 હજાર તરસ્યા!",[("ટાપુ ",0),("શિયાળબેટ",1)])),(4.9,7.0,C("લાઇન ફરવા ગઈ!",[("પાણીની ",0),("પાઇપલાઇન",1)])),(7.15,AL+1,C("ક્યાં પહોંચી?",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
LC=[(.3,B(13.6),C("શિયાળબેટ",[("તાલુકો જાફરાબાદ, ",1),("જિલ્લો અમરેલી",0)])),(B(13.85),B(16.0),C("15 હજાર વસ્તી",[("ગામની વસ્તી ",0),("અંદાજે",1)])),(B(16.15),B(20.1),C("દોઢ વર્ષથી વલખાં!",[("ચારે તરફ દરિયો, ",0),("પીવાનું પાણી નહીં",1)])),
(B(20.4),B(22.0),C("શુદ્ધ પાણી?",[("એ તો ",0),("દૂરની વાત!",1)])),(B(22.3),B(24.7),C("ખારું પાણી!",[("લોકો ",0),("બોરના પાણી પર",1)])),(B(24.95),B(27.2),C("ક્યારેક એ પણ નહીં!",[("બોરમાં પણ ",0),("પાણી મળતું નથી",1)])),(B(27.45),B(30.65),C("બધાં હેરાન!",[("મહિલાઓ, બાળકો, ",0),("વૃદ્ધો",1)])),
(B1+.25,B1+G1-.35,C("પાણી તો આપો!",[("બાઈટ: ",1),("મંજુબેન, સરપંચ, શિયાળબેટ",0)])),(B(33.65),B(35.3),C("લાઇનની કહાની!",[("નર્મદાની ",0),("પાઇપલાઇન",1)])),(B(51.45),B(54.05),C("ગઈ ક્યાં?",[("અધિકારી પાસેથી ",0),("જ સાંભળો",1)])),
(B2+.25,B2+G2-.35,C("લાઇન તણાઈ ગઈ!",[("બાઈટ: ",1),("અધિકારી",0)])),(B(54.5),B(55.6),C("છેક મહુવા!",[("અધિકારીના ",0),("કહેવા મુજબ",1)])),(B(55.75),B(60.1),C("પાણી ન પહોંચ્યું!",[("પણ પાઇપલાઇન ",0),("મહુવા પહોંચી ગઈ",1)])),
(B(60.5),B(64.5),C("નવો ઉપાય!",[("ખારા પાણીને ",0),("મીઠું કરવાનો પ્લાન્ટ",1)])),(B(64.8),B(66.95),C("હજી કાગળ પર!",[("પ્લાન્ટની ",0),("ફક્ત દરખાસ્ત",1)])),(B(67.1),B(69.85),C("ફરી વિચારણા!",[("વીજળી ",0),("ક્યાંથી લેવી?",1)])),(B(70.1),B(72.65),C("તંત્ર વિચારે...",[("અને ગામ ",0),("તરસે!",1)])),
(B(72.95),B(77.3),C("તાત્કાલિક પાણી આપો!",[("માંગ: ",1),("ટેન્કર અથવા પાઇપલાઇન",0)])),(B(77.55),B(79.15),C("કાયમી ઉકેલ લાવો!",[("ગ્રામજનોની ",0),("માંગ",1)])),(B(84.75),END+1,C("કોમેન્ટમાં લખજો",[("પહેલું ",0),("શું પહોંચશે?",1)]))]
def tline(T):
    R_=[("2019","પાણી પહોંચ્યું, લોકાર્પણ થયું",1),("તૌકતે","વાવાઝોડામાં લાઇન તૂટી",0),("રિપેર","પાણી ફરી ચાલુ થયું",1),("2025","પૂર આવ્યું, લાઇન ફરી ગઈ!",0)]
    w=980 if V else 1240;rh=112 if V else 80;out=[]
    for k in range(5):
        im,d,p=base(w,rh*4+24)
        for i,(a,b,ok) in enumerate(R_):
            y=p+12+rh*i+rh/2;on=i<k;c=((22,120,62) if ok else RED) if on else (205,206,211);bw=210 if V else 200
            d.rounded_rectangle((p+18,y-rh*.4,p+18+bw,y+rh*.4),14,fill=c);d.text((p+18+bw/2,y+3),a,font=F(56 if V else 44),fill="white",anchor="mm")
            if on:
                f=F(54 if V else 46,0)
                while tl(b,f)>w-bw-140: f=F(f.size-2,0)
                d.text((p+bw+46,y+4),b,font=f,fill=DK,anchor="lm");e=emoji("✅" if ok else "❌",60 if V else 46);im.alpha_composite(e,(p+w-e.width-24,int(y-e.height/2)))
            if i: d.line((p+20,p+12+rh*i,p+w-20,p+12+rh*i),fill=(228,229,233),width=2)
        out.append(im)
    return out
def vs2(T):
    w,h=(980,430) if V else (1240,290);out=[]
    for k in range(3):
        im,d,p=base(w,h);d.text((p+w/2,p+(52 if V else 38)),"શિયાળબેટમાં પહેલું શું પહોંચશે?",font=F(54 if V else 46),fill=DK,anchor="mm")
        for i,(e,a) in enumerate((("🚰","પાણી"),("📢","ચૂંટણીનો પ્રચાર"))):
            x=p+w*(1+2*i)/4;g=emoji(e if i<k else "❓",150 if V else 100);im.alpha_composite(g,(int(x-g.width/2),p+(120 if V else 78)))
            if i<k: d.text((x,p+h-(66 if V else 46)),a,font=F(62 if V else 50),fill=RED,anchor="mm")
        d.line((p+w/2,p+(110 if V else 80),p+w/2,p+h-30),fill=(214,215,220),width=4);out.append(im)
    return out
ST=[States(T,tline(T),[B(35.45),B(37.2),B(42.75),B(45.72),B(48.1)],B(51.2)),States(T,vs2(T),[B(79.5),B(82.8),B(83.45)],B(84.6))]
def lab(t):
    f=F(36 if V else 30,0);w=int(tl(t,f))+36;im=Image.new("RGBA",(w,62 if V else 52));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,im.height-1),10,fill=(20,20,26,180));d.text((w/2,im.height/2+2),t,font=f,fill="white",anchor="mm");return np.array(im)
PL_,GL_=lab("પ્રતીકાત્મક ફોટો"),lab("સમજૂતી માટેનું ગ્રાફિક")
LB=lambda S:[(s[3],s[4],PL_ if s[0] in IMG else GL_) for s in S if s[0] in IMG or s[0]=="DRF"]
CR={"BED":(.56,(.27,.40)),"BE2":(.5,(.12,.24)) ,"PIP":(.5,(.62,.56)),"TAP":(.6,(.42,.42)),"PAN":(.5,(.55,.55))}
if V: CR={"BED":(.54,(.5,.5)),"BE2":(.45,(.45,.45)),"PIP":(.5,(.5,.5)),"TAP":(.52,(.5,.5)),"PAN":(.65,(.5,.5))}
def photo(k,t,s,mute):
    a=IMG[k];h,w=a.shape[:2];u=(t-s[3])/max(1,s[4]-s[3]);z=1.02+.03*(t-s[3])*(1 if s[4]-s[3]<6 else .5);cw=min(w,h*W/H)/z;ch=cw*H/W;cx,(y0,y1)=CR[k];x=np.clip(cx*w-cw/2,0,w-cw);y=np.clip((y0+(y1-y0)*u)*h-ch/2,0,h-ch)
    q=cv2.warpAffine(a,np.float32([[W/cw,0,-x*W/cw],[0,H/ch,-y*H/ch]]),(W,H),flags=cv2.INTER_LINEAR)
    if mute: q=cv2.addWeighted(q,.6,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.4,-4)
    return q
MapScene.PIN=(741,906);ms=MapScene(T);DR=Drift(T);LBA,LBC=LB(SA),LB(SC)
def reporter():
    a,b="અહેવાલ","સહ પત્રકાર";fa,fb=F(40 if V else 34,0),F(62 if V else 54);w=int(tl(b,fb))+75;h=165 if V else 142;p=24
    im=shadowed(w,h,p,16,140,10);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),16,fill="white");d.rounded_rectangle((p,p,p+16,p+h),8,fill=RED);d.text((p+42,p+h*.27),a,font=fa,fill=RED,anchor="lm");d.text((p+42,p+h*.66),b,font=fb,fill=DK,anchor="lm");return np.array(im)
RP=reporter();RT=B(82.9)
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
    if not(part=="C" and any(x[0] in("MAP","DRF") and x[3]<=t<x[4] for x in SC)): T.watermark(fr,G)
    T.cards(fr,LA if part=="A" else LC,t)
    if part=="C":
        for s in ST: s.draw(fr,t)
        rpt(fr,t)
    for a,b,im in (LBA if part=="A" else LBC):
        if a<=t<b: T.blit(fr,im,24,212 if V else 28,min(1,(t-a)/.3))
def raw(cl,f,tc,t,s,mute):
    if cl=="MAP": return ms.frame(t,s[3],s[4])
    if cl=="DRF": return DR.frame(t,s[3],s[4])
    if cl in IMG: return photo(cl,t,s,mute)
    return T.fit(f,*view(cl,tc),mute)
def play(S,part,sink):
    prev=None;N=int(round(S[-1][4]*FPS));i=0
    for s in S:
        cl,ss,sp,t0,t1=s;n=int(round(t1*FPS))-i;it=frames(f"raw/{cl[:3]}.mp4",ss,n,sp) if cl not in GFX else (None for _ in range(n))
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
        cl,ss,sp,t0,t1=s;tc=ss+(t-t0)*sp;f=None if cl in GFX else list(frames(f"raw/{cl[:3]}.mp4",max(0,tc-.05),2))[-1];fr=raw(cl,f,tc,t,s,part=="A");draw(fr,part,t);o.append(fr)
    r=[cv2.resize(x,(W//3,H//3),interpolation=cv2.INTER_AREA) for x in o];n=6 if V else 3
    while len(r)%n: r.append(np.zeros_like(r[0]))
    cv2.imwrite(f"st{FMT}.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));sys.exit()
# ---- sound
M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx()
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);O=AL+IN
BAF="highpass=f=110,afftdn=nr=8:nf=-38,equalizer=f=3000:t=q:w=1.0:g=2,acompressor=threshold=-22dB:ratio=3:attack=8:release=150:makeup=2,loudnorm=I=-16:TP=-1.5"
put(vs(0,9.55),0);put(load(R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4"),AL)
put(vs(V0,C1),O);put(vs(C1,C2),O+B(C1+.01)-.01);put(vs(C2,85.72),O+B(C2+.01)-.01)
def bite(f,q,t): x=load(f"raw/{f}.mp4",q[0]-1,q[1]+.2,BAF);put(fade(x[SR:int((1+q[1]-q[0])*SR)],.03,.06),O+t,1.0)
bite("sar",SB,B1);bite("adh",OB,B2)
rg=np.random.default_rng(3)
def waves(n):
    k=int(n*SR);z=np.convolve(rg.standard_normal(k),np.ones(24)/24,"same");t=np.arange(k)/SR;z*=.55+.45*np.sin(2*np.pi*t/4.2);return st2(z*.05/abs(z).max())
put(fade(waves(2.9),.2,.4),0);put(fade(waves(6.6),.3,.5),O+B(13.7));put(fade(waves(5.9),.3,.6),O+B(54.36),1.2)
put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
b=bed(AL,.05);k=int(.3*SR);b[:k]*=np.linspace(0,1,k)[:,None];put(fade(b,.01,.3),0);put(fade(bed(TOT-O,.05),.4,.6),O)
put(S["stamp"],0,.9)
for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
for i,(a,_,_) in enumerate(LC): put(S["whoosh"],O+a);put(S["stamp" if i in(2,5,11,12,14,16) else "ding"],O+a+.28)
for j,s in enumerate(ST):
    put(S["whoosh"],O+s.times[0])
    for x in s.times[1:]: put(S["stamp"],O+x,1.);put(S["ding"],O+x,.5)
put(S["whoosh"],O+RT,.7)
M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix{FMT}.wav"],input=M.tobytes())
out=f"BharatSetu_Shiyalbet_Pani_{'9x16' if V else '16x9'}.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix{FMT}.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","5M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(fr.tobytes())
play(SA,"A",w)
w2=subprocess.run(["ffmpeg","-v","error","-i",R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4","-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE).stdout;e.stdin.write(w2)
play(SC,"C",w)
for _ in range(int(5.3*FPS)): w(EC)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
