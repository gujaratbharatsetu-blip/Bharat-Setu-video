_bub={}
def bubble(e,s,hot=0):
    if (e,s) not in _bub:
        f=F(64);w=int(tl(s,f))+190;im=shadowed(w,130,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,160),65,fill=RED if hot else "white");q=emoji(e,84);im.alpha_composite(q,(60,95-q.height//2));txt(d,30+w/2+48,98,s,64,"white" if hot else DK);_bub[e,s]=np.array(im)
    return _bub[e,s]
em=lambda c,s:np.array(emoji(c,s))
P_=[(40,24),(430,24)]
def _wm(s,fr,t):
    k=t%5;x,y=P_[int(t//5)%2] if not s.V else (40,470);s.blit(fr,s.wm,x,y,.8*min(1,k/.4,(5-k)/.4))
Theme.watermark=_wm
def cv_(p): f=next(frames(p[0],p[1],1));return f
def wash(a,al=.86): q=cv2.GaussianBlur(cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA),(0,0),16);return cv2.addWeighted(q,1-al,np.full_like(q,255),al,0)
BXB=wash(cv_(("g.mp4",4)));WT=lambda:BXB.copy()
MapScene.PIN=(380,387);MS=MapScene(T);GT=tag("ગ્રાફિક્સ");PT=tag("પોલીસના જણાવ્યા મુજબ")
KL=box(560,190,lambda im,d,p:(txt(d,p+280,p+72,"કુકમા",120,RED),txt(d,p+280,p+155,"તાલુકો ભુજ, જિલ્લો કચ્છ",44,GR,0)))
def MAP(t,a,b): fr=MS.frame(t,a-.4,b);pop(fr,KL,W/2+430,H*.46-20,t-a-.3);return fr
# ---------- the bend: own top-view drawing
def bez(n=400):
    u=np.linspace(0,1,n)[:,None];p=[np.array(q,float) for q in((-160,900),(900,960),(1010,520),(1060,-160))]
    return (1-u)**3*p[0]+3*u*(1-u)**2*p[1]+3*u*u*(1-u)*p[2]+u**3*p[3]
PTH=bez()
def road():
    g=np.full((H,W,3),(168,206,226),np.uint8);r=np.random.default_rng(3)
    n=cv2.GaussianBlur(r.normal(0,60,(H//8,W//8)).astype(np.float32),(0,0),3);n=cv2.resize(n,(W,H))[...,None];g=np.clip(g+n*.9,0,255).astype(np.uint8)
    for _ in range(80):
        x,y=int(r.integers(0,W)),int(r.integers(0,H));z=int(r.integers(14,34))
        if np.hypot(*(PTH-(x,y)).T).min()<210: continue
        cv2.circle(g,(x+7,y+9),z,(130,164,184),-1,cv2.LINE_AA);cv2.circle(g,(x,y),z,(74,int(r.integers(118,150)),98),-1,cv2.LINE_AA);cv2.circle(g,(x-z//4,y-z//4),z//2,(96,164,120),-1,cv2.LINE_AA)
    q=[PTH.astype(np.int32)];cv2.polylines(g,q,False,(140,176,196),300,cv2.LINE_AA);cv2.polylines(g,q,False,(84,78,76),236,cv2.LINE_AA)
    for sgn in(-1,1):
        d_=np.gradient(PTH,axis=0);nn=np.stack([-d_[:,1],d_[:,0]],1)/np.hypot(*d_.T)[:,None];cv2.polylines(g,[(PTH+sgn*104*nn).astype(np.int32)],False,(235,240,240),5,cv2.LINE_AA)
    for i in range(0,400,16): cv2.polylines(g,[PTH[i:i+8].astype(np.int32)],False,(235,240,240),7,cv2.LINE_AA)
    return g
RD=road();RN=(lambda d_:np.stack([-d_[:,1],d_[:,0]],1)/np.hypot(*d_.T)[:,None])(np.gradient(PTH,axis=0))
def veh(L,w,c,truck=0):
    k=3;im=Image.new("RGBA",((L+40)*k,(w+40)*k));d=ImageDraw.Draw(im);R_=lambda a,c,r=0:d.rounded_rectangle([q*k for q in a],r*k,fill=c)
    R_((26,28,L+30,w+30),(0,0,0,90),24)
    if truck:
        R_((20,20,L-70,w+20),(196,120,40),8);[R_((x,24,x+8,w+16),(158,92,26)) for x in range(40,L-80,40)];R_((L-62,24,L+20,w+16),(186,34,30),16);R_((L-20,34,L+6,w+6),(170,210,232),8)
    else: R_((20,20,L+20,w+20),c,30);R_((L*.62,28,L*.62+34,w+12),(40,52,66),10);R_((50,30,74,w+10),(40,52,66),10);R_((80,32,L*.58,w+8),tuple(min(255,q+22) for q in c),10);R_((L+8,28,L+18,46),(255,240,170),4);R_((L+8,w-6,L+18,w+12),(255,240,170),4)
    return np.array(im.resize((L+40,w+40),Image.LANCZOS))
CAR,TRK=veh(196,92,(46,104,176)),veh(400,120,None,1)
def onroad(fr,a,u,off):
    i=int(np.clip(u,0,1)*399);x,y=PTH[i]+RN[i]*off;d_=PTH[min(399,i+3)]-PTH[max(0,i-3)];an=math.degrees(math.atan2(d_[1],d_[0]))
    q=np.array(Image.fromarray(a).rotate(-an,Image.BICUBIC,expand=True));T.blit(fr,q,x-q.shape[1]/2,y-q.shape[0]/2);return int(x),int(y)
SG_=box(430,120,lambda im,d,p:(d.rounded_rectangle((p,p,p+430,p+120),18,fill=(24,110,66)),txt(d,p+215,p+64,"કુકમાની ગોળાઈ",54,"white",mw=390)))
def tape(fr,u):
    if u<=0:return
    e=ease(u/.5);x1=int(W*e);o=np.zeros((90,W,3),np.uint8);o[:]=(40,205,250)
    for x in range(-100,W,120): cv2.fillPoly(o,[np.array([[x,90],[x+50,90],[x+100,0],[x+50,0]],np.int32)],(30,30,30),cv2.LINE_AA)
    fr[620:680,:x1]=o[15:75,:x1]
def GOL(t,a,b,s=None):
    fr=RD.copy();u=ease((t-a)/1.6)*.57;onroad(fr,CAR,u,62);pop(fr,SG_,560,430,t-a-.2);return fr
VIC=row_=None
row=lambda e,s,hot=0,w=1040,h=200,z=96:box(w,h,lambda im,d,p:(im.alpha_composite(emoji(e,120),(p+36,p+h//2-60)),txt(d,p+(w+130)/2,p+h/2+6,s,z,"white" if hot else DK,mw=w-230)),hot)
def GOL1(t,a,b): fr=GOL(t,a,b);tape(fr,t-B(21.1));T.blit(fr,GT,30,PH-60);return fr
def GOL0(t,a,b): fr=RD.copy();onroad(fr,CAR,.57,62);tape(fr,t+.6);T.blit(fr,GT,30,PH-60);return fr
def GOL2(t,a,b): fr=GOL(t,a,b);T.blit(fr,GT,30,PH-60);T.blit(fr,PT,230,PH-60);return fr
NH=hd("ચાર આરોપી, પોલીસના જણાવ્યા મુજબ");NM=[("વેરશી માલા રબારી",31.95),("અબ્દુલ ઇસ્માઇલ નોડે",33.35),("અલ્તાફ દાઉદ મંધરા",34.75),("ભરૂભા પ્રાગજી જાડેજા",36.3)]
NC=[box(1300,150,lambda im,d,p,n=n,i=i:(d.ellipse((p+30,p+30,p+120,p+120),fill=RED),txt(d,p+75,p+80,str(i+1),66,"white"),txt(d,p+170,p+80,n,82,DK,an="lm",mw=1090))) for i,(n,_) in enumerate(NM)]
def NAMES(t,a,b):
    fr=WT();T.blit(fr,NH,0,0,min(1,(t-a)/.2))
    for i,(q,(_,s)) in enumerate(zip(NC,NM)): pop(fr,q,W//2,285+i*180,t-B(s))
    return fr
MON=multi(hd("ઝઘડો શાનો?"),[(pan("💰","પૈસાની","લેતીદેતી",1),B(39.9)),(pan("⏳","ઘણા સમયથી","ચાલતો હતો"),B(41.75))],PT)
HIS=multi(hd("હિસાબ કેવી રીતે પતે?",RED),[(pan("📒","હિસાબ","ચોપડે પતે"),B(43.5)),(pan("🔪","અહીં","છરીથી!",1),B(45.2))])
# phone with the offer
PHN=np.array(emoji("💰",420))
LK=box(760,250,lambda im,d,p:(txt(d,p+380,p+95,"₹1,00,000",130,"white"),txt(d,p+380,p+200,"તૈયાર છે...",62,"white",0)),1);LV=box(560,130,lambda im,d,p:txt(d,p+280,p+70,"લેવા આવો!",76,DK))
def LURE(t,a,b,s1=None,s2=None,g=1):
    fr=WT();i=ease((t-a)/.35);T.blit(fr,PHN,190,270+(1-i)*300,i);u=t-a
    for k,e in enumerate("💸💵💸"): ph=(u*.5+k*.33)%1;T.blit(fr,MN[k%2],1500+90*k,820-ph*620,math.sin(ph*math.pi)*.9)
    pop(fr,LK,1040,370,t-(B(49.3) if s1 is None else s1));pop(fr,LV,1040,610,t-(B(50.5) if s2 is None else s2));T.blit(fr,PT,30,PH-60);return fr
MN=[em("💸",110),em("💵",110)]
def LURE0(t,a,b): return LURE(t,a-.3,b,2.6,3.6)
def qmark(z):
    im=Image.new("RGBA",(int(z*1.1),int(z*1.4)));ImageDraw.Draw(im).text((im.width/2,im.height/2),"?",font=F(z),fill=RED+(255,),anchor="mm",stroke_width=int(z*.05),stroke_fill="white");return np.array(im)
QM=qmark(420)
PLN=multi(hd("પહેલો પ્લાન આ નહોતો!",RED),[(pan("❓","પહેલો પ્લાન","શું હતો?",1),B(58.45)),(pan("🔪","બીજો પ્લાન","છરી"),B(59.0))],PT)
def PLN0(t,a,b):
    fr=WT();T.blit(fr,H0,0,0);pop(fr,P0A,560,500,t-a+.1);pop(fr,P0B,1360,500,t-a-.45);return fr
H0=layer(lambda im,d:None);P0A,P0B=pan("🔪","બીજો પ્લાન","છરી",0,640,560),pan("❓","પહેલો પ્લાન","કયો?",1,640,560)
GB_=cv2.convertScaleAbs(cv2.GaussianBlur(cv2.resize(cv_(("a.mp4",4)),(W,H)),(0,0),20),alpha=.6)
def QQ(t,a,b): fr=GB_.copy();z=1.05+.1*(t-a)/(b-a);q=cv2.resize(QM,None,fx=z,fy=z);T.blit(fr,q,W/2-q.shape[1]/2,390-q.shape[0]/2+10*math.sin(t*6),ease((t-a)/.25));return fr
NOT=tag("ગ્રાફિક્સ: આ પ્લાન હતો, આવું બન્યું નહોતું")
def TRU(t,a,b):
    fr=RD.copy();u=(t-a)/(B(65.75)-a);onroad(fr,CAR,.57+.04*u,62);onroad(fr,TRK,.08+.28*min(1,u)**.8,62)
    pop(fr,BBT,1420,380,t-a-.25);T.blit(fr,NOT,30,PH-60);return fr
BBT=bubble("🚛","મોટું વાહન મળ્યું હોત?",1)
FIL=multi(hd("તો ફાઈલ કઈ બનત?",RED),[(pan("📁","હત્યાની","ફાઈલ"),B(65.95)),(pan("🗂️","કે અકસ્માતની","ફાઈલ?",1),B(66.7))])
KH=multi(hd("કહેવત બદલવી પડશે!",RED),[(pan("💧","પાણી પહેલાં","પાળ"),B(72.4)),(pan("🚨","લોહી વહ્યા પછી","પાળ!",1),B(74.7))])
HS=lframe("assets/people/harsh_sanghavi_dycm_portrait.jpg",(130,40,830,840),525,600,"હર્ષભાઈ સંઘવી","નાયબ મુખ્યમંત્રી, ગૃહ વિભાગ")
def HSV(t,a,b):
    fr=WT();i=ease((t-a)/.35);T.blit(fr,HS,70-(1-i)*500,85,i);pop(fr,HR1,1250,380,t-B(78.1));pop(fr,HR2,1250,680,t-B(80.6));return fr
HR1,HR2=row("🚓","ગુના પછી: કલાકોમાં",0,1040,220),row("❓","ગુના પહેલાં: ડર ક્યાં?",1,1040,240)
P3=lambda *q:pan(*q,w=540,h=560)
PL4=multi(hd("અને કોઈને ખબર નહીં?"),[(P3("👥","ચાર જણ","પ્લાન બનાવે"),B(83.6)),(P3("🔄","પછી પ્લાન","બદલે"),B(85.45)),(P3("🤷","કોઈને ગંધ","પણ ન આવે?",1),B(86.2))])
CRT=multi(hd("આ વાત યાદ રાખજો"),[(pan("👮","આરોપો","પોલીસના"),B(88.1)),(pan("⚖️","છેલ્લો ફેંસલો","કોર્ટનો",1),B(89.5))])
DAR=multi(hd("ગુનેગારને ડર કોનો?",RED),[(pan("⚖️","કાયદાનો?","કે પછી..."),B(94.4)),(pan("🤷","કોઈનો","નહીં?",1),B(95.2))])
fn=dict(MAP=MAP,GOL1=GOL1,GOL0=GOL0,GOL2=GOL2,NAMES=NAMES,MON=MON,HIS=HIS,LURE=LURE,LURE0=LURE0,PLN=PLN,PLN0=PLN0,QQ=QQ,TRU=TRU,FIL=FIL,KH=KH,HSV=HSV,PL4=PL4,CRT=CRT,DAR=DAR)
g=lambda n,a,b:(n,None,B(a),B(b))
f_=lambda s,v,z0,z1,cx,cy,a,b:("t",("g" if s=="G" else s,v[0],v[1],z0,z1,cx,cy,0),a,b)
F2=lambda s,v,z0,z1,cx,cy,a,b:f_(s,v,z0,z1,cx,cy,B(a),B(b))
SA=[("GOL0",None,0,2.25),("LURE0",None,2.25,4.45),f_("a",(1,.9),1.0,1.12,640,420,4.45,5.85),("PLN0",None,5.85,7.6),("QQ",None,7.6,8.8),f_("o",(12.6,1),1.15,1.2,700,330,8.8,AL)]
SB=[g("MAP",13.42,16.25),g("GOL1",16.25,23.15),F2("g",(.3,.9),1.0,1.12,760,330,23.15,27.02),F2("a",(.2,.9),1.0,1.15,640,420,27.02,31.85),g("NAMES",31.85,37.78),g("MON",37.78,43.25),g("HIS",43.25,46.43),g("LURE",46.43,51.4),g("GOL2",51.4,54.4),F2("e",(.5,.9),1.05,1.25,600,380,54.4,58.15),("PLN",None,B(58.15),BS_),
("t",("o",BT[0],1,1.0,1.06,680,340,0),BS_,BE_),g("TRU",62.85,65.8),g("FIL",65.8,68.5),F2("b",(.1,.8),1.0,1.1,640,400,68.5,71.45),g("KH",71.45,76.2),g("HSV",76.2,83.05),g("PL4",83.05,87.8),g("CRT",87.8,91.05),g("DAR",91.05,96.1),F2("g",(4.5,.8),1.15,1.2,760,330,96.1,97.2),F2("g",(5.4,.8),1.0,1.06,700,340,97.2,100.0)]
LA=[(0,2.2,C_("કારમાં જ હત્યા!",[("કુકમાની ",0),("ગોળાઈ પાસે",1)])),(2.3,4.4,C_("₹1 લાખની લાલચ!",[("લેવા ",0),("બોલાવ્યા",1)])),(4.5,5.8,C_("મળ્યા છરીના ઘા!",[("ચાર ",0),("આરોપી",1)])),(7.7,8.75,C_("શું હતો એ પ્લાન?",[("જવાબ ",0),("અંદર છે",1)])),(8.9,AL+1,C_("જુઓ પૂરો અહેવાલ",[("પોલીસે શું કહ્યું, ",0),("સાંભળો",1)]))]
K=lambda a,b,x,*s:(B(a),B(b),C_(x,list(s)))
LB=[K(18.0,23.0,"કાનજી માતા (આહીર)",("રહે. ",0),("રતનાલ",1)),K(23.3,26.95,"પોલીસ કામે લાગી",("પશ્ચિમ કચ્છ ",0),("LCB, SOG, સ્થાનિક પોલીસ",1)),K(27.2,30.4,"ગણતરીના કલાકોમાં!",("સર્વેલન્સ અને ",0),("બાતમીદારો",1)),K(30.55,31.8,"4 આરોપી પકડાયા",("કુકમા ",0),("હત્યા કેસ",1)),K(51.6,54.3,"તેમની જ ગાડીમાં બેઠા",("કુકમાની ",0),("ગોળાઈ",1)),K(54.6,58.05,"ધારદાર છરીના ઘા",("પોલીસે રજૂ કરેલો ",0),("સીલબંધ સામાન",1)),
(BS_+.3,BE_-.1,C_("ડો. વિશ્વા શાહ",[("પશ્ચિમ કચ્છ ",0),("પોલીસ",1)])),K(68.7,71.3,"ઝડપથી પકડ્યા!",("એની નોંધ ",0),("લેવી પડે",1)),K(96.15,97.1,"કોમેન્ટમાં લખજો",("ડર ",0),("કોનો છે?",1)),K(97.35,101,"ભારત સેતુ બ્યુરો",("અહેવાલ: ",0),("ભુજ, કચ્છ",1))]
RIGHT=();CARDX=0;HITS=(31.95,33.35,34.75,36.3,39.9,41.75,43.5,45.2,49.3,50.5,58.45,59.0,63.1,65.95,66.7,72.4,74.7,78.1,80.6,83.6,85.45,86.2,88.1,89.5,94.4,95.2)
