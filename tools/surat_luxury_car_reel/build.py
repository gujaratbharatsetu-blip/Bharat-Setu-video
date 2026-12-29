import sys,os
from sc import *
STILL=[float(x) for x in sys.argv[1:]];V=False;T=Theme(V,"મોટા વરાછા, સુરત");W,H=T.W,T.H;C_=T.card
T.watermark=lambda fr,t:(lambda w,k,p:T.blit(fr,T.wm,p[0],p[1],.75*min(1,k/.4,(5-k)/.4)))(T.wm.shape[1],t%5,[(60,150),(700,40),(60,230),(1000,40)][int(t//5)%4])
MapScene.PIN=(1015,832);ms=MapScene(T)
AL,IN,V0=11.2,4.3,11.5;B=lambda v:v-V0;END=B(92.15);TOT=AL+IN+END+5.3
# clip,start,speed,t0,t1,zoom,cx,cy
SA=[("o",0,.95,0,4.25,1.05,.5,.6),("o",4.3,.9,4.25,8.55,1.3,.6,.65),("QB",0,1,8.55,AL)]
SC=[("MAP",0,1,0,B(13.55)),("o",.5,1,B(13.55),B(17.6),1.15,.35,.65),("o",4.6,1,B(17.6),B(19.3),1.4,.75,.65),("e",0,1,B(19.3),B(25.6),1.05,.5,.45),
("CLK",0,1,B(25.6),B(33.3)),("VIR",0,1,B(33.3),B(37.55)),("PRV",0,1,B(37.55),B(42.9)),
("e",3.4,.8,B(42.9),B(46.25),1.1,.5,.6),("a",2,1,B(46.25),B(48.9),1.25,.48,.6),("i",1,1,B(48.9),B(51.45),1.0,.5,.5),("j",2,1,B(51.45),B(54.9),1.0,.5,.5),
("a",9,1,B(54.9),B(58.2),1.7,.5,.72),("LAW",0,1,B(58.2),B(66.33)),("FIN",0,1,B(66.33),B(71.45)),("o",1,1,B(71.45),B(76.5),1.45,.62,.68),
("i",3.5,.95,B(76.5),B(81.2),1.05,.5,.5),("j",6,1,B(81.2),B(83.8),1.05,.5,.5),("a",11.5,1,B(83.8),B(88.6),1.0,.5,.35),("e",1.2,.9,B(88.6),END,1.05,.5,.5)]
LA=[(0,4.1,C_("રસ્તો જાણે બાપાનો!",[("લક્ઝરી કારનો ",0),("કાફલો, કાળા કાચ",1)])),(4.35,8.4,C_("નબીરાઓએ રીલ બનાવી",[("પણ છેલ્લો સીન ",0),("પોલીસે શૂટ કર્યો!",1)])),(8.65,AL+1,C_("એ સીનમાં શું થયું?",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
LC=[(B(11.6),B(13.4),C_("મોટા વરાછા",[("શહેર ",0),("સુરત",1)])),(B(13.7),B(15.1),C_("લક્ઝરી કારનો કાફલો",[("મોટા વરાછા, ",0),("સુરત",1)])),(B(15.3),B(17.5),C_("કાચ પર કાળી ફિલ્મ",[("અને ",0),("પરવાનગી?",1)])),(B(17.75),B(19.2),C_("રીલમાં આવતી નથી!",[("પરવાનગી ",0),("કોણ લે?",1)])),
(B(19.5),B(22.0),C_("જોખમી રીતે ગાડીઓ દોડી",[("જાહેર ",0),("રસ્તા પર",1)])),(B(22.3),B(25.45),C_("રીલ વાયરલ થઈ",[("ટ્રાફિક અટવાયો, ",0),("ને...",1)])),
(B(43.2),B(46.15),C_("7 યુવકો ઝડપાયા",[("ઉત્રાણ પોલીસની ",0),("કાર્યવાહી",1)])),(B(46.45),B(48.8),C_("કાન પકડાવી માફી",[("પોલીસ સ્ટેશનમાં ",0),("મંગાવી",1)])),(B(49.0),B(51.35),C_("કાળી ફિલ્મ ઉખેડાવી",[("ગાડીઓના ",0),("કાચ પરથી",1)])),(B(51.7),B(54.8),C_("મોટર વ્હીકલ એક્ટ",[("સાતેય સામે ",0),("કાર્યવાહી",1)])),
(B(55.1),B(58.1),C_("કાન પકડાવવા...",[("એ ",0),("કઈ કલમમાં લખ્યું છે?",1)])),(B(71.65),B(73.95),C_("લાખોની ગાડી",[("ને દંડ ",0),("ફક્ત 3,000!",1)])),(B(74.2),B(76.4),C_("રીલનો ખર્ચો!",[("નબીરાઓ ",0),("માટે તો",1)])),
(B(76.7),B(81.1),C_("કાળા કાચ કેટલા દિવસથી?",[("શહેરમાં ",0),("ફરતા હતા",1)])),(B(81.4),B(83.7),C_("કેમેરા ક્યાં હતા?",[("ત્યારે ",0),("ટ્રાફિક પોલીસ",1)])),(B(84.0),B(85.7),C_("સુરત પોલીસને સવાલ",[("સીધો ",0),("સવાલ",1)])),(B(85.9),B(88.5),C_("ગુનો નોંધાયો?",[("કે ફક્ત ",0),("માફીનો વીડિયો બન્યો?",1)])),(B(88.8),END,C_("કોમેન્ટમાં લખજો",[("તમારો ",0),("જવાબ શું?",1)]))]
RP=np.array(rep(.95))
# ---- graphic panels
def clk(n):
    im,d=canvas(W,H,"રીલ વાયરલ થયા પછી...");e=emoji("⏰",250);im.alpha_composite(e,(430,400));d.text((1150,480),f"{n} કલાક",font=F(260),fill=RED,anchor="mm")
    if n>=24: d.text((W/2,760),"કોઈ નક્કર કાર્યવાહી દેખાઈ નહોતી",font=F(84),fill=DK,anchor="mm")
    return bgr(im)
CLK={n:clk(n) for n in range(0,25)}
def vir(k):
    im,d=canvas(W,H,"સુરતમાં કાયદો શેનાથી જાગે?");box(im,170,330,740,520,"પેટ્રોલિંગ","રસ્તા પર પોલીસ",GR,"🚓");box(im,1010,330,740,520,"વાયરલ વીડિયો","મોબાઈલ પર રીલ",RED,"📱",on=k>0)
    if k==0:
        pass
    else:
        d2=ImageDraw.Draw(im);d2.line((230,400,850,790),fill=RED,width=26);d2.line((850,400,230,790),fill=RED,width=26)
    return bgr(im)
VIR=[vir(0),vir(1)]
def prv(k):
    im,d=canvas(W,H,"કહેવત, સુરત પોલીસ આવૃત્તિ");a=emoji("🐎",210);b=emoji("🔒",190);im.alpha_composite(a,(600,300));im.alpha_composite(b,(1110,310));d.text((W/2,610),"ઘોડા છૂટ્યા પછી તબેલાને તાળાં",font=F(104),fill=DK,anchor="mm")
    if k: 
        f=F(96);s="રીલ વાયરલ થયા પછી રસ્તા પર પોલીસ!";w=tl(s,f)/2+50;d.rounded_rectangle((W/2-w,720,W/2+w,880),26,fill=RED);d.text((W/2,804),s,font=f,fill="white",anchor="mm")
    return bgr(im)
PRV=[prv(0),prv(1)]
def law(k):
    im,d=canvas(W,H,"કાયદો શું કહે છે?","મોટર વ્હીકલ એક્ટ, કલમ 184 | જોખમી ડ્રાઇવિંગ");box(im,170,400,740,500,"6 મહિનાથી 1 વર્ષ","જેલ",RED,"⛓️",on=k>0);box(im,1010,400,740,500,"રૂ. 5,000 સુધી","અથવા દંડ",RED,"💸",on=k>1);return bgr(im)
LAW=[law(0),law(1),law(2)]
def fin(n,done):
    im,d=canvas(W,H,"ગુજરાતમાં કાર માટે દંડ","2019ના દર મુજબ | પહેલી વાર");e=emoji("🚗",200);im.alpha_composite(e,(350,470))
    d.text((1130,560),"?" if n<0 else f"રૂ. {n:,}",font=F(280),fill=(214,215,220) if n<0 else RED,anchor="mm")
    if done: d.text((W/2,860),"લાખોની ગાડી સામે આટલો જ!",font=F(80),fill=DK,anchor="mm")
    return bgr(im)
FINQ=fin(-1,0);FIN={n:fin(n,n==3000) for n in list(range(0,3000,125))+[3000]}
QBG=None;CUR='o'
def raw(cl,f,tc,t,s,part):
    global QBG,CUR
    CUR=cl
    t0,t1=s[3],s[4];u=t-t0;D=t1-t0
    if cl=="MAP": fr=ms.frame(t,t0,t1);T.blit(fr,G_,36,36);return fr
    if cl=="QB":
        if QBG is None: QBG=cv2.convertScaleAbs(cv2.GaussianBlur(crop(one("o",6),W,H,1.2,.5,.6),(0,0),22),alpha=.55)
        return QBG.copy()
    if cl=="CLK": n=min(24,int(24*ease(max(0,u-2.0)/3.2)*1.0001)) if u>2.0 else 0;fr=CLK[n].copy();T.blit(fr,SRC,36,36);return fr
    if cl=="VIR": fr=VIR[1 if t>=B(35.4) else 0].copy();T.blit(fr,G_,36,36);return fr
    if cl=="PRV": fr=PRV[1 if t>=B(40.3) else 0].copy();T.blit(fr,G_,36,36);return fr
    if cl=="LAW": fr=LAW[2 if t>=B(64.5) else 1 if t>=B(62.3) else 0].copy();return fr
    if cl=="FIN":
        if t<B(70.15): fr=FINQ.copy()
        else: n=min(3000,int(3000*ease((t-B(70.15))/.8)/125)*125);fr=FIN[n].copy()
        return fr
    z=s[5]*(1+.06*u/D);fr=sharp(crop(f,W,H,z,s[6],s[7]))
    if part=="A": fr=cv2.addWeighted(fr,.7,cv2.cvtColor(cv2.cvtColor(fr,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.3,-3)
    return fr
def draw(fr,part,t):
    T.blit(fr,T.ov,0,0);(T.watermark(fr,t if part=="A" else AL+IN+t) if CUR in CL else None);T.cards(fr,LA if part=="A" else LC,t)
    if part=="C" and t>=B(89.9): i=ease((t-B(89.9))/.35);T.blit(fr,RP,20-(1-i)*700,20,i)
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((560,425),Image.LANCZOS)
    y=50;e.paste(L,((W-L.width)//2,y),L);y+=L.height+45;d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=105
    f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=68;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm");d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()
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
tt=np.arange(int(.5*SR))/SR;BOING=st2(np.sin(2*np.pi*np.cumsum(180+420*np.abs(np.sin(tt*18))*np.exp(-tt*5))/SR)*np.exp(-tt*6)*.22)
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)])
put(vs(0,11.15),0);put(load(R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"),AL);put(vs(V0,92.12),O)
put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
put(fade(bed(AL,.05),.3,.3),0);put(fade(bed(TOT-O,.05),.4,.6),O);put(S["stamp"],0,.9)
for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
HIT=[3,6,7,10,11,16]
for i,(a,_,_) in enumerate(LC): put(S["whoosh"],O+a,.9);put(S["stamp" if i in HIT else "ding"],O+a+.28,.9)
for v,k in((25.6,"whoosh"),(29.2,"ding"),(32.0,"stamp"),(33.3,"whoosh"),(35.4,"stamp"),(37.55,"whoosh"),(37.8,"boing"),(40.3,"stamp"),(42.5,"boing"),(58.2,"whoosh"),(62.3,"stamp"),(64.5,"stamp"),(66.33,"whoosh"),(70.15,"stamp"),(70.95,"ding"),(89.9,"whoosh")): put(BOING if k=="boing" else S[k],O+B(v),.9)
M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix.wav"],input=M.tobytes())
out="1_YouTube_Long_Surat_Luxury_Car_Reel_16x9.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i","mix.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","6M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
play(SA,draw,raw,w,"A")
e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
play(SC,draw,raw,w,"C")
for _ in range(int(5.3*FPS)): w(EC)
e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,round(TOT,2))
