# highlight-only YouTube Short: hook -> bite cut -> question -> "watch the full video" card
import sys;VAR=sys.argv[1];ST_T=[float(x) for x in sys.argv[2:]];sys.argv=["x","916"]
exec(open("build.py").read().split("if STILL:")[0])
_raw=raw
def raw(cl,f,tc,t,s,mute):
    fr=_raw(cl,f,tc,t,s,mute)
    return cv2.copyMakeBorder(fr,190,0,0,0,cv2.BORDER_REFLECT_101)[:H].copy() if cl=="8332" else fr
S_=sfx();VO=load("voice.wav")
qE=9.0;EL=2.5;TOT=qE+EL
SG=SA[:4]+[("8333",.2,.9,7.3,qE)]
CD=LA[:4]+[(7.45,qE+.3,C("કેટલી ગંભીર ઈજા?",[("જવાબ ",0),("પૂરા વીડિયોમાં",1)]))]
def mk():
    im=Image.new("RGBA",(W,H));d=ImageDraw.Draw(im)
    f=F(92);d.text((W/2,560),"જેતપુરનો પૂરો વીડિયો જુઓ",font=f,fill=RED,anchor="mm",stroke_width=12,stroke_fill="white")
    w,h=960,540;x,y=60,640;p=30;im.alpha_composite(shadowed(w+16,h+16,40,24,170,18),(x-48,y-48));d=ImageDraw.Draw(im);d.rounded_rectangle((x-8,y-8,x+w+8,y+h+8),24,fill="white")
    t=Image.open("endthumb.jpg").convert("RGB").resize((w,h),Image.LANCZOS);m=Image.new("L",(w,h));ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),18,fill=255);im.paste(t,(x,y),m)
    return np.array(im)
EN=mk()
def pill():
    f=F(62,0);t="YouTube પર: ભારત સેતુ ન્યૂઝ";w=int(tl(t,f))+100;im=shadowed(w,124,30,62,130,12);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,154),62,fill=RED);d.text((30+w/2,94),t,font=f,fill="white",anchor="mm");return np.array(im)
def head():
    im=Image.new("RGBA",(W,H));im.alpha_composite(shadowed(640,250,30),(0,170));d=ImageDraw.Draw(im);d.rounded_rectangle((30,200,670,450),22,fill="white");d.rounded_rectangle((30,200,50,450),9,fill=RED)
    d.text((360,295),"જેતપુર",font=F(168),fill=RED,anchor="mm");d.text((360,410),"બાપુની વાડી, જિલ્લો રાજકોટ",font=F(46,0),fill=GR,anchor="mm");return np.array(im)
HD=head()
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
        f=list(frames("raw/8332.mp4",4,1))[0];q=T.fit(f,.4,.5,1.0);k=cv2.resize(q,(135,240),interpolation=cv2.INTER_AREA);BG=cv2.addWeighted(cv2.resize(cv2.GaussianBlur(k,(0,0),5),(W,H),interpolation=cv2.INTER_CUBIC),.45,np.full((H,W,3),255,np.uint8),.55,0)
    fr=BG.copy();T.blit(fr,T.ov,0,0);T.blit(fr,HD,0,0);i=ease(t/.35);T.blit(fr,EN,0,(1-i)*160,i)
    r=PB[int(round(6+6*np.sin(t*2*np.pi*1.1)))];T.blit(fr,r,540-r.shape[1]//2,910-r.shape[0]//2,ease((t-.25)/.25))
    j=ease((t-.3)/.3);T.blit(fr,PL,(W-PL.shape[1])//2,1235+(1-j)*60,j)
    if t>.6:
        for n in(0,1): T.blit(fr,CH,(W-150)//2,1400+n*58+14*np.sin(t*2*np.pi*1.4),ease((t-.6)/.2)*(.55+.45*np.sin(t*2*np.pi*1.4-n*1.1)))
    return fr
def draw(fr,part,t):
    T.blit(fr,T.ov,0,0);T.blit(fr,HD,0,0);T.cards(fr,CD,t)
if ST_T:
    o=[]
    for x in ST_T:
        if x>=qE: o.append(endf(x-qE));continue
        for s in SG:
            if s[3]<=x<s[4]: break
        cl,ss,sp,t0,t1=s;tc=ss+(x-t0)*sp;f=None if cl in GFX else list(frames(f"raw/{cl[:4]}.mp4",max(0,tc-.05),2))[-1];fr=raw(cl,f,tc,x,s,False);draw(fr,"C",x);o.append(fr)
    cv2.imwrite(f"st10{VAR}.jpg",np.hstack([cv2.resize(x,(W//3,H//3),interpolation=cv2.INTER_AREA) for x in o]));sys.exit()
M=np.zeros((int(TOT*SR),2),np.float32)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
put(fade(VO[0:int(8.98*SR)]),0);put(fade(VO[int(9.06*SR):int(10.55*SR)]),qE+.12)
put(fade(bed(TOT,.05),.1,.3),0);put(S_["stamp"],0,.9);put(fade(load('raw/8335.mp4',0,8.0,'highpass=f=120,loudnorm=I=-24:TP=-3'),.15,.4),0,.12)
for a,_,_ in CD[1:]: put(S_["whoosh"],a,.7);put(S_["ding"],a+.28,.7)
put(S_["whoosh"],qE);put(S_["stamp"],qE+.3,.8);put(S_["ding"],qE+1.5,.9);put(S_["ding"],qE+2.1,.6)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mixS{VAR}.wav"],input=M.tobytes())
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mixS{VAR}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","2_YouTube_Short_Jetpur.mp4"],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(fr.tobytes());play(SG,"C",w)
for i in range(int(round(TOT*30))-int(round(qE*30))): w(endf(i/30))
e.stdin.close();e.wait();print(TOT,qE)
