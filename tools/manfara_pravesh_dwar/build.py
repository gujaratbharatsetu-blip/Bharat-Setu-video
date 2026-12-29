import sys,os
from sc import *
STILL=[float(x) for x in sys.argv[1:]];V=False;T=Theme(V,"મનફરા, તા. ભચાઉ, કચ્છ");W,H=T.W,T.H;C_=T.card
T.watermark=lambda fr,t:(lambda w,k,p:T.blit(fr,T.wm,p[0],p[1],.75*min(1,k/.4,(5-k)/.4)))(T.wm.shape[1],t%5,[(60,150),(700,40),(60,230),(1000,40)][int(t//5)%4])
MapScene.PIN=(505,356);ms=MapScene(T)
AL,IN,V0=8.95,4.3,9.40;B=lambda v:v-V0;END=B(80.0);TOT=AL+IN+END+5.3
N="Manfara_Pravesh_Dwar"
# clip,start,speed,t0,t1,zoom,cx,cy
SA=[("g",0,1,0,3.65,1.0,.5,.22),("a",24.6,.9,3.65,5.95,1.05,.45,.55),("a",30.3,1,5.95,AL,1.05,.5,.55)]
SC=[("MAP",0,1,0,B(13.0)),("g",0,1,B(13.0),B(16.5),1.0,.5,.2),("a",31.0,1,B(16.5),B(17.65),1.05,.5,.55),("a",24.8,.9,B(17.65),B(18.75),1.05,.45,.55),
("a",10.5,1,B(18.75),B(21.6),1.05,.5,.5),("b",0,1,B(21.6),B(24.6),1.02,.55,.55),
("COST",0,1,B(24.6),B(30.5)),("DON",0,1,B(30.5),B(41.2)),("d",0,1,B(41.2),B(44.3),1.02,.4,.5),("THX",0,1,B(44.3),B(50.6)),
("a",19.0,1,B(50.6),B(53.1),1.05,.5,.5),("PRV",0,1,B(53.1),B(60.8)),("VS",0,1,B(60.8),B(69.3)),
("a",1.0,1,B(69.3),B(71.3),1.05,.5,.55),("g",0,1,B(71.3),B(75.45),1.0,.5,.3),("a",32.5,1,B(75.45),B(76.75),1.05,.5,.55),("b",0,1,B(76.75),END,1.1,.5,.55)]
LA=[(0,3.5,C_("લાખોનો ભવ્ય પ્રવેશદ્વાર!",[("કચ્છના ",0),("એક ગામમાં",1)])),(3.75,5.85,C_("ન ટેન્ડર, ન ગ્રાન્ટની રાહ!",[("કચ્છનું ",0),("એક ગામ",1)])),(6.05,AL+1,C_("ખર્ચ ઉપાડ્યો કોણે?",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
LC=[(B(9.5),B(12.9),C_("ગામ મનફરા",[("તા. ભચાઉ, ",0),("જિ. કચ્છ",1)])),(B(13.2),B(16.4),C_("ભવ્ય પ્રવેશદ્વાર",[("ગામના મોઢે ",0),("હવે ઊભો છે",1)])),(B(16.6),B(17.6),C_("ઢોલ વાગ્યા",[("વાજતે ",0),("ગાજતે",1)])),(B(17.7),B(18.7),C_("રિબન કપાઈ",[("દ્વારનું ",0),("લોકાર્પણ",1)])),
(B(18.85),B(21.5),C_("માનવ મહેરામણ",[("ગામેગામથી ",0),("ઊમટી પડ્યો",1)])),(B(21.8),B(24.5),C_("સૌ હાજર!",[("ભાઈઓ, બહેનો, ",0),("વડીલો",1)])),
(B(41.4),B(44.2),C_("ભવ્ય સ્વાગત અને સન્માન",[("દાતા ",0),("પરિવારનું",1)])),(B(51.0),B(53.0),C_("હવે જરા સરકાર તરફ",[("સવાલ ",0),("સરકારને",1)])),
(B(69.5),B(71.2),C_("ગાંધીનગરને સીધો સવાલ",[("સીધો ",0),("સવાલ",1)])),(B(71.5),B(75.35),C_("વિકાસ કોણ બનાવશે?",[("દરવાજો ",0),("દાતા બનાવે, તો...",1)])),(B(75.6),B(76.7),C_("કોમેન્ટમાં લખજો",[("તમારો ",0),("જવાબ શું?",1)]))]
def rep2(z=1.):
    a,n,t=("અહેવાલ","એન. વિશ્વકર્મા","કચ્છ જિલ્લા પત્રકાર");f,g,k=F(48*z,0),F(60*z),F(44*z,0);A=int(tl(a,f)+56*z);w=A+int(max(tl(n,g),tl(t,k))+76*z);h=int(156*z);p=30
    im=shadowed(w,h,p,16);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),16,fill="white");d.rounded_rectangle((p,p,p+A,p+h),16,fill=RED);d.rectangle((p+A-18,p,p+A,p+h),fill=RED);d.text((p+A/2,p+h/2+3),a,font=f,fill="white",anchor="mm");m=p+A+(w-A)/2;d.text((m,p+h*.30),n,font=g,fill=DK,anchor="mm");d.text((m,p+h*.72),t,font=k,fill=RED,anchor="mm");return im
RP=np.array(rep2(.95))
def ctext(d,y,s,z,col,b=1,mw=None,cx=None):
    f=F(z,b);mw=mw or W-200
    while tl(s,f)>mw: f=F(f.size-3,b)
    d.text((cx or W/2,y),s,font=f,fill=col,anchor="mm")
def pillt(d,y,s,z,cx=None):
    f=F(z);cx=cx or W/2
    while tl(s,f)>W-300: f=F(f.size-3)
    w=tl(s,f)/2+56;h=f.size*.85;d.rounded_rectangle((cx-w,y-h,cx+w,y+h),28,fill=RED);d.text((cx,y+4),s,font=f,fill="white",anchor="mm")
def cost(n,done=0):
    im,d=canvas(W,H,"ખર્ચ કેટલો? અને કોનો?");e=emoji("💰",230);im.alpha_composite(e,(300,430))
    if n<0: d.text((1150,560),"?",font=F(330),fill=(214,215,220),anchor="mm")
    elif not done: ctext(d,550,f"રૂ. {n:g} લાખ",230,RED,cx=1160,mw=1150)
    else: ctext(d,520,"રૂ. 9.5 થી 10 લાખ",190,RED,cx=1160,mw=1180);ctext(d,720,"અંદાજે, પ્રવેશદ્વારનો ખર્ચ",70,DK,0,cx=1160,mw=1100)
    return bgr(im)
CQ=cost(-1);CN={k:cost(k/2) for k in range(0,19)};CF=cost(0,1)
GP=Image.open("raw/p8.jpg").convert("RGB")
def inset(im,x,y,w,h):
    g=GP.crop((40,330,860,330+int(820*h/w)));g=g.resize((w,h),Image.LANCZOS);m=Image.new("L",(w,h));ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),26,fill=255);s=shadowed(w,h,30,26);im.alpha_composite(s,(x-30,y-30));im.paste(g,(x,y),m)
def don(k):
    im,d=canvas(W,H,"દ્વાર કોણે બનાવી આપ્યો?");inset(im,150,250,620,700);cx=1310
    if k==0: d.text((cx,600),"?",font=F(330),fill=(214,215,220),anchor="mm")
    else:
        pillt(d,310,"દાતા પરિવાર",54,cx);ctext(d,440,"માતુશ્રી લક્ષ્મીબેન",104,RED,cx=cx,mw=1000);ctext(d,560,"ગોપાલજી શીવજી ગડા પરિવાર",84,RED,cx=cx,mw=1020)
    if k==2:
        d.line((cx-430,650,cx+430,650),fill=(214,215,220),width=4);e=emoji("🙏",80);im.alpha_composite(e,(int(cx-250),672));d.text((cx+40,715),"સ્મૃતિમાં",font=F(60,0),fill=GR,anchor="mm")
        ctext(d,815,"સ્વ. લક્ષ્મીબેન ગોપાલજી શીવજી ગડા",62,DK,cx=cx,mw=1020);ctext(d,905,"સ્વ. ગોપાલજી શીવજી ગડા",62,DK,cx=cx,mw=1020)
    return bgr(im)
DON=[don(0),don(1),don(2)]
def thx(k):
    im,d=canvas(W,H,"મનફરા ગામ વતી આભાર","નિઃસ્વાર્થ સેવા બદલ");c,dd,p=base(1300,230);ctext(dd,p+85,"હીરૂબેન ખાનાભાઈ પરમાર",84,RED,cx=p+650,mw=1200);ctext(dd,p+175,"સરપંચ, મનફરા ગ્રામ પંચાયત",50,GR,0,cx=p+650,mw=1200);im.alpha_composite(c,(310-p,340-p))
    if k:
        d.text((W/2,640),"હસ્તે",font=F(52,0),fill=RED,anchor="mm")
        for i,n in enumerate(["નરેન્દ્રસિંહ એમ. જાડેજા","અમરશીભાઈ વી. પીરાણા","મેઘાભાઈ જે. ઉસેટીયા","હમીરભાઈ કે. પરમાર"]):
            x=310+(i%2)*670;y=700+(i//2)*130;c,dd,p=base(630,104);dd.rounded_rectangle((p,p,p+14,p+104),7,fill=RED);ctext(dd,p+55,n,48,DK,cx=p+322,mw=580);im.alpha_composite(c,(x-p,y-p))
    return bgr(im)
THX=[thx(0),thx(1)]
def prv(k):
    im,d=canvas(W,H,"કહેવત, સરકારી આવૃત્તિ")
    if k>=1: e=emoji("🤲",200);im.alpha_composite(e,(int(W/2-100),270));ctext(d,580,"દાન દીધે ધન ના ઘટે",130,DK)
    if k>=2: e=emoji("🗂️",120);im.alpha_composite(e,(int(W/2-60),660));pillt(d,870,"ગ્રાન્ટ દીધા વગર ફાઈલ પણ નથી ઘટતી!",86)
    return bgr(im)
PRV=[prv(0),prv(1),prv(2)]
def vs(k):
    im,d=canvas(W,H,"ગામડાંને કોણ શું આપે છે?");ctext(d,300,"એક પરિવાર",64,DK,cx=540,mw=700);ctext(d,300,"કરોડોના બજેટવાળી સરકાર",64,DK,cx=1380,mw=720)
    box(im,170,360,740,560,"રૂ. 10 લાખ","ખર્ચીને ગામને દરવાજો",RED,"🚪");box(im,1010,360,740,560,"ભાષણ?","ગામડાંને શું આપે છે?",RED,"🎤",on=k>0);d2=ImageDraw.Draw(im);d2.text((W/2,640),"VS",font=F(70),fill=GR,anchor="mm");return bgr(im)
VSS=[vs(0),vs(1)]
QBG=None;CUR='a'
def raw(cl,f,tc,t,s,part):
    global QBG,CUR
    CUR=cl
    t0,t1=s[3],s[4];u=t-t0;D=t1-t0
    if cl=="MAP": fr=ms.frame(t,t0,t1);T.blit(fr,G_,36,36);return fr
    if cl=="COST":
        if t<B(27.96): return CQ.copy()
        q=ease((t-B(27.96))/.9);return (CF if q>=.999 else CN[int(q*18)]).copy()
    if cl=="DON": return DON[2 if t>=B(36.64) else 1 if t>=B(32.5) else 0].copy()
    if cl=="THX": return THX[1 if t>=B(46.92) else 0].copy()
    if cl=="PRV": return PRV[2 if t>=B(57.14) else 1 if t>=B(53.9) else 0].copy()
    if cl=="VS": return VSS[1 if t>=B(68.5) else 0].copy()
    cy=s[7]+(.22*u/D if cl=="g" else 0);z=s[5]*(1+.06*u/D);fr=sharp(crop(f,W,H,z,s[6],cy))
    if part=="A": fr=cv2.addWeighted(fr,.7,cv2.cvtColor(cv2.cvtColor(fr,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.3,-3)
    return fr
def draw(fr,part,t):
    T.blit(fr,T.ov,0,0);(T.watermark(fr,t if part=="A" else AL+IN+t) if CUR in CL else None);T.cards(fr,LA if part=="A" else LC,t)
    if part=="C" and t>=B(76.9): i=ease((t-B(76.9))/.35);T.blit(fr,RP,20-(1-i)*700,20,i)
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
vo=load("voice.wav");vs_=lambda a,b:fade(vo[int(a*SR):int(b*SR)])
put(vs_(0,8.9),0);put(load(R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"),AL);put(vs_(V0,79.98),O)
put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
band=load("raw/a.mp4",27.5,36.7,"loudnorm=I=-16:TP=-1.5")
put(fade(band[:int(AL*SR)],.05,.5),0,.11);put(fade(band[int(2*SR):int(7.4*SR)],.3,.8),O+B(16.3),.13)
put(fade(bed(AL,.05),.3,.3),0);put(fade(bed(TOT-O,.05),.4,.6),O);put(S["stamp"],0,.9)
for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
HIT=[1,4,6,8,9]
for i,(a,_,_) in enumerate(LC): put(S["whoosh"],O+a,.9);put(S["stamp" if i in HIT else "ding"],O+a+.28,.9)
for v,k in((24.6,"whoosh"),(27.96,"ding"),(28.9,"stamp"),(30.5,"whoosh"),(32.5,"stamp"),(36.64,"ding"),(44.3,"whoosh"),(44.6,"ding"),(46.92,"ding"),(53.1,"whoosh"),(53.9,"ding"),(57.14,"stamp"),(60.2,"boing"),(60.8,"whoosh"),(61.1,"ding"),(68.5,"stamp"),(68.95,"boing"),(76.9,"whoosh")): put(BOING if k=="boing" else S[k],O+B(v),.9)
M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix.wav"],input=M.tobytes())
out=f"1_YouTube_Long_{N}_16x9.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i","mix.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","6M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
play(SA,draw,raw,w,"A")
e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
play(SC,draw,raw,w,"C")
for _ in range(int(5.3*FPS)): w(EC)
e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,round(TOT,2))
