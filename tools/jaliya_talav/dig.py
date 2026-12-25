import cairocffi as C,numpy as np,cv2,math
RED=(178/255,14/255,28/255)
def new(w,h,data=None):
    s=C.ImageSurface(C.FORMAT_ARGB32,w,h);return s,C.Context(s)
def arr(s): return np.frombuffer(s.get_data(),np.uint8).reshape(s.get_height(),s.get_stride()//4,4)[:,:s.get_width()].copy()
def poly(c,p,col):
    c.set_source_rgb(*col);c.move_to(*p[0]);[c.line_to(*q) for q in p[1:]];c.close_path();c.fill()
def circ(c,x,y,r,col): c.set_source_rgb(*col);c.arc(x,y,r,0,7);c.fill()
def seg(c,a,b,w,col): c.set_source_rgb(*col);c.set_line_width(w);c.set_line_cap(1);c.move_to(*a);c.line_to(*b);c.stroke()
YL=(.96,.70,.10);YD=(.80,.55,.05);BK=(.10,.10,.12)
def wheel(c,x,y,r,a=0,hub=YL):
    circ(c,x,y,r,BK);circ(c,x,y,r*.55,hub);circ(c,x,y,r*.2,BK)
    for i in range(5): t=a+i*2*math.pi/5;circ(c,x+r*.38*math.cos(t),y+r*.38*math.sin(t),r*.07,BK)
def person(c,x,y,h,step=0,col=(.07,.07,.10)):
    r=h*.085;circ(c,x,y-h+r,r,col);seg(c,(x,y-h*.74),(x,y-h*.45),h*.17,col);s=math.sin(step)*h*.12
    seg(c,(x,y-h*.42),(x+s,y),h*.075,col);seg(c,(x,y-h*.42),(x-s,y),h*.075,col);seg(c,(x,y-h*.74),(x-s*.7-h*.03,y-h*.42),h*.055,col);seg(c,(x,y-h*.74),(x+h*.18,y-h*.55),h*.055,col)
class Dig:
    G,BD=470,690
    def __init__(s):
        W,H=1920,1080;s.W,s.H=W,H;f,c=new(W,H);g=C.LinearGradient(0,0,0,500)
        for o,k in((0,(.06,.09,.20)),(.7,(.17,.22,.38)),(1,(.36,.33,.42))): g.add_color_stop_rgb(o,*k)
        c.set_source(g);c.paint();r=np.random.default_rng(3)
        for _ in range(90): circ(c,r.uniform(0,W),r.uniform(0,300),r.uniform(.8,2.2),(.85,.88,1))
        for q in range(6,0,-1): c.set_source_rgba(1,.96,.8,.05);c.arc(300,190,52+q*18,0,7);c.fill()
        circ(c,300,190,52,(1,.96,.82))
        p=[(0,430)]+[(x,425-22*math.sin(x/170)-14*math.sin(x/61)) for x in range(0,W+1,20)]+[(W,520),(0,520)];poly(c,p,(.12,.16,.22))
        for x,h,w in((1290,70,90),(1400,95,80),(1500,60,110),(1640,85,90),(60,62,100)):
            c.set_source_rgb(.10,.11,.17);c.rectangle(x,G_-h,w,h);c.fill();poly(c,[(x-10,G_-h),(x+w/2,G_-h-28),(x+w+10,G_-h)],(.13,.10,.14));c.set_source_rgb(1,.80,.35);c.rectangle(x+w*.3,G_-h*.6,w*.2,h*.25);c.fill()
        for x,k in((190,1.),(1210,.8),(1790,1.15)):
            seg(c,(x,G_),(x,G_-90*k),12*k,(.09,.09,.10))
            for dx,dy,q in((0,-120,52),(-38,-95,38),(40,-92,40)): circ(c,x+dx*k,G_+dy*k,q*k,(.07,.13,.11))
        g=C.LinearGradient(0,G_,0,s.BD);g.add_color_stop_rgb(0,.33,.22,.14);g.add_color_stop_rgb(1,.19,.12,.08);c.set_source(g);c.rectangle(400,G_,1360,260);c.fill()
        g=C.LinearGradient(0,G_,0,H);g.add_color_stop_rgb(0,.50,.34,.20);g.add_color_stop_rgb(1,.24,.15,.09);B=s.BD
        c.move_to(0,G_);c.line_to(430,G_);c.curve_to(520,G_+10,540,B,650,B);c.line_to(1500,B);c.curve_to(1610,B,1640,G_+10,1730,G_);c.line_to(W,G_);c.line_to(W,H);c.line_to(0,H);c.close_path();c.set_source(g);c.fill()
        for i in range(1,4): # exposed soil bands on the banks
            y=G_+i*52;c.set_source_rgba(.20,.11,.06,.5);c.set_line_width(5);d=i*24
            c.move_to(440+d*1.6,y);c.line_to(500+d*1.7,y+4);c.stroke();c.move_to(1700-d*1.5,y);c.line_to(1645-d*1.6,y+4);c.stroke()
        for _ in range(420):
            x,y=r.uniform(0,W),r.uniform(B+12,H);k=r.uniform(-.05,.05);c.set_source_rgba(.30+k,.19+k,.11+k,.8);c.save();c.translate(x,y);c.scale(1,.45);c.arc(0,0,r.uniform(3,16),0,7);c.restore();c.fill()
        for x,w in((760,120),(1120,90),(1420,100)):
            c.save();c.translate(x,B+34);c.scale(1,.18);c.arc(0,0,w,0,7);c.restore();c.set_source_rgb(.17,.10,.06);c.fill()
        s.bg=arr(f)[...,:3].copy()
    def frame(s,t,people=None,water=True):
        W,H,B=s.W,s.H,s.BD;f=C.ImageSurface(C.FORMAT_ARGB32,W,H);c=C.Context(f);a=np.frombuffer(f.get_data(),np.uint8).reshape(H,W,4);a[...,:3]=s.bg;a[...,3]=255;f.mark_dirty()
        c.save();c.translate(650,B+26);c.scale(1,.16);c.arc(0,0,105,0,7);c.restore();c.set_source_rgb(.30,.50,.66);c.fill()
        for i in range(2):
            k=((t*.6+i*.5)%1);c.save();c.translate(650,B+26);c.scale(1,.16);c.arc(0,0,20+75*k,0,7);c.restore();c.set_source_rgba(.8,.92,1,.7*(1-k));c.set_line_width(3);c.stroke()
        # tractor + trolley
        bob=1.5*math.sin(t*21);y=B+24
        c.save();c.translate(1215,bob);poly(c,[(-10,y-120),(235,y-120),(222,y-48),(2,y-48)],(.16,.36,.62));fill=min(1,.35+t*.05)
        poly(c,[(4,y-120),(50,y-120-46*fill),(120,y-120-74*fill),(185,y-120-44*fill),(224,y-120)],(.42,.26,.14));wheel(c,120,y-26,34,0,(.75,.75,.78));seg(c,(230,y-52),(270,y-52),9,BK)
        poly(c,[(270,y-104),(330,y-104),(338,y-92),(428,y-92),(432,y-44),(268,y-44)],(.75,.12,.12));c.set_source_rgb(.12,.12,.15);c.set_line_width(9);c.move_to(276,y-104);c.line_to(276,y-176);c.line_to(346,y-176);c.line_to(346,y-96);c.stroke();poly(c,[(262,y-182),(360,y-182),(360,y-172),(262,y-172)],(.75,.12,.12));seg(c,(400,y-92),(400,y-135),7,BK)
        wheel(c,302,y-46,52,0,(.85,.75,.25));wheel(c,410,y-26,30,0,(.85,.75,.25));c.restore()
        for i in range(4): k=((t*.9+i*.25)%1);c.set_source_rgba(.7,.7,.75,.35*(1-k));c.arc(1615+18*k,y-140-80*k,8+20*k,0,7);c.fill()
        # backhoe
        P=3.0;u=(t%P)/P;sm=lambda x:max(0,min(1,x))**2*(3-2*max(0,min(1,x)))
        if u<.35: q=sm(u/.35);tip=(1080+0*q,B+6+28*q)
        elif u<.6: q=sm((u-.35)/.25);tip=(1080+215*q,B+34-250*q)
        elif u<.75: tip=(1295,B-216)
        else: q=sm((u-.75)/.25);tip=(1295-215*q,B-216+222*q)
        load=1 if .3<u<.62 else 0
        c.save();c.translate(0,bob);y=B+28;ox=800
        poly(c,[(ox-70,y-112),(ox+150,y-112),(ox+160,y-50),(ox-80,y-50)],YL);poly(c,[(ox-70,y-66),(ox+155,y-66),(ox+160,y-50),(ox-80,y-50)],YD)
        poly(c,[(ox-10,y-112),(ox+4,y-212),(ox+100,y-212),(ox+112,y-112)],(.12,.13,.16));poly(c,[(ox+6,y-124),(ox+16,y-200),(ox+50,y-200),(ox+50,y-124)],(.55,.72,.84));poly(c,[(ox+58,y-124),(ox+58,y-200),(ox+90,y-200),(ox+98,y-124)],(.55,.72,.84));poly(c,[(ox-8,y-224),(ox+112,y-224),(ox+112,y-210),(ox-8,y-210)],YL)
        circ(c,ox+50,y-232,9,(1,.55,.1) if int(t*4)%2 else (.6,.25,.05))
        poly(c,[(ox-78,y-96),(ox-150,y-46),(ox-138,y-34),(ox-70,y-74)],YD);poly(c,[(ox-190,y-70),(ox-140,y-58),(ox-128,y-8),(ox-196,y-8)],(.30,.31,.35))
        wheel(c,ox-30,y-30,36);wheel(c,ox+100,y-42,50);c.restore()
        A=(ox+160,B-60);L1,L2=235,215;dx,dy=tip[0]-A[0],tip[1]-A[1];D=min(math.hypot(dx,dy),L1+L2-2);b=math.atan2(dy,dx);ca=(L1*L1+D*D-L2*L2)/(2*L1*D);e=b-math.acos(max(-1,min(1,ca)));J=(A[0]+L1*math.cos(e),A[1]+L1*math.sin(e))
        for w,k in((38,YD),(28,YL)): seg(c,A,J,w,k)
        for w,k in((30,YD),(20,YL)): seg(c,J,tip,w,k)
        circ(c,*A,15,BK);circ(c,*J,12,BK);circ(c,*tip,10,BK);x,z=tip
        if load: c.save();c.translate(x-2,z+16);c.scale(1,.6);c.arc(0,0,34,0,7);c.restore();c.set_source_rgb(.42,.26,.14);c.fill()
        poly(c,[(x-38,z+14),(x+34,z+14),(x+26,z+58),(x-6,z+66),(x-30,z+50)],(.28,.29,.33))
        if .6<u<.78:
            for i in range(16): k=(u-.6)/.18;h=(i*37%11)/11;circ(c,x-22+(i*29%45),z+60+70*((k*1.4+h)%1),4+(i%4)*1.5,(.46,.29,.16))
        # headlight
        g=C.LinearGradient(ox-90,0,ox-430,0);g.add_color_stop_rgba(0,1,.95,.7,.45);g.add_color_stop_rgba(1,1,.95,.7,0);c.set_source(g);c.move_to(ox-78,B-70);c.line_to(ox-420,B-60);c.line_to(ox-420,B+60);c.close_path();c.fill()
        if people is not None:
            k=min(1,people/2.2);k=k*(2-k);st=people*9*(1 if people<2.2 else 0)
            for x0,h in((330,190),(240,180)): person(c,x0-230+230*k,G_+4,h,st+h)
            hx=330-230+230*k+36;g=C.LinearGradient(hx,0,hx+330,0);g.add_color_stop_rgba(0,1,1,.85,.55);g.add_color_stop_rgba(1,1,1,.85,0);c.set_source(g);c.move_to(hx,G_-104);c.line_to(hx+330,G_-10);c.line_to(hx+300,G_+90);c.close_path();c.fill()
        f.flush();return a[...,:3].copy()
G_=Dig.G
def two(W,H,t):
    s,c=new(W,H);g=C.RadialGradient(W/2,H*.4,60,W/2,H*.4,max(W,H)*.65);g.add_color_stop_rgb(0,.62,.10,.12);g.add_color_stop_rgb(1,.12,.03,.05);c.set_source(g);c.paint();y=H*.70 if W>H else H*.60;z=1+.03*t
    for x,k in((W/2-190,1.),(W/2+190,.93)):
        c.save();c.translate(x,y);c.scale(k*z,k*z);c.set_source_rgb(.05,.03,.05);c.arc(0,-420,105,0,7);c.fill();c.move_to(-215,140);c.curve_to(-215,-240,-130,-290,0,-290);c.curve_to(130,-290,215,-240,215,140);c.close_path();c.fill()
        c.select_font_face("DejaVu Sans",0,1);c.set_font_size(150);e=c.text_extents("?");c.set_source_rgb(1,.85,.3);c.move_to(-e[2]/2-e[0],-370);c.show_text("?");c.new_path();c.restore()
    return arr(s)[...,:3].copy()
