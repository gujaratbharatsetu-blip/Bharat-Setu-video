import sys,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
FMT=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=FMT=="916"
W,H=(1080,1920) if V else (1920,1080);FPS=30;SR=44100
SRC="/mnt/user-data/uploads/7b78abc5-1000305690.mp4";R="/home/claude/repo/"
RED=(178,14,28);GR=(75,75,82)
def F(s,b=1): return ImageFont.truetype(R+"tools/fonts/"+("NotoGuj900" if b else "Hind700")+".ttf",s,layout_engine=ImageFont.Layout.RAQM)
HOOK=6.6;BODY=[(3.5,16.0),(50.0,56.2),(75.0,85.8),(112.0,119.4)];BL=sum(b-a for a,b in BODY);END=5.3
kx=[(3.5,640),(4,700),(4.5,650),(5,680),(5.5,760),(6,780),(6.5,720),(7,680),(7.5,690),(8,780),(8.5,800),(9,800),(9.5,840),(10,940),(10.5,900),(11,920),(11.5,800),(13,760),(15,760),(16,690),
(41,670),(41.3,672),(42,768),(42.8,784),(43.5,720),(44.3,610),(45,720),(45.8,800),(46.5,770),(47.3,780),(47.8,650),(50,800),(50.3,880),(51,900),(51.8,850),(52.6,780),(53.3,800),(54,770),(55,740),(56,890),(56.3,900),
(75,640),(76,770),(77,770),(78,680),(79,810),(80,700),(81,725),(82,660),(83,830),(84,770),(85,640),(86,560),(112,840),(120,840)]
KT,KX=zip(*kx)
def cx(t): return np.mean([np.interp(t+d,KT,KX) for d in (-.3,-.15,0,.15,.3)])
def card(l1,segs):
  f1=F(132 if V else 92);f2=F(54 if V else 42,0);d=ImageDraw.Draw(Image.new("L",(1,1)))
  mw=(W-150) if V else 1150
  while d.textlength(l1,f1)>mw: f1=F(f1.size-4)
  while sum(d.textlength(p,f2) for p,_ in segs)>mw: f2=F(f2.size-2,0)
  w=int(max(d.textlength(l1,f1),sum(d.textlength(p,f2) for p,_ in segs)))+90;h=int(f1.size*1.42+f2.size*1.75)
  p=30;im=Image.new("RGBA",(w+2*p,h+2*p));s=Image.new("RGBA",im.size);ImageDraw.Draw(s).rounded_rectangle((p,p+8,p+w,p+h+8),22,fill=(0,0,0,150));im=s.filter(ImageFilter.GaussianBlur(12))
  d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),22,fill="white");d.rounded_rectangle((p,p,p+20,p+h),9,fill=RED)
  d.text((p+w/2+8,p+f1.size*.76),l1,font=f1,fill=RED,anchor="mm")
  x=p+w/2+8-sum(d.textlength(q,f2) for q,_ in segs)/2
  for q,c in segs: d.text((x,p+h-f2.size*.95),q,font=f2,fill=RED if c else GR,anchor="lm");x+=d.textlength(q,f2)
  return np.array(im)
def blit(fr,a,x,y,op=1.):
  x,y=int(x),int(y);h,w=a.shape[:2];x0,y0=max(0,x),max(0,y);x1,y1=min(W,x+w),min(H,y+h)
  if x1<=x0 or y1<=y0:return
  s=a[y0-y:y1-y,x0-x:x1-x];al=(s[...,3:].astype(np.float32)/255)*op;q=fr[y0:y1,x0:x1];q[:]=(q*(1-al)+s[...,2::-1]*al).astype(np.uint8)
A=[(.0,3.4,card("પ્રમુખ ગરમ!",[("ઉપલેટામાં ",0),("ફાયર વાહનો",1),(" પર સવાલ",0)])),
(3.5,HOOK+1,card("એવું શું પૂછ્યું?",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
C=[(.4,5.8,card("વાહનો બંધ કેમ?",[("પત્રકારોનો સવાલ: ",0),("ફાયર વિભાગ",1),(" વિશે",0)])),
(6.2,12.0,card("વર્ષાબેન ગજેરા",[("પ્રમુખ, ",1),("ઉપલેટા નગરપાલિકા",0)])),
(12.8,18.3,card("સવાલ પર બોલાચાલી!",[("ફાયર વાહનોના સવાલથી વિવાદ થયાનો ",0),("આક્ષેપ",1)])),
(19.0,24.2,card("કવરેજ માટે ન આવવું?",[("મીડિયાને આવું કહેવાયાની ",0),("ચર્ચા",1)])),
(24.6,29.3,card("કચેરીનો પારો ગરમ!",[("ફાયરનાં વાહનો ભલે ",0),("ઠંડાં પડ્યાં",1)])),
(29.8,33.0,card("આગ પાણીથી ઓલવાય",[("ગુસ્સાથી નહીં, ",1),("સાહેબ!",0)])),
(33.3,BL+1,card("ફરજ કે ગુનો?",[("જનતાના સવાલ પૂછવા એ... ",0),("કોમેન્ટમાં લખજો",1)]))]
# static overlay
ov=Image.new("RGBA",(W,H));d=ImageDraw.Draw(ov);lg=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");lg.thumbnail((280,212),Image.LANCZOS)
ly=200 if V else 0;lx=W-345
lx0,ly0=(W-lg.width-30,ly+(12 if V else 24))
am=Image.new("L",(W,H));am.paste(lg.getchannel("A"),(lx0,ly0))
sh=am.filter(ImageFilter.GaussianBlur(14)).point(lambda q:int(q*.6));ov.paste((0,0,0,255),(0,0),sh.convert("L")) if 0 else ov.alpha_composite(Image.merge("RGBA",(Image.new("L",(W,H),0),)*3+(sh,)))
ov.alpha_composite(lg,(lx0,ly0));d=ImageDraw.Draw(ov)
bh=90 if V else 64;fs=50 if V else 38;m=500 if V else 420
d.rectangle((0,H-bh,W,H),fill=RED);d.rectangle((0,H-bh,m,H),fill="white");d.rectangle((m+12,H-bh,m+20,H),fill="white")
d.text((m/2,H-bh/2+2),"ભારત સેતુ ન્યૂઝ",font=F(fs,0),fill=(50,50,60),anchor="mm");d.text(((W+m+20)/2,H-bh/2+2),"ઉપલેટા, જિ. રાજકોટ",font=F(fs-4,0),fill="white",anchor="mm")
ov=np.array(ov)
# moving watermark
def mkwm():
  f=F(40 if V else 38,0);t="ભારત સેતુ ન્યૂઝ";w=int(ImageDraw.Draw(Image.new("L",(1,1))).textlength(t,f))+40;im=Image.new("RGBA",(w,80))
  ImageDraw.Draw(im).text((w/2,42),t,font=f,fill=(0,0,0,170),anchor="mm");im=im.filter(ImageFilter.GaussianBlur(4))
  ImageDraw.Draw(im).text((w/2,40),t,font=f,fill="white",anchor="mm");return np.array(im)
WM=mkwm()
def wmk(fr,T):
  P=[(W-WM.shape[1]-40,620),(40,1000),(40,560),(W-WM.shape[1]-40,1040)] if V else [(60,300),(W-WM.shape[1]-60,560),(60,620),(W-WM.shape[1]-60,330)]
  k=T%5;x,y=P[int(T//5)%4];blit(fr,WM,x,y,.8*min(1,k/.4,(5-k)/.4))
# reporter card
def rep():
  a,b="અહેવાલ","નયન રાવરાણી";fa=F(40 if V else 34,0);fb=F(62 if V else 54);d=ImageDraw.Draw(Image.new("L",(1,1)));w=int(d.textlength(b,fb))+75;h=165 if V else 142;p=24
  im=Image.new("RGBA",(w+2*p,h+2*p));ImageDraw.Draw(im).rounded_rectangle((p,p+6,p+w,p+h+6),16,fill=(0,0,0,140));im=im.filter(ImageFilter.GaussianBlur(10));d=ImageDraw.Draw(im)
  d.rounded_rectangle((p,p,p+w,p+h),16,fill="white");d.rounded_rectangle((p,p,p+16,p+h),8,fill=RED)
  d.text((p+42,p+h*.27),a,font=fa,fill=RED,anchor="lm");d.text((p+42,p+h*.66),b,font=fb,fill=(45,45,52),anchor="lm");return np.array(im)
RP=rep()
def rpt(fr,t):
  a=29.8
  if t>=a: i=ease((t-a)/.4);blit(fr,RP,16-(1-i)*500,200 if V else 24,i)
# end card
ec=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(ec);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((760,580) if V else (560,425),Image.LANCZOS)
y=360 if V else 50;ec.paste(L,((W-L.width)//2,y),L);y+=L.height+(90 if V else 45)
d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(56 if V else 52,0),fill=GR,anchor="mm");y+=130 if V else 105
f=F(64 if V else 58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=d.textlength(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
y+=170 if V else 125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(46 if V else 42,0),fill=GR,anchor="mm");y+=80 if V else 68;d.text((W/2,y),"9326358974",font=F(76 if V else 64,0),fill=RED,anchor="mm")
d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);ec=np.array(ec)[...,::-1]
def ease(x): x=min(1,max(0,x));return 1-(1-x)**3
def cards(fr,L,t):
  for a,b,im in L:
    if a<=t<b:
      i=1 if a==0 else ease((t-a)/.35);o=ease((t-b+.25)/.25) if t>b-.25 else 0
      X=(W-im.shape[1])//2+(1-i)*W*.5-o*W*.4;Y=1190 if V else H-bh-im.shape[0]-22
      blit(fr,im,X,Y,min(i,1-o))
def frame(src,st,mute):
  if V:
    x=int(np.clip(cx(st)-202,0,1280-405));q=cv2.resize(src[:,x:x+405],(W,H),interpolation=cv2.INTER_CUBIC)
  else: q=cv2.resize(src,(W,H),interpolation=cv2.INTER_CUBIC)
  q=cv2.addWeighted(q,1.45,cv2.GaussianBlur(q,(0,0),3),-.45,0)
  if mute: q=cv2.addWeighted(q,.5,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.5,-6)
  return q
def rd(a,b):
  p=subprocess.Popen(["ffmpeg","-v","error","-ss",str(a),"-t",str(b-a),"-i",SRC,"-vf","fps=30","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE);n=int(round((b-a)*FPS));last=None
  for i in range(n):
    z=p.stdout.read(1280*720*3)
    if len(z)==1280*720*3: last=np.frombuffer(z,np.uint8).reshape(720,1280,3)
    yield a+i/FPS,last
  p.stdout.close();p.wait()
if STILL:
  o=[]
  for s in STILL:
    if s<HOOK: st=41+s;mu,Ls,t=1,A,s
    else:
      t=s-HOOK-4.3;Ls=C;mu=0;u=t
      for a,b in BODY:
        if u<b-a: st=a+u;break
        u-=b-a
      else: o.append(cv2.resize(ec,(W//3,H//3)));continue
    fr=frame(next(rd(st,st+.1))[1],st,mu);blit(fr,ov,0,0);wmk(fr,s);cards(fr,Ls,t);rpt(fr,t if s>HOOK else 0);o.append(cv2.resize(fr,(W//3,H//3),interpolation=cv2.INTER_AREA))
  cv2.imwrite(f"st{FMT}.jpg",np.vstack([np.hstack(o[i:i+(6 if V else 3)]) for i in range(0,len(o),6 if V else 3)]));sys.exit()
# audio
def load(p,a=None,b=None,af=None):
  c=["ffmpeg","-v","error"]+(["-ss",str(a),"-t",str(b-a)] if a is not None else [])+["-i",p]+(["-af",af] if af else [])+["-f","f32le","-ac","2","-ar",str(SR),"-"]
  return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
src=load("/home/claude/upl/clean.wav");T=HOOK+4.3+BL+END;M=np.zeros((int(T*SR)+SR,2),np.float32)
def put(x,t,g=1): s=int(t*SR);M[s:s+len(x)]+=x*g
def seg(a,b,t):
  x=src[int(a*SR):int(b*SR)].copy();n=int(.04*SR);x[:n]*=np.linspace(0,1,n)[:,None];x[-n:]*=np.linspace(1,0,n)[:,None];put(x,t)
rng=np.random.default_rng(7);n=int(.45*SR);z=rng.standard_normal(n);k=np.ones(40)/40;wh=np.convolve(z,k,"same")*np.sin(np.linspace(0,np.pi,n))**2;wh*=.2/abs(wh).max()
tt=np.arange(int(.6*SR))/SR;dg=(np.sin(2*np.pi*1320*tt)+.4*np.sin(2*np.pi*2640*tt))*np.exp(-tt*7)*.13
tt=np.arange(int(.4*SR))/SR;sp=np.sin(2*np.pi*65*tt)*np.exp(-tt*14)*.5
st2=lambda x:np.stack([x,x],1).astype(np.float32)
seg(41,41+HOOK,0);put(st2(sp),0);put(st2(wh),3.4);put(st2(dg),3.7)
t0=HOOK;put(load(R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4"),t0)
t0+=4.3;u=t0
for a,b in BODY: seg(a,b,u);u+=b-a
for i,(a,_,_) in enumerate(C): put(st2(wh),t0+a);put(st2(sp if i in(4,5) else dg),t0+a+.28)
put(st2(wh),t0+29.8);put(load(R+"assets/brand/closing_voice.wav"),u,1.9);put(st2(dg),u+1.2,.6)
N=int((T-t0)*SR);tm=np.arange(N)/SR;bed=sum(a*np.sin(2*np.pi*f*tm+i) for i,(f,a) in enumerate([(55,.5),(110,.35),(130.81,.2),(164.81,.2)]));ph=tm%(60/96);bed+=.6*np.sin(2*np.pi*50*ph)*np.exp(-ph*18);bed*=.05/abs(bed).max();put(st2(bed),t0)
M=M[:int(T*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","-ar","44100",f"mix{FMT}.wav"],input=M.tobytes())
out=f"BharatSetu_Upleta_{'9x16' if V else '16x9'}.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix{FMT}.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","7M","-bufsize","14M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
for i,(s,f) in enumerate(rd(41,41+HOOK)):
  fr=frame(f,s,1);blit(fr,ov,0,0);wmk(fr,i/FPS);cards(fr,A,i/FPS);e.stdin.write(fr.tobytes())
p=subprocess.run(["ffmpeg","-v","error","-i",R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4","-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE).stdout;e.stdin.write(p)
i=0
for a,b in BODY:
  for s,f in rd(a,b):
    fr=frame(f,s,0);blit(fr,ov,0,0);wmk(fr,HOOK+4.3+i/FPS);cards(fr,C,i/FPS);rpt(fr,i/FPS);e.stdin.write(fr.tobytes());i+=1
for _ in range(int(END*FPS)): e.stdin.write(ec.tobytes())
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,T)
