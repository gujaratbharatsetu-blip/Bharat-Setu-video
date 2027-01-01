import re,sys,subprocess,glob,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
R='/home/claude/bharat-setu-video/';W,H=1920,1080;SR=48000
RED=(196,18,30);DK=(30,30,36);NAVY=(14,30,80);WH=(255,255,255);YE=(255,214,0)
def F(s,w=900): return ImageFont.truetype(R+f'tools/fonts/NotoGuj{w}.ttf',s,layout_engine=ImageFont.Layout.RAQM)
logo=Image.open(R+'assets/brand/bharat_setu_logo.png').convert('RGBA');logo=logo.crop(logo.getbbox())
def lg(w):
    l=logo.resize((w,int(logo.height*w/logo.width)),Image.LANCZOS);im=Image.new('RGBA',(l.width+30,l.height+30));s=Image.new('RGBA',im.size);s.paste((0,0,0,160),(15,19),l.getchannel('A'));im=s.filter(ImageFilter.GaussianBlur(7));im.alpha_composite(l,(15,15));return im
def toli(w,h):
    raw=subprocess.run(['ffmpeg','-v','error','-c:v','libvpx-vp9','-i',R+'assets/brand/newyear_2027/logo_toli_welcome.webm','-vf',f'fps=30,scale={w}:{h}','-f','rawvideo','-pix_fmt','rgba','-'],capture_output=True).stdout
    return [Image.frombytes('RGBA',(w,h),raw[i:i+w*h*4]) for i in range(0,len(raw)-w*h*4+1,w*h*4)]
TOLI=toli(490,296)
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
def clip(n): return glob.glob(f'/mnt/user-data/uploads/*10003209{n}.mp4')[0]
def frames(n,ss,dur):
    p=subprocess.Popen(['ffmpeg','-v','error','-stream_loop','-1','-ss',str(ss),'-i',clip(n),'-t',str(dur+.3),'-vf','fps=30,scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,unsharp=5:5:0.5','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    size=W*H*3
    last=None
    for _ in range(int(dur*30)+2):
        b=p.stdout.read(size)
        if len(b)==size: last=Image.frombytes('RGB',(W,H),b)
        yield last
def zoom(im,z):
    w,h=W/z,H/z;return im.resize((W,H),Image.BILINEAR,box=((W-w)/2,(H-h)/2,(W+w)/2,(H+h)/2))
# map
src=open(R+'website/map.js').read()
MAP=[(n,d) for n,d in re.findall(r'\["([^"]+)",\s*\d+,\s*\d+,\s*"([^"]+)"',src)]
def polys(d):
    return [list(zip(n[0::2],n[1::2])) for n in ([float(v) for v in re.findall(r'-?\d+\.?\d*',s)] for s in d.split('M')) if len(n)>5]
P=[(n,polys(d)) for n,d in MAP]
xs=[x for _,pp in P for p in pp for x,y in p];ys=[y for _,pp in P for p in pp for x,y in p]
def mapframe(t):
    fr=Image.new('RGB',(W,H),(12,22,52));sc=min(1150/(max(xs)-min(xs)),880/(max(ys)-min(ys)))
    T=lambda p:[((x-min(xs))*sc+80,(y-min(ys))*sc+90) for x,y in p]
    d=ImageDraw.Draw(fr)
    bh=[p for n,pp in P if n=='જામનગર' for p in pp]
    for n,pp in P:
        for p in pp: d.polygon(T(p),fill=(48,66,112),outline=(150,170,215))
    a=ease((t-.3)/.5)
    for p in bh: d.polygon(T(p),fill=tuple(int(c0+(c1-c0)*a) for c0,c1 in zip((48,66,112),(220,30,40))),outline=WH,width=3)
    q=max(bh,key=len);q=T(q);cx=sum(x for x,y in q)/len(q);cy=sum(y for x,y in q)/len(q)
    r=30+(t*60)%60;d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=YE,width=5)
    put(fr,card('જામનગર',bs=130,bc=WH,fill=RED),1210,480,ease((t-.5)/.4))
    put(fr,card('સસ્તા અનાજની દુકાનો',bs=58),1210,730,ease((t-1.4)/.4))
    return fr
chain='highpass=f=80,equalizer=f=250:t=q:w=1:g=-2.5,equalizer=f=3200:t=q:w=1:g=3,equalizer=f=9000:t=q:w=1:g=1.5,deesser=i=0.3,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2,aecho=0.8:0.5:18:0.06,loudnorm=I=-16:TP=-1.5'
def load(p,ss=0,t=None):
    c=['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',p,'-vn','-f','f32le','-ac','2','-ar',str(SR),'-']
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
VO=load('a/long.wav')
rms=lambda x:np.sqrt((x**2).mean())
def ding(f=1320,d=.45):
    t=np.arange(int(d*SR))/SR;x=(np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t))*np.exp(-t*9)*.09;return np.stack([x,x],1).astype(np.float32)
def whoosh(d=.35):
    n=int(d*SR);x=np.convolve(np.random.RandomState(1).randn(n),np.ones(24)/24,'same')*np.sin(np.linspace(0,np.pi,n))**2*.3;return np.stack([x,x],1).astype(np.float32)
HE=7.8;CL=len(VO)/SR
HL=[(0,3.4,35,1.0,card('નવા વર્ષની ભેટ: બંધ શટર!','જામનગર શહેર',bs=88,ss=46)),(3.4,6.1,41,1.0,card('ગરીબનું અનાજ કોણે અટકાવ્યું?',bs=82,bc=WH,fill=RED)),(6.1,HE,36,9.0,card('જુઓ પૂરો અહેવાલ',bs=96,bc=WH,fill=RED))]
BODY=[(HE,12.8,'map',0,0,None),
 (12.8,16.95,39,1.0,card('85 રેશન દુકાનો બંધ','જામનગર શહેર  •  1 જાન્યુઆરી 2027',bs=88)),
 (16.95,20.6,41,5.0,card('“હડતાળ ચાલુ છે”','દુકાન બહારનું બોર્ડ',bs=88)),
 (20.6,27.6,36,0.5,card('17,000+ દુકાનદાર હડતાળ પર','સમગ્ર ગુજરાત  •  અચોક્કસ મુદત  •  સ્રોત: સંદેશ',bs=76)),
 (27.6,39.25,'dem',0,0,None),
 (39.25,43.95,37,2.0,card('“CMને રૂબરૂ કહ્યું, તોય ઉકેલ નહીં”','દુકાનદારોનો દાવો',bs=66)),
 (43.95,46.2,32,1.0,card('અસલી વાત હજી બાકી છે!',bs=88,bc=WH,fill=RED)),
 (46.2,58.2,'old',0,0,None),
 (58.2,67.8,'math',0,0,None),
 (67.8,73.65,34,1.0,card('બોલ તો વેચાઈ ગયા,','બોર ક્યાં?',bs=80,ss=64)),
 (73.65,82.4,'min',0,0,None),
 (82.4,CL+.5,35,6.0,card('અહેવાલ: અસ્લમ ગાહા','અમરેલી સહયોગી પત્રકાર  •  ભારત સેતુ',bs=72,bc=NAVY))]
clo=load(R+'assets/brand/closing_voice_youtube.wav');CL_D=len(clo)/SR+.3
minp=Image.open(R+'assets/people/ramanbhai_solanki_minister_cutout.png').convert('RGBA');minp=minp.crop(minp.getbbox())
k=min(760/minp.width,760/minp.height);minp=minp.resize((int(minp.width*k),int(minp.height*k)),Image.LANCZOS)
def minister(t,abs_t):
    fr=Image.new('RGB',(W,H),(246,244,240));d=ImageDraw.Draw(fr);d.rectangle((1150,0,W,H),fill=(14,30,80))
    put(fr,minp,1535-minp.width//2+int((1-ease(t/.4))*200),H-70-minp.height)
    put(fr,card('રમણભાઈ સોલંકી','પુરવઠા મંત્રી, ગુજરાત',bs=70,ss=44,bc=NAVY),60,230,ease(t/.4))
    put(fr,card('ગરીબના ઘરે ચૂલો','કોણ સળગાવશે?',bs=80,ss=70),60,500,ease((t-2.0)/.4))
    put(fr,card('બીજી કોઈ વ્યવસ્થા છે ખરી?',bs=60,bc=WH,fill=RED),60,780,ease((t-5.8)/.4))
    return fr
bgd=next(frames(33,1.0,.2)).filter(ImageFilter.GaussianBlur(6)).point(lambda v:int(v*.35))
def dem(t,a):
    fr=bgd.copy();put(fr,card('દુકાનદારોની 5 માંગ',bs=84,bc=WH,fill=RED),90,110,ease(t/.3))
    for i,(tt,x) in enumerate(zip((28.9,29.95,32.5,34.65,36.45),('1. કમિશન વધારો','2. 97% વિતરણની શરત રદ કરો','3. વૃદ્ધ દુકાનદારને સહાયક આપો','4. વજન ઘટ મંજૂર કરો','5. CBDCના નિર્ણય પર ફેરવિચાર'))):
        put(fr,card(x,bs=56),90-(1-ease((a-tt)/.35))*600,300+i*130,ease((a-tt)/.25))
    return fr
def old(t,a):
    fr=bgd.copy();put(fr,card('જૂનો હિસાબ: નવેમ્બર 2025',bs=70,bc=WH,fill=RED),90,120,ease(t/.3))
    put(fr,card('હડતાળ પછી સરકારની ખાતરી',bs=60),90,300,ease((a-48.9)/.35))
    put(fr,card('કમિશન: ₹1.50 થી ₹3 પ્રતિ કિલો',bs=104),90,470,ease((a-50.9)/.35))
    put(fr,card('દરખાસ્ત 15 દિવસમાં નાણાં વિભાગને',bs=64),90,700,ease((a-55.4)/.35))
    put(fr,card('સ્રોત: DeshGujarat, 4 નવેમ્બર 2025',bs=34,bc=DK),90,890,ease((t-1)/.35))
    return fr
def math(t,a):
    fr=bgd.copy();put(fr,card('આજની માંગ',bs=70,bc=WH,fill=RED),90,120,ease(t/.3))
    put(fr,card('₹300 પ્રતિ ક્વિન્ટલ',bs=110),90,300,ease((a-58.9)/.35))
    put(fr,card('= ₹3 પ્રતિ કિલો',bs=130),90,520,ease((a-61.2)/.35))
    put(fr,card('તો એ ફાઇલ ક્યાં પહોંચી?','નાણાં વિભાગમાં, કે અભરાઈ પર?',bs=80,ss=56,bc=WH,fill=RED),90,760,ease((a-63.35)/.35))
    return fr
KIND={'dem':dem,'old':old,'math':math}
def chrome(fr,t,wm=True):
    d=ImageDraw.Draw(fr,'RGBA')
    d.rectangle((0,H-70,1250,H),fill=WH);d.rectangle((1250,H-70,W,H),fill=RED)
    d.text((625,H-35),'ભારત સેતુ ન્યૂઝ',font=F(38),fill=RED,anchor='mm');d.text((1585,H-35),'જામનગર',font=F(36),fill=WH,anchor='mm')
    if wm:
        x,y=[(90,200),(1300,420),(120,480),(900,120)][int(t//5)%4];d.text((x,y),'ભારત સેતુ ન્યૂઝ',font=F(34,700),fill=(255,255,255,100))
    put(fr,TOLI[int(t*30)%len(TOLI)],1422,8)
chipP=card('જામનગર','રેશન દુકાન હડતાળ',bs=54,ss=30)
def scene(seg,sink,hook=False):
    a,b,n,ss,c=seg[:5] if len(seg)==6 else seg[:5]
    if len(seg)==6: c=None
    N=round(b*30)-round(a*30)
    FR=frames(n,ss,b-a) if isinstance(n,int) else None
    for i in range(N):
        t=i/30;abs_t=a+t
        if n=='map': fr=mapframe(t)
        elif n=='min': fr=minister(t,abs_t)
        elif n in KIND: fr=KIND[n](t,abs_t)
        else:
            fr=zoom(next(FR),1.02+.06*t/(b-a))
            if isinstance(c,tuple):
                m,tag,s=c;put(fr,tag,70,560,ease(t/.3));put(fr,m,70-(1-ease((t-.15)/.4))*900,680);put(fr,s,70,920,ease((t-.5)/.3))
            elif c is not None:
                put(fr,c,70-(1-ease(t/.35))*900,H-110-c.height)  
        if not hook and n=='min': pass
        if not hook and isinstance(n,int): put(fr,chipP,40,40)
        chrome(fr,abs_t,wm=isinstance(n,int))
        sink.write(fr.tobytes())
def endcard(sink):
    N=int(CL_D*30)
    for i in range(N):
        t=i/30;fr=Image.new('RGB',(W,H),(250,249,246));d=ImageDraw.Draw(fr)
        big=logo.resize((760,int(logo.height*760/logo.width)),Image.LANCZOS);put(fr,big,(W-760)/2,90,ease(t/.4))
        y=90+big.height+70
        d.text((960,y),'તમારા વિસ્તારના સ્થાનિક સમાચાર માટે',font=F(56),fill=DK,anchor='mm')
        s=1+.03*np.sin(t*5);bw=int(1000*s);d.rounded_rectangle((960-bw/2,y+60,960+bw/2,y+190),65,fill=RED)
        d.text((960,y+125),'સબસ્ક્રાઇબ કરો: ભારત સેતુ ન્યૂઝ',font=F(58),fill=WH,anchor='mm')
        d.text((960,y+270),'જાહેરાત માટે સંપર્ક કરો: 9326358974',font=F(44),fill=NAVY,anchor='mm')
        sink.write(fr.tobytes())
def enc(out):
    return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
if len(sys.argv)>1:  # test stills
    class S:
        def write(s,b): pass
    ims=[]
    for seg in [HL[0],BODY[0],BODY[4],BODY[7],BODY[8],BODY[10],BODY[11]]:
        got=[]
        class K:
            def write(s,b): got.append(b)
        scene(seg,K(),hook=seg in HL);ims.append(Image.frombytes('RGB',(W,H),got[int(len(got)*.75)]))
    got=[];endcard(K());ims.append(Image.frombytes('RGB',(W,H),got[-1]))
    s=Image.new('RGB',(1280,1440),'white')
    for i,m in enumerate(ims): s.paste(m.resize((640,360)),((i%2)*640,(i//2)*360))
    s.save('stills.jpg');sys.exit()
e=enc('A.mp4')
for s in HL: scene(s,e.stdin,hook=True)
e.stdin.close();e.wait()
e=enc('C.mp4')
for s in BODY: scene(s,e.stdin)
endcard(e.stdin);e.stdin.close();e.wait()
# audio
mu=load(R+'assets/music/lokdayro_instrumental_90s.mp3')
def bed(x,off=0):
    n=len(x);m=np.tile(mu,(n//len(mu)+2,1))[off:off+n];return x+m*(.025/rms(mu))
def add(M,x,t,g=1):
    i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
na=sum(round(b*30)-round(a*30) for a,b,*_ in HL)/30
A=np.zeros((int(na*SR),2),np.float32);add(A,VO[:int(HE*SR)],0);add(A,ding(660,.7),0,1.2)
for s in HL[1:]: add(A,whoosh(),s[0]-.1);add(A,ding(),s[0]+.2)
A=bed(A)
nc=(sum(round(b*30)-round(a*30) for a,b,*_ in BODY)+int(CL_D*30))/30
C=np.zeros((int(nc*SR),2),np.float32);add(C,VO[int(HE*SR):],0)
st=(sum(round(b*30)-round(a*30) for a,b,*_ in BODY))/30;add(C,clo*(rms(VO)/rms(clo)),st+.1)
for s in BODY: add(C,whoosh(),max(0,s[0]-HE-.1))
for tt in (12.9,28.9,29.95,32.5,34.65,36.45,50.9,61.2,63.35,75.7,82.5): add(C,ding(),tt-HE)
C=bed(C,len(A))
for name,x in (('A',A),('C',C)):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','alimiter=limit=0.85:level=0',f'{name}.wav'],input=x.astype(np.float32).tobytes(),check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i','A.mp4','-i','A.wav','-i',R+'assets/brand/BharatSetu_RedIntro_16x9.mp4','-i','C.mp4','-i','C.wav','-filter_complex',
 '[0:v]setsar=1[v0];[2:v]scale=1920:1080,fps=30,setsar=1,format=yuv420p[v1];[2:a]aresample=48000,aformat=channel_layouts=stereo[a1];[3:v]setsar=1[v2];[v0][1:a][v1][a1][v2][4:a]concat=n=3:v=1:a=1[v][a]',
 '-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','1_YouTube_Long_Jamnagar_Ration_Hartal_16x9.mp4'],check=True)
