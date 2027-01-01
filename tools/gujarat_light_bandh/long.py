import re,sys,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
exec(open('/home/claude/bharat-setu-video/tools/jesar_theme/long.py').read().split("def clip(n)")[0].replace("LG=lg(250)","LG=None"))
SRC='/mnt/user-data/uploads/670fb4d2-1000319699.mp4'
def frames(ss,dur,w=720,h=1280):
    p=subprocess.Popen(['ffmpeg','-v','error','-ss',str(ss),'-t',str(dur+1),'-i',SRC,'-vf','fps=30','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    last=None
    for _ in range(int(dur*30)+2):
        b=p.stdout.read(w*h*3)
        if len(b)==w*h*3: last=Image.frombytes('RGB',(w,h),b)
        yield last
    p.kill()
def logoframes():
    p=subprocess.Popen(['ffmpeg','-v','error','-stream_loop','-1','-c:v','libvpx-vp9','-i',R+'assets/brand/newyear_2027/logo_toli_welcome.webm','-vf','fps=30,scale=490:296','-f','rawvideo','-pix_fmt','rgba','-'],stdout=subprocess.PIPE)
    while True: yield Image.frombytes('RGBA',(490,296),p.stdout.read(490*296*4))
LF=logoframes()
src=open(R+'website/map.js').read()
MAP=[(n,d) for n,d in re.findall(r'\["([^"]+)",\s*\d+,\s*\d+,\s*"([^"]+)"',src)]
def polys(d): return [list(zip(n[0::2],n[1::2])) for n in ([float(v) for v in re.findall(r'-?\d+\.?\d*',s)] for s in d.split('M')) if len(n)>5]
P=[(n,polys(d)) for n,d in MAP]
xs=[x for _,pp in P for p in pp for x,y in p];ys=[y for _,pp in P for p in pp for x,y in p]
def fit(text,size,maxw,w=900):
    while F(size,w).getlength(text)>maxw: size-=2
    return size
def cd(big,small=None,bs=74,ss=46,bc=RED,fill=WH,maxw=1160):
    bs=fit(big,bs,maxw-90)
    if small: ss=fit(small,ss,maxw-90,700)
    return card(big,small,bs=bs,ss=ss,bc=bc,fill=fill)
red=dict(bc=WH,fill=RED)
def mapbg(t):
    fr=Image.new('RGB',(W,H),(12,22,52));sc=min(1000/(max(xs)-min(xs)),800/(max(ys)-min(ys)))
    T=lambda p:[((x-min(xs))*sc+80,(y-min(ys))*sc+130) for x,y in p];d=ImageDraw.Draw(fr)
    for n,pp in P:
        for p in pp: d.polygon(T(p),fill=(48,66,112),outline=(150,170,215))
    a=ease((t-.2)/.5);j=[p for n,pp in P if n=='જૂનાગઢ' for p in pp]
    for p in j: d.polygon(T(p),fill=tuple(int(c0+(c1-c0)*a) for c0,c1 in zip((48,66,112),(220,30,40))),outline=WH)
    q=T(max(j,key=len));cx=sum(x for x,y in q)/len(q);cy=sum(y for x,y in q)/len(q);r=30+(t*60)%60
    d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=YE,width=5)
    put(fr,cd('જૂનાગઢ • વિસાવદર',bs=72,maxw=760),1120,480,ease((t-.5)/.4))
    put(fr,cd('ગોપાલ ઇટાલિયા','AAP ધારાસભ્ય, વિસાવદર',bs=82,maxw=760,**red),1120,650,ease((t-1.2)/.4))
    return fr
sang=Image.open(R+'assets/people/harsh_sanghavi_dycm_cutout.png').convert('RGBA');sang=sang.crop(sang.getbbox())
sang=sang.resize((int(sang.width*900/sang.height),900),Image.LANCZOS)
def sbg():
    fr=Image.new('RGB',(W,H),(246,244,240));ImageDraw.Draw(fr).rectangle((0,0,640,H),fill=NAVY)
    put(fr,sang,320-sang.width//2,H-70-900);return fr
def footbg(f,t,dur,crop=None):
    if crop: f=f.crop(crop)
    bg=ImageOps.fit(f,(192,108),centering=(.5,.35)).filter(ImageFilter.GaussianBlur(5)).resize((W,H),Image.BICUBIC).point(lambda v:int(v*.4))
    z=1+.04*t/dur;w=int(608*z);fg=f.resize((w,int(f.height*w/f.width)),Image.LANCZOS)
    th=1010;bg.paste(fg.crop(((w-608)//2,0,(w-608)//2+608,min(th,fg.height))),(40,0))
    ImageDraw.Draw(bg).rectangle((36,0,40,H),fill=WH);ImageDraw.Draw(bg).rectangle((648,0,652,H),fill=WH)
    return bg
def chrome(fr,t):
    d=ImageDraw.Draw(fr,'RGBA')
    d.rectangle((0,H-70,1250,H),fill=WH);d.rectangle((1250,H-70,W,H),fill=RED)
    d.text((625,H-35),'ભારત સેતુ ન્યૂઝ',font=F(38),fill=RED,anchor='mm');d.text((1585,H-35),'ગુજરાત',font=F(36),fill=WH,anchor='mm')
    x,y=[(700,120),(1000,380),(760,300),(1100,60)][int(t//5)%4];d.text((x,y),'ભારત સેતુ ન્યૂઝ',font=F(34,700),fill=(255,255,255,80) if t>=0 else None)
    put(fr,next(LF),1422,8)
sym=cd('પ્રતીકાત્મક દ્રશ્ય',bs=30,bc=WH,fill=DK)
# (a,b,kind,clip_start,[(delay,card)],symbolic)
def S(a,b,k,ss,cards,s=False): return (a,b,k,ss,cards,s)
HL=[S(0,2.4,'f',51,[(0,cd('કાયદો કહે:','દુકાન ખુલ્લી રાખો',bs=92,ss=64))]),
 S(2.4,4.1,'f',105,[(0,cd('તો લાઇટ કોણ','બંધ કરાવે છે?',bs=100,ss=70,**red))],True),
 S(4.1,5.6,'f',21,[(0,cd('જુઓ પૂરો અહેવાલ',bs=96,**red))])]
BODY=[S(0,4.0,'f',21,[(0,cd('ગુજરાતમાં નવો ગુનો!',bs=84)),(2.3,cd('રાત્રે દાબેલી ખાવી!',bs=96,**red))]),
 S(4.0,8.0,'map',0,[]),
 S(8.0,12.5,'f',26.5,[(0,cd('ઇટાલિયાનો આક્ષેપ',bs=44,**red)),(.2,cd('રાત્રે 9-10 પછી','યુવાનોને પોલીસ ભગાડે છે, મારે છે',bs=78,ss=52))]),
 S(12.5,15.6,'f',87,[(0,cd('પોલીસની ગાડી આવે,',bs=78)),(1.3,cd('દુકાનની લાઇટ બંધ!',bs=92,**red))]),
 S(15.6,20.8,'f',57,[(0,cd('હવે સાંભળો મજાની વાત',bs=72)),(2.0,cd('સપ્ટેમ્બર 2026','સરકારે પોતે કાયદો સુધાર્યો',bs=88,ss=52,**red))],True),
 S(20.8,26.6,'f',63,[(0,cd('દુકાન-કાફે 24 કલાક','ખુલ્લાં રાખી શકાય',bs=88,ss=60)),(3.0,cd('કાયદામાં અજવાળું,','ને દુકાનમાં અંધારું!',bs=80,ss=70,**red))],True),
 S(26.6,31.5,'f',96,[(0,cd('બંધ કરો ભાઈ, બંધ કરો!',bs=72,bc=DK,fill=YE)),(2.0,cd('આઇસક્રીમવાળાને તંગ કરો!',bs=72,**red))],True),
 S(31.5,35.6,'f',108,[(0,cd('ઇટાલિયાનો બીજો આક્ષેપ',bs=44,**red)),(.5,cd('દારૂવાળાની લાઇટ','બારે માસ ચાલુ!',bs=92,ss=70))],True),
 S(35.6,44.8,'san',0,[(0,cd('હર્ષ સંઘવી','નાયબ મુખ્યમંત્રી • ગૃહ વિભાગ',bs=84,bc=NAVY)),(3.4,cd('સાહેબ, આ સાચું છે?',bs=84,**red)),(5.4,cd('ખોટું હોય તો જવાબ આપો,','સાચું હોય તો પગલાં ક્યારે?',bs=62,ss=56))]),
 S(44.8,50.0,'f',123,[(0,cd('પણ ઊભા રહો!',bs=96,**red)),(1.0,cd('ઇટાલિયા સાહેબ,','હવે તમારો વારો!',bs=88,ss=66))]),
 S(50.0,56.5,'f',126,[(0,cd('નેતાઓ 18મી સદીમાં?',bs=70)),(1.8,cd('IPS એસોસિએશનની ફરિયાદ','પોલીસ વિશેની તમારી ભાષા સામે (એપ્રિલ 2026)',bs=68,ss=42,**red))]),
 S(56.5,62.8,'f',156.5,[(0,cd('પોલીસમાં રહી ચૂક્યા છો',bs=70)),(2.4,cd('વિડિયો તો બન્યો,','વિધાનસભામાં સવાલ ક્યારે?',bs=72,ss=64,**red))]),
 S(62.8,68.3,'f',41,[(0,cd('અને કોંગ્રેસ!',bs=100,**red)),(1.6,cd('વિપક્ષમાં તમે પણ છો','તમારી બત્તી ક્યારે થશે?',bs=70,ss=62))]),
 S(68.3,74.9,'f',48,[(0,cd('સત્તાને કાયદો યાદ નથી',bs=68)),(1.9,cd('વિપક્ષને કેમેરો યાદ છે',bs=68)),(3.8,cd('જનતાને યાદ છે દસ વાગ્યાનો ડર!',bs=68,**red))]),
 S(74.9,78.6,'f',91,[(0,cd('તમારી દુકાન રાત્રે','કોણ બંધ કરાવે છે?',bs=82,ss=70)),(1.8,cd('કોમેન્ટમાં લખો',bs=80,**red))]),
 S(78.6,81.0,'f',159,[(0,cd('અહેવાલ: ભારત સેતુ ન્યુઝ ડેસ્ક',bs=70,bc=NAVY))])]
def render(seg,t,fr):
    a,b,k,ss,cards,s=seg
    if k=='map': out=mapbg(t)
    elif k=='san': out=sbg()
    else: out=footbg(fr,t,b-a)
    x=700 if k!='map' else 0
    ready=[(dl,c) for dl,c in cards if t>=dl]
    y=H-100-sum(c.height+18 for _,c in cards)
    for dl,c in cards:
        if t>=dl: put(out,c,x+int((1-ease((t-dl)/.35))*700),y,ease((t-dl)/.25))
        y+=c.height+18
    if s: put(out,sym,670,30)
    chrome(out,a+t);return out
def scene(seg,sink):
    a,b,k,ss=seg[:4];N=round(b*30)-round(a*30);it=frames(ss,b-a) if k=='f' else None
    for i in range(N): sink.write(render(seg,i/30,next(it) if it else None).tobytes())
    if it: it.close()
def load(p):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-vn','-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
clo=load(R+'assets/brand/closing_voice_youtube.wav');CL_D=len(clo)/SR+.9
big=logo.resize((640,int(logo.height*640/logo.width)),Image.LANCZOS)
def endcard(sink):
    for i in range(int(CL_D*30)):
        t=i/30;fr=Image.new('RGB',(W,H),(250,249,246));d=ImageDraw.Draw(fr)
        put(fr,big,(W-640)/2-200,90,ease(t/.4));put(fr,next(LF),1422,8);y=90+big.height+70
        d.text((960,y),'તમારા વિસ્તારના સ્થાનિક સમાચાર માટે',font=F(56),fill=DK,anchor='mm')
        s=1+.03*np.sin(t*5);bw=int(1000*s);d.rounded_rectangle((960-bw/2,y+60,960+bw/2,y+190),65,fill=RED)
        d.text((960,y+125),'સબસ્ક્રાઇબ કરો: ભારત સેતુ ન્યૂઝ',font=F(58),fill=WH,anchor='mm')
        d.text((960,y+270),'જાહેરાત માટે સંપર્ક કરો: 9326358974',font=F(44),fill=NAVY,anchor='mm')
        sink.write(fr.tobytes())
def thumb():
    f=next(frames(27.5,.1))
    im=Image.new('RGB',(1280,720),(251,250,247))
    ph=ImageOps.fit(f.crop((0,40,720,990)),(640,720),centering=(.5,.3));m=Image.new('L',(640,720),255);dm=ImageDraw.Draw(m)
    for x in range(110): dm.line((x,0,x,720),fill=int(255*x/110))
    im.paste(ph,(640,0),m);d=ImageDraw.Draw(im)
    T=lambda xy,s,sz,c: d.text(xy,s,font=F(fit(s,sz,640)),fill=c,anchor='lm')
    T((40,80),'ગુજરાત',110,RED);T((44,175),'કાયદો: દુકાન 24 કલાક ખુલ્લી',44,DK)
    T((44,300),'તો લાઇટ',118,DK);T((40,440),'કોણ બંધ',128,RED);T((40,580),'કરાવે છે?',128,RED)
    d.rectangle((0,660,660,720),fill=NAVY);d.text((30,690),'અહેવાલ: ભારત સેતુ ન્યુઝ ડેસ્ક',font=F(30),fill=WH,anchor='lm')
    d.rectangle((900,640,1280,720),fill=RED);d.text((1090,680),'ગોપાલ ઇટાલિયા',font=F(40),fill=WH,anchor='mm')
    put(im,next(LF).resize((340,205),Image.LANCZOS),930,8);return im
thumb().save('1_YouTube_Long_Thumbnail.jpg',quality=94)
if len(sys.argv)>1:
    ims=[]
    for seg in [HL[1],BODY[1],BODY[2],BODY[6],BODY[8],BODY[10],BODY[13],BODY[14]]:
        a,b=seg[:2];t=(b-a)*.9;f=None
        if seg[2]=='f': f=next(frames(seg[3]+t,.1))
        ims.append(render(seg,t,f))
    s=Image.new('RGB',(1280,1440))
    for i,m in enumerate(ims): s.paste(m.resize((640,360)),((i%2)*640,(i//2)*360))
    s.save('stills.jpg');sys.exit()
def enc(out): return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
e=enc('A.mp4')
for s in HL: scene(s,e.stdin)
e.stdin.close();e.wait()
e=enc('C.mp4')
for s in BODY: scene(s,e.stdin)
endcard(e.stdin);e.stdin.close();e.wait()
chain='highpass=f=80,equalizer=f=250:t=q:w=1:g=-2.5,equalizer=f=3200:t=q:w=1:g=3,equalizer=f=9000:t=q:w=1:g=1.5,deesser=i=0.3,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2,aecho=0.8:0.5:18:0.06,loudnorm=I=-16:TP=-1.5'
subprocess.run(['ffmpeg','-v','error','-y','-i','voice.mp3','-af',chain,'-ar','48000','hl_clean.wav'],check=True)
HV=load('hl_clean.wav');VO=load('long_clean.wav');rms=lambda x:np.sqrt((x**2).mean())
clo*=rms(VO)/rms(clo)
def ding(f=1320,d=.45):
    t=np.arange(int(d*SR))/SR;x=(np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t))*np.exp(-t*9)*.09;return np.stack([x,x],1).astype(np.float32)
def whoosh(d=.35):
    n=int(d*SR);x=np.convolve(np.random.RandomState(1).randn(n),np.ones(24)/24,'same')*np.sin(np.linspace(0,np.pi,n))**2*.3;return np.stack([x,x],1).astype(np.float32)
mu=load(R+'assets/music/lokdayro_instrumental_90s.mp3')
def bed(x,off=0):
    n=len(x);m=np.tile(mu,((n+off)//len(mu)+2,1))[off:off+n];return x+m*(.025/rms(mu))
def add(M,x,t,g=1):
    i=int(max(0,t)*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
A=np.zeros((int(5.6*SR),2),np.float32);add(A,HV,0);add(A,ding(660,.7),0,1.2)
for s in HL[1:]: add(A,whoosh(),s[0]-.1);add(A,ding(),s[0]+.1)
A=bed(A)
nc=(sum(round(b*30)-round(a*30) for a,b,*_ in BODY)+int(CL_D*30))/30
C=np.zeros((int(nc*SR),2),np.float32);add(C,VO,0);add(C,clo,81.15)
for s in BODY:
    add(C,whoosh(),s[0]-.1)
    for dl,_ in s[4]: add(C,ding(),s[0]+dl+.05,.7)
for tt in (26.6,27.1,27.6,28.6,29.1): add(C,ding(880,.2),tt,.7)
C=bed(C,len(A))
for name,x in (('A',A),('C',C)):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','alimiter=limit=0.85:level=0',f'{name}.wav'],input=x.astype(np.float32).tobytes(),check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i','A.mp4','-i','A.wav','-i',R+'assets/brand/BharatSetu_RedIntro_16x9.mp4','-i','C.mp4','-i','C.wav','-filter_complex',
 '[0:v]setsar=1[v0];[2:v]scale=1920:1080,fps=30,setsar=1,format=yuv420p[v1];[2:a]aresample=48000,aformat=channel_layouts=stereo[a1];[3:v]setsar=1[v2];[v0][1:a][v1][a1][v2][4:a]concat=n=3:v=1:a=1[v][a]',
 '-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','1_YouTube_Long_Gujarat_Light_Bandh_16x9.mp4'],check=True)
