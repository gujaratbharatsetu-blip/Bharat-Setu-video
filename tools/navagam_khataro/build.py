import sys,os
from gfx import *
from repcard import rep
FMT=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=FMT=="916";T=Theme(V,"આણંદપર નવાગામ" if V else "આણંદપર નવાગામ, રાજકોટ");W,H=T.W,T.H
AL,IN=8.7,4.3;V0=9.1;B=lambda v:v-V0
END=B(75.35);TOT=AL+IN+END+5.3;GFX=("MAP","STA","OLD")
CYT=[0,1,2.5,3.5,4,5,5.5,6,7,8,9,9.5,10,11,11.2,12.6,14.5,15.5,16.5,17,18.5,19,21,21.5,24,27.3]
CYV=[.60,.55,.52,.44,.36,.32,.42,.50,.62,.66,.62,.56,.60,.70,.78,.78,.60,.66,.64,.57,.56,.63,.66,.57,.60,.56]
RX=[18.9+.2*k for k in range(1,12)];RPX=[x/478 for x in(440,347,290,268,240,218,203,212,228,280,375)];RPY=[(345+y)/850 for y in(80,103,125,125,145,155,163,180,180,155,125)]
def view169(f,tc,z,mute):
    """upright phone clip on a wide frame: a big sharp panel, soft blurred fill at the sides"""
    h,w=f.shape[:2];ph=H-T.bh;pw=1364;cw=w/z;ch=cw*ph/pw;cy=np.interp(tc,CYT,CYV)*h;x=(w-cw)/2;y=np.clip(cy-ch/2,0,h-ch)
    k=cv2.resize(f[int(h*.25):int(h*.7)],(240,135),interpolation=cv2.INTER_AREA);bg=cv2.resize(cv2.GaussianBlur(k,(0,0),6),(W,H),interpolation=cv2.INTER_CUBIC);bg=cv2.addWeighted(bg,.6,bg,0,0)
    s=pw/cw;q=cv2.warpAffine(f,np.float32([[s,0,-x*s],[0,s,-y*s]]),(pw,ph),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);q=cv2.addWeighted(q,1.5,cv2.GaussianBlur(q,(0,0),3),-.5,0)
    X=(W-pw)//2;cv2.rectangle(bg,(X-7,0),(X+pw+6,ph),(255,255,255),-1);bg[:ph,X:X+pw]=q
    if mute: bg=cv2.addWeighted(bg,.55,cv2.cvtColor(cv2.cvtColor(bg,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.45,-4)
    return bg,lambda u,v:(X+(u*w-x)*s,(v*h-y)*s,s)
def foot(f,tc,z,mute):
    if not V: return view169(f,tc,z,mute)
    h,w=f.shape[:2];q=T.fit(f,.5,.5,z,mute);ch=h/z;cw=min(ch*W/H,w/z);ch=cw*H/W;s=W/cw;return q,lambda u,v:((u*w-(w-cw)/2)*s,(v*h-(h-ch)/2)*s,s)
def ring(fr,mp,tc,t):
    u=np.interp(tc,RX,RPX);v=np.interp(tc,RX,RPY);x,y,s=mp(u,v);r=int(38*s*(1+.06*np.sin(t*8)))
    cv2.circle(fr,(int(x),int(y)),r,(255,255,255),14,cv2.LINE_AA);cv2.circle(fr,(int(x),int(y)),r,(30,16,215),9,cv2.LINE_AA)
# (clip, source start, speed, t0, t1, zoom)
SA=[("trk",1.35,.72,0,3.1,1.0),("trk",22.75,.42,3.1,6.55,1.0),("trk",2.75,.38,6.55,AL,1.06)]
SC=[("MAP",0,1,0,B(13.25),1),("trk",7.35,.75,B(13.25),B(15.05),1),("trk",1.0,.8,B(15.05),B(17.12),1),("trk",24.6,.7,B(17.12),B(18.2),1.25),("trk",2.75,.38,B(18.2),B(20.55),1),
("trk",4.45,.45,B(20.55),B(23.4),1),("trk",19.15,.62,B(23.4),B(25.9),1),("trk",16.2,.5,B(25.9),B(29.85),1),("trk",22.75,.45,B(29.85),B(33.42),1),("trk",11.4,.55,B(33.42),B(35.35),1),("trk",6.35,.45,B(35.35),B(37.2),1),
("STA",0,1,B(37.2),B(45.95),1),("OLD",0,1,B(45.95),B(55.25),1),("trk",24.9,.38,B(55.25),B(61.2),1),("trk",9.35,.38,B(61.2),B(64.0),1),("trk",17.05,.6,B(64.0),B(66.45),1.12),("trk",1.5,.55,B(66.45),B(68.45),1),("trk",16.75,.5,B(68.45),B(71.2),1),("trk",25.0,.55,B(71.2),END,1)]
C=T.card
LA=[(0,1.42,C("ખટારો ગટરમાં!",[("રસ્તો છોડીને ",0),("ક્યાં પહોંચ્યો?",1)])),(1.52,3.2,C("કે ગટર રસ્તા પર?",[("કોણ ",0),("કોની પાસે આવ્યું?",1)])),(3.4,6.5,C("ખટારા પહેલાં...",[("આ ગટરમાં ",0),("કોઈક પડ્યું હતું!",1)])),(6.6,7.3,C("કોણ?",[("જવાબ ",0),("ચોંકાવશે",1)])),(7.42,AL+1,C("પૂરો અહેવાલ",[("જવાબ માટે ",0),("જુઓ",1)]))]
LC=[(.15,B(11.35),C("આણંદપર નવાગામ",[("તાલુકો અને જિલ્લો ",0),("રાજકોટ",1)])),(B(11.6),B(13.2),C("પટેલ વિહાર નજીક",[("રાજકોટ-અમદાવાદ ",0),("હાઈવે",1)])),(B(13.5),B(16.9),C("સીધો ગટરમાં!",[("રસ્તો છોડીને ",0),("ખટારો પલટ્યો",1)])),
(B(17.15),B(18.1),C("પૈડાં હવામાં!",[("ને ખટારો ",0),("ગટરમાં",1)])),(B(18.4),B(20.4),C("કેબિન ક્યાં?",[("કચરાના ",0),("ઢગલા પાસે",1)])),(B(20.75),B(25.7),C("ખભે બોરીઓ!",[("કચરા વચ્ચેથી ",0),("કાઢ્યો રસ્તો",1)])),
(B(30.1),B(33.2),C("નારા દીવાલ પર!",[("અને કચરો ",0),("ગટરમાં",1)])),(B(33.6),B(35.3),C("ક્યાંક પાળી...",[("ગટરની ધારે ",0),("સિમેન્ટની પાળી",1)])),(B(35.5),B(37.1),C("ક્યાંક ખુલ્લો ઢાળ!",[("ન પાળી, ",0),("ન આડશ",1)])),
(B(55.5),B(58.65),C("કારણ? ઈજા?",[("ખટારો ",0),("કેમ પલટ્યો?",1)])),(B(58.85),B(61.1),C("માહિતી બાકી",[("સત્તાવાર માહિતી ",0),("હજી મળી નથી",1)])),(B(61.35),B(63.9),C("પહેલાં કોણ પડ્યું?",[("ખટારા પહેલાં ",0),("આ ગટરમાં",1)])),
(B(65.0),B(66.4),C("આપણી વ્યવસ્થા!",[("ગટરમાં ",0),("સૌથી પહેલાં પડી",1)])),(B(66.6),B(68.35),C("ખટારાને ક્રેન કાઢશે",[("પણ ",0),("વ્યવસ્થાનું શું?",1)])),(B(68.55),B(70.05),C("વ્યવસ્થાને કોણ?",[("કોઈ ",0),("ક્રેન છે ખરી?",1)])),(B(70.15),B(71.15),C("કોમેન્ટમાં લખજો",[("તમારો ",0),("જવાબ શું?",1)]))]
def pair(title,items):
    w,h=(980,440) if V else (1240,290);out=[]
    for k in range(3):
        im,d,p=base(w,h);d.text((p+w/2,p+(54 if V else 40)),title,font=F(56 if V else 46),fill=DK,anchor="mm")
        for i,(e,a) in enumerate(items):
            x=p+w*(1+2*i)/4;g=emoji(e if i<k else "❓",160 if V else 104);im.alpha_composite(g,(int(x-g.width/2),p+(120 if V else 80)))
            if i<k: d.text((x,p+h-(66 if V else 46)),a,font=F(58 if V else 48),fill=RED,anchor="mm")
        d.line((p+w/2,p+(112 if V else 80),p+w/2,p+h-30),fill=(214,215,220),width=4);out.append(im)
    return out
ST=[States(T,pair("આ ગટર છે કે કચરાપેટી?",[("💧","પાણી: ઓછું"),("🗑️","કચરો: વધારે!")]),[B(26.1),B(27.85),B(28.75)],B(29.8))]
MapScene.PIN=(589,593);ms=MapScene(T)
def soft(dark):
    f=list(frames("raw/t60.mp4",7.7,1))[0];k=cv2.resize(f[250:520],(240,135),interpolation=cv2.INTER_AREA);g=cv2.cvtColor(cv2.cvtColor(k,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR);b=cv2.resize(cv2.GaussianBlur(g,(0,0),3),(W,H),interpolation=cv2.INTER_CUBIC)
    return cv2.addWeighted(b,.28,np.full_like(b,255),.72 if not dark else 0,0) if not dark else cv2.addWeighted(b,.22,np.full_like(b,60),.25,0)
SB,OB=soft(0),soft(1)
def stat(a,b):
    im=Image.new("RGBA",(W,H));d=ImageDraw.Draw(im);t=lambda y,s,f,c:d.text((W/2,y),s,font=f,fill=c,anchor="mm")
    t(120,"રાજકોટ અને આસપાસ, એક વર્ષ",F(62),DK);t(205,"ઓગસ્ટ 2025 થી જુલાઈ 2026",F(44,0),GR)
    for x,n,l,e in((W*.29,a,"અકસ્માત","🚧"),(W*.71,b,"લોકોનાં મોત",None)):
        c,_,p=base(700,560);im.alpha_composite(c,(int(x-380),270));d=ImageDraw.Draw(im);d.rounded_rectangle((x-350,300,x+350,318),9,fill=RED);d.text((x,560),"?" if n is None else str(n),font=F(300),fill=RED if n is not None else (205,206,211),anchor="mm");d.text((x,775),l,font=F(76),fill=DK,anchor="mm")
    t(945,"સ્ત્રોત: ગુજરાત ફર્સ્ટ, ઓગસ્ટ 2026",F(38,0),GR);return np.array(im)
SS={}
def STA(t,t0):
    v=t+V0;fr=SB.copy();a=int(470*ease((v-41.0)/1.0)) if v>41.0 else None;b=int(158*ease((v-43.4)/.9)) if v>43.4 else None
    if (a,b) not in SS: SS.clear();SS[(a,b)]=stat(a,b)
    T.blit(fr,SS[(a,b)],0,0);return fr
def old(k):
    im=Image.new("RGBA",(W,H));d=ImageDraw.Draw(im);t=lambda y,s,f,c="white":d.text((W/2,y),s,font=f,fill=c,anchor="mm")
    t(210,"25 ફેબ્રુઆરી 2025",F(66),(225,225,230))
    if k>0: t(330,"માલિયાસણ, રાજકોટ-અમદાવાદ હાઈવે",F(60,0),(205,205,212))
    if k>1: t(530,"6 લોકોનાં મોત",F(170))
    if k>2: d.line((W/2-300,670,W/2+300,670),fill=(150,150,158),width=3);t(760,"મોટા ભાગના આ જ",F(60,0),(215,215,220));t(860,"નવાગામ આણંદપરના હતા",F(84))
    t(970,"સ્ત્રોત: ETV Bharat",F(36,0),(170,170,178));return np.array(im)
OI=[old(k) for k in range(4)];OT=[45.95,47.65,49.7,51.8]
def OLD(t,t0):
    fr=OB.copy();v=t+V0;k=max(i for i,x in enumerate(OT) if v>=x-.03);o=ease((v-OT[k])/.6)
    if k and o<1: T.blit(fr,OI[k-1],0,0)
    T.blit(fr,OI[k],0,0,o);return fr
RP=np.array(rep(1.0));RT=B(71.35)
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/BharatSetu_Logo_MerryChristmas_SantaHat.png").convert("RGBA");L=L.crop(L.getbbox());L.thumbnail((800,640) if V else (600,480),Image.LANCZOS)
    y=330 if V else 34;e.paste(L,((W-L.width)//2,y),L);y+=L.height+(90 if V else 45);d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(56 if V else 52,0),fill=GR,anchor="mm");y+=130 if V else 105
    f=F(64 if V else 58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=170 if V else 120;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(46 if V else 42,0),fill=GR,anchor="mm");y+=80 if V else 68;d.text((W/2,y),"9326358974",font=F(76 if V else 64,0),fill=RED,anchor="mm")
    d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()
def draw(fr,part,t):
    G=t if part=="A" else AL+IN+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G);v=t+V0
    if not(part=="C" and (t<SC[0][4] or 37.2<=v<55.25)): T.watermark(fr,G)
    T.cards(fr,LA if part=="A" else LC,t)
    if part=="C":
        for s in ST: s.draw(fr,t)
        if t>=RT:
            i=ease((t-RT)/.35)
            if V: T.blit(fr,RP,20-(1-i)*700,430,i)
            else: T.blit(fr,RP,(W-RP.shape[1])//2-(1-i)*900,H-T.bh-RP.shape[0]-22,i)
def raw(cl,f,tc,t,s,mute):
    if cl=="MAP": return ms.frame(t,s[3],s[4])
    if cl=="STA": return STA(t,s[3])
    if cl=="OLD": return OLD(t,s[3])
    q,mp=foot(f,tc,s[5]*(1+.035*(t-s[3])/(s[4]-s[3])),mute)
    if 19.1<=tc<=21.05 and not mute: ring(q,mp,tc,t)
    return q
def play(S,part,sink):
    prev=None;i=0
    for s in S:
        cl,ss,sp,t0,t1,_=s;n=int(round(t1*FPS))-i;it=frames("raw/t60.mp4",ss,n,sp) if cl not in GFX else (None for _ in range(n))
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
        cl,ss,sp,t0,t1,_=s;tc=ss+(t-t0)*sp;f=None if cl in GFX else list(frames("raw/t60.mp4",max(0,tc-.02),1))[-1];fr=raw(cl,f,tc,t,s,part=="A");draw(fr,part,t);o.append(fr)
    k=3;r=[cv2.resize(x,(W//k,H//k),interpolation=cv2.INTER_AREA) for x in o];n=6 if V else 4
    while len(r)%n: r.append(np.zeros_like(r[0]))
    cv2.imwrite(f"st{FMT}.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));sys.exit()
M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx()
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);O=AL+IN
put(vs(0,8.62),0);put(load(R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"),AL);put(vs(V0-.03,75.3),O-.03)
put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
b=bed(AL,.05);k=int(.3*SR);b[:k]*=np.linspace(0,1,k)[:,None];put(fade(b,.01,.3),0);put(fade(bed(TOT-O,.05),.4,.6),O);put(S["stamp"],0,.9)
for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
for i,(a,_,_) in enumerate(LC): put(S["whoosh"],O+a);put(S["stamp" if i in(2,3,8,12) else "ding"],O+a+.28,.9)
for s in ST:
    put(S["whoosh"],O+s.times[0])
    for x in s.times[1:]: put(S["stamp"],O+x);put(S["ding"],O+x,.5)
put(S["stamp"],O+B(41.0),.8);put(S["stamp"],O+B(43.4),.8);put(S["whoosh"],O+RT)
M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix{FMT}.wav"],input=M.tobytes())
out="1_YouTube_Long_Navagam_Khataro_16x9.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix{FMT}.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","6M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
play(SA,"A",w)
e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
play(SC,"C",w)
for _ in range(int(5.3*FPS)): w(EC)
e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,round(TOT,2))
