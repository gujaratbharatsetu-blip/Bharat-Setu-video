import math,cairocffi as C
from gfx import *
CL={"a":"raw/a.mp4","b":"raw/b.mp4"}
TA=[(.6,.42),(.63,.35),(.58,.45),(.6,.45),(.68,.5),(.56,.45),(.49,.42),(.515,.38),(.57,.37),(.54,.37),(.55,.37),(.54,.39),(.55,.41),(.54,.38),(.475,.35),(.44,.32),(.43,.29),(.44,.30),(.41,.27),(.32,.27),(.35,.25),(.36,.24),(.36,.25),(.335,.25),(.255,.25),(.23,.25),(.22,.25),(.267,.25),(.31,.27),(.36,.29),(.41,.3),(.485,.3),(.55,.33),(.61,.35),(.63,.36),(.64,.37),(.66,.38)]+[(.6,.4)]*12+[(.53,.32),(.52,.33),(.53,.33),(.56,.34),(.71,.47),(.72,.5),(.72,.5)]
TB=[(.30,.41),(.41,.38),(.45,.36),(.43,.42),(.425,.5),(.43,.5),(.5,.5),(.53,.5),(.51,.5),(.49,.5),(.485,.52),(.52,.55),(.57,.62),(.57,.7),(.57,.7)]
def pos(cl,tc):
    L=TA if cl=="a" else TB;i=min(int(max(0,tc)),len(L)-2);k=min(1,max(0,tc-i));return tuple(L[i][j]*(1-k)+L[i+1][j]*k for j in(0,1))
def sharp(q,a=.45): return cv2.addWeighted(q,1+a,cv2.GaussianBlur(q,(0,0),3),-a,0)
def crop(im,W,H,z,cx,cy):
    """cover crop; returns the frame and a function from source fractions to frame pixels"""
    h,w=im.shape[:2];s=max(W/w,H/h)*z;cw,ch=W/s,H/s;x=np.clip(cx*w-cw/2,0,w-cw);y=np.clip(cy*h-ch/2,0,h-ch)
    return cv2.warpAffine(im,np.float32([[s,0,-x*s],[0,s,-y*s]]),(W,H),flags=cv2.INTER_CUBIC if s>1 else cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE),lambda a,b:((a*w-x)*s,(b*h-y)*s),s*h
def ring(fr,x,y,rx,ry,u,op=1.):
    """red marker circle that draws itself, then breathes"""
    p=ease(u/.45);k=1+.03*math.sin(u*7);a=(int(rx*k),int(ry*k));c=(int(x),int(y))
    cv2.ellipse(fr,c,a,-8,-90,-90+360*p,(255,255,255),17,cv2.LINE_AA);cv2.ellipse(fr,c,a,-8,-90,-90+360*p,(28,14,205),10,cv2.LINE_AA)
def tag(t,dot=0):
    f=F(34,0);w=int(tl(t,f))+44+(34 if dot else 0);im=Image.new("RGBA",(w,56));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,55),10,fill=(30,30,36,215))
    if dot: d.ellipse((18,17,40,39),fill=(235,30,40))
    d.text((w/2+(16 if dot else 0),30),t,font=f,fill="white",anchor="mm");return np.array(im)
G_=tag("ગ્રાફિક્સ");CC=tag("સીસીટીવી ફૂટેજ",1)
# temple photo in two depth layers
_t=cv2.imread("raw/temple.jpg");_h=cv2.cvtColor(_t,cv2.COLOR_BGR2HSV);H_,W_=_t.shape[:2]
_s=((_h[...,0]>95)&(_h[...,0]<122)&(_h[...,1]>25)&(_h[...,2]>105)).astype(np.uint8);_s[980:]=0;_s=cv2.morphologyEx(_s,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
_n,_l,_st,_=cv2.connectedComponentsWithStats(_s);_k=1+np.argmax(_st[1:,4]);_sky=(_l==_k).astype(np.uint8)
FG=cv2.GaussianBlur(cv2.erode((1-_sky)*255,np.ones((3,3),np.uint8)),(0,0),1.1)
_w=cv2.GaussianBlur(_sky.astype(np.float32),(0,0),60)[...,None]+1e-3;SKY=np.clip(cv2.GaussianBlur(_t.astype(np.float32)*_sky[...,None],(0,0),60)/_w,0,255).astype(np.uint8)
SKY=np.where(cv2.dilate(1-_sky,np.ones((9,9)))[...,None]>0,SKY,_t).astype(np.uint8)
def temple(W,H,u,cx,cy,z0,z1,dur,dy=0.):
    p=u/dur;z=z0+(z1-z0)*p;cy=cy+dy*p;s,_,_=crop(SKY,W,H,1+(z-1)*.35+.02,cx,cy);f,_,_=crop(_t,W,H,z,cx,cy);m,_,_=crop(FG,W,H,z,cx,cy);m=m.astype(np.float32)[...,None]/255
    return (s*(1-m)+f*m).astype(np.uint8)
def cz(w,h,fn,k=1.):
    s=C.ImageSurface(C.FORMAT_ARGB32,w,h);c=C.Context(s);c.scale(k,k);fn(c);s.flush();a=np.frombuffer(bytes(s.get_data()),np.uint8).reshape(h,w,4);al=a[...,3:].astype(np.float32);q=np.where(al>0,a[...,:3].astype(np.float32)*255/np.maximum(al,1),0)
    return Image.fromarray(np.dstack([np.clip(q,0,255)[...,::-1],a[...,3]]).astype(np.uint8),"RGBA")
def gold(c,x0,y0,x1,y1):
    g=C.LinearGradient(x0,y0,x1,y1)
    for o,r in((0,(.55,.36,.05)),(.28,(1,.86,.42)),(.5,(.86,.62,.14)),(.75,(1,.90,.52)),(1,(.5,.32,.04))): g.add_color_stop_rgb(o,*r)
    c.set_source(g)
def chhatra(s):
    def f(c):
        gold(c,192,0,208,0);c.rectangle(193,150,14,235);c.fill();c.arc(200,388,13,0,7);c.fill()
        gold(c,30,0,370,0);c.move_to(30,190);c.curve_to(45,60,150,48,200,44);c.curve_to(250,48,355,60,370,190);c.curve_to(300,168,100,168,30,190);c.fill_preserve();c.set_source_rgb(.45,.28,.03);c.set_line_width(4);c.stroke()
        c.set_line_width(3)
        for x in(90,145,200,255,310): c.move_to(200,46);c.curve_to(200+(x-200)*.7,70,x,120,x,176);c.stroke()
        c.set_source_rgb(.72,.07,.12);c.move_to(30,190);c.curve_to(100,168,300,168,370,190);c.line_to(366,212);c.curve_to(300,190,100,190,34,212);c.close_path();c.fill()
        for i in range(13):
            x=36+i*27.3;y=206-14*math.sin(math.pi*i/12);gold(c,x-7,0,x+7,0);c.move_to(x-6,y);c.line_to(x+6,y);c.line_to(x,y+26);c.close_path();c.fill();c.arc(x,y+29,5.5,0,7);c.fill()
        gold(c,185,0,215,0);c.arc(200,34,13,0,7);c.fill();c.move_to(192,24);c.line_to(200,2);c.line_to(208,24);c.close_path();c.fill()
    return cz(s,s,f,s/400)
def sword(s):
    def f(c):
        c.translate(200,200);c.rotate(-.72);c.translate(-200,-200)
        g=C.LinearGradient(0,170,0,215);g.add_color_stop_rgb(0,.97,.98,1);g.add_color_stop_rgb(.5,.62,.66,.72);g.add_color_stop_rgb(1,.90,.92,.95);c.set_source(g)
        c.move_to(100,186);c.curve_to(200,190,300,170,394,96);c.curve_to(330,190,220,226,100,212);c.close_path();c.fill_preserve();c.set_source_rgb(.32,.35,.4);c.set_line_width(4);c.stroke();c.set_line_width(2.5);c.move_to(108,196);c.curve_to(200,202,290,184,365,128);c.stroke()
        gold(c,0,150,0,250);c.set_line_cap(1);c.set_line_width(15);c.move_to(97,160);c.line_to(97,238);c.stroke();c.set_line_width(7);c.move_to(97,236);c.curve_to(60,250,30,236,26,208);c.stroke()
        c.set_source_rgb(.55,.05,.1);c.set_line_width(20);c.move_to(36,199);c.line_to(88,199);c.stroke();gold(c,0,180,0,220);c.arc(24,199,17,0,7);c.fill()
    return cz(s,s,f,s/400)
def panels(W,H,title,L):
    out=[]
    for k in range(len(L)+1):
        im=Image.new("RGB",(W,H),(248,249,250)).convert("RGBA");d=ImageDraw.Draw(im);d.text((800,112),title,font=F(88),fill=DK,anchor="mm");n=len(L);cw=(W-160-40*(n-1))/n
        for i,(pic,a,b) in enumerate(L):
            c,dd,p=base(int(cw),640)
            if i<k: c.alpha_composite(pic,(int(p+cw/2-pic.width/2),p+int(225-pic.height/2)));dd.text((p+cw/2,p+488),a,font=F(104),fill=RED,anchor="mm");dd.text((p+cw/2,p+590),b,font=F(52,0),fill=GR,anchor="mm")
            else: dd.text((p+cw/2,p+310),"?",font=F(240),fill=(214,215,220),anchor="mm")
            im.alpha_composite(c,(int(80+i*(cw+40)-p),262))
        out.append(np.array(im.convert("RGB"))[...,::-1].copy())
    return out
def rep(z=1.):
    a,n,t=("અહેવાલ","રસીદ સુમરા","રિપોર્ટર");f,g,k=F(48*z,0),F(62*z),F(42*z,0);A=int(tl(a,f)+56*z);w=A+int(tl(n,g)+76*z);h=int(156*z);p=30
    im=shadowed(w,h,p,16);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),16,fill="white");d.rounded_rectangle((p,p,p+A,p+h),16,fill=RED);d.rectangle((p+A-18,p,p+A,p+h),fill=RED);d.text((p+A/2,p+h/2+3),a,font=f,fill="white",anchor="mm");m=p+A+(w-A)/2;d.text((m,p+h*.28),t,font=k,fill=RED,anchor="mm");d.text((m,p+h*.68),n,font=g,fill=DK,anchor="mm");return im
def play(S,draw,raw,sink,part):
    prev=None;i=0
    for s in S:
        cl,ss,sp,t0,t1=s[:5];n=int(round(t1*FPS))-i;it=frames(CL[cl],ss,n,sp) if cl in CL else (None for _ in range(n))
        for j,f in enumerate(it):
            t=i/FPS;fr=raw(cl,f,ss+j/FPS*sp,t,s,part)
            if prev is not None and j<4: fr=cv2.addWeighted(fr,(j+1)/5,prev,1-(j+1)/5,0)
            keep=fr.copy() if j>=n-1 else None;draw(fr,part,t);sink(fr);i+=1
            if keep is not None: last=keep
        prev=last

def notes(s):
    f=F(s*.36);im=Image.new("RGBA",(int(s*1.5),s))
    for a,(x,y),c in((14,(.02,.05),(176,150,196)),(3,(.10,.12),(150,178,150)),(-8,(.18,.18),(196,168,120))):
        w,h=int(s*1.1),int(s*.52);n=Image.new("RGBA",(w,h));d=ImageDraw.Draw(n);d.rounded_rectangle((0,0,w-1,h-1),14,fill=c,outline=tuple(int(v*.55) for v in c),width=5);d.rounded_rectangle((16,16,w-17,h-17),8,outline=tuple(int(v*.7) for v in c),width=3);d.ellipse((w/2-h*.36,h*.14,w/2+h*.36,h*.86),fill=tuple(min(255,int(v*1.22)) for v in c));d.text((w/2,h/2+2),"₹",font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",int(h*.55)),fill=tuple(int(v*.35) for v in c),anchor="mm")
        n=n.rotate(a,Image.BICUBIC,expand=True);im.alpha_composite(n,(int(x*s),int(y*s)))
    return im.crop(im.getbbox())
