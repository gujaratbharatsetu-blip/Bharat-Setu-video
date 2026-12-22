from jb import *
EM=ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf",109)
def emoji(c,s):
    im=Image.new("RGBA",(140,140));ImageDraw.Draw(im).text((70,70),c,font=EM,embedded_color=True,anchor="mm");b=im.getbbox();im=im.crop(b);k=s/max(im.size);return im.resize((int(im.width*k),int(im.height*k)),Image.LANCZOS)
class States:
    """a card with several pre-drawn states; switches softly at the given times"""
    def __init__(s,T,ims,times,t1): s.T,s.ims,s.times,s.t1=T,[np.array(i) for i in ims],times,t1
    def draw(s,fr,t):
        T,t0=s.T,s.times[0]
        if not t0<=t<s.t1: return
        k=max(i for i,x in enumerate(s.times) if t>=x);im=s.ims[k];i=ease((t-t0)/.35);o=ease((t-s.t1+.25)/.25) if t>s.t1-.25 else 0
        X=(T.W-im.shape[1])//2+(1-i)*T.W*.5-o*T.W*.4;Y=(1530-im.shape[0]) if T.V else T.H-T.bh-im.shape[0]-16
        q=t-s.times[k]
        if k and q<.22: T.blit(fr,s.ims[k-1],X,Y,min(i,1-o));T.blit(fr,im,X,Y,min(i,1-o)*q/.22)
        else: T.blit(fr,im,X,Y,min(i,1-o))
def base(w,h,p=30):
    im=shadowed(w,h,p);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),22,fill="white");return im,d,p
def names(T,title,rows):
    V=T.V;out=[];fN,fR,fT=(F(54),F(39,0),F(48)) if V else (F(40),F(29,0),F(38))
    if V: w,h=960,96+len(rows)*112+14
    else: w,h=1500,74+2*98+12
    for k in range(len(rows)+1):
        im,d,p=base(w,h);hh=80 if V else 62;d.rounded_rectangle((p,p,p+w,p+hh+20),22,fill=RED);d.rectangle((p,p+hh,p+w,p+hh+20),fill="white")
        d.text((p+w/2,p+hh/2+3),title,font=fT,fill="white",anchor="mm")
        for i,(n,r) in enumerate(rows[:k]):
            if V: x,y=p+36,p+hh+18+i*112
            else: x,y=p+30+(i%2)*(w//2),p+hh+14+(i//2)*98
            hot=(i==k-1);r0=30 if V else 25;d.ellipse((x,y+(24 if V else 18),x+2*r0,y+(24 if V else 18)+2*r0),fill=RED if hot else (205,206,211))
            cx,cy=x+r0,y+(24 if V else 18)+r0;d.ellipse((cx-r0*.32,cy-r0*.55,cx+r0*.32,cy+r0*.09),fill="white");d.pieslice((cx-r0*.6,cy+r0*.1,cx+r0*.6,cy+r0*1.15),180,360,fill="white")
            tx=x+2*r0+22;d.text((tx,y+(34 if V else 27)),n,font=fN,fill=RED if hot else DK,anchor="lm");d.text((tx,y+(82 if V else 67)),r,font=fR,fill=GR,anchor="lm")
        out.append(im)
    return out
def homework(T,items):
    V=T.V;w=930 if V else 1180;rh=100 if V else 78;hh=130 if V else 100;h=hh+rh*len(items)+26;fT,fI=(F(70),F(52,0)) if V else (F(54),F(44,0));out=[]
    for k in range(len(items)+1):
        im,d,p=base(w,h)
        for i in range(len(items)+1): y=p+hh+i*rh;d.line((p+14,y,p+w-14,y),fill=(196,214,236),width=3)
        mx=p+(120 if V else 100);d.line((mx,p+8,mx,p+h-8),fill=(236,120,128),width=4)
        for y in np.linspace(p+40,p+h-40,4): d.ellipse((p+22,y-13,p+48,y+13),fill=(208,210,216))
        d.text((mx+28,p+hh/2+4),"કાર્યકરોનું હોમવર્ક",font=fT,fill=RED,anchor="lm");e=emoji("📝",82 if V else 64);im.alpha_composite(e,(p+w-e.width-30,p+int(hh/2-e.height/2)))
        for i,t in enumerate(items):
            y=p+hh+i*rh+rh/2;b=24 if V else 20;x=mx+30;d.rounded_rectangle((x,y-b,x+2*b,y+b),8,outline=(120,122,130),width=4)
            if i<k:
                d.line([(x+b*.4,y),(x+b*.9,y+b*.55),(x+b*2.1,y-b*.95)],fill=RED,width=9 if V else 7,joint="curve");d.text((x+2*b+26,y+3),t,font=fI,fill=DK,anchor="lm")
        out.append(im.rotate(1.6,Image.BICUBIC,expand=True))
    return out
def mic_ear(T):
    V=T.V;w,h=(980,400) if V else (1240,270);out=[];f=F(56) if V else F(50)
    for k in(1,2):
        im,d,p=base(w,h);es=170 if V else 120;m=p+w/2
        if k==2: d.rounded_rectangle((m,p,p+w,p+h),22,fill=RED);d.rectangle((m,p,m+30,p+h),fill=RED)
        else: d.line((m,p+40,m,p+h-40),fill=(214,215,220),width=4)
        a=emoji("🎤",es);im.alpha_composite(a,(int(p+w/4-a.width/2),p+(44 if V else 26)));y=p+h-(82 if V else 56)
        d.text((p+w/4,y),"બોલવાનું જ નહીં",font=f,fill=GR,anchor="mm")
        if k==2: b=emoji("👂",es);im.alpha_composite(b,(int(p+w*3/4-b.width/2),p+(44 if V else 26)));d.text((p+w*3/4,y),"સાંભળવાનું પણ!",font=f,fill="white",anchor="mm")
        else: d.text((p+w*3/4,p+h/2),"?",font=F(150 if V else 110),fill=(214,215,220),anchor="mm")
        out.append(im)
    return out
class MapScene:
    PIN=(695,893)
    def __init__(s,T):
        s.T=T;K=2;m=Image.open("gujmap.png").convert("RGBA");a=m.getchannel("A").resize((m.width*K,m.height*K),Image.LANCZOS);A=np.array(a)
        P=700;c=np.full((A.shape[0]+2*P,A.shape[1]+2*P,3),(250,249,248),np.uint8);sub=c[P:-P,P:-P]
        sh=cv2.GaussianBlur(A,(0,0),16).astype(np.float32)[...,None]/255*.35;s0=np.roll(sh,14,0);sub[:]=(sub*(1-s0)+np.array((120,118,116))*s0).astype(np.uint8)
        al=A.astype(np.float32)[...,None]/255;sub[:]=(sub*(1-al)+np.array((230,227,224))*al).astype(np.uint8)
        ed=cv2.morphologyEx((A>128).astype(np.uint8)*255,cv2.MORPH_GRADIENT,np.ones((7,7),np.uint8));ed=cv2.GaussianBlur(ed,(0,0),1.2).astype(np.float32)[...,None]/255;sub[:]=(sub*(1-ed)+np.array((40,22,178))*ed).astype(np.uint8)
        s.map=c;s.K,s.P=K,P
        f=F(120);g=Image.fromarray(s.map[...,::-1]);d=ImageDraw.Draw(g);d.text((P+K*930,P+K*430),"ગુજરાત",font=f,fill=(188,190,198),anchor="mm");s.map=np.array(g)[...,::-1].copy()
        s.px,s.py=P+K*s.PIN[0],P+K*s.PIN[1]
    def frame(s,t,T0,T1):
        W,H=s.T.W,s.T.H;V=s.T.V;u_=min(1,max(0,(t-T0-.2)/1.3));p=u_*u_*(3-2*u_)
        sA=(W*.93/1397 if V else H*.80/1120)/s.K;sB=sA*2.5;k=sA*(sB/sA)**p*(1+.03*max(0,t-T0-1.5))
        ax,ay=(W*.5,H*.40) if V else (W*.5,H*.46);cxA=s.P+s.K*698;cyA=s.P+s.K*560;q=p
        cx=cxA+(s.px-cxA)*q;cy=cyA+(s.py-cyA)*q
        M=np.float32([[k,0,ax-cx*k],[0,k,ay-cy*k]]);fr=cv2.warpAffine(s.map,M,(W,H),flags=cv2.INTER_AREA if k<.6 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(250,249,248))
        x,y=int(ax+(s.px-cx)*k),int(ay+(s.py-cy)*k);u=t-T0-.35
        if u>0:
            for j in range(2):
                ph=((u+j*.6)%1.2)/1.2;ov=fr.copy();cv2.circle(ov,(x,y),int(18+95*ph),(28,14,178),6,cv2.LINE_AA);cv2.addWeighted(ov,.8*(1-ph),fr,1-.8*(1-ph),0,fr)
            r=int((17 if V else 14)*(1+1.0*q)*min(1,ease(u/.3)));yy=y-int(r*2.6)
            cv2.fillPoly(fr,[np.array([[x-int(r*.86),yy+int(r*.5)],[x+int(r*.86),yy+int(r*.5)],[x,y]],np.int32)],(28,14,178),cv2.LINE_AA);cv2.circle(fr,(x,yy),r,(28,14,178),-1,cv2.LINE_AA);cv2.circle(fr,(x,yy),int(r*.42),(255,255,255),-1,cv2.LINE_AA)
        return fr
