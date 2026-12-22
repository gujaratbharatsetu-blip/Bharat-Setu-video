# highlight-only YouTube Short: hook -> bite cut -> question -> "watch the full video" card
import sys;ST_T=[float(x) for x in sys.argv[1:]];sys.argv=["x","916"]
exec(open("build.py").read().split("if STILL:")[0])
S_=sfx();VO=load("voice.wav")
B0,B1_=46.98,51.12
P=[("v",0,8.80),("b",B0,B1_),("v",53.1,55.62),("v",59.93,63.85)]
T0=[0]
for k,a,b in P: T0.append(T0[-1]+b-a)
hE,bE,xE,qE=T0[1:];EL=4.1;TOT=qE+EL
SG=seq([("833",.1,2.85,2.2),("826",0,2.05,1.7),("827",0,2.4,1.6),("842",0,2.9,1.5),("830",0,2.9,1.5)],0,hE)+[("bite",B0,1,hE,bE)]+seq([("825",0,3.6,1)],bE,xE)+seq([("838",0,2.9,1.1),("839",0,2.05,1)],xE,qE)
CD=[(0,4.45,C("કેસરી ખેસ, હાથમાં માઈક!",[("જાફરાબાદનો ",1),("ટાઉનહોલ",0)])),(4.5,7.3,C("મોટું હોમવર્ક!",[("ભાજપના ",1),("કાર્યકરોને",0)])),(7.35,hE,C("શું કરવાનું છે?",[("કાર્યકરોને ",0),("શું કહેવાયું?",1)])),
(hE+.15,bE-.05,C("ભરતભાઈ મેર",[("ઉપપ્રમુખ, ",1),("પ્રદેશ બક્ષીપંચ મોરચો",0)],"બાઈટ")),(bE+.05,xE,C("ખરી પરીક્ષા હવે!",[("લોકો ",0),("વચ્ચે",1)])),(xE+.05,qE,C("યોજના પહોંચી?",[("કે ફક્ત ",0),("તેની વાત?",1)]))]
def mk():
    im=Image.new("RGBA",(W,H));d=ImageDraw.Draw(im)
    f=F(128);d.text((W/2,530),"પૂરો વીડિયો જુઓ",font=f,fill=RED,anchor="mm",stroke_width=12,stroke_fill="white")
    w,h=960,540;x,y=60,640;p=30;im.alpha_composite(shadowed(w+16,h+16,40,24,170,18),(x-48,y-48));d=ImageDraw.Draw(im);d.rounded_rectangle((x-8,y-8,x+w+8,y+h+8),24,fill="white")
    t=Image.open("BharatSetu_Jafrabad_thumbnail_16x9.jpg").convert("RGB").resize((w,h),Image.LANCZOS);m=Image.new("L",(w,h));ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),18,fill=255);im.paste(t,(x,y),m)
    return np.array(im)
EN=mk()
def pill():
    f=F(62,0);t="નીચે આપેલી લિંક પર ક્લિક કરો";w=int(tl(t,f))+100;im=shadowed(w,124,30,62,130,12);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,154),62,fill=RED);d.text((30+w/2,94),t,font=f,fill="white",anchor="mm");return np.array(im)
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
        f=list(frames("raw/826.mp4",1.,1))[0];q=T.fit(f,.5,.42,1.1);k=cv2.resize(q,(135,240),interpolation=cv2.INTER_AREA);BG=cv2.addWeighted(cv2.resize(cv2.GaussianBlur(k,(0,0),5),(W,H),interpolation=cv2.INTER_CUBIC),.45,np.full((H,W,3),255,np.uint8),.55,0)
    fr=BG.copy();T.blit(fr,T.ov,0,0);i=ease(t/.35);T.blit(fr,EN,0,(1-i)*160,i)
    r=PB[int(round(6+6*np.sin(t*2*np.pi*1.1)))];T.blit(fr,r,540-r.shape[1]//2,910-r.shape[0]//2,ease((t-.25)/.25))
    j=ease((t-.45)/.35);T.blit(fr,PL,(W-PL.shape[1])//2,1235+(1-j)*60,j)
    if t>.8:
        for n in(0,1): T.blit(fr,CH,(W-150)//2,1400+n*58+14*np.sin(t*2*np.pi*1.4),ease((t-.8)/.2)*(.55+.45*np.sin(t*2*np.pi*1.4-n*1.1)))
    return fr
def draw(fr,part,t):
    T.blit(fr,T.ov,0,0);T.watermark(fr,t);T.cards(fr,CD,t)
    if t>=xE: i=ease((t-xE)/.4);T.blit(fr,RP,16-(1-i)*560,200,i)
if ST_T:
    o=[]
    for x in ST_T:
        if x>=qE: o.append(endf(x-qE));continue
        for s in SG:
            if s[3]<=x<s[4]: break
        cl,ss,sp,t0,t1=s;tc=ss+(x-t0)*sp;f=list(frames(f"raw/{cl}.mp4",max(0,tc-.05),2))[-1];fr=raw(cl,f,tc,x,s,False);draw(fr,"C",x);o.append(fr)
    cv2.imwrite("sth.jpg",np.hstack([cv2.resize(x,(W//3,H//3),interpolation=cv2.INTER_AREA) for x in o]));sys.exit()
M=np.zeros((int(TOT*SR),2),np.float32)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
for (k,a,b),t in zip(P,T0):
    if k=="v": put(fade(VO[int(a*SR):int(b*SR)]),t)
    else: put(fade(load("raw/bite.mp4",BITE[0]-1,BITE[1]+.5,BITE_AF)[int((a-BITE[0]+1)*SR):int((b-BITE[0]+1)*SR)],.03,.08),t)
put(fade(VO[int(8.88*SR):int(10.12*SR)]),qE+.3)
put(fade(bed(TOT,.05),.1,.3),0);put(S_["stamp"],0,.9)
for a,_,_ in CD[1:]: put(S_["whoosh"],a,.7);put(S_["ding"],a+.28,.7)
put(S_["whoosh"],qE);put(S_["stamp"],qE+.3,.8);put(S_["ding"],qE+1.75,.9);put(S_["ding"],qE+2.4,.6)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mixS.wav"],input=M.tobytes())
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-i","mixS.wav","-c:v","libx264","-preset","veryfast","-crf","19","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","BharatSetu_Jafrabad_Highlight_Short.mp4"],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(fr.tobytes());play(SG,"C",w)
for i in range(int(round(TOT*30))-int(round(qE*30))): w(endf(i/30))
e.stdin.close();e.wait();print(TOT,qE)
