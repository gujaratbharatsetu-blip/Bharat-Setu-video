import sys
from gfx import *
from repcard import rep
STILL=[float(x) for x in sys.argv[1:]];T=Theme(False,"કરમદિયા-બગદાણા માર્ગ, તા. મહુવા, જિ. ભાવનગર");W,H=T.W,T.H
AL,IN=7.72,4.3;V0=7.9;B=lambda v:v-V0;END=B(65.15);TOT=AL+IN+END+5.3;C=T.card
IMG={n:cv2.imread(n+".png") for n in("pl_hide","pl_show","glass","front","bike")}
# scenes: ("S",left,right,t0,t1) split screen, ("F",one,None,..) full; element=(name,start,speed,cx,cy,zoom)
i_=lambda n,cx,cy,z=1.,d=.02:(n,None,d,cx,cy,z);v_=lambda n,a,s,cx,cy,z=1.:(n,a,s,cx,cy,z)
SA=[("S",i_("glass",.5,.42),v_("car",.95,.9,.5,.0),0,2.05),("S",v_("bik",1.2,.9,.6,.45),v_("car",7.7,.55,.6,.62),2.05,4.95),("S",i_("pl_hide",.6,.3),i_("pl_hide",.62,.655,2.2,.05),4.95,AL)]
SC=[("M",0,0,0,B(9.95)),("F",v_("rod",.05,.8,.5,.5),None,B(9.95),B(13.1)),("S",v_("tor",.2,.7,.5,.1),v_("bik",1.2,.6,.6,.45),B(13.1),B(17.4)),("S",v_("bik",2.4,.8,.6,.45),v_("tor",1.4,.8,.5,.1),B(17.4),B(18.95)),
("S",v_("car",2.9,.7,.5,.05),i_("glass",.5,.42),B(18.95),B(23.8)),("S",i_("bike",.7,.4,1.,.02),v_("car",7.6,.55,.6,.62),B(23.8),B(27.3)),("S",v_("bik",1.2,.9,.6,.45),i_("bike",.7,.36,1.7,.05),B(27.3),B(28.75)),
("S",v_("car",7.6,.55,.6,.62),i_("front",.6,.62,1.3,.04),B(28.75),B(30.6)),("S",i_("glass",.4,.36,1.7,.05),i_("glass",.5,.42),B(30.6),B(31.8)),("G",v_("bik",1.2,.75,.6,.45),v_("tor",.2,.7,.5,.1),B(31.8),B(36.1)),
("S",v_("car",.95,.75,.5,.0),i_("front",.6,.62,1.,.03),B(36.1),B(39.75)),("S",v_("car",3.0,.8,.5,.05),i_("pl_hide",.6,.3),B(39.75),B(44.0)),("S",i_("pl_hide",.6,.3),i_("pl_hide",.62,.655,2.2,.03),B(44.0),B(46.65)),("S",i_("pl_show",.6,.3),i_("pl_show",.55,.655,2.4,.05),B(46.65),B(48.0)),
("F",v_("pol",.5,1.,.5,.5),None,B(48.0),B(51.25)),("S",v_("car",.95,.8,.5,.0),i_("pl_show",.6,.3),B(51.25),B(53.2)),("F",v_("pow",1,1.,.5,.5),None,B(53.2),B(55.7)),("F",v_("rod",.75,.85,.5,.5),None,B(55.7),B(57.75)),("S",i_("bike",.7,.4,1.,.02),i_("glass",.5,.42),B(57.75),B(61.1)),("F",v_("pol",4.4,1.,.5,.5),None,B(61.1),END)]
LA=[(0,2.0,C("ડ્રાઈવર ક્યાં છે?",[("કાર અહીં છે, ",0),("ચાલક ગાયબ!",1)])),(2.15,4.85,C("અઢાર વર્ષનો યુવાન!",[("અડફેટે લીધો ",0),("અને ભાગી ગયો",1)])),(5.05,AL+1,C("કયા જિલ્લાની કાર?",[("નંબર પ્લેટનો જવાબ: ",0),("જુઓ પૂરો અહેવાલ",1)]))]
LC=[(.15,B(9.8),C("મહુવા",[("જિલ્લો ",0),("ભાવનગર",1)])),(B(10.1),B(11.6),C("કરમદિયા-બગદાણા માર્ગ",[("અહીં થયો ",0),("અકસ્માત",1)])),(B(11.7),B(13.0),C("23 ડિસેમ્બર, રાત",[("ગમખ્વાર ",0),("અકસ્માત",1)])),
(B(13.35),B(18.85),C("જનકસિંહ ગોહિલ",[("ઉંમર 18 વર્ષ, ",0),("ગામ સેવડીવદર",1)])),(B(20.3),B(23.7),C("રોંગ સાઈડમાંથી કાર!",[("મળતી માહિતી મુજબ, ",0),("બાઈકને અડફેટે લીધી",1)])),(B(24.0),B(27.2),C("ભયાનક ટક્કર",[("દ્રશ્યો જ ",0),("કહે છે",1)])),
(B(27.4),B(28.7),C("બાઈકનો કચ્ચરઘાણ",[("ઘટનાસ્થળનાં ",0),("દ્રશ્યો",1)])),(B(28.85),B(31.7),C("કાર આગળથી તૂટેલી",[("કાચ પણ ",0),("તૂટેલો",1)])),(B(32.0),B(33.95),C("ગંભીર ઈજાઓ",[("જનકસિંહને ",0),("સારવારમાં ખસેડાયા",1)])),(B(34.1),B(36.0),C("સારવાર દરમિયાન મોત",[("જનકસિંહ ગોહિલ, ",0),("18 વર્ષ",1)])),
(B(36.3),B(39.65),C("કારચાલક ફરાર!",[("મદદને બદલે ",0),("કાર મૂકીને ભાગ્યો",1)])),(B(39.85),B(43.9),C("વાહ રે હિંમત!",[("રોંગ સાઈડમાં આવવાની હતી, ",0),("ઊભા રહેવાની નહીં",1)])),(B(44.2),B(46.55),C("કયા જિલ્લાની કાર?",[("હવે સવાલનો ",0),("જવાબ",1)])),(B(46.75),B(47.95),C("ખેડા જિલ્લો!",[("નંબર પ્લેટ ",0),("GJ-07",1)])),
(B(48.2),B(51.15),C("બગદાણા પોલીસ",[("ફરિયાદ નોંધવાની ",0),("કાર્યવાહી",1)])),(B(51.45),B(53.1),C("કાર મળી, નંબર મળ્યો",[("પણ ",0),("ચાલક ક્યાં?",1)])),(B(53.35),B(55.6),C("ક્યારે પકડાશે?",[("કારચાલક ",0),("કાયદાના હાથમાં",1)])),(B(55.85),B(59.7),C("રોંગ સાઈડનો ત્રાસ!",[("હજી કેટલા ઘરના ",0),("દીવા ઓલવશે?",1)])),(B(59.9),B(61.05),C("તમે શું કહો છો?",[("કોમેન્ટમાં ",0),("જવાબ આપો",1)]))]
MapScene.PIN=(833,810);ms=MapScene(T);RP=np.array(rep(1.05))
def lab(t):
    f=F(32,0);w=int(tl(t,f))+40;l=Image.new("RGBA",(w,60));d=ImageDraw.Draw(l);d.rounded_rectangle((0,0,w-1,59),10,fill=(30,30,36,215));d.text((w/2,33),t,font=f,fill="white",anchor="mm");return np.array(l)
FL=lab("ફાઈલ ફૂટેજ: બગદાણા વિસ્તાર")
def place():
    f,g=F(118),F(36,0);a,b="મહુવા","કરમદિયા-બગદાણા માર્ગ, જિ. ભાવનગર";w=int(max(tl(a,f),tl(b,g)))+70;im,d,p=base(w,226);d.text((p+w/2,p+88),a,font=f,fill=RED,anchor="mm");d.text((p+w/2,p+188),b,font=g,fill=DK,anchor="mm");return np.array(im)
PL=place()
LG=(255*(np.arange(256)/255)**.6).astype(np.uint8)
def pan(src,w,h,cx,cy,z):
    H0,W0=src.shape[:2];ar=w/h;ch=H0/z;cw=ch*ar
    if cw>W0/z: cw=W0/z;ch=cw/ar
    x=np.clip(cx*W0-cw/2,0,W0-cw);y=np.clip(cy*H0-ch/2,0,H0-ch);q=cv2.warpAffine(src,np.float32([[w/cw,0,-x*w/cw],[0,h/ch,-y*h/ch]]),(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    return cv2.addWeighted(q,1.35,cv2.GaussianBlur(q,(0,0),3),-.35,0)
def el(e,f,w,u):
    n,a,s,cx,cy,z=e
    if n=='car' and a is not None and 2.8<a<6: f=cv2.LUT(f,LG)
    return pan(IMG[n],w,H,cx,cy,z*(1+s*u)) if a is None else pan(f,w,H,cx,cy,z)
def raw(s,fs,u,t):
    k=s[0]
    if k=="M": return ms.frame(t,s[3],s[4])
    if k=="F": return el(s[1],fs[0],W,u).copy()
    fr=np.full((H,W,3),255,np.uint8);w=W//2-5;fr[:,:w]=el(s[1],fs[0],w,u);fr[:,-w:]=el(s[2],fs[1],w,u)
    if k=="G": fr=cv2.addWeighted(fr,.3,cv2.cvtColor(cv2.cvtColor(fr,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.6,0)
    return fr
def its(s,n,off=0):
    o=[]
    for e in(s[1],s[2]):
        o.append(frames(f"raw/{e[0]}.mp4",max(0,e[1]+off*e[2]),n,e[2]) if s[0]!="M" and e and e[1] is not None else (None for _ in range(n)))
    return o
def draw(fr,s,part,t):
    T.blit(fr,T.ov,0,0);G=t if part=="A" else AL+IN+t
    if s[0]!="M" and not(s[0]=="F" and s[1][0] in("rod","ro2")): T.watermark(fr,G)
    if s[0]=="F" and s[1][0] in("rod","ro2"): T.blit(fr,FL,40,40)
    if part=="A": T.blit(fr,PL,10,6)
    T.cards(fr,LA if part=="A" else LC,t)
    if part=="C" and t>B(61.25): i=ease((t-B(61.25))/.35);T.blit(fr,RP,(W-RP.shape[1])//2+(1-i)*700,H-T.bh-RP.shape[0]-16,i)
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((560,425),Image.LANCZOS);y=50;e.paste(L,((W-L.width)//2,y),L);y+=L.height+45
    d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=105;f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=68;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm");d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()
if __name__=="__main__":
    if STILL:
        o=[]
        for x in STILL:
            part,t=("A",x) if x<AL else ("C",x-AL-IN)
            if t>=END: o.append(EC);continue
            for s in(SA if part=="A" else SC):
                if s[3]<=t<s[4]: break
            fs=[list(i)[-1] for i in its(s,2,t-s[3])];fr=raw(s,fs,t-s[3],t);draw(fr,s,part,t);o.append(fr)
        r=[cv2.resize(x,(W//3,H//3),interpolation=cv2.INTER_AREA) for x in o]
        while len(r)%3: r.append(np.zeros_like(r[0]))
        cv2.imwrite("st.jpg",np.vstack([np.hstack(r[i:i+3]) for i in range(0,len(r),3)]));sys.exit()
    M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx()
    def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
    def fade(x,a=.01,b=.04):
        x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
    vo=load("voice.wav");O=AL+IN;put(fade(vo[:int(7.64*SR)]),0);RI=R+"assets/brand/BharatSetu_RedIntro_16x9.mp4";put(load(RI),AL);put(fade(vo[int((V0-.03)*SR):int(65.12*SR)]),O-.03)
    put(load(R+"assets/brand/closing_voice.wav"),O+END+.1,1.9);put(S["ding"],O+END+1.2,.6)
    put(fade(bed(AL,.05),.3,.3),0);put(fade(bed(TOT-O,.05),.4,.6),O);put(S["stamp"],0,.9)
    for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
    for i,(a,_,_) in enumerate(LC): put(S["whoosh"],O+a);put(S["stamp" if i in(4,5,6,9,10,13,16,17) else "ding"],O+a+.28,.5 if i==9 else 1)
    put(S["whoosh"],O+B(61.25));put(S["ding"],O+B(61.5))
    M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix.wav"],input=M.tobytes())
    out="1_YouTube_Long_Mahuva_Akasmat.mp4"
    e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i","mix.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","8M","-bufsize","12M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
    w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
    def play(SS,part):
        prev=None;i=0
        for s in SS:
            n=int(round(s[4]*FPS))-i
            for j,fs in enumerate(zip(*its(s,n))):
                t=i/FPS;fr=raw(s,fs,j/FPS,t)
                if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
                if j>=n-1: last=fr.copy()
                draw(fr,s,part,t);w(fr);i+=1
            prev=last
    play(SA,"A")
    for f in frames(RI,0,129): w(cv2.resize(f,(W,H)) if f.shape[1]!=W else f)
    play(SC,"C")
    for _ in range(int(5.3*FPS)): w(EC)
    e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,TOT)
