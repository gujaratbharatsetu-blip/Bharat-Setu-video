import re,sys,subprocess,glob,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
R='/tmp/bsr/';W,H=1920,1080;SR=48000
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
V='/mnt/user-data/uploads/1000323007.mp4'
def frames(ss,dur):
    p=subprocess.Popen(['ffmpeg','-v','error','-ss',str(ss),'-i',V,'-t',str(dur+.5),'-vf','fps=30,scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,unsharp=5:5:0.7','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    last=None
    for _ in range(int(dur*30)+2):
        b=p.stdout.read(W*H*3)
        if len(b)==W*H*3: last=Image.frombytes('RGB',(W,H),b)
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
    bh=[p for n,pp in P if n=='કચ્છ' for p in pp]
    for n,pp in P:
        for p in pp: d.polygon(T(p),fill=(48,66,112),outline=(150,170,215))
    a=ease((t-.3)/.5)
    for p in bh: d.polygon(T(p),fill=tuple(int(c0+(c1-c0)*a) for c0,c1 in zip((48,66,112),(220,30,40))),outline=WH,width=3)
    put(fr,card('કચ્છ જિલ્લો',bs=66),1300,330,ease((t-.4)/.4))
    put(fr,card('રાપર તાલુકો',bs=66),1300,480,ease((t-1.1)/.4))
    put(fr,card('રામવાવ ગામ',bs=82,bc=WH,fill=RED),1300,630,ease((t-1.8)/.4))
    put(fr,card('ગૌચર  •  સર્વે નં. ૯૬૬/૨, ૯૬૭, ૯૬૮',bs=46,bc=NAVY),1060,840,ease((t-3.0)/.4))
    return fr
chain='highpass=f=80,equalizer=f=250:t=q:w=1:g=-2.5,equalizer=f=3200:t=q:w=1:g=3,equalizer=f=9000:t=q:w=1:g=1.5,deesser=i=0.3,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2,aecho=0.8:0.5:18:0.06,loudnorm=I=-16:TP=-1.5'
def load(p,ss=0,t=None):
    c=['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',p,'-vn','-f','f32le','-ac','2','-ar',str(SR),'-']
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
VO=load('long_clean.wav');HV=load('hl_clean.wav');CV=load(R+'assets/brand/closing_voice_youtube.wav')
rms=lambda x:np.sqrt((x**2).mean())
def ding(f=1320,d=.45):
    t=np.arange(int(d*SR))/SR;x=(np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t))*np.exp(-t*9)*.09;return np.stack([x,x],1).astype(np.float32)
def whoosh(d=.35):
    n=int(d*SR);x=np.convolve(np.random.RandomState(1).randn(n),np.ones(24)/24,'same')*np.sin(np.linspace(0,np.pi,n))**2*.3;return np.stack([x,x],1).astype(np.float32)

BS,BE,CUT=2.9,15.15,23.4;BD=BE-BS
BITE=load(V,BS,BD)
def lc(a,b=None,**k): return card(a,b,**k)
R_=lambda a,b=None,**k: card(a,b,bc=WH,fill=RED,**k)
HL=[(0,2.45,'v',50.2,R_('રામવાવમાં ગાયનું ઘાસ ગયું ક્યાં?','તા. રાપર  •  જિ. કચ્છ',bs=88,ss=46)),
 (2.45,4.35,'v',20.0,lc('હાઈકોર્ટે કહ્યું, હટાવો!',bs=92)),
 (4.35,6.05,'v',60.0,lc('પોલીસ ફરિયાદ પણ થઈ',bs=92)),
 (6.05,9.55,'v',0.5,R_('તોય ચોથી વાર અનશન!',bs=100)),
 (9.55,10.9,'v',30.0,lc('તંત્ર કરે છે શું?',bs=100)),
 (10.9,len(HV)/SR+.15,'v',88.0,R_('જુઓ પૂરો અહેવાલ',bs=100))]
def insert(w,h):
    return None
cm=Image.open(R+'assets/people/bhupendra_patel_cm_cutout.png').convert('RGBA');cm=cm.crop(cm.getbbox());cm=cm.resize((int(cm.width*940/cm.height),940),Image.LANCZOS)
ml=Image.open('Virendrasinh_Jadeja_Rapar_MLA.jpg').convert('RGB');ml=ImageOps.fit(ml,(620,780),Image.LANCZOS,centering=(.5,.2))
LET=Image.open('/mnt/user-data/uploads/7cb0d3a9-image.jpg').convert('RGB')
LET.paste(LET.crop((585,134,835,160)).filter(ImageFilter.GaussianBlur(11)),(585,134))
LET=LET.resize((int(LET.width*1000/LET.height),1000),Image.LANCZOS)
def leader(t,kind):
    fr=Image.new('RGB',(W,H),(246,244,240));d=ImageDraw.Draw(fr);d.rectangle((1180,0,W,H),fill=NAVY);x=int((1-ease(t/.4))*200)
    if kind=='cm':
        put(fr,cm,1550-cm.width//2+x,H-70-cm.height)
        put(fr,card('મુખ્યમંત્રી ભૂપેન્દ્ર પટેલ',bs=66,bc=NAVY),70,300,ease(t/.4))
        put(fr,card('અરજીની નકલ તમારા કાર્યાલયે','અરજદાર મુજબ રવાના',bs=62,ss=40),70,520,ease((t-1.5)/.4))
    else:
        fr.paste(ml,(1240+x,160));d.rectangle((1240+x,160,1860+x,940),outline=WH,width=8)
        put(fr,card('ધારાસભ્ય વીરેન્દ્રસિંહ જાડેજા','રાપર',bs=60,ss=44,bc=NAVY),70,300,ease(t/.4))
        put(fr,card('મતવિસ્તાર તમારો છે!',bs=80,bc=WH,fill=RED),70,560,ease((t-1.3)/.4))
    return fr
def letter(t):
    fr=Image.new('RGB',(W,H),NAVY);put(fr,LET.convert('RGBA'),70,int(30-40*min(1,t/8)))
    for i,(a,tm) in enumerate([('કલેક્ટર  •  ડી.ડી.ઓ.',.1),('ટી.ડી.ઓ.  •  પંચાયત',1.9),('તાલુકા સ્વાગત',3.1),('જિલ્લા સ્વાગત',4.1)]):
        put(fr,card(a,bs=62),880,280+i*140,ease((t-tm)/.35))
    put(fr,card('અરજદાર: બધે રજૂઆત કરી',bs=56,bc=WH,fill=RED),880,860,ease((t-5.4)/.35))
    return fr
def record(t):
    fr=Image.new('RGB',(W,H),(246,244,240));d=ImageDraw.Draw(fr)
    put(fr,card('જૂનો હિસાબ: 2024',bs=70,bc=WH,fill=RED),120,120,ease(t/.3))
    for i,(n,l,tm) in enumerate([('30','ફરી માપણીમાં દબાણ',.4),('22','લોકો સામે લેન્ડ ગ્રેબિંગ ફરિયાદ',3.4)]):
        a=ease((t-tm)/.4);y=390+i*260
        if a>0:
            d.rounded_rectangle((120,y-110,1800,y+110),30,fill=WH,outline=(210,205,200),width=3)
            d.text((340,y),n,font=F(170),fill=RED,anchor='mm');d.text((600,y),l,font=F(72),fill=DK,anchor='lm')
    d.text((120,930),'સ્રોત: ETV Bharat ગુજરાતી, 10 ડિસેમ્બર 2024',font=F(34,700),fill=NAVY,anchor='lm')
    return fr
M=lambda *a:a
# times on the narration track
BODY=[(0,7.4,'map'),
 (7.4,10.45,'v',50.2,lc('કાગળ પર ગૌચર','ગાયો માટે',bs=88,ss=54)),
 (10.45,14.15,'v',78.2,R_('ચરે છે દબાણકારો!','અરજદારનો આરોપ',bs=88,ss=50)),
 (14.15,19.55,'v',108.0,lc('શિવુભા દેશળજી જાડેજા','1 જાન્યુઆરીથી ભચાઉ પ્રાંત કચેરીએ અનશન',bs=76,ss=44,bc=NAVY)),
 (19.55,CUT,'v',6.0,R_('આંદોલન? ચોથી વાર!','આજે ઉપવાસનો બીજો દિવસ',bs=92,ss=46)),
 ('bite',),
 (CUT,26.05,'v',80.5,lc('હવે જૂનો હિસાબ સાંભળો',bs=84)),
 (26.05,29.2,'v',140.0,lc('હાઈકોર્ટે દબાણ હટાવવા કહ્યું','અહેવાલો મુજબ',bs=72,ss=42,bc=NAVY)),
 (29.2,36.1,'record'),
 (36.1,39.55,'v',160.0,R_('10 થી 14 વર્ષની કેદ','લેન્ડ ગ્રેબિંગ કાયદો: દોષ સાબિત થાય તો',bs=96,ss=44)),
 (39.55,42.3,'v',200.0,lc('તો અરજદાર રસ્તા પર કેમ?',bs=84)),
 (42.3,46.15,'v',240.0,R_('133 દબાણકર્તા','અરજદારનો દાવો',bs=100,ss=48)),
 (46.15,53.9,'letter'),
 (53.9,57.5,'v',96.0,lc('નામ "સ્વાગત"','પણ સમસ્યા હજી દરવાજે!',bs=92,ss=56)),
 (57.5,64.4,'v',83.0,R_('ગાયને ફળ નહીં, ઘાસ જોઈએ!','કહેવત: ધીરજનાં ફળ મીઠાં',bs=82,ss=46)),
 (64.4,66.6,'v',120.0,R_('અસલી સવાલ હજી બાકી!',bs=92)),
 (66.6,71.75,'cm'),
 (71.75,75.4,'mla'),
 (75.4,81.1,'v',50.5,R_('ગૌચર ખાલી ક્યારે?','ભચાઉ પ્રાંત સાહેબ, ઉપવાસ તમારી કચેરીએ છે',bs=96,ss=46)),
 (81.1,len(VO)/SR+.2,'v',60.0,lc('એન. વિશ્વકર્મા','પત્રકાર, ભચાઉ, કચ્છ  •  ભારત સેતુ ન્યૂઝ',bs=82,ss=44,bc=NAVY))]
def chrome(fr,t,wm=True):
    d=ImageDraw.Draw(fr,'RGBA')
    d.rectangle((0,H-70,1250,H),fill=WH);d.rectangle((1250,H-70,W,H),fill=RED)
    d.text((625,H-35),'ભારત સેતુ ન્યૂઝ',font=F(38),fill=RED,anchor='mm');d.text((1585,H-35),'રાપર, કચ્છ',font=F(36),fill=WH,anchor='mm')
    if wm:
        x,y=[(90,200),(1300,420),(120,480),(900,130)][int(t//5)%4];d.text((x,y),'ભારત સેતુ ન્યૂઝ',font=F(34,700),fill=(255,255,255,110),stroke_width=1,stroke_fill=(0,0,0,50))
    put(fr,LG,W-LG.width-30,20)
chipP=card('રામવાવ','તા. રાપર  •  જિ. કચ્છ',bs=50,ss=30)
BCARD=card('શિવુભા દેશળજી જાડેજા','અરજદાર, રામવાવ',bs=70,ss=42,bc=NAVY)
def dur(s): return BD if s[0]=='bite' else s[1]-s[0]
def nf(segs):
    out=[];acc=0
    for s in segs:
        a=round(acc*30);acc+=dur(s);out.append(round(acc*30)-a)
    return out
def scene(s,N,sink,clock):
    kind='bite' if s[0]=='bite' else s[2]
    FR=frames(BS,BD) if kind=='bite' else frames(s[3],s[1]-s[0]) if kind=='v' else None
    for i in range(N):
        t=i/30;wm=False
        if kind=='map': fr=mapframe(t)
        elif kind=='record': fr=record(t)
        elif kind=='letter': fr=letter(t)
        elif kind in('cm','mla'): fr=leader(t,kind)
        else:
            wm=True;f=next(FR)
            fr=zoom(f,1.0 if kind=='bite' else 1.02+.07*t/dur(s))
            c=BCARD if kind=='bite' else s[4]
            put(fr,c,70-(1-ease(t/.35))*900,H-110-c.height);put(fr,chipP,40,40)
        chrome(fr,clock+t,wm)
        sink.write(fr.tobytes())
def endcard(sink,N):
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
    for s in [HL[0]]+BODY:
        got=[]
        class K:
            def write(q,b):
                got.append(b); got[:]=got[-1:]
        scene(s,45,K(),0);ims.append(Image.frombytes('RGB',(W,H),got[-1]).resize((480,270)))
    got=[];endcard(K(),30);ims.append(Image.frombytes('RGB',(W,H),got[-1]).resize((480,270)))
    sh=Image.new('RGB',(1920,270*((len(ims)+3)//4)))
    for i,m in enumerate(ims): sh.paste(m,((i%4)*480,(i//4)*270))
    sh.save('stills.jpg');sys.exit()
HN,BN=nf(HL),nf(BODY)
CN=int((len(CV)/SR+1.2)*30)
e=enc('A.mp4');c=0
for s,n in zip(HL,HN): scene(s,n,e.stdin,c);c+=n/30
e.stdin.close();e.wait()
e=enc('C.mp4');c=0;starts=[]
for s,n in zip(BODY,BN): starts.append(c);scene(s,n,e.stdin,c);c+=n/30
endcard(e.stdin,CN);e.stdin.close();e.wait()
mu=load(R+'assets/music/lokdayro_instrumental_90s.mp3')
def bed(x,off=0,duck=None):
    n=len(x);m=np.tile(mu,(n//len(mu)+2,1))[off:off+n].copy()*(.022/rms(mu))
    if duck: m[int(duck[0]*SR):int(duck[1]*SR)]*=.45
    return x+m
def add(M,x,t,g=1):
    i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
na=sum(HN)/30
A=np.zeros((int(na*SR),2),np.float32);add(A,HV,0);add(A,ding(660,.7),0,1.0)
t=0
for n in HN[:-1]:
    t+=n/30;add(A,whoosh(),t-.1,.7);add(A,ding(),t+.05,.6)
A=bed(A)
nc=(sum(BN)+CN)/30
C=np.zeros((int(nc*SR),2),np.float32)
bi=[i for i,s in enumerate(BODY) if s[0]=='bite'][0];bt=starts[bi]
add(C,VO[:int(CUT*SR)],0);add(C,VO[int(CUT*SR):],bt+BD)
b=BITE*(0.14/rms(BITE));f=int(.08*SR);b[:f]*=np.linspace(0,1,f)[:,None];b[-f:]*=np.linspace(1,0,f)[:,None]
add(C,b,bt)
for s,st in zip(BODY,starts):
    if st>0: add(C,whoosh(),st-.1,.6)
    if s[0]!='bite' and s[2] in ('record','letter','cm','mla','map'): add(C,ding(),st+.4,.7)
end=sum(BN)/30;add(C,CV,end+.4);add(C,ding(880,.6),end,.8)
C=bed(C,len(A),(bt,bt+BD))
for name,x in (('A',A),('C',C)):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','alimiter=limit=0.85:level=0',f'{name}.wav'],input=x.astype(np.float32).tobytes(),check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i','A.mp4','-i','A.wav','-i',R+'assets/brand/BharatSetu_RedIntro_16x9.mp4','-i','C.mp4','-i','C.wav','-filter_complex',
 '[0:v]setsar=1[v0];[2:v]scale=1920:1080,fps=30,setsar=1,format=yuv420p[v1];[2:a]aresample=48000,aformat=channel_layouts=stereo[a1];[3:v]setsar=1[v2];[v0][1:a][v1][a1][v2][4:a]concat=n=3:v=1:a=1[v][a]',
 '-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','1_YouTube_Long_Ramvav_Gauchar_16x9.mp4'],check=True)
print('intro at',na,'bite at',na+4+bt)
