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
def clip(n): return glob.glob(f'/mnt/user-data/uploads/*10003195{n}.mp4')[0]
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
    bh=[p for n,pp in P if n=='ભાવનગર' for p in pp]
    for n,pp in P:
        for p in pp: d.polygon(T(p),fill=(48,66,112),outline=(150,170,215))
    a=ease((t-.3)/.5)
    for p in bh: d.polygon(T(p),fill=tuple(int(c0+(c1-c0)*a) for c0,c1 in zip((48,66,112),(220,30,40))),outline=WH,width=3)
    q=max(bh,key=len);q=T(q);cx=sum(x for x,y in q)/len(q);cy=sum(y for x,y in q)/len(q)
    r=30+(t*60)%60;d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=YE,width=5)
    put(fr,card('ભાવનગર જિલ્લો',bs=66),1230,330,ease((t-.5)/.4))
    put(fr,card('જેસર તાલુકો',bs=66),1230,480,ease((t-1.2)/.4))
    put(fr,card('શાંતિનગર ગામ',bs=82,bc=WH,fill=RED),1230,630,ease((t-2.0)/.4))
    return fr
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
HE=8.93;CL=61.19
# (start,end,kind,clip,ss,card)
HL=[(0,2.7,60,.6,None),(2.7,5.25,61,0.5,card('રાતની રાહ પણ નહીં!',bs=96,bc=WH,fill=RED)),(5.25,7.1,59,3.0,card('પહેલાં ક્યાં ક્યાં?',bs=96)),(7.1,HE,60,6.0,card('જુઓ પૂરો અહેવાલ',bs=96,bc=WH,fill=RED))]
HL[0]=(0,2.7,60,.6,card('ધોળા દિવસે દીપડાનો હુમલો!','શાંતિનગર  •  તા. જેસર  •  જિ. ભાવનગર',bs=92,ss=46))
def inc(name,fact,source): return card(name,fact,bs=84,ss=52),card('અગાઉ જેસર તાલુકામાં',bs=44,bc=WH,fill=RED),card('અહેવાલ: '+source,bs=30,bc=DK)
BODY=[(HE,12.45,'map',0,0,None),
 (12.45,18.05,60,2.0,card('ધોળા દિવસે માનવી પર હુમલો','ગામમાં ફફડાટ')),
 (18.05,23.2,61,2.0,card('ખેતરે જવું કે ઘરે પૂરાઈ રહેવું?','ખેડૂતો સામે સવાલ',bs=70)),
 (23.2,29.35,62,1.0,card('પાંજરું આવશે?','કે ખાલી આશ્વાસન?',bs=88,ss=54)),
 (29.35,31.7,59,0.5,card('અસલી વાત હજી બાકી છે!',bs=88,bc=WH,fill=RED)),
 (31.7,34.8,61,7.0,inc('ચિરોડા','રાત્રે 2 વાગ્યે દીપડો ઘરમાં ઘૂસ્યો','ગુજરાત સમાચાર')),
 (34.8,40.3,59,5.0,inc('કરલા','વંડી ઠેકીને 7 ઘેટાં-બકરાં માર્યાં','ગુજરાત સમાચાર')),
 (40.3,43.15,61,10.0,inc('ઉગલવાણ','ધોળા દિવસે ખેતરોમાં દેખાયો','અકિલા')),
 (43.15,48.55,61,13.5,card('દીપડો ગામેગામ, ને તંત્ર?','કદાચ આમંત્રણની રાહ જુએ છે!')),
 (48.55,57.55,'min',0,0,None),
 (57.55,CL,62,5.0,card('અસ્લમ ગાહા','અમરેલી સહયોગી પત્રકાર  •  ભારત સેતુ',bs=72,bc=NAVY))]
CL_D=len(VO)/SR-CL+.6
minp=Image.open(R+'assets/people/arjun_modhwadia_van_mantri.png').convert('RGBA');minp=minp.resize((int(minp.width*1000/minp.height),1000),Image.LANCZOS)
MC=[card('વન મંત્રી અર્જુન મોઢવાડિયા',bs=60,bc=NAVY),card('દીપડાને સરનામું ખબર છે,','તમારા અધિકારીઓને ખબર છે?',bs=62,ss=56),card('કોમેન્ટમાં લખો','તમારા ગામમાં દીપડો દેખાય છે?',bs=72,ss=46,bc=WH,fill=RED)]
def minister(t,abs_t):
    fr=Image.new('RGB',(W,H),(246,244,240));d=ImageDraw.Draw(fr);d.rectangle((1180,0,W,H),fill=(14,30,80))
    put(fr,minp,1220+int((1-ease(t/.4))*200),210)
    put(fr,MC[0],70,220,ease(t/.4))
    if abs_t<54.4: put(fr,MC[1],70,480,ease((t-1.4)/.4))
    else: put(fr,MC[2],70,500,ease((abs_t-54.4)/.4))
    return fr
def chrome(fr,t,wm=True):
    d=ImageDraw.Draw(fr,'RGBA')
    d.rectangle((0,H-70,1250,H),fill=WH);d.rectangle((1250,H-70,W,H),fill=RED)
    d.text((625,H-35),'ભારત સેતુ ન્યૂઝ',font=F(38),fill=RED,anchor='mm');d.text((1585,H-35),'જેસર, ભાવનગર',font=F(36),fill=WH,anchor='mm')
    if wm:
        x,y=[(90,200),(1300,420),(120,480),(900,120)][int(t//5)%4];d.text((x,y),'ભારત સેતુ ન્યૂઝ',font=F(34,700),fill=(255,255,255,100))
    put(fr,LG,W-LG.width-30,20)
chipP=card('શાંતિનગર','તા. જેસર  •  જિ. ભાવનગર',bs=54,ss=30)
def scene(seg,sink,hook=False):
    a,b,n,ss,c=seg[:5] if len(seg)==6 else seg[:5]
    if len(seg)==6: c=seg[5] if seg[2] in ('map','min') else seg[4]
    N=round(b*30)-round(a*30)
    FR=frames(n,ss,b-a) if isinstance(n,int) else None
    for i in range(N):
        t=i/30;abs_t=a+t
        if n=='map': fr=mapframe(t)
        elif n=='min': fr=minister(t,abs_t)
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
    for seg in [HL[0],BODY[0],BODY[3],BODY[6],BODY[9],BODY[10]]:
        got=[]
        class K:
            def write(s,b): got.append(b)
        scene(seg,K(),hook=seg in HL);ims.append(Image.frombytes('RGB',(W,H),got[int(len(got)*.75)]))
    got=[];endcard(K());ims.append(Image.frombytes('RGB',(W,H),got[-1]))
    s=Image.new('RGB',(1280,1440))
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
for s in BODY: add(C,whoosh(),max(0,s[0]-HE-.1))
for tt in (13.8,31.9,35.0,40.5,54.6,57.8): add(C,ding(),tt-HE)
C=bed(C,len(A))
for name,x in (('A',A),('C',C)):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','alimiter=limit=0.85:level=0',f'{name}.wav'],input=x.astype(np.float32).tobytes(),check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i','A.mp4','-i','A.wav','-i',R+'assets/brand/BharatSetu_RedIntro_16x9.mp4','-i','C.mp4','-i','C.wav','-filter_complex',
 '[0:v]setsar=1[v0];[2:v]scale=1920:1080,fps=30,setsar=1,format=yuv420p[v1];[2:a]aresample=48000,aformat=channel_layouts=stereo[a1];[3:v]setsar=1[v2];[v0][1:a][v1][a1][v2][4:a]concat=n=3:v=1:a=1[v][a]',
 '-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','1_YouTube_Long_Jesar_Dipdo_16x9.mp4'],check=True)
