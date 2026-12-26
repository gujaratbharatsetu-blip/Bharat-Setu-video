import sys;VAR=sys.argv[1];ST_T=[float(x) for x in sys.argv[2:]];sys.argv=["x","916"]
exec(open("build.py").read().split("if STILL:")[0])
YT=VAR=="yt";S_=sfx();VO=load("voice.wav");qE=10.31;EL=3.65 if YT else 2.7;TOT=qE+EL;T.ov=T.ov.copy()
SG=[("b",66.7,1,0,2.1,1.12,.55,.36),("a",84.6,1,2.1,4.15,1.0,.52,.5),("a",24.7,1,4.15,6.25,1.0,.5,.5),("a",90.0,1,6.25,8.56,1.0,.53,.5),("b",67.4,.9,8.56,qE,1.35,.57,.3)]
CD=[(0,1.95,LA[0][2]),(2.15,4.05,LA[1][2]),(4.3,6.1,LA[2][2]),(6.4,8.45,LA[3][2]),(8.7,qE+.3,LA[4][2])]
Y0,HH=470,1110
def blurbg(f,al): return cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(f[:,int(f.shape[1]*.3):int(f.shape[1]*.62)],(135,240),interpolation=cv2.INTER_AREA),(0,0),6),(W,H),interpolation=cv2.INTER_CUBIC),alpha=al)
def raw(cl,f,tc,t,s,mute):
    h0,w0=f.shape[:2];z=s[5]*(1+.05*(t-s[3])/(s[4]-s[3]));ch=h0/z;cw=ch*W/HH;x=np.clip(s[6]*w0-cw/2,0,w0-cw);y=np.clip(s[7]*h0-ch/2,0,h0-ch);k=W/cw;fr=blurbg(f,.6)
    q=cv2.warpAffine(f,np.float32([[k,0,-x*k],[0,k,-y*k]]),(W,HH),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);fr[Y0:Y0+HH]=cv2.addWeighted(q,1.45,cv2.GaussianBlur(q,(0,0),3),-.45,0);cv2.rectangle(fr,(-20,Y0-6),(1100,Y0+HH+6),(255,255,255),10);return fr
def plate():
    f=F(160);g=F(48,0);a,b="રાજકોટ","VYO ભાગવત કથા મહોત્સવ";w=int(max(tl(a,f),tl(b,g)))+70;h=250;im=shadowed(w,h,30,24);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),24,fill="white");d.rounded_rectangle((30,30,48,30+h),9,fill=RED)
    d.text((36+w/2,30+100),a,font=f,fill=RED,anchor="mm");d.text((36+w/2,30+208),b,font=g,fill=DK,anchor="mm");return np.array(im)
PT=plate();RP=np.array(rep(.95))
def shape(w,h,fn):
    k=3;im=Image.new("RGBA",(w*k,h*k));fn(ImageDraw.Draw(im),k);return np.array(im.resize((w,h),Image.LANCZOS))
def pb(r): return shape(2*r+8,2*r+8,lambda d,k:(d.ellipse((0,0,(2*r+8)*k-1,(2*r+8)*k-1),fill="white"),d.ellipse((6*k,6*k,(2*r+2)*k,(2*r+2)*k),fill=RED),d.polygon([((r+4-r*.28)*k,(r+4-r*.48)*k),((r+4-r*.28)*k,(r+4+r*.48)*k),((r+4+r*.52)*k,(r+4)*k)],fill="white")))
PB=[pb(r) for r in range(68,81)]
TH=Image.open("1_YouTube_Long_Rajkot_VYO_Katha_Thumbnail.jpg").convert("RGB")
def tcard(w,h):
    im=shadowed(w+16,h+16,40,24,170,18);d=ImageDraw.Draw(im);d.rounded_rectangle((40,40,56+w,56+h),24,fill="white");m=Image.new("L",(w,h));ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),18,fill=255);im.paste(TH.resize((w,h),Image.LANCZOS),(48,48),m);return np.array(im)
def box(t,f,h,bg,fg,r): w=int(tl(t,f))+100;im=shadowed(w,h,30,r,130,12);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),r,fill=bg);d.text((30+w/2,34+h/2),t,font=f,fill=fg,anchor="mm");return np.array(im)
if YT: TC=tcard(792,446);QC=box("ખુરશી વિશે શું કહ્યું?",F(84),170,"white",RED,24);PL=box("અત્યારે દબાવો!",F(66,0),118,RED,"white",59)
else: TC=tcard(960,540);QC=np.array((lambda im:(ImageDraw.Draw(im).text((W/2,75),"રાજકોટનો પૂરો વીડિયો જુઓ",font=F(82),fill=RED,anchor="mm",stroke_width=12,stroke_fill="white"),im)[1])(Image.new("RGBA",(W,150))));PL=box("YouTube પર: ભારત સેતુ ન્યૂઝ",F(62,0),124,RED,"white",62)
def bez(p,n=60): u=np.linspace(0,1,n)[:,None];p=np.float32(p);return (1-u)**3*p[0]+3*(1-u)**2*u*p[1]+3*(1-u)*u*u*p[2]+u**3*p[3]
def arrow(fr,q,dx):
    P=bez([(800,1271),(1090,1290),(1080,1560),(660,1590)]);P=P[:max(2,int(len(P)*q))]+[dx,0];e=P[-1];v=e-P[-2] if len(P)<8 else e-P[-7];v=v/np.linalg.norm(v);n=np.float32([-v[1],v[0]]);tip=e+v*62
    for c,lw,g in(((255,255,255),46,13),((28,14,178),26,0)):
        cv2.polylines(fr,[np.int32(P)],False,c,lw,cv2.LINE_AA);T3=np.int32([tip+v*g*1.6,e+n*(56+g*1.4)-v*g,e-n*(56+g*1.4)-v*g]);cv2.fillPoly(fr,[T3],c,cv2.LINE_AA)
BG=None
def endf(t):
    global BG
    if BG is None:
        f=list(frames("a.mp4",91.5,1))[0];BG=blurbg(f,.45)
        if not YT: BG=cv2.addWeighted(blurbg(f,1.),.45,np.full((H,W,3),255,np.uint8),.55,0)
    fr=BG.copy();T.logo(fr,t);T.blit(fr,PT,10,180);i=ease(t/.35);pb_=PB[int(round(6+6*np.sin(t*2*np.pi*1.1)))];j=ease((t-.3)/.3)
    if YT:
        T.blit(fr,QC,(W-QC.shape[1])//2,500,i);T.blit(fr,TC,(W-TC.shape[1])//2,687+(1-i)*160,i);T.blit(fr,pb_,540-pb_.shape[1]//2,958-pb_.shape[0]//2,ease((t-.25)/.25))
        if t>.7: arrow(fr,ease((t-.7)/.5),12*np.sin(t*2*np.pi*1.4))
        T.blit(fr,PL,(W-PL.shape[1])//2-40,1182+(1-j)*60,j)
    else:
        T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.blit(fr,QC,0,500,i);T.blit(fr,TC,(W-TC.shape[1])//2,630+(1-i)*160,i);T.blit(fr,pb_,540-pb_.shape[1]//2,948-pb_.shape[0]//2,ease((t-.25)/.25));T.blit(fr,PL,(W-PL.shape[1])//2,1270+(1-j)*60,j);T.blit(fr,RP,(W-RP.shape[1])//2,1450,ease((t-.45)/.3))
    return fr
def draw(fr,part,t):
    T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,t);T.blit(fr,PT,10,180);T.watermark(fr,t);T.cards(fr,CD,t);i=ease((t-4.4)/.35);T.blit(fr,RP,(W-RP.shape[1])//2-(1-i)*900,1590,i)
if ST_T:
    o=[]
    for x in ST_T:
        if x>=qE: o.append(endf(x-qE));continue
        for s in SG:
            if s[3]<=x<s[4]: break
        tc=s[1]+(x-s[3])*s[2];f=list(frames(CL[s[0]],tc,1))[-1];fr=raw(s[0],f,tc,x,s,False);draw(fr,"C",x);o.append(fr)
    cv2.imwrite(f"st10{VAR}.jpg",np.hstack([cv2.resize(x,(W//4,H//4),interpolation=cv2.INTER_AREA) for x in o]));sys.exit()
M=np.zeros((int(TOT*SR),2),np.float32)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vs=lambda a,b:fade(VO[int(a*SR):int(b*SR)])
put(vs(0,4.17),0);put(vs(4.42,8.85),4.15);put(vs(8.97,10.72),8.56);put(vs(81.52,84.81) if YT else vs(10.85,12.2),qE+.12)
put(fade(bed(TOT,.05),.1,.3),0);put(S_["stamp"],0,.9)
for a,_,_ in CD[1:]: put(S_["whoosh"],a,.7);put(S_["ding"],a+.28,.7)
put(S_["whoosh"],qE);put(S_["stamp"],qE+.3,.8);put(S_["ding"],qE+1.2,.9);put(S_["ding"],qE+2.0,.6)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mixS{VAR}.wav"],input=M.tobytes())
out="2_YouTube_Short_Rajkot_VYO_Katha_9x16.mp4" if YT else "3_Instagram_Rajkot_VYO_Katha_9x16.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mixS{VAR}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SG,"C",w)
for i in range(int(round(TOT*30))-int(round(qE*30))): w(endf(i/30))
e.stdin.close();e.wait();print(out,TOT)
