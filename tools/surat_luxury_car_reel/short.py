import sys,os
from sc import *
VAR=sys.argv[1];ST=[float(x) for x in sys.argv[2:]];YT=VAR=="yt";V=True;T=Theme(V,"મોટા વરાછા, સુરત");W,H=T.W,T.H;C_=T.card
N="Surat_Luxury_Car_Reel";LO=f"1_YouTube_Long_{N}_16x9.mp4";AL,IN,V0=11.2,4.3,11.5
A=8.5;CA=AL+IN+(43.0-V0);CLN=2.6;QE=A+CLN;cta=load(R+"assets/brand/"+("cta_youtube" if YT else "cta_instagram")+".wav");EL=1.25+len(cta)/SR+.35;TOT=QE+EL
SG=[("q",0,.9,0,2.2,1.0,.5,.5),("p",1.5,.9,2.2,4.25,1.0,.5,.5),("s",0,.9,4.25,6.4,1.0,.5,.5),("f",0,.9,6.4,A,1.0,.5,.5)]
CD=[(0,4.1,C_("રસ્તો જાણે બાપાનો!",[("લક્ઝરી કારનો ",0),("કાફલો, કાળા કાચ",1)])),(4.35,A,C_("નબીરાઓએ રીલ બનાવી",[("છેલ્લો સીન ",0),("પોલીસે શૂટ કર્યો!",1)]))]
def plate():
    a,b="મોટા વરાછા","સુરત શહેર | ઉત્રાણ પોલીસ";w,h=715,240;f=F(150);g=F(56,0)
    while tl(a,f)>w-60: f=F(f.size-2)
    while tl(b,g)>w-60: g=F(g.size-2,0)
    im=shadowed(w,h,30,24);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),24,fill="white");d.rounded_rectangle((30,30,48,30+h),9,fill=RED);d.text((30+w/2+6,30+95),a,font=f,fill=RED,anchor="mm");d.text((30+w/2+6,30+193),b,font=g,fill=DK,anchor="mm");return np.array(im)
PT=plate()
def shape(w,h,fn):
    k=3;im=Image.new("RGBA",(w*k,h*k));fn(ImageDraw.Draw(im),k);return np.array(im.resize((w,h),Image.LANCZOS))
pb=lambda r:shape(2*r+8,2*r+8,lambda d,k:(d.ellipse((0,0,(2*r+8)*k-1,(2*r+8)*k-1),fill="white"),d.ellipse((6*k,6*k,(2*r+2)*k,(2*r+2)*k),fill=RED),d.polygon([((r+4-r*.28)*k,(r+4-r*.48)*k),((r+4-r*.28)*k,(r+4+r*.48)*k),((r+4+r*.52)*k,(r+4)*k)],fill="white")))
PB=[pb(r) for r in range(62,75)]
def pill(t,h=118,z=66,fg="white",bg=RED):
    f=F(z);w=int(tl(t,f))+100;im=shadowed(w,h,30,h//2,150,12);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),h//2,fill=bg);d.text((30+w/2,30+h/2+3),t,font=f,fill=fg,anchor="mm");return np.array(im)
def board(t,z=104,h=170):
    f=F(z);w=min(1000,int(tl(t,f))+90)
    while tl(t,f)>w-60: f=F(f.size-2)
    im=shadowed(w,h,30,24);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),24,fill="white");d.rounded_rectangle((30,30,48,30+h),9,fill=RED);d.text((30+w/2+6,30+h/2+3),t,font=f,fill=RED,anchor="mm");return np.array(im)
def thumb(w,h):
    im=shadowed(w+16,h+16,40,24,190,18);d=ImageDraw.Draw(im);d.rounded_rectangle((40,40,40+w+16,40+h+16),24,fill="white");t=Image.open(f"1_YouTube_Long_{N}_Thumbnail.jpg").convert("RGB").resize((w,h),Image.LANCZOS);m=Image.new("L",(w,h));ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),18,fill=255);im.paste(t,(48,48),m);return np.array(im)
TH=thumb(791,445);QB=board("એ સીનમાં શું થયું?");LB=pill("પૂરા વિડિયોની ઝલક",92,50,DK,"white")
PL=pill("નીચેની લિંક પર ક્લિક કરો") if YT else pill("લિંક બાયોમાં છે",124,80);BIO=pill("ક્લિક કરો અને જુઓ પૂરો અહેવાલ",100,50,DK,"white")
def bez(p,n=60): t=np.linspace(0,1,n)[:,None];a,b,c,d=[np.array(q,np.float32) for q in p];return (1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*d
PTS=bez([(905,1300),(1075,1375),(1030,1575),(690,1597)])
def arrow(fr,p,dx):
    n=max(2,int(len(PTS)*p));L=PTS[:n]+np.array([dx,0],np.float32);e=L[-1];v=L[-1]-L[-min(6,n)];v/=max(1e-3,np.linalg.norm(v));q=np.array([-v[1],v[0]])
    for lw,g,c in((50,16,(255,255,255)),(28,0,(28,14,205))):
        cv2.polylines(fr,[(L*16).astype(np.int32)],False,c,lw,cv2.LINE_AA,4);tri=np.array([e+v*92+v*g*1.6,e-v*8-v*g*.6+q*(58+g*1.3),e-v*8-v*g*.6-q*(58+g*1.3)]);cv2.fillPoly(fr,[(tri*16).astype(np.int32)],c,cv2.LINE_AA,4)
BG=cv2.convertScaleAbs(cv2.GaussianBlur(crop(one("q",1),W,H,1.3,.5,.5),(0,0),26),alpha=.42)
def raw(cl,f,tc,t,s,part):
    u=t-s[3];fr=sharp(crop(f,W,H,s[5]*(1+.06*u/(s[4]-s[3])),s[6],s[7]));return cv2.addWeighted(fr,.8,cv2.cvtColor(cv2.cvtColor(fr,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.2,0)
def draw(fr,part,t): T.blit(fr,T.ov,0,0);T.blit(fr,PT,-6,170);T.cards(fr,CD,t)
def top(fr):
    q=T.ov.copy()
    if YT: q[H-T.bh:]=0
    T.blit(fr,q,0,0);T.blit(fr,PT,-6,170)
def clipf(c,t):
    fr=BG.copy();top(fr);h=608;b=cv2.resize(c,(W,h),interpolation=cv2.INTER_AREA);b[:150,820:]=cv2.GaussianBlur(b[:150,820:],(0,0),18);fr[592:1216]=255;fr[600:600+h]=b;T.blit(fr,LB,(W-LB.shape[1])//2,1200,ease(t/.25));return fr
def endf(t):
    fr=BG.copy();top(fr);i=ease(t/.3);T.blit(fr,QB,(W-QB.shape[1])//2,500-(1-i)*80,i);T.blit(fr,TH,(W-TH.shape[1])//2,690+(1-i)*160,i)
    r=PB[int(round(6+6*np.sin(t*2*np.pi*1.1)))];T.blit(fr,r,540-r.shape[1]//2,690+TH.shape[0]//2-r.shape[0]//2,ease((t-.2)/.25));j=ease((t-1.15)/.3);T.blit(fr,PL,(W-PL.shape[1])//2,1182+(1-j)*60,j)
    if YT:
        if t>1.4: arrow(fr,ease((t-1.4)/.45),12*math.sin((t-1.85)*2*math.pi*1.5) if t>1.85 else 0)
    else: T.blit(fr,BIO,(W-BIO.shape[1])//2,1345,ease((t-1.6)/.3))
    return fr
if ST:
    o=[]
    for x in ST:
        if x>=QE: o.append(endf(x-QE));continue
        if x>=A: o.append(clipf(next(frames(LO,CA+x-A,1)),x-A));continue
        s=[s for s in SG if s[3]<=x<s[4]][0];tc=s[1]+(x-s[3])*s[2];fr=raw(s[0],one(s[0],tc),tc,x,s,"C");draw(fr,"C",x);o.append(fr)
    cv2.imwrite(f"sh_{VAR}.jpg",np.hstack([cv2.resize(x,(432,768),interpolation=cv2.INTER_AREA) for x in o]));sys.exit()
M=np.zeros((int(TOT*SR),2),np.float32);S=sfx();VO=load("voice.wav")
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vs=lambda a,b:fade(VO[int(a*SR):int(b*SR)]);r=lambda x:np.sqrt((x**2).mean())
put(vs(0,8.45),0);put(vs(43.0,45.55),A+.03);q0=vs(8.68,9.75);put(q0,QE+.08);put(cta,QE+1.25,r(q0)/r(cta))
put(fade(bed(TOT,.05),.1,.3),0);put(S["stamp"],0,.9);put(S["whoosh"],4.35,.7);put(S["ding"],4.63,.7);put(S["whoosh"],A,.8);put(S["whoosh"],QE);put(S["stamp"],QE+.3,.7);put(S["ding"],QE+1.45,.9)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix_{VAR}.wav"],input=M.tobytes())
out=(f"2_YouTube_Short_{N}_9x16.mp4" if YT else f"3_Instagram_{N}_9x16.mp4")
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{VAR}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","8M","-bufsize","16M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SG,draw,raw,w,"C")
for i,f in enumerate(frames(LO,CA,round(QE*30)-round(A*30))): w(clipf(f,i/30))
for i in range(round(TOT*30)-round(QE*30)): w(endf(i/30))
e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,round(TOT,2))
