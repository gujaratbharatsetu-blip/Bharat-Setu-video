import sys,json
from gfx import *
FMT=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=FMT=="916";T=Theme(V,"નવાગઢ, જેતપુર" if V else "નાગબાઈ સોસાયટી, નવાગઢ, જેતપુર");W,H=T.W,T.H
AL,IN=8.3,4.3;V0=8.5
B=lambda v:v-V0
TRB=B(50.42)+.1;END=TRB+3.6;TOT=AL+IN+END+5.3
SA=[("9947",.1,.95,0,3.95),("P2",0,1,3.95,6.45),("9944",0,1,6.45,AL)]
SC=[("MAP",0,1,0,B(12.75)),("P2",0,1,B(12.75),B(17.35)),("ECG",0,1,B(17.35),B(21.45)),("9947",.4,.9,B(21.45),B(26.5)),("9944",2.2,1,B(26.5),B(32.05)),
("P1",0,1,B(32.05),B(35.65)),("9945",2.6,1,B(35.65),B(38.75)),("INFO",0,1,B(38.75),B(45.25)),("9947",4.4,.52,B(45.25),TRB),("TRIB",0,1,TRB,END)]
GFX=("MAP","P1","P2","ECG","INFO","TRIB")
C=T.card
LA=[(0,3.85,C("ત્યાં જ થંભી ગયા!",[("છાતીમાં ",0),("દુખાવો ઉપડ્યો",1)],"નવાગઢ, જેતપુર")),(4.1,6.35,C("શું થયું અતુલભાઈને?",[("ઉંમર ફક્ત ",0),("41 વર્ષ",1)])),(6.55,AL+1,C("નવાગઢની એ ઘડી",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
LC=[(.25,B(10.4),C("નવાગઢ, જેતપુર",[("જિલ્લો ",0),("રાજકોટ",1)])),(B(10.6),B(12.65),C("નાગબાઈ સોસાયટી",[("નવાગઢની ",0),("ધાર પાસે",1)])),
(B(13.0),B(17.25),C("અતુલ ગોરધનભાઈ ગોહિલ",[("ઉંમર ",0),("41 વર્ષ",1)])),(B(17.6),B(19.3),C("છાતીમાં દુખાવો",[("અચાનક ",1),("ઉપડ્યો",0)])),(B(19.45),B(21.35),C("ત્યાં જ ઢળી પડ્યા",[("રસ્તે ",0),("પસાર થતા હતા",1)])),
(B(21.7),B(23.55),C("તરત દોડી આવ્યા",[("આસપાસના ",0),("લોકો",1)])),(B(23.8),B(26.3),C("હોસ્પિટલ ખસેડ્યા",[("સારવાર માટે ",0),("તજવીજ",1)])),
(B(26.6),B(28.95),C("બચાવી શકાયા નહીં",[("અતુલભાઈ ",1),("ગોહિલ",0)])),(B(29.1),B(31.95),C("હાર્ટ એટેકથી અવસાન",[("નવાગઢ, ",0),("જેતપુર",1)])),(B(32.3),B(35.55),C("અણધારી વિદાય",[("ઉંમર માત્ર ",0),("41 વર્ષ",1)])),
(B(35.9),B(38.65),C("વિસ્તારમાં શોક",[("પરિવારજનો ",0),("શોકમાં ડૂબ્યા",1)])),
(B(45.5),B(49.3),C("મદદ કેટલી વારમાં?",[("તમારા ",0),("વિસ્તારમાં",1)])),(B(49.4),TRB-.05,C("કોમેન્ટમાં લખજો",[("ગામ અને વિસ્તારના ",0),("નામ સાથે",1)]))]
def lab(t):
    f=F(36 if V else 30,0);w=int(tl(t,f))+36;im=Image.new("RGBA",(w,62 if V else 52));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,im.height-1),10,fill=(20,20,26,180));d.text((w/2,im.height/2+2),t,font=f,fill="white",anchor="mm");return np.array(im)
LB=[(B(17.35),B(21.45),lab("ગ્રાફિક્સ"))]
def sharp(p):
    a=cv2.imread(p);a=cv2.fastNlMeansDenoisingColored(a,None,4,6,5,15);return a
PH={};_SH={}
def photo(key):
    if key in PH: return PH[key]
    a=sharp("p1.jpg" if key=="P1" else "p2.jpg")
    if V: x,y,w,h=(290,0,770,1368) if key!="P1" else (120,120,790,1404)
    else: x,y,w,h=(0,25,1055,800) if key!="P1" else (20,130,1055,800)
    c=a[y:y+h,x:x+w];s=(H*1.06 if V else 800*1.06)/h;big=cv2.resize(c,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC);big=cv2.addWeighted(big,1.5,cv2.GaussianBlur(big,(0,0),2.2),-.5,0)
    m=cv2.resize(c[:int(w*H/W)],(192,108) if not V else (108,192),interpolation=cv2.INTER_AREA);m=cv2.resize(cv2.GaussianBlur(m,(0,0),7),(W,H),interpolation=cv2.INTER_CUBIC);m=cv2.addWeighted(m,.55,np.full_like(m,238),.45,0)
    PH[key]=(m,big);return PH[key]
def framed(key,u,dur):
    bg,big=photo(key);z=.94+.06*min(1,u/max(dur,.1));k=z
    if V:
        ww,hh=W,H;s=k;M=np.float32([[s*1.02,0,W/2-big.shape[1]*s*1.02/2],[0,s*1.02,(H-big.shape[0]*s*1.02)/2]]);return cv2.warpAffine(big,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    fr=bg.copy();h0=770;w0=int(big.shape[1]/big.shape[0]*h0);x,y=(W-w0)//2,24;s=h0/big.shape[0]*(1+.07*min(1,u/max(dur,.1)))
    M=np.float32([[s,0,(w0-big.shape[1]*s)/2],[0,s,(h0-big.shape[0]*s)*.35]]);c=cv2.warpAffine(big,M,(w0,h0),flags=cv2.INTER_LINEAR)
    sm=_SH.get(1)
    if sm is None: q=np.zeros((H//4,W//4),np.float32);cv2.rectangle(q,(x//4-4,y//4),((x+w0)//4+4,(y+h0)//4+7),.42,-1);sm=_SH[1]=cv2.resize(cv2.GaussianBlur(q,(0,0),7),(W,H))[...,None]
    fr=(fr*(1-sm)).astype(np.uint8)
    cv2.rectangle(fr,(x-12,y-12),(x+w0+12,y+h0+12),(255,255,255),-1);fr[y:y+h0,x:x+w0]=c;return fr
# marigold garland, drawn
def flower(R0,c):
    k=3;S=R0*2*k;im=Image.new("RGBA",(S,S));d=ImageDraw.Draw(im);rn=np.random.default_rng(R0+c[1])
    for j,rr in enumerate(np.linspace(.96,.12,7)):
        n=max(5,int(17*rr))
        for q in range(n):
            a=2*np.pi*q/n+j*.4;px=S/2+np.cos(a)*S/2*rr*.78;py=S/2+np.sin(a)*S/2*rr*.78;e=S*.115;g=int(-46+j*13+rn.integers(-8,8));d.ellipse((px-e,py-e,px+e,py+e),fill=tuple(int(np.clip(v+g,0,255)) for v in c)+(255,))
    return im.resize((R0*2,R0*2),Image.LANCZOS)
def tribute():
    e=Image.new("RGB",(W,H),(250,249,247));d=ImageDraw.Draw(e)
    a=cv2.cvtColor(sharp("p2.jpg")[20:900,420:1060],cv2.COLOR_BGR2RGB);w0,h0=(640,880) if V else (500,687);a=Image.fromarray(a).resize((w0,h0),Image.LANCZOS).filter(ImageFilter.UnsharpMask(3,70,2));x,y=((W-w0)//2,420) if V else (330,130)
    s=shadowed(w0+36,h0+36,40,14,130,18);e.paste(s,(x-58,y-58),s);d.rectangle((x-18,y-18,x+w0+18,y+h0+18),fill="white",outline=(150,112,52),width=6);e.paste(a,(x,y))
    r=24 if not V else 30;fa=[flower(r,(255,150,20)),flower(r,(255,205,40))];L=[]
    for q in np.linspace(0,1,64): # hanging garland over the frame
        u=2*q-1;L.append((x+w0/2+u*(w0/2+20)*(1-.12*(1-abs(u))),y-30+(h0*.93)*(1-abs(u)**3.2)))
    out=[L[0]];D=r*1.35
    P=np.array([(x+w0/2+(2*q-1)*(w0/2+22),y-34+h0*.90*(1-abs(2*q-1)**5)) for q in np.linspace(0,1,1500)]);cum=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
    for i,c in enumerate(np.arange(0,cum[-1],D)): j=np.searchsorted(cum,c);px,py=P[min(j,1499)];f=fa[i//3%2];e.paste(f,(int(px-r),int(py-r)),f)
    cx=W/2 if V else 1330;Y=1430 if V else 380
    d.text((cx,Y),"ભાવપૂર્ણ શ્રદ્ધાંજલિ",font=F(96 if V else 94),fill=RED,anchor="mm");d.text((cx,Y+(125 if V else 135)),"અતુલ ગોરધનભાઈ ગોહિલ",font=F(72 if V else 66),fill=DK,anchor="mm");d.text((cx,Y+(215 if V else 230)),"ઉંમર 41 વર્ષ, નવાગઢ, જેતપુર",font=F(52 if V else 48,0),fill=GR,anchor="mm");return np.array(e)[...,::-1].copy()
TR=tribute()
def heart(S):
    k=2;im=Image.new("RGBA",(S*k,S*k));d=ImageDraw.Draw(im);u=np.linspace(0,2*np.pi,300);X=16*np.sin(u)**3;Y=-(13*np.cos(u)-5*np.cos(2*u)-2*np.cos(3*u)-np.cos(4*u));d.polygon([(S*k*(.5+a/36),S*k*(.47+b/36)) for a,b in zip(X,Y)],fill=RED+(255,));d.ellipse((S*k*.2,S*k*.2,S*k*.36,S*k*.31),fill=(236,96,104,255));return im.resize((S,S),Image.LANCZOS)
HT=heart(520 if V else 400)
def ecgv(x):
    x=x%1;g=lambda c,w,a:a*np.exp(-((x-c)/w)**2);return g(.2,.03,.12)+g(.33,.008,-.15)+g(.36,.011,1)+g(.39,.01,-.3)+g(.58,.045,.22)
def ecg(t,s):
    u=t-s[3];fr=np.full((H,W,3),(249,248,250),np.uint8);g=60
    for x in range(0,W,g): cv2.line(fr,(x,0),(x,H),(226,222,242),1)
    for y in range(0,H,g): cv2.line(fr,(0,y),(W,y),(226,222,242),1)
    y0=1050 if V else 610;per=1/.55;xs=np.arange(0,W,3);h=min(W,W*u/2.2);phase=xs/ (W/ (3 if V else 5))
    jit=np.where(phase>2,.5*np.sin(phase*7),0) if not V else 0;amp=(230 if V else 190)*np.where(phase>(2 if V else 3),.55+.25*np.sin(np.floor(phase)*2.3),1)
    y=y0-ecgv(phase+np.where(phase>(2 if V else 3),.12*np.sin(phase*3.1),0))*amp;p=np.stack([xs,y],1)[xs<=h].astype(np.int32)
    if len(p)>1: cv2.polylines(fr,[p],False,(205,200,240),16,cv2.LINE_AA);cv2.polylines(fr,[p],False,(28,14,178),7,cv2.LINE_AA);cv2.circle(fr,tuple(int(q) for q in p[-1]),13,(28,14,178),-1,cv2.LINE_AA)
    b=(u*1.5)%1;z=1+.10*np.exp(-((b-.1)/.06)**2)+.06*np.exp(-((b-.32)/.06)**2);q=HT.resize((int(HT.width*z*.85),)*2,Image.BILINEAR);T.blit(fr,np.array(q),W//2-q.width//2,(560 if V else 235)-q.height//2);return fr
def info(t,s):
    v=t+V0;fr=np.full((H,W,3),(250,249,248),np.uint8);w,h=1500,690;x0=(W-w)//2-90;y0=150
    im,d,p=base(w,h);d.rounded_rectangle((p,p,p+w,p+110),22,fill=RED);d.rectangle((p,p+90,p+w,p+112),fill="white" if 0 else RED);d.text((p+w/2,p+59),"છાતીમાં દુખાવો થાય તો...",font=F(64),fill="white",anchor="mm")
    m=p+w/2;d.line((m,p+150,m,p+h-40),fill=(214,215,220),width=4)
    if v>=40.35:
        cx=p+w/4;d.ellipse((cx-85,p+170,cx+85,p+340),fill=(238,239,243));d.line([(cx-38,p+217),(cx+38,p+293)],fill=RED,width=20);d.line([(cx+38,p+217),(cx-38,p+293)],fill=RED,width=20);d.text((cx,p+430),"ગેસ સમજીને",font=F(66),fill=GR,anchor="mm");d.text((cx,p+530),"બેસી ન રહો",font=F(76),fill=RED,anchor="mm")
    if v>=42.8:
        cx=p+3*w/4;a=emoji("🚑",170);im.alpha_composite(a,(int(cx-a.width/2),p+165));d.text((cx,p+430),"તરત ફોન કરો",font=F(66),fill=GR,anchor="mm")
    if v>=43.4: cx=p+3*w/4;d.rounded_rectangle((cx-210,p+475,cx+210,p+640),30,fill=RED);d.text((cx,p+562),"108",font=F(150),fill="white",anchor="mm")
    k=(v>=40.35)+(v>=42.8)+(v>=43.4);IC.setdefault(k,np.array(im));i=ease((t-s[3])/.35);T.blit(fr,IC[k],x0-p+(1-i)*600,y0-p,i);return fr
IC={}
MapScene.PIN=(550,711);ms=MapScene(T)
def reporter():
    a,b="રિપોર્ટર","ચિરાગ સોલંકી, જેતપુર";fa,fb=F(40 if V else 34,0),F(62 if V else 54);w=int(tl(b,fb))+75;h=165 if V else 142;p=24
    im=shadowed(w,h,p,16,140,10);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),16,fill="white");d.rounded_rectangle((p,p,p+16,p+h),8,fill=RED);d.text((p+42,p+h*.27),a,font=fa,fill=RED,anchor="lm");d.text((p+42,p+h*.66),b,font=fb,fill=DK,anchor="lm");return np.array(im)
RP=reporter();RT=B(45.8)
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((760,580) if V else (560,425),Image.LANCZOS)
    y=360 if V else 50;e.paste(L,((W-L.width)//2,y),L);y+=L.height+(90 if V else 45);d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(56 if V else 52,0),fill=GR,anchor="mm");y+=130 if V else 105
    f=F(64 if V else 58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=170 if V else 125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(46 if V else 42,0),fill=GR,anchor="mm");y+=80 if V else 68;d.text((W/2,y),"9326358974",font=F(76 if V else 64,0),fill=RED,anchor="mm")
    d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()
def draw(fr,part,t):
    T.blit(fr,T.ov,0,0);G=t if part=="A" else AL+IN+t
    if not(part=="C" and any(x[0] in("MAP","ECG","INFO","TRIB") and x[3]<=t<x[4] for x in SC)): T.watermark(fr,G)
    T.cards(fr,LA if part=="A" else LC,t)
    if part=="C":
        if RT<=t<TRB: i=ease((t-RT)/.4);T.blit(fr,RP,16-(1-i)*560,200 if V else 24,i)
        for a,b,im in LB:
            if a<=t<b: T.blit(fr,im,24,200 if V else 28,min(1,(t-a)/.3))
def raw(cl,f,tc,t,s,mute):
    if cl=="MAP": return ms.frame(t,s[3],s[4])
    if cl in("P1","P2"):
        q=framed(cl,t-s[3],s[4]-s[3]);return cv2.addWeighted(q,.55,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.45,0) if mute else q
    if cl=="ECG": return ecg(t,s)
    if cl=="INFO": return info(t,s)
    if cl=="TRIB": return TR.copy()
    return T.fit(f,.36 if V and cl=="9947" else .45,.5,1.0,mute)
def play(S,part,sink):
    prev=None;i=0
    for s in S:
        cl,ss,sp,t0,t1=s;n=int(round(t1*FPS))-i;it=frames(f"raw/{cl}.mp4",ss,n,sp) if cl not in GFX else (None for _ in range(n))
        for j,f in enumerate(it):
            t=i/FPS;fr=raw(cl,f,0,t,s,part=="A")
            if prev is not None and j<8: fr=cv2.addWeighted(fr,(j+1)/9,prev,1-(j+1)/9,0)
            if j>=n-1: last=fr.copy()
            draw(fr,part,t);sink(fr);i+=1
        prev=last
if __name__!="__main__": pass
elif STILL:
    o=[]
    for x in STILL:
        part,t=("A",x) if x<AL else ("C",x-AL-IN)
        if t>=END and part=="C": o.append(EC);continue
        s=[s for s in(SA if part=="A" else SC) if s[3]<=t<s[4]][0];cl,ss,sp,t0,t1=s;f=None if cl in GFX else list(frames(f"raw/{cl}.mp4",max(0,ss+(t-t0)*sp-.05),2))[-1];fr=raw(cl,f,0,t,s,part=="A");draw(fr,part,t);o.append(fr)
    r=[cv2.resize(x,(480,270),interpolation=cv2.INTER_AREA) for x in o]
    while len(r)%4: r.append(np.zeros_like(r[0]))
    cv2.imwrite(f"st{FMT}.jpg",np.vstack([np.hstack(r[i:i+4]) for i in range(0,len(r),4)]))
else:
    M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx()
    def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
    def fade(x,a=.01,b=.04):
        x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
    vo=load("voice.wav");O=AL+IN;mu=load("sad.wav")
    put(fade(vo[:int(8.0*SR)]),.15);put(fade(vo[int(V0*SR):]),O)
    put(load(R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"),AL)
    g=.30;put(fade(mu[int(1*SR):int((1+AL)*SR)],.2,.4),0,g);put(fade(mu[int(9*SR):int((9+TOT-O)*SR)],.6,1.2),O,g)
    put(fade(load("raw/9947.mp4",0,3.8,"highpass=f=120,loudnorm=I=-26:TP=-4"),.15,.4),0,.10)
    put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9)
    for a,_,_ in LA[1:]: put(S["whoosh"],a,.45);put(S["ding"],a+.28,.35)
    for a,_,_ in LC: put(S["whoosh"],O+a,.45);put(S["ding"],O+a+.28,.35)
    for q in np.arange(B(17.45),B(21.3),1/1.5): put(S["stamp"],O+q,.45);put(S["stamp"],O+q+.16,.28)
    for v in(38.75,40.35,42.8): put(S["whoosh"],O+B(v),.45)
    put(S["stamp"],O+B(43.4),.6);put(S["ding"],O+B(43.4),.5)
    M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix.wav"],input=M.tobytes())
    out="1_YouTube_Long_Jetpur_Atul_Gohil_16x9.mp4"
    e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-i","mix.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","5M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
    w=lambda fr:e.stdin.write(fr.tobytes());play(SA,"A",w)
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE).stdout)
    play(SC,"C",w)
    for _ in range(int(5.3*FPS)): w(EC)
    e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
