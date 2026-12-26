import sys;VAR=sys.argv[1];ST_T=[float(x) for x in sys.argv[2:]];sys.argv=["x","916"]
exec(open("build.py").read().split("def audio():")[0])
YT=VAR=="yt";S_=sfx();VO=load("voice.wav");qE=7.5 if YT else 8.9;EL=4.0 if YT else 2.9;TOT=qE+EL
SG=[("street",0,1.38,None,(.5,.60,1.),(.60,.57,1.2)),("street",1.38,2.3,None,(.5,.30,1.),(.5,.34,1.06)),("water",2.3,4.85,None,(.5,.42,1.),(.62,.53,1.45)),("pull",4.85,7.5,None,(.5,.22,1.12),(.40,.62,1.12))]+([] if YT else [("warn",7.5,qE,None,(.45,.5,1.),(.48,.55,1.25))])
CD=[(0,1.3,LA[0][2]),(1.42,2.25,LA[1][2]),(2.38,4.8,LA[2][2]),(4.95,7.45 if not YT else qE+.3,LA[3][2])]+([] if YT else [(7.6,qE+.3,C("એ બેનું થયું શું?",[("જવાબ ",0),("પૂરા વીડિયોમાં",1)]))])
def plate():
    f=F(160);g=F(52,0);a,b="લીલીયા","જિ. અમરેલી";w=int(max(tl(a,f),tl(b,g)))+70;h=250;im=shadowed(w,h,30,24);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),24,fill="white");d.rounded_rectangle((30,30,48,30+h),9,fill=RED);d.text((36+w/2,130),a,font=f,fill=RED,anchor="mm");d.text((36+w/2,238),b,font=g,fill=DK,anchor="mm");return np.array(im)
PT=plate();RP=np.array(rep(.95))
def shape(w,h,fn):
    k=3;im=Image.new("RGBA",(w*k,h*k));fn(ImageDraw.Draw(im),k);return np.array(im.resize((w,h),Image.LANCZOS))
def pb(r): return shape(2*r+8,2*r+8,lambda d,k:(d.ellipse((0,0,(2*r+8)*k-1,(2*r+8)*k-1),fill="white"),d.ellipse((6*k,6*k,(2*r+2)*k,(2*r+2)*k),fill=RED),d.polygon([((r+4-r*.28)*k,(r+4-r*.48)*k),((r+4-r*.28)*k,(r+4+r*.48)*k),((r+4+r*.52)*k,(r+4)*k)],fill="white")))
PBT=[pb(r) for r in range(68,81)]
TH=Image.open("1_YouTube_Long_Thumbnail_Liliya_Khado.jpg").convert("RGB")
def tcard(w,h):
    im=shadowed(w+16,h+16,40,24,170,18);d=ImageDraw.Draw(im);d.rounded_rectangle((40,40,56+w,56+h),24,fill="white");m=Image.new("L",(w,h));ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),18,fill=255);im.paste(TH.resize((w,h),Image.LANCZOS),(48,48),m);return np.array(im)
def bx(t,f,h,bg,fg,r): w=int(tl(t,f))+100;im=shadowed(w,h,30,r,130,12);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),r,fill=bg);d.text((30+w/2,34+h/2),t,font=f,fill=fg,anchor="mm");return np.array(im)
if YT: TC=tcard(792,446);QC=bx("બંનેનું શું થયું?",F(100),170,"white",RED,24);PL=bx("જવાબ અહીં છે, દબાવો!",F(62,0),118,RED,"white",59)
else: TC=tcard(960,540);QC=np.array((lambda im:(ImageDraw.Draw(im).text((W/2,75),"લીલીયાનો પૂરો વીડિયો જુઓ",font=F(82),fill=RED,anchor="mm",stroke_width=12,stroke_fill="white"),im)[1])(Image.new("RGBA",(W,150))));PL=bx("YouTube પર: ભારત સેતુ ન્યૂઝ",F(62,0),124,RED,"white",62)
def bez(p,n=60): u=np.linspace(0,1,n)[:,None];p=np.float32(p);return (1-u)**3*p[0]+3*(1-u)**2*u*p[1]+3*(1-u)*u*u*p[2]+u**3*p[3]
def arrow(fr,q,dx):
    P=bez([(840,1271),(1090,1290),(1080,1560),(660,1590)]);P=P[:max(2,int(len(P)*q))]+[dx,0];e=P[-1];v=e-P[-2] if len(P)<8 else e-P[-7];v=v/np.linalg.norm(v);n=np.float32([-v[1],v[0]]);tip=e+v*62
    for c,lw,g in(((255,255,255),46,13),((28,14,178),26,0)):
        cv2.polylines(fr,[np.int32(P)],False,c,lw,cv2.LINE_AA);cv2.fillPoly(fr,[np.int32([tip+v*g*1.6,e+n*(56+g*1.4)-v*g,e-n*(56+g*1.4)-v*g])],c,cv2.LINE_AA)
def lf(fr): T.blit(fr,T.ov[:H-T.bh-10],0,0)
b_=cv2.resize(cv2.GaussianBlur(cv2.resize(T.fit(PH["water"],.5,.5),(135,240),interpolation=cv2.INTER_AREA),(0,0),6),(W,H),interpolation=cv2.INTER_CUBIC)
BG=cv2.convertScaleAbs(b_,alpha=.45) if YT else cv2.addWeighted(b_,.45,np.full((H,W,3),255,np.uint8),.55,0)
def endf(t):
    fr=BG.copy();lf(fr);T.blit(fr,PT,10,180);i=ease(t/.35);p=PBT[int(round(6+6*np.sin(t*2*np.pi*1.1)))];j=ease((t-.3)/.3)
    if YT:
        T.blit(fr,QC,(W-QC.shape[1])//2,500,i);T.blit(fr,TC,(W-TC.shape[1])//2,687+(1-i)*160,i);T.blit(fr,p,540-p.shape[1]//2,958-p.shape[0]//2,ease((t-.25)/.25))
        if t>.7: arrow(fr,ease((t-.7)/.5),12*np.sin(t*2*np.pi*1.4))
        T.blit(fr,PL,(W-PL.shape[1])//2-40,1182+(1-j)*60,j)
    else:
        T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.blit(fr,QC,0,500,i);T.blit(fr,TC,(W-TC.shape[1])//2,630+(1-i)*160,i);T.blit(fr,p,540-p.shape[1]//2,948-p.shape[0]//2,ease((t-.25)/.25));T.blit(fr,PL,(W-PL.shape[1])//2,1270+(1-j)*60,j);T.blit(fr,RP,(W-RP.shape[1])//2,1450,ease((t-.45)/.3))
    return fr
def draw(fr,part,t,s):
    T.blit(fr,T.ov,0,0);T.blit(fr,PT,10,180);T.watermark(fr,t);T.cards(fr,CD,t);i=ease((t-3.2)/.35);T.blit(fr,RP,(W-RP.shape[1])//2-(1-i)*900,1590,i)
if ST_T:
    o=[]
    for x in ST_T:
        if x>=qE: o.append(endf(x-qE));continue
        s=[s for s in SG if s[1]<=x<s[2]][0];fr=raw(s,None,x,False);draw(fr,"C",x,s);o.append(fr)
    cv2.imwrite(f"st10{VAR}.jpg",np.hstack([cv2.resize(x,(W//3,H//3),interpolation=cv2.INTER_AREA) for x in o]));sys.exit()
M=np.zeros((int(TOT*SR),2),np.float32)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
vs=lambda a,b:fade(VO[int(a*SR):int(b*SR)])
put(vs(0,7.45 if YT else 8.85),0);put(vs(79.62,83.42) if YT else vs(9.0,10.12),qE+.08)
put(fade(load("raw/inc.mp4",35,45,"highpass=f=120,loudnorm=I=-26:TP=-4")[:int(qE*SR)],.02,.4),0,.4)
put(fade(bed(TOT,.05),.1,.3),0);put(S_["stamp"],0,1.)
for a,_,_ in CD[1:]: put(S_["whoosh"],a,.7);put(S_["ding"],a+.28,.6)
put(S_["whoosh"],qE);put(S_["stamp"],qE+.3,.8);put(S_["ding"],qE+1.2,.9);put(S_["ding"],qE+2.0,.6);put(S_["whoosh"],3.2,.5)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mixS{VAR}.wav"],input=M.tobytes())
out="2_YouTube_Short_Liliya_Khado_9x16.mp4" if YT else "3_Instagram_Liliya_Khado_9x16.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mixS{VAR}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SG,"C",w)
for i in range(int(round(TOT*30))-int(round(qE*30))): w(endf(i/30))
e.stdin.close();e.wait();print(out,TOT)
