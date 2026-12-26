import sys,os
from gfx import *
from repcard import rep
V=0;T=Theme(V,"ધોરાજી, જિ. રાજકોટ");W,H=T.W,T.H
AL,IN=10.95,4.3;V0,C1,C2=12.02,31.02,32.0;b1=(41.47,48.12);G=.12
J1=C1-V0+G;K1=J1+b1[1]-b1[0]+G
def B(v): return v-V0 if v<=C1 else K1+v-C2
END=B(86.75)+1.2;TOT=AL+IN+END+5.3
def cvt(im): return cv2.cvtColor(np.array(im),cv2.COLOR_RGB2BGR)
S3=cv2.resize(cv2.imread("s3.png"),None,fx=3,fy=3,interpolation=cv2.INTER_LANCZOS4)
_yy,_xx=np.mgrid[0:H,0:W].astype(np.float32);_v=1-.28*(((_xx-W/2)/W)**2+((_yy-H/2)/H)**2)*2
HB=(np.array((224,236,243),np.float32)[None,None]*_v[...,None]).clip(0,255).astype(np.uint8)
_n=np.random.default_rng(3).normal(0,4,(H//2,W//2)).astype(np.float32);HB=np.clip(HB.astype(np.float32)+cv2.resize(_n,(W,H))[...,None],0,255).astype(np.uint8)
FB=cv2.addWeighted(cv2.GaussianBlur(T.fit(S3,.5,.35,1.1),(0,0),14),.42,np.full((H,W,3),(18,16,20),np.uint8),.58,0)
GN=(20,122,62)
def fitf(s,z,mw,b=1):
    f=F(z,b)
    while tl(s,f)>mw: f=F(f.size-2,b)
    return f
def tx(d,x,y,s,z,mw=9999,c=DK,b=1,an="mm",st=0): d.text((x,y),s,font=fitf(s,z,mw,b),fill=c,anchor=an,stroke_width=st,stroke_fill="white")
def layer(fn):
    im=Image.new("RGBA",(W,H));fn(im);bb=im.getbbox();return np.array(im.crop(bb)),bb[0],bb[1]
def box(im,x,y,w,h,r=22,bar=1,fill="white"):
    im.alpha_composite(shadowed(int(w),int(h),30,r,140,12),(int(x)-30,int(y)-30));d=ImageDraw.Draw(im);d.rounded_rectangle((x,y,x+w,y+h),r,fill=fill)
    if bar: d.rounded_rectangle((x,y,x+18,y+h),9,fill=RED)
    return d
def em(im,c,s,cx,cy): e=emoji(c,s);im.alpha_composite(e,(int(cx-e.width/2),int(cy-e.height/2)))
def show(fr,L,t):
    for a,(im,x,y),k in L:
        if t<a: continue
        i=ease((t-a)/.32)
        if k=="pop":
            z=1.45-.45*i
            if z>1.004: q=cv2.resize(im,None,fx=z,fy=z);T.blit(fr,q,x-(q.shape[1]-im.shape[1])/2,y-(q.shape[0]-im.shape[0])/2,i)
            else: T.blit(fr,im,x,y)
        else: T.blit(fr,im,x+(1-i)*({"R":260,"L":-260,"U":0}[k]),y+((1-i)*160 if k=="U" else 0),i)
def person(p,h,left,crop=None):
    p=Image.open(p);p=p.resize((int(p.width*h/p.height),h),Image.LANCZOS)
    def f(im):
        x=left;y=H-T.bh-h;g=Image.new("L",(W,H));g.paste(p.getchannel("A"),(x,y+6));s=Image.new("RGBA",(W,H));s.putalpha(g.filter(ImageFilter.GaussianBlur(16)).point(lambda v:int(v*.5)));im.alpha_composite(s);im.paste(p,(x,y),p)
    return layer(f)
def nplate(cx,y,n,r,w=700):
    def f(im): d=box(im,cx-w/2,y,w,138,16);tx(d,cx+8,y+50,n,66,w-70,RED);tx(d,cx+8,y+106,r,42,w-70,DK,0)
    return layer(f)
def pill(cx,y,s,z,bg=RED,fg="white"):
    def f(im): w=tl(s,F(z))+70;d=box(im,cx-w/2,y,w,z*1.7,int(z*.5),0,bg);d.text((cx,y+z*.88),s,font=F(z),fill=fg,anchor="mm")
    return layer(f)
def card2(x,y,w,h,l1,l2,z1=100,z2=48,c=RED,e=None):
    def f(im):
        d=box(im,x,y,w,h);m=x+w/2+8+(70 if e else 0);mw=w-90-(150 if e else 0)
        if e: em(im,e,110,x+100,y+h/2)
        tx(d,m,y+h*(.38 if l2 else .52),l1,z1,mw,c)
        if l2: tx(d,m,y+h*.78,l2,z2,mw,GR,0)
    return layer(f)
GR_=pill(100,H-T.bh-60,"ગ્રાફિક્સ",26,(60,60,68));DG={}
def digits(fr,s,cx,cy,z,c):
    k=(s,z,c)
    if k not in DG:
        f=F(z);w=int(tl(s,f))+40;im=Image.new("RGBA",(w,int(z*1.7)));ImageDraw.Draw(im).text((w/2,z*.85),s,font=f,fill=c,anchor="mm");DG[k]=np.array(im)
    a=DG[k];T.blit(fr,a,cx-a.shape[1]/2,cy-a.shape[0]/2)
def comma(n):
    s=str(n)
    if len(s)<=3:return s
    h,t=s[:-3],s[-3:];p=[]
    while h: p.insert(0,h[-2:]);h=h[:-2]
    return ",".join(p)+","+t
def cnt(t,a,b,n): p=min(1,max(0,(t-a)/(b-a)));p=1-(1-p)**3;return int(round(n*p))
# --- scenes
NL=[(B(14.35),card2(260,190,1240,470,"","")  ,"U"),(B(14.45),pill(880,150,"ધોરાજી નગરપાલિકાની દરખાસ્ત",60),"pop"),(B(14.96),layer(lambda im:(em(im,"🗑️",150,365,430),em(im,"💰",150,1395,430))),"pop"),(B(16.9),pill(880,700,"કચરાના નિકાલ માટે!",76,"white",RED),"pop")]
def NUM(t):
    fr=HB.copy();show(fr,NL,t)
    if t>B(14.6): digits(fr,"₹"+comma(cnt(t,B(14.9),B(16.6),3200000)),880,425,138,RED);
    if t>B(16.2): digits(fr,"32 લાખ રૂપિયા",885,585,72,DK)
    return fr
def book(im):
    d=ImageDraw.Draw(im);im.alpha_composite(shadowed(1240,560,30,20,150,16),(220,210));d.rounded_rectangle((235,225,1505,815),18,fill=(128,28,34))
    for x0,x1 in((260,866),(874,1480)):
        d.rounded_rectangle((x0,240,x1,795),10,fill=(255,253,246))
        for y in range(330,790,56): d.line((x0+20,y,x1-20,y),fill=(196,214,236),width=3)
        d.line((x0+90,240,x0+90,795),fill=(238,150,150),width=3)
    d.rectangle((862,236,878,800),fill=(208,200,188));tx(d,600,290,"પાલિકાનો ચોપડો",58,430,RED);tx(d,600,386,"સ્થળ: ડમ્પિંગ સાઇટ",44,430,DK,0);tx(d,600,470,"વસ્તુ: કચરો",44,430,DK,0);tx(d,600,556,"જથ્થો: સામે જુઓ",44,430,DK,0)
BKL=[(B(17.55),layer(book),"U"),(B(20.9),pill(1185,690,"એવો દાવો!",62),"pop")]
TRK=layer(lambda im:em(im,"🚛",130,100,100))[0]
def BOOK(t):
    fr=HB.copy();show(fr,BKL,t)
    if t>B(18.2): digits(fr,comma(cnt(t,B(18.6),B(20.1),8000)),1200,440,190,RED);digits(fr,"ટન કચરો",1200,600,84,DK)
    for i in range(6): 
        x=W-(t-B(17.8))*330+i*300
        if t>B(17.8): T.blit(fr,TRK,x,860)
    return fr
SPR=[Image.new("RGBA",(1,1))]
AL_=[(B(32.0)-.1,person("mk.png",690,850),"R"),(B(33.4),nplate(1400,840,"ધાર્મિક માથુકિયા","આમ આદમી પાર્ટીના નેતા"),"U"),(B(34.6),pill(470,190,"આક્ષેપ",84),"pop"),(B(35.6),card2(70,370,820,230,"₹32 લાખ","દરખાસ્તની રકમ",130,50,RED,"💰"),"L"),(B(36.5),layer(lambda im:em(im,"⬇️",90,480,665)),"pop"),(B(37.0),card2(70,730,820,210,"સીધા ખિસ્સામાં?","\"કાવતરું છે\": માથુકિયા",92,48,DK,"👖"),"L")]
def AAP(t): fr=HB.copy();show(fr,AL_,t);return fr
HL=[(B(44.0),person("hp.png",830,-40),"L"),(B(45.6),nplate(620,830,"વિઠ્ઠલ હિરપરા","ભાજપના પૂર્વ શહેર મંત્રી",760),"U"),(B(47.4),pill(1300,190,"એક જ જગ્યા, ત્રણ વાર!",50),"pop"),
(B(48.4),card2(1000,300,660,150,"₹5 લાખ","",96,48,DK,"1️⃣"),"R"),(B(49.6),card2(1000,475,660,150,"₹40-45 લાખ","",96,48,DK,"2️⃣"),"R"),(B(51.5),card2(1000,650,660,150,"₹32 લાખ","",96,48,RED,"3️⃣"),"R"),(B(53.5),pill(1330,850,"પહેલાંના લાખો ગયા ક્યાં?",64),"pop")]
def HIR(t): fr=HB.copy();show(fr,HL,t);return fr
def man_(c,hand):
    im=Image.new("RGBA",(200,260));d=ImageDraw.Draw(im);d.ellipse((62,60,138,136),fill=c);d.pieslice((30,142,170,330),180,360,fill=c)
    if hand: d.line((158,190,176,96),fill=c,width=26);e=emoji("✋",62);im.alpha_composite(e,(138,32))
    return np.array(im)
M0,M1=man_((150,152,160,255),0),man_((*RED,255),1);HANDS=[1,4,8,11]
SBL=[(B(55.4),pill(900,130,"પાલિકાની સામાન્ય સભા",66),"pop"),(B(57.0),card2(430,770,980,210,"ભાજપના પણ અમુક સભ્યો","દરખાસ્તના વિરોધમાં",88,56),"U")]
def SAB(t):
    fr=HB.copy()
    for i in range(12):
        r,c=divmod(i,6);x=250+c*225;y=250+r*245;k=HANDS.index(i) if i in HANDS else -1;hot=k>=0 and t>B(56.7)+k*.22
        T.blit(fr,M1 if hot else M0,x,y,ease((t-B(55.35)-i*.03)/.3))
    show(fr,SBL,t);return fr
def sacks(n,cols,s):
    im=Image.new("RGBA",(cols*int(s*.8)+60,int(s*4.2)));i=0;row=0;c=cols
    while i<n and c>0:
        for k in range(c):
            if i>=n: break
            e=emoji("🗑️",s);im.alpha_composite(e,(int(30+row*s*.4+k*s*.8),int(im.height-s*(1+row*.72))));i+=1
        row+=1;c-=1
    return im
def pan(l1,l2,c,st):
    im=Image.new("RGBA",(720,700));im.alpha_composite(st,((720-st.width)//2,430-st.height));d=ImageDraw.Draw(im);d.pieslice((90,340,630,520),0,180,fill=(96,98,108));d.rounded_rectangle((80,424,640,446),10,fill=(60,62,72))
    d.rounded_rectangle((110,540,610,690),18,fill="white",outline=c,width=6);tx(d,360,588,l1,66,460,c);tx(d,360,650,l2,42,460,GR,0);return np.array(im)
PA=pan("8,000 ટન","ચોપડે (દાવો)",DK,sacks(15,5,118));PB=pan("25-30 ટન","સ્થળ પર (આક્ષેપ)",RED,sacks(1,1,110));PQ=pan("? ટન","સ્થળ પર",RED,Image.new("RGBA",(10,10)))
VN=layer(lambda im:(lambda d:(em(im,"🗣️",84,560,100),tx(d,990,78,"દિનેશ વોરા",64,640,RED),tx(d,990,136,"ધોરાજી શહેર કોંગ્રેસ પ્રમુખ",42,640,DK,0)))(box(im,480,28,880,146,16)))
SCL=[(B(60.7),VN,"U")]
def SCALE(t):
    fr=HB.copy();hit=t-B(64.95);a=14*ease((t-B(59.2))/.6) if hit<0 else 14+7*ease(hit/.5)+1.6*np.exp(-hit*2.2)*np.sin(hit*9)
    cx,cy,L=900,395,440;r=np.deg2rad(a);lx,ly=cx-L*np.cos(r),cy+L*np.sin(r);rx,ry=cx+L*np.cos(r),cy-L*np.sin(r);g=(72,62,60)
    cv2.rectangle(fr,(cx-14,cy),(cx+14,960),g,-1,cv2.LINE_AA);cv2.ellipse(fr,(cx,975),(190,34),0,0,360,g,-1,cv2.LINE_AA)
    cv2.line(fr,(int(lx),int(ly)),(int(rx),int(ry)),g,24,cv2.LINE_AA);cv2.circle(fr,(cx,cy),32,(28,14,178),-1,cv2.LINE_AA)
    def hang(x,y,p,drop):
        X,Y=x-360,y+drop-424
        for q in(-250,250): cv2.line(fr,(int(x),int(y)),(int(x+q),int(y+drop)),(110,104,102),6,cv2.LINE_AA)
        T.blit(fr,p,X,Y)
    hang(lx,ly,PA,180);hang(rx,ry,PB if hit>=0 else PQ,300)
    if t<B(60.6): z=pill(900,30,"અને હવે... એ આંકડો!",80);T.blit(fr,z[0],z[1],z[2],ease((t-B(58.95))/.25))
    show(fr,SCL,t);return fr
PRL=[(B(66.9),pill(850,110,"આક્ષેપ સાચો હોય તો ગણિત આવું થાય",54,(60,60,68)),"pop"),(B(67.6),card2(150,250,640,220,"₹32 લાખ","દરખાસ્ત",120,50,DK),"L"),(B(68.4),layer(lambda im:tx(ImageDraw.Draw(im),850,360,"÷",150,c=RED)),"pop"),(B(68.6),card2(910,250,640,220,"30 ટન","સ્થળ પરનો કચરો (આક્ષેપ)",120,46,DK),"R"),(B(69.7),card2(330,540,1040,270,"₹1 લાખથી વધુ","એક ટન કચરાનો ભાવ! (આશરે ₹1.07 લાખ)",150,54,RED),"U")]
def gold(im):
    d=ImageDraw.Draw(im);tx(d,900,200,"આ કચરો છે, કે સોનું?",130,1100,RED,st=8);em(im,"🗑️",380,520,560);x,y=1000,470
    d.polygon([(x+60,y),(x+440,y),(x+500,y+190),(x,y+190)],fill=(246,190,44));d.polygon([(x+60,y),(x+440,y),(x+400,y-50),(x+110,y-50)],fill=(255,222,110));d.polygon([(x+440,y),(x+500,y+190),(x+455,y+120),(x+400,y-50)],fill=(214,150,20));tx(d,x+250,y+100,"999.9",84,c=(150,96,8))
    em(im,"✨",110,x+30,y-60);em(im,"✨",90,x+510,y+40);tx(d,900,560,"=",170,c=DK);tx(d,1250,740,"?",0+130,c=RED);tx(d,520,810,"₹1.07 લાખ / ટન*",60,600,DK);tx(d,960,960,"*આક્ષેપના આંકડા પરથી ભારત સેતુની ગણતરી",36,1200,GR,0)
GO=[(B(71.95),layer(gold),"pop")]
def PRICE(t): fr=HB.copy();show(fr,PRL if t<B(71.95) else GO,t);return fr
def form(im):
    d=box(im,480,110,860,800,16,0);d.rectangle((480,110,1340,230),fill=(60,60,68));tx(d,910,172,"પાલિકાનો જવાબ",76,700,"white")
    for i,s in enumerate(["8,000 ટન ક્યાં છે?","વજન કોણે કર્યું?","અગાઉના લાખો ક્યાં?"]):
        y=300+i*180;tx(d,530,y,s,52,700,DK,1,"lm");d.line((530,y+90,1290,y+90),fill=(196,197,204),width=4)
FML=[(B(76.4),layer(form),"U"),(B(79.0),layer(lambda im:im.alpha_composite((lambda q:q.rotate(12,Image.BICUBIC,expand=True))((lambda i:(ImageDraw.Draw(i).rounded_rectangle((6,6,813,193),20,fill=(255,255,255,225),outline=RED,width=12),ImageDraw.Draw(i).text((410,104),"જવાબ દેખાતો નથી",font=F(82),fill=RED,anchor="mm"),i)[2])(Image.new("RGBA",(820,200)))),(490,420))),"pop")]
def ANS(t):
    fr=HB.copy();show(fr,FML,t)
    if B(76.9)<t<B(79.0) and int(t*3)%2: cv2.rectangle(fr,(540,325),(546,380),(28,14,178),-1)
    return fr
def tri(cx,p,n,c):
    def f(im):
        d=box(im,cx-265,300,530,330,20,0);d.rounded_rectangle((cx-265,300,cx+265,400),20,fill=c);d.rectangle((cx-265,370,cx+265,400),fill=c);tx(d,cx,352,p,56,490,"white");tx(d,cx,480,n,62,490,DK);em(im,"❓",84,cx,570)
    return layer(f)
TRL=[(B(80.3),tri(350,"આમ આદમી પાર્ટી","ધાર્મિક માથુકિયા",(70,72,82)),"L"),(B(80.65),tri(940,"કોંગ્રેસ","દિનેશ વોરા",(70,72,82)),"U"),(B(81.0),tri(1530,"ભાજપ (પૂર્વ મંત્રી)","વિઠ્ઠલ હિરપરા",(70,72,82)),"R"),(B(81.7),card2(410,730,1060,190,"સવાલ એક જ: હિસાબ ક્યાં?","",96,48),"pop")]
def TRI(t): fr=FB.copy();show(fr,TRL,t);return fr
GS=dict(NUM=NUM,BOOK=BOOK,AAP=AAP,HIR=HIR,SAB=SAB,SCALE=SCALE,PRICE=PRICE,ANS=ANS,TRI=TRI)
MapScene.PIN=(521,716);ms=MapScene(T);RAW=("s1","s2","hd")
SA=[("S3",0,1.8,None,(.45,.34,1.12),(.38,.22,1.8)),("s1",1.8,3.62,(.2,1),(.5,.35,1.35),(.55,.33,1.5)),("s2",3.62,5.85,(0,1),(.5,.58,1.),(.5,.54,1.)),("S3",5.85,9.0,None,(.6,.3,1.9),(.45,.33,1.14)),("s2",9.0,AL,(1,1),(.5,.52,1.),(.5,.58,1.))]
SC=[("MAP",0,B(14.35)),("NUM",B(14.35),B(17.55)),("BOOK",B(17.55),B(21.75)),("s1",B(21.75),B(23.15),(1.5,1),(.5,.35,1.35),(.5,.35,1.45)),("S3",B(23.15),B(25.85),None,(.5,.6,1.1),(.55,.88,1.75)),("S3",B(25.85),B(27.6),None,(.4,.25,1.3),(.36,.2,2.1)),("s2",B(27.6),J1,(0.6,1),(.5,.5,1.),(.5,.56,1.)),
("hd",J1,J1+4.0,(.47,1),(.5,.5,1.02),(.5,.47,1.12)),("S3",J1+4.0,B(32.0)-.1,None,(.6,.33,1.14),(.42,.26,1.6)),("AAP",B(32.0)-.1,B(39.0)),("s1",B(39.0),B(41.5),(.3,1),(.5,.35,1.35),(.45,.35,1.5)),("s2",B(41.5),B(44.0),(4.4,1),(.5,.56,1.),(.5,.6,1.)),("HIR",B(44.0),B(55.3)),("SAB",B(55.3),B(58.85)),("SCALE",B(58.85),B(66.85)),("PRICE",B(66.85),B(73.95)),("s2",B(73.95),B(76.4),(5.5,1),(.5,.62,1.),(.5,.56,1.)),("ANS",B(76.4),B(80.25)),("TRI",B(80.25),B(83.1)),("S3",B(83.1),END,None,(.4,.25,1.7),(.5,.35,1.12))]
C=T.card
LA=[(0,1.8,C("કચરો સળગે છે?",[("કે જનતાના ",0),("ટેક્સના પૈસા?",1)])),(1.95,3.6,C("કે તમારા પૈસા?",[("જનતાનો ",0),("ટેક્સ",1)])),(3.75,5.8,C("8,000 ટન કચરો!",[("પાલિકાના ",0),("ચોપડે",1)])),(6.0,8.95,C("અને સ્થળ પર?",[("આંકડો ",0),("ચોંકાવશે!",1)])),(9.1,AL+1,C("પૂરો અહેવાલ",[("જવાબ માટે ",0),("જુઓ",1)]))]
LC=[(.4,B(14.3),C("ધોરાજી",[("જિ. ",0),("રાજકોટ",1)])),(B(21.95),B(23.1),C("હવે આ જુઓ!",[("ડમ્પિંગ સાઇટ, ",0),("ધોરાજી",1)])),(B(25.95),B(27.6),C("ભડભડ સળગે છે!",[("25 ડિસેમ્બર, ",0),("બપોરે",1)])),(B(27.75),B(28.95),C("વાહ રે વહીવટ!",[("આ છે ",0),("વ્યવસ્થા",1)])),(B(29.0),J1,C("નિકાલ કે ધુમાડો?",[("જવાબ ",0),("તંત્ર આપે",1)])),
(J1+4.2,B(32.0)-.15,C("હજી સળગે છે!",[("માથુકિયાનો ",0),("દાવો",1)])),
(B(39.1),B(41.45),C("વિપક્ષ તો બોલે!",[("ચાલો, ",0),("માની લઈએ",1)])),(B(41.65),B(43.95),C("ઘરના જ પૂછે છે!",[("પણ ",0),("અહીં તો...",1)])),(B(74.05),B(76.35),C("વિજિલન્સ તપાસ કરો!",[("ઊઠી ",0),("માંગ",1)])),(B(83.3),B(84.0),C("તો સાહેબ...",[("એક જ ",0),("સવાલ",1)])),(B(84.05),END+1,C("વજનથી ડર શેનો?",[("કચરાનું વજન કરાવો, ",0),("હિસાબ આપો",1)]))]
BN=nplate(330,850,"ધાર્મિક માથુકિયા","બાઈટ: AAP નેતા",560);RP=np.array(rep(.9));RT=B(83.4)
def place():
    f,g=F(118),F(38,0);a,b="ધોરાજી","જિ. રાજકોટ";w=int(tl(a,f))+70;h=226;im=shadowed(w,h,30,24);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),24,fill="white");d.rounded_rectangle((30,30,48,30+h),9,fill=RED);d.text((30+w/2+6,30+h*.41),a,font=f,fill=RED,anchor="mm");d.text((30+w/2+6,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
PL_=place()
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/BharatSetu_Logo_MerryChristmas_SantaHat.png").convert("RGBA");L=L.crop(L.getbbox());L.thumbnail((600,480),Image.LANCZOS)
    y=30;e.paste(L,((W-L.width)//2,y),L);y+=L.height+45;d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=105
    f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm");y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=68;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm")
    d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()
def draw(fr,part,t,k):
    G_=t if part=="A" else AL+IN+t;T.blit(fr,T.ov,0,0);T.logo(fr,G_)
    if part=="A": T.blit(fr,PL_,10,10)
    if k in GS and k!="TRI": T.blit(fr,GR_[0],GR_[1],GR_[2])
    if k not in GS and k!="MAP": T.watermark(fr,G_)
    T.cards(fr,LA if part=="A" else LC,t)
    if k=="hd": i=ease((t-J1-.3)/.35);T.blit(fr,BN[0],BN[1]-(1-i)*600,BN[2],i)
    if part=="C" and t>=RT: i=ease((t-RT)/.35);T.blit(fr,RP,10-(1-i)*700,10,i)
def raw(s,f,t,mute):
    k,t0,t1=s[:3];u=min(1,max(0,(t-t0)/(t1-t0)))
    if k=="MAP": return ms.frame(t,t0,t1)
    if k in GS: return GS[k](t)
    a,b=s[4],s[5];p=[a[i]+(b[i]-a[i])*u for i in range(3)];q=T.fit(S3 if k=="S3" else f,*p)
    if mute: g=cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR);q=cv2.addWeighted(q,.85,g,.15,0)
    return q
def play(S,part,sink):
    prev=None;i=0
    for s in S:
        n=int(round(s[2]*FPS))-i;it=frames(f"raw/{s[0]}.mp4",s[3][0],n,s[3][1]) if s[0] in RAW else (None for _ in range(n))
        for j,f in enumerate(it):
            t=i/FPS;fr=raw(s,f,max(t,s[1]),part=="A")
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            keep=fr.copy() if j>=n-1 else None;draw(fr,part,t,s[0]);sink(fr);i+=1
            if keep is not None: last=keep
        prev=last
def still(x):
    part,t=("A",x) if x<AL else ("C",x-AL-IN)
    if part=="C" and t>=END: return EC
    for s in(SA if part=="A" else SC):
        if s[1]<=t<s[2]: break
    f=list(frames(f"raw/{s[0]}.mp4",s[3][0]+(t-s[1])*s[3][1],1))[-1] if s[0] in RAW else None;fr=raw(s,f,t,part=="A");draw(fr,part,t,s[0]);return fr
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
O=AL+IN
def crackle(n):
    r=np.random.default_rng(5);m=int(n*SR);z=np.convolve(r.standard_normal(m),np.ones(60)/60,"same")*.5
    for p in r.integers(0,m-900,int(n*16)): z[p:p+700]+=r.standard_normal(700)*np.exp(-np.arange(700)/90)*r.uniform(.3,1)
    return fade(st2(z*.06),.1,.3)
def audio():
    S=sfx();M=np.zeros((int(TOT*SR)+SR,2),np.float32)
    def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
    vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)])
    put(vs(0,10.75),0);put(load(R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"),AL);put(vs(V0,C1),O);put(vs(C2,86.95),O+B(C2+1e-6))
    put(fade(load("/mnt/user-data/uploads/d808192a-1000310530.mp4",*b1,BITE_AF),.05,.1),O+J1);put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
    put(fade(bed(AL,.05),.3,.3),0);put(fade(bed(TOT-O,.045),.4,.6),O);put(S["stamp"],0,.9)
    for s in SA:
        if s[0] in("S3","s1"): put(crackle(s[2]-s[1]),s[1],.5)
    for s in SC:
        if s[0]=="S3": put(crackle(s[2]-s[1]),O+s[1],.5)
    for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28,.7)
    for a,_,_ in LC: q=J1<=a<K1;put(S["whoosh"],O+a,.45 if q else .9);put(S["ding"],O+a+.28,.35 if q else .7)
    for L in(NL,BKL,AL_,HL,SBL,SCL,PRL,GO,FML,TRL):
        for a,_,k in L: put(S["stamp" if k=="pop" else "whoosh"],O+a,.9 if k=="pop" else .7);put(S["ding"],O+a+.2,.35)
    for a,b in((B(14.9),B(16.6)),(B(18.6),B(20.1))):
        for i in range(12): put(S["ding"],O+a+(b-a)*i/12,.12+.015*i)
    put(S["stamp"],O+B(64.95),1.5);put(S["whoosh"],O+RT)
    M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix.wav"],input=M.tobytes())
OUT="1_YouTube_Long_Dhoraji_Kachro_16x9.mp4"
if __name__=="__main__":
    if sys.argv[1]=="st":
        x=[float(a) for a in sys.argv[2:]] or [1,2.8,5,7.5,10]+[O+s[1]+(s[2]-s[1])*.9 for s in SC]+[O+END+1]
        r=[cv2.resize(still(a),(640,360),interpolation=cv2.INTER_AREA) for a in x]
        while len(r)%4: r.append(np.zeros_like(r[0]))
        cv2.imwrite("st.jpg",np.vstack([np.hstack(r[i:i+4]) for i in range(0,len(r),4)]));print(TOT,END,J1,K1)
    else:
        audio();e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","6M","-bufsize","10M","-pix_fmt","yuv420p","vid.mp4"],stdin=subprocess.PIPE)
        w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SA,"A",w)
        e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H},tpad=stop_mode=clone:stop_duration=1","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
        play(SC,"C",w)
        for _ in range(int(5.3*FPS)): w(EC)
        e.stdin.close();e.wait();subprocess.run(f"ffmpeg -v error -y -i vid.mp4 -i mix.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart {OUT}",shell=True);print("done",TOT)
