import sys,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
R='/home/claude/bharat-setu-video/';W,H=1080,1920;SR=48000
exec(open(R+'tools/jesar_theme/hl.py').read().split("def clip(n)")[0].split("RED=")[0]) if False else None
RED=(196,18,30);DK=(30,30,36);NAVY=(14,30,80);WH=(255,255,255)
h=open(R+'tools/jesar_theme/hl.py').read()
exec(h[h.index('def F(s'):h.index('def clip(n)')])
exec(h[h.index('def box('):h.index('BIG=box(')])
SRC='/mnt/user-data/uploads/670fb4d2-1000319699.mp4'
def frames(ss,dur):
    p=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(dur+.4),'-i',SRC,'-vf','fps=30,scale=1080:1920','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    n=W*H*3;return [Image.frombytes('RGB',(W,H),p[i:i+n]) for i in range(0,len(p)-n+1,n)]
def logoframes():
    p=subprocess.Popen(['ffmpeg','-v','error','-stream_loop','-1','-c:v','libvpx-vp9','-i',R+'assets/brand/newyear_2027/logo_toli_welcome.webm','-vf','fps=30,scale=510:308','-f','rawvideo','-pix_fmt','rgba','-'],stdout=subprocess.PIPE)
    while True: yield Image.frombytes('RGBA',(510,308),p.stdout.read(510*308*4))
BIG=box([('ગુજરાત',112,RED),('વિસાવદર • જૂનાગઢ',46,DK)],w=500,pad=28)
SM=box([('ગુજરાત',62,RED),('વિસાવદર • જૂનાગઢ',36,DK)],w=450,pad=20)
SYM=box([('પ્રતીકાત્મક દ્રશ્ય',28,WH)],w=300,pad=12,fill=DK,bar=False)
CAPS=[box([('દુકાન ખુલ્લી રાખો!',84,RED)],w=920),box([('તો લાઇટ કોણ બંધ કરાવે?',74,WH)],w=980,fill=RED,bar=False),box([('જુઓ પૂરો અહેવાલ!',84,RED)],w=920)]
Q=box([('લાઇટ બંધ કરાવવાનો',68,DK),('હુકમ કોનો?',112,RED)],w=920)
NM=box([('હર્ષ સંઘવી • ગૃહ વિભાગ',44,WH)],w=700,pad=18,fill=NAVY,bar=False)
sang=Image.open(R+'assets/people/harsh_sanghavi_dycm_cutout.png').convert('RGBA');sang=sang.crop(sang.getbbox())
sang=sang.resize((int(sang.width*1000/sang.height),1000),Image.LANCZOS)
TH=Image.open('1_YouTube_Long_Thumbnail.jpg').convert('RGBA').resize((800,450),Image.LANCZOS)
def bottom(fr):
    d=ImageDraw.Draw(fr);d.rectangle((0,H-120,560,H),fill=WH);d.rectangle((560,H-120,W,H),fill=RED)
    d.text((280,H-60),'ભારત સેતુ ન્યૂઝ',font=F(52),fill=RED,anchor='mm');d.text((820,H-60),'ગુજરાત',font=F(48),fill=WH,anchor='mm')
def load(p,af=None,ss=0,t=None):
    c=['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',p,'-vn']+(['-af',af] if af else [])+['-f','f32le','-ac','2','-ar',str(SR),'-']
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
CHAIN='highpass=f=80,equalizer=f=250:t=q:w=1:g=-2.5,equalizer=f=3200:t=q:w=1:g=3,equalizer=f=9000:t=q:w=1:g=1.5,deesser=i=0.3,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2,aecho=0.8:0.5:18:0.06,loudnorm=I=-16:TP=-1.5'
rms=lambda x:np.sqrt((x**2).mean())
def ding(f=1320,d=.45):
    t=np.arange(int(d*SR))/SR;x=(np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t))*np.exp(-t*9)*.11;return np.stack([x,x],1).astype(np.float32)
def whoosh(d=.35):
    n=int(d*SR);x=np.convolve(np.random.RandomState(1).randn(n),np.ones(24)/24,'same')*np.sin(np.linspace(0,np.pi,n))**2*.35;return np.stack([x,x],1).astype(np.float32)
VO=load('voice.mp3',CHAIN);QV=load('q.mp3',CHAIN);QS,CS,TOT=5.7,8.8,13.4
segs=[(0,2.4,51),(2.4,4.1,105),(4.1,QS,21)]
FR=[frames(ss,b-a) for a,b,ss in segs]
bgE=ImageOps.fit(FR[0][0],(135,240)).filter(ImageFilter.GaussianBlur(4)).resize((W,H),Image.BICUBIC).point(lambda v:int(v*.4))
for VAR in ('YouTube','Instagram'):
    YT=VAR=='YouTube';LF=logoframes()
    cta=load(R+f'assets/brand/cta_{VAR.lower()}.wav');cta*=rms(VO)/rms(cta)
    tot=max(TOT,CS+.15+len(cta)/SR+1.0)
    M=np.zeros((int(tot*SR),2),np.float32)
    def add(x,t,g=1):
        i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
    add(VO,0);add(QV,QS+.25);add(cta,CS+.15)
    mu=load(R+'assets/music/lokdayro_instrumental_90s.mp3',ss=8,t=tot+.5);mu*=.028/rms(mu);add(mu,0)
    for a in (2.4,4.1,QS,CS): add(whoosh(),a-.1);add(ding(),a+.15)
    add(ding(660,.7),0,1.3)
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','alimiter=limit=0.85:level=0',f'mix_{VAR}.wav'],input=M.tobytes(),check=True)
    out=f'2_YouTube_Short_Gujarat_Light_Bandh_9x16.mp4' if YT else '3_Instagram_Gujarat_Light_Bandh_9x16.mp4'
    e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i',f'mix_{VAR}.wav','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],stdin=subprocess.PIPE)
    for i in range(int(tot*30)):
        t=i/30;logo_=next(LF)
        if t<QS:
            k=0 if t<2.4 else 1 if t<4.1 else 2;a,b,ss=segs[k];f=FR[k][min(int((t-a)*30),len(FR[k])-1)]
            z=1+.03*(t-a)/(b-a);fz=f.resize((int(W*z),int(H*z)),Image.BILINEAR)
            fr=Image.new('RGB',(W,H),(0,0,0));fr.paste(fz,(-(fz.width-W)//2,-80-(fz.height-H)//2))
            if t<2.0: put(fr,BIG,30,205)
            else: put(fr,SM,30,200)
            if k==1: put(fr,SYM,30,380)
            c=CAPS[k];put(fr,c,(W-c.width)/2-((1-ease((t-a)/.3))*900 if k else 0),1330-c.height)
            bottom(fr)
        elif t<CS:
            u=t-QS;fr=Image.new('RGB',(W,H),(246,244,240));put(fr,sang,(W-sang.width)//2,H-120-1000+int((1-ease(u/.35))*150),ease(u/.3))
            put(fr,SM,30,200);put(fr,Q,(W-Q.width)/2-(1-ease(u/.3))*900,560);put(fr,NM,190,1300,ease((u-.4)/.3));bottom(fr)
        else:
            u=t-CS;fr=bgE.copy();put(fr,SM,30,200)
            put(fr,Q,(W-Q.width)/2,505)
            put(fr,TH,140,800+int((1-ease(u/.35))*120),ease(u/.35))
            d=ImageDraw.Draw(fr);r=62+int(7*np.sin(u*7));cx,cy=540,1025
            d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=RED,outline=WH,width=6);d.polygon([(cx-18,cy-30),(cx-18,cy+30),(cx+32,cy)],fill=WH)
            p=box([('નીચેની લિંક પર ક્લિક કરો' if YT else 'લિંક બાયોમાં છે',62,WH)],w=880,fill=RED,bar=False);put(fr,p,100,1268,ease((u-.2)/.3))
            if YT and u>.5:
                o=13*np.sin(u*9);pts=[(960,1300),(1040,1370),(1030,1480),(910,1550),(720,1585)]
                pts=[(x,y+o*.6) for x,y in pts];tip=[(600,1600+o*.6),(735,1535+o*.6),(742,1645+o*.6)]
                d.line(pts,fill=WH,width=52,joint='curve');d.polygon(tip,fill=RED,outline=WH,width=9);d.line(pts,fill=RED,width=34,joint='curve')
            if not YT: put(fr,box([('પૂરો અહેવાલ YouTube પર',52,DK)],w=880),100,1390,ease((u-.6)/.3))
        put(fr,logo_,560,195)
        e.stdin.write(fr.tobytes())
        if YT and i in (20,90,140,200,330): fr.save(f'st{i}.jpg')
    e.stdin.close();e.wait();print(out,tot)
# 9:16 cover
f=frames(27.5,.1)[0]
reg=(0,0,1,1)
box_=(878,1385,1062,1520);r_=f.crop(box_);f.paste(r_.resize((8,6)).resize(r_.size).filter(ImageFilter.GaussianBlur(6)),box_)
c=Image.new('RGB',(W,H),(251,250,247));ph=f.crop((0,0,1080,1540)).resize((1080,1540))
m=Image.new('L',(1080,1540),255);dm=ImageDraw.Draw(m)
for y in range(160): dm.line((0,y,1080,y),fill=int(255*y/160))
ph2=ImageOps.fit(ph,(1080,1150),centering=(.5,.75));c.paste(ph2,(0,770),m.crop((0,0,1080,1150)))
d=ImageDraw.Draw(c)
d.text((540,300),'ગુજરાત',font=F(150),fill=RED,anchor='mm');d.text((540,440),'વિસાવદર • જૂનાગઢ',font=F(52),fill=DK,anchor='mm')
d.text((540,560),'તો લાઇટ કોણ',font=F(108),fill=DK,anchor='mm');d.text((540,700),'બંધ કરાવે છે?',font=F(124),fill=RED,anchor='mm')
d.rectangle((0,H-120,560,H),fill=NAVY);d.text((280,H-60),'ભારત સેતુ ન્યૂઝ',font=F(50),fill=WH,anchor='mm')
d.rectangle((560,H-120,W,H),fill=RED);d.text((820,H-60),'ગોપાલ ઇટાલિયા',font=F(48),fill=WH,anchor='mm')
l=next(logoframes()).resize((360,217),Image.LANCZOS);put(c,l,700,8)
bx=(895,1316,1079,1482);r_=c.crop(bx);c.paste(r_.resize((8,7)).resize(r_.size).filter(ImageFilter.GaussianBlur(6)),bx)
c.save('2_YouTube_Short_Cover.jpg',quality=94)
