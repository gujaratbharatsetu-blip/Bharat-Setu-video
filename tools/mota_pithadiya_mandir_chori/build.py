import sys,os
from sc import *
STILL=[float(x) for x in sys.argv[1:]];V=False;T=Theme(V,"મોટા પીઠડિયા, બગસરા, જિલ્લો અમરેલી");W,H=T.W,T.H;C_=T.card
MapScene.PIN=(625,771);ms=MapScene(T)
AL,IN,V0=10.78,4.3,11.5;B=lambda v:v-V0;END=B(70.9);TOT=AL+IN+END+5.3
# clip, start, speed, t0, t1, zoom, circle
SA=[("b",2.6,.75,0,1.63,1.3,1),("a",5.0,1.0,1.63,4.74,1.3,0),("a",1.5,1.0,4.74,5.97,1.35,1),("b",7.6,.8,5.97,9.55,1.25,1),("T1",0,1,9.55,AL)]
SC=[("MAP",0,1,0,B(15.45)),("T1",0,1,B(15.45),B(18.75)),("ts",0,1,B(18.75),B(23.2)),("b",0,1.0,B(23.2),B(26.2),1.35,1),("a",29.6,1.0,B(26.2),B(28.35),1.35,1),("a",5.2,1.1,B(28.35),B(31.6),1.2,0),
("a",32.2,1.0,B(31.6),B(33.0),1.35,1),("a",13.7,1.0,B(33.0),B(34.35),1.35,0),("a",1.7,.9,B(34.35),B(35.5),1.35,0),("REC",0,1,B(35.5),B(38.25)),("T2",0,1,B(38.25),B(40.45)),("b",9.2,.9,B(40.45),B(42.35),1.2,0),
("P",0,1,B(42.35),B(49.7)),("CH",0,1,B(49.7),B(53.2)),("T3",0,1,B(53.2),B(56.85)),("a",9.6,1.0,B(56.85),B(58.55),1.3,1),("FACE",0,1,B(58.55),B(61.78)),("b",4.0,.85,B(61.78),B(65.7),1.2,0),("a",51.8,.9,B(65.7),B(67.35),1.3,1),("T4",0,1,B(67.35),END)]
LA=[(0,1.6,C_("ભગવાનના ઘરમાં ચોર!",[("મોટા પીઠડિયા, ",0),("બગસરા",1)])),(1.75,4.6,C_("આરામથી ફરતો રહ્યો!",[("ને કેમેરો ",0),("જોતો રહ્યો",1)])),(4.85,5.9,C_("રોકડ તો લીધી જ!",[("પણ ",0),("સાથે...",1)])),(6.1,9.45,C_("બીજું શું ઉઠાવ્યું?",[("આખું પંથક ",0),("ચોંક્યું",1)])),(9.65,AL+1,C_("પૂરો અહેવાલ",[("જવાબ માટે ",0),("જુઓ",1)]))]
LC=[(.15,B(13.6),C_("જિલ્લો અમરેલી",[("તાલુકો ",0),("બગસરા",1)])),(B(13.85),B(15.35),C_("મોટા પીઠડિયા",[("તાલુકો બગસરા, ",0),("જિલ્લો અમરેલી",1)])),(B(15.6),B(18.65),C_("મંદિરમાં ચોરી!",[("કેશવધામ ",0),("આશ્રમ",1)])),(B(20.1),B(23.1),C_("રાતે 10:46",[("સીસીટીવી પર ",0),("24-12-2026",1)])),
(B(23.4),B(26.1),C_("અજાણ્યો ઇસમ ઘૂસ્યો",[("મંદિર ",0),("પરિસરમાં",1)])),(B(26.4),B(28.25),C_("ન ઉતાવળ, ન ડર!",[("જુઓ ",0),("એની ચાલ",1)])),(B(28.5),B(31.5),C_("ચોરી કે મહેમાનગતિ?",[("જાણે માણવા ",0),("આવ્યો હોય",1)])),(B(31.8),B(32.95),C_("આમતેમ ફરે છે",[("કોઈ ",0),("રોકનાર નથી",1)])),(B(33.1),B(34.3),C_("ખુરશી ખસેડે છે",[("પોતાનું ",0),("ઘર હોય એમ",1)])),(B(34.45),B(35.45),C_("હાથ લંબાવે છે",[("જુઓ ",0),("ધ્યાનથી",1)])),
(B(35.7),B(38.15),C_("કેમેરામાં કેદ!",[("આખી ",0),("હિલચાલ",1)])),(B(38.4),B(40.35),C_("લોકો મૂકીને જાય",[("મંદિરમાં ",0),("કંઈક",1)])),(B(40.6),B(42.25),C_("આ ભાઈ લઈને ગયા!",[("મૂકવાનું ",0),("ભૂલી ગયા?",1)])),(B(49.9),B(53.1),C_("છત્ર પણ ન છોડ્યું!",[("જે ભગવાનના ",0),("માથે હતું",1)])),
(B(53.4),B(56.75),C_("પંથકમાં ચકચાર",[("આસ્થાના ",0),("કેન્દ્રમાં જ ચોરી",1)])),(B(57.0),B(58.45),C_("સવાલ સીધો છે",[("જવાબ ",0),("કોણ આપશે?",1)])),(B(58.7),B(61.7),C_("ચોર પાંજરામાં ક્યારે?",[("ચહેરો ",0),("કેમેરામાં છે",1)])),(B(61.95),B(65.6),C_("ઘર કોના ભરોસે?",[("મંદિર જ ",0),("સલામત નથી",1)])),(B(65.85),END,C_("કોમેન્ટમાં લખજો",[("તમારો ",0),("જવાબ શું?",1)]))]
PN=panels(W,H,"મંદિરમાંથી શું ગયું?",[(notes(300),"રોકડ","રકમ"),(chhatra(370),"છત્ર","ભગવાનનું"),(sword(400),"તલવાર","મંદિરની")]);PT_=[42.35,44.5,46.3,48.75]
CHB=np.array(chhatra(660));RP=np.array(rep(.95))
def one(cl,t): return list(frames(CL[cl],t,1))[-1]
F34=one("a",3.4)
def tsi():
    q=one("a",54.72)[42:98,452:850];w=1240;q=cv2.resize(q,(w,int(w*56/398)),interpolation=cv2.INTER_CUBIC);q=sharp(cv2.convertScaleAbs(q,alpha=1.1),.6);h=q.shape[0];im=shadowed(w+24,h+24,30,16);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,54+w,54+h),14,fill="white");im.paste(Image.fromarray(q[...,::-1]),(42,42));return np.array(im)
TSI=tsi()
def raw(cl,f,tc,t,s,part):
    t0,t1=s[3],s[4];u=t-t0;D=t1-t0;cc=1
    if cl=="MAP": fr=ms.frame(t,t0,t1);T.blit(fr,G_,36,36);return fr
    if cl[0]=="T": cc=0;fr=temple(W,H,u,*{"T1":(.5,.60,1.0,1.10,D,-.25),"T2":(.42,.60,1.35,1.45,D,-.04),"T3":(.58,.12,1.0,1.08,D,.22),"T4":(.5,.62,1.0,1.06,D,-.10)}[cl])
    elif cl=="ts":
        # footage where the camera clock is readable: push in on the date stamp
        z=1.12+.05*u/D;fr,P,_=crop(f,W,H,z,.62,.6);fr=sharp(fr);fr=cv2.convertScaleAbs(fr,alpha=1-.35*ease((u-.5)/.4)) if u>.5 else fr
        k=ease((u-.5)/.4)
        if k>0: T.blit(fr,TSI,W/2-TSI.shape[1]/2,330+(1-k)*120,k)
    elif cl=="P":
        k=max(i for i,x in enumerate(PT_) if t>=B(x));q=t-B(PT_[k]);fr=PN[k].copy() if not k or q>=.2 else cv2.addWeighted(PN[k],q/.2,PN[k-1],1-q/.2,0);T.blit(fr,G_,36,36);return fr
    elif cl=="CH":
        fr=cv2.GaussianBlur(cv2.convertScaleAbs(temple(W,H,u,.5,.3,1.1,1.2,D),alpha=.55),(0,0),14);a=5*math.sin(u*2.2);h=CHB.shape[0];M=cv2.getRotationMatrix2D((h/2,20),a,1);T.blit(fr,cv2.warpAffine(CHB,M,(h,h),flags=cv2.INTER_LINEAR),W/2-h/2,30-60*(1-ease(u/.4)),ease(u/.3));T.blit(fr,G_,36,36);return fr
    elif cl in("REC","FACE"):
        z=(1.3+.25*ease(u/2)) if cl=="REC" else 1.4+.6*ease(u/1.0);fr,P,sh=crop(F34,W,H,z,.60 if cl=="REC" else .56,.4 if cl=="REC" else .2);fr=sharp(fr);fr=(np.clip((fr/255.)**(.8 if cl=="FACE" else 1),0,1)*255).astype(np.uint8);x,y=P(.565,.25) if cl=="FACE" else P(.60,.45)
        if cl=="FACE": ring(fr,x,y,.085*sh,.125*sh,u-.5) if u>.5 else None
        else:
            for a,b,c,d in((70,120,1,1),(W-70,120,-1,1),(70,H-110,1,-1),(W-70,H-110,-1,-1)): cv2.line(fr,(a,b),(a+c*110,b),(255,255,255),7,cv2.LINE_AA);cv2.line(fr,(a,b),(a,b+d*110),(255,255,255),7,cv2.LINE_AA)
            if u<.12: fr=cv2.addWeighted(fr,.4,np.full_like(fr,255),.6,0)
    else:
        x,y=pos(cl,tc);z=s[5]*(1+.05*u/D);fr,P,sh=crop(f,W,H,z,.5*.45+x*.55,.35*.5+y*.5);fr=sharp(fr)
        if s[6] and u>.25: X,Y=P(x,y);ring(fr,X,Y,.155*sh,.27*sh,u-.25)
    if part=="A": fr=cv2.addWeighted(fr,.72,cv2.cvtColor(cv2.cvtColor(fr,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.28,-3)
    if cc: T.blit(fr,CC,36,36)
    return fr
def draw(fr,part,t):
    T.blit(fr,T.ov,0,0);T.watermark(fr,t if part=="A" else AL+IN+t);T.cards(fr,LA if part=="A" else LC,t)
    if part=="C" and t>=B(67.5): i=ease((t-B(67.5))/.35);T.blit(fr,RP,20-(1-i)*700,20,i)
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((560,425),Image.LANCZOS)
    y=50;e.paste(L,((W-L.width)//2,y),L);y+=L.height+45;d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=105
    f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=68;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm");d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()
# the "ts" scene plays footage from 50.6 s
def fr_ts(): return "a",50.4
CL["ts"]="raw/a.mp4";SC=[(("ts",50.4,.95)+x[3:]) if x[0]=="ts" else x for x in SC]
if STILL:
    o=[]
    for x in STILL:
        part,t=("A",x) if x<AL else ("C",x-AL-IN)
        if part=="C" and t>=END: o.append(EC);continue
        s=[s for s in(SA if part=="A" else SC) if s[3]<=t<s[4]][0];tc=s[1]+(t-s[3])*s[2];f=one(s[0],tc) if s[0] in CL else None;fr=raw(s[0],f,tc,t,s,part);draw(fr,part,t);o.append(fr)
    r=[cv2.resize(x,(640,360),interpolation=cv2.INTER_AREA) for x in o];n=4
    while len(r)%n: r.append(np.zeros_like(r[0]))
    cv2.imwrite("st.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));sys.exit()
M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx();O=AL+IN
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)])
put(vs(0,10.76),0);put(load(R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"),AL);put(vs(V0,70.75),O)
put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
put(fade(bed(AL,.05),.3,.3),0);put(fade(bed(TOT-O,.05),.4,.6),O);put(S["stamp"],0,.9)
for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
HIT=[2,4,10,12,13,16,17]
for i,(a,_,_) in enumerate(LC): put(S["whoosh"],O+a,.9);put(S["stamp" if i in HIT else "ding"],O+a+.28,.9)
for x in PT_[1:]: put(S["stamp"],O+B(x),.9);put(S["ding"],O+B(x),.5)
put(S["whoosh"],O+B(42.35));put(S["whoosh"],O+B(67.5));put(S["ding"],O+B(67.8),.8)
M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix.wav"],input=M.tobytes())
out="1_YouTube_Long_Mota_Pithadiya_Mandir_Chori_16x9.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i","mix.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","6M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
play(SA,draw,raw,w,"A")
e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
play(SC,draw,raw,w,"C")
for _ in range(int(5.3*FPS)): w(EC)
e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,round(TOT,2))
