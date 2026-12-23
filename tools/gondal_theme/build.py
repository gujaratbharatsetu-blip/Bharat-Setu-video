import sys,json
from gfx import *
FMT=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=FMT=="916";T=Theme(V,"ગોંડલ, જિ. રાજકોટ");W,H=T.W,T.H
AL,IN=9.6,4.3;END=64.45;TOT=AL+IN+END+5.3;ME=1.8
# framing per clip: (clip time, cx, cy, zoom)
PV={"394":[(0,.43,.5,1.12),(9,.42,.5,1.0)],"395":[(0,.46,.5,1.0),(10.3,.46,.5,1.06)],"396":[(0,.56,.5,1.0),(2,.52,.5,1.0),(6,.55,.5,1.0),(9,.60,.5,1.0)],
"397":[(0,.60,.6,1.0),(4,.60,.6,1.1),(8.5,.58,.6,1.15)],"398":[(0,.60,.5,1.0),(6.8,.58,.5,1.0),(8.2,.50,.5,1.0),(10,.50,.5,1.0)],"dam":[(0,.36,.5,1.0),(13,.62,.5,1.12)],"farm":[(0,.30,.5,1.0),(8,.55,.5,1.1)]}
PH={"394":[(0,.46,.45,1.2),(9,.46,.5,1.05)],"395":[(0,.5,.5,1.0),(10.3,.5,.5,1.08)],"396":[(0,.5,.5,1.0),(9.2,.52,.5,1.08)],"397":[(0,.55,.6,1.1),(8.5,.6,.6,1.2)],"398":[(0,.5,.5,1.0),(10,.5,.52,1.08)],"dam":[(0,.5,.5,1.0),(13,.5,.55,1.14)],"farm":[(0,.5,.5,1.0),(8,.5,.5,1.1)]}
def view(clip,tc):
    k=(PV if V else PH)[clip];ts=[a[0] for a in k];return [float(np.mean([np.interp(tc+d,ts,[a[i] for a in k]) for d in(-.3,-.15,0,.15,.3)])) for i in(1,2,3)]
# (clip, start in clip, speed, t0, t1)
def seq(L,t0,t1):
    """lay clips one after another between t0 and t1, sharing the time in proportion to the given weights"""
    s=sum(w for *_,w in L);o=[];t=t0
    for cl,ss,mx,w in L:
        d=(t1-t0)*w/s;sp=min(1.,(mx-ss)/d);o.append((cl,ss,sp,t,t+d));t+=d
    return o
SA=[("395",0,1,0,2.05),("398",7.9,.85,2.05,4.5),("396",0,.95,4.5,7.4),("395",3.2,1,7.4,AL)]
SC=[("MAP",0,1,0,ME),("394",.2,1,ME,6.4),("397",0,1,6.4,11.75),("396",1.6,1,11.75,16.5),("398",7.7,.95,16.5,19.35),("dam",0,1,19.35,32.35),("farm",0,1,32.35,39.05),
("395",0,1,39.05,45.8),("397",4.6,.8,45.8,50.6),("398",3.2,1,50.6,55.2),("395",7.4,.98,55.2,57.95),("396",3.6,1,57.95,62.1),("394",6.6,.95,62.1,END)]
C=T.card
LA=[(0,4.42,C("એક કપડું!",[("મુખ્યમંત્રી હટાવે, ",0),("તો સન્માન",1)])),(4.47,7.42,C("બીજો હટાવે, તો?",[("15 દિવસ પહેલાં ",1),("શું થયું હતું?",0)])),(7.5,AL+1,C("પછી શું થયું?",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
LC=[(.7,ME-.02,C("ગોંડલ",[("રાજકોટ ",1),("જિલ્લો, ગુજરાત",0)])),(3.5,6.35,C("ભૂપેન્દ્રભાઈ પટેલ",[("મુખ્યમંત્રી, ",1),("ગોંડલ માર્કેટિંગ યાર્ડમાં",0)])),
(16.7,19.3,C("બટન એક!",[("કામ ",0),("અનેક!",1)])),(20.9,25.6,C("35 ગામ",[("ચેકડેમ, તળાવ, વોંકળા ",0),("ઊંડાં થશે",1)])),(29.2,32.25,C("તળાવનો વારો!",[("કાગળ પર તો ",0),("પાણી ભરાઈ ગયું",1)])),
(32.5,34.0,C("સહાય અપાઈ!",[("લાભાર્થી ",0),("ખેડૂતોને",1)])),(34.15,38.95,C("આંકડો ક્યાં?",[("કેટલા ખેડૂત? ",0),("કેટલી સહાય?",1)])),
(39.2,41.15,C("પેલું કપડું!",[("હવે ",0),("અસલી વાત",1)])),(41.35,45.75,C("8 ડિસેમ્બર",[("આ જ પ્રતિમા ",0),("ઢાંકેલી ઊભી હતી",1)])),
(55.35,57.9,C("મુહૂર્તની રાહ!",[("લોખંડી પુરુષને ",1),("પણ જોવી પડી",0)])),(58.1,61.0,C("મોટું કોણ?",[("પ્રતિમા ",1),("કે પ્રોટોકોલ?",0)])),(61.07,END+1,C("કોમેન્ટમાં લખજો",[("પ્રતિમા મોટી, ",0),("કે પ્રોટોકોલ?",1)]))]
def tick(T,title,items,e):
    V=T.V;w=960 if V else 1240;rh=98 if V else 76;hh=120 if V else 92;h=hh+rh*len(items)+20;out=[]
    for k in range(len(items)+1):
        im,d,p=base(w,h);d.rounded_rectangle((p,p,p+w,p+hh),22,fill=RED);d.rectangle((p,p+hh-24,p+w,p+hh),fill=RED);d.text((p+36,p+hh/2+4),title,font=F(62 if V else 50),fill="white",anchor="lm");g=emoji(e,78 if V else 60);im.alpha_composite(g,(p+w-g.width-30,p+int(hh/2-g.height/2)))
        for i,t in enumerate(items[:k]):
            y=p+hh+10+i*rh+rh/2;hot=i==k-1;r=26 if V else 21;x=p+62;d.ellipse((x-r,y-r,x+r,y+r),fill=RED if hot else (150,152,160));d.line([(x-r*.45,y),(x-r*.08,y+r*.4),(x+r*.5,y-r*.38)],fill="white",width=6,joint="curve")
            f=F(52 if V else 43,0)
            while tl(t,f)>w-150: f=F(f.size-1,0)
            d.text((x+r+24,y+4),t,font=f,fill=RED if hot else DK,anchor="lm")
        out.append(im)
    return out
def versus(T):
    V=T.V;w,h=(1000,470) if V else (1300,330);out=[]
    L=[("8 ડિસેમ્બર",["કપડું હટાવવા ગયો","અટકાયત","પોલીસ ફરિયાદ"],"🚓"),("23 ડિસેમ્બર",["સત્તાવાર અનાવરણ","સન્માન!"],"💐")]
    for k in range(5):
        im,d,p=base(w,h);m=p+w/2;hh=90 if V else 70
        d.rounded_rectangle((p,p,p+w,p+hh),22,fill=(75,75,82));d.rectangle((p,p+hh-24,p+w,p+hh),fill=(75,75,82));d.rounded_rectangle((m,p,p+w,p+hh),22,fill=RED);d.rectangle((m,p,m+30,p+hh),fill=RED);d.rectangle((m,p+hh-24,p+w,p+hh),fill=RED);d.line((m,p+hh,m,p+h-20),fill=(214,215,220),width=4)
        for j,(t,rows,e) in enumerate(L):
            cx=p+w*(.25+.5*j);d.text((cx,p+hh/2+3),t,font=F(50 if V else 42),fill="white",anchor="mm");n=k if j==0 else (2 if k==4 else 0)
            if n==0: d.text((cx,p+hh+(h-hh)/2),"?",font=F(150 if V else 110),fill=(214,215,220),anchor="mm");continue
            y=p+hh+(62 if V else 46)
            for i,r in enumerate(rows[:n]): d.text((cx,y+i*(74 if V else 56)),r,font=F((44 if i==0 else 56) if V else (38 if i==0 else 46),i==0 and 0 or 1),fill=GR if i==0 else RED,anchor="mm")
            g=emoji(e,110 if V else 74);im.alpha_composite(g,(int(cx-g.width/2),p+h-g.height-(22 if V else 14)))
        out.append(im)
    return out
class Tank:
    """filling water gauge with a counter, 0 to 111"""
    def __init__(s,T,t0,t1): s.T,s.t0,s.t1=T,t0,t1;s.times=[t0]
    def draw(s,fr,t):
        if not s.t0<=t<s.t1: return
        T=s.T;V=T.V;w,h=(980,400) if V else (1240,270);im,d,p=base(w,h);u=ease((t-s.t0-.3)/2.0);n=int(round(111*u));tw=300 if V else 270;x0,y0,x1,y1=p+40,p+40,p+40+tw,p+h-40
        g=Image.new("RGB",im.size,(232,240,248));e=ImageDraw.Draw(g);lv=y1-(y1-y0)*.86*u;xs=np.arange(x0,x1+6,6);pts=[(x,lv+9*np.sin(x/34+t*5)) for x in xs];e.polygon(pts+[(x1+6,y1),(x0,y1)],fill=(120,190,235));pts=[(x,lv+12+8*np.sin(x/28-t*4)) for x in xs];e.polygon(pts+[(x1+6,y1),(x0,y1)],fill=(32,128,206))
        m=Image.new("L",im.size);ImageDraw.Draw(m).rounded_rectangle((x0,y0,x1,y1),24,fill=255);im.paste(g,(0,0),m);d=ImageDraw.Draw(im);d.rounded_rectangle((x0,y0,x1,y1),24,outline=(75,75,82),width=7);z=emoji("💧",96 if V else 76);im.alpha_composite(z,(int((x0+x1)/2-z.width/2),int((y0+y1)/2-z.height/2)))
        cx=(x1+p+w)/2;d.text((cx,p+h*.36),f"{n} કરોડ",font=F(120 if V else 96),fill=RED,anchor="mm");d.text((cx,p+h*.72),"લિટર પાણી સંગ્રહનું લક્ષ્ય",font=F(50 if V else 46,0),fill=GR,anchor="mm")
        i=ease((t-s.t0)/.35);o=ease((t-s.t1+.25)/.25) if t>s.t1-.25 else 0;im=np.array(im);X=(T.W-im.shape[1])//2+(1-i)*T.W*.5-o*T.W*.4;Y=(1530-im.shape[0]) if V else T.H-T.bh-im.shape[0]-16;T.blit(fr,im,X,Y,min(i,1-o))
def lab(t):
    f=F(34 if V else 28,0);w=int(tl(t,f))+36;im=Image.new("RGBA",(w,60 if V else 50));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,im.height-1),10,fill=(20,20,26,170));d.text((w/2,im.height/2+2),t,font=f,fill="white",anchor="mm");return np.array(im)
LB=[(19.35,39.05,lab("પ્રતીકાત્મક તસવીર")),(39.05,55.2,lab("દૃશ્યો: 23 ડિસેમ્બરનાં"))]
ST=[States(T,tick(T,"આજે ગોંડલમાં",["રવિ કૃષિ મહોત્સવનો પ્રારંભ","સુજલામ્ સુફલામ્ જળ અભિયાન 3.0","યાર્ડના નવા ગેટનું ઉદ્ઘાટન","₹89 કરોડનાં કામોનું ઈ-લોકાર્પણ"],"🌾"),[6.45,6.65,8.35,11.95,13.75],16.45),Tank(T,25.75,29.1),States(T,versus(T),[45.95,46.4,48.75,50.2,51.95],55.1)]
def reporter():
    a,b="અહેવાલ","ઇન્દ્રજીત સાયરીયા";fa,fb=F(40 if V else 34,0),F(62 if V else 54);w=int(tl(b,fb))+75;h=165 if V else 142;p=24
    im=shadowed(w,h,p,16,140,10);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),16,fill="white");d.rounded_rectangle((p,p,p+16,p+h),8,fill=RED);d.text((p+42,p+h*.27),a,font=fa,fill=RED,anchor="lm");d.text((p+42,p+h*.66),b,font=fb,fill=DK,anchor="lm");return np.array(im)
RP=reporter();RT=57.95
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
    if not(part=="C" and t<ME): T.watermark(fr,G)
    T.cards(fr,LA if part=="A" else LC,t)
    if part=="C":
        for s in ST: s.draw(fr,t)
        rpt(fr,t)
        for a,b,im in LB:
            if a<=t<b: T.blit(fr,im,24,200 if V else 28,min(1,(t-a)/.3))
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
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);O=AL+IN
put(vs(0,9.6),0);put(load(R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4"),AL)
put(vs(9.85,74.45),O);amb=lambda f,a,b,t,g:put(fade(load(f"raw/{f}.mp4",a,b,"highpass=f=120,loudnorm=I=-20:TP=-3"),.15,.4),t,g)
amb("397",0,7.2,0,.16);amb("394",.2,4.6,O+ME,.13);amb("397",0,5.3,O+6.4,.10);amb("395",0,6.7,O+39.05,.10)
put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
b=bed(AL,.05);k=int(.3*SR);b[:k]*=np.linspace(0,1,k)[:,None];put(fade(b,.01,.3),0);put(fade(bed(TOT-O,.05),.4,.6),O)
put(S["stamp"],0,.9)
for i,(a,_,_) in enumerate(LA): 
    if a: put(S["whoosh"],a);put(S["ding"],a+.28)
hard={"સંકલ્પ","ખરી"}
for i,(a,_,_) in enumerate(LC): g=1;put(S["whoosh"],O+a,g);put(S["stamp" if i in(2,6,8) else "ding"],O+a+.28,g)
for s in ST:
    put(S["whoosh"],O+s.times[0])
    for x in s.times[1:]: put(S["ding"],O+x,.8)
put(S["whoosh"],O+RT,.7);put(S["stamp"],O+.75,.7)
M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix{FMT}.wav"],input=M.tobytes())
out=f"BharatSetu_Gondal_CM_{'9x16' if V else '16x9'}.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix{FMT}.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","5M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(fr.tobytes())
play(SA,"A",w)
w2=subprocess.run(["ffmpeg","-v","error","-i",R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4","-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE).stdout;e.stdin.write(w2)
play(SC,"C",w)
for _ in range(int(5.3*FPS)): w(EC)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
