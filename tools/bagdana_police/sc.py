# parking quarrel, viral phone, transfer, crowd grid, days left, CM frame. Works in 16:9 and 9:16 (park only)
from gfx import *
def pic(w,h,fn,k=2):
    im=Image.new("RGBA",(w*k,h*k));fn(ImageDraw.Draw(im),k,im);return np.array(im.resize((w,h),Image.LANCZOS))
def _car(c):
    def f(d,k,im):
        R=lambda a,b,x,y,r,**q:d.rounded_rectangle((a*k,b*k,x*k,y*k),r*k,**q)
        for y in(44,196): R(2,y,14,y+48,5,fill=(20,20,24));R(136,y,148,y+48,5,fill=(20,20,24))
        R(8,4,142,286,36,fill=c,outline=(30,30,36),width=4*k);R(24,78,126,130,14,fill=(38,50,66));R(24,212,126,244,12,fill=(38,50,66));R(28,138,122,204,10,outline=(255,255,255,90),width=3*k)
        R(18,10,44,24,6,fill=(255,240,170));R(106,10,132,24,6,fill=(255,240,170))
    return pic(150,290,f)
def txt(t,z,c,b=1,sw=0,sc="white"):
    f=F(z,b);im=Image.new("RGBA",(int(tl(t,f))+60,int(z*1.9)));ImageDraw.Draw(im).text((im.width/2,im.height/2),t,font=f,fill=c,anchor="mm",stroke_width=sw,stroke_fill=sc);return np.array(im)
def sbox(w,h,fn,r=24): im,d,p=base(w,h);fn(d,p,im);return np.array(im)
class Show:
    def __init__(s,T):
        s.T=T;W,H,V=T.W,T.H,T.V;s.y0=500 if V else 110;n=5 if V else 9;cw=W/n;s.cw=cw;im=Image.new("RGB",(W,H),(84,88,97));d=ImageDraw.Draw(im);r=np.random.default_rng(3)
        for _ in range(5000): x,y=r.integers(0,W),r.integers(0,H);g=int(r.integers(70,106));d.point((x,y),fill=(g,g+3,g+9))
        for i in range(n+1): x=i*cw;d.rectangle((x-5,s.y0-30,x+5,s.y0+320),fill=(240,240,240))
        d.rectangle((0,s.y0-36,W,s.y0-26),fill=(240,240,240));s.mid=n//2;a=np.array(im)[...,::-1].copy();cs=[(236,238,242),(52,92,160),(196,200,208),(210,150,40),(236,238,242),(60,130,90),(150,155,165),(52,92,160),(236,238,242)]
        for i in range(n):
            if i!=s.mid: T.blit(a,_car(cs[i]),i*cw+(cw-150)/2,s.y0+8)
        T.blit(a,txt("P",190,(240,240,240)),s.mid*cw+cw/2-txt("P",190,"white").shape[1]/2,s.y0-20);s.lot=a
        s.car=_car((190,24,36));s.cop=np.array(emoji("👮",230));s.man=np.array(emoji("🙏",190));s.q=txt("?",330,(255,214,60),1,14,(178,14,28))
        def bb(d,p,im): d.text((p+205,p+80),"#@!*%",font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",100),fill=RED,anchor="mm")
        s.bub=sbox(410,160,bb)
        def ph(d,k,im): d.rounded_rectangle((2*k,2*k,358*k,698*k),44*k,fill=(24,25,31),outline=(90,94,104),width=5*k)
        s.ph=pic(360,700,ph);s.play=pic(130,130,lambda d,k,im:(d.ellipse((2*k,2*k,128*k,128*k),fill=(178,14,28)),d.polygon([(50*k,36*k),(50*k,94*k),(98*k,65*k)],fill="white")));s.sh=[np.array(emoji(e,96)) for e in "📲👀💬📲👀💬"]
        def place(t,u,e): 
            def f(d,p,im): g=emoji(e,150);im.alpha_composite(g,(int(p+250-g.width/2),p+30));d.text((p+250,p+235),t,font=F(68),fill=DK,anchor="mm");d.text((p+250,p+310),u,font=F(46,0),fill=GR,anchor="mm")
            return sbox(500,360,f)
        s.a=place("બગદાણા","પોલીસ સ્ટેશન","🏠");s.b=place("ભાવનગર","હેડક્વાર્ટર","🏢")
        st=Image.new("RGBA",(560,220));d=ImageDraw.Draw(st);d.rounded_rectangle((6,6,554,214),20,outline=RED,width=12,fill=(255,255,255,235));d.text((280,114),"બદલી!",font=F(130),fill=RED,anchor="mm");s.st=np.array(st.rotate(8,Image.BICUBIC,expand=True))
        def man(d,k,im): d.ellipse((13*k,1*k,33*k,21*k),fill="white");d.rounded_rectangle((6*k,23*k,40*k,56*k),12*k,fill="white")
        s.pm=pic(46,56,man)[...,3]
    def pos(s,fr,a,cx,cy,g=1.):
        if g<=0:return
        if g!=1: a=cv2.resize(a,None,fx=max(.05,g),fy=max(.05,g),interpolation=cv2.INTER_LINEAR)
        s.T.blit(fr,a,cx-a.shape[1]/2,cy-a.shape[0]/2)
    def park(s,u,qt=99):
        W=s.T.W;fr=s.lot.copy();x=s.mid*s.cw+s.cw/2;g=ease(u/.8);y=s.y0+1000-g*490;s.pos(fr,s.car,x,y+(4*np.sin(u*60) if .8<u<1.1 else 0))
        dx=250 if s.T.V else 330;y=s.y0+510;hop=lambda p:-abs(np.sin(u*9+p))*22*(u>.9)
        if u<qt: s.pos(fr,s.cop,x+dx,y+hop(0),ease((u-.4)/.3))
        else: s.pos(fr,s.q,x+dx,y-10+12*np.sin(u*7),1.25-.25*ease((u-qt)/.3))
        s.pos(fr,s.man,x-dx,y+hop(1.5),ease((u-.55)/.3))
        if 1<u<qt: s.pos(fr,s.bub,x+dx-(10 if s.T.V else -30)+7*np.sin(u*47),y-225+5*np.sin(u*39),ease((u-1)/.2)*(1+.05*np.sin(u*20)))
        return fr
    def white(s): return np.full((s.T.H,s.T.W,3),(250,249,248),np.uint8)
    def viral(s,u):
        W=s.T.W;fr=s.white();x=W//2;s.pos(fr,s.ph,x,420+(1-ease(u/.35))*300);l=s.park(3+u*.01)[60:860,560:1360];l=cv2.resize(l[:,238:562],(324,800))[90:710];y=110+int((1-ease(u/.35))*300)
        fr[y:y+620,x-162:x+162]=l;s.pos(fr,s.play,x,420,1+.08*np.sin(u*9))
        for i,e in enumerate(s.sh):
            p=(u*.7+i*.17)%1;sd=-1 if i%2 else 1;s.T.blit(fr,e,x+sd*(300+90*(i//2))-48+20*np.sin(p*9+i),700-p*600,min(1,(1-p)*3,p*5))
        return fr
    def move(s,u):
        W=s.T.W;fr=s.white();y=360;xa,xb=330,W-570;s.pos(fr,s.a,xa,y,ease(u/.3));s.pos(fr,s.b,xb,y,ease((u-.1)/.3));g=ease((u-.3)/.5);x0,x1=xa+290,xb-290
        for x in range(x0,x1,44): cv2.line(fr,(x,y+110),(x+24,y+110),(28,14,178) if x<x0+(x1-x0)*g else (205,205,210),9,cv2.LINE_AA)
        s.pos(fr,s.cop,x0+20+(x1-x0-40)*g,y-20-abs(np.sin(g*9))*40)
        if u>.9: s.pos(fr,s.st,W/2,y+280,1+1.3*(1-ease((u-.9)/.2)))
        return fr
    def crowd(s,u,t2):
        fr=s.white();n=250;k=int(200*min(1,u/1.0)+50*ease((u-1.0)/.6));b=u>=t2
        if not hasattr(s,"h1"): s.h1,s.h2=txt("20 થી 25 લાખ ભક્તો",112,RED),txt("25 જાન્યુઆરીએ જ 6 લાખ!",112,RED)
        A=s.pm.astype(np.float32)[...,None]/255
        for i in range(n):
            x,y=235+(i%25)*58,200+(i//25)*56;c=(222,221,219)
            if b: c=(28,14,178) if i<60*min(1,(u-t2)/.6) else (205,203,240)
            elif i<k: c=(28,14,178) if i<200 else (60,130,235)
            q=fr[y:y+56,x:x+46];q[:]=(q*(1-A)+np.array(c)*A).astype(np.uint8)
        s.pos(fr,s.h2 if b else s.h1,800,115,1+.12*(1-ease((u-(t2 if b else 0))/.3)));return fr
    def days(s,u):
        fr=s.white()
        if not hasattr(s,"cal"):
            def f(d,p,im): d.rounded_rectangle((p,p,p+560,p+150),22,fill=RED);d.rectangle((p,p+110,p+560,p+150),fill=RED);d.text((p+280,p+78),"મહોત્સવને",font=F(76),fill="white",anchor="mm");d.text((p+280,p+345),"23",font=F(330),fill=DK,anchor="mm");d.text((p+280,p+545),"દિવસ બાકી",font=F(84),fill=RED,anchor="mm")
            s.cal=sbox(560,620,f)
        s.pos(fr,s.cal,s.T.W/2,440,1+.25*(1-ease(u/.3)));return fr
    def cm(s,fr,u):
        T=s.T;fr=cv2.convertScaleAbs(cv2.GaussianBlur(fr,(0,0),5),alpha=.62)
        if not hasattr(s,"c"):
            p=Image.open(jb_R+"assets/people/bhupendra_patel_cm_cutout.png").convert("RGBA");p=p.crop(p.getbbox());h=860;p=p.resize((int(p.width*h/p.height),h),Image.LANCZOS);s.c=np.array(p)
            f=F(46);g=F(36,0);w=520;im,d,q=base(w,130);d.rounded_rectangle((q,q,q+w,q+130),18,fill=RED);d.text((q+w/2,q+45),"ભૂપેન્દ્ર પટેલ",font=f,fill="white",anchor="mm");d.text((q+w/2,q+98),"મુખ્યમંત્રી, ગુજરાત",font=g,fill="white",anchor="mm");s.nm=np.array(im)
        i=ease(u/.35);T.blit(fr,s.c,1130+(1-i)*500,T.H-T.bh-860,i);T.blit(fr,s.nm,1310+(1-i)*500,T.H-T.bh-215,i);return fr
import jb;jb_R=jb.R
