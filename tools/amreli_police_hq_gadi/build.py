import sys,os
from sc import *
from repcard import rep
V=False;T=Theme(V,"પોલીસ હેડક્વાર્ટર, અમરેલી");NM="Amreli_Police_HQ_Gadi"
AL,IN=9.05,4.3;V0=9.82;P1,P2=59.15,107.95;L1,L2=10.75+.1,5.5+.1;BA1,BA2=36.4,85.88
B=lambda v:v-V0+(L1 if v>P1 else 0)+(L2 if v>P2 else 0)
E1=P1-V0;E2=B(P2);END=B(115.75);TOT=AL+IN+END+5.3
S0=S_(T)
CL={"dr":"raw/dr.mp4"}
SA=[("POLH",0,1,0,2.05),("in",.3,.8,2.05,5.45),("dr",50.0,1,5.45,7.0),("HQ",0,1,7.0,AL)]
SC=[("MAP",0,1,0,B(11.5)),("GATE",0,1,B(11.5),B(13.85)),("dr",3.0,1,B(13.85),B(17.2)),("in",.6,.8,B(17.2),B(20.0)),("DATE",0,1,B(20.0),B(22.1)),("COTTON",0,1,B(22.1),B(26.5)),("dr",13.0,1,B(26.5),B(30.0)),("CCTV",0,1,B(30.0),B(32.9)),("dr",20.5,1,B(32.9),B(37.1)),
("NIGHT",0,1,B(37.1),B(41.7)),("GAVEL",0,1,B(41.7),B(42.65)),("ORDER",0,1,B(42.65),B(45.75)),("TGATE",0,1,B(45.75),B(47.55)),("TRUCK",0,1,B(47.55),B(50.15)),("in",.2,.7,B(50.15),B(51.4)),("TRUCK",0,1,B(51.4),E1),
("dr",BA1,1,E1,E1+2.6),("in",2.4,.95,E1+2.6,E1+6.6),("dr",BA1+6.6,1,E1+6.6,E1+L1),("HALF",0,1,E1+L1,B(64.2)),("COURT",0,1,B(64.2),B(72.6)),("DAYS",0,1,B(72.6),B(75.6)),
("dr",49.6,1,B(75.6),B(78.85)),("CCTV",0,1,B(78.85),B(80.4)),("dr",62.0,1,B(80.4),B(83.9)),("PIQ",0,1,B(83.9),B(87.75)),("PIA",0,1,B(87.75),B(90.1)),("VS",0,1,B(90.1),B(97.2)),("SP",0,1,B(97.2),B(99.35)),("dr",80.2,1,B(99.35),B(101.3)),("SP",0,1,B(101.3),B(103.1)),("SIDE",0,1,B(103.1),E2),
("dr",BA2,1,E2,E2+L2),("CAMQ",0,1,E2+L2,B(112.5)),("in",7.5,.9,B(112.5),B(113.65)),("SIDE",0,1,B(113.65),END)]
GFX=set(x[0] for x in SA+SC)-{"dr","in"}
c=T.card
LA=[(0,1.95,c("પોલીસ પાસે જઈએ?",[("ચોરથી ",0),("બચવા",1)])),(2.15,3.7,c("પોલીસનું જ ગ્રાઉન્ડ!",[("ગાડી ત્યાં ",0),("જમા હતી",1)])),(3.8,5.35,c("સામાન ગાયબ?",[("ગાડીનો સામાન ",0),("ક્યાં ગયો?",1)])),(5.55,7.7,c("જવાબ શું મળ્યો?",[("ફરિયાદ ",0),("કરવા ગયા, તો...",1)])),(7.85,AL+1,c("પૂરો અહેવાલ",[("જવાબ માટે ",0),("જુઓ",1)]))]
def L(a,b,h,x,y): return (B(a),B(b),c(h,[(x+" ",0),(y,1)]))
LC=[(.15,B(11.4),c("પોલીસ હેડક્વાર્ટર",[("અમરેલી ",0),("જિલ્લો",1)])),L(11.7,13.75,"ચોર રસ્તો બદલે!","નામ સાંભળીને","જ"),L(14.0,17.1,"વિશાલ પુરોહિત","ડ્રાઈવરનો","આક્ષેપ"),L(17.35,19.9,"ગાડી સલામત નહીં!","અહીં જમા પડેલી હતી, છતાં","આક્ષેપ"),L(20.2,22.0,"વાત શરૂ થઈ","પહેલી","તારીખે"),L(22.4,26.4,"કપાસ ભરવા આવ્યા","વેપારીને લઈને,","ભાડે બાંધેલી ગાડીમાં"),
L(26.7,29.9,"હું ગાડીમાં જ હતો","વિશાલભાઈનું","કહેવું છે"),L(30.15,32.8,"પીઠવાજળના CCTV","પુરાવા એમાં છે,","એવો દાવો"),L(33.1,37.0,"ડ્રાઈવરનો વાંક નથી","વેપારીએ પણ કહ્યું,","એવો દાવો"),L(37.3,40.3,"છતાં ગુનો નોંધાયો","રાત્રે","11 વાગ્યે"),L(40.45,41.6,"ગાડી જમા!","પોલીસ","હેડક્વાર્ટરમાં"),L(41.75,42.6,"જામીન મળ્યા","ડ્રાઈવર","છૂટ્યા"),L(42.9,45.6,"કોર્ટનો હુકમ","તારીખ","17"),
L(45.9,47.45,"ગાડી લેવા પહોંચ્યા","પોલીસ","હેડક્વાર્ટર"),L(48.7,50.05,"તાળું તૂટેલું!","વિશાલભાઈના","કહેવા પ્રમાણે"),L(50.25,51.3,"બેટરી ગાયબ!","આ રહ્યું","ખાલી ખાનું"),L(55.1,56.6,"બધું ગાયબ!","વિશાલભાઈનો","આક્ષેપ"),L(56.75,58.95,"ગાડી ભટકાડેલી","ડાબી બાજુ","નુકસાન"),
(E1+.3,E1+2.5,c("વિશાલ પુરોહિત",[("ગાડીનો ",0),("ડ્રાઈવર",1)])),(E1+2.75,E1+6.5,c("શું શું ગયું?",[("સાંભળો ",0),("વિશાલભાઈના મોઢે",1)])),(E1+6.75,E1+L1-.1,c("વિશાલ પુરોહિત",[("ગાડીનો ",0),("ડ્રાઈવર",1)])),
L(60.0,63.95,"આખી ગઈ, અધૂરી મળી!","આક્ષેપ સાચો","હોય તો"),L(64.5,72.4,"કોર્ટે ત્યારે જ કહ્યું હતું","ગુજરાતના જ","એક કેસમાં"),L(73.0,75.5,"18 દિવસમાં આ હાલત!","વિશાલભાઈનો","આક્ષેપ"),L(75.8,78.75,"પીએસઆઈને જાણ કરી","વિશાલભાઈ","કહે છે"),L(79.0,80.3,"કેમેરા ચેક કરીશું","જવાબ","મળ્યો"),L(80.7,83.8,"ભાઈને લઈને ગયા","ગાડી","જેમના નામે છે"),
L(84.3,87.6,"ગુનો ન નોંધાયો","વિશાલભાઈનો","આક્ષેપ"),L(87.95,90.0,"પીઆઈનો જવાબ!","ડ્રાઈવરના","આક્ષેપ મુજબ"),L(90.3,97.0,"વાહ સાહેબ!","નિયમ એક,","સરનામાં બે?"),L(97.4,99.25,"વાત એસપી સુધી","આખરે","પહોંચી"),L(99.5,103.0,"તટસ્થ તપાસની ખાતરી","વિશાલભાઈના","કહેવા પ્રમાણે"),L(103.3,107.7,"પોલીસનો પક્ષ","મળશે, તો એ પણ","બતાવીશું"),
(E2+.25,E2+L2-.1,c("ચાર-છ મહિના પડી રહે તો?",[("વિશાલ પુરોહિતનો ",0),("સવાલ",1)])),L(108.4,110.4,"કેમેરા સાચું બોલશે?","હેડક્વાર્ટરના","કેમેરા"),L(110.55,112.4,"કે એની પણ ગાયબ?","કેમેરાની","બેટરી"),L(112.6,113.6,"કોમેન્ટમાં લખજો","તમારો જવાબ","શું છે?"),L(113.75,115.75,"રસીદ સુમરા","અહેવાલ,","અમરેલી")]
def interior(f,tc,g):
    """upright phone clip: two large crops side by side"""
    def p(q,cy): y=int(np.clip(cy*850-236*1.066,0,850-503));z=cv2.resize(q[y:y+503],(954,1016),interpolation=cv2.INTER_CUBIC);return cv2.addWeighted(z,1.35,cv2.GaussianBlur(z,(0,0),3),-.35,0)
    fr=np.full((H,W,3),255,np.uint8);fr[0:1016,0:954]=p(g,.60);fr[0:1016,966:1920]=p(f,.45);return cv2.convertScaleAbs(fr,alpha=1.12,beta=4)
def driver(f,z):
    h,w=f.shape[:2];k=1920/w*z;hh=839;q=cv2.warpAffine(f,np.float32([[k,0,960-w*.56*k+1920*.06*z],[0,k,(1-z)*hh*.3]]),(1920,hh),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);q=cv2.addWeighted(q,1.45,cv2.GaussianBlur(q,(0,0),3),-.45,0)
    fr=np.empty((H,W,3),np.uint8);e=cv2.resize(q[600:],(240,40),interpolation=cv2.INTER_AREA);fr[hh:]=cv2.convertScaleAbs(cv2.resize(cv2.flip(cv2.GaussianBlur(e,(0,0),6),0),(W,H-hh),interpolation=cv2.INTER_CUBIC),alpha=.7);fr[:hh]=q;fr[hh:hh+6]=(28,14,178);return fr
G0=list(frames("raw/in.mp4",0,120))
def scene(n,t,a,b):
    if n=="TRUCK": return S0.TRUCK(t+V0)
    if n=="VS": return S0.VS(t+V0-L1)
    if n=="POLH": fr=warp(S0.po,1.0+.04*t,.5,.22);S0.tag(fr,"પ્રતીકાત્મક ફોટો");return fr
    if n=="HQ": return S0.police(t,a,(("???",1,240),),.0)
    return getattr(S0,n)(t,a,b)
RP=np.array(rep(.9))
_q=open("../repo/tools/ahmedabad_civil_chharo/build.py").read();exec("def endcard():"+_q.split("def endcard():")[1].split("def draw(")[0])
def draw(fr,part,t):
    G=t if part=="A" else AL+IN+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G)
    T.watermark(fr,G);T.cards(fr,LA if part=="A" else LC,t)
    a=B(103.4)
    if part=="C" and t>=a: i=ease((t-a)/.35);T.blit(fr,RP,20-(1-i)*700,84,i)
def raw(cl,f,tc,t,s,mute):
    if cl in GFX: q=scene(cl,t,s[3],s[4])
    elif cl=="in": q=interior(f,tc,G0[int(tc*30)%115]);S0.tag(q,"ગાડીની અંદરનો વિડિયો")
    else: q=driver(f,1.0+.04*(t-s[3])/(s[4]-s[3]))
    if mute: q=cv2.addWeighted(q,.72,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.28,-3)
    return q
CL["in"]="raw/in.mp4"
def play(S,part,sink,i=0):
    prev=None
    for s in S:
        cl,ss,sp,t0,t1=s;n=int(round(t1*FPS))-i;it=frames(CL[cl],ss,n,sp) if cl in CL else (None for _ in range(n))
        for j,f in enumerate(it):
            t=i/FPS;fr=raw(cl,f,ss+j/FPS*sp,t,s,part=="A")
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            keep=fr.copy() if j>=n-1 else None;draw(fr,part,t);sink(fr);i+=1
            if keep is not None: last=keep
        prev=last
def still(part,t):
    if part=="C" and t>=END: return EC
    for s in(SA if part=="A" else SC):
        if s[3]<=t<s[4]: break
    cl,ss,sp,t0,t1=s;tc=ss+(t-t0)*sp;f=None if cl in GFX else list(frames(CL[cl],max(0,tc),1))[-1];fr=raw(cl,f,tc,t,s,part=="A");draw(fr,part,t);return fr
if sys.argv[1]=="st":
    pts=[("A",(s[3]+s[4])/2+.3*(s[4]-s[3])) for s in SA]+[("C",s[3]+.82*(s[4]-s[3])) for s in SC]+[("C",END+1)]
    r=[cv2.resize(still(*p),(640,360),interpolation=cv2.INTER_AREA) for p in pts]
    while len(r)%3: r.append(np.zeros_like(r[0]))
    h=len(r)//3//2+1
    for k in(0,1): q=r[k*h*3:(k+1)*h*3];cv2.imwrite(f"st{k}.jpg",np.vstack([np.hstack(q[i:i+3]) for i in range(0,len(q),3)]))
    print(len(pts),TOT)

if len(sys.argv)>2 or sys.argv[1]=="go":
    part=sys.argv[2];SR_=SR
    def enc(o): return subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-threads","1","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","6M","-bufsize","10M","-pix_fmt","yuv420p","-video_track_timescale","15360",o],stdin=subprocess.PIPE)
    if part=="snd":
        M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx()
        def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
        def fade(x,a=.01,b=.04):
            x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
        vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);O=AL+IN
        put(vs(0,9.0),0);put(load(R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"),AL);put(vs(9.8,P1),O+B(9.8));put(vs(P1+.01,P2),O+B(P1+.01));put(vs(P2+.01,115.85),O+B(P2+.01))
        AF="highpass=f=100,afftdn=nr=8:nf=-38,equalizer=f=3000:t=q:w=1.0:g=2,acompressor=threshold=-22dB:ratio=3:attack=8:release=150:makeup=2,loudnorm=I=-16:TP=-1.5"
        put(fade(load("raw/dr.mp4",BA1,BA1+L1-.05,AF),.03,.08),O+E1);put(fade(load("raw/dr.mp4",BA2,BA2+L2-.05,AF),.03,.08),O+E2)
        put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
        b_=bed(AL,.05);k=int(.3*SR);b_[:k]*=np.linspace(0,1,k)[:,None];put(fade(b_,.01,.3),0);put(fade(bed(TOT-O,.05),.4,.6),O);put(S["stamp"],0,.9)
        for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
        for i,(a,_,_) in enumerate(LC): put(S["whoosh"],O+a,.85);put(S["stamp" if i in(9,10,14,15,16,17,21,27,28,29) else "ding"],O+a+.28,.85)
        for x in(50.3,51.45,52.3,53.2,53.7,54.2,57.0,61.1,62.6,94.5): put(S["stamp"],O+B(x),.9);put(S["ding"],O+B(x),.4)
        M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix.wav"],input=M.tobytes());sys.exit()
    CUT=[i for i,s in enumerate(SC) if s[0]=="HALF"][0];e=enc(f"seg{part}.mp4");w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
    if part=="1":
        play(SA,"A",w);e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout);play(SC[:CUT],"C",w)
    else:
        i0=int(round(SC[CUT][3]*FPS));cnt=[0]
        play(SC[CUT:],"C",w,i0)
        for _ in range(int(5.3*FPS)): w(EC)
    e.stdin.close();e.wait();print("done",part)
