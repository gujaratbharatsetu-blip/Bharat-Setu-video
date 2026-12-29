import sys,os
from sc import *
STILL=[float(x) for x in sys.argv[1:]];V=False;T=Theme(V,"વઢેરા, જાફરાબાદ");W,H=T.W,T.H;C_=T.card
T.watermark=lambda fr,t:(lambda w,k,p:T.blit(fr,T.wm,p[0],p[1],.75*min(1,k/.4,(5-k)/.4)))(T.wm.shape[1],t%5,[(60,150),(700,40),(60,230),(1000,40)][int(t//5)%4])
MapScene.PIN=(716,900);ms=MapScene(T)
AL,IN,V0=10.9,4.3,11.1;B=lambda v:v-V0;END=B(114.45);TOT=AL+IN+END+5.3
# clip,start,speed,t0,t1,zoom,cx,cy
SA=[("a",0,1,0,3.9,1.0,.5,.5),("k",0,1,3.9,5.7,1.05,.5,.5),("f",0,1,5.7,6.9,1.05,.5,.5),("g",0,1,6.9,9.4,1.05,.5,.45),("QB",0,1,9.4,AL)]
SC=[("MAP",0,1,0,B(14.3)),("a",4,1,B(14.3),B(17.45),1.0,.5,.5),("d",0,1,B(17.45),B(22.5),1.05,.45,.45),("h",0,1,B(22.5),B(27.5),1.05,.35,.45),
("g",3,1,B(27.5),B(32.0),1.05,.5,.45),("e",2,1,B(32.0),B(35.7),1.05,.5,.45),("i",0,1,B(35.7),B(38.6),1.05,.5,.45),("k",2,1,B(38.6),B(42.4),1.05,.5,.5),
("a",8,1,B(42.4),B(44.5),1.0,.5,.5),("b",0,1,B(44.5),B(48.6),1.0,.5,.5),("l",0,1,B(48.6),B(52.5),1.05,.5,.55),("e",8,1,B(52.5),B(60.7),1.05,.55,.45),("d",8,1,B(60.7),B(64.6),1.05,.5,.45),
("HIS",0,1,B(64.6),B(66.6)),("CST",0,1,B(66.6),B(69.7)),("CMP",0,1,B(69.7),B(78.06)),("PM",0,1,B(78.06),B(85.45)),("PRV",0,1,B(85.45),B(93.95)),
("c",0,1,B(93.95),B(97.1),1.0,.5,.5),("f",2,1,B(97.1),B(99.7),1.05,.5,.5),("g",5,1,B(99.7),B(103.0),1.05,.5,.45),("j",0,1,B(103.0),B(106.5),1.05,.5,.5),("a",10,1,B(106.5),END,1.0,.5,.5)]
CH="વઢેરા | જાફરાબાદ, અમરેલી"
LA=[(0,3.8,C_("દરિયામાં ખેતી!",[("જાફરાબાદના ",0),("દરિયામાં હવે...",1)],CH)),(4.0,6.75,C_("હળ વગર, જમીન વગર",[("તો ",0),("વાવ્યું શું?",1)],CH)),(6.95,9.3,C_("સરકાર ક્યાં છે?",[("કરોડોની ",0),("યોજનાવાળી",1)],CH)),(9.5,AL+1,C_("જુઓ પૂરો અહેવાલ",[("જવાબ ",0),("આગળ છે",1)],CH))]
L_=lambda a,b,l,s:(B(a),B(b),C_(l,s))
LC=[L_(11.3,14.2,"વઢેરા",[("તા. જાફરાબાદ, ",0),("જિ. અમરેલી",1)]),L_(14.5,17.3,"દરિયાઈ શેવાળની ખેતી",[("દરિયામાં ",0),("શરૂ થઈ",1)]),L_(17.6,22.3,"જીએચસીએલ ફાઉન્ડેશન",[("જીએચસીએલ કંપનીની ",0),("સી.એસ.આર. શાખા",1)]),
L_(22.7,27.3,"3 વર્ષથી કામ",[("પગડિયા માછીમારો માટે, ",0),("ફાઉન્ડેશનના કહેવા મુજબ",1)]),L_(27.6,31.8,"તાલીમ અને સાધન સહાય",[("સરકારી યોજનાનો ",0),("લાભ અપાવવામાં મદદ",1)]),L_(32.4,35.4,"ક્લાઈમાક્રૂ કંપની",[("સાથે મળીને ",0),("નવો પ્રયોગ",1)]),
L_(35.9,38.4,"8 પરિવારોને તાલીમ",[("ગામ ",0),("વઢેરા",1)]),L_(38.8,42.2,"વાંસના તરાપા",[("દોરીએ બાંધેલી ",0),("શેવાળ",1)]),L_(42.5,44.35,"તરાપો સીધો દરિયામાં!",[("ખેતર એટલે ",0),("દરિયો",1)]),
L_(44.7,48.9,"વૈકલ્પિક આવક મળશે",[("ફાઉન્ડેશનનો ",0),("દાવો",1)]),L_(49.2,52.35,"પર્યાવરણ સુધરશે",[("દરિયાઈ જીવોને રક્ષણ: ",0),("ફાઉન્ડેશનનો દાવો",1)]),
L_(94.2,97.0,"રસ્તો કંપનીએ બતાવ્યો",[("8 પરિવારને. ",0),("તો સરકાર?",1)]),L_(97.3,99.6,"મત્સ્યોદ્યોગ વિભાગને",[("અમારો સીધો ",0),("સવાલ",1)]),L_(99.9,102.9,"તાલીમ ક્યારે?",[("જાફરાબાદના ",0),("બાકીના માછીમારોને",1)]),
L_(103.2,106.4,"ખરીદશે કોણ?",[("શેવાળ પાકે પછી, ",0),("કયા ભાવે?",1)]),L_(106.8,110.6,"કોમેન્ટમાં લખજો",[("તમારા ગામને ",0),("કઈ યોજના મળી?",1)]),L_(110.9,114.45,"સૌજન્ય: જીએચસીએલ ફાઉન્ડેશન",[("વઢેરા, ",0),("જાફરાબાદ",1)])]
N1=States(T,names(T,"જીએચસીએલ કંપની",[("શ્રી પાંડે સાહેબ","જનરલ મેનેજર"),("શ્રી આરીફભાઈ","સિનિયર મેનેજર"),("રમેશભાઈ મકવાણા","સી.એસ.આર. હેડ")])[1:],[B(54.4),B(56.5),B(58.7)],B(60.6))
N2=States(T,names(T,"અમલીકરણની દેખરેખ",[("ભાવસિંહભાઈ વંશ","જીએચસીએલ ફાઉન્ડેશન"),("હનીફ કાળવાતર","જીએચસીએલ ફાઉન્ડેશન")])[1:],[B(60.8),B(62.8)],B(64.5))
RP=np.array(rep(.95));S1=tag("સ્રોત: મત્સ્યોદ્યોગ મંત્રાલય, ફેબ્રુઆરી 2026");S2=tag("સ્રોત: PIB, મત્સ્યોદ્યોગ મંત્રાલય");S3=tag("સ્રોત: ગુજરાત સરકાર")
# ---- graphic panels
def his():
    im,d=canvas(W,H,"હવે...");e=emoji("🧾",230);im.alpha_composite(e,(W//2-e.width//2,300));f=F(190);s="સરકારનો હિસાબ";w=tl(s,f)/2+70;d.rounded_rectangle((W/2-w,600,W/2+w,880),30,fill=RED);d.text((W/2,746),s,font=f,fill="white",anchor="mm");return bgr(im)
HIS=his()
def cst(n):
    im,d=canvas(W,H,"ગુજરાતનો દરિયાકાંઠો");e=emoji("🌊",230);im.alpha_composite(e,(260,440));d.text((1150,540),f"{n:,} કિમી",font=F(260),fill=RED,anchor="mm")
    if n>=2340: d.text((W/2,830),"આટલા લાંબા કાંઠે શેવાળની ખેતી કેટલી?",font=F(76),fill=DK,anchor="mm")
    return bgr(im)
CST={n:cst(n) for n in list(range(0,2340,90))+[2340]}
def cmp_(k):
    im,d=canvas(W,H,"શેવાળની ખેતીમાં કેટલા લોકો?");box(im,170,330,740,520,"7,230","તમિલનાડુ",DK,"🌿",on=k>0);box(im,1010,330,740,520,"378","ગુજરાત",RED,"🌿",on=k>1)
    if k>1: f=F(84);s="તમિલનાડુ સામે વીસમા ભાગ જેટલા!";w=tl(s,f)/2+50;d.rounded_rectangle((W/2-w,880,W/2+w,1000),26,fill=RED);d.text((W/2,944),s,font=f,fill="white",anchor="mm")
    return bgr(im)
CMP=[cmp_(0),cmp_(1),cmp_(2)]
def pm(n,k):
    im,d=canvas(W,H,"પ્રધાનમંત્રી મત્સ્ય સંપદા યોજના","ગુજરાત માટે મંજૂર પ્રોજેક્ટ");e=emoji("💰",210);im.alpha_composite(e,(200,470))
    d.text((1120,570),"?" if n<0 else f"₹{n} કરોડ+",font=F(250),fill=(214,215,220) if n<0 else RED,anchor="mm")
    if k: d.text((W/2,850),"એમાં શેવાળની ખેતી પણ આવે",font=F(84),fill=DK,anchor="mm")
    return bgr(im)
PMQ=pm(-1,0);PMN={n:pm(n,0) for n in list(range(0,897,39))+[897]};PM2=pm(897,1)
def prv(k):
    im,d=canvas(W,H,"કહેવત, સરકારી આવૃત્તિ");a=emoji("🪣",200);b=emoji("💧",170);im.alpha_composite(a,(620,290));im.alpha_composite(b,(1100,310));d.text((W/2,600),"કૂવામાં હોય તો હવાડામાં આવે",font=F(110),fill=DK,anchor="mm")
    if k:
        f=F(88);s=["કૂવામાં તો કરોડો છે સાહેબ...","વઢેરાના હવાડા સુધી કેટલું આવ્યું?"][k-1];w=tl(s,f)/2+50;d.rounded_rectangle((W/2-w,720,W/2+w,880),26,fill=RED if k==2 else DK);d.text((W/2,804),s,font=f,fill="white",anchor="mm")
    return bgr(im)
PRV=[prv(0),prv(1),prv(2)]
QBG=None;CUR='a'
def raw(cl,f,tc,t,s,part):
    global QBG,CUR
    CUR=cl
    t0,t1=s[3],s[4];u=t-t0;D=t1-t0
    if cl=="MAP": fr=ms.frame(t,t0,t1);return fr
    if cl=="QB":
        if QBG is None: QBG=cv2.convertScaleAbs(cv2.GaussianBlur(crop(one("l",1),W,H,1.2,.5,.5),(0,0),22),alpha=.55)
        return QBG.copy()
    if cl=="HIS": return HIS.copy()
    if cl=="CST": n=min(2340,int(2340*ease((u-.3)/1.6)/90)*90) if u<1.95 else 2340;fr=CST[n].copy();T.blit(fr,S3,36,36);return fr
    if cl=="CMP": fr=CMP[2 if t>=B(76.8) else 1 if t>=B(73.4) else 0].copy();T.blit(fr,S1,36,36);return fr
    if cl=="PM":
        if t<B(80.8): fr=PMQ.copy()
        elif t<B(84.0): n=min(897,int(897*ease((t-B(80.8))/1.0)/39)*39) if t<B(81.75) else 897;fr=PMN[n].copy()
        else: fr=PM2.copy()
        T.blit(fr,S2,36,36);return fr
    if cl=="PRV": fr=PRV[2 if t>=B(91.6) else 1 if t>=B(89.0) else 0].copy();T.blit(fr,G_,36,36);return fr
    z=s[5]*(1+.06*u/D);fr=sharp(crop(f,W,H,z,s[6],s[7]),.35)
    if part=="A": fr=cv2.addWeighted(fr,.7,cv2.cvtColor(cv2.cvtColor(fr,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.3,-3)
    return fr
def draw(fr,part,t):
    T.blit(fr,T.ov,0,0);(T.watermark(fr,t if part=="A" else AL+IN+t) if CUR in CL else None);T.cards(fr,LA if part=="A" else LC,t)
    if part=="C":
        N1.draw(fr,t);N2.draw(fr,t)
        if t>=B(111.0): i=ease((t-B(111.0))/.35);T.blit(fr,RP,20-(1-i)*700,20,i)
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
put(vs(0,10.85),0);put(load(R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"),AL);put(vs(V0,114.47),O)
put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
put(fade(bed(AL,.05),.3,.3),0);put(fade(bed(TOT-O,.05),.4,.6),O);put(S["stamp"],0,.9)
for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
HIT=[6,8,11,13,14]
for i,(a,_,_) in enumerate(LC): put(S["whoosh"],O+a,.9);put(S["stamp" if i in HIT else "ding"],O+a+.28,.9)
for v,k in((54.4,"ding"),(56.5,"ding"),(58.7,"ding"),(60.8,"ding"),(62.8,"ding"),(64.6,"whoosh"),(64.85,"boing"),(65.9,"stamp"),(66.6,"whoosh"),(68.6,"ding"),(69.7,"whoosh"),(73.4,"ding"),(76.8,"stamp"),(77.4,"boing"),(78.06,"whoosh"),(80.8,"ding"),(81.8,"stamp"),(84.0,"ding"),(85.45,"whoosh"),(85.7,"boing"),(89.0,"stamp"),(91.6,"stamp"),(93.6,"boing"),(111.0,"whoosh")): put(BOING if k=="boing" else S[k],O+B(v),.9)
M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix.wav"],input=M.tobytes())
out="1_YouTube_Long_Vadhera_Shevad_Kheti_16x9.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i","mix.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","6M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
play(SA,draw,raw,w,"A")
e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
play(SC,draw,raw,w,"C")
for _ in range(int(5.3*FPS)): w(EC)
e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,round(TOT,2))
