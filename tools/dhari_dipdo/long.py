import re,sys,subprocess,glob,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
R='/home/claude/repo/';W,H=1920,1080;SR=48000
RED=(196,18,30);DK=(30,30,36);NAVY=(14,30,80);WH=(255,255,255);YE=(255,214,0)
def F(s,w=900): return ImageFont.truetype(R+f'tools/fonts/NotoGuj{w}.ttf',s,layout_engine=ImageFont.Layout.RAQM)
logo=Image.open(R+'assets/brand/bharat_setu_logo.png').convert('RGBA');logo=logo.crop(logo.getbbox())
def lg(w):
    l=logo.resize((w,int(logo.height*w/logo.width)),Image.LANCZOS);im=Image.new('RGBA',(l.width+30,l.height+30));s=Image.new('RGBA',im.size);s.paste((0,0,0,160),(15,19),l.getchannel('A'));im=s.filter(ImageFilter.GaussianBlur(7));im.alpha_composite(l,(15,15));return im
LG=lg(250)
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

PH=ImageOps.exif_transpose(Image.open('/mnt/user-data/uploads/6643c9b4-image.jpg')).convert('RGB').rotate(90,expand=True)
def clipf(n): return '/mnt/user-data/uploads/'+n
def frames(n,ss,dur):
    p=subprocess.Popen(['ffmpeg','-v','error','-stream_loop','-1','-ss',str(ss),'-i',n,'-t',str(dur+.4),'-vf','fps=30,scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,unsharp=5:5:0.5','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    size=W*H*3;last=None
    for _ in range(int(dur*30)+3):
        x=p.stdout.read(size)
        if len(x)==size: last=Image.frombytes('RGB',(W,H),x)
        yield last
O1=clipf('e778f39d-1000321259.mp4');O2=clipf('26a8991c-1000321260.mp4')
def zoom(im,z,fx=.5,fy=.5):
    w,h=W/z,H/z;x=(W-w)*fx;y=(H-h)*fy;return im.resize((W,H),Image.BILINEAR,box=(x,y,x+w,y+h))
PW=ImageOps.fit(PH,(W,H),Image.LANCZOS)
PFULL=ImageOps.fit(PH,(135,76)).filter(ImageFilter.GaussianBlur(3)).resize((W,H),Image.BICUBIC).point(lambda v:int(v*.4))
f=PH.resize((1900,int(PH.height*1900/PH.width)),Image.LANCZOS);PFULL.paste(f,(10,(H-f.height)//2-20))
# map
src=open(R+'website/map.js').read()
MAP=[(n,d) for n,d in re.findall(r'\["([^"]+)",\s*\d+,\s*\d+,\s*"([^"]+)"',src)]
def polys(d):
    return [list(zip(n[0::2],n[1::2])) for n in ([float(v) for v in re.findall(r'-?\d+\.?\d*',s)] for s in d.split('M')) if len(n)>5]
P=[(n,polys(d)) for n,d in MAP]
xs=[x for _,pp in P for p in pp for x,y in p];ys=[y for _,pp in P for p in pp for x,y in p]
chain='highpass=f=80,equalizer=f=250:t=q:w=1:g=-2.5,equalizer=f=3200:t=q:w=1:g=3,equalizer=f=9000:t=q:w=1:g=1.5,deesser=i=0.3,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2,aecho=0.8:0.5:18:0.06,loudnorm=I=-16:TP=-1.5'
def load(p,ss=0,t=None):
    c=['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',p,'-vn','-f','f32le','-ac','2','-ar',str(SR),'-']
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).reshape(-1,2).copy()

def mapframe(t):
    fr=Image.new('RGB',(W,H),(12,22,52));sc=min(1150/(max(xs)-min(xs)),880/(max(ys)-min(ys)))
    T=lambda p:[((x-min(xs))*sc+80,(y-min(ys))*sc+90) for x,y in p]
    d=ImageDraw.Draw(fr);bh=[p for n,pp in P if n=='અમરેલી' for p in pp]
    for n,pp in P:
        for p in pp: d.polygon(T(p),fill=(48,66,112),outline=(150,170,215))
    a=ease((t-.2)/.5)
    for p in bh: d.polygon(T(p),fill=tuple(int(c0+(c1-c0)*a) for c0,c1 in zip((48,66,112),(220,30,40))),outline=WH,width=3)
    q=T(max(bh,key=len));cx=sum(x for x,y in q)/len(q);cy=sum(y for x,y in q)/len(q)
    r=30+(t*60)%60;d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=YE,width=5)
    put(fr,card('અમરેલી જિલ્લો',bs=66),1230,300,ease((t-.3)/.4))
    put(fr,card('ધારી ગીર','દલખાણીયા રેન્જ',bs=66),1230,450,ease((t-1.0)/.4))
    put(fr,card('રામગઢ ગામ',bs=90,bc=WH,fill=RED),1230,660,ease((t-1.8)/.4))
    return fr
VO=load('long_clean.wav')
rms=lambda x:np.sqrt((x**2).mean())
def ding(f=1320,d=.45):
    t=np.arange(int(d*SR))/SR;x=(np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t))*np.exp(-t*9)*.08;return np.stack([x,x],1).astype(np.float32)
def whoosh(d=.35):
    n=int(d*SR);x=np.convolve(np.random.RandomState(1).randn(n),np.ones(24)/24,'same')*np.sin(np.linspace(0,np.pi,n))**2*.25;return np.stack([x,x],1).astype(np.float32)
HE=13.35
# (start,end,kind,card)
HL=[(0,4.25,'full',card('વાડીમાંથી દીપડો મળ્યો...','રામગઢ  •  તા. ધારી  •  જિ. અમરેલી',bs=92,ss=46)),
    (4.25,7.4,'pz',card('એને થયું શું?',bs=104,bc=WH,fill=RED)),
    (7.4,11.4,'o1',card('પ્રાથમિક તારણ તો આવી ગયું...','અસલી જવાબ હજી બાકી છે',bs=76,ss=54)),
    (11.4,HE,'full',card('જુઓ પૂરો અહેવાલ',bs=100,bc=WH,fill=RED))]
BODY=[(HE,17.25,'map',None),
 (17.25,23.5,'pz2',card('વાડીમાંથી દીપડાનો મૃતદેહ','ગુણુંભાઈ કોટડીયાની વાડી, રામગઢ નજીક',bs=76,ss=46)),
 (23.5,25.9,'full',card('ઉંમર: આશરે 4 થી 5 વર્ષ',bs=80)),
 (25.9,30.9,'pz',card('ઇનફાઇટ?','પ્રાથમિક તારણ: અંદરોઅંદરની લડાઈ',bs=96,ss=48)),
 (30.9,34.95,'o2',card('પોસ્ટમોર્ટમ માટે ખસેડાયો','સાચું કારણ રિપોર્ટ પછી',bs=76,ss=46)),
 (34.95,37.5,'full',card('અસલી વાત હજી બાકી છે!',bs=92,bc=WH,fill=RED)),
 (37.5,44.15,'old',0),
 (44.15,48.45,'old',1),
 (48.45,58.9,'stat',None),
 (58.9,64.1,'o1b',card('જાગ્યા ત્યારથી સવાર...','પણ વન વિભાગમાં સવાર ક્યારે?',bs=80,ss=58)),
 (64.1,69.65,'min',0),
 (69.65,74.1,'min',1),
 (74.1,len(VO)/SR+.3,'o2b',card('અહેવાલ: અસ્લમ ગાહા','અમરેલી સહયોગી પત્રકાર, રાજુલા  •  ભારત સેતુ',bs=76,ss=42,bc=NAVY))]
CL=load(R+'assets/brand/closing_voice_youtube.wav');CL*=rms(VO)/rms(CL);CL_D=len(CL)/SR+.6
minp=Image.open('/home/claude/dhari/minister.png').convert('RGBA');minp=minp.crop(minp.getbbox());minp=minp.resize((int(minp.width*940/minp.height),940),Image.LANCZOS)
def minister(t,k):
    fr=Image.new('RGB',(W,H),(246,244,240));d=ImageDraw.Draw(fr);d.rectangle((1230,0,W,H),fill=NAVY)
    put(fr,minp,1575-minp.width//2+(int((1-ease(t/.4))*200) if k==0 else 0),H-70-minp.height)
    put(fr,card('વન મંત્રી અર્જુન મોઢવાડિયા',bs=60,bc=NAVY),70,230)
    c=card('પીએમ રિપોર્ટ જાહેર થશે?','કે ફાઇલમાં જ સૂઈ જશે?',bs=72,ss=60) if k==0 else card('દલખાણીયામાં ચોકી કોણ કરે છે?','ગીર પૂર્વના અધિકારીઓને સવાલ',bs=62,ss=50,bc=WH,fill=RED)
    put(fr,c,70,500,ease((t-.3)/.4));return fr
def stat(t):
    fr=Image.new('RGB',(W,H),(12,22,52));d=ImageDraw.Draw(fr)
    d.text((960,250),'ગુજરાત: 2023 અને 2024',font=F(70),fill=WH,anchor='mm')
    for x,val,lab,col,st in ((520,456,'દીપડાનાં મોત',(48,66,112),1.4),(1400,153,'અકુદરતી રીતે',RED,6.0)):
        a=ease((t-st)/1.2)
        if t<st: continue
        d.rounded_rectangle((x-370,350,x+370,780),36,fill=col,outline=WH,width=4)
        d.text((x,520),str(int(val*a)),font=F(230),fill=WH if col==RED else YE,anchor='mm');d.text((x,700),lab,font=F(66),fill=WH,anchor='mm')
    d.text((960,880),'સ્રોત: વિધાનસભામાં વન મંત્રીનો જવાબ, માર્ચ 2025 (Oneindia)',font=F(36,700),fill=(190,205,240),anchor='mm')
    return fr
def chrome(fr,t,wm=True):
    d=ImageDraw.Draw(fr,'RGBA')
    d.rectangle((0,H-70,1250,H),fill=WH);d.rectangle((1250,H-70,W,H),fill=RED)
    d.text((625,H-35),'ભારત સેતુ ન્યૂઝ',font=F(38),fill=RED,anchor='mm');d.text((1585,H-35),'ધારી, અમરેલી',font=F(36),fill=WH,anchor='mm')
    if wm:
        x,y=[(90,240),(1300,420),(120,480),(900,200)][int(t//5)%4];d.text((x,y),'ભારત સેતુ ન્યૂઝ',font=F(34,700),fill=(255,255,255,110))
    put(fr,LG,W-LG.width-30,20)
chip=card('રામગઢ','તા. ધારી  •  જિ. અમરેલી',bs=54,ss=30)
def scene(seg,sink,hook=False):
    a,b,k,c=seg;N=round(b*30)-round(a*30)
    src={'o1':(O1,0),'o2':(O2,0),'o1b':(O1,3),'o2b':(O2,5),'old':(O2,2+(c or 0)*4) if k=='old' else None}.get(k)
    FR=frames(src[0],src[1],b-a) if src else None
    for i in range(N):
        t=i/30;u=t/(b-a);vid=False
        if k=='map': fr=mapframe(t)
        elif k=='min': fr=minister(t,c)
        elif k=='stat': fr=stat(t)
        elif k=='full': fr=zoom(PFULL,1+.05*u)
        elif k=='pz': fr=zoom(PW,1.05+.12*u,.15,.4);vid=True
        elif k=='pz2': fr=zoom(PW,1.18-.1*u,.75,.6);vid=True
        else: fr=zoom(next(FR),1.02+.06*u,.5,.4);vid=True
        if k=='old':
            fr=Image.blend(fr,Image.new('RGB',(W,H),(10,14,34)),.72)
            put(fr,card('19 ડિસેમ્બર 2026: અગાઉનો કિસ્સો',bs=52,bc=WH,fill=RED),110,260)
            if c==0:
                put(fr,card('સેમરડી પાસે યુવાન સિંહનો મૃતદેહ','આ જ દલખાણીયા રેન્જ',bs=72,ss=46),110-(1-ease(t/.4))*900,460)
            else:
                put(fr,card('વન વિભાગ: "લડાઈ"',bs=76,bc=NAVY),110,450,ease(t/.3))
                put(fr,card('સ્થાનિકોને શંકા',bs=90,bc=WH,fill=RED),110,640,ease((t-1.4)/.3))
            put(fr,card('સ્રોત: ગુજરાત સમાચાર',bs=34,bc=DK),110,860)
        elif k not in ('map','min','stat'):
            put(fr,c,70-(1-ease(t/.35))*900,H-100-c.height)
        if not hook and k not in ('map','min','stat'): put(fr,chip,40,40)
        chrome(fr,a+t,wm=vid)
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
    got=[]
    class K:
        def write(s,b): got.append(b)
    ims=[]
    for seg in HL+BODY:
        got.clear();scene(seg,K(),hook=seg in HL);ims.append(Image.frombytes('RGB',(W,H),got[int(len(got)*.85)]))
    got.clear();endcard(K());ims.append(Image.frombytes('RGB',(W,H),got[-1]))
    g=Image.new('RGB',(1920,((len(ims)+3)//4)*270))
    for i,x in enumerate(ims): g.paste(x.resize((480,270)),((i%4)*480,(i//4)*270))
    g.save('stills.jpg',quality=88);sys.exit()
e=enc('A.mp4')
for x in HL: scene(x,e.stdin,hook=True)
e.stdin.close();e.wait()
e=enc('C.mp4')
for x in BODY: scene(x,e.stdin)
endcard(e.stdin);e.stdin.close();e.wait()
mu=load(R+'assets/music/sad_bansuri_tanpura_75s.mp3')
def bed(x,off=0):
    n=len(x);m=np.tile(mu,(n//len(mu)+3,1))[off:off+n];return x+m*(.022/rms(mu))
def add(M,x,t,g=1):
    i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
na=sum(round(b*30)-round(a*30) for a,b,*_ in HL)/30
A=np.zeros((int(na*SR),2),np.float32);add(A,VO[:int(HE*SR)],0);add(A,ding(660,.7),0,1.1)
for x in HL[1:]: add(A,whoosh(),x[0]-.1);add(A,ding(),x[0]+.15)
A=bed(A)
nb=sum(round(b*30)-round(a*30) for a,b,*_ in BODY)/30
C=np.zeros((int((nb+int(CL_D*30)/30)*SR),2),np.float32);add(C,VO[int(HE*SR):],0);add(C,CL,nb+.15)
for x in BODY[1:]: add(C,whoosh(),x[0]-HE-.1)
for tt in (19.2,27.9,39.5,49.9,54.5,64.4,74.4): add(C,ding(),tt-HE)
C=bed(C,len(A))
for name,x in (('A',A),('C',C)):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','alimiter=limit=0.85:level=0',f'{name}.wav'],input=x.astype(np.float32).tobytes(),check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i','A.mp4','-i','A.wav','-i',R+'assets/brand/BharatSetu_RedIntro_16x9.mp4','-i','C.mp4','-i','C.wav','-filter_complex',
 '[0:v]setsar=1[v0];[2:v]scale=1920:1080,fps=30,setsar=1,format=yuv420p[v1];[2:a]aresample=48000,aformat=channel_layouts=stereo[a1];[3:v]setsar=1[v2];[v0][1:a][v1][a1][v2][4:a]concat=n=3:v=1:a=1[v][a]',
 '-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','1_YouTube_Long_Dhari_Dipdo_16x9.mp4'],check=True)
