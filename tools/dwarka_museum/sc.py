from gfx import *
E_=lambda c,s:np.array(emoji(c,s))
def lab(t,z,c,b=1,sw=6):
    f=F(z,b);im=Image.new("RGBA",(int(tl(t,f))+50,int(z*1.9)));ImageDraw.Draw(im).text((im.width/2,im.height/2),t,font=f,fill=c,anchor="mm",stroke_width=sw,stroke_fill="white");return np.array(im)
def pill(t,z=42,bg="white",fg=DK):
    f=F(z,0);w=int(tl(t,f))+56;h=int(z*1.76);im=shadowed(w,h,14,12);d=ImageDraw.Draw(im);d.rounded_rectangle((14,14,14+w,14+h),12,fill=bg);d.rounded_rectangle((14,14,26,14+h),6,fill=RED);d.text((20+w/2,14+h/2+2),t,font=f,fill=fg,anchor="mm");return np.array(im)
def stamp(t,z=110):
    f=F(z);w=int(tl(t,f))+90;h=int(z*1.7);im=Image.new("RGBA",(w+40,h+40));d=ImageDraw.Draw(im);d.rounded_rectangle((20,20,20+w,20+h),20,fill=(255,255,255,240),outline=RED,width=12);d.text((20+w/2,20+h/2+4),t,font=f,fill=RED,anchor="mm");return np.array(im.rotate(7,Image.BICUBIC,expand=True))
def rgba(p,h):
    i=Image.open(p).convert("RGBA");i=i.crop(i.getchannel("A").point(lambda v:255*(v>40)).getbbox());i=i.resize((int(i.width*h/i.height),h),Image.LANCZOS);A=i.getchannel("A");q=Image.new("L",(i.width+40,i.height+40));q.paste(A,(20,20));g=np.array(q.filter(ImageFilter.MaxFilter(11)).filter(ImageFilter.GaussianBlur(1.5)));o=Image.fromarray(np.dstack([np.full(g.shape+(3,),255,np.uint8),g]));o.alpha_composite(i,(20,20));return np.array(o)
def pan(e,t,hot,w=760,h=520,z=250):
    im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),26,fill="white",outline=(222,223,228),width=3)
    for i,c in enumerate(e): g=emoji(c,z);im.alpha_composite(g,(int(30+w*(i+1)/(len(e)+1)-g.width/2),84))
    f=F(76)
    while tl(t,f)>w-60: f=F(f.size-2)
    d.text((30+w/2,h-60),t,font=f,fill=RED if hot else DK,anchor="mm");return np.array(im)
def sack(w=430,h=560,k=2):
    im=Image.new("RGBA",(w*k,h*k));d=ImageDraw.Draw(im);R=lambda a,r,f:d.rounded_rectangle([v*k for v in a],r*k,fill=f)
    R((20,20,w-20,h-10),46,(150,146,136));R((34,30,w-34,h-24),40,(196,191,178));R((34,30,w-34,70),14,(168,163,150))
    for x in range(50,w-50,22): d.line((x*k,40*k,(x+10)*k,60*k),fill=(120,116,106),width=3*k)
    R((34,190,w-34,390),0,RED);d.text((w/2*k,250*k),"મજબૂત",font=F(84*k),fill="white",anchor="mm");d.text((w/2*k,338*k),"સિમેન્ટ",font=F(76*k),fill="white",anchor="mm");return np.array(im.resize((w,h),Image.LANCZOS))
def folder(i,w=430,h=74):
    im=shadowed(w,h,14,12);d=ImageDraw.Draw(im);c=[(238,190,92),(226,170,70)][i%2];d.rounded_rectangle((14,14,14+w,14+h),10,fill=c);d.rounded_rectangle((34,24,300,14+h-10),6,fill="white");d.text((167,14+h/2+2),f"તપાસ સમિતિ",font=F(36),fill=DK,anchor="mm");d.ellipse((w-60,28,w-20,68),fill=RED);return np.array(im)
class SC_:
    def __init__(s,T):
        s.T=T;W,H=T.W,T.H;s.bg=np.broadcast_to(np.linspace(252,226,H)[:,None,None],(H,W,3)).astype(np.uint8).copy();s.bg[700:]=(np.linspace(206,190,H-700)[:,None,None]*np.array([.98,1,1.02])).astype(np.uint8)
        s.pc=[lab(f"{i}%",250,RED) for i in range(99)];s.pt=pill("મ્યુઝિયમનું કામ પૂરું",54);s.rib=pill("બાકી: ખાલી લોકાર્પણ ✂".replace(" ✂",""),50)
        s.dg=[lab(x,250,RED) for x in("6:30",)][0];s.day=pill("સોમવાર, 28 ડિસેમ્બર, સવારે",54)
        s.p=[pan("🥭⏳","ઉતાવળે આંબા ન પાકે",0),pan("🏛️🏚️","93 કરોડેય છત ન પાકી!",1)];s.g=[pan("🐄","પહેલાં: ગૌશાળા",0),pan("🏛️","હવે: મ્યુઝિયમ",1)];s.gs=pill("પાલ આંબલિયાનો દાવો",44)
        s.sk=sack();s.q=lab("?",420,RED,1,10);s.fo=[folder(i) for i in range(7)];s.cr=lab("ગુનેગાર",120,DK);s.how=lab("કેટલા?",210,RED);s.sus=E_("🕵️",300)
        s.CM=rgba(R+"assets/people/bhupendra_patel_cm_cutout.png",760);s.cmn=pill("ભૂપેન્દ્ર પટેલ, મુખ્યમંત્રી",46);s.sw=cv2.imread("sankul.jpg");s.ex=s.exam();s.np=stamp("નાપાસ!",150);s.rep=s.report();s.br=[E_("🧱",z) for z in(150,190,230)];s.cm=E_("💬",420);s.cmt=lab("કોમેન્ટમાં લખજો",150,RED);s.who=lab("જવાબદાર કોણ?",130,RED)
        r=np.random.default_rng(3);s.bp=[(r.uniform(600,1320),r.uniform(640,900),r.uniform(0,1.3),int(r.integers(3))) for _ in range(34)];s.bp.sort(key=lambda b:b[1])
    def exam(s,w=1000,h=620):
        im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),20,fill="white");d.rounded_rectangle((30,30,30+w,150),20,fill=RED);d.rectangle((30,120,30+w,150),fill=RED);d.text((30+w/2,92),"પરીક્ષાનું પરિણામ",font=F(70),fill="white",anchor="mm")
        for y,a,b in((240,"વિદ્યાર્થી","મ્યુઝિયમની છત"),(360,"વિષય","ભાર ખમવાની ચકાસણી"),(480,"વાલી","તંત્રની દેખરેખ")): d.text((80,y),a,font=F(52,0),fill=GR,anchor="lm");d.text((330,y),b,font=F(62),fill=DK,anchor="lm");d.line((70,y+56,w-10,y+56),fill=(222,223,228),width=3)
        return np.array(im)
    def report(s,w=460,h=580):
        im=shadowed(w,h,24);d=ImageDraw.Draw(im);d.rounded_rectangle((24,24,24+w,24+h),12,fill="white",outline=(205,206,212),width=3);d.rectangle((24,24,24+w,130),fill=RED);d.text((24+w/2,80),"તપાસ રિપોર્ટ",font=F(62),fill="white",anchor="mm")
        for i in range(8): d.rounded_rectangle((64,180+i*46,24+w-(40 if i%3 else 120),194+i*46),6,fill=(214,215,220))
        return np.array(im)
    def c(s,fr,im,cx,cy,k=1.,op=1.):
        if k<=.02 or op<=0: return
        if abs(k-1)>.004: im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_LINEAR)
        s.T.blit(fr,im,cx-im.shape[1]/2,cy-im.shape[0]/2,op)
    def pct(s,u,D):
        fr=s.bg.copy();n=int(98*ease((u-.1)/1.0));s.c(fr,s.pt,960,170,1,ease(u/.25));s.c(fr,s.pc[n],960,400,1+.05*(n==98)*np.sin(min(1,max(0,u-1.1)*4)*np.pi))
        x0,x1,y0,y1=360,1560,570,660;cv2.rectangle(fr,(x0-6,y0-6),(x1+6,y1+6),(255,255,255),-1);cv2.rectangle(fr,(x0,y0),(x1,y1),(216,214,212),-1);cv2.rectangle(fr,(x0,y0),(int(x0+(x1-x0)*n/100),y1),(28,14,178),-1);return fr
    def clock(s,u,D):
        fr=s.bg.copy();cx,cy,r=560,420,270;cv2.circle(fr,(cx,cy+10),r+18,(170,168,166),-1,cv2.LINE_AA);cv2.circle(fr,(cx,cy),r+16,(28,14,178),-1,cv2.LINE_AA);cv2.circle(fr,(cx,cy),r,(255,255,255),-1,cv2.LINE_AA)
        for i in range(12): a=i*np.pi/6;p=lambda q:(int(cx+q*np.sin(a)),int(cy-q*np.cos(a)));cv2.line(fr,p(r-34 if i%3 else r-54),p(r-12),(52,45,45),8 if i%3 else 14,cv2.LINE_AA)
        m=5.2*60+(6.5-5.2)*60*ease(u/.8)
        for a,q,w in((m/720*2*np.pi,140,20),(m/60*2*np.pi,205,13)): cv2.line(fr,(cx,cy),(int(cx+q*np.sin(a)),int(cy-q*np.cos(a))),(52,45,45),w,cv2.LINE_AA)
        cv2.circle(fr,(cx,cy),18,(28,14,178),-1,cv2.LINE_AA);s.c(fr,s.day,1280,290,1,ease(u/.3));q=ease((u-.55)/.25);s.c(fr,s.dg,1280,510,1.6-.6*q,q);return fr
    def two(s,p,u,t2,top=None):
        fr=s.bg.copy();q=ease(u/.25);s.c(fr,p[0],500,470,1.3-.3*q,q);q=ease((u-t2)/.25);s.c(fr,p[1],1400,470,1.4-.4*q,q)
        if top is not None: s.c(fr,top,960,110,1,ease((u-.2)/.3))
        return fr
    def cement(s,u,D):
        fr=s.bg.copy();q=ease(u/.3);x=620+1500*max(0,u-1.2)**2;s.c(fr,s.sk,x,460+6*np.sin(u*30)*(u>1),1.3-.3*q,q);q=ease((u-.9)/.25);s.c(fr,s.q,1300,430,1.6-.6*q+.04*np.sin(u*8),q);return fr
    def files(s,u,t2):
        fr=s.bg.copy();s.c(fr,s.fo[0]*0,0,0,0)
        for i in range(7):
            v=u-.1-i*.2
            if v>0: y=740-i*80;s.c(fr,s.fo[i],520+((i*37)%50-25),y-500*(1-ease(v/.2)))
        q=ease((u-t2)/.25);s.c(fr,s.sus,1330,250,1.3-.3*q,q);s.c(fr,s.cr,1330,480,1,q);q=ease((u-t2-.35)/.2);s.c(fr,s.how,1330,660,1.7-.7*q,q);return fr
    def examf(s,u,t2):
        fr=s.bg.copy();q=ease(u/.3);s.c(fr,s.ex,960,440,1.2-.2*q,q);q=ease((u-t2)/.16);s.c(fr,s.np,1230,470,2.2-1.2*q,q);return fr
    def bury(s,u,D):
        fr=s.bg.copy();s.c(fr,s.rep,960,430+60*ease((u-.8)/1.2),1.2-.2*ease(u/.25),ease(u/.25))
        for x,y,t,z in s.bp:
            v=u-.35-t
            if v>0: s.c(fr,s.br[z],x,min(y,-150+1900*v*v+400*v))
        return fr
    def say(s,u,D):
        fr=s.bg.copy();q=ease(u/.2);s.c(fr,s.cm,960,330+10*np.sin(u*7),1.4-.4*q,q);s.c(fr,s.cmt,960,680,1,ease((u-.1)/.25));return fr
    def gov(s,u,D,sl=1):
        T=s.T;fr=T.fit(s.sw,.5,.42,1.02+.05*u/D);i=ease(u/.4) if sl else 1;s.c(fr,s.CM,430-520*(1-i),690,1.05);s.c(fr,s.cmn,560,60,1,ease((u-.3)/.3) if sl else 1);return fr
