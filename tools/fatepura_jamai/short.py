import sys,subprocess,glob,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
R='/home/claude/bharat-setu-video/';W,H=1080,1920;SR=48000
RED=(196,18,30);DK=(30,30,36);NAVY=(14,30,80);WH=(255,255,255)
def F(s,w=900): return ImageFont.truetype(R+f'tools/fonts/NotoGuj{w}.ttf',s,layout_engine=ImageFont.Layout.RAQM)
def clip(n): return glob.glob(f'/mnt/user-data/uploads/*10003213{n}.mp4')[0]
def frames(n,ss,dur):
    p=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',clip(n),'-t',str(dur+.3),'-vf','fps=30','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return [Image.frombytes('RGB',(848,478),p[i:i+848*478*3]) for i in range(0,len(p)-848*478*3+1,848*478*3)]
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

BIG=box([('ફતેપુરા',150,RED),('ડુંગરાના પાણી  •  જિ. દાહોદ',56,DK)],w=1000)
SM=box([('ફતેપુરા',74,RED),('ડુંગરાના પાણી  •  જિ. દાહોદ',38,DK)],w=640)
CAP=[box([('સાસરું એટલે માનનું ઘર?',76,RED)],w=940),box([('જમાઈ સાથે શું બન્યું?',80,WH)],w=940,fill=RED,bar=False),
     box([('આરોપ કોના પર?',88,RED)],w=900),box([('જુઓ પૂરો અહેવાલ',84,WH)],w=900,fill=RED,bar=False),
     box([('ડી.આર. પટેલ',62,NAVY),('નાયબ પોલીસ અધિક્ષક',38,RED)],w=760)]
def bottom(fr):
    d=ImageDraw.Draw(fr);d.rectangle((0,H-120,560,H),fill=WH);d.rectangle((560,H-120,W,H),fill=RED)
    d.text((280,H-60),'ભારત સેતુ ન્યૂઝ',font=F(52),fill=RED,anchor='mm');d.text((820,H-60),'ફતેપુરા, દાહોદ',font=F(48),fill=WH,anchor='mm')
def base(src,cx,zoom):
    bg=ImageOps.fit(src,(135,240)).filter(ImageFilter.GaussianBlur(4)).resize((W,H),Image.BICUBIC).point(lambda v:int(v*.45))
    bh=920;ch=478/zoom;cw=ch*W/bh;x=min(max(cx-cw/2,0),848-cw);y=(478-ch)/2
    bg.paste(src.resize((W,bh),Image.LANCZOS,box=(x,y,x+cw,y+ch)).filter(ImageFilter.UnsharpMask(2,60,2)),(0,640));return bg
TH=Image.open('1_YouTube_Long_Fatepura_Jamai_Thumbnail.jpg').convert('RGB')
def load(p,af=None,ss=0,t=None):
    c=['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',p,'-vn']+(['-af',af] if af else [])+['-f','f32le','-ac','2','-ar',str(SR),'-']
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
rms=lambda x:np.sqrt((x**2).mean())
def ding(f=1320,d=.45):
    t=np.arange(int(d*SR))/SR;x=(np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t))*np.exp(-t*9)*.09;return np.stack([x,x],1).astype(np.float32)
def whoosh(d=.35):
    n=int(d*SR);x=np.convolve(np.random.RandomState(1).randn(n),np.ones(24)/24,'same')*np.sin(np.linspace(0,np.pi,n))**2*.3;return np.stack([x,x],1).astype(np.float32)
VO=load('hl_clean.wav');V=len(VO)/SR+.1
OFF=glob.glob('/mnt/user-data/uploads/*1000321377.mp4')[0];OS,OD=92.2,3.65
off=load(OFF,ss=OS,t=OD);off*=rms(VO)/rms(off);f=int(.06*SR);off[:f]*=np.linspace(0,1,f)[:,None];off[-f:]*=np.linspace(1,0,f)[:,None]
def offr():
    p=subprocess.run(['ffmpeg','-v','error','-ss',str(OS),'-i',OFF,'-t',str(OD+.3),'-vf','fps=30,scale=-2:478,crop=848:478','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    n=848*478*3;return [Image.frombytes('RGB',(848,478),p[i:i+n]) for i in range(0,len(p)-n+1,n)]
QE=V+OD
segs=[(0,2.4,51,0,424,1.0),(2.4,5.2,57,7.4,424,1.0),(5.2,6.3,52,3,424,1.0),(6.3,V,51,5,424,1.0),(V,QE,None,0,424,1.0)]
FR=[offr() if n is None else frames(n,ss,b-a) for a,b,n,ss,cx,z in segs]
tn=TH.resize((800,450),Image.LANCZOS).convert('RGBA')
bgE=ImageOps.fit(FR[1][0],(135,240)).filter(ImageFilter.GaussianBlur(4)).resize((W,H),Image.BICUBIC).point(lambda v:int(v*.4))
def frame(t,YT):
    if t<QE:
        k=next(i for i,s in enumerate(segs) if t<s[1]);a,b,n,ss,cx,z=segs[k];j=min(int((t-a)*30),len(FR[k])-1)
        fr=base(FR[k][j],cx,z+.08*(t-a)/(b-a));put(fr,LG,750,190)
        put(fr,BIG,40,400) if t<2.0 else put(fr,SM,30,200)
        c=CAP[k];put(fr,c,(W-c.width)/2-(1-ease((t-a)/.3))*900 if k else (W-c.width)/2,1295-c.height)
        ImageDraw.Draw(fr,'RGBA').text((640 if k%2 else 60,1620),'ભારત સેતુ ન્યૂઝ',font=F(36,700),fill=(255,255,255,110))
        bottom(fr)
    else:
        u=t-QE;fr=bgE.copy();put(fr,LG,750,190);put(fr,SM,30,200)
        q=CAP[2];put(fr,q,(W-q.width)/2,570)
        put(fr,tn,140,735+(1-ease(u/.35))*120,ease(u/.35))
        d=ImageDraw.Draw(fr);r=62+int(7*np.sin(u*7));cx,cy=540,960
        d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=RED,outline=WH,width=6);d.polygon([(cx-18,cy-30),(cx-18,cy+30),(cx+32,cy)],fill=WH)
        p=box([('નીચેની લિંક પર ક્લિક કરો' if YT else 'લિંક બાયોમાં છે',62,WH)],w=880,fill=RED,bar=False);put(fr,p,100,1212,ease((u-.2)/.3))
        if YT and u>.5:
            o=13*np.sin(u*9);pts=[(960,1270),(1040,1340),(1030,1470),(910,1550),(720,1585)]
            pts=[(x,y+o*.6) for x,y in pts];tip=[(600,1600+o*.6),(735,1535+o*.6),(742,1645+o*.6)]
            d.line(pts,fill=WH,width=52,joint='curve');d.polygon(tip,fill=RED,outline=WH,width=9);d.line(pts,fill=RED,width=34,joint='curve')
        if not YT: put(fr,box([('પૂરો અહેવાલ YouTube પર',52,DK)],w=880),100,1390,ease((u-.6)/.3))
    return fr
if len(sys.argv)>1:
    sh=Image.new('RGB',(2160,960))
    for i,t in enumerate([1.0,3.5,5.8,7.0,V+1.5,QE+1.5]): sh.paste(frame(t,True).resize((360,640)),(i*360,0))
    sh.crop((0,0,2160,640)).save('build/short.jpg');sys.exit()
for VAR in ('YouTube','Instagram'):
    YT=VAR=='YouTube';cta=load(R+f'assets/brand/cta_{VAR.lower()}.wav');cta*=rms(VO)/rms(cta);TOT=QE+len(cta)/SR+.3
    M=np.zeros((int(TOT*SR),2),np.float32)
    def add(x,t,g=1):
        i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
    add(VO,0);add(off,V);add(cta,QE+.05)
    mu=load(R+'assets/music/sad_bansuri_tanpura_75s.mp3',t=TOT+.5);mu*=.018/rms(mu);add(mu,0)
    for a in (2.4,5.2,V,QE): add(whoosh(),a-.1,.7);add(ding(),a+.2,.7)
    add(ding(660,.7),0,1.0)
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','alimiter=limit=0.85:level=0','build/mix.wav'],input=M.tobytes(),check=True)
    out=f'2_YouTube_Short_Fatepura_Jamai_9x16.mp4' if YT else '3_Instagram_Fatepura_Jamai_9x16.mp4'
    e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i','build/mix.wav','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],stdin=subprocess.PIPE)
    for i in range(int(TOT*30)): e.stdin.write(frame(i/30,YT).tobytes())
    e.stdin.close();e.wait();print(out,TOT)
