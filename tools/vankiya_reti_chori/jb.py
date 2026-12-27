# BHARAT SETU theme (22 Dec 2026) - shared drawing parts, Jafrabad story
import subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
R="/home/claude/repo/";RED=(178,14,28);GR=(75,75,82);DK=(45,45,52);FPS=30;SR=44100
F=lambda s,b=1:ImageFont.truetype(R+"tools/fonts/"+("NotoGuj900" if b else "Hind700")+".ttf",int(s),layout_engine=ImageFont.Layout.RAQM)
_d=ImageDraw.Draw(Image.new("L",(1,1)));tl=_d.textlength
def ease(x): x=min(1,max(0,x));return 1-(1-x)**3
def shadowed(w,h,p=30,r=22,op=150,blur=12):
    im=Image.new("RGBA",(w+2*p,h+2*p));ImageDraw.Draw(im).rounded_rectangle((p,p+8,p+w,p+h+8),r,fill=(0,0,0,op));return im.filter(ImageFilter.GaussianBlur(blur))
def santa(w):
    """animated Christmas logo (25-30 Dec 2026 only) as RGBA frames with a soft shadow"""
    q=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_SantaLogo_NoBackground.mov","-vf",f"crop=790:680:55:45,scale={w}:-2:flags=lanczos","-f","rawvideo","-pix_fmt","rgba","-"],capture_output=True).stdout,np.uint8);h=int(round(w*680/790/2))*2
    q=q.reshape(-1,h,w,4);out=[]
    for f in q:
        p=np.zeros((h+20,w+20,4),np.uint8);p[10:-10,10:-10]=f;al=p[...,3].astype(np.float32)/255;sh=cv2.GaussianBlur(al,(0,0),5)*.5;A=al+sh*(1-al);o=np.zeros_like(p);o[...,:3]=(p[...,:3]*(al/np.maximum(A,1e-3))[...,None]).astype(np.uint8);o[...,3]=(A*255).astype(np.uint8);out.append(o)
    return out
class Theme:
    def __init__(s,V,place):
        s.V=V;s.W,s.H=(1080,1920) if V else (1920,1080);W,H=s.W,s.H;s.bh=90 if V else 64
        ov=Image.new("RGBA",(W,H));d=ImageDraw.Draw(ov);bh,fs,m=s.bh,(50 if V else 38),(500 if V else 420)
        d.rectangle((0,H-bh,W,H),fill=RED);d.rectangle((0,H-bh,m,H),fill="white");d.rectangle((m+12,H-bh,m+20,H),fill="white")
        d.text((m/2,H-bh/2+2),"ભારત સેતુ ન્યૂઝ",font=F(fs,0),fill=(50,50,60),anchor="mm");d.text(((W+m+20)/2,H-bh/2+2),place,font=F(fs-4,0),fill="white",anchor="mm")
        s.ov=np.array(ov);s.sant=santa(300 if V else 285);s.SX,s.SY=W-s.sant[0].shape[1]-(24 if V else 6),(196 if V else 10)
        f=F(40 if V else 38,0);t="ભારત સેતુ ન્યૂઝ";w=int(tl(t,f))+40;w1=Image.new("RGBA",(w,80));ImageDraw.Draw(w1).text((w/2,42),t,font=f,fill=(0,0,0,170),anchor="mm");w1=w1.filter(ImageFilter.GaussianBlur(4));ImageDraw.Draw(w1).text((w/2,40),t,font=f,fill="white",anchor="mm");s.wm=np.array(w1)
    def blit(s,fr,a,x,y,op=1.):
        x,y=int(x),int(y);h,w=a.shape[:2];x0,y0,x1,y1=max(0,x),max(0,y),min(s.W,x+w),min(s.H,y+h)
        if x1<=x0 or y1<=y0 or op<=0:return
        q=a[y0-y:y1-y,x0-x:x1-x];al=(q[...,3:].astype(np.float32)/255)*op;t=fr[y0:y1,x0:x1];t[:]=(t*(1-al)+q[...,2::-1]*al).astype(np.uint8)
    def logo(s,fr,T): s.blit(fr,s.sant[int(T*30)%len(s.sant)],s.SX,s.SY)
    def watermark(s,fr,T):
        W,w=s.W,s.wm.shape[1];P=[(W-w-40,620),(40,1000),(40,560),(W-w-40,1040)] if s.V else [(310,300),(W-w-330,560),(310,620),(W-w-330,330)]
        k=T%5;x,y=P[int(T//5)%4];s.blit(fr,s.wm,x,y,.8*min(1,k/.4,(5-k)/.4))
    def card(s,l1,segs,chip=None):
        V=s.V;f1=F(132 if V else 92);f2=F(54 if V else 42,0);mw=(s.W-150) if V else 1150
        while tl(l1,f1)>mw: f1=F(f1.size-4)
        while sum(tl(p,f2) for p,_ in segs)>mw: f2=F(f2.size-2,0)
        w=int(max(tl(l1,f1),sum(tl(p,f2) for p,_ in segs)))+90;h=int(f1.size*1.42+f2.size*1.75);p=30;top=0
        if chip: fc=F(40 if V else 32,0);cw=int(tl(chip,fc))+44;ch=int(fc.size*1.6);top=ch-14
        im=Image.new("RGBA",(w+2*p,h+2*p+top));im.alpha_composite(shadowed(w,h),(0,top));d=ImageDraw.Draw(im)
        if chip: d.rounded_rectangle((p,p,p+cw,p+ch+10),12,fill=RED);d.text((p+cw/2,p+ch/2-2),chip,font=fc,fill="white",anchor="mm")
        y=p+top;d.rounded_rectangle((p,y,p+w,y+h),22,fill="white");d.rounded_rectangle((p,y,p+20,y+h),9,fill=RED)
        d.text((p+w/2+8,y+f1.size*.76),l1,font=f1,fill=RED,anchor="mm");x=p+w/2+8-sum(tl(q,f2) for q,_ in segs)/2
        for q,c in segs: d.text((x,y+h-f2.size*.95),q,font=f2,fill=RED if c else GR,anchor="lm");x+=tl(q,f2)
        return np.array(im)
    def cards(s,fr,L,t):
        for a,b,im in L:
            if a<=t<b:
                i=1 if a==0 else ease((t-a)/.35);o=ease((t-b+.25)/.25) if t>b-.25 else 0
                X=(s.W-im.shape[1])//2+(1-i)*s.W*.5-o*s.W*.4;Y=(1500-im.shape[0]+30) if s.V else s.H-s.bh-im.shape[0]-22
                s.blit(fr,im,X,Y,min(i,1-o))
    def fit(s,src,cx,cy=.5,zoom=1.,mute=0):
        """crop the source to the frame shape around cx (0..1 of width), full bleed"""
        h,w=src.shape[:2];ar=s.W/s.H;ch=h/zoom;cw=ch*ar
        if cw>w/zoom: cw=w/zoom;ch=cw/ar
        x=np.clip(cx*w-cw/2,0,w-cw);y=np.clip(cy*h-ch/2,0,h-ch)
        M=np.float32([[s.W/cw,0,-x*s.W/cw],[0,s.H/ch,-y*s.H/ch]]);q=cv2.warpAffine(src,M,(s.W,s.H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        q=cv2.addWeighted(q,1.45,cv2.GaussianBlur(q,(0,0),3),-.45,0)
        if mute: q=cv2.addWeighted(q,.5,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.5,-6)
        return q
def frames(p,a,n,speed=1.):
    """n output frames at 30 fps from clip p starting at a"""
    w,h=map(int,subprocess.run(["ffprobe","-v","error","-select_streams","v","-show_entries","stream=width,height","-of","csv=p=0",p],capture_output=True,text=True).stdout.strip().split(",")[:2])
    q=subprocess.Popen(["ffmpeg","-v","quiet","-ss",str(a),"-i",p,"-vf",f"setpts=(PTS-STARTPTS)/{speed},fps={FPS}","-frames:v",str(n),"-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE);last=None
    for _ in range(n):
        z=q.stdout.read(w*h*3)
        if len(z)==w*h*3: last=np.frombuffer(z,np.uint8).reshape(h,w,3)
        yield last
    q.stdout.close();q.wait()
def load(p,a=None,b=None,af=None):
    c=["ffmpeg","-v","error"]+(["-ss",str(a),"-t",str(b-a)] if a is not None else [])+["-i",p,"-vn"]+(["-af",af] if af else [])+["-f","f32le","-ac","2","-ar",str(SR),"-"]
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
st2=lambda x:np.stack([x,x],1).astype(np.float32)
def sfx():
    r=np.random.default_rng(7);n=int(.45*SR);z=np.convolve(r.standard_normal(n),np.ones(40)/40,"same")*np.sin(np.linspace(0,np.pi,n))**2;z*=.2/abs(z).max()
    t=np.arange(int(.6*SR))/SR;dg=(np.sin(2*np.pi*1320*t)+.4*np.sin(2*np.pi*2640*t))*np.exp(-t*7)*.13;t=np.arange(int(.4*SR))/SR;sp=np.sin(2*np.pi*65*t)*np.exp(-t*14)*.5
    return dict(whoosh=st2(z),ding=st2(dg),stamp=st2(sp))
def bed(T,lvl=.05):
    t=np.arange(int(T*SR))/SR;b=sum(a*np.sin(2*np.pi*f*t+i) for i,(f,a) in enumerate([(55,.5),(110,.35),(130.81,.2),(164.81,.2)]));ph=t%(60/96);b+=.6*np.sin(2*np.pi*50*ph)*np.exp(-ph*18);return st2(b*lvl/abs(b).max())
BITE=(43.05,55.75);BITE_AF="highpass=f=100,afftdn=nr=8:nf=-38,equalizer=f=3000:t=q:w=1.0:g=2,acompressor=threshold=-22dB:ratio=3:attack=8:release=150:makeup=2,loudnorm=I=-16:TP=-1.5"
