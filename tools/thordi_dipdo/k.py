# Thordi (Gir Gadhada) leopard attack, 31 Dec 2026: 16:9 long video. python3 k.py [preview seconds...]
exec(open("base.py").read())
AL,BE,IN,EN=9.25,112.95,4.0,5.3;TOT=BE+IN+EN
MapScene.PIN=(607,912);MS=MapScene(T)
KL=box(760,165,lambda im,d,p:(txt(d,p+380,p+58,"થોરડી",88,RED),txt(d,p+380,p+132,"તા. ગીર ગઢડા, જિ. ગીર સોમનાથ",42,GR,0,mw=720)))
def MAP(t,a,b): fr=MS.frame(t,a-.3,b);pop(fr,KL,W/2+540,H*.46,t-a-.7);return fr
def panc(a_,b_,hot=0,w=560):
    def f(im,d,p):
        c="white" if hot else (90,94,104);x0,x1=p+w/2-110,p+w/2+110
        for x in np.linspace(x0,x1,6): d.line((x,p+50,x,p+250),fill=c,width=10)
        for y in(p+50,p+250): d.line((x0-14,y,x1+14,y),fill=c,width=20)
        txt(d,p+w/2,p+350,a_,84,"white" if hot else DK,mw=w-44);txt(d,p+w/2,p+465,b_,62,"white" if hot else GR,0,mw=w-44)
    return box(w,560,f,hot)
SCAN=multi(hd("પછી આવ્યો વન વિભાગ",DK),[(pan("🔦","સ્કેનિંગ","કર્યું",w=620),35.2),(panc("પાંજરું","ગોઠવ્યું",1,w=620),36.6)])
def CAGE(t,a,b):
    im=NB.copy().convert("RGBA");d=ImageDraw.Draw(im);y=-520+ease((t-a-.3)/.8)*520+330
    for x in range(120,721,75): d.line((x,y,x,y+430),fill=(196,200,208),width=16)
    d.rectangle((100,y-20,740,y+14),fill=(150,154,162));d.rectangle((100,y+420,740,y+450),fill=(150,154,162))
    txt(d,960,130,"વન વિભાગની કહેવત",92,"white")
    if t>39.6:
        d.rounded_rectangle((860,330,1800,490),22,fill="white");txt(d,1330,410,"પાણી પહેલાં પાળ",92,DK)
        if t>41.9: d.line((980,412,980+700*ease((t-41.9)/.4),412),fill=RED,width=18)
    if t>43.6: d.rounded_rectangle((860,540,1800,720),22,fill=RED);txt(d,1330,630,"કરડે પછી પાંજરું!",96,"white",mw=900)
    fr=np.array(im.convert("RGB"))[...,::-1].copy();T.blit(fr,TGs,40,215);return fr
TEA=multi(hd("પણ થોભો..."),[(box(1400,480,lambda im,d,p:(im.alpha_composite(emoji("🤫",170),(p+615,p+40)),txt(d,p+700,p+340,"અસલી વાત હજી બાકી છે",120,RED,mw=1340))),55.65)])
THREE=multi(hd("એક અઠવાડિયામાં",DK),[(box(820,470,lambda im,d,p:(txt(d,p+410,p+185,"3જો",230,"white"),txt(d,p+410,p+385,"દીપડાનો હુમલો",76,"white")),1),59.6)],big("અહેવાલ મુજબ",GR,52),58.0)
PAST=multi(hd("જાન્યુઆરી 2025: કોડિયા ગામ",RED),[(pan("🏠","ઘર બહાર","સૂતા હતા",w=560),68.3),(pan("🕯️","1 વ્યક્તિ","મોત",1,w=560),70.9),(pan("🏥","બીજાને","ગંભીર ઇજા",w=560),72.4)],big("તા. ગીર ગઢડા · સ્રોત: Deccan Herald",GR,48),65.0,label="ગ્રાફિક્સ")
STAT=multi(hd("રાજ્યમાં દર વર્ષે",DK),[(box(1300,470,lambda im,d,p:(txt(d,p+650,p+190,"120 – 150",220,"white",mw=1220),txt(d,p+650,p+385,"લોકો પર દીપડાના હુમલા (આશરે)",72,"white",mw=1220)),1),79.6)],big("સ્રોત: ગુજરાત સમાચાર, 27 સપ્ટેમ્બર 2026",GR,48),75.0)
PM=R+"assets/people/arjun_modhwadia_van_mantri.png"
def ASK(t,a,b):
    fr=WB.copy();T.blit(fr,AH,0,0,min(1,(t-a)/.25));pop(fr,MIN,520,560,t-a-.15)
    for im,tt,cy in ((Q1,84.8,370),(Q2,86.4,560),(Q3,88.0,750)): pop(fr,im,1360,cy,t-tt)
    T.blit(fr,tag("ફાઇલ ફોટો"),40,215);return fr
AH=hd("જવાબ આપો, સાહેબ!",RED);MIN=person(PM,"અર્જુન મોઢવાડિયા","વન અને પર્યાવરણ મંત્રી",w=620)
Q1=box(920,150,lambda im,d,p:txt(d,p+460,p+77,"આંકડા સરકાર પાસે",70,DK,mw=860));Q2=box(920,150,lambda im,d,p:txt(d,p+460,p+77,"પાંજરાં સરકાર પાસે",70,DK,mw=860));Q3=box(920,170,lambda im,d,p:txt(d,p+460,p+87,"તો ફફડાટ ગામ પાસે જ કેમ?",72,"white",mw=860),1)
DEM=multi(hd("ગ્રામજનોની માંગ",RED),[(pan("🚓","પેટ્રોલિંગ","વધારો",w=560),92.2),(panc("દીપડાને","પકડો"),93.5),(pan("🛡️","કાયમી","વ્યવસ્થા",1,w=560),94.7)])
SAFE=box(1300,330,lambda im,d,p:(txt(d,p+650,p+100,"દીપડો પકડાય ત્યાં સુધી",80,DK,mw=1220),txt(d,p+650,p+230,"રાત્રે ખુલ્લામાં ન સૂવું",104,RED,mw=1220)))
def SF(t,a,b):
    fr=(cv2.GaussianBlur(LP1,(0,0),9)*.55).astype(np.uint8);pop(fr,SAFE,960,560,t-a-.2);T.blit(fr,tag("ફાઇલ ફોટો: પ્રતીકાત્મક"),40,215);return fr
QQ=multi(hd("જવાબદાર કોણ?",RED),[(pan("🌳","વન","વિભાગ?",w=680),106.2),(pan("🏛️","કે","સરકાર?",1,w=680),107.0)],big("કોમેન્ટમાં લખજો",RED,92),107.9)
def SONG(lines):
    ims=[layer(lambda im,d,l=l:(d.rounded_rectangle((300,770,1620,920),30,fill=(178,14,28,235)),txt(d,960,845,l,70,"white",mw=1180))) for l,_,_ in lines];N=np.array(emoji("🎵",90))
    def f(fr,t):
        for im,(l,a,b) in zip(ims,lines):
            if a<=t<b:
                T.blit(fr,im,0,0,min(1,(t-a)/.25))
                for i,x in enumerate((170,1660)): T.blit(fr,N,x,800+28*math.sin(t*7+i*2))
    return f
SG=SONG([("પાંજરું મૂક્યું, ફાઈલ ભરી, સાહેબ ગયા ઘેર,",46.6,50.8),("દીપડાભાઈ તો બહાર ફરે, ગામને ક્યાં છે ખેર?",51.0,55.55)])
def clipfr(n,o,cnt):
    return frames(n+".mp4",o,cnt)
def fit_clip(f,t,a,n):
    z=1.0+.015*(t-a)
    if n=="c3":  # portrait clip: whole picture over a blurred fill
        bg=(cv2.GaussianBlur(cv2.resize(f,(W,H)),(0,0),30)*.45).astype(np.uint8);h=H-64;w=int(f.shape[1]*h/f.shape[0]);q=cv2.resize(f,(w,h),interpolation=cv2.INTER_CUBIC);x=(W-w)//2;bg[:h,x:x+w]=q;return bg
    return T.fit(f,.5,.45,z)
v=lambda a,b,n,o:("s",(n,o),a,b);i_=lambda a,b,n,cx=.5,cy=.5,z=1.:("i",(n,cx,cy,z),a,b);g=lambda n,a,b:(n,None,a,b)
FN=dict(MAP=MAP,SCAN=SCAN,CAGE=CAGE,TEA=TEA,THREE=THREE,PAST=PAST,STAT=STAT,ASK=ASK,DEM=DEM,SF=SF,QQ=QQ,
 N1=lambda t,a,b:NIGHT(t-a+1.2,None,"સામે કોણ?"),N2=lambda t,a,b:NIGHT(t-a,6.0))
SA=[v(0,3.0,"c1",0.3),v(3.0,4.7,"c2",0.5),i_(4.7,6.2,"lp1",.5,.5,1.12),g("N1",6.2,AL)]
SB=[g("MAP",AL,13.1),v(13.1,15.3,"c1",3.0),g("N2",15.3,22.9),v(22.9,26.0,"c2",2.0),v(26.0,30.3,"c3",0.3),v(30.3,33.7,"c2",4.5),
g("SCAN",33.7,38.2),g("CAGE",38.2,46.4),i_(46.4,51.0,"lp2",.5,.5,1.08),v(51.0,55.6,"c1",0.2),g("TEA",55.6,57.9),g("THREE",57.9,62.4),
v(62.4,64.7,"c3",4.0),g("PAST",64.7,74.7),g("STAT",74.7,82.7),g("ASK",82.7,90.5),v(90.5,92.0,"c1",2.0),g("DEM",92.0,96.0),
g("SF",96.0,101.4),v(101.4,105.4,"c2",0.8),g("QQ",105.4,109.0),v(109.0,BE,"c3",2.5)]
LA=[(0,2.95,C_("પરોઢે 4 વાગ્યે!",[("થોરડીમાં ",0),("શું થયું?",1)])),(3.1,5.9,C_("ઓસરીમાં માજી...",[("અને સામે ",0),("કોણ?",1)])),(6.1,AL+1,C_("આ કેટલામો હુમલો?",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
LB=[(13.2,15.2,C_("હનુમાનપરા વિસ્તાર",[("થોરડી ",0),("ગામ",1)])),(23.0,25.9,C_("અજબાઈબેન મોઢકિયા",[("ઉંમર ",0),("90 વર્ષ",1)])),(26.2,30.2,C_("108 થી હોસ્પિટલ",[("ગીર ગઢડા ",0),("સરકારી હોસ્પિટલ",1)])),
(30.45,33.6,C_("હવે ભયમુક્ત",[("તબીબે આપી ",0),("રાહત",1)])),(62.5,64.6,C_("ભય નવો નથી",[("આ જ ",0),("તાલુકો",1)])),(101.6,105.3,C_("કાલે કોનો વારો?",[("બાળક ભોગ બને ",0),("તો?",1)]))]
def rep():
    a_,n,q="અહેવાલ","રજાક નાયા","જિલ્લા પત્રકાર, ગીર સોમનાથ";f,g_,h_=F(46),F(56),F(40,0);a=int(tl(a_,f)+56);w=a+int(max(tl(n,g_),tl(q,h_))+64);h=150;p=30;im=shadowed(w,h,p,16);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),16,fill="white");d.rounded_rectangle((p,p,p+a,p+h),16,fill=RED);d.rectangle((p+a-18,p,p+a,p+h),fill=RED)
    d.text((p+a/2,p+h/2+3),a_,font=f,fill="white",anchor="mm");d.text((p+a+32,p+48),n,font=g_,fill=DK,anchor="lm");d.text((p+a+32,p+110),q,font=h_,fill=RED,anchor="lm");return np.array(im)
RP=rep();RT=109.2
exec("def endcard():\n"+src[src.index('    e=Image.new("RGB",(W,H),"white")'):src.index("EC=endcard()")])
EC=endcard()
PH={"lp1":LP1,"lp2":LP2};FF=tag("ફાઇલ ફોટો: પ્રતીકાત્મક")
def raw(sc,f,t,mute):
    n,p,a,b=sc
    if n=="s": q=fit_clip(f,t,a,p[0])
    elif n=="i": q=T.fit(PH[p[0]],p[1],p[2],p[3]*(1+.022*(t-a)));T.blit(q,FF,40,215)
    else: q=FN[n](t,a,b)
    if mute: q=cv2.addWeighted(q,.8,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.2,-3)
    return q
def draw(fr,part,t,n):
    T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,t)
    if n in("s","i") and not 46.4<=t<55.6: T.watermark(fr,t)
    T.cards(fr,LA if part=="A" else LB,t)
    if part=="B": SG(fr,t)
    if part=="B" and t>=RT: i=ease((t-RT)/.35);T.blit(fr,RP,20-(1-i)*900,190,i)
def its(sc,off,n): return clipfr(sc[1][0],sc[1][1]+off,n) if sc[0]=="s" else (None for _ in range(n))
def play(S,part,sink):
    prev=None;i=int(round(S[0][2]*FPS))
    for sc in S:
        n=int(round(sc[3]*FPS))-i
        for j,f in enumerate(its(sc,0,n)):
            t=i/FPS;fr=raw(sc,f,max(t,sc[2]),part=="A")
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            if j==n-1: last=fr.copy()
            draw(fr,part,t,sc[0]);sink(fr);i+=1
        prev=last
def still(t):
    if t>=BE: return EC.copy()
    part="A" if t<AL else "B";sc=[q for q in(SA if t<AL else SB) if q[2]<=t<q[3]][0];f=next(iter(its(sc,t-sc[2],1)));fr=raw(sc,f,t,part=="A");draw(fr,part,t,sc[0]);return fr
if __name__=="__main__":
    ST=[float(x) for x in sys.argv[1:]]
    if ST:
        r=[cv2.resize(still(x),(640,360),interpolation=cv2.INTER_AREA) for x in ST]
        while len(r)%3: r.append(np.zeros_like(r[0]))
        cv2.imwrite("st.jpg",np.vstack([np.hstack(r[i:i+3]) for i in range(0,len(r),3)]));sys.exit()
    M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx()
    def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
    def fade(x,a=.01,b=.04):
        x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
    put(fade(load("voice.wav",0,BE)),0)
    put(load(R+"assets/brand/redlogo.wav")[:int(IN*SR)],BE,.55)
    put(load(R+"assets/brand/closing_voice.wav"),BE+IN,1.9);put(S["ding"],BE+IN+1.2,.6)
    for sc in SA+SB:
        if sc[0]=="s": put(fade(load(sc[1][0]+".mp4",sc[1][1],sc[1][1]+min(sc[3]-sc[2],3),"loudnorm=I=-28:TP=-6"),.15,.2),sc[2],.08)
    put(fade(bed(TOT),.3,.6),0,.9);put(S["stamp"],.1,.9)
    for a,_,_ in LA[1:]+LB: put(S["whoosh"],a,.8);put(S["ding"],a+.28,.7)
    for x in(4.7,35.2,36.6,39.6,43.6,55.65,59.6,68.3,70.9,72.4,79.6,84.8,86.4,88.0,92.2,93.5,94.7,106.2,107.0,21.3): put(S["whoosh"],x-.1,.5);put(S["stamp"],x+.1,.8)
    put(S["whoosh"],RT);M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix.wav"],input=M.tobytes())
    out="1_YouTube_Long_Thordi_Dipdo_16x9.mp4"
    e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i","mix.wav","-c:v","libx264","-preset","veryfast","-crf","21","-maxrate","5M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
    w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
    play(SA,"A",w);play(SB,"B",w)
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H},tpad=stop_mode=clone:stop_duration=1","-frames:v",str(int(IN*30)),"-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
    for _ in range(int(EN*FPS)): w(EC)
    e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,round(TOT,2))
