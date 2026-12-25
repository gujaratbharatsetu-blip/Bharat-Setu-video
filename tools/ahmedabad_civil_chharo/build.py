import sys,os
from scenes import *
from repcard import rep
FMT=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=FMT=="916";T=Theme(V,"અમદાવાદ સિવિલ" if V else "સિવિલ હોસ્પિટલ, અમદાવાદ");W,H=T.W,T.H
AL,IN=9.95,4.3;V0=10.3;OFF=9.25;B=lambda v:v-V0+(OFF if v>=46.5 else 0)
BA,BZ=49.42,58.6;BT=36.2;BE=BT+BZ-BA
END=B(85.05);TOT=AL+IN+END+5.3
CL={"op":"raw/op.mp4","dr":"raw/dr.mp4"};S0=Sc(T) if not V else None
SA=[("op",.9,.9,0,1.75,1.0),("XQ",0,1,1.75,3.4,1),("op",9.6,.9,3.4,5.55,1.25),("op",45.0,.8,5.55,7.55,1.0),("XQ2",0,1,7.55,AL,1)]
SC=[("MAP",0,1,0,B(13.2),1),("WHEEL",0,1,B(13.2),B(15.5),1),("COUGH",0,1,B(15.5),B(20.9),1),("GUEST",0,1,B(20.9),B(24.8),1),("COUGH",0,1,B(24.8),B(27.4),1),("R1",0,1,B(27.4),B(29.55),1),
("RNT",0,1,B(29.55),B(32.4),1),("XRS",0,1,B(32.4),B(38.1),1),("R2",0,1,B(38.1),B(39.6),1),("CIV2",0,1,B(39.6),B(41.3),1),("op",1.0,.95,B(41.3),B(43.2),1.0),("op",10.0,.8,B(43.2),BT,1.25),
("dr",BA,1,BT,BT+4.0,1.0),("op",25.0,.8,BT+4.0,BT+7.4,1.25),("dr",BA+7.4,1,BT+7.4,BE+.25,1.1),("op",63.15,.45,BE+.25,B(48.63),1.0),("DROP",0,1,B(48.63),B(52.2),1),("WHEEL",0,1,B(52.2),B(54.6),1),("R3",0,1,B(54.6),B(57.75),1),
("BALL",0,1,B(57.75),B(60.27),1),("NARROW",0,1,B(60.27),B(61.8),1),("op",31.0,.9,B(61.8),B(62.95),1.25),("op",45.3,.85,B(62.95),B(66.4),1.0),("CIV4",0,1,B(66.4),B(68.3),1),("CIV5",0,1,B(68.3),B(70.2),1),
("dr",22.0,1,B(70.2),B(72.1),1.12),("ADV",0,1,B(72.1),B(75.7),1),("dr",67.4,1,B(75.7),B(78.7),1.0),("MOB",0,1,B(78.7),B(81.55),1),("BALL2",0,1,B(81.55),B(84.0),1),("CIV3",0,1,B(84.0),END,1)]
GFX=tuple(x[0] for x in SA+SC if x[0] not in CL)
C_=T.card
LA=[(0,1.6,C_("4.5 વર્ષનું બાળક",[("એક મહિનાથી ",0),("ઉધરસ",1)])),(1.8,3.3,C_("એક મહિનો!",[("ઉધરસ પાછળ ",0),("કારણ શું?",1)])),(3.5,5.5,C_("છાતીમાં કંઈક હતું!",[("કોઈને ",0),("ખબર નહોતી",1)])),(5.65,7.5,C_("ડૉક્ટર પણ ચોંક્યા!",[("દૂરબીનમાં ",0),("શું દેખાયું?",1)])),(7.6,8.45,C_("શું હતું એ?",[("જવાબ ",0),("ચોંકાવશે",1)])),(8.55,AL+1,C_("પૂરો અહેવાલ",[("જવાબ માટે ",0),("જુઓ",1)]))]
LC=[(.15,B(13.1),C_("રાજસ્થાનનો પરિવાર",[("રોજમદારી કરીને ",0),("ગુજરાન",1)])),(B(13.45),B(15.4),C_("સાયકલ રિપેરિંગ",[("પિતાની ",0),("દુકાન",1)])),(B(15.75),B(17.3),C_("ઉધરસ શરૂ!",[("સાડા ચાર વર્ષના ",0),("દીકરાને",1)])),(B(17.5),B(19.8),C_("થોડા દિવસ રાહત",[("દવા લીધી ને ",0),("સારું લાગ્યું",1)])),
(B(21.0),B(21.95),C_("ચાલો પત્યું!",[("બધાને ",0),("લાગ્યું",1)])),(B(22.05),B(24.7),C_("અસલી મહેમાન અંદર!",[("હજી ",0),("બેઠો હતો",1)])),(B(25.05),B(27.3),C_("14 ડિસેમ્બર",[("તબિયત ",0),("અચાનક લથડી",1)])),(B(27.6),B(29.45),C_("ચિત્તોડગઢ, ઉદયપુર",[("એક હોસ્પિટલથી ",0),("બીજી હોસ્પિટલ",1)])),
(B(29.8),B(32.3),C_("2 વખત નળી!",[("ઉદયપુરમાં ",0),("શ્વાસ માટે",1)])),(B(32.65),B(34.4),C_("આખરે સીટી સ્કેન",[("અને ",0),("ખબર પડી",1)])),(B(34.6),B(38.0),C_("કંઈક ફસાયેલું છે!",[("ડાબી મુખ્ય ",0),("શ્વાસનળીમાં",1)])),(B(38.3),B(41.2),C_("અમદાવાદ સિવિલ",[("ઉદયપુરથી ",0),("રિફર",1)])),
(B(41.4),B(43.1),C_("દૂરબીન અંદર ઉતાર્યું",[("ડૉ. રાકેશ જોષીની ",0),("ટીમ",1)])),(B(43.4),BT-.05,C_("શું દેખાયું?",[("સાંભળો ",0),("એમના જ મોઢે",1)])),(BT+.3,BT+7.3,C_("ડૉ. રાકેશ જોષી",[("તબીબી અધિક્ષક, ",0),("સિવિલ હોસ્પિટલ, અમદાવાદ",1)])),
(B(46.72),B(48.5),C_("બેરિંગનો છરો!",[("સાયકલમાં વપરાય ",0),("એવો",1)])),(B(48.85),B(52.1),C_("શ્વાસમાં ખેંચાયો?",[("રમતાં-રમતાં, ",0),("એવી આશંકા",1)])),(B(52.45),B(54.5),C_("પૈડું ફેરવે છરો",[("કામ એનું ",0),("આટલું જ",1)])),(B(54.8),B(57.65),C_("3 શહેર ફેરવી દીધાં!",[("આખા ",0),("પરિવારને",1)])),
(B(57.95),B(60.15),C_("ગોળ, લીસો, લપસણો",[("આ છે ",0),("એ છરો",1)])),(B(60.4),B(61.7),C_("શ્વાસનળી સાંકડી",[("જગ્યા ",0),("સાવ ઓછી",1)])),(B(61.9),B(62.9),C_("પકડો ને છટકે!",[("સૌથી મોટો ",0),("પડકાર",1)])),(B(63.1),B(66.3),C_("છાતી ખોલ્યા વિના!",[("છરો ",0),("બહાર કાઢ્યો",1)])),
(B(66.65),B(70.1),C_("ચોથા દિવસે રાહત",[("બહારના ઓક્સિજન વિના ",0),("શ્વાસ",1)])),(B(70.45),B(72.0),C_("ડૉક્ટરની સલાહ",[("દરેક માતા-પિતા ",0),("સાંભળે",1)])),(B(75.9),B(78.6),C_("વારંવાર ઉધરસ?",[("તરત ",0),("તપાસ કરાવો",1)])),(B(81.75),B(83.9),C_("છરો કોણ ઉપાડશે?",[("જમીન પર ",0),("પડેલો",1)])),(B(84.1),END,C_("કોમેન્ટમાં લખજો",[("તમારો ",0),("જવાબ શું?",1)]))]
if not V:
    m=pil(sphere(110));mb=pil(sphere(110,(.05,.42,.62),(.8,1,.95)));ADVI=S0.items("બાળકોથી દૂર રાખો",[(m,"છરા","બેરિંગના"),(mb,"લખોટી","રમવાની"),(emoji("🪙",225),"સિક્કા","ખિસ્સાના")]);ADVT=[72.3,72.85,73.75,74.3]
    MOBI=S0.items("આપણે શું ઝૂંટવીએ?",[(emoji("📱",235),"મોબાઈલ","હાથમાંથી ઝૂંટવીએ"),(m,"પડેલો છરો","કોઈ જુએ છે?")]);MOBT=[78.7,79.1,80.7]
def steps(I,Tm,t):
    k=max([i for i,x in enumerate(Tm) if t>=B(x)] or [0]);q=t-B(Tm[k]);return I[k].copy() if not k or q>=.2 else cv2.addWeighted(I[k],q/.2,I[k-1],1-q/.2,0)
def scene(n,t,a,b):
    s=S0
    if n=="XQ": return s.XR(t,a,b,1.0,1.35)
    if n=="XQ2": return s.XR(t,a,b,1.3,2.3)
    if n=="XRS": return s.XR(t,a,b,1.0,2.2)
    if n=="R1": return s.route(t,(74.0,24.55),.95,[(B(27.9),B(29.2))])
    if n=="R2": return s.route(t,(73.55,24.0),.62,[(-9,-8),(B(38.2),B(39.3))])
    if n=="R3": return s.route(t,(73.55,24.0),.62,[(B(54.7),B(55.8)),(B(55.9),B(57.0))])
    if n=="RNT": return s.photo("rnt",t,a,"આર.એન.ટી. મેડિકલ કોલેજ, ઉદયપુર | ફોટો: SHOT_BY_NICKY",(0,25,751,575))
    if n[:3]=="CIV": return s.photo("civ"+n[3],t,a)
    if n=="BALL2": return s.BALL(t,a,b,1.3)
    if n=="ADV": return steps(ADVI,ADVT,t)
    if n=="MOB": return steps(MOBI,MOBT,t)
    return getattr(s,n)(t,a,b)
RP=np.array(rep(.9));RT=(B(66.6),B(70.0))
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/BharatSetu_Logo_MerryChristmas_SantaHat.png").convert("RGBA");L=L.crop(L.getbbox());L.thumbnail((800,640) if V else (600,480),Image.LANCZOS)
    y=330 if V else 34;e.paste(L,((W-L.width)//2,y),L);y+=L.height+(90 if V else 45);d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(56 if V else 52,0),fill=GR,anchor="mm");y+=130 if V else 105
    f=F(64 if V else 58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=170 if V else 120;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(46 if V else 42,0),fill=GR,anchor="mm");y+=80 if V else 68;d.text((W/2,y),"9326358974",font=F(76 if V else 64,0),fill=RED,anchor="mm")
    d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()
def draw(fr,part,t):
    G=t if part=="A" else AL+IN+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G);T.watermark(fr,G);T.cards(fr,LA if part=="A" else LC,t)
    if part=="C":
        for a,b in((B(81.7),END),):
            if t>=a: i=ease((t-a)/.35);T.blit(fr,RP,20-(1-i)*700,20 if not V else 430,i)
def raw(cl,f,tc,t,s,mute):
    if cl in GFX: q=scene(cl,t,s[3],s[4])
    else:
        z=s[5]*(1+.03*(t-s[3])/(s[4]-s[3]));cx=.5
        if cl=="op" and 4<=tc<=44.5: cx=.5
        hd=cl=="op" and 62<tc<64.6;q=T.fit(f,cx,.8 if hd else .5,z*1.38 if hd else z,0)
        if not V: S0.tag(q,"દૂરબીનથી દેખાતું દૃશ્ય" if 4<=tc<=44.5 else "ઓપરેશન થિયેટર") if cl=="op" else None
    if mute: q=cv2.addWeighted(q,.72,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.28,-3)
    return q
def play(S,part,sink):
    prev=None;i=0
    for s in S:
        cl,ss,sp,t0,t1,_=s;n=int(round(t1*FPS))-i;it=frames(CL[cl],ss,n,sp) if cl in CL else (None for _ in range(n))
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
        cl,ss,sp,t0,t1,_=s;tc=ss+(t-t0)*sp;f=None if cl in GFX else list(frames(CL[cl],max(0,tc),1))[-1];fr=raw(cl,f,tc,t,s,part=="A");draw(fr,part,t);o.append(fr)
    r=[cv2.resize(x,(W//3,H//3),interpolation=cv2.INTER_AREA) for x in o];n=4
    while len(r)%n: r.append(np.zeros_like(r[0]))
    cv2.imwrite(f"st{FMT}.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));sys.exit()
M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx()
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);O=AL+IN
put(vs(0,9.92),0);put(load(R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"),AL);put(vs(V0,46.35),O);put(vs(46.6,85.1),O+B(46.6))
put(fade(load("raw/dr.mp4",BA,BZ,"highpass=f=100,afftdn=nr=8:nf=-38,equalizer=f=3000:t=q:w=1.0:g=2,acompressor=threshold=-22dB:ratio=3:attack=8:release=150:makeup=2,loudnorm=I=-16:TP=-1.5"),.03,.08),O+BT)
put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
b=bed(AL,.05);k=int(.3*SR);b[:k]*=np.linspace(0,1,k)[:,None];put(fade(b,.01,.3),0);put(fade(bed(TOT-O,.05),.4,.6),O);put(S["stamp"],0,.9)
for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
HIT=[5,6,8,10,15,18,21,22]
for i,(a,_,_) in enumerate(LC): put(S["whoosh"],O+a,.9);put(S["stamp" if i in HIT else "ding"],O+a+.28,.9)
for x in ADVT[1:]+MOBT[1:]: put(S["stamp"],O+B(x),.8);put(S["ding"],O+B(x),.5)
put(S["whoosh"],O+B(81.7))
M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix{FMT}.wav"],input=M.tobytes())
out="1_YouTube_Long_Ahmedabad_Civil_Chharo_16x9.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix{FMT}.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","6M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
play(SA,"A",w)
e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
play(SC,"C",w)
for _ in range(int(5.3*FPS)): w(EC)
e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,round(TOT,2))
