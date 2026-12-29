import math,sys,os
from gfx import *
CL={c:f"raw/{c}.mp4" for c in "abcdefghijklmnopqrs"}
def sharp(q,a=.5): return cv2.addWeighted(q,1+a,cv2.GaussianBlur(q,(0,0),3),-a,0)
def crop(im,W,H,z,cx,cy):
    h,w=im.shape[:2];s=max(W/w,H/h)*z;cw,ch=W/s,H/s;x=np.clip(cx*w-cw/2,0,w-cw);y=np.clip(cy*h-ch/2,0,h-ch)
    return cv2.warpAffine(im,np.float32([[s,0,-x*s],[0,s,-y*s]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def one(cl,t): return list(frames(CL[cl],t,1))[-1]
def tag(t,dot=0):
    f=F(34,0);w=int(tl(t,f))+44+(34 if dot else 0);im=Image.new("RGBA",(w,56));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,55),10,fill=(30,30,36,215))
    if dot: d.ellipse((18,17,40,39),fill=(235,30,40))
    d.text((w/2+(16 if dot else 0),30),t,font=f,fill="white",anchor="mm");return np.array(im)
G_=tag("ગ્રાફિક્સ (પ્રતીકાત્મક)");SRC=tag("સ્રોત: સંદેશનો અહેવાલ")
def rep(z=1.):
    a,n,t=("અહેવાલ","ભારત સેતુ","ન્યુઝ ડેસ્ક");f,g,k=F(48*z,0),F(60*z),F(44*z,0);A=int(tl(a,f)+56*z);w=A+int(max(tl(n,g),tl(t,k))+76*z);h=int(156*z);p=30
    im=shadowed(w,h,p,16);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),16,fill="white");d.rounded_rectangle((p,p,p+A,p+h),16,fill=RED);d.rectangle((p+A-18,p,p+A,p+h),fill=RED);d.text((p+A/2,p+h/2+3),a,font=f,fill="white",anchor="mm");m=p+A+(w-A)/2;d.text((m,p+h*.30),n,font=g,fill=DK,anchor="mm");d.text((m,p+h*.72),t,font=k,fill=RED,anchor="mm");return im
BGC=(248,249,250)
def canvas(W,H,title,chip=None):
    im=Image.new("RGBA",(W,H),BGC+(255,));d=ImageDraw.Draw(im);d.rectangle((0,0,W,14),fill=RED);V=H>W
    f=F(96 if not V else 84)
    while tl(title,f)>W-160: f=F(f.size-4)
    y=150 if not V else 420;d.text((W/2,y),title,font=f,fill=DK,anchor="mm")
    if chip:
        g=F(44,0);w=tl(chip,g)+60;d.rounded_rectangle((W/2-w/2,y+75,W/2+w/2,y+147),14,fill=RED);d.text((W/2,y+113),chip,font=g,fill="white",anchor="mm")
    return im,d
def bgr(im): return np.array(im.convert("RGB"))[...,::-1].copy()
def box(im,x,y,w,h,big,small,col=RED,em=None,on=True):
    c,dd,p=base(w,h)
    if on:
        yy=p+h*.42
        if em: e=emoji(em,int(h*.30));c.alpha_composite(e,(int(p+w/2-e.width/2),p+int(h*.07)));yy=p+h*.60
        f=F(int(h*.26))
        while tl(big,f)>w-60: f=F(f.size-4)
        dd.text((p+w/2,yy),big,font=f,fill=col,anchor="mm");g=F(int(h*.115),0)
        while tl(small,g)>w-50: g=F(g.size-2,0)
        dd.text((p+w/2,p+h*.87),small,font=g,fill=GR,anchor="mm")
    else: dd.text((p+w/2,p+h/2),"?",font=F(int(h*.6)),fill=(214,215,220),anchor="mm")
    im.alpha_composite(c,(int(x-p),int(y-p)))
def play(S,draw,raw,sink,part):
    prev=None;i=0
    for s in S:
        cl,ss,sp,t0,t1=s[:5];n=int(round(t1*FPS))-i;it=frames(CL[cl],ss,n,sp) if cl in CL else (None for _ in range(n))
        for j,f in enumerate(it):
            t=i/FPS;fr=raw(cl,f,ss+j/FPS*sp,t,s,part)
            if prev is not None and j<4: fr=cv2.addWeighted(fr,(j+1)/5,prev,1-(j+1)/5,0)
            if j>=n-1: last=fr.copy()
            draw(fr,part,t);sink(fr);i+=1
        prev=last
