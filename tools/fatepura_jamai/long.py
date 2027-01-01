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
def clip(n): return glob.glob(f'/mnt/user-data/uploads/*10003213{n}.mp4')[0]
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
    d=ImageDraw.Draw(fr);bh=[p for n,pp in P if n=='દાહોદ' for p in pp]
    for n,pp in P:
        for p in pp: d.polygon(T(p),fill=(48,66,112),outline=(150,170,215))
    a=ease((t-.3)/.5)
    for p in bh: d.polygon(T(p),fill=tuple(int(c0+(c1-c0)*a) for c0,c1 in zip((48,66,112),(220,30,40))),outline=WH,width=3)
    q=T(max(bh,key=len));cx=sum(x for x,y in q)/len(q);cy=sum(y for x,y in q)/len(q)
    r=30+(t*60)%60;d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=YE,width=5)
    put(fr,card('દાહોદ જિલ્લો',bs=66),1230,300,ease((t-.4)/.4))
    put(fr,card('ફતેપુરા તાલુકો',bs=66),1230,460,ease((t-1.1)/.4))
    put(fr,card('ડુંગરાના પાણી ગામ',bs=62,bc=WH,fill=RED),1180,620,ease((t-2.4)/.4))
    return fr
def timeline(a):  # a = narration time
    fr=Image.new('RGB',(W,H),(246,244,240));d=ImageDraw.Draw(fr)
    d.text((110,200),'શું બન્યું? ઘટનાક્રમ',font=F(72),fill=RED,anchor='lm')
    d.text((1810,200),'ગ્રાફિક્સ',font=F(30,700),fill=(120,120,126),anchor='rm')
    steps=[(8.2,'28 ડિસેમ્બર','પત્નીને લેવા સાસરીમાં ગયા'),(11.2,'નાની ચરોલી','શકવાડા જતા રસ્તે ગંભીર ઘાયલ મળ્યા'),(15.6,'હોસ્પિટલ','108 › ફતેપુરા › ઝાયડસ, દાહોદ'),(19.6,'29 ડિસેમ્બર','સારવાર દરમિયાન મોત')]
    d.rectangle((150,300,162,300+int(600*ease((a-8.2)/12))),fill=NAVY)
    for i,(t0,h,txt) in enumerate(steps):
        k=ease((a-t0)/.4)
        if k<=0: continue
        y=350+i*165;x=240+int((1-k)*600);d.ellipse((126,y-30,186,y+30),fill=RED,outline=WH,width=6)
        d.rounded_rectangle((x,y-62,x+1560,y+62),22,fill=WH);d.rounded_rectangle((x,y-62,x+18,y+62),9,fill=RED)
        d.text((x+56,y),h,font=F(54),fill=RED,anchor='lm');d.text((x+520,y),txt,font=F(48,700),fill=DK,anchor='lm')
    return fr
court=ImageOps.fit(Image.open(R+'assets/places/gujarat/court_building_lawn_from_owner.jpg').convert('RGB'),(W,H),Image.LANCZOS)
def law(a,t):
    fr=zoom(court,1.0+.006*t)
    put(fr,card('BNS કલમ 103(1): હત્યા','ભારતીય ન્યાય સંહિતા',bs=64,ss=38,bc=WH,fill=RED),70,560,ease(t/.35))
    put(fr,card('ફાંસી અથવા આજીવન કેદ','સાથે દંડ પણ',bs=84,ss=52),70,750,ease((a-39.6)/.35))
    if a>=42.2: put(fr,card('આરોપ હજી કોર્ટમાં સાબિત થવાનો બાકી',bs=50,bc=NAVY),70,380,ease((a-42.2)/.35))
    return fr
def stats(a,t):
    fr=Image.new('RGB',(W,H),(14,30,80));d=ImageDraw.Draw(fr)
    d.text((960,220),'ગુજરાતમાં હત્યાના કેસ, વર્ષ 2023',font=F(62),fill=WH,anchor='mm')
    d.text((960,480),str(int(968*ease((a-53.0)/2.0))),font=F(300),fill=YE,anchor='mm')
    d.text((960,690),'સ્રોત: NCRB, Crime in India 2023',font=F(36,700),fill=(190,205,240),anchor='mm')
    c=card('ઘણાંનું મૂળ? નજીવી તકરાર!',bs=72,bc=WH,fill=RED);put(fr,c,(W-c.width)/2,790,ease((a-57.0)/.35))
    return fr
minp=Image.open(R+'assets/people/harsh_sanghavi_dycm_cutout.png').convert('RGBA');minp=minp.crop(minp.getbbox());minp=minp.resize((int(minp.width*1000/minp.height),1000),Image.LANCZOS)
MC=[card('ગૃહમંત્રી હર્ષ સંઘવી',bs=64,bc=NAVY),card('હાથકડી તો ગુના પછી...','પહેલાં રોકવાની વ્યવસ્થા ક્યાં?',bs=68,ss=52)]
def minister(a,t):
    fr=Image.new('RGB',(W,H),(246,244,240));d=ImageDraw.Draw(fr);d.rectangle((1180,0,W,H),fill=NAVY)
    put(fr,minp,1450-minp.width//2+int((1-ease(t/.4))*200),H-70-1000)
    put(fr,MC[0],70,260,ease(t/.4));put(fr,MC[1],70,520,ease((a-63.3)/.4))
    return fr
def chrome(fr,t,wm=True):
    d=ImageDraw.Draw(fr,'RGBA')
    d.rectangle((0,H-70,1250,H),fill=WH);d.rectangle((1250,H-70,W,H),fill=RED)
    d.text((625,H-35),'ભારત સેતુ ન્યૂઝ',font=F(38),fill=RED,anchor='mm');d.text((1585,H-35),'ફતેપુરા, દાહોદ',font=F(36),fill=WH,anchor='mm')
    if wm:
        x,y=[(90,200),(1300,420),(90,420),(800,90)][int(t//5)%4];d.text((x,y),'ભારત સેતુ ન્યૂઝ',font=F(34,700),fill=(255,255,255,100))
    put(fr,LG,W-LG.width-30,20)
chipP=card('ડુંગરાના પાણી','તા. ફતેપુરા  •  જિ. દાહોદ',bs=48,ss=30)
OFF=glob.glob('/mnt/user-data/uploads/*1000321377.mp4')[0]
def off_frames(ss,dur):
    p=subprocess.Popen(['ffmpeg','-v','error','-ss',str(ss),'-i',OFF,'-t',str(dur+.3),'-vf','fps=30,scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    last=None
    while True:
        b=p.stdout.read(W*H*3)
        if len(b)==W*H*3: last=Image.frombytes('RGB',(W,H),b)
        yield last
# seg: (dur, kind, narration_start, clip, ss, card)
def scene(seg,sink,gt,hook=False,only=None):
    N=seg[0];dur,kind,a0,n,ss,c=N/30,seg[1],seg[2],seg[3],seg[4],seg[5]
    FR=frames(n,ss,dur) if kind=='clip' else off_frames(ss,dur) if kind=='off' else None
    for i in range(N):
        t=i/30;a=a0+t
        if FR is not None: src=next(FR)
        if only is not None and i!=int(N*only): continue
        if kind=='map': fr=mapframe(a)
        elif kind=='time': fr=timeline(a)
        elif kind=='law': fr=law(a,t)
        elif kind=='stats': fr=stats(a,t)
        elif kind=='min': fr=minister(a,t)
        else:
            fr=zoom(src,1.01+.05*t/max(dur,1)) if kind=='clip' else src.copy()
            if c is not None: put(fr,c,70-(1-ease(t/.35))*900,H-110-c.height)
        if kind in ('clip','off') and not hook: put(fr,chipP,40,40)
        chrome(fr,gt+t,wm=kind=='clip'); sink.write(fr.tobytes())
def endcard(sink,dur):
    for i in range(int(dur*30)):
        t=i/30;fr=Image.new('RGB',(W,H),(250,249,246));d=ImageDraw.Draw(fr)
        big=logo.resize((720,int(logo.height*720/logo.width)),Image.LANCZOS);put(fr,big,(W-720)/2,80,ease(t/.4))
        y=80+big.height+70
        d.text((960,y),'તમારા વિસ્તારના સ્થાનિક સમાચાર માટે',font=F(56),fill=DK,anchor='mm')
        bw=int(1000*(1+.03*np.sin(t*5)));d.rounded_rectangle((960-bw/2,y+60,960+bw/2,y+190),65,fill=RED)
        d.text((960,y+125),'સબસ્ક્રાઇબ કરો: ભારત સેતુ ન્યૂઝ',font=F(58),fill=WH,anchor='mm')
        d.text((960,y+270),'જાહેરાત માટે સંપર્ક કરો: 9326358974',font=F(44),fill=NAVY,anchor='mm')
        sink.write(fr.tobytes())
def enc(out):
    return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
def S(frm,to,kind,n=0,ss=0,c=None): return (round(to*30)-round(frm*30),kind,frm,n,ss,c)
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
HV=load('hl_clean.wav');HE=len(HV)/SR+.25
HL=[S(0,2.4,'clip',51,0,card('સાસરું એટલે માનનું ઘર...?','ડુંગરાના પાણી  •  તા. ફતેપુરા  •  જિ. દાહોદ',bs=88,ss=44)),
    S(2.4,5.2,'clip',57,7.4,card('ફતેપુરાના જમાઈ સાથે શું બન્યું?',bs=82,bc=WH,fill=RED)),
    S(5.2,6.3,'clip',52,3,card('આરોપ કોના પર છે?',bs=96)),
    S(6.3,HE,'clip',51,5,card('જુઓ પૂરો અહેવાલ',bs=96,bc=WH,fill=RED))]
CUT1,CUT2=30.2,31.6;B0,B1=89.0,108.4;BD=B1-B0
P1=[S(0,5.6,'map'),S(5.6,8.0,'clip',52,0,card('કડીયાભાઈ પારગી (30)','છૂટક મજૂરી કરીને ગુજરાન',bs=76,ss=44)),
    S(8.0,21.95,'time'),
    S(21.95,24.0,'clip',54,1,card('અસલી વાત હજી બાકી છે!',bs=88,bc=WH,fill=RED)),
    S(24.0,28.0,'clip',54,3,card('ફરિયાદ મુજબ: 27 તારીખે ઝઘડો','સસરા સાથે થયો હોવાનો ઉલ્લેખ',bs=68,ss=44)),
    S(28.0,CUT1,'clip',51,2,card('પોલીસ શું કહે છે?',bs=88))]
BITE=[(round(BD*30),'off',0,0,B0,card('ડી.આર. પટેલ','નાયબ પોલીસ અધિક્ષક  •  પોલીસનું નિવેદન',bs=68,ss=38,bc=NAVY))]
P2=[S(CUT2,35.0,'clip',49,2,card('ભાઈ હરજીભાઈની ફરિયાદ','હત્યાનો ગુનો નોંધાયો',bs=72,ss=48)),
    S(35.0,38.0,'clip',57,0,card('સસરા સામાભાઈ ડામોરની અટક',bs=72,bc=WH,fill=RED)),
    S(38.0,45.35,'law'),
    S(45.35,48.2,'clip',53,1,card('કહેવત છે: ઘર ફૂટે ઘર જાય',bs=76)),
    S(48.2,51.35,'clip',50,0,card('ગુસ્સો ફૂટ્યો,','ને બે ઘર વિખાઈ ગયાં',bs=76,ss=56)),
    S(51.35,59.35,'stats'),S(59.35,69.35,'min'),
    S(69.35,72.0,'clip',54,0,card('તમે કહો: પંચ કે પોલીસ?','કોમેન્ટમાં લખો',bs=76,ss=46)),
    S(72.0,74.6,'clip',49,6,card('ભારત સેતુ ન્યુઝ ડેસ્ક','અહેવાલ',bs=72,ss=40,bc=NAVY))]
dur=lambda L:sum(x[0] for x in L)/30
CV=load(R+'assets/brand/closing_voice_youtube.wav');CL_D=len(CV)/SR+.8
if len(sys.argv)>1:
    ims=[]
    for seg,o,h in [(HL[0],.8,True),(P1[0],.9,False),(P1[2],.95,False),(BITE[0],.5,False),(P2[1],.7,False),(P2[2],.9,False),(P2[5],.8,False),(P2[6],.8,False)]:
        got=[]
        class K:
            def write(s,b): got.append(b)
        scene(seg,K(),0,hook=h,only=o);ims.append(Image.frombytes('RGB',(W,H),got[0]))
    sh=Image.new('RGB',(1280,1440))
    for i,m in enumerate(ims): sh.paste(m.resize((640,360)),((i%2)*640,(i//2)*360))
    sh.save('build/stills.jpg');sys.exit()
def render(name,L,hook=False,end=False):
    e=enc(name);g=0
    for s in L: scene(s,e.stdin,g,hook=hook);g+=s[0]/30
    if end: endcard(e.stdin,CL_D)
    e.stdin.close();e.wait()
BODY=P1+BITE+P2
render('build/A.mp4',HL,hook=True);render('build/C.mp4',BODY,end=True)
mu=load(R+'assets/music/sad_bansuri_tanpura_75s.mp3')
def bed(x,off=0):
    n=len(x);m=np.tile(mu,((off+n)//len(mu)+2,1))[off:off+n];return x+m*(.018/rms(mu))
def add(M,x,t,g=1):
    i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
A=np.zeros((int(dur(HL)*SR),2),np.float32);add(A,HV,0);add(A,ding(660,.7),0,1.0)
for x in (2.4,5.2,6.3): add(A,whoosh(),x-.1,.7);add(A,ding(),x+.2,.7)
A=bed(A)
C=np.zeros((int((dur(BODY)+int(CL_D*30)/30)*SR),2),np.float32)
add(C,VO[:int(CUT1*SR)],0)
off=load(OFF,B0,BD);off*=rms(VO)/rms(off)
fade=int(.06*SR);off[:fade]*=np.linspace(0,1,fade)[:,None];off[-fade:]*=np.linspace(1,0,fade)[:,None]
b0=dur(P1);add(C,off,b0)
after=b0+dur(BITE);add(C,VO[int(CUT2*SR):],after);add(C,CV*(rms(VO)/rms(CV)),dur(BODY)+.25)
g=0
for s in BODY: add(C,whoosh(),max(0,g-.1),.6);g+=s[0]/30
for nt in (8.2,11.2,15.6,19.6): add(C,ding(),nt,.7)
for nt in (39.6,57.0,63.3): add(C,ding(),after+nt-CUT2,.7)
C=bed(C,len(A))
for name,x in (('A',A),('C',C)):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','alimiter=limit=0.85:level=0',f'build/{name}.wav'],input=x.astype(np.float32).tobytes(),check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i','build/A.mp4','-i','build/A.wav','-i',R+'assets/brand/BharatSetu_RedIntro_16x9.mp4','-i','build/C.mp4','-i','build/C.wav','-filter_complex',
 '[0:v]setsar=1[v0];[2:v]scale=1920:1080,fps=30,setsar=1,format=yuv420p[v1];[2:a]aresample=48000,aformat=channel_layouts=stereo[a1];[3:v]setsar=1[v2];[v0][1:a][v1][a1][v2][4:a]concat=n=3:v=1:a=1[v][a]',
 '-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','1_YouTube_Long_Fatepura_Jamai_16x9.mp4'],check=True)
