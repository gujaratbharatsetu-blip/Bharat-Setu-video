# રોડનો એક્સ-રે: block diagram, core cutting, report, song panels, 8 day counter, question to leaders
from gfx import *
import cairocffi as C,math
rng=np.random.default_rng(4);W,H=1920,1080
exec(open('/home/claude/repo/tools/limkheda_ration/sc.py').read().split("def _shop")[0].split("from gfx import *")[1])
exec("def sack"+open('/home/claude/repo/tools/limkheda_ration/sc.py').read().split("def sack")[1].split("def _shut")[0])
_s=open('/home/claude/repo/tools/limkheda_ration/sc.py').read();exec(_s[_s.index("def lab("):_s.index("SHOP,SHUT")]);exec(_s[_s.index("def rgba("):_s.index("CM=rgba")])
def nz(w,h,s,o=5):
    r=np.zeros((h,w),np.float32);a=1
    for _ in range(o): r+=a*cv2.resize(rng.random((max(2,h//s+2),max(2,w//s+2))).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC);a*=.6;s=max(2,s//2)
    return (r-r.min())/(r.max()-r.min())
def tex(b,amp,s,fine):
    n=nz(W,H,s);f=rng.normal(0,fine,(H,W));q=np.zeros((H,W,4),np.uint8)
    for i in range(3): q[...,i]=np.clip(b[2-i]*(1-amp/2+amp*n)+f,0,255)
    q[...,3]=255;return q
CON=tex((186,188,186),.28,90,7);SOIL=tex((139,96,60),.55,70,8);SO2=tex((96,64,40),.5,70,6);CO2=tex((132,134,134),.25,90,6)
for _ in range(170):
    x,y,r=int(rng.integers(0,W)),int(rng.integers(0,H)),int(rng.integers(5,20));c=int(rng.integers(120,190));cv2.ellipse(SOIL,(x,y),(r,int(r*.7)),int(rng.integers(0,180)),0,360,(int(c*.72),int(c*.85),c,255),-1,cv2.LINE_AA)
sf=lambda a:C.ImageSurface.create_for_data(bytearray(a.tobytes()),C.FORMAT_ARGB32,a.shape[1],a.shape[0])
PT=[C.SurfacePattern(sf(a)) for a in(CON,SOIL,SO2,CO2)]
SKY=np.zeros((H,W,3),np.uint8);_y=np.linspace(0,1,H)[:,None];SKY[:]=(np.array((250,236,214))*(1-_y)+np.array((246,247,248))*_y)[:,None]
X0,X1,Y0,DX,DY,TH,YB=300,1500,400,190,-150,78,740
def crk():
    L=[]
    for u0,v0,a in((.3,.1,1.1),(.52,.9,-1.7),(.74,.2,1.4),(.45,.45,.2),(.62,.5,-.4)):
        u,v,d=u0,v0,0
        for k in range(15):
            b=a+rng.uniform(-.8,.8);U=u+.035*math.cos(b);V=min(.98,max(.02,v+.085*math.sin(b)));L.append((u,v,U,V,d/15));d+=1;u,v=U,V
            if rng.random()<.35: c=b+rng.choice([-1,1]);L.append((u,v,u+.03*math.cos(c),min(.98,max(.02,v+.07*math.sin(c))),d/15))
    return L
CR=crk()
A_=np.zeros((230,120,4),np.uint8);cv2.arrowedLine(A_,(60,16),(60,205),(178,14,28,255),26,cv2.LINE_AA,tipLength=.42)
UP=A_[::-1].copy()
class XR:
    def __init__(s,T):
        s.T=T;f=lambda t,z,c=RED:lab(t,z,c);s.q=f("ખોદાણ?",110);s.zo=f("ઝોલ!",110);s.hi=f("ઊંચો",70,DK);s.tr=f("તિરાડો!",100);s.sk=sack(250,290,"સિમેન્ટ");s.sq=f("?",190);s.an=pill("આંગણવાડી");s.hs=np.array(emoji("🏫",190));s.pk=np.array(emoji("⛏️",130));s.mg=np.array(emoji("🔍",240));s.dr=np.array(emoji("💧",70))
    def p(s,im,cx,cy,k=1.,op=1.,fr=None):
        fr=s.f if fr is None else fr
        if k<=.03:return
        if abs(k-1)>.004: im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_LINEAR)
        s.T.blit(fr,im,cx-im.shape[1]/2,cy-im.shape[0]/2,op)
    def block(s,sag=0,crack=0,cam=0,hole=0):
        su=C.ImageSurface(C.FORMAT_ARGB32,W,H);c=C.Context(su)
        z=1+.05*cam;c.translate(W/2,560);c.scale(z,z);c.translate(-W/2,-560)
        us=np.linspace(0,1,41);fy=lambda u:Y0+sag*(-42+100*(1-(2*u-1)**2));fx=lambda u:X0+(X1-X0)*u
        P=lambda u,v:(fx(u)+DX*v,fy(u)+DY*v)
        def poly(pts,pat,sh):
            c.new_path();[c.line_to(*q) for q in pts];c.close_path();c.set_source(pat);c.fill_preserve();c.set_source_rgba(*sh);c.fill()
        g=C.RadialGradient(W/2+60,YB+20,50,W/2+60,YB+20,820);g.add_color_stop_rgba(0,0,0,0,.35);g.add_color_stop_rgba(1,0,0,0,0);c.save();c.translate(0,YB+20);c.scale(1,.12);c.translate(0,-YB-20);c.set_source(g);c.arc(W/2+60,YB+20,820,0,7);c.fill();c.restore()
        poly([(X1,fy(1)+TH),(X1+DX,fy(1)+TH+DY),(X1+DX,YB+DY),(X1,YB)],PT[2],(0,0,0,.12))
        poly([(X1,fy(1)),(X1+DX,fy(1)+DY),(X1+DX,fy(1)+DY+TH),(X1,fy(1)+TH)],PT[3],(0,0,0,.18))
        poly([(fx(u),fy(u)+TH) for u in us]+[(X1,YB),(X0,YB)],PT[1],(0,0,0,.02))
        poly([(fx(u),fy(u)) for u in us]+[(fx(u),fy(u)+TH) for u in us[::-1]],PT[3],(0,0,0,.05))
        poly([P(u,0) for u in us]+[P(u,1) for u in us[::-1]],PT[0],(1,1,1,.12))
        if sag>.02: # shade the dip
            g=C.LinearGradient(X0,0,X1+DX,0);g.add_color_stop_rgba(0,1,1,1,.12*sag);g.add_color_stop_rgba(.5,.1,.12,.16,.34*sag);g.add_color_stop_rgba(1,1,1,1,.12*sag);c.new_path();[c.line_to(*P(u,0)) for u in us];[c.line_to(*P(u,1)) for u in us[::-1]];c.close_path();c.set_source(g);c.fill()
        c.set_source_rgba(1,1,1,.55);c.set_line_width(3);c.new_path();[c.line_to(*P(u,0)) for u in us];c.stroke()
        if crack>0:
            c.set_line_cap(C.LINE_CAP_ROUND)
            for u,v,U,V_,d in CR:
                if d<crack: c.set_line_width(max(1.5,8*(1-d*.8)));c.set_source_rgb(.10,.09,.09);c.move_to(*P(u,v));c.line_to(*P(U,V_));c.stroke()
        if hole>0: x,y=P(.5,.5);c.save();c.translate(x,y);c.scale(74,28);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(.09,.07,.06);c.fill()
        a=np.frombuffer(su.get_data(),np.uint8).reshape(H,W,4).copy();fr=cv2.multiply(SKY,cv2.merge([255-a[...,3]]*3),scale=1/255.);s.f=cv2.add(fr,a[...,:3]);return s.f
    def xray(s,u,t):
        """t: start times (dig, cement, sag, crack) inside the scene"""
        d,ce,sa,cr=[u-x for x in t];sag=ease(sa/.7) if sa>0 else 0;s.block(sag,min(1,cr/1.2) if cr>0 else 0,u/16)
        s.p(s.hs,1480,205);s.p(s.an,1480,315)
        if 0<d and ce<0:
            k=.5+.5*math.sin(d*7);ov=s.f.copy()
            for x in range(420,1400,62): cv2.line(ov,(x,520),(x+36,520),(28,14,178),9,cv2.LINE_AA);cv2.line(ov,(x,690),(x+36,690),(28,14,178),9,cv2.LINE_AA)
            for y in range(520,680,50): cv2.line(ov,(415,y),(415,y+28),(28,14,178),9,cv2.LINE_AA);cv2.line(ov,(1405,y),(1405,y+28),(28,14,178),9,cv2.LINE_AA)
            cv2.addWeighted(ov,.35+.65*k,s.f,.65-.65*k,0,s.f);s.p(s.q,900,604,ease(d/.25)*(1+.05*k));s.p(s.pk,1230,604+14*math.sin(d*9),ease(d/.3))
        if ce>0 and sa<0:
            i=ease(ce/.35);s.p(s.sk,840,330-300*(1-i)+0,1);s.p(s.sq,1070,300,ease((ce-.45)/.25))
        if sa>0 and cr<0:
            i=ease(sa/.4);b=10*math.sin(sa*8);s.p(A_,900,250+b,i);s.p(s.zo,900,120,i);s.p(UP,420,240-b,.62*i);s.p(s.hi,420,150,i);s.p(UP,1330,215-b,.62*i);s.p(s.hi,1330,130,i)
        if cr>0:
            for j in range(3): ph=(cr*.8+j*.33)%1;s.p(s.dr,560+j*230,120+ph*170,1,math.sin(ph*math.pi))
            s.p(s.tr,1000,150,ease((cr-.9)/.3))
        return s.f
    def core(s,u,tl_):
        """tube goes down, comes up with the core; tl_: time the core is out"""
        out=ease((u-tl_)/.8) if u>tl_ else 0;dn=min(1,max(0,(u-.3)/1.1));s.block(0,.55,u/10,1 if dn>.9 else 0);cx=995;cy=328
        def cyl(h,y,r,col,ed): # upright tube, bottom at y
            ov=s.f;x=np.arange(-r,r+1);sh=np.clip(1.12-.62*(np.abs(x+r*.35)/r)**1.6,.35,1.15)
            for i,q in zip(x,sh):
                e=int(math.sqrt(max(0,1-(i/r)**2))*r*.36);cv2.line(ov,(int(cx+i),int(y-h+e*0)),(int(cx+i),int(y+e)),tuple(float(min(255,v*q)) for v in col),1)
            cv2.ellipse(ov,(int(cx),int(y-h)),(r,int(r*.36)),0,0,360,ed,-1,cv2.LINE_AA)
        if out<=0: y=cy-190+190*dn+4*math.sin(u*60)*(0<dn<1);cyl(300,y,66,(176,186,196),(120,128,138));cyl(26,y,72,(40,40,190),(60,60,205))
        else:
            y=cy-30*out;cyl(230*out,y,62,(178,184,184),(206,210,210));s.p(s.mg,1210,250,ease((u-tl_-.5)/.3));s.p(s.sq,760,240,ease((u-tl_-.9)/.3))
        return s.f
def paper(w,h):
    im=shadowed(w,h,30,8);d=ImageDraw.Draw(im);d.rectangle((30,30,30+w,30+h),fill=(255,254,248));return im,d
def report():
    im,d=paper(620,700);d.rectangle((30,30,650,150),fill=(16,66,140));d.text((340,94),"કોર કટિંગ રિપોર્ટ",font=F(62),fill="white",anchor="mm")
    for i,t in enumerate(("સિમેન્ટ","રેતી","કાંકરી","જાડાઈ")): y=225+i*105;d.text((75,y),t,font=F(46,0),fill=DK,anchor="lm");d.line((270,y+18,600,y+18),fill=(190,192,200),width=4);d.text((435,y-8),"?",font=F(64),fill=(205,206,212),anchor="mm")
    return np.array(im)
def stamp(t,z=92):
    f=F(z);w=int(tl(t,f))+70;h=int(z*1.9);im=Image.new("RGBA",(w+20,h+20));d=ImageDraw.Draw(im);d.rounded_rectangle((10,10,w+10,h+10),18,fill=(255,255,255,225),outline=RED,width=11);d.text((w/2+10,h/2+15),t,font=f,fill=RED,anchor="mm");return np.array(im.rotate(9,Image.BICUBIC,expand=True))
def panel(e,l1,l2,hot,w=760,h=560):
    im=shadowed(w,h,30,26);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),26,fill=RED if hot else "white");c="white" if hot else DK
    x=30+w/2-(len(e)-1)*120
    for q in e: g=emoji(q,230);im.alpha_composite(g,(int(x-g.width/2),70));x+=240
    d.text((30+w/2,400),l1,font=F(82),fill=c,anchor="mm");d.text((30+w/2,510),l2,font=F(92),fill="white" if hot else RED,anchor="mm");return np.array(im)
class More:
    def __init__(s,T):
        s.T=T;s.p=XR.p.__get__(s);s.rep=report();s.st=stamp("નથી અપાયો");s.p1=panel("📄💪","કાગળ પર","રોડ મજબૂત રે!",0);s.p2=panel("🏘️🔍","ગામમાં માગે","સબૂત રે!",1);s.n=[np.array(emoji(c,110)) for c in "🎵🎶"]
        s.cal=[cal("આગામી",str(i),"દિવસ",620,560) for i in range(1,9)];R0="/home/claude/repo/assets/people/";s.cm=rgba(R0+"bhupendra_patel_cm_cutout.png",690);s.ml=rgba(R0+"jayesh_radadiya_cutout.png",690)
        s.nc=pill("ભૂપેન્દ્ર પટેલ, મુખ્યમંત્રી",46);s.nm=pill("જયેશ રાદડિયા, ધારાસભ્ય, જેતપુર",46);s.q=lab("?",420,RED);s.bg=SKY
    def report(s,u,ts):
        s.f=s.bg.copy();i=ease(u/.4);s.p(s.rep,960,400+500*(1-i),1.0)
        if u>ts: k=min(1,(u-ts)/.16);s.p(s.st,960,430,1.9-.9*k,k)
        return s.f
    def song(s,u,t2):
        s.f=s.bg.copy();b=lambda q:.9*(1+.035*abs(math.sin(q*6.3)))
        for j in range(6): ph=(u*.45+j*.17)%1;s.p(s.n[j%2],150+j*325+30*math.sin(u*3+j),900-ph*860,1,math.sin(ph*math.pi)*.9)
        s.p(s.p1,500,480+12*math.sin(u*6.3),ease(u/.3)*b(u))
        if u>t2: s.p(s.p2,1380,480-12*math.sin(u*6.3),ease((u-t2)/.3)*b(u+.2))
        return s.f
    def days(s,u,t0):
        s.f=s.bg.copy();k=min(7,max(0,int((u-t0)/.13)));r=u-t0-k*.13;s.p(s.cal[k],960,390,ease(u/.3)*(1+.05*math.exp(-max(0,r)*9)));return s.f
    def ask(s,u,t2):
        s.f=s.bg.copy();i=ease(u/.45);s.p(s.cm,430-500*(1-i),470,1);s.p(s.nc,430,770,ease((u-.3)/.3))
        if u>t2: j=ease((u-t2)/.45);s.p(s.ml,1330+600*(1-j),470,1);s.p(s.nm,1330,770,ease((u-t2-.3)/.3))
        return s.f
