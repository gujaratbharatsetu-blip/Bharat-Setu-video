import math,cairocffi as C
from gfx import *
from scenes import cz,over,pil
W,H=1920,1080;BG0=(250,248,246)
def rr(c,x,y,w,h,r):
    c.new_sub_path();c.arc(x+w-r,y+r,r,-math.pi/2,0);c.arc(x+w-r,y+h-r,r,0,math.pi/2);c.arc(x+r,y+h-r,r,math.pi/2,math.pi);c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.close_path()
def ry(c,x,y,w,h,r,col): rr(c,x,y,w,h,r);c.set_source_rgb(*col);c.fill()
def truck(broken=0,dent=0,full=1,W_=1120,k=1.0):
    """side view of a goods truck, original drawing"""
    def f(c):
        c.set_source_rgba(0,0,0,.13);c.save();c.translate(560,548);c.scale(1,.045);c.arc(0,0,540,0,7);c.restore();c.fill()
        ry(c,60,420,960,40,8,(.20,.21,.25))
        # cargo body
        ry(c,40,130,680,300,12,(.80,.45,.18));ry(c,54,146,652,268,8,(.90,.58,.26))
        for y in range(165,410,34): ry(c,54,y,652,12,2,(.72,.38,.14))
        for x in range(54,716,108): ry(c,x-8,130,18,300,3,(.62,.30,.10))
        ry(c,40,392,680,38,6,(.10,.42,.40))
        for x in range(70,700,60):
            c.set_source_rgb(1,.85,.3);c.move_to(x,411);c.line_to(x+14,399);c.line_to(x+28,411);c.line_to(x+14,423);c.close_path();c.fill()
        # cab
        c.move_to(740,430);c.line_to(740,120);c.curve_to(740,96,752,88,776,88);c.line_to(930,88);c.curve_to(960,88,972,100,984,130);c.line_to(1040,280);c.line_to(1056,300);c.line_to(1056,430);c.close_path();c.set_source_rgb(.09,.55,.56);c.fill()
        ry(c,740,330,316,22,2,(1,.82,.25));ry(c,740,60,220,36,10,(.70,.05,.11))
        c.move_to(866,120);c.line_to(936,120);c.line_to(990,262);c.line_to(866,262);c.close_path();c.set_source_rgb(.72,.86,.93);c.fill()
        ry(c,768,120,84,142,8,(.72,.86,.93));c.set_source_rgb(.05,.40,.42);c.set_line_width(5);rr(c,758,110,250,310,10);c.stroke()
        ry(c,1030,360,34,34,8,(1,.95,.7));ry(c,1040,404,36,34,6,(.25,.26,.3))
        ry(c,770,296,34,12,5,(.9,.92,.94))
        # fuel tank and battery box
        ry(c,470,440,150,64,18,(.55,.58,.62));ry(c,480,450,130,10,5,(.75,.78,.82));ry(c,350,440,92,60,6,(.16,.17,.2))
        for x in(170,290,900):
            c.set_source_rgb(.10,.10,.12);c.arc(x,486,62,0,7);c.fill();c.set_source_rgb(.72,.74,.78);c.arc(x,486,32,0,7);c.fill();c.set_source_rgb(.3,.31,.35);c.arc(x,486,10,0,7);c.fill()
            for i in range(6): c.arc(x+20*math.cos(i*1.047),486+20*math.sin(i*1.047),4,0,7);c.fill()
        if dent:
            c.set_source_rgb(.35,.12,.05);c.set_line_width(6)
            for (x,y) in((560,250),(640,310)):
                c.move_to(x-60,y-30);c.line_to(x-14,y-6);c.line_to(x-30,y+22);c.line_to(x+26,y+6);c.line_to(x+16,y+40);c.line_to(x+64,y+28);c.stroke()
    return cz(int(1120*k),int(580*k),f,k)
def lock(op):
    def f(c):
        c.set_line_width(26);c.set_source_rgb(.55,.58,.62);c.save();c.translate(150,130)
        if op: c.translate(56,0);c.rotate(.5);c.translate(-56,0)
        c.arc(0,0,56,math.pi,0);c.line_to(56,60);c.move_to(-56,0);c.line_to(-56,(20 if op else 60));c.stroke();c.restore()
        ry(c,60,180,180,150,18,(.93,.70,.16));ry(c,60,180,180,24,10,(1,.83,.4));c.set_source_rgb(.25,.18,.05);c.arc(150,245,17,0,7);c.fill();c.rectangle(143,250,14,44);c.fill()
        if op: c.set_source_rgb(.7,.05,.11);c.set_line_width(7);c.move_to(80,200);c.line_to(120,240);c.line_to(104,268);c.line_to(140,322);c.stroke()
    return cz(330,350,f)
def camera(dead=0):
    def f(c):
        ry(c,30,30,46,250,8,(.55,.58,.63));ry(c,70,120,120,30,8,(.45,.48,.53));c.save();c.translate(190,135);c.rotate(.16)
        ry(c,0,-80,400,160,26,(.34,.40,.50));ry(c,0,20,400,24,8,(.70,.05,.11));ry(c,-14,-98,440,40,12,(.22,.27,.36));ry(c,380,-62,60,124,14,(.15,.16,.2));c.set_source_rgb(.05,.05,.08);c.arc(412,0,46,0,7);c.fill();c.set_source_rgb(.2,.35,.6);c.arc(412,0,26,0,7);c.fill();c.set_source_rgb(1,1,1);c.arc(402,-10,8,0,7);c.fill()
        c.set_source_rgb(*((.6,.6,.63) if dead else (.9,.1,.15)));c.arc(40,34,13,0,7);c.fill();c.restore()
    return cz(680,330,f)
def gate():
    def f(c):
        c.set_source_rgb(.87,.92,.96);c.paint();c.set_source_rgb(.80,.83,.78);c.rectangle(0,640,W,440);c.fill()
        ry(c,300,170,1160,480,6,(.96,.90,.78));ry(c,270,140,1220,46,6,(.70,.25,.18))
        for x in(350,520,1140,1310): ry(c,x,290,110,130,6,(.45,.62,.74));ry(c,x+51,290,8,130,1,(.96,.96,.96));ry(c,x,350,110,8,1,(.96,.96,.96));ry(c,x-6,470,122,110,6,(.88,.80,.66))
        ry(c,690,330,380,320,4,(.62,.55,.45));ry(c,716,356,328,294,2,(.30,.32,.38))
        for y in range(0,3): ry(c,0,560+0*y,0,0,0,(0,0,0)) if 0 else None
        ry(c,0,540,560,130,2,(.80,.72,.58));ry(c,1200,540,720,130,2,(.80,.72,.58));ry(c,540,490,44,190,4,(.60,.20,.15));ry(c,1180,490,44,190,4,(.60,.20,.15))
        c.set_source_rgb(.72,.74,.72);c.move_to(584,672);c.line_to(1180,672);c.line_to(1420,1080);c.line_to(360,1080);c.close_path();c.fill()
        ry(c,584,592,596,20,8,(.95,.95,.95))
        for x in range(600,1160,90): ry(c,x,592,44,20,2,(.75,.08,.13))
    a=cz(W,H,f)[...,:3];im=Image.fromarray(a[...,::-1].copy());d=ImageDraw.Draw(im);d.rounded_rectangle((590,205,1170,300),10,fill=(20,40,96));d.text((880,255),"પોલીસ હેડક્વાર્ટર",font=F(58),fill="white",anchor="mm");return np.array(im)[...,::-1].copy()
def warp(im,z,cx=.5,cy=.5):
    h,w=im.shape[:2];ch=h/z;cw=ch*W/H
    if cw>w/z: cw=w/z;ch=cw*H/W
    x=np.clip(cx*w-cw/2,0,w-cw);y=np.clip(cy*h-ch/2,0,h-ch);k=W/cw
    return cv2.warpAffine(im,np.float32([[k,0,-x*k],[0,k,-y*k]]),(W,H),flags=cv2.INTER_AREA if k<.9 else cv2.INTER_LINEAR)
class S_:
    def __init__(s,T):
        s.T=T;s.tr=truck();s.trd=truck(dent=1);s.trs=truck(k=.68);s.trf=truck(k=.74);s.lk=lock(0);s.lo=lock(1);s.cm=camera();s.cd=camera(1);s.gt=gate();s.gv=cv2.imread("raw/gavel.jpg");s.ct=cv2.imread("raw/cotton_field.jpg")
        s.tg={};s.pol=Image.open("raw/pol.png").convert("RGBA");s.polA=np.array(s.pol.resize((int(800*.86),int(1199*.86)),Image.LANCZOS));s.e={}
        MapScene.PIN=(681,746);s.ms=MapScene(T);s.pn={}
        g=np.linspace(0,1,H)[:,None,None];s.wbg=(np.array((252,250,248))*(1-g)+np.array((232,228,224))*g).astype(np.uint8).repeat(W,1)
        s.nbg=(np.array((70,36,20))*(1-g)+np.array((34,20,14))*g).astype(np.uint8).repeat(W,1).copy()
        r=np.random.default_rng(3)
        for _ in range(110): cv2.circle(s.nbg,(int(r.integers(0,W)),int(r.integers(0,560))),int(r.integers(1,4)),(220,220,230),-1,cv2.LINE_AA)
        cv2.rectangle(s.nbg,(0,700),(W,H),(48,40,38),-1)
        s.dk=cv2.addWeighted(warp(s.gv,1),1,np.zeros((H,W,3),np.uint8),0,0)
        fr=np.array(Image.open("raw/pol.png").convert("RGBA"));p=cv2.imread("../repo/assets/stock/unsplash/police_officer_back.jpg");s.po=p
    def tag(s,fr,t,x=36,y=36):
        if t not in s.tg:
            f=F(34,0);w=int(tl(t,f))+44;im=Image.new("RGBA",(w,56));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,55),10,fill=(30,30,36,215));d.text((w/2,30),t,font=f,fill="white",anchor="mm");s.tg[t]=np.array(im)
        s.T.blit(fr,s.tg[t],x,y)
    def em(s,c,n):
        if (c,n) not in s.e: s.e[c,n]=np.array(emoji(c,n))
        return s.e[c,n]
    def txt(s,fr,t,x,y,size,col=DK,op=1.,box=None,b=1,an="c"):
        k=(t,size,col,box,b)
        if k not in s.pn:
            f=F(size,b);w=int(tl(t,f))+(70 if box else 20);h=int(size*1.7)
            if box: im=shadowed(w,h,20,16,110,8);d=ImageDraw.Draw(im);d.rounded_rectangle((20,20,20+w,20+h),16,fill=box)
            else: im=Image.new("RGBA",(w+40,h+40));d=ImageDraw.Draw(im)
            d.text((20+w/2,20+h/2+size*.06),t,font=f,fill=col,anchor="mm");s.pn[k]=np.array(im)
        a=s.pn[k];s.T.blit(fr,a,x-(a.shape[1]/2 if an=="c" else 0),y-a.shape[0]/2,op)
    def MAP(s,t,a,b):
        fr=s.ms.frame(t,a,b);s.txt(fr,"અમરેલી",960,250,96,"white",ease((t-a-.9)/.3),RED);return fr
    def GATE(s,t,a,b):
        u=t-a;fr=warp(s.gt,1.0+.03*u,.46,.45);p=min(1,u/2.2);x=1000-1150*p if 0 else 520-0*p
        e=s.em("🏃",230);X=430-520*max(0,u-.55)/1.2;bob=abs(math.sin(u*13))*22 if u>.55 else 0;s.T.blit(fr,e,X,480-bob+20)
        if u<1.1: s.T.blit(fr,s.em("❗",90),X+150,390,ease(u/.2))
        s.tag(fr,"ગ્રાફિક્સ");return fr
    def TGATE(s,t,a,b):
        u=t-a;fr=warp(s.gt,1.05+.02*u,.46,.45);over(fr,s.trs,60+90*ease(u/1.2),420);s.tag(fr,"ગ્રાફિક્સ");return fr
    def COTTON(s,t,a,b): fr=warp(s.ct,1.02+.03*(t-a),.45,.5);s.tag(fr,"પ્રતીકાત્મક ફોટો");return fr
    def GAVEL(s,t,a,b): fr=cv2.convertScaleAbs(warp(s.gv,1.05+.04*(t-a),.55,.4),alpha=1.35);s.tag(fr,"પ્રતીકાત્મક ફોટો");return fr
    def DATE(s,t,a,b):
        fr=s.wbg.copy();u=t-a;i=ease(u/.3);im=s._cal("1","ઘટનાનો દિવસ");s.T.blit(fr,im,960-im.shape[1]/2,110+(1-i)*-200,i);return fr
    def _cal(s,n,b):
        if ("cal",n) not in s.pn:
            im=shadowed(560,560,30,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,590,590),30,fill="white");d.rounded_rectangle((30,30,590,170),30,fill=RED);d.rectangle((30,130,590,170),fill=RED);d.text((310,104),"તારીખ",font=F(84),fill="white",anchor="mm")
            for x in(170,450): d.rounded_rectangle((x-14,6,x+14,70),12,fill=(120,122,130))
            d.text((310,385),n,font=F(300),fill=DK,anchor="mm");s.pn["cal",n]=np.array(im)
        return s.pn["cal",n]
    def ORDER(s,t,a,b):
        fr=warp(s.gv,1.1,.55,.4);fr=cv2.convertScaleAbs(fr,alpha=.6);im=s._cal("17","");i=ease((t-a)/.3);s.T.blit(fr,im,300-(1-i)*400,110,i);s.txt(fr,"ગાડી છોડવાનો હુકમ",1370,430,92,"white",ease((t-a-1.2)/.3),(22,120,62));s.tag(fr,"પ્રતીકાત્મક ફોટો");return fr
    def CCTV(s,t,a,b):
        u=t-a;fr=s.wbg.copy();ov=fr.copy();q=.05*math.sin(u*1.6);x,y=720,330;L=np.array([[x,y-10],[1750,int(300+900*q)],[1750,int(760+900*q)]],np.int32);cv2.fillPoly(ov,[L],(150,200,255),cv2.LINE_AA);cv2.addWeighted(ov,.5,fr,.5,0,fr)
        over(fr,s.cm,110,130);over(fr,s.trs,1010,300)
        if int(u*2.5)%2==0: cv2.circle(fr,(1080,235),16,(28,14,215),-1,cv2.LINE_AA)
        s.txt(fr,"REC",1160,235,48,DK);s.tag(fr,"ગ્રાફિક્સ");return fr
    def NIGHT(s,t,a,b):
        u=t-a;fr=s.nbg.copy();cv2.circle(fr,(1450,170),70,(205,235,250),-1,cv2.LINE_AA);cv2.circle(fr,(1482,150),62,(62,33,19),-1,cv2.LINE_AA);over(fr,s.trs,140,330)
        cx,cy,r=1310,480,200;cv2.circle(fr,(cx,cy),r+14,(28,14,178),-1,cv2.LINE_AA);cv2.circle(fr,(cx,cy),r,(250,250,250),-1,cv2.LINE_AA)
        for i in range(12): q=i*math.pi/6;cv2.line(fr,(int(cx+(r-30)*math.sin(q)),int(cy-(r-30)*math.cos(q))),(int(cx+(r-10)*math.sin(q)),int(cy-(r-10)*math.cos(q))),(52,45,45),8,cv2.LINE_AA)
        p=ease(u/1.3);h=(8+3*p)*math.pi/6;m=p*6*math.pi
        for q,l,w in((h,100,16),(m,150,10)): cv2.line(fr,(cx,cy),(int(cx+l*math.sin(q)),int(cy-l*math.cos(q))),(52,45,45),w,cv2.LINE_AA)
        cv2.circle(fr,(cx,cy),14,(28,14,178),-1,cv2.LINE_AA)
        i=ease((u-(41.0-37.2))/.18)
        if i>0: over(fr,cv2.resize(s.lk,None,fx=.8,fy=.8,interpolation=cv2.INTER_AREA),390,380,i)
        s.tag(fr,"ગ્રાફિક્સ");return fr
    IT=[("🔋","બેટરી",50.3,(396,470)),("⛽","ડીઝલ",51.45,(545,472)),("🎪","તાલપત્રી",52.3,(380,150)),("➰","નાડા (દોરડાં)",53.2,(120,250)),("📻","ટેપ",53.7,(820,300)),("🔊","સ્પીકરની પેટી",54.2,(800,190))]
    def TRUCK(s,v):
        fr=s.wbg.copy();x0,y0=30,170;dm=v>=57.0;over(fr,s.trd if dm else s.tr,x0,y0);w,h=640,92
        for i,(e,n,tv,P) in enumerate(s.IT):
            g=v>=tv;k=("it",i,g)
            if k not in s.pn:
                im=shadowed(w,h-12,16,14,90,7);d=ImageDraw.Draw(im);d.rounded_rectangle((16,16,16+w,4+h),14,fill=(255,236,238) if g else "white");E=emoji(e,54);im.alpha_composite(E,(60-E.width//2+10,16+40-E.height//2));f=F(48);d.text((130,60),n,font=f,fill=(150,150,156) if g else DK,anchor="lm")
                if g: d.line((124,60,140+tl(n,f),60),fill=RED,width=6);d.rounded_rectangle((16+w-180,28,16+w-14,h-8),10,fill=RED);d.text((16+w-97,58),"ગાયબ",font=F(44),fill="white",anchor="mm")
                s.pn[k]=np.array(im)
            q=ease((v-tv)/.2) if g else 1;s.T.blit(fr,s.pn[k],1190+(1-q)*30,278+i*74)
            if g and v<tv+.95: r=int(62*(1+.12*math.sin(v*16)));cv2.circle(fr,(x0+P[0],y0+P[1]),r,(28,14,215),10,cv2.LINE_AA)
        if 49.3<=v<50.2: over(fr,s.lo,430,250,ease((v-49.3)/.15))
        if dm: r=int(120*(1+.05*math.sin(v*9)));cv2.circle(fr,(x0+600,y0+285),r,(28,14,215),10,cv2.LINE_AA)
        s.tag(fr,"ગ્રાફિક્સ");return fr
    def HALF(s,t,a,b):
        u=t-a;fr=s.wbg.copy();over(fr,s.trf,60,240);s.txt(fr,"જમા થઈ: આખી",470,190,64,"white",ease((u-1.5)/.25),(22,120,62))
        i=ease((u-3.0)/.25)
        if i>0:
            q=s.trf.copy();q[...]=(q*.35).astype(np.uint8);over(fr,q,1010,240,i);s.txt(fr,"મળી: અધૂરી",1340,190,64,"white",i,RED)
            for (x,y) in((1290,590),(1410,590),(1620,460)): s.T.blit(fr,s.em("❓",84),x-42,y-42,i)
        cv2.arrowedLine(fr,(905,460),(995,460),(28,14,178),14,cv2.LINE_AA,tipLength=.4);s.tag(fr,"ગ્રાફિક્સ");return fr
    def COURT(s,t,a,b):
        u=t-a;fr=cv2.convertScaleAbs(warp(s.gv,1.05+.01*u,.6,.4),alpha=.8)
        if "ct" not in s.pn:
            im=shadowed(1060,520,30,26);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,1090,550),26,fill="white");d.rounded_rectangle((30,30,1090,150),26,fill=RED);d.rectangle((30,120,1090,150),fill=RED);d.text((560,94),"સુપ્રીમ કોર્ટ, 2002",font=F(72),fill="white",anchor="mm")
            for i,(x,c) in enumerate((("જપ્ત વાહનો લાંબો સમય",DK),("પોલીસ સ્ટેશનમાં રાખવાનો",DK),("કોઈ અર્થ નથી",RED))): d.text((560,222+i*92),x,font=F(72 if i==2 else 64),fill=c,anchor="mm")
            d.text((560,505),"સુંદરભાઈ અંબાલાલ દેસાઈ વિ. ગુજરાત રાજ્ય (સારાંશ)",font=F(34,0),fill=GR,anchor="mm");s.pn["ct"]=np.array(im)
        i=ease((u-.3)/.4);s.T.blit(fr,s.pn["ct"],90-(1-i)*500,110,i);s.tag(fr,"પ્રતીકાત્મક ફોટો");return fr
    def DAYS(s,t,a,b):
        u=t-a;fr=s.wbg.copy();n=min(18,int(max(0,u-.1)/1.0*18)+1);k=("d",n)
        if k not in s.pn:
            im=Image.new("RGBA",(1500,720));d=ImageDraw.Draw(im)
            for i in range(18): x,y=30+i%6*135,60+i//6*185;d.rounded_rectangle((x,y,x+118,y+160),16,fill=RED if i<n else (226,227,232));d.text((x+59,y+86),str(i+1),font=F(74),fill="white" if i<n else (160,162,170),anchor="mm")
            d.text((1170,270),str(n),font=F(330),fill=RED,anchor="mm");d.text((1170,510),"દિવસ",font=F(110),fill=DK,anchor="mm");s.pn[k]=np.array(im)
        s.T.blit(fr,s.pn[k],110,60);return fr
    def police(s,t,a,bub,u0=.2,q=None):
        fr=s.wbg.copy();T=s.T;P=s.polA;T.blit(fr,P,60,110+0);u=t-a
        if bub:
            k=("b",bub)
            if k not in s.pn:
                im=shadowed(960,440,30,50);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,990,470),50,fill="white",outline=RED,width=8);n=len(bub)
                for i,(x,c,z) in enumerate(bub):
                    f=F(z)
                    while tl(x,f)>860: f=F(f.size-2)
                    d.text((510,255+(i-(n-1)/2)*165),x,font=f,fill=RED if c else DK,anchor="mm")
                s.pn[k]=np.array(im)
            i=ease((u-u0)/.25);T.blit(fr,s.pn[k],690+(1-i)*80,240,i)
            if i>.5: cv2.fillPoly(fr,[np.array([[724,420],[724,500],[640,470]],np.int32)],(28,14,178),cv2.LINE_AA)
        s.tag(fr,"પ્રતીકાત્મક ફોટો");return fr
    def PIQ(s,t,a,b): return s.police(t,a,(("ગુનો?",0,110),("ન નોંધાયો!",1,120)),.9)
    def PIA(s,t,a,b): return s.police(t,a,(("સિટીમાં જાવ!",1,130),("અહીં માત્ર અરજી જ લખાય",0,78)),.0)
    def VS(s,v):
        fr=s.wbg.copy()
        for i,(x,tv,ti,big,sm,col) in enumerate(((60,91.5,"ડ્રાઈવર સામે","રાત્રે 11 વાગ્યે","પણ ગુનો લખાય",(22,120,62)),(860,94.5,"ડ્રાઈવરની ફરિયાદ","સિટીમાં જાવ","સરનામું બદલાય!",RED))):
            k=("vs",i)
            if k not in s.pn:
                im=shadowed(740,480,30,26);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,770,510),26,fill="white");d.rounded_rectangle((30,30,770,150),26,fill=col);d.rectangle((30,120,770,150),fill=col);d.text((400,94),ti,font=F(66),fill="white",anchor="mm");E=emoji("✍️" if i==0 else "🚫",120);im.alpha_composite(E,(400-E.width//2,175));f=F(84);d.text((400,365),big,font=f,fill=DK,anchor="mm");d.text((400,460),sm,font=F(60),fill=col,anchor="mm");s.pn[k]=np.array(im)
            q=ease((v-tv)/.3);s.T.blit(fr,s.pn[k],x-30,(120 if i==0 else 120)+(1-q)*160,q)
        return fr
    def SP(s,t,a,b):
        u=t-a;fr=s.wbg.copy();r=0;x=560+90*math.sin(u*1.1);over(fr,s.tr,390,150);cv2.circle(fr,(int(x+250),int(470)),150,(28,14,178),20,cv2.LINE_AA);d=106;cv2.line(fr,(int(x+250+d),470+d),(int(x+250+d+130),470+d+130),(60,50,50),34,cv2.LINE_AA);s.tag(fr,"ગ્રાફિક્સ");return fr
    def SIDE(s,t,a,b):
        fr=warp(s.gt,1.05+.01*(t-a),.46,.45);s.tag(fr,"ગ્રાફિક્સ");return fr
    def CAMQ(s,t,a,b):
        u=t-a;fr=s.wbg.copy();dead=u>2.4;over(fr,s.cd if dead else s.cm,130,230);p=1-min(1,max(0,u)/2.6);x,y=960,330;n=max(0,int(math.ceil(p*4)));c=(28,14,215)
        cv2.rectangle(fr,(x,y),(x+520,y+240),(52,45,45),16,cv2.LINE_AA);cv2.rectangle(fr,(x+528,y+75),(x+560,y+165),(52,45,45),-1)
        for i in range(n): cv2.rectangle(fr,(x+24+i*122,y+24),(x+24+i*122+104,y+216),(70,160,40) if n>1 else c,-1)
        if dead and int(u*4)%2==0: cv2.line(fr,(x-20,y+270),(x+560,y-30),c,20,cv2.LINE_AA)
        s.tag(fr,"ગ્રાફિક્સ");return fr
