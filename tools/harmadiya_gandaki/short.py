import subprocess,glob,sys,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
R='/tmp/bsv/';U='/mnt/user-data/uploads/';W,H=1080,1920;SR=48000
RED=(196,18,30);DK=(30,30,36);NAVY=(14,30,80);WH=(255,255,255)
def F(s,w=900): return ImageFont.truetype(R+f'tools/fonts/NotoGuj{w}.ttf',s,layout_engine=ImageFont.Layout.RAQM)
def vid(n,ss,dur):
    p=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',glob.glob(U+f'*{n}.mp4')[0],'-t',str(dur+.3),'-vf','fps=30,scale=848:478','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return [Image.frombytes('RGB',(848,478),p[i:i+848*478*3]) for i in range(0,len(p)-848*478*3+1,848*478*3)]
def photo(n): return ImageOps.fit(Image.open(glob.glob(U+n+'-image.jpg')[0]).convert('RGB'),(848,478),Image.LANCZOS)
logo=Image.open(R+'assets/brand/bharat_setu_logo.png').convert('RGBA');logo=logo.crop(logo.getbbox())
def lg(w):
    l=logo.resize((w,int(logo.height*w/logo.width)),Image.LANCZOS);im=Image.new('RGBA',(l.width+30,l.height+30));s=Image.new('RGBA',im.size);s.paste((0,0,0,160),(15,19),l.getchannel('A'));im=s.filter(ImageFilter.GaussianBlur(7));im.alpha_composite(l,(15,15));return im
LG=lg(290)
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
BIG=box([('હારમડીયા',150,RED),('તા. ગીર ગઢડા  •  જિ. ગીર સોમનાથ',50,DK)],w=1000)
SM=box([('હારમડીયા',70,RED),('ગીર ગઢડા  •  ગીર સોમનાથ',36,DK)],w=620)
REP=box([('અહેવાલ: રજાક નાયા',46,NAVY),('જિલ્લા પત્રકાર, ગીર સોમનાથ',34,RED)],w=620,center=False)
CAP=[box([('રસ્તો શોધો તો ઇનામ!',82,RED)],w=940),box([('ગટરનું રાજ, તંત્ર ગુમ!',78,WH)],w=940,fill=RED,bar=False),box([('પણ મચ્છરોએ તો અહીં...',76,RED)],w=940),box([('જુઓ પૂરો અહેવાલ',84,WH)],w=940,fill=RED,bar=False)]
def bottom(fr):
    d=ImageDraw.Draw(fr);d.rectangle((0,H-120,520,H),fill=WH);d.rectangle((520,H-120,W,H),fill=RED)
    d.text((260,H-60),'ભારત સેતુ ન્યૂઝ',font=F(50),fill=RED,anchor='mm');d.text((800,H-60),'હારમડીયા, ગીર સોમનાથ',font=F(40),fill=WH,anchor='mm')
def base(src,cx,zoom):
    bg=ImageOps.fit(src,(135,240)).filter(ImageFilter.GaussianBlur(4)).resize((W,H),Image.BICUBIC).point(lambda v:int(v*.45))
    bh=920;ch=478/zoom;cw=ch*W/bh;x=min(max(cx-cw/2,0),848-cw);y=(478-ch)/2
    bg.paste(src.resize((W,bh),Image.LANCZOS,box=(x,y,x+cw,y+ch)).filter(ImageFilter.UnsharpMask(2,60,2)),(0,640));return bg
def load(p,af=None,ss=0,t=None):
    c=['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',p,'-vn']+(['-af',af] if af else [])+['-f','f32le','-ac','2','-ar',str(SR),'-']
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
CHAIN='highpass=f=80,equalizer=f=250:t=q:w=1:g=-2.5,equalizer=f=3200:t=q:w=1:g=3,equalizer=f=9000:t=q:w=1:g=1.5,deesser=i=0.3,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2,aecho=0.8:0.5:18:0.06,loudnorm=I=-16:TP=-1.5'
VO=load('voice.mp3',CHAIN);QE=len(VO)/SR+.1
rms=lambda x:np.sqrt((x**2).mean())
def ding(f=1320,d=.45):
    t=np.arange(int(d*SR))/SR;x=(np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t))*np.exp(-t*9)*.11;return np.stack([x,x],1).astype(np.float32)
def whoosh(d=.35):
    n=int(d*SR);x=np.convolve(np.random.RandomState(1).randn(n),np.ones(24)/24,'same')*np.sin(np.linspace(0,np.pi,n))**2*.35;return np.stack([x,x],1).astype(np.float32)
# segments: start,end,source,cx,zoom,caption
S=[(0,2.6,('v','1000323314',3.0),424,1.0,0),(2.6,5.85,('v','1000323315',6.0),424,1.0,1),(5.85,7.55,('p','1280a571'),390,1.1,2),(7.55,QE,('p','99b3db10'),424,1.0,3)]
def frames(s):
    a,b,src=s[0],s[1],s[2]
    return vid(src[1],src[2],b-a) if src[0]=='v' else [photo(src[1])]
FR=[frames(s) for s in S]
def news(t):
    k=next(i for i,s in enumerate(S) if t<s[1] or i==len(S)-1);a,b,src,cx,z,c=S[k];j=min(int((t-a)*30),len(FR[k])-1)
    fr=base(FR[k][j],cx,z+.09*(t-a)/(b-a));put(fr,LG,750,190)
    if t<2.0: put(fr,BIG,40,440)
    else: put(fr,SM,30,200)
    if 3.0<t<5.8: put(fr,REP,30,420,ease((t-3)/.3))
    cp=CAP[c];put(fr,cp,(W-cp.width)/2-(1-ease((t-a)/.3))*900 if k else (W-cp.width)/2,1285-cp.height)
    if k: ImageDraw.Draw(fr,'RGBA').text([(60,1360),(640,1440),(330,700)][k-1],'ભારત સેતુ ન્યૂઝ',font=F(36,700),fill=(255,255,255,110))
    bottom(fr);return fr
def thumbsmall():
    im=ImageOps.fit(Image.open(glob.glob(U+'1280a571-image.jpg')[0]).convert('RGB'),(800,450))
    d=ImageDraw.Draw(im);d.rectangle((0,330,800,450),fill=WH);d.text((400,390),'હારમડીયા: ગટરનું રાજ!',font=F(60),fill=RED,anchor='mm')
    return im.convert('RGBA')
tn=thumbsmall()
def endframe(u,YT):
    fr=ImageOps.fit(FR[0][0],(135,240)).filter(ImageFilter.GaussianBlur(4)).resize((W,H),Image.BICUBIC).point(lambda v:int(v*.4))
    put(fr,LG,750,190);put(fr,SM,30,200)
    q=box([('અસલી વાત હજી બાકી છે...',68,RED)],w=940);put(fr,q,70,540)
    put(fr,tn,140,735+(1-ease(u/.35))*120,ease(u/.35))
    d=ImageDraw.Draw(fr);r=62+int(7*np.sin(u*7));cx,cy=540,940
    d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=RED,outline=WH,width=6);d.polygon([(cx-18,cy-30),(cx-18,cy+30),(cx+32,cy)],fill=WH)
    p=box([('નીચેની લિંક પર ક્લિક કરો' if YT else 'લિંક બાયોમાં છે',62,WH)],w=880,fill=RED,bar=False);put(fr,p,100,1212,ease((u-.2)/.3))
    if YT and u>.5:
        o=13*np.sin(u*9);pts=[(x,y+o*.6) for x,y in [(960,1270),(1040,1340),(1030,1470),(910,1550),(720,1585)]];tip=[(600,1600+o*.6),(735,1535+o*.6),(742,1645+o*.6)]
        d.line(pts,fill=WH,width=52,joint='curve');d.polygon(tip,fill=RED,outline=WH,width=9);d.line(pts,fill=RED,width=34,joint='curve')
    if not YT: put(fr,box([('પૂરો અહેવાલ YouTube પર',52,DK)],w=880),100,1390,ease((u-.6)/.3))
    return fr
def cover(name):
    im=Image.new('RGB',(W,H),(251,250,247))
    ph=ImageOps.fit(Image.open(glob.glob(U+'1280a571-image.jpg')[0]).convert('RGB'),(1080,960),centering=(.55,.5));m=Image.new('L',ph.size,255);dm=ImageDraw.Draw(m)
    for y in range(160): dm.line((0,y,1080,y),fill=int(255*y/160))
    im.paste(ph,(0,960),m);d=ImageDraw.Draw(im);put(im,lg(290),750,190)
    d.text((540,520),'હારમડીયા',font=F(170),fill=RED,anchor='mm');d.text((540,640),'તા. ગીર ગઢડા  •  જિ. ગીર સોમનાથ',font=F(48),fill=DK,anchor='mm')
    d.text((540,750),'ગામ કે',font=F(100),fill=DK,anchor='mm');d.text((540,880),'ગટરનું રાજ?',font=F(140),fill=RED,anchor='mm')
    mp=Image.open('m93.png').resize((390,390),Image.LANCZOS)
    d.rectangle((48,1180,458,1590),fill=WH);im.paste(mp,(58,1190))
    d.rectangle((48,1590,458,1670),fill=NAVY);d.text((253,1630),'ધારાસભ્ય કાળુભાઈ રાઠોડ',font=F(32),fill=WH,anchor='mm')
    d.rectangle((0,H-120,W,H),fill=NAVY);d.text((540,H-60),'અહેવાલ: રજાક નાયા, જિલ્લા પત્રકાર, ગીર સોમનાથ',font=F(36),fill=WH,anchor='mm')
    im.save(name,quality=94)
cover('2_YouTube_Short_Harmadiya_Cover.jpg');cover('3_Instagram_Harmadiya_Cover.jpg')
for VAR in ('YouTube','Instagram'):
    YT=VAR=='YouTube';cta=load(R+f'assets/brand/cta_{VAR.lower()}.wav');cta*=rms(VO)/rms(cta);TOT=QE+len(cta)/SR+.15
    M=np.zeros((int(TOT*SR),2),np.float32)
    def add(x,t,g=1):
        i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
    add(VO,0);add(cta,QE)
    mu=load(R+'assets/music/lokdayro_instrumental_90s.mp3',ss=8,t=TOT+.5);mu*=.03/rms(mu);add(mu,0)
    for a in (2.6,5.85,7.55,QE): add(whoosh(),a-.1);add(ding(),a+.2)
    add(ding(660,.7),0,1.3)
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','alimiter=limit=0.85:level=0','mix.wav'],input=M.tobytes(),check=True)
    out=('2_YouTube_Short' if YT else '3_Instagram')+'_Harmadiya_9x16.mp4'
    e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i','mix.wav','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],stdin=subprocess.PIPE)
    for i in range(int(TOT*30)):
        t=i/30;e.stdin.write((news(t) if t<QE else endframe(t-QE,YT)).tobytes())
    e.stdin.close();e.wait();print(out,TOT)
s=Image.new('RGB',(2160,1280),'black')
for i,m in enumerate([news(1.2),news(4.0),news(6.6),news(8.4),endframe(2,True),Image.open('2_YouTube_Short_Harmadiya_Cover.jpg')]): s.paste(m.resize((360,640)),((i%3)*360,(i//3)*640))
s.crop((0,0,1080,1280)).save('stills.jpg')
