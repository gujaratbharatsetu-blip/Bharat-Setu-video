import json,math,cairocffi as C
from gfx import *
WHITE=(250,249,248)
def cz(w,h,fn,k=1.0,bg=None):
    s=C.ImageSurface(C.FORMAT_ARGB32,w,h);c=C.Context(s)
    if bg: c.set_source_rgb(*bg);c.paint()
    c.scale(k,k);fn(c);s.flush();return np.frombuffer(bytes(s.get_data()),np.uint8).reshape(h,w,4).copy()
def over(bg,a,x,y,op=1.):
    """premultiplied BGRA from cairo onto a BGR frame"""
    x,y=int(x),int(y);h,w=a.shape[:2];x0,y0,x1,y1=max(0,x),max(0,y),min(bg.shape[1],x+w),min(bg.shape[0],y+h)
    if x1<=x0 or y1<=y0 or op<=0:return
    q=a[y0-y:y1-y,x0-x:x1-x].astype(np.float32)*op;t=bg[y0:y1,x0:x1];t[:]=np.clip(t*(1-q[...,3:]/255)+q[...,:3],0,255).astype(np.uint8)
def sphere(r,col=(.07,.07,.09),hi=(1,1,1)):
    def f(c):
        g=C.RadialGradient(r*.75,r*.65,r*.05,r+4,r+4,r);g.add_color_stop_rgb(0,*hi);g.add_color_stop_rgb(.28,*[a*.55+b*.45 for a,b in zip(col,hi)]);g.add_color_stop_rgb(.7,*col);g.add_color_stop_rgb(1,*[a*.5 for a in col]);c.set_source(g);c.arc(r+4,r+4,r,0,7);c.fill()
    return cz(2*r+8,2*r+8,f)
class Sc:
    def __init__(s,T):
        s.T=T;W,H=s.W,s.H=T.W,T.H;s.ph=H-T.bh
        def tag(t):
            f=F(34,0);w=int(tl(t,f))+44;im=Image.new("RGBA",(w,56));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,55),10,fill=(30,30,36,215));d.text((w/2,30),t,font=f,fill="white",anchor="mm");return np.array(im)
        s.tags={t:tag(t) for t in("ગ્રાફિક્સ","એક્સ-રે","ઓપરેશન થિયેટર","દૂરબીનથી દેખાતું દૃશ્ય")};s.ball={r:sphere(r) for r in range(20,120,2)}
        # question disc
        s.q=[]
        for r in range(50,62):
            im=Image.new("RGBA",(2*r+12,2*r+12));d=ImageDraw.Draw(im);k=r+6;d.ellipse((k-r-4,k-r-4,k+r+4,k+r+4),fill="white");d.ellipse((k-r+3,k-r+3,k+r-3,k+r-3),fill=RED);d.text((k,k+4),"?",font=F(r*1.35),fill="white",anchor="mm");s.q.append(np.array(im))
        s.xr=cv2.imread("raw/xray.jpg");s.bl=cv2.imread("raw/ball.jpg");s._wheel();s._lung();s._map();s.ph_={}
    def tag(s,fr,t,x=36,y=36): s.T.blit(fr,s.tags[t],x,y)
    def disc(s,fr,x,y,t):
        a=s.q[int(round(5.5+5.4*math.sin(t*6)))];s.T.blit(fr,a,x-a.shape[1]/2,y-a.shape[0]/2)
    # bicycle wheel + enlarged bearing
    def _wheel(s):
        def w(c):
            c.translate(345,345)
            for r,l,col in((322,34,(.13,.13,.15)),(296,12,(.72,.74,.78))): c.set_line_width(l);c.set_source_rgb(*col);c.arc(0,0,r,0,7);c.stroke()
            c.set_line_width(3);c.set_source_rgb(.58,.6,.65)
            for i in range(28): a=i*math.pi/14;b=a+(.5 if i%2 else -.5);c.move_to(24*math.cos(b),24*math.sin(b));c.line_to(290*math.cos(a),290*math.sin(a));c.stroke()
            c.set_source_rgb(.7,.05,.11);c.rectangle(270,-16,36,32);c.fill();c.set_source_rgb(.3,.31,.35);c.arc(0,0,40,0,7);c.fill()
        s.wh=cz(690,690,w)
        def b(c):
            c.translate(275,275)
            for r0,r1,a in((262,206,.80),(132,76,.80)):
                g=C.LinearGradient(-r0,-r0,r0,r0);g.add_color_stop_rgb(0,.95,.96,.98);g.add_color_stop_rgb(.5,.6,.63,.68);g.add_color_stop_rgb(1,.86,.88,.91);c.set_source(g);c.set_line_width(r0-r1);c.arc(0,0,(r0+r1)/2,0,7);c.stroke();c.set_source_rgb(.38,.4,.45);c.set_line_width(3)
                for r in(r0,r1): c.arc(0,0,r,0,7);c.stroke()
        s.br=cz(550,550,b)
    def WHEEL(s,t,t0,t1):
        fr=np.full((s.H,s.W,3),WHITE,np.uint8);u=t-t0;cx,cy=520,410;a=u*150
        M=cv2.getRotationMatrix2D((345,345),-a,1);over(fr,cv2.warpAffine(s.wh,M,(690,690),flags=cv2.INTER_LINEAR),cx-345,cy-345)
        i=ease((u-.25)/.5)
        if i>0:
            X,Y=1240,400;cv2.line(fr,(cx,cy-40),(int(cx+(X-cx)*i),int(cy-40+(Y-262-cy+40)*i)),(28,14,178),4,cv2.LINE_AA);cv2.line(fr,(cx,cy+40),(int(cx+(X-cx)*i),int(cy+40+(Y+262-cy-40)*i)),(28,14,178),4,cv2.LINE_AA)
            over(fr,s.br,X-275,Y-275,i);b=s.ball[36]
            for k in range(8): q=math.radians(a*.55)+k*math.pi/4;over(fr,b,X+169*math.cos(q)-40,Y+169*math.sin(q)-40,i)
        s.tag(fr,"ગ્રાફિક્સ");return fr
    # child airway drawing, 1920x1080 design units, rendered at 2x
    PATH=[(960,170),(960,300),(960,470),(985,520),(1035,560)]
    def _lung(s):
        def f(c):
            c.set_source_rgb(.87,.885,.92);c.arc(960,120,150,0,7);c.fill();c.rectangle(905,240,110,90);c.fill()
            c.move_to(905,300);c.curve_to(800,330,560,330,500,480);c.line_to(430,1080);c.line_to(1490,1080);c.line_to(1420,480);c.curve_to(1360,330,1120,330,1015,300);c.close_path();c.fill()
            for sg in(-1,1):
                c.save();c.translate(960,0);c.scale(sg,1);c.move_to(70,420);c.curve_to(150,330,260,400,300,540);c.curve_to(345,700,350,830,320,880);c.curve_to(240,850,170,840,95,(800 if sg<0 else 760));c.curve_to(70,700,95,640,80,560);c.close_path()
                g=C.LinearGradient(70,380,340,880);g.add_color_stop_rgb(0,.97,.70,.70);g.add_color_stop_rgb(1,.86,.42,.45);c.set_source(g);c.fill_preserve();c.set_source_rgb(.72,.28,.32);c.set_line_width(5);c.stroke();c.restore()
            c.set_line_cap(1);c.set_line_join(1)
            for lw,col in((60,(.35,.5,.66)),(48,(.93,.97,1))):
                c.set_source_rgb(*col);c.set_line_width(lw);c.move_to(960,170);c.line_to(960,470);c.stroke();c.set_line_width(lw*.82)
                for sg in(-1,1): c.move_to(960,470);c.curve_to(960+sg*20,510,960+sg*50,540,960+sg*110,590);c.stroke()
                c.set_line_width(lw*.45 if lw==48 else lw*.5)
                for sg in(-1,1):
                    for dx,dy in((90,-60),(110,60),(40,150)): c.move_to(960+sg*110,590);c.line_to(960+sg*(110+dx),590+dy);c.stroke()
            c.set_source_rgb(.55,.68,.8);c.set_line_width(5)
            for y in range(290,460,28): c.move_to(938,y);c.line_to(982,y);c.stroke()
        s.lu=cz(3840,2160,f,2.0,(.973,.976,.98))[...,:3]
    def lungf(s,t,t0,cx,cy,z,mode):
        u=t-t0;br=1+.012*math.sin(u*(9 if mode=="cough" else 3.2));k=z*br
        if mode=="cough" and u%1.1<.35: cx+=5*math.sin(u*60)
        S=k/2;M=np.float32([[S,0,960-2*cx*S],[0,S,470-2*cy*S]]);fr=cv2.warpAffine(s.lu,M,(1920,1080),flags=cv2.INTER_AREA if S<.7 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        P=lambda x,y:(960+(x-cx)*k,470+(y-cy)*k)
        if mode=="cough":
            for j in range(3):
                p=((u*.9+j/3)%1);ov=fr.copy();x,y=P(960,170);cv2.ellipse(ov,(int(x),int(y)),(int(60+190*p),int(40+120*p)),0,200,340,(28,14,178),7,cv2.LINE_AA);cv2.addWeighted(ov,1-p,fr,p,0,fr)
        if mode in("drop","narrow"):
            p=1 if mode=="narrow" else ease((u-.5)/2.0);L=s.PATH;d=[0]
            for a,b in zip(L,L[1:]): d.append(d[-1]+math.dist(a,b))
            q=p*d[-1];x=np.interp(q,d,[a[0] for a in L]);y=np.interp(q,d,[a[1] for a in L])
            if mode=="narrow": x+=2.5*math.sin(u*9)
            X,Y=P(x,y);r=int(np.clip(17*k,20,118))//2*2;over(fr,s.ball[r],X-r-4,Y-r-4)
            if p>.98 and mode=="drop": rr=int(46*k*(1+.08*math.sin(u*8)));cv2.circle(fr,(int(X),int(Y)),rr,(28,14,178),9,cv2.LINE_AA)
        if mode=="q": X,Y=P(1035,560);s.disc(fr,X,Y,u)
        s.tag(fr,"ગ્રાફિક્સ");return fr
    def COUGH(s,t,a,b): return s.lungf(t,a,960,450,1.0,"cough")
    def GUEST(s,t,a,b): return s.lungf(t,a,960+45*ease((t-a)/1.2),450+60*ease((t-a)/1.2),1.0+.55*ease((t-a)/1.2),"q")
    def DROP(s,t,a,b): p=ease((t-a-.3)/2.4);return s.lungf(t,a,960+30*p,330+190*p,1.15+.55*p,"drop")
    def NARROW(s,t,a,b): return s.lungf(t,a,1010,560,2.7+.25*(t-a),"narrow")
    # Rajasthan + Gujarat map
    CT={"ચિત્તોડગઢ":(74.63,24.88),"ઉદયપુર":(73.70,24.58),"અમદાવાદ":(72.60,23.04)}
    def _map(s):
        S=330;s.S=S;s.pj=lambda lo,la:((lo-67)*S*.91,(31-la)*S);g=json.load(open("geo.json"));w,h=int(12.6*S*.91),int(11.5*S)
        def f(c):
            for n,col in(("Gujarat",(.88,.89,.90)),("Rajasthan",(.98,.86,.80))):
                for r in g[n]:
                    for i,p in enumerate(r): (c.line_to if i else c.move_to)(*s.pj(*p[:2]))
                    c.close_path()
                c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgb(.70,.09,.16);c.set_line_width(6);c.stroke()
        m=cz(w,h,f,1.0,(.973,.976,.98))[...,:3];im=Image.fromarray(m[...,::-1]);d=ImageDraw.Draw(im)
        d.text(s.pj(73.6,26.6),"રાજસ્થાન",font=F(170),fill=(178,60,40),anchor="mm");d.text(s.pj(71.3,22.35),"ગુજરાત",font=F(120),fill=(120,120,130),anchor="mm");s.mp=np.array(im)[...,::-1].copy()
        s.lab={};
        for n in s.CT:
            fo=F(46);ww=int(tl(n,fo))+44;i2=shadowed(ww,70,16,12,110,7);d=ImageDraw.Draw(i2);d.rounded_rectangle((16,16,16+ww,86),12,fill="white");d.text((16+ww/2,54),n,font=fo,fill=RED,anchor="mm");s.lab[n]=np.array(i2)
        s.amb=np.array(emoji("🚑",110).transpose(Image.FLIP_LEFT_RIGHT) if 0 else emoji("🚑",110))
    def cam(s,lo,la,z):
        x,y=s.pj(lo,la);M=np.float32([[z,0,s.W/2-x*z],[0,z,440-y*z]]);fr=cv2.warpAffine(s.mp,M,(s.W,s.H),flags=cv2.INTER_AREA if z<.7 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(250,249,248));return fr,lambda a,b:(s.W/2+(s.pj(a,b)[0]-x)*z,440+(s.pj(a,b)[1]-y)*z)
    def MAP(s,t,a,b):
        p=ease((t-a)/1.6);fr,_=s.cam(73.2+.5*p,24.9+1.4*p,.27+.13*p+.01*(t-a));return fr
    def route(s,t,c,z,legs):
        fr,P=s.cam(*c,z);N=list(s.CT.items())
        for i,(q0,q1) in enumerate(legs):
            if t<q0: continue
            A,Bb=P(*N[i][1]),P(*N[i+1][1]);p=min(1,(t-q0)/max(.01,q1-q0));p=p*p*(3-2*p);n=40
            pt=lambda e:(A[0]+(Bb[0]-A[0])*e,A[1]+(Bb[1]-A[1])*e-90*math.sin(math.pi*e));L=np.array([pt(e*p/n) for e in range(n+1)],np.float32);cv2.polylines(fr,[(L*16).astype(np.int32)],False,(28,14,178),11,cv2.LINE_AA,4)
            if i==max(k for k,(x,_) in enumerate(legs) if t>=x): amb=pt(p)
        seen=1+sum(t>=y-.15 for _,y in legs)
        for i,(n,l) in enumerate(N):
            if i>=seen: continue
            x,y=P(*l);cv2.circle(fr,(int(x),int(y)),20,(255,255,255),-1,cv2.LINE_AA);cv2.circle(fr,(int(x),int(y)),15,(28,14,178),-1,cv2.LINE_AA);L=s.lab[n];s.T.blit(fr,L,x-L.shape[1]/2+(150 if i==0 else -40 if i==2 else 0),y+20)
        if t>=legs[0][0]: s.T.blit(fr,s.amb,amb[0]-55,amb[1]-100)
        return fr
    def photo(s,n,t,a,credit=None,box=None):
        if n not in s.ph_:
            im=cv2.imread(f"raw/{n}.jpg")
            if box: im=im[box[1]:box[3],box[0]:box[2]]
            h,w=im.shape[:2];k=min(1500/w,960/h);q=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_LANCZOS4);q=cv2.addWeighted(q,1.4,cv2.GaussianBlur(q,(0,0),2.5),-.4,0)
            e=cv2.resize(im,(240,135),interpolation=cv2.INTER_AREA);bg=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(e,(0,0),6),(s.W,s.H),interpolation=cv2.INTER_CUBIC),alpha=.62)
            c=None
            if credit: f=F(26,0);i=Image.new("RGBA",(int(tl(credit,f))+24,40),(0,0,0,150));ImageDraw.Draw(i).text((12,21),credit,font=f,fill="white",anchor="lm");c=np.array(i)
            s.ph_[n]=(q,bg,c)
        q,bg,c=s.ph_[n];fr=bg.copy();h,w=q.shape[:2];u=t-a;z=1+.022*u;M=np.float32([[z,0,w/2*(1-z)],[0,z,h/2*(1-z)]]);q=cv2.warpAffine(q,M,(w,h),flags=cv2.INTER_LINEAR);x,y=(s.W-w)//2,(s.ph-h)//2;cv2.rectangle(fr,(x-9,y-9),(x+w+8,y+h+8),(255,255,255),-1);fr[y:y+h,x:x+w]=q
        if c is not None: s.T.blit(fr,c,x+14,y+14)
        return fr
    def XR(s,t,a,b,z0=1.05,z1=1.7,q=1,mute=0):
        z=z0+(z1-z0)*ease((t-a)/max(.8,(b-a)*.7));h,w=s.xr.shape[:2];ch=h/z;cw=min(ch*s.W/s.H,w/z);ch=cw*s.H/s.W;p=(z-1)/(z1-1) if z1>1 else 0;x=np.clip(w*.5+(863-w*.5)*p-cw/2,0,w-cw);y=0 if z>1.0 else 0;k=s.W/cw
        fr=cv2.warpAffine(s.xr,np.float32([[k,0,-x*k],[0,k,-y*k]]),(s.W,s.H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);X,Y=(863-x)*k,(60-y)*k
        if q: s.disc(fr,X,Y+4,t)
        else: cv2.circle(fr,(int(X),int(Y)),int(46*k*(1+.06*math.sin(t*8))),(28,14,215),10,cv2.LINE_AA)
        s.tag(fr,"એક્સ-રે");return fr
    def BALL(s,t,a,b,z0=1.0):
        z=z0+.12*(t-a);h,w=s.bl.shape[:2];ch=h/z;cw=ch*s.W/s.H;cw=min(cw,w/z);ch=cw*s.H/s.W;x=np.clip(660-cw/2,0,w-cw);y=np.clip(430-ch/2,0,h-ch);k=s.W/cw;return cv2.warpAffine(s.bl,np.float32([[k,0,-x*k],[0,k,-y*k]]),(s.W,s.H),flags=cv2.INTER_CUBIC)
    def items(s,title,L,gaps=None):
        """white full-frame panels revealed one at a time"""
        out=[]
        for k in range(len(L)+1):
            im=Image.new("RGB",(s.W,s.H),(248,249,250)).convert("RGBA");d=ImageDraw.Draw(im);d.text((800,110),title,font=F(88),fill=DK,anchor="mm");n=len(L);cw=(s.W-160-40*(n-1))/n
            for i,(pic,a,b) in enumerate(L):
                x=80+i*(cw+40);c,dd,p=base(int(cw),620)
                if i<k:
                    P=pic if pic.width<=300 else pic;c.alpha_composite(P,(int(p+cw/2-P.width/2),p+int(190-P.height/2)+20));dd.text((p+cw/2,p+440),a,font=F(92),fill=RED,anchor="mm");dd.text((p+cw/2,p+550),b,font=F(52,0),fill=GR,anchor="mm")
                else: dd.text((p+cw/2,p+300),"?",font=F(220),fill=(214,215,220),anchor="mm")
                im.alpha_composite(c,(int(x-p),260))
            out.append(np.array(im.convert("RGB"))[...,::-1].copy())
        return out
def pil(a):  # premultiplied BGRA -> RGBA image
    al=a[...,3:].astype(np.float32);q=np.where(al>0,a[...,:3].astype(np.float32)*255/np.maximum(al,1),0);return Image.fromarray(np.dstack([np.clip(q,0,255)[...,::-1],a[...,3]]).astype(np.uint8),"RGBA")
