# Jhalod highway land story scenes (work in both shapes): field with owner's board, road from above with village boards, road eating the field, 2014-15 corridor, fast in front of the office
from gfx import *
def big(w,h,fn,k=2):
    im=Image.new("RGBA",(w*k,h*k));fn(ImageDraw.Draw(im),k,im);return np.array(im.resize((w,h),Image.LANCZOS))
def RR(d,k,x0,y0,x1,y1,r,**a): d.rounded_rectangle((x0*k,y0*k,x1*k,y1*k),r*k,**a)
def EL(d,k,cx,cy,r,**a): d.ellipse(((cx-r)*k,(cy-r)*k,(cx+r)*k,(cy+r)*k),**a)
E_=lambda c,s:np.array(emoji(c,s))
def lab(t,z,c,b=1,sw=6):
    f=F(z,b);im=Image.new("RGBA",(int(tl(t,f))+50,int(z*1.9)));ImageDraw.Draw(im).text((im.width/2,im.height/2),t,font=f,fill=c,anchor="mm",stroke_width=sw,stroke_fill="white");return np.array(im)
def pill(t,z=42,bg="white",fg=DK):
    f=F(z,0);w=int(tl(t,f))+56;h=int(z*1.76);im=shadowed(w,h,14,12);d=ImageDraw.Draw(im);d.rounded_rectangle((14,14,14+w,14+h),12,fill=bg);d.rounded_rectangle((14,14,26,14+h),6,fill=RED);d.text((20+w/2,14+h/2+2),t,font=f,fill=fg,anchor="mm");return np.array(im)
def cal(top,s,sub,w=520,h=480):
    im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),24,fill="white");d.rounded_rectangle((30,30,30+w,160),24,fill=RED);d.rectangle((30,130,30+w,160),fill=RED);d.text((30+w/2,98),top,font=F(66),fill="white",anchor="mm")
    for x in(130,w-70): d.rounded_rectangle((x-10,8,x+10,66),9,fill=DK)
    d.text((30+w/2,300),s,font=F(220),fill=DK,anchor="mm");d.text((30+w/2,452),sub,font=F(62,0),fill=RED,anchor="mm");return np.array(im)
def rgba(p,h):
    i=Image.open(p).convert("RGBA");i=i.crop(i.getchannel("A").point(lambda v:255*(v>40)).getbbox());i=i.resize((int(i.width*h/i.height),h),Image.LANCZOS);A=i.getchannel("A");q=Image.new("L",(i.width+40,i.height+40));q.paste(A,(20,20));g=np.array(q.filter(ImageFilter.MaxFilter(11)).filter(ImageFilter.GaussianBlur(1.5)));o=Image.fromarray(np.dstack([np.full(g.shape+(3,),255,np.uint8),g]));o.alpha_composite(i,(20,20));return np.array(o)
def tick(ok,r=75):
    def f(d,k,im):
        d.ellipse((4*k,4*k,(2*r+4)*k,(2*r+4)*k),fill=(20,140,70) if ok else RED,outline="white",width=7*k);c=r+4
        if ok: d.line([((c-.45*r)*k,c*k),((c-.1*r)*k,(c+.38*r)*k),((c+.5*r)*k,(c-.38*r)*k)],fill="white",width=20*k,joint="curve")
        else: o=.38*r;d.line(((c-o)*k,(c-o)*k,(c+o)*k,(c+o)*k),fill="white",width=20*k);d.line(((c-o)*k,(c+o)*k,(c+o)*k,(c-o)*k),fill="white",width=20*k)
    return big(2*r+8,2*r+8,f)
OK,NO=tick(1),tick(0)
def board(a,b,col,w=760,h=330):
    def f(d,k,im):
        for x in(w*.2,w*.8): d.rectangle(((x-13)*k,h*.8*k,(x+13)*k,(h+210)*k),fill=(112,78,46))
        RR(d,k,4,4,w-4,h-4,20,fill=col,outline="white",width=10*k);d.text((w/2*k,h*.27*k),a,font=F(int(h*.2)*k,0),fill=(255,236,170),anchor="mm");z=int(h*.42)
        while tl(b,F(z))>w-70: z-=2
        d.text((w/2*k,h*.65*k),b,font=F(z*k),fill="white",anchor="mm")
    return big(w,h+210,f)
def stamp(t,z=110):
    f=F(z);w=int(tl(t,f))+90;h=int(z*1.7);im=Image.new("RGBA",(w+40,h+40));d=ImageDraw.Draw(im);d.rounded_rectangle((20,20,20+w,20+h),20,fill=(255,255,255,235),outline=RED,width=12);d.text((20+w/2,20+h/2+4),t,font=f,fill=RED,anchor="mm");return np.array(im.rotate(7,Image.BICUBIC,expand=True))
def shield():
    def f(d,k,im):
        d.polygon([(x*k,y*k) for x,y in((10,20),(150,4),(290,20),(280,200),(150,310),(20,200))],fill="white",outline=(30,31,38));d.line([(x*k,y*k) for x,y in((10,20),(150,4),(290,20),(280,200),(150,310),(20,200),(10,20))],fill=(30,31,38),width=9*k,joint="curve");d.text((150*k,72*k),"NH",font=F(76*k),fill=(30,31,38),anchor="mm");d.line((40*k,122*k,260*k,122*k),fill=(30,31,38),width=6*k);d.text((150*k,184*k),"113(56)",font=F(64*k),fill=RED,anchor="mm")
    return big(300,316,f)
def sitter(c,t):
    def f(d,k,im):
        d.pieslice((6*k,96*k,134*k,226*k),180,360,fill="white",outline=(150,150,160),width=3*k);RR(d,k,2,150,138,184,17,fill=(238,236,230),outline=(150,150,160),width=3*k);EL(d,k,70,66,34,fill=(150,100,66));d.pieslice((28*k,14*k,112*k,96*k),175,365,fill=c);RR(d,k,30,42,110,62,10,fill=c)
        d.line((56*k,80*k,84*k,80*k),fill=(236,236,236),width=6*k)
    return big(140,190,f)
def office():
    def f(d,k,im):
        d.rectangle((20*k,110*k,880*k,470*k),fill=(238,222,186),outline=(160,130,90),width=6*k);d.polygon([(0,110*k),(900*k,110*k),(840*k,50*k),(60*k,50*k)],fill=(176,92,66))
        for x in range(66,830,128):
            if not 300<x<530: d.rectangle((x*k,250*k,(x+76)*k,360*k),fill=(120,160,190),outline="white",width=6*k)
        d.rectangle((370*k,240*k,530*k,470*k),fill=(108,72,48));RR(d,k,170,130,730,220,10,fill=(16,66,140));d.text((450*k,177*k),"પ્રાંત કચેરી, ઝાલોદ",font=F(56*k),fill="white",anchor="mm")
    return big(900,470,f)
A2=lambda p,w=22:(lambda a:(cv2.arrowedLine(a,(12,60),(280,60),(28,14,178,255),w,cv2.LINE_AA,tipLength=.28),a[...,[2,1,0,3]])[1])(np.zeros((120,300,4),np.uint8))
class SJ:
    def __init__(s,T):
        s.T=T;W,H,V=T.W,T.H,T.V;s.HZ=int(H*(.36 if V else .34));s.bg=np.broadcast_to(np.linspace(252,222,H)[:,None,None],(H,W,3)).astype(np.uint8).copy()
        im=Image.new("RGB",(W,H));d=ImageDraw.Draw(im);z=s.HZ
        for y in range(z): p=y/z;d.line((0,y,W,y),fill=(int(120+100*p),int(182+50*p),int(232+10*p)))
        for y in range(z,H): p=(y-z)/(H-z);d.line((0,y,W,y),fill=(int(120-50*p),int(170-46*p),int(62-22*p)))
        r=np.random.default_rng(3);d.polygon([(0,z)]+[(x,z-20-int(38*abs(np.sin(x/170.)+.4*np.sin(x/61.)))) for x in range(0,W+20,20)]+[(W,z)],fill=(92,136,88))
        for i in range(-34,35):  # crop rows meeting at the horizon
            x=W/2+i*W*.085;d.line((W/2+i*W*.012,z,x+i*W*.05,H),fill=(74,124,44),width=9)
        s.field=np.array(im)[...,::-1].copy()
        s.b1=board("માલિક","ખેડૂત",(24,112,62));s.b2=board("હવે ચોપડે","સરકાર હસ્તક",RED);s.st=stamp("પ્રકાર બદલાયો!",96);s.al=pill("ખેડૂતોનો આક્ષેપ",54);s.sh=shield();s.arr=A2(0);s.q=lab("?",300,RED)
        s.crop=[E_(c,250) for c in("🌾","🌽","🥜")];s.farmer=E_("👨‍🌾",300 if V else 280)
        # top view with fields and road
        t=Image.new("RGB",(W,H),(134,176,92));d=ImageDraw.Draw(t)
        for i in range(7):
            for j in range(5):
                c=[(142,184,98),(122,166,80),(170,186,104),(152,176,84)][(i*3+j*5)%4];x,y=i*W/6-60,j*H/4-40;d.rectangle((x,y,x+W/6-10,y+H/4-10),fill=c)
                for q in range(int(y)+14,int(y+H/4)-14,22): d.line((x+10,q,x+W/6-20,q),fill=tuple(v-14 for v in c),width=4)
        s.top=np.array(t)[...,::-1].copy()
        s.vn=[s.sign(n) for n in("બંબેલા","ધાવડિયા","અનવરપુરા","ઝાલોદ","નાનસલાઈ","સાપોઈ")];s.six=lab("6 ગામ",150,RED)
        s.off=office();r=[(232,120,40),(250,250,250),(200,40,60),(240,190,50)];s.sit=[sitter(r[i],0) for i in range(4)];s.g18=lab("18 ગામ",150,RED);s.ch=pill("આમરણ ઉપવાસની ચીમકી",60)
        s.c2,s.c4=cal("જાન્યુઆરી","2","2027"),cal("જાન્યુઆરી","4","2027");s.t2,s.t4=lab("સરકારી બેઠક",92,DK),lab("કલેક્ટરને આવેદન",88,RED);s.env=E_("✉️",230)
        s.GD=rgba(R+"assets/people/nitin_gadkari_cutout.png",660);s.CM=rgba(R+"assets/people/bhupendra_patel_cm_cutout.png",720);s.n1=pill("નીતિન ગડકરી, કેન્દ્રીય માર્ગ મંત્રી",46);s.n2=pill("ભૂપેન્દ્ર પટેલ, મુખ્યમંત્રી",46)
        s.sw=cv2.imread(R+"assets/places/gandhinagar/swarnim_sankul_1.jpg")
        s.p=[s.pan("💍","પહેલાં લગ્ન","1"),s.pan("💌","પછી કંકોત્રી!","2"),s.pan("🐃","જેની લાઠી, એની ભેંસ","",780),s.pan("🌾","જેનો હાઈવે, એની જમીન?","",780)]
        s.fold=E_("📁",430);s.mag=E_("🔍",230);s.sm=lab("સ્પષ્ટ માહિતી?",110,DK);s.bk=stamp("હજી બાકી!",110)
        s.l1=pill("2014-15માં લીધેલી જમીન",52);s.l2=pill("આમાં જ હાઈવે બનાવો",52);s.l3=pill("વધારાની જમીન નહીં!",58,RED,"white");s.rd=E_("🛣️",250)
    def sign(s,n):
        f=F(56);w=int(tl(n,f))+60;im=shadowed(w,92,16,12);d=ImageDraw.Draw(im);d.rounded_rectangle((16,16,16+w,108),12,fill=(255,214,60),outline=(30,31,38),width=5);d.text((16+w/2,66),n,font=f,fill=(30,31,38),anchor="mm");return np.array(im)
    def pan(s,e,t,n,w=560,h=520):
        im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),26,fill="white",outline=(222,223,228),width=3);g=emoji(e,250);x=30+w/2-g.width/2+(120 if not n else 0);im.alpha_composite(g,(int(x),76))
        if e=="🐃": d.line((150,320,290,90),fill=(150,100,52),width=26);d.ellipse((277,77,303,103),fill=(150,100,52));d.ellipse((137,307,163,333),fill=(120,78,40))
        if e=="🌾": g=emoji("🛣️",230);im.alpha_composite(g,(110,86))
        if n: d.ellipse((56,56,136,136),fill=RED);d.text((96,99),n,font=F(56),fill="white",anchor="mm")
        f=F(78)
        while tl(t,f)>w-50: f=F(f.size-2)
        d.text((30+w/2,30+h-100),t,font=f,fill=RED if n=="2" or e=="🌾" else DK,anchor="mm");return np.array(im)
    def c(s,fr,im,cx,cy,k=1.,op=1.):
        if k<=.02 or op<=0: return
        if abs(k-1)>.004: im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_LINEAR)
        s.T.blit(fr,im,cx-im.shape[1]/2,cy-im.shape[0]/2,op)
    def flip(s,fr,a,b,cx,cy,v,k=1.):
        p=min(1,max(0,v/.4));q=a if p<.5 else b;m=max(.03,abs(np.cos(np.pi*p)));im=cv2.resize(q,(max(2,int(q.shape[1]*k*m)),int(q.shape[0]*k)),interpolation=cv2.INTER_AREA);s.T.blit(fr,im,cx-im.shape[1]/2,cy-im.shape[0]/2)
    def land(s,u,t1,t2,al=1):
        """the owner's board on a field: a stamp at t1, the board turns at t2"""
        V=s.T.V;W,H=s.T.W,s.T.H;z=1+.02*u;fr=cv2.warpAffine(s.field,np.float32([[z,0,W/2*(1-z)],[0,z,s.HZ*(1-z)]]),(W,H));cx,cy=(540,870) if V else (900,440);k=1.12 if V else 1.05
        s.flip(fr,s.b1,s.b2,cx,cy,u-t2,k)
        s.c(fr,s.farmer,(170 if V else 330),(1080 if V else 610)+(4*np.sin(u*5)),1)
        if t1<=u: v=u-t1;q=ease(v/.18);s.c(fr,s.st,(700 if V else 1400),(1075 if V else 590),1.8-.8*q,q)
        if al: s.c(fr,s.al,(300 if V else 270),(560 if V else 70),1,ease((u-.1)/.3))
        elif u>t1: s.c(fr,s.al,(800 if V else 1650),(470 if V else 290),1,ease((u-t1)/.3))
        return fr
    def road(s,u,eat=0,dur=1):
        """road with moving dashes; with eat the tarmac spreads over the field"""
        W,H,z=s.T.W,s.T.H,s.HZ;fr=s.field.copy();p=(.16+.52*(ease(u/dur*1.0)*.4+.6*u/dur)) if eat else .24;hw=W*p;c=W/2;tp=W*.014*(1+2*p)
        cv2.fillPoly(fr,[np.int32([[c-tp-3,z],[c+tp+3,z],[c+hw+26,H],[c-hw-26,H]])],(225,230,232),cv2.LINE_AA);cv2.fillPoly(fr,[np.int32([[c-tp,z],[c+tp,z],[c+hw,H],[c-hw,H]])],(74,70,68),cv2.LINE_AA)
        for l in((-.5,0,.5) if eat else (0,)):
            for i in range(12):
                a=((i+u*2.2)%12)/12;b=a+.035;f=lambda q:(z+(H-z)*q**2.2);g=lambda y:tp+(hw-tp)*(y-z)/(H-z);y0,y1=f(a),f(min(1,b));w0,w1=max(1,g(y0)*.03),max(1,g(y1)*.03);x0,x1=c+l*g(y0),c+l*g(y1)
                cv2.fillPoly(fr,[np.int32([[x0-w0,y0],[x0+w0,y0],[x1+w1,y1],[x1-w1,y1]])],(255,255,255) if l==0 else (60,200,250),cv2.LINE_AA)
        if eat: x=min(W*.93,c+hw*.62+190);s.c(fr,s.farmer,x,H*.62+10*abs(np.sin(u*6)),1.);s.c(fr,s.q,x-20,H*.62-230,.6+.04*np.sin(u*8),ease((u-3.2)/.3))
        else: s.c(fr,s.sh,W*.80,H*.45,1.25*ease(u/.35))
        return fr
    def vill(s,u,ts):
        W,H=s.T.W,s.T.H;fr=s.top.copy();x=np.arange(-40,W+60,20);yf=lambda x:H*.40+H*.05*np.sin(x/W*5);y=yf(x);P=np.int32(np.stack([x,y],1))
        for w,c in((150,(225,230,232)),(132,(74,70,68))): cv2.polylines(fr,[P],False,c,w,cv2.LINE_AA)
        for i in range(-1,24): a=i*95+(u*180)%95;cv2.line(fr,(int(a),int(yf(a))),(int(a+44),int(yf(a+44))),(255,255,255),8,cv2.LINE_AA)
        for i,t in enumerate(ts):
            if u<t: continue
            v=u-t;q=ease(v/.22);X=190+i*292;Y=yf(X)+(-190 if i%2==0 else 190);cv2.line(fr,(int(X),int(yf(X))),(int(X),int(Y)),(28,14,178),8,cv2.LINE_AA);cv2.circle(fr,(int(X),int(yf(X))),17,(28,14,178),-1,cv2.LINE_AA);cv2.circle(fr,(int(X),int(yf(X))),17,(255,255,255),4,cv2.LINE_AA);s.c(fr,s.vn[i],X,Y,1.5-.5*q,q)
        return fr
    def crops(s,u,ts,t2):
        fr=s.field.copy()
        for i,t in enumerate(ts):
            if u>=t: q=ease((u-t)/.2);s.c(fr,s.crop[i],330+i*430,390,(1.6-.6*q),q*(1-ease((u-t2)/.2)))
            if i and u>=t: s.c(fr,s.arr,115+i*430,390,.6,1-ease((u-t2)/.2))
        if u>=t2: v=u-t2;s.c(fr,s.b2 if v>.95 else s.b1,900,440,ease(v/.2)*1.05 if v<.95 else 1.05);v>1.0 and s.c(fr,s.st,1400,590,1.8-.8*ease((v-1)/.18),ease((v-1)/.18));s.c(fr,s.al,270,70)
        return fr
    def two(s,u,a,b,t1,t2,dx=330):
        fr=s.bg.copy();q=ease((u-t1)/.25);s.c(fr,s.p[a],960-dx,430,1.3-.3*q,q);q=ease((u-t2)/.25);s.c(fr,s.p[b],960+dx,430,1.5-.5*q,q);return fr
    def info(s,u,t2):
        fr=s.bg.copy();s.c(fr,s.fold,620,390,ease(u/.3));s.c(fr,s.mag,620+150*np.sin(u*2.6),380+50*np.cos(u*3.7),1);s.c(fr,s.sm,1280,290,1,ease((u-.7)/.3));q=ease((u-t2)/.18);s.c(fr,s.bk,1280,520,1.8-.8*q,q);return fr
    def corr(s,u,t1,t2,t3):
        W,H=s.T.W,s.T.H;fr=s.top.copy();y0,y1=250,570;v=ease((u-.1)/.4)
        if v>0: cv2.rectangle(fr,(0,y0),(int(W*v),y1),(150,200,226),-1);[cv2.line(fr,(x,y),(min(x+34,int(W*v)),y),(28,14,178),7,cv2.LINE_AA) for y in(y0,y1) for x in range(0,int(W*v),62)]
        s.c(fr,s.l1,520,180,1,ease((u-t1)/.3))
        if u>t2:
            X=int(W*ease((u-t2)/.6));cv2.rectangle(fr,(0,300),(X,520),(74,70,68),-1);cv2.rectangle(fr,(0,402),(X,418),(90,170,90),-1)
            for y in(355,465): [cv2.rectangle(fr,(x,y-4),(min(X,x+50),y+4),(255,255,255),-1) for x in range(int(u*160)%110-110,X,110) if x<X]
            s.c(fr,s.l2,520,650,1,ease((u-t2-.2)/.3));q=ease((u-t2-.7)/.2);s.c(fr,OK,1120,410,1.7-.7*q,q)
        if u>t3:
            a=ease((u-t3)/.3);o=fr.copy()
            for yy in((110,250),(570,730)):
                cv2.rectangle(o,(1180,yy[0]),(W,yy[1]),(28,14,178),-1)
            cv2.addWeighted(o,.62*a,fr,1-.62*a,0,fr);s.c(fr,s.l3,1500,410,1.5-.5*a,a);s.c(fr,NO,1330,650,a);s.c(fr,NO,1330,180,a)
        return fr
    def cal2(s,u):
        fr=s.bg.copy();q=ease(u/.25);s.c(fr,s.c2,620,400,1.4-.4*q,q);s.c(fr,s.t2,1290,400,1,ease((u-.6)/.3));return fr
    def cal4(s,u,t2):
        fr=s.bg.copy();q=ease(u/.25);s.c(fr,s.c4,620,400,1.4-.4*q,q);v=ease((u-t2)/.4);s.c(fr,s.env,1290,280+(1-v)*200,1.2,v);s.c(fr,s.t4,1290,520,1,v);return fr
    def fast(s,u,t18,t2):
        W,H=s.T.W,s.T.H;fr=s.bg.copy();cv2.rectangle(fr,(0,520),(W,H),(150,184,206),-1);s.c(fr,s.off,960,305,1.05*ease(u/.25) if u<.25 else 1.05);n=int(min(18,max(0,(u-t18)*14)))
        for i in range(n): r=i//9;j=i%9;s.c(fr,s.sit[(i*3+r)%4],230+j*182+(46 if r else 0),605+r*120,1.0)
        s.c(fr,s.g18,260,150,1,ease((u-t18)/.25));q=ease((u-t2)/.2);s.c(fr,s.ch,960,470,1.5-.5*q,q);return fr
    def ask(s,u,t2,dur):
        T=s.T;W=T.W
        if u<t2: fr=s.road(u);s.c(fr,s.GD,430-520*(1-ease(u/.4)),700,1.12);s.c(fr,s.n1,560,880-60,1,ease((u-.3)/.3))
        else: v=u-t2;fr=T.fit(s.sw,.5,.42,1.02+.05*v/(dur-t2));s.c(fr,s.CM,430-520*(1-ease(v/.4)),690,1.05);s.c(fr,s.n2,560,820,1,ease((v-.3)/.3))
        return fr
