from gfx import *
class Drift:
    """zoomed coast: line to the island breaks and drifts to Mahuva"""
    def __init__(s,T):
        s.T=T;V=T.V;W,H=T.W,T.H;A=np.array(Image.open("gujmap.png").convert("RGBA").getchannel("A"))
        s.IS=(744,914);s.MH=(796,863) # island, Mahuva
        s.z=(W/112 if V else W/205);cx,cy=(772,888) if V else (772,892);s.ox,s.oy=W/2-cx*s.z,(H*.412 if V else H*.40)-cy*s.z
        M=np.float32([[s.z,0,s.ox],[0,s.z,s.oy]]);a=cv2.warpAffine(A,M,(W,H),flags=cv2.INTER_CUBIC);a=cv2.GaussianBlur(a,(0,0),s.z*.9);a=np.clip((a.astype(np.float32)-118)*14,0,255)/255;a=a[...,None]
        s.a=a
        sea=np.zeros((H,W,3),np.float32);sea[:]=(236,214,186);land=np.zeros_like(sea);land[:]=(222,233,240)
        im=sea*(1-a)+land*a;ed=cv2.morphologyEx((a[...,0]*255).astype(np.uint8),cv2.MORPH_GRADIENT,np.ones((7,7),np.uint8)).astype(np.float32)[...,None]/255;s.bg=(im*(1-ed)+np.array((150,120,80),np.float32)*ed).astype(np.uint8)
        x,y=s.p(s.IS);
        cv2.ellipse(s.bg,(x,y),(int(s.z*3.4),int(s.z*2.1)),-15,0,360,(222,233,240),-1,cv2.LINE_AA);cv2.ellipse(s.bg,(x,y),(int(s.z*3.4),int(s.z*2.1)),-15,0,360,(150,120,80),4,cv2.LINE_AA)
        s.l1,s.l2=s.tag("શિયાળબેટ",(45,45,52)),s.tag("મહુવા",RED);f=F(44 if V else 38,0);s.l3=s.tag("દરિયો",(70,110,160),0)
    def p(s,q): return int(q[0]*s.z+s.ox),int(q[1]*s.z+s.oy)
    def tag(s,t,c,box=1):
        f=F(60 if s.T.V else 52);w=int(tl(t,f))+44;im=Image.new("RGBA",(w,94));d=ImageDraw.Draw(im)
        if box: d.rounded_rectangle((0,0,w-1,93),16,fill=c)
        d.text((w/2,50),t,font=f,fill="white" if box else c,anchor="mm");return np.array(im)
    def frame(s,t,T0,T1):
        fr=s.bg.copy();T=s.T;u=t-T0;x,y=s.p(s.IS);mx,my=s.p(s.MH);z=s.z
        # sea waves
        for j in range(7):
            yy=int(T.H*(.42+.085*j)+6*np.sin(u*2+j))
            xs=np.arange(0,T.W+20,20);pts=np.stack([xs,yy+7*np.sin(xs/45+u*2.2+j*1.7)],1).astype(np.int32);ov=fr.copy();cv2.polylines(ov,[pts],False,(248,236,220),4,cv2.LINE_AA);m=(1-s.a);fr=(fr*(1-m)+ov*m).astype(np.uint8)
        cv2.ellipse(fr,(x,y),(int(z*3.4),int(z*2.1)),-15,0,360,(222,233,240),-1,cv2.LINE_AA);cv2.ellipse(fr,(x,y),(int(z*3.4),int(z*2.1)),-15,0,360,(150,120,80),4,cv2.LINE_AA)
        q=min(1,max(0,(u-.5)/2.4));q=q*q*(3-2*q)
        a0=(x+z*.2,y-z*7.5);a1=(x,y-z*1.6);L=np.hypot(a1[0]-a0[0],a1[1]-a0[1])/2*1.25;c0=((a0[0]+a1[0])/2,(a0[1]+a1[1])/2);c1=(mx+z*8,my+z*21)
        P=lambda k:(c0[0]+(c1[0]-c0[0])*k,c0[1]+(c1[1]-c0[1])*k+np.sin(k*np.pi)*z*9)
        n=int(24*q)
        for i in range(n): r=P(i/24);cv2.circle(fr,(int(r[0]),int(r[1])),7,(28,14,178),-1,cv2.LINE_AA)
        c=P(q);an=np.pi/2+q*2.2*np.pi+.06*np.sin(u*4);dx,dy=np.cos(an)*L,np.sin(an)*L;A,B=(int(c[0]-dx),int(c[1]-dy)),(int(c[0]+dx),int(c[1]+dy))
        w=int(z*2);cv2.line(fr,A,B,(70,50,40),w+10,cv2.LINE_AA);cv2.line(fr,A,B,(205,120,40),w,cv2.LINE_AA);cv2.line(fr,A,B,(240,190,130),max(3,w//4),cv2.LINE_AA)
        T.blit(fr,s.l1,x-s.l1.shape[1]//2,y+int(z*2.6))
        if q>.8:
            g=ease((u-2.4)/.3);
            for j in range(2):
                ph=((u+j*.6)%1.2)/1.2;ov=fr.copy();cv2.circle(ov,(mx,my),int(18+90*ph),(28,14,178),6,cv2.LINE_AA);cv2.addWeighted(ov,.8*(1-ph),fr,1-.8*(1-ph),0,fr)
            cv2.circle(fr,(mx,my),14,(28,14,178),-1,cv2.LINE_AA)
        T.blit(fr,s.l2,mx-s.l2.shape[1]//2,my-130)
        return fr
