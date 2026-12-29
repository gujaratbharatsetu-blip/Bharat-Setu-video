# Jesawada bogus doctor graphics: three steps, missing degree frame, raid team, confidence meter, swivel chair song,
# seized items, twisted proverb, who saw it and who did not, eye chart, assembly numbers, law book, Rs 500, scale, sick law
from gfx import *
def big(w,h,fn,k=2):
    im=Image.new("RGBA",(w*k,h*k));fn(ImageDraw.Draw(im),k,im);return np.array(im.resize((w,h),Image.LANCZOS))
def RR(d,k,x0,y0,x1,y1,r,**a): d.rounded_rectangle((x0*k,y0*k,x1*k,y1*k),r*k,**a)
E_=lambda c,s:np.array(emoji(c,s));BL=(16,66,140)
def lab(t,z,c,b=1,sw=6):
    f=F(z,b);im=Image.new("RGBA",(int(tl(t,f))+50,int(z*1.9)));ImageDraw.Draw(im).text((im.width/2,im.height/2),t,font=f,fill=c,anchor="mm",stroke_width=sw,stroke_fill="white");return np.array(im)
def pill(t,z=42,red=0):
    f=F(z,0);h=int(z*1.75);w=int(tl(t,f))+60;im=shadowed(w,h,14,12);d=ImageDraw.Draw(im);d.rounded_rectangle((14,14,14+w,14+h),12,fill=RED if red else "white")
    if not red: d.rounded_rectangle((14,14,26,14+h),6,fill=RED)
    d.text((18+w/2,14+h/2+3),t,font=f,fill="white" if red else DK,anchor="mm");return np.array(im)
def pan(em,t,hot=0,w=480,h=470,es=220):
    im=shadowed(w,h,30,26);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),26,fill=RED if hot else "white");e=emoji(em,es);im.alpha_composite(e,(int(30+w/2-e.width/2),int(30+(h-130)/2-e.height/2)));f=F(84)
    while tl(t,f)>w-50: f=F(f.size-2)
    d.text((30+w/2,30+h-82),t,font=f,fill="white" if hot else DK,anchor="mm");return np.array(im)
def rgba(p,h):
    i=Image.open(p).convert("RGBA");i=i.resize((int(i.width*h/i.height),h),Image.LANCZOS);A=i.getchannel("A");q=Image.new("L",(i.width+40,i.height+40));q.paste(A,(20,20));g=np.array(q.filter(ImageFilter.MaxFilter(11)).filter(ImageFilter.GaussianBlur(1.5)));o=Image.fromarray(np.dstack([np.full(g.shape+(3,),255,np.uint8),g]));o.alpha_composite(i,(20,20));return np.array(o)
def cert(txt,col,sub,q=0):
    def f(d,k,im):
        RR(d,k,0,0,860,600,14,fill=(122,78,38));RR(d,k,26,26,834,574,6,fill=(226,186,112));RR(d,k,42,42,818,558,4,fill=(255,252,243));RR(d,k,62,62,798,538,4,outline=(196,160,92),width=4*k)
        d.text((430*k,125*k),"ડોક્ટરની ડિગ્રી",font=F(62*k),fill=DK,anchor="mm")
        if q: d.text((430*k,330*k),txt,font=F(290*k),fill=col,anchor="mm")
        else: d.text((430*k,300*k),txt,font=F(130*k),fill=col,anchor="mm")
        d.text((430*k,480*k),sub,font=F(48*k,0),fill=GR,anchor="mm")
    return big(860,600,f)
def _back(d,k,im):
    RR(d,k,30,10,370,330,46,fill=(20,150,150));d.rectangle((120*k,14*k,170*k,326*k),fill=(222,184,112));d.rectangle((230*k,14*k,280*k,326*k),fill=(222,184,112));RR(d,k,0,300,400,380,36,fill=(26,122,124))
def _base(d,k,im):
    RR(d,k,185,0,215,120,6,fill=(70,72,84))
    for x in(40,120,280,360): d.line((200*k,110*k,x*k,170*k),fill=(50,52,62),width=16*k);d.ellipse(((x-16)*k,158*k,(x+16)*k,190*k),fill=(30,31,38))
def book(w=640,h=760):
    def f(d,k,im):
        RR(d,k,14,14,w,h,16,fill=(96,8,16));RR(d,k,30,8,w-8,h-22,8,fill=(250,246,236));RR(d,k,0,0,w-22,h-20,14,fill=RED);d.rectangle((34*k,0,42*k,(h-20)*k),fill=(120,10,20));m=(w-22)/2+16
        d.text((m*k,105*k),"ગુજરાત",font=F(76*k),fill=(255,226,150),anchor="mm");d.text((m*k,205*k),"મેડિકલ",font=F(92*k),fill="white",anchor="mm");d.text((m*k,310*k),"પ્રેક્ટિશનર",font=F(92*k),fill="white",anchor="mm");d.text((m*k,410*k),"એક્ટ",font=F(92*k),fill="white",anchor="mm")
        RR(d,k,150,480,w-120,600,12,fill=(255,226,150));d.text((m*k,544*k),"1963",font=F(94*k),fill=(120,10,20),anchor="mm");d.text((m*k,668*k),"કલમ 30, 33",font=F(60*k),fill="white",anchor="mm")
    return big(w,h,f)
def tray(em,t1,t2,w=520):
    im=Image.new("RGBA",(w,560));d=ImageDraw.Draw(im);c=w//2
    d.line((c,4,34,370),fill=(120,122,132),width=6);d.line((c,4,w-34,370),fill=(120,122,132),width=6);e=emoji(em,190);im.alpha_composite(e,(c-e.width//2,362-e.height));d.pieslice((10,240,w-10,540),0,180,fill=(70,72,84));d.text((c,440),t2,font=F(66),fill="white",anchor="mm");d.text((c,500),t1,font=F(36,0),fill=(255,226,150),anchor="mm");return np.array(im)
def beam():
    im=Image.new("RGBA",(1000,1000));d=ImageDraw.Draw(im);d.rounded_rectangle((60,488,940,512),12,fill=(70,72,84));d.ellipse((470,470,530,530),fill=RED);return np.array(im)
def rows(title,items,w=1180,rh=128,hh=126,fz=68):
    out=[];h=hh+rh*len(items)+26
    for k in range(len(items)+1):
        im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,30+w,30+hh),22,fill=RED);d.rectangle((30,90,30+w,30+hh),fill=RED);f=F(70)
        while tl(title,f)>w-60: f=F(f.size-2)
        d.text((30+w/2,30+hh/2+3),title,font=f,fill="white",anchor="mm")
        for i,(e,t) in enumerate(items[:k]):
            y=30+hh+14+i*rh+rh/2;q=emoji(e,82);im.alpha_composite(q,(96-q.width//2+10,int(y-q.height/2)));f=F(fz,0)
            while tl(t,f)>w-210: f=F(f.size-2,0)
            d.text((180,y+4),t,font=f,fill=RED if i==k-1 else DK,anchor="lm")
        out.append(np.array(im))
    return out
def nmcbook(w=640,h=760):
    def f(d,k,im):
        RR(d,k,14,14,w,h,16,fill=(8,32,74));RR(d,k,30,8,w-8,h-22,8,fill=(250,246,236));RR(d,k,0,0,w-22,h-20,14,fill=BL);d.rectangle((34*k,0,42*k,(h-20)*k),fill=(8,40,90));m=(w-22)/2+16
        for y,t,z in((120,"નેશનલ",92),(230,"મેડિકલ",92),(340,"કમિશન",92),(435,"એક્ટ",80)): d.text((m*k,y*k),t,font=F(z*k),fill="white",anchor="mm")
        RR(d,k,150,490,w-120,600,12,fill=(255,226,150));d.text((m*k,551*k),"2019",font=F(90*k),fill=(8,40,90),anchor="mm");d.text((m*k,668*k),"કલમ 34",font=F(72*k),fill="white",anchor="mm")
    return big(w,h,f)
def cage(w=720,h=560):
    def f(d,k,im):
        for x in range(30,w-20,82): d.polygon([(x*k,40*k),((x+34)*k,40*k),((x+30)*k,(h-40)*k),((x+4)*k,(h-40)*k)],fill=(255,253,245),outline=(190,186,172));d.line(((x+17)*k,50*k,(x+15)*k,(h-50)*k),fill=(205,216,236),width=3*k)
        for y in(14,h-66): RR(d,k,6,y,w-6,y+52,8,fill=(255,250,232),outline=(180,174,152),width=4*k)
    return big(w,h,f)
def vs(a,b,c,hot,w=700,h=600):
    im=shadowed(w,h,30,26);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),26,fill="white");d.rounded_rectangle((30,30,30+w,170),26,fill=RED if hot else DK);d.rectangle((30,130,30+w,170),fill=RED if hot else DK);d.text((30+w/2,103),a,font=F(78),fill="white",anchor="mm")
    y=265
    for t,z,q in((b,62,0),(c[0],150,1),(c[1],62,0)):
        f=F(z,1 if q else 0)
        while tl(t,f)>w-60: f=F(f.size-2,1 if q else 0)
        d.text((30+w/2,y),t,font=f,fill=RED if q and hot else DK,anchor="mm");y+=135
    return np.array(im)
def eyechart():
    def f(d,k,im):
        RR(d,k,0,0,620,800,18,fill="white",outline=(170,172,180),width=5*k)
        for y,t,z in((120,"ક્લિ",170),(300,"નિ ક",140),(450,"ક્યાં છે",104),(570,"ભર બજારે",74),(665,"જેસાવાડામાં",52),(740,"આરોગ્ય ખાતું વાંચો",34)): d.text((310*k,y*k),t,font=F(z*k),fill=(30,31,38),anchor="mm")
    return big(620,800,f)
def note(s):
    def f(d,k,im): RR(d,k,0,0,300,150,12,fill=(96,150,110),outline=(50,100,66),width=6*k);RR(d,k,18,18,282,132,8,outline=(220,238,224),width=3*k);d.ellipse((105*k,30*k,195*k,120*k),fill=(236,244,236));d.text((150*k,78*k),"₹",font=F(70*k),fill=(40,96,60),anchor="mm")
    return Image.fromarray(big(300,150,f)).resize((s,s//2),Image.LANCZOS)
_em=emoji
def emoji(c,s): return note(int(s*1.15)) if c=="💵" else _em(c,s)
class SC:
    def __init__(s,T):
        s.T=T;y=np.linspace(252,224,T.H)[:,None,None];s.bg=np.broadcast_to(y,(T.H,T.W,3)).astype(np.uint8).copy()
        a_=np.zeros((120,170,4),np.uint8);cv2.arrowedLine(a_,(12,60),(150,60),(178,14,28,255),20,cv2.LINE_AA,tipLength=.42);s.arr=a_
        s.st=[pan("🧍‍♂️","દર્દી આવે"),pan("💊","દવા મળે"),pan("💉","સારવાર થાય")]
        s.ce=cert("?",RED,"નામ: ____   નંબર: ____",1);s.miss=lab("બસ, એક કાગળ ખૂટતો હતો!",96,RED);s.gone=np.array(Image.fromarray(pill("ગાયબ!",120,1)).rotate(12,Image.BICUBIC,expand=True))
        s.tm=rows("દાહોદ એસ.ઓ.જી.ની ટીમ",[("👂","બાતમી: અરવિંદભાઈ પાંગળાભાઈ"),("📋","માર્ગદર્શન: પી.આઈ. એસ.જે. રાણા"),("👮","ટીમ: પી.એસ.આઈ. એસ.યુ. જોષી")],1060,150,130,64);s.car=E_("🚔",300)
        b=cv2.imread("board.jpg");b=cv2.resize(b,(620,int(b.shape[0]*620/b.shape[1])),interpolation=cv2.INTER_CUBIC);im=shadowed(644,b.shape[0]+24,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,674,54+b.shape[0]),16,fill="white");im.paste(Image.fromarray(b[...,::-1]),(42,42));s.bd=np.array(im)
        s.ck=[pan("🎓","ડિગ્રી",0,430,470),pan("📜","પ્રમાણપત્ર",0,430,470)];s.no=E_("❌",250);s.md=lab("એમ.ડી.",64,DK);s.cf=lab("આત્મવિશ્વાસ",92,RED);s.up=lab("એમ.ડી. કરતાંય ઊંચો!",80,RED)
        s.cb,s.cs=big(400,384,_back),big(400,196,_base);s.nt=[E_(c,110) for c in "🎵🎶"];s.ly=[lab(t,120,RED,1,10) for t in("ડિગ્રી નથી તો શું થયું,","ખુરશી તો છે ફરતી!")]
        s.it=[pan(e,t,0,400,430,190) for e,t in(("💊","ગોળીઓ"),("🧴","બોટલો"),("💉","ઇન્જેક્શનો"),("🩺","સાધનો"))]
        s.p1,s.p2=lab("જેનું કામ તે કરે,",124,DK,1,9),lab("બીજો કરે તો ગોથાં ખાય!",124,DK,1,9);s.kh=pill("કહેવત",60,1);s.kh2=pill("જેસાવાડામાં ઊંધું!",66,1);s.p3=[pan("💺","કામ: બીજો કરે",0,660,520,230),pan("😵","ગોથાં: દર્દી ખાય!",1,660,520,230)];s.roll=E_("🤸",300)
        s.se=[pan("👮","પોલીસ: દેખાયું!",0,640,540,260),pan("🙈","આરોગ્ય ખાતું: ?",1,640,540,260)];s.ey=eyechart();s.gl=E_("👓",420);s.eq=lab("આંખની તપાસ",130,RED);s.eq2=lab("કોની કરાવવાની છે?",104,DK)
        s.n1=[lab(f"{n:,}",330,RED) for n in [int(2724*i/20) for i in range(21)]];s.l1=lab("બોગસ ડોક્ટરોની ફરિયાદ, 2021થી 2023",84,DK);s.n2=lab("169",330,RED);s.l2=lab("પાસે નકલી ડિગ્રી નીકળી",96,DK);s.src=pill("સંદર્ભ: વિધાનસભામાં સરકારની માહિતી, માર્ચ 2026",36)
        s.bk=book();s.gn=lab("ગુનો નોંધાયો",130,RED);s.g2=lab("જેસાવાડા પોલીસ સ્ટેશન",78,DK);s.pq=lab("પહેલી વાર દોષિત ઠરે,",96,DK);s.dq=lab("તો દંડ કેટલો?",170,RED,1,9);s.qs=[lab(t,108,GR) for t in("₹5,000?","₹50,000?","₹5,00,000?")]
        s.f5=lab("₹500",430,RED,1,14);s.f5a=lab("વધુમાં વધુ",110,DK);s.f5b=pill("ગુજરાત મેડિકલ પ્રેક્ટિશનર એક્ટ, 1963: પહેલો ગુનો",44)
        s.bm=beam();s.tr=[tray("💊","પકડાયેલી દવા","₹9,776"),tray("💵","વધુમાં વધુ દંડ","₹500")];s.fee=lab("સાચા ડોક્ટરની ફી પણ માંડ નીકળે!",84,RED)
        s.b125=rows("ન્યાય સંહિતા, કલમ 125",[("⛓️","3 મહિના સુધીની કેદ"),("💵","અથવા ₹2,500 સુધીનો દંડ"),("⚖️","અથવા બંને")],1180,150,140,82);s.b0=[lab('ન્યાય સંહિતા',150,DK),lab('કલમ 125',260,RED,1,10),pill('આ પણ લાગી છે',56)];s.mo=[pan('👨‍⚕️','સાચા મેડિકલ ઓફિસર',0,820,560,300),pill('એમણે સ્થળ પર તપાસ કરી',60)];s.nb=pill("કોઈને ઈજા ન થઈ હોય ત્યારે લાગુ પડતી સજા",38)
        s.mn=rgba(R+"assets/people/praful_pansheriya_health_minister_cutout.png",860);s.m1,s.m2=pill("પ્રફુલ પાનસેરિયા",62),pill("આરોગ્ય મંત્રી, ગુજરાત",46);s.mq=lab("લોકોના જીવની કિંમત",96,"white",1,0);s.mr=pill("₹500?",190,1);s.mph=cv2.imread("minph.jpg")
        b=Image.fromarray(s.bk);e=emoji("🩹",210);b.alpha_composite(e,(380,60));e=emoji("🌡️",230);b.alpha_composite(e,(30,440));s.sb=np.array(b.rotate(14,Image.BICUBIC,expand=True));s.sq=lab("આ કાયદાની",130,DK);s.sq2=lab("સારવાર ક્યારે?",150,RED);s.dr=E_("🏥",230)
        s.rn=rgba(R+"assets/people/sj_rana_pi_sog_dahod_cutout.png",860);s.r1,s.r2=pill("એસ.જે. રાણા",62),pill("પી.આઈ., એસ.ઓ.જી. દાહોદ",46);s.jp=cv2.imread("jps.jpg")
        s.q1=pill("સવાલ દાહોદ પોલીસને",84,1);s.sb1=pill("પકડ્યો, શાબાશ! 👏".replace(" 👏",""),76);s.cl=E_("👏",200);s.nr=lab("પ્રેસનોટની કલમો",92,DK,1,9);s.nr2=lab("આટલી નરમ કેમ?",120,RED,1,10)
        s.va=vs("દાહોદની પ્રેસનોટ","કલમ 125",("3 મહિના","સુધીની જેલ"),0);s.vb=vs("પુણે પોલીસ","કલમ 318(4), છેતરપિંડી",("7 વર્ષ","સુધીની જેલ"),1);s.vq=lab("આ કલમ પ્રેસનોટમાં કેમ નથી?",96,RED);s.vn=pill("પુણે: રાવેત પોલીસ સ્ટેશનનો બીજો કેસ",36)
        s.bail=np.array(Image.fromarray(pill("જામીનપાત્ર!",130,1)).rotate(-10,Image.BICUBIC,expand=True))
        s.tg=E_("🐅",430);s.cg=cage();s.t1,s.t2=lab("વાઘ પકડ્યો,",120,DK,1,9),lab("પાંજરું કાગળનું?",130,RED,1,10)
        s.nb2=nmcbook();s.n3=pill("કેન્દ્રનો કાયદો",62,1);s.n4=lab("1 વર્ષ સુધીની જેલ",104,DK);s.n5=lab("₹5,00,000",170,RED,1,10);s.n6=lab("સુધીનો દંડ, અથવા બંને",80,DK)
        s.f1=[pan("🩺","કાઉન્સિલ / કમિશન",0,560,470,210),pan("📝","લેખિત ફરિયાદ",0,440,470,210),pan("⚖️","કોર્ટ",0,440,470,210)];s.fq=lab("એ ફરિયાદ થઈ?",150,RED,1,10)
        s.kb=E_("🗄️",330);s.a1,s.a2=lab("કડક કલમો",120,DK,1,9),lab("કબાટમાં કેમ?",130,RED,1,10);s.aj=pill("જવાબ આપો!",80,1)
    def c(s,fr,im,cx,cy,k=1.,op=1.,kx=1.):
        if k<=.02 or op<=0: return
        if abs(k-1)>.004 or abs(kx-1)>.004: im=cv2.resize(im,None,fx=max(k*kx,.03),fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_LINEAR)
        s.T.blit(fr,im,cx-im.shape[1]/2,cy-im.shape[0]/2,op)
    def pop(s,fr,im,x,y,v,k=1.):
        if v>0: q=ease(v/.22);s.c(fr,im,x,y,k*(1.5-.5*q),q)
    def steps(s,u,ts):
        fr=s.bg.copy()
        for i,t in enumerate(ts):
            if u>t: s.c(fr,s.st[i],370+i*590,500,ease((u-t)/.25))
            if i and u>t: s.c(fr,s.arr,665+(i-1)*590,500,1,ease((u-t)/.2))
        return fr
    def degree(s,u,t2,hook=0):
        fr=s.bg.copy();a=8*np.exp(-u*1.6)*np.sin(u*6);h,w=s.ce.shape[:2];q=np.zeros((h+200,w+200,4),np.uint8);q[100:-100,100:-100]=s.ce;M=cv2.getRotationMatrix2D((w/2+100,40),a,1);q=cv2.warpAffine(q,M,(w+200,h+200));cv2.line(fr,(960,40),(960,130),(60,60,70),8);s.c(fr,q,960,430,1,ease(u/.25));s.c(fr,s.miss,960,870,0 if hook else 1,ease((u-.5)/.3));s.pop(fr,s.gone,1330,560,u-t2);return fr
    def team(s,u,ts):
        fr=s.bg.copy();s.c(fr,s.bd,1500,440,.95,ease(u/.3));k=sum(u>=t for t in ts[:3]);s.c(fr,s.tm[k],620,500,1,ease(u/.3))
        if u>ts[3]: p=(u-ts[3])/.9;s.c(fr,s.car,2150-700*min(1,p)**.8,810+4*np.sin(u*30))
        return fr
    def check(s,u,t1,t2,t3,t4):
        fr=s.bg.copy()
        for i,(x,t) in enumerate(((330,t1),(830,t2))): s.c(fr,s.ck[i],x,500,ease((u-i*.1)/.25));s.pop(fr,s.no,x,430,u-t)
        X,Y0,Y1=1330,860,190;cv2.rectangle(fr,(X-70,Y1),(X+70,Y0),(214,212,208),-1);v=u-t3
        if v>0: s.c(fr,s.cf,X,940,1,ease(v/.25))
        lv=ease(v/.6)*.62+(ease((u-t4)/.5)*.5 if u>t4 else 0);y=int(Y0-(Y0-Y1)*lv)
        if v>0: cv2.rectangle(fr,(X-70,max(y,96)),(X+70,Y0),(28,14,178),-1)
        ym=int(Y0-(Y0-Y1)*.72);cv2.line(fr,(X-120,ym),(X+120,ym),(52,45,45),8);s.c(fr,s.md,X+215,ym)
        if u>t4: s.pop(fr,s.up,X-40,80+14*abs(np.sin(u*6)),u-t4)
        return fr
    def song(s,u,t2):
        fr=s.bg.copy()
        for j in range(6): ph=(u*.4+j*.17)%1;s.c(fr,s.nt[j%2],150+j*325+30*np.sin(u*3+j),900-ph*860,1,np.sin(ph*np.pi)*.8)
        w=u*(4 if u<t2 else 9);kx=np.cos(w);s.c(fr,s.cs,960,665,1.25);im=s.cb if kx>=0 else s.cb[:,::-1].copy()
        if kx<0: m=im[...,3]>0;im[m,:3]=(im[m,:3]*.72).astype(np.uint8)
        s.c(fr,im,960,340+8*np.sin(u*8),1.2,1,max(.12,abs(kx)));i=int(u>t2);t0=t2 if i else 0;s.pop(fr,s.ly[i],960,890,u-t0+.01);return fr
    def items(s,u,ts):
        fr=s.bg.copy()
        for i,t in enumerate(ts): s.pop(fr,s.it[i],270+i*460,500,u-t)
        return fr
    def prov(s,u,t2,t3,t4,t5):
        fr=s.bg.copy()
        if u<t3:
            s.c(fr,s.kh,960,150,1,ease(u/.3));s.pop(fr,s.p1,960,360,u-.6)
            if u>t2: v=u-t2;s.pop(fr,s.p2,960,560,v);r=np.array(Image.fromarray(s.roll).rotate(-v*300,Image.BICUBIC));s.c(fr,r,300+v*760,810)
        else: s.pop(fr,s.kh2,960,130,u-t3);s.pop(fr,s.p3[0],560,560,u-t4);s.pop(fr,s.p3[1],1360,560+(8*np.sin(u*8)),u-t5)
        return fr
    def seen(s,u,t2):
        fr=s.bg.copy();s.pop(fr,s.se[0],540,500,u+.01);s.pop(fr,s.se[1],1380,500,u-t2);return fr
    def eye(s,u):
        fr=s.bg.copy();s.c(fr,s.ey,440,500,1,ease(u/.25));b=max(0,9*(1-u/1.6))
        if b>.5: fr[80:920,110:770]=cv2.GaussianBlur(fr[80:920,110:770],(0,0),b)
        s.c(fr,s.gl,1330,300,ease((u-.1)/.3));s.pop(fr,s.eq,1330,570,u-.05);s.pop(fr,s.eq2,1330,760,u-.65);return fr
    def stat(s,u,t2):
        fr=s.bg.copy();s.c(fr,s.src,960,955,1,ease(u/.3))
        if u<t2: v=u-1.9;s.c(fr,s.n1[int(np.clip(v/1.6,0,1)*20)],960,380,1,ease(u/.25));s.c(fr,s.l1,960,690,1,ease(u/.3))
        else: v=u-t2;s.pop(fr,s.n2,960,380,v);s.c(fr,s.l2,960,690,1,ease((v-.2)/.25))
        return fr
    def law(s,u):
        fr=s.bg.copy();s.c(fr,s.bk,520,500,ease(u/.3));s.pop(fr,s.gn,1330,390,u-.5);s.c(fr,s.g2,1330,590,1,ease((u-.9)/.3));return fr
    def ask(s,u,t2):
        fr=s.bg.copy();s.c(fr,s.pq,960,210,1,ease(u/.3));s.pop(fr,s.dq,960,470,(u-t2)*1.)
        for i in range(3): s.c(fr,s.qs[i],340+i*620,790+10*np.sin(u*6+i),1,ease((u-.5-i*.35)/.25)*.9)
        return fr
    def five(s,u):
        fr=s.bg.copy();k=ease((u-.65)/.2);s.c(fr,s.f5a,960,190,1,ease(u/.25));s.c(fr,s.f5b,960,930,1,ease((u-1.2)/.3))
        if k>0: s.c(fr,s.f5,960+(6*np.sin(u*70)*np.exp(-(u-.65)*6)),540,(2.1-1.1*k)*(1+.015*np.sin(u*7)),k)
        return fr
    def scale(s,u):
        fr=s.bg.copy();p=min(1,max(0,(u-.35)/.6));a=-(13*(p*p*(3-2*p))+(2*np.exp(-(u-.95)*3)*np.sin((u-.95)*9) if u>.95 else 0))
        cv2.rectangle(fr,(948,150),(972,830),(84,72,70),-1);cv2.ellipse(fr,(960,840),(230,34),0,180,360,(84,72,70),-1,cv2.LINE_AA);M=cv2.getRotationMatrix2D((500,500),-a,1);b=cv2.warpAffine(s.bm,M,(1000,1000));r=np.deg2rad(a);dx,dy=430*np.cos(r),430*np.sin(r)
        for i,sg in((0,-1),(1,1)): s.c(fr,s.tr[i],960+sg*dx,170+sg*dy+280)
        s.c(fr,b,960,170);s.c(fr,s.fee,960,940,1,ease((u-.9)/.3));return fr
    def bns(s,u,ts):
        fr=s.bg.copy()
        if u<ts[0]-.15: s.c(fr,s.b0[0],960,250,1,ease(u/.3));s.pop(fr,s.b0[1],960,520,u-1.3);s.c(fr,s.b0[2],960,830,1,ease((u-2.1)/.3));return fr
        k=sum(u>=t for t in ts);s.c(fr,s.b125[k],960,470,1);s.c(fr,s.nb,960,930,1,ease((u-ts[0])/.3));return fr
    def moff(s,u):
        fr=s.bg.copy();s.pop(fr,s.mo[0],960,430,u+.02);s.c(fr,s.mo[1],960,850,1,ease((u-.6)/.3));return fr
    def mini(s,u,t2,D):
        T=s.T;fr=cv2.convertScaleAbs(T.fit(s.mph,.5,.26,1.0+.05*u/D),alpha=.62);s.c(fr,s.mn,480-620*(1-ease(u/.45)),600);s.c(fr,s.m1,480,815,1,ease((u-.4)/.3));s.c(fr,s.m2,480,935,1,ease((u-.55)/.3))
        if u>t2: s.c(fr,s.mq,1370,390,1,ease((u-t2)/.25));s.pop(fr,s.mr,1370,620,u-t2-1.45)
        return fr
    def bail_(s,u,ts,t4):
        fr=s.bg.copy();k=sum(u>=t for t in ts);fr=s.bns(u,ts)
        s.pop(fr,s.bail,1500,740,u-t4);return fr
    def dp(s,u,t2,t3,t4,D):
        fr=cv2.convertScaleAbs(s.T.fit(s.jp,.42,.4,1+.05*u/D),alpha=.7);fr=cv2.addWeighted(fr,.8,s.bg,.2,0)
        s.c(fr,s.rn,430-620*(1-ease(u/.45)),600);s.c(fr,s.r1,430,820,1,ease((u-.4)/.3));s.c(fr,s.r2,430,935,1,ease((u-.55)/.3));s.pop(fr,s.q1,1270,120,u-.25)
        if t2<u<t3: s.pop(fr,s.sb1,1290,620,u-t2);s.c(fr,s.cl,1290,810,ease((u-t2)/.2)*(1+.1*np.sin(u*18)))
        if u>t3: s.pop(fr,s.nr,1290,600,u-t3);s.pop(fr,s.nr2,1290,790,u-t4)
        return fr
    def comp(s,u,t2,t3):
        fr=s.bg.copy();s.pop(fr,s.va,500,450,u+.02);s.pop(fr,s.vb,1290,450,u-t2 if t2>.02 else u);s.c(fr,s.vn,1290,795,1,ease((u-t2-.3)/.3));s.pop(fr,s.vq,900,930,u-t3);return fr
    def tiger(s,u,t2):
        fr=s.bg.copy();s.c(fr,s.tg,540+16*np.sin(u*7),500,ease(u/.25));v=u-t2+.15
        if v>0: s.c(fr,s.cg,540,500-600*(1-ease(v/.35)))
        s.pop(fr,s.t1,1360,400,u-.05);s.pop(fr,s.t2,1360,620,u-t2);return fr
    def nmc(s,u,t2,t3,t4):
        fr=s.bg.copy();s.c(fr,s.nb2,470,500,ease(u/.3));s.pop(fr,s.n3,1330,170,u-.2);s.pop(fr,s.n4,1330,360,u-t2);s.pop(fr,s.n5,1330,590,u-t3);s.c(fr,s.n6,1330,800,1,ease((u-t4)/.3));return fr
    def comp2(s,u,ts,t4):
        fr=s.bg.copy();X=(400,980,1510)
        for i,t in enumerate(ts):
            if i: s.c(fr,s.arr,(X[i]+X[i-1])/2+(18 if i==1 else 0),430,.8,ease((u-t)/.2))
            s.pop(fr,s.f1[i],X[i],430,u-t+(.02 if i==0 else 0),.9)
        s.pop(fr,s.fq,960,840,u-t4);return fr
    def ans(s,u,t2,t3,D):
        T=s.T;fr=cv2.convertScaleAbs(T.fit(s.mph,.5,.26,1.0+.05*u/D),alpha=.5);i=ease(u/.45);s.c(fr,s.rn,330-560*(1-i),640,.9);s.c(fr,s.mn,1500+620*(1-i),620,.9);s.c(fr,s.r1,330,830,.85,i);s.c(fr,s.r2,330,930,.85,i);s.c(fr,s.m1,1500,830,.85,i);s.c(fr,s.m2,1500,930,.85,i)
        s.pop(fr,s.aj,915,200,u-t2)
        if u>t3: s.c(fr,s.kb,915,420,ease((u-t3)/.25));s.pop(fr,s.a1,915,650,u-t3,.85);s.pop(fr,s.a2,915,800,u-t3-.7,.72)
        return fr
    def sick(s,u):
        fr=s.bg.copy();s.c(fr,s.sb,520,500+6*np.sin(u*5),ease(u/.3));s.c(fr,s.dr,1360,230,ease((u-.2)/.3));s.pop(fr,s.sq,1360,490,u-.1);s.pop(fr,s.sq2,1360,700,u-.8);return fr
if __name__=="__main__":
    import logo0;logo0.mk(.8);S=SC(Theme(False,"x"))
    o=[S.bail_(6,(0,1,2),4),S.dp(1.8,1.2,3,4,8),S.dp(6,1.2,3,4,8),S.comp(4,1,2.5),S.tiger(.6,1.5),S.tiger(3,1.5),S.nmc(4,1,2,3),S.comp2(4,(0,1,2),3),S.ans(4,1,2,6)]
    o=[cv2.resize(x,(640,360),interpolation=cv2.INTER_AREA) for x in o];cv2.imwrite("scs.jpg",np.vstack([np.hstack(o[i:i+4]) for i in range(0,8,4)]))
