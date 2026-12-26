# --- scenes: Gondal school, photo session in the cold
_c=np.array((250,226,200),np.float32);CB=(np.linspace(1.02,.86,H)[:,None,None]*_c[None,None]).clip(0,255).astype(np.uint8).repeat(W,1)
_r=np.random.default_rng(11);FL=[np.array(emoji("❄️",z)) for z in(34,52,74)];SN=[(_r.uniform(0,W),_r.uniform(0,H),_r.uniform(60,150),i%3) for i in range(34)]
def snow(fr,t):
    for x,y,v,k in SN: T.blit(fr,FL[k],(x+30*np.sin(t+x))%W,(y+v*t)%(H+80)-80,.75)
def kid(e,c):
    im=Image.new("RGBA",(230,400));d=ImageDraw.Draw(im);d.rounded_rectangle((62,300,102,398),12,fill=(50,56,84));d.rounded_rectangle((128,300,168,398),12,fill=(50,56,84));d.rounded_rectangle((36,168,194,322),44,fill=c);d.polygon([(100,170),(130,170),(122,250),(115,262),(108,250)],fill=RED);h=emoji(e,170);im.alpha_composite(h,(115-h.width//2,8));return np.array(im)
KA=[kid(e,(74,120,190)) for e in("👧","👦","🧒")];KB=kid("🥶",(74,120,190))
def kids(fr,t,tc,y=520,n=6):
    for i in range(n):
        x=190+i*215;cold=t>tc+i*.09;dx=5*np.sin(t*42+i*1.7) if cold else 0;T.blit(fr,KB if cold else KA[i%3],x+dx,y)
COL=[(B(19.45),pill(850,60,"ફોટો સેશન માટે",80),"pop"),(B(20.9),card2(330,230,1040,200,"ખુલ્લા ગ્રાઉન્ડમાં!","",110,48,RED,"📸"),"U"),(B(22.45),pill(1610,395,"એ પણ ઠંડીમાં!",60,(24,84,170)),"pop")]
def COLD(t,_):
    fr=CB.copy();cv2.rectangle(fr,(0,890),(W,H),(120,170,150),-1);snow(fr,t);kids(fr,t,B(22.4));show(fr,COL,t)
    d=t-B(20.0)
    if 0<=d<.22: fr=cv2.addWeighted(fr,.25+d*3.4,np.full_like(fr,255),.75-d*3.4,0)
    return fr
NUL=[(B(23.75),pill(850,90,"ઠંડી લાગતાં",70,(24,84,170)),"pop"),(B(24.5),card2(330,240,1040,340,"3થી 4 વિદ્યાર્થીઓ","બીમાર પડ્યાં હોવાની માહિતી",150,66),"U")]+[(B(25.6)+i*.25,layer(lambda im,i=i:em(im,"🤒",190,500+i*235,760)),"pop") for i in range(4)]
def NUM(t,_): fr=HB.copy();show(fr,NUL,t);return fr
def frame_(im):
    im.alpha_composite(shadowed(820,640,30,12,150,16),(410,180));d=ImageDraw.Draw(im);d.rectangle((440,210,1260,850),fill=(150,98,40));d.rectangle((470,240,1230,820),fill=(206,232,250))
SML=[(B(31.2),layer(frame_),"U"),(B(31.65),pill(850,70,"સ્માઈલ પ્લીઝ!",90),"pop"),(B(33.0),card2(300,865,1100,130,"પછી ભલે બાળક ધ્રૂજે!","",84),"U")]
KG=np.array(Image.fromarray(kid("😁",(74,120,190))).resize((345,600)));KC=np.array(Image.fromarray(KB).resize((345,600)));CAM=np.array(emoji("📸",240))
def SMILE(t,_):
    fr=CB.copy();snow(fr,t);show(fr,SML,t)
    if t>B(31.45):
        c=t>B(32.9);k=KC if c else KG;T.blit(fr,k[:575],680+(8*np.sin(t*44) if c else 0),245);T.blit(fr,CAM,1330,430)
    for x in(B(31.6),B(33.2)):
        d=t-x
        if 0<=d<.22: fr=cv2.addWeighted(fr,.25+d*3.4,np.full_like(fr,255),.75-d*3.4,0)
    return fr
DUL=[(B(39.15),pill(850,50,"વાલીનો સીધો સવાલ",64),"pop"),(B(41.15),card2(110,230,660,420,"ફોટો સેશન","સ્કૂલનું",104,80,DK),"L"),(B(41.3),layer(lambda im:em(im,"📸",150,440,205)),"pop"),(B(42.7),layer(lambda im:tx(ImageDraw.Draw(im),850,440,"તો",120,c=RED)),"pop"),(B(43.0),card2(930,230,660,420,"દવાખાનું","બાળકોને લઈ જવાં",104,66,DK),"R"),(B(43.2),layer(lambda im:em(im,"🏥",150,1260,205)),"pop"),(B(44.2),card2(400,720,900,220,"ફરજ કોની?","",170),"U")]
def DUTY(t,_): fr=HB.copy();show(fr,DUL,t);return fr
def phone(w=430,h=800):
    im=Image.new("RGBA",(w+60,h+60));im.alpha_composite(shadowed(w,h,30,56,170,14));d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),56,fill=(24,24,30));d.rounded_rectangle((46,46,14+w,14+h),44,fill=(38,52,92));c=30+w/2
    d.rounded_rectangle((c-60,62,c+60,84),11,fill=(24,24,30));tx(d,c,150,"ઇનકમિંગ કોલ",40,360,(200,210,235),0);d.ellipse((c-95,210,c+95,400),fill="white");e=emoji("🏫",130);im.alpha_composite(e,(int(c-e.width/2),305-e.height//2));tx(d,c,470,"સ્કૂલ",92,360,"white")
    for x,cl in((c-95,(214,40,50)),(c+95,(32,160,84))): d.ellipse((x-58,630,x+58,746),fill=cl);d.arc((x-30,668,x+30,728),200,340,fill="white",width=16)
    return Image.fromarray(np.array(im))
PH=phone();PHR=[np.array(PH.rotate(a,Image.BICUBIC,expand=False)) for a in(-4,-2,0,2,4)]
def pcard(y,l,z,c): return card2(760,y,850,210,l,"",z,48,c)
PHA=[(1.5,card2(1000,360,800,210,"દીકરી ખૂબ રડે છે!","",92,48,DK),"R"),(3.0,card2(1000,620,800,210,"તેડી જાઓ!","",140,48,RED),"pop")]
PHC=[(B(46.65),pcard(330,"\"તેડી જાઓ!\"",130,DK),"R"),(B(47.7),pcard(620,"જવાબદારી પૂરી?",106,RED),"pop")]
def PHONE(t,A):
    fr=(CB if A else HB).copy();u=t if A else t-B(45.4);r=(u%1.55)<1.1 and u<3.2;k=int(2+2*np.sin(u*2*np.pi*9)) if r else 2
    if r:
        for j in range(3): cv2.circle(fr,(460 if not A else 705,560),int(330+((u*1.6+j/3)%1)*260),(28,14,178),5,cv2.LINE_AA)
    T.blit(fr,PHR[k],215 if not A else 460,130 if not A else 140);show(fr,PHA if A else PHC,t);return fr
VSL=[(B(54.4),pill(850,50,"સ્કૂલ માટે મોટું શું?",88),"pop"),(B(57.1),card2(100,250,640,480,"","બાળકની તબિયત",80,78),"L"),(B(57.2),layer(lambda im:em(im,"🤒",230,428,430)),"pop"),(B(58.15),layer(lambda im:tx(ImageDraw.Draw(im),850,490,"કે",130,c=RED)),"pop"),(B(58.3),card2(960,250,640,480,"","સારો ફોટો?",80,78),"R"),(B(58.45),layer(lambda im:em(im,"🖼️",230,1288,430)),"pop"),(B(59.35),card2(420,790,860,170,"કોમેન્ટમાં લખજો","",96,48,RED,"💬"),"U")]
def VS(t,_): fr=HB.copy();show(fr,VSL,t);return fr
GS=dict(COLD=COLD,NUM=NUM,SMILE=SMILE,DUTY=DUTY,PHONE=PHONE,VS=VS)
# parent panel: portrait clip kept sharp on the right, points on the left
_g=cv2.VideoCapture("raw/g1.mp4").read()[1];PB_=cv2.addWeighted(cv2.GaussianBlur(T.fit(_g,.5,.47,1.),(0,0),22),.55,np.full((H,W,3),(60,40,30),np.uint8),.45,0)
PX=950
WHO=nplate(480,820,"વાલી","ધોરણ 6ની વિદ્યાર્થિનીના પિતા",800)
def lc(y,h,l1,l2,z1,c=RED,z2=52): return card2(60,y,840,h,l1,l2,z1,z2,c)
PA_=[(6.0,lc(400,250,"દીકરીએ કારણ કહ્યું","અને વાલી સીધા...",84,DK,56),"L"),(8.2,lc(690,250,"આચાર્યની ઓફિસે!","",100),"L")]
PC_=[(B(28.05),lc(330,280,"વાલીનો દાવો","આંકડો આનાથી પણ...",110,DK,60),"L"),(B(30.4),lc(660,230,"મોટો છે!","",140),"pop"),
(B(35.0),lc(400,290,"સ્કૂલને સવાલ","દીકરીના પિતાનો",120,RED,60),"L"),(B(35.6),WHO,"U"),(J1+.4,WHO,"U"),(J1+.6,lc(250,220,"ફોટો સેશન સ્કૂલનું","",92,DK),"L"),(J1+6.8,lc(510,250,"તો જવાબદારી કોની?","",96),"L")]
EDG=[(B(28),B(31.27)),(B(31.27),B(39)),(J1,K1)]
def PAR(f,t,A):
    fr=PB_.copy();cv2.rectangle(fr,(PX-10,0),(PX+618,H),(255,255,255),-1);fr[:,PX:PX+608]=f[:H]
    L=PA_ if A else [x for x in PC_ if any(a-.05<=x[0]<b and a-.05<=t<b for a,b in((B(28),B(31.2)),(B(34.7),J1),(J1,K1)))]
    show(fr,L,t);return fr
MapScene.PIN=(592,664);ms=MapScene(T);RAW=("g1","g2","fa")
N1,N2,N3=(.5,.475,1.),(.5,.47,1.18),(.42,.49,1.5)
SA=[("PHONE",0,3.75),("g1",3.75,5.75,(0,1),N1,N2),("fa",5.75,9.45,(35.0,1)),("g2",9.45,11.6,(0,.75),(.5,.745,1.),(.5,.74,1.25)),("g1",11.6,AL,(2.5,1),N2,N1)]
SC=[("MAP",0,B(16.3)),("g1",B(16.3),B(19.2),(1.,1),N1,N3),("COLD",B(19.2),B(23.6)),("NUM",B(23.6),B(27.85)),("fa",B(27.85),B(31.1),(8.1,1)),("SMILE",B(31.1),B(34.8)),("fa",B(34.8),J1,(22.5,1)),("fa",J1,K1,(b1[0],1)),
("DUTY",K1,B(45.25)),("PHONE",B(45.25),B(48.95)),("g2",B(48.95),B(52.4),(0,.6),(.5,.75,1.),(.5,.74,1.2)),("g1",B(52.4),B(54.3),(3.,1),N2,N1),("VS",B(54.3),B(60.3)),("g1",B(60.3),END,(0,1),N1,N2)]
C=T.card
LA=[(3.9,5.7,C("વાલી સ્કૂલે પહોંચ્યા",[("ફોન આવતાં જ ",0),("તાત્કાલિક",1)])),(9.6,11.55,C("એવું તે શું થયું?",[("આ ",0),("બાળકો સાથે",1)])),(11.75,AL+1,C("પૂરો અહેવાલ",[("જવાબ માટે ",0),("જુઓ",1)]))]
LC=[(.4,B(16.25),C("ગોંડલ",[("જિ. ",0),("રાજકોટ",1)])),(B(16.5),B(19.15),C("નામ મોટું, પણ...",[("વાલીનો ",0),("આક્ષેપ સાંભળો",1)])),(B(49.1),B(52.3),C("સ્કૂલનો પક્ષ?",[("હજી અમને ",0),("મળ્યો નથી",1)])),(B(52.55),B(54.25),C("મળશે તો બતાવીશું",[("સ્કૂલનો ",0),("જવાબ પણ",1)])),(B(60.5),END+1,C("જવાબ કોણ આપશે?",[("બાળકોની ",0),("જવાબદારી કોની",1)]))]
