from gfx import *
def _e(c,s): return np.array(emoji(c,s))
def lab(t,z,c,st=6):
    f=F(z);im=Image.new("RGBA",(int(tl(t,f))+60,int(z*1.8)));ImageDraw.Draw(im).text((im.width/2,im.height/2),t,font=f,fill=c,anchor="mm",stroke_width=st,stroke_fill="white");return np.array(im)
def tile(e,t,w=520,h=430,hot=0,z=66,es=210):
    im,d,p=base(w,h)
    if hot: d.rounded_rectangle((p,p,p+w,p+h),22,fill=RED)
    g=emoji(e,es);im.alpha_composite(g,(int(p+w/2-g.width/2),p+38));f=F(z)
    while tl(t,f)>w-50: f=F(f.size-2)
    d.text((p+w/2,p+h-76),t,font=f,fill="white" if hot else DK,anchor="mm");return np.array(im)
def arrow_(w,c):
    k=2;im=Image.new("RGBA",(w*k,150*k));d=ImageDraw.Draw(im);d.rounded_rectangle((0,52*k,(w-90)*k,98*k),20*k,fill=c);d.polygon([((w-110)*k,8*k),((w-2)*k,75*k),((w-110)*k,142*k)],fill=c);return np.array(im.resize((w,150),Image.LANCZOS))
class Show:
    def __init__(s,T):
        s.T=T;y=np.linspace(252,222,T.H)[:,None,None];s.bg=np.broadcast_to(y,(T.H,T.W,3)).astype(np.uint8).copy()
        s.A=[tile("🧹","સેવા કરે"),tile("🥜","મેવા મળે")];s.B=[tile("🥜","મેવા દેખાય",hot=1),tile("🧹","સેવા યાદ આવે!",hot=1)];s.ar,s.ar2=arrow_(230,DK+(255,)),arrow_(230,RED+(255,))
        s.k0,s.k1=lab("જૂની કહેવત",92,DK),lab("રાજકારણની કહેવત: ઊંધી!",92,RED)
        s.t0,s.t1=lab("નવી ટીમ",92,DK),lab("સેવા સાથી",230,RED,10);s.hand,s.spark=_e("🧹",190),_e("🤝",190)
        s.n=[lab(str(i),330,RED,10) for i in range(0,31)];s.pl=lab("30+",330,RED,10);s.y=lab("વર્ષથી ગુજરાતની સત્તાની બહાર",84,DK);s.v=tile("🗳️","ચૂંટણી 2027",620,470,1,88,230);s.ch=_e("🪑",250)
        s.d=[lab("1885",250,RED,10),lab("1923",250,RED,10),lab("કોંગ્રેસની સ્થાપના",74,DK),lab("સેવાદળની સ્થાપના",74,DK),lab("28 ડિસેમ્બર",120,DK)]
        def per(n,a,b_):
            im,d,p=base(800,470);cx=p+400;d.ellipse((cx-85,p+30,cx+85,p+200),fill=RED);d.ellipse((cx-28,p+58,cx+28,p+114),fill="white");d.pieslice((cx-52,p+122,cx+52,p+226),180,360,fill="white")
            f=F(84)
            while tl(n,f)>740: f=F(f.size-2)
            d.text((cx,p+275),n,font=f,fill=DK,anchor="mm");d.text((cx,p+355),a,font=F(54,0),fill=RED,anchor="mm");d.text((cx,p+418),b_,font=F(46,0),fill=GR,anchor="mm");return np.array(im)
        s.g0,s.g1,s.g2,s.g3=lab("કોના માર્ગદર્શન હેઠળ?",92,DK),per("બી. વી. શ્રીનિવાસ","રાષ્ટ્રીય મુખ્ય સંગઠક","કોંગ્રેસ સેવાદળ"),per("પ્રગતિબેન આહીર","અધ્યક્ષ","ગુજરાત કોંગ્રેસ સેવાદળ"),lab("કચ્છ સેવાદળે ટીમ લોન્ચ કરી",92,RED)
        b=emoji("🧹",300);s.br=[np.array(b.rotate(a,Image.BICUBIC,expand=True)) for a in range(-24,25,2)]
    def c(s,fr,im,cx,cy,k=1.,op=1.):
        if k<=.02 or op<=0: return
        if abs(k-1)>.004: im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_LINEAR)
        s.T.blit(fr,im,cx-im.shape[1]/2,cy-im.shape[0]/2,op)
    pop=staticmethod(lambda u:0 if u<=0 else ease(u/.28)*(1+.10*np.sin(min(1,u/.45)*np.pi)))
    def title(s,u):
        fr=s.bg.copy();s.c(fr,s.t0,960,270,1,ease(u/.3));s.c(fr,s.t1,960,490,s.pop(u-.35));s.c(fr,s.hand,560,790,s.pop(u-.7));s.c(fr,s.spark,1360,790,s.pop(u-.85));return fr
    def dates(s,u,q):
        fr=s.bg.copy();s.c(fr,s.d[4],960,210,1,ease(u/.25))
        s.c(fr,s.d[0],520,500,s.pop(u-.15));s.c(fr,s.d[2],520,700,1,ease((u-.35)/.3))
        s.c(fr,s.d[1],1400,500,s.pop(u-q));s.c(fr,s.d[3],1400,700,1,ease((u-q-.2)/.3))
        cv2.line(fr,(960,350),(960,760),(205,204,202),6);return fr
    def prov(s,u,a,m,f,g):
        """a serve, m reward, f flip, g second half"""
        fr=s.bg.copy()
        if u<f: s.c(fr,s.k0,960,215,1,ease(u/.3));T=s.A;t0,t1,A=a,m,s.ar
        else: s.c(fr,s.k1,960,215,s.pop(u-f));T=s.B;t0,t1,A=f+.25,g,s.ar2
        s.c(fr,T[0],500,590,s.pop(u-t0));s.c(fr,T[1],1420,590,s.pop(u-t1));k=ease((u-t1+.25)/.25)
        if k>.05: s.T.blit(fr,A[:,:max(2,int(A.shape[1]*k))],845,515)
        return fr
    def years(s,u,e):
        fr=s.bg.copy();x=min(1,u/1.7);n=int(30*ease(x));im=s.pl if x>=1 else s.n[n];sh=ease((u-e)/.35);cx=960-410*sh
        s.c(fr,im,cx,420,1+.06*np.exp(-max(0,u-1.7)*6)*(x>=1));s.c(fr,s.y,cx,690,.98-.18*sh)
        if u<e+.3: s.c(fr,s.ch,1500+260*ease(u/2.5),430,1,1-sh)
        s.c(fr,s.v,1440,470,s.pop(u-e-.05));return fr
    def guide(s,u,q,e):
        fr=s.bg.copy();s.c(fr,s.g0,960,150,1,ease(u/.3))
        for im,cx,t in((s.g1,500,.05),(s.g2,1420,q)): s.c(fr,im,cx,470,s.pop(u-t))
        s.c(fr,s.g3,960,860,s.pop(u-e));return fr
    def broom(s,fr,u,x=960,y=430): s.c(fr,s.br[int(12+11.5*np.sin(u*9))],x+60*np.sin(u*9),y,s.pop(u))
