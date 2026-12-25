import sys,os
from gfx import *
from repcard import rep
FMT=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=FMT=="916";T=Theme(V,"જાફરાબાદ" if V else "જાફરાબાદ, જિ. અમરેલી");W,H=T.W,T.H
AL,IN=9.8,4.3;V0=10.08
B=lambda v:v-V0
END=B(73.35);TOT=AL+IN+END+5.3
RAW={p[:-4] for p in os.listdir("raw")}
WB=np.full((H,W,3),(248,247,246),np.uint8)
for q in range(-H,W,64): cv2.line(WB,(q,H),(q+H,0),(241,240,238),18,cv2.LINE_AA)
def txt(s,f,c,st=0,sc="white"):
    w=int(tl(s,f))+60;h=int(f.size*1.9);im=Image.new("RGBA",(w,h));ImageDraw.Draw(im).text((w/2,h/2),s,font=f,fill=c,anchor="mm",stroke_width=st,stroke_fill=sc);return np.array(im)
def cen(fr,a,x,y,op=1,z=1):
    if z!=1: a=cv2.resize(a,None,fx=z,fy=z)
    T.blit(fr,a,x-a.shape[1]/2,y-a.shape[0]/2,op)
GL=txt("ગ્રાફિક્સ",F(30,0),(150,150,158))
# RBI appeal: a big note, then a red ban ring stamps on it
def note(w=760,h=360):
    im=shadowed(w,h,40,18,120,16);d=ImageDraw.Draw(im);p=40;g=(116,140,60);d.rounded_rectangle((p,p,p+w,p+h),18,fill=(226,234,190));d.rounded_rectangle((p+18,p+18,p+w-18,p+h-18),12,outline=g,width=5)
    for r in range(20,130,14): d.ellipse((p+w/2-r,p+h/2-r,p+w/2+r,p+h/2+r),outline=(190,204,140),width=3)
    d.text((p+w/2,p+h/2+8),"₹",font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",190),fill=g,anchor="mm")
    for x in(p+90,p+w-90): d.ellipse((x-34,p+h/2-34,x+34,p+h/2+34),outline=g,width=5)
    return im
NT_=np.array(note().rotate(5,Image.BICUBIC,expand=True))
def ban(r=235):
    k=3;im=Image.new("RGBA",(2*r*k+60,2*r*k+60));d=ImageDraw.Draw(im);c=r*k+30;R_=r*k;d.ellipse((c-R_,c-R_,c+R_,c+R_),outline=RED,width=38*k);q=R_*.68;d.line((c-q,c-q,c+q,c+q),fill=RED,width=36*k);return np.array(im.resize((2*r+20,2*r+20),Image.LANCZOS))
BN=ban();RT1=txt("રિઝર્વ બેંકની જાહેર અપીલ",F(76),DK);RT2=txt("નોટો ઉડાડશો નહીં!",F(120),RED);BK=np.array(emoji("🏦",210));RT3=txt("RBI પ્રેસ રિલીઝ, 2013",F(38,0),GR)
def RBI(t,t0,t1):
    u=t-t0;fr=WB.copy();i=ease(u/.35);cen(fr,BK,250,190,i);cen(fr,RT1,900,150,i);cen(fr,RT3,900,250,i);cen(fr,NT_,W/2,540,i,.96+.02*np.sin(u*3))
    k=t-B(36.1)
    if k>0: z=1+.9*(1-ease(k/.18));cen(fr,BN,W/2,540,min(1,k/.08),z)
    if k>.15: cen(fr,RT2,W/2,895,1,1+.25*(1-ease((k-.15)/.2)))
    return fr
# 84 lamps light up one after another
def lamp(on):
    im=Image.new("RGBA",(240,240));d=ImageDraw.Draw(im)
    if on:
        g=Image.new("RGBA",(240,240));ImageDraw.Draw(g).ellipse((60,20,180,150),fill=(255,190,60,150));im.alpha_composite(g.filter(ImageFilter.GaussianBlur(20)));d=ImageDraw.Draw(im);d.polygon([(120,24),(148,86),(140,118),(100,118),(92,86)],fill=(255,150,20));d.ellipse((92,72,148,126),fill=(255,150,20));d.ellipse((106,86,134,124),fill=(255,236,150))
    c=(178,84,40) if on else (150,140,134);d.pieslice((36,60,204,206),0,180,fill=c);d.ellipse((36,120,204,148),fill=tuple(min(255,x+34) for x in c));return np.array(im.resize((104,104),Image.LANCZOS))
LO,LF=lamp(1),lamp(0);DB=np.full((H,W,3),(52,24,44),np.uint8);_yy=np.linspace(1.25,.65,H)[:,None,None];DB=np.clip(DB*_yy,0,255).astype(np.uint8)
def LAMPS(t,t0,t1):
    fr=DB.copy();n=84*min(1,max(0,(t-t0-.1)/1.7))
    for i in range(84):
        r,c=divmod(i,12);x=130+c*124;y=80+r*98;T.blit(fr,LO if i<n else LF,x-52,y-52,1 if i<n else .45)
    return fr
# community building rises floor by floor (symbolic)
def bld(k):
    w=900;fh=150;im=Image.new("RGBA",(w+120,760));d=ImageDraw.Draw(im);y=720;d.rectangle((0,y,w+120,y+12),fill=(150,152,160));x=60
    for i in range(min(k,3)):
        y0=y-(i+1)*fh;d.rectangle((x,y0,x+w,y0+fh),fill=(250,238,214) if i%2==0 else (246,230,200),outline=(196,160,110),width=4);d.rectangle((x-14,y0-8,x+w+14,y0+8),fill=RED)
        for j in range(7):
            q=x+45+j*120
            if i==0 and j==3: d.rounded_rectangle((q-8,y0+34,q+98,y0+fh),10,fill=(122,72,36));d.line((q+45,y0+38,q+45,y0+fh),fill=(90,50,24),width=4)
            else: d.rectangle((q,y0+38,q+90,y0+114),fill=(150,196,226),outline="white",width=6);d.line((q+45,y0+38,q+45,y0+114),fill="white",width=5)
    if k>=4:
        y0=y-3*fh;d.rounded_rectangle((x+110,y0-118,x+w-110,y0-14),14,fill=RED);d.text((x+w/2,y0-62),"કોળી સમાજ સંકુલ, રાજુલા",font=F(52),fill="white",anchor="mm")
        for q in(x+60,x+w-60): d.line((q,y0-8,q,y0-130),fill=(110,112,120),width=7);d.polygon([(q,y0-130),(q+72,y0-106),(q,y0-82)],fill=(240,140,30))
    return np.array(im)
BL=[bld(k) for k in range(5)];BT=[B(59.2),B(60.4),B(61.7),B(63.0)]
SKY=np.zeros((H,W,3),np.uint8);_a=np.linspace(0,1,H)[:,None,None];SKY[:]=(np.array((250,226,196))*(1-_a)+np.array((250,248,246))*_a).astype(np.uint8)
def BUILD(t,t0,t1):
    fr=SKY.copy();k=sum(t>=x for x in BT);a=BL[k];X=W/2-a.shape[1]/2;Y=18
    if k and t-BT[k-1]<.25:
        q=ease((t-BT[k-1])/.25);T.blit(fr,BL[k-1],X,Y);T.blit(fr,a,X,Y-(1-q)*40,q)
    else: T.blit(fr,a,X,Y,ease((t-t0)/.3))
    return fr
MapScene.PIN=(714,909);ms=MapScene(T)
# three tall clips side by side fill the wide frame
TRI={"T1":(("708",7.0,.66,.55,1.5),("708",43.0,.86,.42,1.45),("706",.1,.72,.35,1.35)),"T2":(("709",14.5,.5,.5,1),("708",20.8,.5,.5,1),("717",0.0,.5,.4,1))}
GF=dict(MAP=ms.frame,RBI=RBI,LAMPS=LAMPS,BUILD=BUILD)
SA=[("729",0,1.9,(5.6,.75),(.5,.55,1.0),(.5,.5,1.10)),("728",1.9,3.98,(.2,1),(.45,.5,1.0),(.45,.45,1.12)),("714",3.98,5.95,(9.9,1),(.45,.5,1.0),(.5,.4,1.12)),("725",5.95,8.2,(.1,1),(.5,.5,1.0),(.5,.5,1.12)),("726",8.2,AL,(2.4,.8),(.5,.5,1.12),(.5,.5,1.0))]
SC=[("MAP",0,B(14.3)),("720",B(14.3),B(16.62),(.2,1),(.5,.45,1.12),(.5,.5,1.0)),("T1",B(16.62),B(23.95)),("716",B(23.95),B(27.2),(3.5,1),(.5,.5,1.0),(.65,.5,1.18)),
("729",B(27.2),B(30.3),(5.0,.7),(.5,.55,1.0),(.45,.45,1.12)),("714",B(30.3),B(33.85),(.2,.8),(.45,.5,1.0),(.5,.6,1.12)),("RBI",B(33.85),B(37.05)),("728",B(37.05),B(39.85),(6,1),(.45,.45,1.1),(.5,.5,1.0)),
("720",B(39.85),B(44.5),(6,1),(.5,.5,1.0),(.5,.45,1.1)),("725",B(44.5),B(47.4),(3,1),(.5,.5,1.1),(.5,.5,1.0)),("LAMPS",B(47.4),B(53.25)),
("728",B(53.25),B(56.3),(15.3,.9),(.5,.5,1.0),(.5,.45,1.15)),("722",B(56.3),B(58.4),(2.5,1),(.5,.5,1.0),(.45,.5,1.15)),("BUILD",B(58.4),B(65.95)),
("716",B(65.95),B(68.9),(8.6,1),(.5,.5,1.1),(.5,.5,1.0)),("T2",B(68.9),B(70.0)),("729",B(70.0),END,(.2,1),(.5,.5,1.0),(.5,.5,1.12))]
C=T.card
LA=[(0,3.85,C("વાદળ વગર વરસાદ!",[("જાફરાબાદમાં ",0),("ધોધમાર",1)])),(4.1,5.9,C("નોટોનો વરસાદ!",[("પાણીનો ",0),("નહીં",1)])),(6.1,8.1,C("જલસો કોના માટે?",[("જવાબ ",0),("વીડિયોમાં",1)])),(8.3,AL+1,C("પૂરો અહેવાલ",[("જવાબ માટે ",0),("જુઓ",1)]))]
LC=[(.4,B(14.2),C("જાફરાબાદ",[("જિ. ",0),("અમરેલી",1)])),(B(14.5),B(16.55),C("હકડેઠઠ મેદની!",[("ભવ્ય ",0),("લોકડાયરો",1)])),(B(24.2),B(27.1),C("રમઝટ બોલી ગઈ!",[("સૂર ",0),("છેડાયા",1)])),
(B(28.2),B(31.1),C("પૈસાનો વરસાદ!",[("રાત્રિના ",0),("ડાયરામાં",1)])),(B(31.3),B(33.75),C("નોટોની જાજમ!",[("મંચ પર ",0),("જાણે",1)])),(B(38.2),B(39.75),C("અપીલ સાંભળે કોણ?",[("ડાયરો ",0),("જામે ત્યારે!",1)])),
(B(48.0),B(53.1),C("બ્રહ્મ ચોર્યાસી",[("ભૂદેવો અને સાધુ-સંતો ",1),("બહોળી સંખ્યામાં",0)])),(B(53.6),B(56.2),C("જલસો કોના માટે?",[("હવે ",0),("મૂળ સવાલ",1)])),(B(56.5),B(58.3),C("સમાજ માટે!",[("જવાબ ",0),("છે",1)])),
(B(58.7),B(62.0),C("માતૃશ્રી મીરામાં એજ્યુકેશન ટ્રસ્ટ",[("લોકડાયરાના ",0),("આયોજક",1)])),(B(62.2),B(65.85),C("નૂતન બિલ્ડિંગના લાભાર્થે",[("કોળી સમાજ સંકુલ, ",0),("રાજુલા",1)])),
(B(66.2),B(68.8),C("આવો વરસાદ થયો છે?",[("તમારા ગામના ",0),("ડાયરામાં",1)])),(B(68.95),B(69.95),C("કોમેન્ટમાં લખજો",[("તમારો ",0),("જવાબ",1)]))]
ST=[States(T,names(T,"ડાયરાના કલાકારો",[("બ્રિજરાજ ગઢવી","લોકસાહિત્યકાર"),("ઉર્વશીબેન રાદડિયા","લોકગાયિકા"),("રાહુલ સાંખટ","લોકસાહિત્યકાર")]),[B(16.8),B(18.3),B(20.15),B(22.75)],B(23.9)),
States(T,names(T,"ડાયરામાં હાજર રહ્યા",[("કૌશિકભાઈ વેકરીયા","રાજ્યમંત્રી, ધારાસભ્ય અમરેલી"),("મહેશભાઈ કસવાલા","ધારાસભ્ય, સાવરકુંડલા"),("અન્ય આગેવાનો","રાજકીય અને સામાજિક")]),[B(40.0),B(40.7),B(42.9),B(44.6)],B(47.3))]
RP=np.array(rep(1.0));RT=B(70.05)
def place():
    f,g=F(150 if V else 112),F(46 if V else 38,0);a,b="જાફરાબાદ","જિ. અમરેલી"
    while V and tl(a,f)>560: f=F(f.size-4)
    w=int(max(tl(a,f),tl(b,g)))+70;h=270 if V else 220;im=shadowed(w,h,30,24);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),24,fill="white");d.rounded_rectangle((30,30,48,30+h),9,fill=RED)
    d.text((30+w/2+6,30+h*.41),a,font=f,fill=RED,anchor="mm");d.text((30+w/2+6,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
PL_=place()
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/BharatSetu_Logo_MerryChristmas_SantaHat.png").convert("RGBA");L=L.crop(L.getbbox());L.thumbnail((600,470),Image.LANCZOS)
    y=40;e.paste(L,((W-L.width)//2,y),L);y+=L.height+45;d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=105
    f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=68;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm")
    d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()
def draw(fr,part,t):
    G_=t if part=="A" else AL+IN+t;T.blit(fr,T.ov,0,0);T.logo(fr,G_)
    if part=="A": T.blit(fr,PL_,10,10)
    k=None if part=="A" else next((s[0] for s in SC if s[1]<=t<s[2]),None)
    if k in("RBI","LAMPS","BUILD"): T.blit(fr,GL,10,H-T.bh-62)
    if k!="MAP": T.watermark(fr,G_)
    T.cards(fr,LA if part=="A" else LC,t)
    if part=="C":
        for s in ST: s.draw(fr,t)
        if t>=RT: i=ease((t-RT)/.35);T.blit(fr,RP,(W-RP.shape[1])//2-(1-i)*900,H-T.bh-RP.shape[0]-22,i)
def tri(fs,t,s):
    u=(t-s[1])/(s[2]-s[1]);o=[]
    for (n,_,cy,cx,z0),f in zip(TRI[s[0]],fs):
        h,w=f.shape[:2];z=z0+.06*u;ch=w/ (636/H)/z;cw=w/z
        if ch>h: ch=h/z;cw=ch*636/H
        x=np.clip(cx*w-cw/2,0,w-cw);y=np.clip(cy*h-ch/2,0,h-ch);M=np.float32([[636/cw,0,-x*636/cw],[0,H/ch,-y*H/ch]]);q=cv2.warpAffine(f,M,(636,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);o.append(cv2.addWeighted(q,1.35,cv2.GaussianBlur(q,(0,0),3),-.35,0))
    g=np.full((H,6,3),255,np.uint8);return np.hstack([o[0],g,o[1],g,o[2]])
def raw(s,f,t,mute):
    k,t0,t1=s[:3];u=min(1,max(0,(t-t0)/(t1-t0)))
    if k in GF: return GF[k](t,t0,t1)
    if k in TRI: return tri(f,t,s)
    a,b=s[4],s[5];q=[a[i]+(b[i]-a[i])*u for i in range(3)];return T.fit(f,*q,0)
def src(s,off,n):
    if s[0] in TRI: return zip(*[frames(f"raw/{c}.mp4",a+off*.62,n,.62) for c,a,*_ in TRI[s[0]]])
    if s[0] in GF: return (None for _ in range(n))
    return frames(f"raw/{s[0]}.mp4",s[3][0]+off*s[3][1],n,s[3][1])
def play(S,part,sink):
    prev=None;i=0
    for s in S:
        n=int(round(s[2]*FPS))-i
        for j,f in enumerate(src(s,0,n)):
            t=i/FPS;fr=raw(s,f,max(t,s[1]),part=="A")
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            keep=fr.copy() if j>=n-1 else None;draw(fr,part,t);sink(fr);i+=1
            if keep is not None: last=keep
        prev=last
if STILL:
    o=[]
    if STILL==[-1]: STILL=[(s[1]+s[2])/2 for s in SA]+[AL+IN+s[1]+(s[2]-s[1])*.7 for s in SC]+[AL+IN+END+1]
    for x in STILL:
        part,t=("A",x) if x<AL else ("C",x-AL-IN)
        if part=="C" and t>=END: o.append(EC);continue
        for s in(SA if part=="A" else SC):
            if s[1]<=t<s[2]: break
        f=list(src(s,t-s[1],1))[-1];fr=raw(s,f,t,part=="A");draw(fr,part,t);o.append(fr)
    k=3;r=[cv2.resize(x,(W//k,H//k),interpolation=cv2.INTER_AREA) for x in o];n=4
    while len(r)%n: r.append(np.zeros_like(r[0]))
    cv2.imwrite(f"st{FMT}.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));sys.exit()
S=sfx();O=AL+IN
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
def dayro(a,b): return load("dayro.wav",a,b)
MG=.24
def audio():
    M=np.zeros((int(TOT*SR)+SR,2),np.float32)
    def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
    vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)])
    put(vs(0,9.7),0);put(vs(V0,73.3),O);put(load(R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"),AL)
    put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
    put(fade(dayro(0,AL),.02,.3),0,MG);put(fade(dayro(2,2+TOT-O),.4,.8),O,MG);put(S["stamp"],0,.9)
    for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28,.8)
    for a,_,_ in LC: put(S["whoosh"],O+a);put(S["ding"],O+a+.28,.8)
    put(S["stamp"],O+.8,.8);put(S["stamp"],O+B(36.1),1.6);put(S["stamp"],O+B(4.1)+V0*0,0)
    for s in ST:
        put(S["whoosh"],O+s.times[0])
        for x in s.times[1:]: put(S["ding"],O+x,.6);put(S["stamp"],O+x,.6)
    for i in range(12): put(S["ding"],O+B(47.5)+i*.14,.08+.02*i)
    for x in BT: put(S["stamp"],O+x,1.1)
    put(S["whoosh"],O+RT);put(S["ding"],O+RT+.28)
    M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix169.wav"],input=M.tobytes())
if __name__=="__main__" and not V:
    audio();print("TOT",round(TOT,2),"END",round(END,2),flush=True)
    if os.environ.get("AUD"): sys.exit()
    ENC=lambda o:subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","6M","-bufsize","10M","-pix_fmt","yuv420p",o],stdin=subprocess.PIPE)
    e=ENC("vid.mp4");w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
    play(SA,"A",w)
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
    play(SC,"C",w)
    for _ in range(int(5.3*FPS)): w(EC)
    e.stdin.close();e.wait()
    subprocess.run("ffmpeg -v error -y -i vid.mp4 -i mix169.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart 1_YouTube_Long_Jafrabad_Lokdayro_16x9.mp4",shell=True);print("done")
