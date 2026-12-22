import sys,json
from gfx import *
FMT=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=FMT=="916";T=Theme(V,"જાફરાબાદ, જિ. અમરેલી");W,H=T.W,T.H
q=json.load(open("cues.json"));AL,IN=q["AL"],4.3;c=q["C"];END=c["END"];TOT=AL+IN+END+5.3
# framing per clip: (clip time, cx, cy, zoom)
PV={"826":[(0,.495,.5,1.0),(2.1,.495,.47,1.3)],"833":[(.3,.255,.5,1.3),(.88,.28,.5,1.32),(1.46,.27,.49,1.34),(2.05,.262,.49,1.36),(2.64,.225,.48,1.38)],
"842":[(.3,.225,.5,1.34),(.88,.23,.5,1.36),(1.46,.2,.5,1.38),(2.05,.162,.5,1.4)],"829":[(0,.16,.5,1.32),(2.9,.165,.48,1.42)],
"832":[(0,.28,.7,1.25),(2.95,.44,.7,1.3)],"838":[(0,.46,.7,1.3),(2.9,.34,.7,1.3)],"839":[(0,.42,.7,1.3),(2.1,.40,.7,1.36)],
"827":[(0,.66,.7,1.3),(2.4,.70,.7,1.38)],"830":[(0,.66,.7,1.36),(2.9,.60,.7,1.3)],"825":[(0,.20,.9,1.12),(3.4,.40,.9,1.14),(6.8,.50,.9,1.18)],
"828":[(0,.40,.5,1),(1,.41,.5,1),(2,.45,.5,1),(3,.45,.5,1),(4,.42,.5,1),(5,.50,.5,1),(6,.42,.5,1),(7,.42,.5,1),(8,.52,.5,1),(9,.58,.5,1)],
"835":[(0,.66,.95,1.32),(.92,.68,.95,1.32),(2.76,.75,.95,1.32),(4.6,.60,.95,1.32),(6.44,.47,.95,1.32),(8.28,.42,.95,1.32)],
"837":[(0,.50,.8,1.08),(1.2,.55,.8,1.08),(3.6,.40,.8,1.08),(6,.36,.8,1.08),(8.4,.50,.8,1.08),(10.8,.62,.8,1.08)],"bite":[(43,.415,.5,1),(55.8,.415,.5,1.05)]}
PH={"826":[(0,.5,.42,1.0),(2.1,.5,.42,1.14)],"833":[(0,.42,.5,1.05),(2.9,.40,.49,1.14)],"842":[(0,.42,.5,1.05),(2.9,.40,.49,1.14)],"829":[(0,.45,.5,1.02),(2.9,.42,.49,1.1)],
"827":[(0,.5,.62,1.02),(2.4,.52,.62,1.1)],"830":[(0,.5,.62,1.1),(2.9,.5,.62,1.02)],"832":[(0,.48,.62,1.02),(2.9,.5,.62,1.1)],"838":[(0,.5,.62,1.1),(2.9,.48,.62,1.02)],"839":[(0,.48,.62,1.02),(2.1,.48,.62,1.08)],
"825":[(0,.48,.5,1.0),(6.8,.46,.55,1.08)],"828":[(0,.5,.5,1.0),(9.9,.5,.5,1.04)],"835":[(0,.5,.5,1.0),(9.2,.5,.55,1.05)],"837":[(0,.5,.5,1.0),(11.9,.5,.55,1.05)],"bite":[(43,.44,.5,1.0),(55.8,.44,.48,1.06)]}
def view(clip,tc):
    k=(PV if V else PH)[clip];ts=[a[0] for a in k];return [float(np.mean([np.interp(tc+d,ts,[a[i] for a in k]) for d in(-.3,-.15,0,.15,.3)])) for i in(1,2,3)]
# (clip, start in clip, speed, t0, t1)
def seq(L,t0,t1):
    """lay clips one after another between t0 and t1, sharing the time in proportion to the given weights"""
    s=sum(w for *_,w in L);o=[];t=t0
    for cl,ss,mx,w in L:
        d=(t1-t0)*w/s;sp=min(1.,(mx-ss)/d);o.append((cl,ss,sp,t,t+d));t+=d
    return o
SA=seq([("826",0,2.05,2.0),("833",.1,2.85,2.3),("827",0,2.4,1.9),("830",0,2.9,1.9)],0,AL)
SC=[("MAP",0,1,0,c["map_end"])]+seq([("832",0,2.9,1)],c["map_end"],c["pres"])+seq([("842",0,1.75,1.7),("829",.9,2.95,2.0),("826",.3,2.05,1.5)],c["pres"],c["n0"])+seq([("828S",0,9.85,1)],c["n0"],c["w0"])+seq([("837",0,11.9,1)],c["w0"],c["B1"])+[("bite",BITE[0],1,c["B1"],c["B2"])]
SC+=seq([("835",0,9.15,1)],c["B2"],c["s2"])+seq([("825",0,6.8,1)],c["s2"],c["q0"])+seq([("838",0,2.9,1.2),("839",0,2.05,1)],c["q0"],c["r0"])+seq([("826",0,2.05,1)],c["r0"],END)
C=T.card
LA=[(0,q["A_switch"],C("મોટું હોમવર્ક!",[("જાફરાબાદ ",1),("ભાજપના કાર્યકરોને",0)])),(q["A_switch"]+.05,AL+1,C("શું કરવાનું છે?",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
B1=c["B1"]
LC=[(.95,c["map_end"]-.02,C("જાફરાબાદ",[("અમરેલી ",1),("જિલ્લો, ગુજરાત",0)])),(c["map_end"]+.15,c["pres"]-.1,C("કારોબારી બેઠક",[("જાફરાબાદ શહેર ભાજપ, ",0),("ટાઉનહોલ",1)])),
(c["pres"]+.5,c["n0"]-.1,C("ભરતભાઈ મેર",[("ઉપપ્રમુખ, ",1),("પ્રદેશ બક્ષીપંચ મોરચો",0)],"અધ્યક્ષસ્થાને")),
(B1+.3,B1+6.2,C("ભરતભાઈ મેર",[("ઉપપ્રમુખ, ",1),("પ્રદેશ બક્ષીપંચ મોરચો",0)],"બાઈટ")),(B1+6.6,c["B2"]-.1,C("છેવાડાના માનવી સુધી",[("યોજનાઓ પહોંચાડવાની ",0),("ભરતભાઈની વાત",1)],"બાઈટ")),
(c["s0"]+.1,c["s1"]-.1,C("વાત તો સરસ છે!",[("છેવાડાના માનવી સુધી ",0),("યોજના",1)])),(c["s1"]+.1,c["s2"]-.1,C("સંકલ્પ લેવાયો!",[("સંગઠન ",1),("મજબૂત કરવાનો",0)])),(c["s2"]+.1,c["s3"]-.1,C("ખરી પરીક્ષા હવે!",[("લોકો વચ્ચે જઈને ",1),("સાબિત કરવાનું",0)])),
(c["q0"]+.1,c["q2"]-.05,C("યોજના પહોંચી?",[("કે ફક્ત ",0),("તેની વાત?",1)])),(c["q2"]+.05,END+1,C("કોમેન્ટમાં લખજો",[("યોજના પહોંચી છે, ",0),("કે ફક્ત વાત?",1)]))]
ST=[States(T,names(T,"બેઠકમાં હાજર",[("સાગરભાઈ સરવૈયા","બક્ષીપંચ મોરચો"),("પ્રફુલભાઈ બારૈયા","નગરપાલિકા પ્રમુખના પ્રતિનિધિ"),("કનૈયાલાલ સોલંકી","ચેરમેન, નગરપાલિકા"),("ભગુભાઈ સોલંકી","પૂર્વ પ્રમુખ, નગરપાલિકા")]),[c["n0"]+.05]+c["n"],c["w0"]-.1),
States(T,homework(T,["વિકાસકાર્યો લોકો સુધી","યોજનાઓ લોકો સુધી","નાગરિકો સાથે સંવાદ"]),[c["w0"]+.1]+c["w"],B1-.05),States(T,mic_ear(T),[c["s3"]+.05,c["s4"]],c["q0"]-.05)]
def reporter():
    a,b="અહેવાલ","બાબુભાઈ વાઢેળ";fa,fb=F(40 if V else 34,0),F(62 if V else 54);w=int(tl(b,fb))+75;h=165 if V else 142;p=24
    im=shadowed(w,h,p,16,140,10);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),16,fill="white");d.rounded_rectangle((p,p,p+16,p+h),8,fill=RED);d.text((p+42,p+h*.27),a,font=fa,fill=RED,anchor="lm");d.text((p+42,p+h*.66),b,font=fb,fill=DK,anchor="lm");return np.array(im)
RP=reporter();RT=c["q0"]
def rpt(fr,t):
    if t>=RT: i=ease((t-RT)/.4);T.blit(fr,RP,16-(1-i)*560,200 if V else 24,i)
ms=MapScene(T)
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((760,580) if V else (560,425),Image.LANCZOS)
    y=360 if V else 50;e.paste(L,((W-L.width)//2,y),L);y+=L.height+(90 if V else 45);d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(56 if V else 52,0),fill=GR,anchor="mm");y+=130 if V else 105
    f=F(64 if V else 58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=170 if V else 125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(46 if V else 42,0),fill=GR,anchor="mm");y+=80 if V else 68;d.text((W/2,y),"9326358974",font=F(76 if V else 64,0),fill=RED,anchor="mm")
    d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()
def draw(fr,part,t):
    T.blit(fr,T.ov,0,0);G=t if part=="A" else AL+IN+t
    if not(part=="C" and t<c["map_end"]): T.watermark(fr,G)
    T.cards(fr,LA if part=="A" else LC,t)
    if part=="C":
        for s in ST: s.draw(fr,t)
        rpt(fr,t)
def raw(cl,f,tc,t,s,mute):
    if cl=="MAP": return ms.frame(t,s[3],s[4])
    if cl=="828S":
        if not V: return T.fit(f,*view("828",tc),mute)
        k=cv2.resize(T.fit(f,.5,.5,1.),(135,240),interpolation=cv2.INTER_AREA);k=cv2.resize(cv2.GaussianBlur(k,(0,0),7),(W,H),interpolation=cv2.INTER_CUBIC);k=cv2.addWeighted(k,.72,np.full_like(k,255),.28,0)
        z=1+.05*min(1,(t-s[3])/max(.1,s[4]-s[3]));h=608;w_=cv2.resize(f,(int(W*z),int(h*z)),interpolation=cv2.INTER_CUBIC);x,y=(w_.shape[1]-W)//2,(w_.shape[0]-h)//2;w_=w_[y:y+h,x:x+W];w_=cv2.addWeighted(w_,1.35,cv2.GaussianBlur(w_,(0,0),2),-.35,0)
        Y=352;k[Y-8:Y+h+8]=255;k[Y:Y+h]=w_;return k
    return T.fit(f,*view(cl,tc),mute)
def play(S,part,sink):
    prev=None;N=int(round(S[-1][4]*FPS));i=0
    for s in S:
        cl,ss,sp,t0,t1=s;n=int(round(t1*FPS))-i;it=frames(f"raw/{cl}.mp4",ss,n,sp) if cl!="MAP" else (None for _ in range(n))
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
        cl,ss,sp,t0,t1=s;tc=ss+(t-t0)*sp;f=None if cl=="MAP" else list(frames(f"raw/{cl}.mp4",max(0,tc-.05),2))[-1];fr=raw(cl,f,tc,t,s,part=="A");draw(fr,part,t);o.append(fr)
    r=[cv2.resize(x,(W//3,H//3),interpolation=cv2.INTER_AREA) for x in o];n=6 if V else 3
    while len(r)%n: r.append(np.zeros_like(r[0]))
    cv2.imwrite(f"st{FMT}.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));sys.exit()
# ---- sound
M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx()
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);v=q["V"];O=AL+IN
put(vs(v["a0"],v["a1"]),v.get("a_at",0));put(load(R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4"),AL)
put(vs(v["b0"],v["b1"]),O);put(fade(load("raw/bite.mp4",BITE[0]-1,BITE[1]+.5,BITE_AF)[SR:SR+int((BITE[1]-BITE[0])*SR)],.05,.2),O+B1);put(vs(v["c0"],v["c1"]),O+c["B2"]+v["gap"])
put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
b=bed(AL,.05);k=int(.3*SR);b[:k]*=np.linspace(0,1,k)[:,None];put(fade(b,.01,.3),0);put(fade(bed(TOT-O,.05),.4,.6),O)
put(S["stamp"],0,.9)
for i,(a,_,_) in enumerate(LA): 
    if a: put(S["whoosh"],a);put(S["ding"],a+.28)
hard={"સંકલ્પ","ખરી"}
for i,(a,_,_) in enumerate(LC): g=.6 if B1<=a<c["B2"] else 1;put(S["whoosh"],O+a,g);put(S["stamp" if i in(6,7) else "ding"],O+a+.28,g)
for s in ST:
    put(S["whoosh"],O+s.times[0])
    for x in s.times[1:]: put(S["ding"],O+x,.8)
put(S["whoosh"],O+RT,.7);put(S["stamp"],O+.75,.7)
M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix{FMT}.wav"],input=M.tobytes())
out=f"BharatSetu_Jafrabad_{'9x16' if V else '16x9'}.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix{FMT}.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","5M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(fr.tobytes())
play(SA,"A",w)
w2=subprocess.run(["ffmpeg","-v","error","-i",R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4","-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE).stdout;e.stdin.write(w2)
play(SC,"C",w)
for _ in range(int(5.3*FPS)): w(EC)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
