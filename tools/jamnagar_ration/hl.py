import sys,subprocess,glob,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
R='/home/claude/bharat-setu-video/';W,H=1080,1920;SR=48000
RED=(196,18,30);DK=(30,30,36);NAVY=(14,30,80);WH=(255,255,255)
def F(s,w=900): return ImageFont.truetype(R+f'tools/fonts/NotoGuj{w}.ttf',s,layout_engine=ImageFont.Layout.RAQM)
def clip(n): return glob.glob(f'/mnt/user-data/uploads/*10003209{n}.mp4')[0]
def frames(n,ss,dur):
    p=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',clip(n),'-t',str(dur+.3),'-vf','fps=30','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return [Image.frombytes('RGB',(848,478),p[i:i+848*478*3]) for i in range(0,len(p)-848*478*3+1,848*478*3)]
logo=Image.open(R+'assets/brand/bharat_setu_logo.png').convert('RGBA');logo=logo.crop(logo.getbbox())
def lg(w):
    l=logo.resize((w,int(logo.height*w/logo.width)),Image.LANCZOS);im=Image.new('RGBA',(l.width+30,l.height+30));s=Image.new('RGBA',im.size);s.paste((0,0,0,160),(15,19),l.getchannel('A'));im=s.filter(ImageFilter.GaussianBlur(7));im.alpha_composite(l,(15,15));return im
def toli(w,h):
    raw=subprocess.run(['ffmpeg','-v','error','-c:v','libvpx-vp9','-i',R+'assets/brand/newyear_2027/logo_toli_welcome.webm','-vf',f'fps=30,scale={w}:{h}','-f','rawvideo','-pix_fmt','rgba','-'],capture_output=True).stdout
    return [Image.frombytes('RGBA',(w,h),raw[i:i+w*h*4]) for i in range(0,len(raw)-w*h*4+1,w*h*4)]
TOLI=toli(510,308)
def box(lines,w=None,pad=30,fill=WH,bar=True,center=True):
    ws=max(F(s).getlength(t) for t,s,c in lines);w=w or int(ws)+2*pad+20;h=int(sum(s*1.38 for t,s,c in lines))+pad
    im=Image.new('RGBA',(w,h));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,h-1),24,fill=fill)
    if bar: d.rounded_rectangle((0,0,20,h-1),10,fill=RED)
    y=pad/2
    for t,s,c in lines:
        f=F(s)
        while f.getlength(t)>w-50: s-=2;f=F(s)
        d.text((w/2+8 if center else pad+12,y+s*.72),t,font=f,fill=c,anchor='mm' if center else 'lm');y+=s*1.38
    return im
def put(fr,im,x,y,a=1.0):
    if a<=0: return
    if a<1: im=im.copy();im.putalpha(im.getchannel('A').point(lambda v:int(v*a)))
    fr.paste(im,(int(x),int(y)),im)
ease=lambda t:1-(1-min(1,max(0,t)))**3
BIG=box([('જામનગર',120,RED),('રેશન દુકાન હડતાળ',44,DK)],w=500)
SM=box([('જામનગર',70,RED),('રેશન દુકાન હડતાળ',38,DK)],w=500)
REP=box([('અહેવાલ: અસ્લમ ગાહા',44,NAVY),('અમરેલી સહયોગી પત્રકાર',34,RED)],w=500,center=False)
CAP=[box([('નવા વર્ષે બંધ શટર!',84,RED)],w=900),box([('અનાજ કોણે અટકાવ્યું?',80,WH)],w=900,fill=RED,bar=False),box([('જુઓ પૂરો અહેવાલ',84,RED)],w=900)]
def bottom(fr):
    d=ImageDraw.Draw(fr);d.rectangle((0,H-120,560,H),fill=WH);d.rectangle((560,H-120,W,H),fill=RED)
    d.text((280,H-60),'ભારત સેતુ ન્યૂઝ',font=F(52),fill=RED,anchor='mm');d.text((820,H-60),'જામનગર',font=F(48),fill=WH,anchor='mm')
def base(src,cx,zoom):
    bg=ImageOps.fit(src,(135,240)).filter(ImageFilter.GaussianBlur(4)).resize((W,H),Image.BICUBIC).point(lambda v:int(v*.45))
    bh=920;ch=478/zoom;cw=ch*W/bh;x=min(max(cx-cw/2,0),848-cw);y=(478-ch)/2
    bg.paste(src.resize((W,bh),Image.LANCZOS,box=(x,y,x+cw,y+ch)).filter(ImageFilter.UnsharpMask(2,60,2)),(0,640));return bg
# thumbnail 16:9
def thumb():
    im=Image.new('RGB',(1280,720),(251,250,247))
    ph=ImageOps.fit(frames(35,1.0,.1)[0],(720,720),centering=(.45,.5));m=Image.new('L',(720,720),255);dm=ImageDraw.Draw(m)
    for x in range(180): dm.line((x,0,x,720),fill=int(255*x/180))
    im.paste(ph,(560,0),m);d=ImageDraw.Draw(im)
    p=Image.open(R+'assets/people/ramanbhai_solanki_minister_cutout.png').convert('RGBA');p=p.crop(p.getbbox());k=min(520/p.width,470/p.height);p=p.resize((int(p.width*k),int(p.height*k)),Image.LANCZOS)
    put(im,p,1275-p.width,720-p.height)
    d.text((40,100),'જામનગર',font=F(140),fill=RED,anchor='lm');d.text((46,205),'રેશન દુકાન હડતાળ',font=F(46),fill=DK,anchor='lm')
    d.text((46,325),'નવા વર્ષની ભેટ',font=F(68),fill=DK,anchor='lm');d.text((40,455),'અનાજ બંધ!',font=F(122),fill=RED,anchor='lm');d.text((46,580),'મંત્રીજી, ચૂલો કોણ સળગાવે?',font=F(46),fill=DK,anchor='lm')
    d.rectangle((0,650,700,720),fill=NAVY);d.text((26,685),'અહેવાલ: અસ્લમ ગાહા, અમરેલી સહયોગી પત્રકાર',font=F(29),fill=WH,anchor='lm')
    put(im,TOLI[0].resize((370,224),Image.LANCZOS),905,0);return im
TH=thumb();TH.save('Jamnagar_Thumbnail_16x9.jpg',quality=94)
# audio
def load(p,af=None,ss=0,t=None):
    c=['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',p,'-vn']+(['-af',af] if af else [])+['-f','f32le','-ac','2','-ar',str(SR),'-']
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
CHAIN='highpass=f=80,equalizer=f=250:t=q:w=1:g=-2.5,equalizer=f=3200:t=q:w=1:g=3,equalizer=f=9000:t=q:w=1:g=1.5,deesser=i=0.3,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2,aecho=0.8:0.5:18:0.06,loudnorm=I=-16:TP=-1.5'
VO=load('a/short.wav')[:int(10.5*SR)];QE=8.05;QD=len(VO)/SR-QE
rms=lambda x:np.sqrt((x**2).mean())
def ding(f=1320,d=.45):
    t=np.arange(int(d*SR))/SR;x=(np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*2*f*t))*np.exp(-t*9)*.11;return np.stack([x,x],1).astype(np.float32)
def whoosh(d=.35):
    n=int(d*SR);x=np.convolve(np.random.RandomState(1).randn(n),np.ones(24)/24,'same')*np.sin(np.linspace(0,np.pi,n))**2*.35;return np.stack([x,x],1).astype(np.float32)
for VAR in ('YouTube','Instagram'):
    YT=VAR=='YouTube';cta=load(R+f'assets/brand/cta_{VAR.lower()}.wav');cta*=rms(VO)/rms(cta);TOT=QE+QD+len(cta)/SR+.15
    M=np.zeros((int(TOT*SR),2),np.float32)
    def add(x,t,g=1):
        i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
    add(VO,0);add(cta,QE+QD)
    mu=load(R+'assets/music/lokdayro_instrumental_90s.mp3',ss=8,t=TOT+.5);mu*=.03/rms(mu);add(mu,0)
    for a in (3.7,6.5,QE): add(whoosh(),a-.1);add(ding(),a+.2)
    add(ding(660,.7),0,1.3)
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','alimiter=limit=0.85:level=0','mix.wav'],input=M.tobytes(),check=True)
    out=f'{"2_YouTube_Short" if YT else "3_Instagram"}_Jamnagar_Ration_Hartal_9x16.mp4'
    e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i','mix.wav','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],stdin=subprocess.PIPE)
    segs=[(0,3.7,35,1.0,430,1.0),(3.7,6.5,41,1.0,390,1.0),(6.5,QE,36,9.0,424,1.0)]
    FR=[frames(n,ss,b-a) for a,b,n,ss,cx,z in segs]
    tn=TH.resize((960,540),Image.LANCZOS).resize((800,450),Image.LANCZOS).convert('RGBA')
    bgE=ImageOps.fit(FR[0][0],(135,240)).filter(ImageFilter.GaussianBlur(4)).resize((W,H),Image.BICUBIC).point(lambda v:int(v*.4))
    for i in range(int(TOT*30)):
        t=i/30
        if t<QE:
            k=0 if t<3.7 else 1 if t<6.5 else 2;a,b,n,ss,cx,z=segs[k];j=min(int((t-a)*30),len(FR[k])-1)
            fr=base(FR[k][j],cx,z+.08*(t-a)/(b-a));put(fr,TOLI[int(t*30)%len(TOLI)],560,195)
            if t<2.0: put(fr,BIG,30,205)
            else: put(fr,SM,30,200)
            if 3.8<t<6.5: put(fr,REP,30,470,ease((t-3)/.3))
            c=CAP[k];put(fr,c,(W-c.width)/2-(1-ease((t-a)/.3))*900 if k else (W-c.width)/2,1285-c.height)
            wx,wy=[(60,1360),(640,1440),(330,700)][k];d=ImageDraw.Draw(fr,'RGBA');
            if k: d.text((wx,wy),'ભારત સેતુ ન્યૂઝ',font=F(36,700),fill=(255,255,255,110))
            bottom(fr)
        else:
            u=t-QE;fr=bgE.copy();put(fr,TOLI[int(t*30)%len(TOLI)],560,195);put(fr,SM,30,200)
            q=box([('તમારી રેશન દુકાન',66,RED),('આજે ખુલ્લી છે?',66,RED)],w=880);put(fr,q,(W-q.width)/2,530)
            put(fr,tn,140,735+(1-ease(u/.35))*120,ease(u/.35))
            d=ImageDraw.Draw(fr);r=62+int(7*np.sin(u*7));cx,cy=540,960
            d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=RED,outline=WH,width=6);d.polygon([(cx-18,cy-30),(cx-18,cy+30),(cx+32,cy)],fill=WH)
            p=box([('નીચેની લિંક પર ક્લિક કરો' if YT else 'લિંક બાયોમાં છે',62,WH)],w=880,fill=RED,bar=False);put(fr,p,100,1212,ease((u-.2)/.3))
            if YT and u>.5:
                o=13*np.sin(u*9);pts=[(960,1270),(1040,1340),(1030,1470),(910,1550),(720,1585)]
                pts=[(x,y+o*.6) for x,y in pts];tip=[(600,1600+o*.6),(735,1535+o*.6),(742,1645+o*.6)]
                d.line(pts,fill=WH,width=52,joint='curve');d.polygon(tip,fill=RED,outline=WH,width=9);d.line(pts,fill=RED,width=34,joint='curve')
            if not YT: put(fr,box([('પૂરો અહેવાલ YouTube પર',52,DK)],w=880),100,1390,ease((u-.6)/.3))
        e.stdin.write(fr.tobytes())
    e.stdin.close();e.wait();print(out,TOT)
