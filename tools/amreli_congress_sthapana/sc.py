# Amreli Congress foundation day scenes: five assembly chairs (2017/2022), proverb pair, report card, portrait wall
from gfx import *
E_=lambda c,s:np.array(emoji(c,s))
def lab(t,z,c,b=1,sw=6):
    f=F(z,b);im=Image.new("RGBA",(int(tl(t,f))+50,int(z*1.9)));ImageDraw.Draw(im).text((im.width/2,im.height/2),t,font=f,fill=c,anchor="mm",stroke_width=sw,stroke_fill="white");return np.array(im)
def pill(t,z=42,bg="white",fg=DK):
    f=F(z,0);w=int(tl(t,f))+56;h=int(z*1.76);im=shadowed(w,h,14,12);d=ImageDraw.Draw(im);d.rounded_rectangle((14,14,14+w,14+h),12,fill=bg);d.rounded_rectangle((14,14,26,14+h),6,fill=RED);d.text((20+w/2,14+h/2+2),t,font=f,fill=fg,anchor="mm");return np.array(im)
def stamp(t,z=110):
    f=F(z);w=int(tl(t,f))+90;h=int(z*1.7);im=Image.new("RGBA",(w+40,h+40));d=ImageDraw.Draw(im);d.rounded_rectangle((20,20,20+w,20+h),20,fill=(255,255,255,240),outline=RED,width=12);d.text((20+w/2,20+h/2+4),t,font=f,fill=RED,anchor="mm");return np.array(im.rotate(7,Image.BICUBIC,expand=True))
def chair(c,w=230,h=320,k=3):
    """leader's chair drawn by code, seat colour c"""
    im=Image.new("RGBA",(w*k,h*k));d=ImageDraw.Draw(im);dk=tuple(int(v*.72) for v in c);G=(196,150,60)
    R=lambda x0,y0,x1,y1,r,f:d.rounded_rectangle((x0*k,y0*k,x1*k,y1*k),r*k,fill=f)
    for x in(40,176): R(x,236,x+16,316,5,(110,74,40))
    R(34,4,196,206,30,G);R(46,16,184,200,22,c)
    for y in(56,104,152):
        for x in(84,146): d.ellipse(((x-5)*k,(y-5)*k,(x+5)*k,(y+5)*k),fill=dk)
    R(12,132,46,152,10,G);R(184,132,218,152,10,G);R(18,146,38,236,6,(110,74,40));R(192,146,212,236,6,(110,74,40));R(24,196,206,246,16,G);R(32,188,198,232,14,dk)
    return np.array(im.resize((w,h),Image.LANCZOS))
def rgba(p,h):
    i=Image.open(p).convert("RGBA");i=i.crop(i.getchannel("A").point(lambda v:255*(v>40)).getbbox());i=i.resize((int(i.width*h/i.height),h),Image.LANCZOS);A=i.getchannel("A");q=Image.new("L",(i.width+40,i.height+40));q.paste(A,(20,20));g=np.array(q.filter(ImageFilter.MaxFilter(11)).filter(ImageFilter.GaussianBlur(1.5)));o=Image.fromarray(np.dstack([np.full(g.shape+(3,),255,np.uint8),g]));o.alpha_composite(i,(20,20));return np.array(o)
SEAT=["ધારી","અમરેલી","લાઠી","સાવરકુંડલા","રાજુલા"]
class SC_:
    def __init__(s,T):
        s.T=T;W,H=T.W,T.H;s.bg=np.broadcast_to(np.linspace(252,226,H)[:,None,None],(H,W,3)).astype(np.uint8).copy();s.bg[640:]=(np.linspace(206,190,H-640)[:,None,None]*np.array([.98,1,1.02])).astype(np.uint8)
        s.ch={"inc":chair((24,120,190)),"bjp":chair((236,120,30)),"no":chair((176,178,186))};s.sn=[pill(n,46) for n in SEAT];s.y17,s.y22=lab("2017",190,RED),lab("2022",190,RED)
        s.t17,s.t22=pill("અમરેલી જિલ્લો: કોંગ્રેસની બેઠકો",50),pill("અમરેલી જિલ્લો: ભાજપની બેઠકો",50);s.n=[lab(f"{i}/5",190,DK) for i in range(6)];s.zero=stamp("0/5  મીંડું!",150);s.five=stamp("5/5",150);s.src=pill("વિધાનસભા ચૂંટણીનાં પરિણામ",34)
        s.CM=rgba(R+"assets/people/bhupendra_patel_cm_cutout.png",760);s.cmn=pill("ભૂપેન્દ્ર પટેલ, મુખ્યમંત્રી",46);s.sw=cv2.imread(R+"assets/places/gandhinagar/swarnim_sankul_1.jpg")
        s.p=[s.pan("📢","🍒","બોલે એના બોર વેચાય",0),s.pan("🗳️","✅","બૂથ સાચવે એના મત",1)];s.rc=[s.card(k) for k in(0,1)];s.hand=E_("✋",330);s.smirk=E_("😏",330)
    def pan(s,a,b,t,hot,w=760,h=520):
        im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),26,fill="white",outline=(222,223,228),width=3)
        for e,x in((a,w*.3),(b,w*.7)): g=emoji(e,240);im.alpha_composite(g,(int(30+x-g.width/2),84))
        f=F(76)
        while tl(t,f)>w-60: f=F(f.size-2)
        d.text((30+w/2,h-60),t,font=f,fill=RED if hot else DK,anchor="mm");return np.array(im)
    def card(s,k,w=860,h=560):
        im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),24,fill="white");d.rounded_rectangle((30,30,30+w,160),24,fill=RED);d.rectangle((30,120,30+w,160),fill=RED);d.text((30+w/2,98),"સરકારનું પરિણામપત્રક",font=F(70),fill="white",anchor="mm")
        for y,a,b in((250,"જિલ્લો","અમરેલી"),(360,"વિષય","ખેડૂતોના પ્રશ્ન"),(480,"ઉકેલાયા","?" if k else "...")):
            d.text((80,y),a,font=F(56,0),fill=GR,anchor="lm");d.text((400,y),b,font=F(120 if b=="?" else 60),fill=RED if y==480 else DK,anchor="lm");d.line((70,y+56,w-10,y+56),fill=(222,223,228),width=3)
        return np.array(im)
    def c(s,fr,im,cx,cy,k=1.,op=1.):
        if k<=.02 or op<=0: return
        if abs(k-1)>.004: im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_LINEAR)
        s.T.blit(fr,im,cx-im.shape[1]/2,cy-im.shape[0]/2,op)
    X=lambda s,i:250+i*355
    def seats(s,u,kind,t0,step,fall=None):
        """chairs pop one by one; with fall they slide off the frame and grey outlines of names stay"""
        fr=s.bg.copy();k=min(5,max(0,int((u-t0)/step)+1)) if u>=t0 else 0
        s.c(fr,s.y22 if kind=="bjp" else s.y17,300,150,ease(u/.25));s.c(fr,s.t22 if kind=="bjp" else s.t17,900,140,1,ease((u-.15)/.3))
        for i in range(5):
            s.c(fr,s.sn[i],s.X(i),720)
            if i<k: q=ease((u-t0-i*step)/.2);s.c(fr,s.ch[kind],s.X(i),515,1.5-.5*q,q)
        s.c(fr,s.n[k],1420,150,.8);s.c(fr,s.src,1640,975);return fr
    def gone(s,u,tz):
        fr=s.bg.copy();s.c(fr,s.y22,300,150,ease(u/.2));s.c(fr,s.t17,900,140)
        for i in range(5):
            s.c(fr,s.sn[i],s.X(i),720);v=max(0,u-.25-i*.14);s.c(fr,s.ch["inc"],s.X(i)+260*v+2600*v*v,515-60*np.sin(min(1,v*3)*np.pi))
        q=ease((u-tz)/.18);s.c(fr,s.zero,960,480,1.9-.9*q,q);s.c(fr,s.src,1640,975);return fr
    def slip(s,u,D):
        fr=s.bg.copy();s.c(fr,s.hand,340,440+10*np.sin(u*7),1.25)
        for i in range(5): v=max(0,u-.5-(4-i)*.42);s.c(fr,s.ch["inc"],700+i*240+1100*v*v,500+6*np.sin(u*20+i)*(v>0))
        return fr
    def prov(s,u,t2):
        fr=s.bg.copy();q=ease(u/.25);s.c(fr,s.p[0],500,510,1.3-.3*q,q);q=ease((u-t2)/.25);s.c(fr,s.p[1],1400,510,1.4-.4*q,q);return fr
    def gov(s,u,D,rep=None,sm=0):
        T=s.T;fr=T.fit(s.sw,.5,.42,1.02+.05*u/D)
        if rep is None and not sm: s.c(fr,s.CM,430-520*(1-ease(u/.4)),690,1.05);s.c(fr,s.cmn,560,60+0*u,1,ease((u-.3)/.3))
        if rep is not None: s.c(fr,s.CM,360-520*(1-ease(u/.4)),690,1.05);s.c(fr,s.cmn,400,60,1,ease((u-.3)/.3));q=ease((u-.25)/.3);s.c(fr,s.rc[1 if u>rep else 0],1180,500,1.15*(1.2-.2*q),q)
        if sm: q=ease(u/.3);s.c(fr,s.smirk,960,430,1.3*q+.04*np.sin(u*8))
        return fr
