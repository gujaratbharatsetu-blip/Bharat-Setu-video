# highlight-only YouTube Short: hook -> bite cut -> question -> "watch the full video" card
import sys;VAR=sys.argv[1];ST_T=[float(x) for x in sys.argv[2:]];sys.argv=["x","916"]
exec(open("build.py").read().split("if STILL:")[0])
S_=sfx();VO=load("voice.wav")
qE=8.45;EL=2.45;TOT=qE+EL
S0=Sc(T)
SG=[("op",.95,.85,0,1.75,.54),("XQ",0,1,1.75,3.4,0),("op",9.6,.85,3.4,5.55,.41),("op",45.2,.75,5.55,7.5,.54),("XQ",0,1,7.5,qE,1)]
CD=LA[:4]+[(7.55,qE+.3,LA[4][2])]
XB=None
def raw(cl,f,tc,t,s,mute):
    global XB
    if cl=="op":
        z=1+.05*(t-s[3])/(s[4]-s[3]);y0,h=470,1110;h0,w0=f.shape[:2];ch=h0/z;cw=ch*1080/h;x=np.clip(s[5]*w0-cw/2,0,w0-cw);k=1080/cw;fr=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(f[:,int(w0*.3):int(w0*.62)],(135,240),interpolation=cv2.INTER_AREA),(0,0),6),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.6)
        q=cv2.warpAffine(f,np.float32([[k,0,-x*k],[0,k,0]]),(1080,h),flags=cv2.INTER_CUBIC);fr[y0:y0+h]=cv2.addWeighted(q,1.4,cv2.GaussianBlur(q,(0,0),3),-.4,0);cv2.rectangle(fr,(-20,y0-6),(1100,y0+h+6),(255,255,255),10);return fr
    if XB is None: e=cv2.resize(S0.xr[0:810,630:1086],(135,240),interpolation=cv2.INTER_AREA);XB=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(e,(0,0),4),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.5)
    fr=XB.copy();z=(1.75 if s[5]==0 else 2.3)*(1+.10*(t-s[3])/(s[4]-s[3]));y0,h=520,760;w_=1080/z;x0=863-w_/2;q=cv2.warpAffine(S0.xr,np.float32([[z,0,-x0*z],[0,z,60]]),(1080,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    fr[y0:y0+h]=q;cv2.rectangle(fr,(-20,y0-6),(1100,y0+h+6),(255,255,255),10);S0.disc(fr,540,y0+60+60*z,t);return fr
def plate():
    f=F(150);g=F(44,0);a,b="અમદાવાદ","સિવિલ હોસ્પિટલ, અસારવા";w=int(max(tl(a,f),tl(b,g)))+70;h=290
    im=shadowed(w,h,30,24);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),24,fill="white");d.rounded_rectangle((30,30,48,30+h),9,fill=RED)
    d.text((30+w/2+6,30+118),a,font=f,fill=RED,anchor="mm");d.text((30+w/2+6,30+242),b,font=g,fill=DK,anchor="mm");return np.array(im)
PT=plate()
from repcard import rep
RP=np.array(rep(.95))
def mk():
    im=Image.new("RGBA",(W,H));d=ImageDraw.Draw(im)
    f=F(100);d.text((W/2,565),"પૂરો વીડિયો જુઓ",font=F(112),fill=RED,anchor="mm",stroke_width=12,stroke_fill="white")
    w,h=960,540;x,y=60,640;p=30;im.alpha_composite(shadowed(w+16,h+16,40,24,170,18),(x-48,y-48));d=ImageDraw.Draw(im);d.rounded_rectangle((x-8,y-8,x+w+8,y+h+8),24,fill="white")
    t=Image.open("1_YouTube_Long_Ahmedabad_Civil_Chharo_Thumbnail.jpg").convert("RGB").resize((w,h),Image.LANCZOS);m=Image.new("L",(w,h));ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),18,fill=255);im.paste(t,(x,y),m)
    return np.array(im)
EN=mk()
def pill():
    f=F(62,0);t="YouTube પર: ભારત સેતુ ન્યૂઝ";w=int(tl(t,f))+100;im=shadowed(w,124,30,62,130,12);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,154),62,fill=RED);d.text((30+w/2,94),t,font=f,fill="white",anchor="mm");return np.array(im)
PL=pill()
def shape(w,h,fn):
    k=3;im=Image.new("RGBA",(w*k,h*k));fn(ImageDraw.Draw(im),k);return np.array(im.resize((w,h),Image.LANCZOS))
def pb(r): return shape(2*r+8,2*r+8,lambda d,k:(d.ellipse((0,0,(2*r+8)*k-1,(2*r+8)*k-1),fill="white"),d.ellipse((6*k,6*k,(2*r+2)*k,(2*r+2)*k),fill=RED),d.polygon([((r+4-r*.28)*k,(r+4-r*.48)*k),((r+4-r*.28)*k,(r+4+r*.48)*k),((r+4+r*.52)*k,(r+4)*k)],fill="white")))
PB=[pb(r) for r in range(68,81)]
CH=shape(150,80,lambda d,k:d.line([(14*k,14*k),(75*k,62*k),(136*k,14*k)],fill="white",width=30*k,joint="curve") or d.line([(18*k,16*k),(75*k,60*k),(132*k,16*k)],fill=RED,width=17*k,joint="curve"))
BG=None
def endf(t):
    global BG
    if BG is None:
        f=list(frames("raw/op.mp4",45.5,1))[0];q=T.fit(f,.4,.5,1.0);k=cv2.resize(q,(135,240),interpolation=cv2.INTER_AREA);BG=cv2.addWeighted(cv2.resize(cv2.GaussianBlur(k,(0,0),5),(W,H),interpolation=cv2.INTER_CUBIC),.45,np.full((H,W,3),255,np.uint8),.55,0)
    fr=BG.copy();T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,t);T.blit(fr,PT,10,195);i=ease(t/.35);T.blit(fr,EN,0,70+(1-i)*160,i)
    r=PB[int(round(6+6*np.sin(t*2*np.pi*1.1)))];T.blit(fr,r,540-r.shape[1]//2,980-r.shape[0]//2,ease((t-.25)/.25))
    j=ease((t-.3)/.3);T.blit(fr,PL,(W-PL.shape[1])//2,1305+(1-j)*60,j)
    if t>.6:
        for n in(0,1): T.blit(fr,CH,(W-150)//2,1475+n*58+14*np.sin(t*2*np.pi*1.4),ease((t-.6)/.2)*(.55+.45*np.sin(t*2*np.pi*1.4-n*1.1)))
    T.blit(fr,RP,(W-RP.shape[1])//2,1610,ease((t-.45)/.3))
    return fr
def draw(fr,part,t):
    T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,t);T.blit(fr,PT,10,195);T.watermark(fr,t);T.cards(fr,CD,t)
if ST_T:
    o=[]
    for x in ST_T:
        if x>=qE: o.append(endf(x-qE));continue
        for s in SG:
            if s[3]<=x<s[4]: break
        tc=s[1]+(x-s[3])*s[2];f=list(frames("raw/op.mp4",tc,1))[-1] if s[0]=="op" else None;fr=raw(s[0],f,tc,x,s,False);draw(fr,"C",x);o.append(fr)
    cv2.imwrite(f"st10{VAR}.jpg",np.hstack([cv2.resize(x,(W//3,H//3),interpolation=cv2.INTER_AREA) for x in o]));sys.exit()
M=np.zeros((int(TOT*SR),2),np.float32)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
put(fade(VO[0:int(8.4*SR)]),0);put(fade(VO[int(8.56*SR):int(9.95*SR)]),qE+.12)
put(fade(bed(TOT,.05),.1,.3),0);put(S_["stamp"],0,.9);None
for a,_,_ in CD[1:]: put(S_["whoosh"],a,.7);put(S_["ding"],a+.28,.7)
put(S_["whoosh"],qE);put(S_["stamp"],qE+.3,.8);put(S_["ding"],qE+1.5,.9);put(S_["ding"],qE+2.1,.6)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mixS{VAR}.wav"],input=M.tobytes())
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mixS{VAR}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","2_YouTube_Short_Ahmedabad_Civil_Chharo_9x16.mp4"],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(fr.tobytes());play(SG,"C",w)
for i in range(int(round(TOT*30))-int(round(qE*30))): w(endf(i/30))
e.stdin.close();e.wait();print(TOT,qE)
