import re,sys,subprocess,glob,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
R='/home/claude/bharat-setu-video/';W,H=1920,1080;SR=48000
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
def clip(n): return glob.glob(f'/mnt/user-data/uploads/*10003216{n}.mp4')[0]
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
chain='highpass=f=80,equalizer=f=250:t=q:w=1:g=-2.5,equalizer=f=3200:t=q:w=1:g=3,equalizer=f=9000:t=q:w=1:g=1.5,deesser=i=0.3,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2,aecho=0.8:0.5:18:0.06,loudnorm=I=-16:TP=-1.5'
def load(p,ss=0,t=None):
    c=['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',p,'-vn','-f','f32le','-ac','2','-ar',str(SR),'-']
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
VO=load('long_clean.wav')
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
def still(im,t,dur,c0,c1):
    # c0,c1: (cx,cy,width) in source pixels
    k=ease(t/dur);cx,cy,w=(a+(b-a)*k for a,b in zip(c0,c1));h=w*9/16
    cx=min(max(cx,w/2),im.width-w/2);cy=min(max(cy,h/2),im.height-h/2)
    return im.resize((W,H),Image.LANCZOS,box=(cx-w/2,cy-h/2,cx+w/2,cy+h/2))
def mapframe(t):
    fr=Image.new('RGB',(W,H),(12,22,52));sc=min(1150/(max(xs)-min(xs)),880/(max(ys)-min(ys)))
    T=lambda p:[((x-min(xs))*sc+80,(y-min(ys))*sc+90) for x,y in p]
    d=ImageDraw.Draw(fr);jm=[p for n,pp in P if n=='જામનગર' for p in pp]
    for n,pp in P:
        for p in pp: d.polygon(T(p),fill=(48,66,112),outline=(150,170,215))
    a=ease((t-.2)/.5)
    for p in jm: d.polygon(T(p),fill=tuple(int(c0+(c1-c0)*a) for c0,c1 in zip((48,66,112),(220,30,40))),outline=WH,width=3)
    q=T(max(jm,key=len));cx=sum(x for x,y in q)/len(q);cy=sum(y for x,y in q)/len(q)
    r=30+(t*60)%60;d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=YE,width=5)
    put(fr,card('જામનગર',bs=90,bc=WH,fill=RED),1230,330,ease((t-.4)/.4))
    put(fr,card('31 ડિસેમ્બરની રાત',bs=64),1230,520,ease((t-1.0)/.4))
    put(fr,card('તળાવની પાળ, ગેટ નં. 3 સામે',bs=46),1230,680,ease((t-1.8)/.4))
    return fr
court=ImageOps.fit(Image.open(R+'assets/places/gujarat/court_building_lawn_from_owner.jpg').convert('RGB'),(W,H),Image.LANCZOS)
sng=Image.open(R+'assets/people/harsh_sanghavi_dycm_cutout.png').convert('RGBA');sng=sng.crop(sng.getbbox());sng=sng.resize((int(sng.width*960/sng.height),960),Image.LANCZOS)
def minister(t):
    fr=Image.new('RGB',(W,H),(246,244,240));d=ImageDraw.Draw(fr);d.rectangle((1180,0,W,H),fill=NAVY)
    put(fr,sng,1550-sng.width/2+int((1-ease(t/.4))*200),H-70-sng.height)
    put(fr,card('ગૃહ વિભાગ સંભાળતા નાયબ મુખ્યમંત્રી',bs=44,bc=NAVY),70,190,ease(t/.4))
    put(fr,card('હર્ષ સંઘવીજી,',bs=90),70,350,ease((t-.4)/.4))
    put(fr,card('નકલી સાહેબ','આટલી સહેલાઈથી કેમ બને?',bs=82,ss=58,bc=WH,fill=RED),70,560,ease((t-2.4)/.4))
    return fr
def police_q(fr,t):
    put(fr,card('જામનગર પોલીસ, જવાબ આપો!',bs=60,bc=WH,fill=RED),70,520,ease(t/.3))
    put(fr,card('આ રોફ કેટલા દિવસથી?',bs=70),70,680,ease((t-.6)/.3))
    put(fr,card('કોણ કોણ છેતરાયું?',bs=70),70,830,ease((t-2.6)/.3))
def lawframe(fr,t):
    fr=Image.blend(fr,Image.new('RGB',(W,H),(8,12,30)),.38)
    put(fr,card('કઈ કલમ? કેટલી સજા?','ભારતીય ન્યાય સંહિતા (BNS)  •  આરોપ, સાબિત થવાનો બાકી',bs=60,ss=34,bc=NAVY),70,60,ease(t/.3))
    rows=[('204: સરકારી અધિકારી બનવું','6 મહિનાથી 3 વર્ષ કેદ + દંડ',.8),('205: રાજ્યસેવકનો પોશાક / નિશાની','3 મહિના, ₹5,000 અથવા બંને',2.9),('336(2): બનાવટ','2 વર્ષ, દંડ અથવા બંને',4.6),('337: સરકારી ઓળખપત્રની બનાવટ','7 વર્ષ સુધી કેદ + દંડ',6.8)]
    for i,(x,y,at) in enumerate(rows): put(fr,card(x,y,bs=50,ss=40),70,240+i*180,ease((t-at)/.35))
    return fr
def C_(a,b,s=40): return card(a,b,bs=68,ss=s)
def seg(a,b,kind,**k): return dict(a=a,b=b,kind=kind,**k)
V=lambda a,b,n,ss,c=None,**k: seg(a,b,'vid',n=n,ss=ss,card=c,**k)
S=lambda a,b,im,c0,c1,c=None,**k: seg(a,b,'still',im=im,c0=c0,c1=c1,card=c,**k)
HL=[V(0,2.25,'35',3.0,card('જામનગરમાં નવા સાહેબ!','જિ. જામનગર  •  ગુજરાત',bs=92,ss=46)),
 S(2.25,5.65,EV2,(424,239,848),(560,320,500),card('કમરે બંદૂક, રોફ IPSનો!',bs=88,bc=WH,fill=RED)),
 S(5.65,7.65,EV1,(430,330,600),(430,330,460),card('કાર્ડમાંથી શું નીકળ્યું?',bs=88)),
 V(7.65,9.15,'33',2.0,card('જુઓ પૂરો અહેવાલ',bs=96,bc=WH,fill=RED))]
BODY=[V(0,5.3,'34',1.0,C_('પોતાને ગણાવતા હતા IPS','2023 બેચ  •  (પોલીસ મુજબ આરોપ)')),
 V(5.3,9.44,'43',1.0,C_('પ્રોબેશન પર ASP?','જામનગરમાં')),
 V(9.44,13.5,'36',1.0,card('ન પરીક્ષા, ન તાલીમ!',bs=88,bc=WH,fill=RED)),
 seg(13.5,18.2,'map'),
 V(18.2,25.4,'35',0.0,C_('SOGએ ઝડપ્યો','તેજશ રમેશભાઈ શર્મા (આરોપી)')),
 S(25.4,28.25,EV2,(600,300,560),(700,330,380),card('બેચ મોટી, ને દર્શન ખોટા!',bs=80,bc=WH,fill=RED)),
 S(28.25,33.25,EV2,(424,239,848),(424,250,720),C_('પોલીસને શું મળ્યું?','ઓળખકાર્ડ  •  2 આધાર  •  3 મોબાઈલ')),
 V(33.25,37.5,'39',2.0,C_('એક નામ, બે આધાર?','પોલીસ મુજબ')),
 S(37.5,39.56,EV2,(424,300,700),(424,320,520),card('અસલી વાત હજી બાકી છે!',bs=88,bc=WH,fill=RED)) ,
 S(39.56,47.45,EV1,(420,330,640),(425,335,450),C_('હથિયાર લાઇસન્સ જેવું કાર્ડ','અસલી કે નકલી? હજી જાહેર નથી')),
 S(47.45,49.2,EV1,(425,335,450),(425,335,420),card('આ કાર્ડ બનાવ્યું કોણે?',bs=88,bc=WH,fill=RED)),
 seg(49.2,63.2,'law'),
 V(63.2,69.3,'58',0.0,C_('બાતમી મળી','ડોરીયા  •  ચાવડા  •  ઝાલા  •  વૈષ્ણવ')),
 V(69.3,74.1,'57',0.0,C_('SOG ટીમ','PI વી.જે. રાઠોડ  •  PSI એ.વી. ખેર')),
 V(74.1,79.45,'48',1.0,C_('જૂન 2026, અમદાવાદ','નકલી IPS પકડાયો  •  સ્રોત: TV9 ગુજરાતી')),
 V(79.45,83.6,'48',6.4,C_('ડિસેમ્બર 2026, સાસણ','નકલી IPS સિંહદર્શને  •  સ્રોત: ગુજરાત ફર્સ્ટ')),
 seg(83.6,90.85,'min'),
 V(90.85,95.55,'37',0.0,police_q),
 V(95.55,100.16,'33',8.0,card('અસ્લમ ગાહા','અમરેલી સહયોગી પત્રકાર  •  ભારત સેતુ',bs=72,bc=NAVY))]
CLV=load(R+'assets/brand/closing_voice_youtube.wav');CL_D=len(CLV)/SR+.6
chipP=card('જામનગર','ગુજરાત',bs=54,ss=30)
def chrome(fr,t,wm=True):
    d=ImageDraw.Draw(fr,'RGBA')
    d.rectangle((0,H-70,1250,H),fill=WH);d.rectangle((1250,H-70,W,H),fill=RED)
    d.text((625,H-35),'ભારત સેતુ ન્યૂઝ',font=F(38),fill=RED,anchor='mm');d.text((1585,H-35),'જામનગર, ગુજરાત',font=F(36),fill=WH,anchor='mm')
    if wm:
        x,y=[(90,200),(1300,300),(90,420),(850,60)][int(t//5)%4];d.text((x,y),'ભારત સેતુ ન્યૂઝ',font=F(34,700),fill=(255,255,255,90))
    put(fr,LG,W-LG.width-30,20)
def scene(s,sink,hook=False,only=None):
    a,b,k=s['a'],s['b'],s['kind'];N=round(b*30)-round(a*30)
    FR=frames(s['n'],s['ss'],b-a) if k=='vid' else None
    for i in range(N):
        t=i/30;src=next(FR) if FR else None
        if only is not None and i!=only: continue
        if k=='map': fr=mapframe(t)
        elif k=='min': fr=minister(t)
        elif k=='law': fr=lawframe(zoom(court,1.02+.08*t/(b-a)),t)
        elif k=='still': fr=still(s['im'],t,b-a,s['c0'],s['c1'])
        else: fr=zoom(src,1.02+.06*t/(b-a))
        c=s.get('card')
        if callable(c): c(fr,t)
        elif c is not None: put(fr,c,70-(1-ease(t/.35))*900,H-110-c.height)
        if not hook and k in('vid','still'): put(fr,chipP,40,40)
        chrome(fr,a+t,wm=k in('vid','still'))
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

if len(sys.argv)>1:
    ims=[]
    for sg in HL[:3]+BODY:
        got=[]
        class K:
            def write(s,b): got.append(b)
        scene(sg,K(),hook=sg in HL,only=int((round(sg['b']*30)-round(sg['a']*30))*.85));ims.append(Image.frombytes('RGB',(W,H),got[0]))
    sh=Image.new('RGB',(1920,360*((len(ims)+2)//3)))
    for i,m in enumerate(ims): sh.paste(m.resize((640,360)),((i%3)*640,(i//3)*360))
    sh.save('stills.jpg');sys.exit()
e=enc('A.mp4')
for sg in HL: scene(sg,e.stdin,hook=True)
e.stdin.close();e.wait()
e=enc('C.mp4')
for sg in BODY: scene(sg,e.stdin)
endcard(e.stdin);e.stdin.close();e.wait()
mu=load(R+'assets/music/lokdayro_instrumental_90s.mp3')
def bed(x,off=0):
    n=len(x);m=np.tile(mu,((n+off)//len(mu)+2,1))[off:off+n];return x+m*(.025/rms(mu))
def add(M,x,t,g=1):
    i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
SH=load('short_clean.wav')
na=sum(round(s['b']*30)-round(s['a']*30) for s in HL)/30
A=np.zeros((int(na*SR),2),np.float32);add(A,SH[:int(9.15*SR)],0);add(A,ding(660,.7),0,1.2)
for s in HL[1:]: add(A,whoosh(),s['a']-.1);add(A,ding(),s['a']+.2)
A=bed(A)
nbody=sum(round(s['b']*30)-round(s['a']*30) for s in BODY)/30
nc=nbody+int(CL_D*30)/30
C=np.zeros((int(nc*SR),2),np.float32);add(C,VO,0);add(C,CLV,nbody+.25)
for s in BODY[1:]: add(C,whoosh(),s['a']-.1)
for tt in (13.9,28.5,37.7,50.0,52.1,53.8,56.0,86.0,91.2,95.8): add(C,ding(),tt)
C=bed(C,len(A))
for name,x in (('A',A),('C',C)):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','alimiter=limit=0.85:level=0',f'{name}.wav'],input=x.astype(np.float32).tobytes(),check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i','A.mp4','-i','A.wav','-i',R+'assets/brand/BharatSetu_RedIntro_16x9.mp4','-i','C.mp4','-i','C.wav','-filter_complex',
 '[0:v]setsar=1[v0];[2:v]scale=1920:1080,fps=30,setsar=1,format=yuv420p[v1];[2:a]aresample=48000,aformat=channel_layouts=stereo[a1];[3:v]setsar=1[v2];[v0][1:a][v1][a1][v2][4:a]concat=n=3:v=1:a=1[v][a]',
 '-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','1_YouTube_Long_Jamnagar_Nakli_IPS_16x9.mp4'],check=True)
