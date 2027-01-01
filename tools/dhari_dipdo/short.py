import sys,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageOps
src=open('/home/claude/repo/tools/jesar_theme/hl.py').read()
src=src.replace("R='/home/claude/bharat-setu-video/'","R='/home/claude/repo/'")
exec(src[:src.index("BIG=box")])
BIG=box([('રામગઢ',170,RED),('તા. ધારી  •  જિ. અમરેલી',58,DK)],w=1000)
SM=box([('રામગઢ',74,RED),('ધારી  •  અમરેલી',40,DK)],w=560)
REP=box([('અહેવાલ: અસ્લમ ગાહા',46,NAVY),('અમરેલી સહયોગી પત્રકાર, રાજુલા',34,RED)],w=660,center=False)
CAPS=[(0,2.98,box([('વાડીમાંથી દીપડો મળ્યો...',80,RED)],w=980)),
 (2.98,4.3,box([('પણ જીવતો નહીં!',92,WH)],w=940,fill=RED,bar=False)),
 (4.3,5.35,box([('એને થયું શું?',96,RED)],w=900)),
 (5.35,7.35,box([('જંગલની લડાઈ,',80,RED),('કે બીજું કંઈ?',80,DK)],w=940)),
 (7.35,9.15,box([('પ્રાથમિક તારણ તો આવી ગયું',70,DK)],w=980)),
 (9.15,11.6,box([('અસલી જવાબ હજી બાકી!',82,WH)],w=980,fill=RED,bar=False))]
def bottom(fr):
    d=ImageDraw.Draw(fr);d.rectangle((0,H-120,560,H),fill=WH);d.rectangle((560,H-120,W,H),fill=RED)
    d.text((280,H-60),'ભારત સેતુ ન્યૂઝ',font=F(52),fill=RED,anchor='mm');d.text((820,H-60),'ધારી, અમરેલી',font=F(48),fill=WH,anchor='mm')
PH=ImageOps.exif_transpose(Image.open('/mnt/user-data/uploads/6643c9b4-image.jpg')).convert('RGB')
def photo(z,fx,fy):
    pw,ph=PH.size;cw=pw/z;ch=cw*16/9;x=(pw-cw)*fx;y=(ph-ch)*fy
    return PH.resize((W,H),Image.LANCZOS,box=(x,y,x+cw,y+ch))
O1='/mnt/user-data/uploads/e778f39d-1000321259.mp4'
def vid(ss,dur):
    p=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',O1,'-t',str(dur+.4),'-vf','fps=30,scale=848:478','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return [Image.frombytes('RGB',(848,478),p[i:i+848*478*3]) for i in range(0,len(p)-848*478*3+1,848*478*3)]
OF=vid(1.0,2.0)
def base(s,cx,zoom):
    bg=ImageOps.fit(s,(135,240)).filter(ImageFilter.GaussianBlur(4)).resize((W,H),Image.BICUBIC).point(lambda v:int(v*.45))
    bh=920;ch=478/zoom;cw=ch*W/bh;x=min(max(cx-cw/2,0),848-cw);y=(478-ch)/2
    bg.paste(s.resize((W,bh),Image.LANCZOS,box=(x,y,x+cw,y+ch)).filter(ImageFilter.UnsharpMask(2,60,2)),(0,520));return bg
TH=Image.open('1_YouTube_Long_Thumbnail_16x9.jpg').convert('RGB')
def load(p,ss=0,t=None):
    c=['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',p,'-vn','-f','f32le','-ac','2','-ar',str(SR),'-']
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
VO=load('short_clean.wav');QE=len(VO)/SR+.1
rms=lambda x:np.sqrt((x**2).mean())
def ding(f=1320,d=.45):
    t=np.arange(int(d*SR))/SR;x=(np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t))*np.exp(-t*9)*.09;return np.stack([x,x],1).astype(np.float32)
def whoosh(d=.35):
    n=int(d*SR);x=np.convolve(np.random.RandomState(1).randn(n),np.ones(24)/24,'same')*np.sin(np.linspace(0,np.pi,n))**2*.3;return np.stack([x,x],1).astype(np.float32)
still=len(sys.argv)>1
for VAR in ('YouTube','Instagram'):
    YT=VAR=='YouTube';cta=load(R+f'assets/brand/cta_{VAR.lower()}.wav');cta*=rms(VO)/rms(cta);TOT=QE+len(cta)/SR+.25
    M=np.zeros((int(TOT*SR),2),np.float32)
    def add(x,t,g=1):
        i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
    add(VO,0);add(cta,QE)
    mu=load(R+'assets/music/sad_bansuri_tanpura_75s.mp3',ss=8,t=TOT+.5);mu*=.022/rms(mu);add(mu,0)
    for a in (2.98,5.35,7.35,QE): add(whoosh(),a-.1);add(ding(),a+.15)
    add(ding(660,.7),0,1.2)
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','alimiter=limit=0.85:level=0','mix.wav'],input=M.tobytes(),check=True)
    out=f'{"2_YouTube_Short" if YT else "3_Instagram"}_Dhari_Dipdo_9x16.mp4'
    def render(t):
        if t<QE:
            if t<2.98: fr=photo(1.0+.06*t/3,.5,.4)
            elif t<5.35: fr=photo(1.35+.12*(t-2.98)/2.4,.75,.12)
            elif t<7.35: fr=base(OF[min(int((t-5.35)*30),len(OF)-1)],424,1.0+.08*(t-5.35)/2)
            else: fr=photo(1.25-.12*(t-7.35)/4.3,.4,.55)
            put(fr,LG,750,190)
            if t<2.0: put(fr,BIG,40,410)
            else: put(fr,SM,30,200)
            if 3.0<t<5.9: put(fr,REP,30,420,ease((t-3)/.3))
            for a,b,c in CAPS:
                if a<=t<b: put(fr,c,(W-c.width)/2-((1-ease((t-a)/.25))*900 if a else 0),1285-c.height)
            d=ImageDraw.Draw(fr,'RGBA')
            if t>3: 
                wx,wy=[(60,1360),(640,1440),(330,1480)][int(t//3)%3];d.text((wx,wy),'ભારત સેતુ ન્યૂઝ',font=F(36,700),fill=(255,255,255,120))
            bottom(fr)
        else:
            u=t-QE;fr=photo(1.0,.5,.4).filter(ImageFilter.GaussianBlur(14)).point(lambda v:int(v*.4));put(fr,LG,750,190);put(fr,SM,30,200)
            q=box([('ઇનફાઇટ...',80,RED),('કે બીજું કંઈ?',80,DK)],w=900);put(fr,q,90,470)
            tn=TH.resize((800,450),Image.LANCZOS).convert('RGBA');put(fr,tn,140,735+(1-ease(u/.35))*120,ease(u/.35))
            d=ImageDraw.Draw(fr);r=62+int(7*np.sin(u*7));cx,cy=540,960
            d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=RED,outline=WH,width=6);d.polygon([(cx-18,cy-30),(cx-18,cy+30),(cx+32,cy)],fill=WH)
            p=box([('નીચેની લિંક પર ક્લિક કરો' if YT else 'બાયોમાં આપેલી લિંક પર ક્લિક કરો',62,WH)],w=920,fill=RED,bar=False);put(fr,p,80,1212,ease((u-.2)/.3))
            if YT and u>.5:
                o=13*np.sin(u*9);pts=[(960,1270),(1040,1340),(1030,1470),(910,1550),(720,1585)]
                pts=[(x,y+o*.6) for x,y in pts];tip=[(600,1600+o*.6),(735,1535+o*.6),(742,1645+o*.6)]
                d.line(pts,fill=WH,width=52,joint='curve');d.polygon(tip,fill=RED,outline=WH,width=9);d.line(pts,fill=RED,width=34,joint='curve')
            if not YT: put(fr,box([('પૂરો અહેવાલ YouTube પર',52,DK)],w=880),100,1390,ease((u-.6)/.3))
        return fr
    if still:
        ts=[1.0,3.6,4.8,6.4,8.2,10.5,QE+1.5]
        g=Image.new('RGB',(360*4,640*2))
        for i,t in enumerate(ts): g.paste(render(t).resize((360,640)),((i%4)*360,(i//4)*640))
        g.save(f'st_{VAR}.jpg',quality=88);continue
    e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i','mix.wav','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-shortest','-movflags','+faststart',out],stdin=subprocess.PIPE)
    for i in range(int(TOT*30)): e.stdin.write(render(i/30).tobytes())
    e.stdin.close();e.wait();print(out,TOT)
