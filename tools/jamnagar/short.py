import re,sys,subprocess,glob,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
R='/home/claude/bharat-setu-video/';W,H=1080,1920;SR=48000
RED=(196,18,30);DK=(30,30,36);NAVY=(14,30,80);WH=(255,255,255);YE=(255,214,0)
def F(s,w=900): return ImageFont.truetype(R+f'tools/fonts/NotoGuj{w}.ttf',s,layout_engine=ImageFont.Layout.RAQM)
logo=Image.open(R+'assets/brand/bharat_setu_logo.png').convert('RGBA');logo=logo.crop(logo.getbbox())
def lg(w):
    l=logo.resize((w,int(logo.height*w/logo.width)),Image.LANCZOS);im=Image.new('RGBA',(l.width+30,l.height+30));s=Image.new('RGBA',im.size);s.paste((0,0,0,160),(15,19),l.getchannel('A'));im=s.filter(ImageFilter.GaussianBlur(7));im.alpha_composite(l,(15,15));return im
LG=lg(290)
def put(fr,im,x,y,a=1.0):
    if a<=0: return
    if a<1: im=im.copy();im.putalpha(im.getchannel('A').point(lambda v:int(v*a)))
    fr.paste(im,(int(x),int(y)),im)
ease=lambda t:1-(1-min(1,max(0,t)))**3
def card(big,small=None,bs=76,ss=40,bc=RED,fill=WH):
    w=F(bs).getlength(big)
    if small: w=max(w,F(ss,700).getlength(small))
    w=int(w)+90;h=int(bs*1.45)+(int(ss*1.6) if small else 0)+24
    im=Image.new('RGBA',(w,h));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w,h),22,fill=fill+(248,))
    d.rounded_rectangle((0,0,20,h),10,fill=RED if fill==WH else YE)
    d.text((52,12+bs*.72),big,font=F(bs),fill=bc,anchor='lm')
    if small: d.text((52,12+bs*1.45+ss*.75),small,font=F(ss,700),fill=DK if fill==WH else WH,anchor='lm')
    return im
def clip(n): return glob.glob(f'/mnt/user-data/uploads/*10003216{n}.mp4')[0]
def frames(n,ss,dur):
    p=subprocess.Popen(['ffmpeg','-v','error','-stream_loop','-1','-ss',str(ss),'-i',clip(n),'-t',str(dur+.3),'-vf','fps=30,scale=848:478','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    size=848*478*3
    last=None
    for _ in range(int(dur*30)+2):
        b=p.stdout.read(size)
        if len(b)==size: last=Image.frombytes('RGB',(848,478),b)
        yield last
chain='highpass=f=80,equalizer=f=250:t=q:w=1:g=-2.5,equalizer=f=3200:t=q:w=1:g=3,equalizer=f=9000:t=q:w=1:g=1.5,deesser=i=0.3,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2,aecho=0.8:0.5:18:0.06,loudnorm=I=-16:TP=-1.5'
def load(p,ss=0,t=None):
    c=['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',p,'-vn','-f','f32le','-ac','2','-ar',str(SR),'-']
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
rms=lambda x:np.sqrt((x**2).mean())
def ding(f=1320,d=.45):
    t=np.arange(int(d*SR))/SR;x=(np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t))*np.exp(-t*9)*.09;return np.stack([x,x],1).astype(np.float32)
def whoosh(d=.35):
    n=int(d*SR);x=np.convolve(np.random.RandomState(1).randn(n),np.ones(24)/24,'same')*np.sin(np.linspace(0,np.pi,n))**2*.3;return np.stack([x,x],1).astype(np.float32)

def blur(path,boxes):
    im=Image.open(path).convert('RGB')
    for b in boxes: im.paste(im.crop(b).filter(ImageFilter.GaussianBlur(7)),b)
    return im
EV1=blur('ev1.png',[(300,122,495,154),(420,310,600,327),(420,337,600,362),(785,138,848,158),(785,68,848,92),(712,229,848,264),(722,266,848,322)])
EV2=blur('ev2.png',[(266,236,360,257),(478,264,545,279),(478,230,565,248),(438,306,505,320),(440,322,520,370),(300,342,400,380)])

CTA=load(R+'assets/brand/cta_youtube.wav');SH=load('short_clean.wav')
HLV=SH[:int(9.15*SR)];Q=SH[int(9.45*SR):];CTA*=rms(HLV)/rms(CTA)
QS=9.25;CS=QS+len(Q)/SR+.15;TOT=CS+len(CTA)/SR+.2
def base(src,cx,cy,cw):
    bg=ImageOps.fit(src,(135,240)).filter(ImageFilter.GaussianBlur(4)).resize((W,H),Image.BICUBIC).point(lambda v:int(v*.45))
    bh=1000;ch=cw*bh/W
    if ch>src.height: ch=src.height;cw=ch*W/bh
    x=min(max(cx-cw/2,0),src.width-cw);y=min(max(cy-ch/2,0),src.height-ch)
    bg.paste(src.resize((W,bh),Image.LANCZOS,box=(x,y,x+cw,y+ch)).filter(ImageFilter.UnsharpMask(2,60,2)),(0,560));return bg
def box(t1,t2=None,s1=80,s2=40,fill=WH,c=RED,w=980):
    while F(s1).getlength(t1)>w-70: s1-=2
    h=int(s1*1.5)+(int(s2*1.7) if t2 else 0)+24
    im=Image.new('RGBA',(w,h));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,h-1),24,fill=fill)
    d.rounded_rectangle((0,0,20,h),10,fill=RED if fill==WH else YE)
    d.text((w/2+8,12+s1*.75),t1,font=F(s1),fill=c,anchor='mm')
    if t2: d.text((w/2+8,12+s1*1.5+s2*.8),t2,font=F(s2),fill=DK if fill==WH else WH,anchor='mm')
    return im
PL=box('જામનગર','તા. જામનગર  •  જિ. જામનગર',s1=110,s2=44,w=740)
REP=box('અહેવાલ: અસ્લમ ગાહા','અમરેલી સહયોગી પત્રકાર',s1=46,s2=36,c=NAVY,w=660)
segs=[(0,2.25,'35',3.0,(424,200,470),'જામનગરમાં નવા સાહેબ!',WH),
 (2.25,5.65,EV2,0,(545,300,330),'કમરે બંદૂક, રોફ IPSનો!',RED),
 (5.65,7.65,EV1,0,(420,330,470),'કાર્ડમાંથી શું નીકળ્યું?',WH),
 (7.65,QS,'33',2.0,(424,200,470),'જુઓ પૂરો અહેવાલ',RED),
 (QS,CS,'34',1.0,(424,200,470),None,WH),
 (CS,TOT,'43',1.0,(424,200,560),None,WH)]
FR=[list(frames(s[2],s[3],s[1]-s[0])) if isinstance(s[2],str) else None for s in segs]
M=np.zeros((int(TOT*SR),2),np.float32)
def add(x,t,g=1):
    i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
add(HLV,0);add(Q,QS);add(CTA,CS)
mu=load(R+'assets/music/lokdayro_instrumental_90s.mp3',ss=8,t=TOT+.5);M+=mu[:len(M)]*(.025/rms(mu))
add(ding(660,.7),0,1.3)
for s in segs[1:]: add(whoosh(),s[0]-.1);add(ding(),s[0]+.2)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','alimiter=limit=0.85:level=0','mixs.wav'],input=M.tobytes(),check=True)
e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i','mixs.wav','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart','2_YouTube_Short_Jamnagar_Nakli_IPS_9x16.mp4'],stdin=subprocess.PIPE)
for i in range(int(TOT*30)):
    t=i/30;k=next((n for n,s in enumerate(segs) if s[0]<=t<s[1]),len(segs)-1);a,b,n,ss,(cx,cy,cw),cap,fill=segs[k]
    src=FR[k][min(int((t-a)*30),len(FR[k])-1)] if FR[k] else n
    fr=base(src,cx,cy,cw*(1-.07*min(1,(t-a)/(b-a))));put(fr,LG,W-LG.width-20,150)
    u=t-a
    if k<4:
        if k==0: put(fr,PL,40,400)
        else: put(fr,box('જામનગર','જિ. જામનગર',s1=64,s2=34,w=420),30,190)
        if k in(1,2): put(fr,REP,30,420)
        c=box(cap,s1=84,fill=fill,c=WH if fill==RED else RED)
        put(fr,c,50-(1-ease(u/.3))*900 if k else 50,1610)
    elif k==4:
        put(fr,box('નકલી સાહેબને સલામ',s1=80),50,360,ease(u/.3));put(fr,box('કોણે કોણે ભરી?',s1=94,fill=RED,c=WH),50,1600,ease((u-.4)/.3))
        put(fr,REP,30,200) if False else None
    else:
        put(fr,box('પૂરો અહેવાલ જુઓ',s1=76),50,360)
        put(fr,box('નીચેની લિંક પર ક્લિક કરો',s1=68,fill=RED,c=WH),50,1600,ease(u/.3))
        d=ImageDraw.Draw(fr);o=14*np.sin(u*9)
        d.line([(950,1300+o),(950,1490+o)],fill=WH,width=58);d.line([(950,1305+o),(950,1485+o)],fill=RED,width=40)
        d.polygon([(880,1465+o),(1020,1465+o),(950,1575+o)],fill=RED,outline=WH,width=8)
    d=ImageDraw.Draw(fr,'RGBA');d.text([(70,700),(700,1480),(380,900)][int(t//4)%3],'ભારત સેતુ ન્યૂઝ',font=F(36,700),fill=(255,255,255,100))
    d.rectangle((0,H-120,560,H),fill=WH);d.rectangle((560,H-120,W,H),fill=RED)
    d.text((280,H-60),'ભારત સેતુ ન્યૂઝ',font=F(52),fill=RED,anchor='mm');d.text((820,H-60),'જામનગર, ગુજરાત',font=F(44),fill=WH,anchor='mm')
    e.stdin.write(fr.tobytes())
e.stdin.close();e.wait();print(TOT)
