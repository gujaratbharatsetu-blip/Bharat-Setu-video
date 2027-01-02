import re,sys,subprocess,glob,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
A_='/home/claude/lakhanpur/a/';W,H=1920,1080;SR=48000
RED=(196,18,30);DK=(30,30,36);NAVY=(14,30,80);WH=(255,255,255);YE=(255,214,0)
def F(s,w=900): return ImageFont.truetype(A_+f'fonts/NotoGuj{w}.ttf',s,layout_engine=ImageFont.Layout.RAQM)
logo=Image.open(A_+'bharat_setu_logo.png').convert('RGBA');logo=logo.crop(logo.getbbox())
def lg(w):
    l=logo.resize((w,int(logo.height*w/logo.width)),Image.LANCZOS);im=Image.new('RGBA',(l.width+30,l.height+30));s=Image.new('RGBA',im.size);s.paste((0,0,0,160),(15,19),l.getchannel('A'));im=s.filter(ImageFilter.GaussianBlur(7));im.alpha_composite(l,(15,15));return im
LG=lg(250)
def put(fr,im,x,y,a=1.0):
    if a<=0: return
    if a<1: im=im.copy();im.putalpha(im.getchannel('A').point(lambda v:int(v*a)))
    fr.paste(im,(int(x),int(y)),im)
ease=lambda t:1-(1-min(1,max(0,t)))**3
def card(big,small=None,bs=72,ss=42,bc=RED,fill=WH):
    w=F(bs).getlength(big)
    if small: w=max(w,F(ss,700).getlength(small))
    w=int(w)+100;h=int(bs*1.45)+(int(ss*1.6) if small else 0)+24
    im=Image.new('RGBA',(w,h));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w,h),22,fill=fill+(248,))
    d.rounded_rectangle((0,0,20,h),10,fill=RED if fill==WH else YE)
    d.text((52,12+bs*.72),big,font=F(bs),fill=bc,anchor='lm')
    if small: d.text((52,12+bs*1.45+ss*.75),small,font=F(ss,700),fill=DK if fill==WH else WH,anchor='lm')
    return im
U='/mnt/user-data/uploads/'
def clip(n): return glob.glob(U+f'*1000323{n}.mp4')[0]
def frames(n,ss,dur):
    p=subprocess.Popen(['ffmpeg','-v','error','-stream_loop','-1','-ss',str(ss),'-i',clip(n),'-t',str(dur+.3),'-vf','fps=30,scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,unsharp=5:5:0.5','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    last=None
    try:
        for _ in range(int(dur*30)+2):
            b=p.stdout.read(W*H*3)
            if len(b)==W*H*3: last=Image.frombytes('RGB',(W,H),b)
            yield last
    finally:
        p.kill();p.stdout.close();p.wait()
def zoom(im,z):
    w,h=W/z,H/z;return im.resize((W,H),Image.BILINEAR,box=((W-w)/2,(H-h)/2,(W+w)/2,(H+h)/2))
src=open(A_+'map.js').read()
MAP=re.findall(r'\["([^"]+)",\s*\d+,\s*\d+,\s*"([^"]+)"',src)
def polys(d): return [list(zip(n[0::2],n[1::2])) for n in ([float(v) for v in re.findall(r'-?\d+\.?\d*',s)] for s in d.split('M')) if len(n)>5]
P=[(n,polys(d)) for n,d in MAP]
xs=[x for _,pp in P for p in pp for x,y in p];ys=[y for _,pp in P for p in pp for x,y in p]
def mapframe(t):
    fr=Image.new('RGB',(W,H),(12,22,52));sc=min(1150/(max(xs)-min(xs)),880/(max(ys)-min(ys)))
    T=lambda p:[((x-min(xs))*sc+80,(y-min(ys))*sc+90) for x,y in p]
    d=ImageDraw.Draw(fr);hl=[p for n,pp in P if n=='દાહોદ' for p in pp];assert hl
    for n,pp in P:
        for p in pp: d.polygon(T(p),fill=(48,66,112),outline=(150,170,215))
    a=ease((t-.2)/.5)
    for p in hl: d.polygon(T(p),fill=tuple(int(c0+(c1-c0)*a) for c0,c1 in zip((48,66,112),(220,30,40))),outline=WH,width=3)
    q=T(max(hl,key=len));cx=sum(x for x,y in q)/len(q);cy=sum(y for x,y in q)/len(q)
    r=30+(t*60)%60;d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=YE,width=5)
    put(fr,card('દાહોદ જિલ્લો',bs=66),1260,340,ease((t-.4)/.4))
    put(fr,card('સુખસર તાલુકો',bs=66),1260,490,ease((t-1.5)/.4))
    put(fr,card('લખણપુર ગ્રામ પંચાયત',bs=54,bc=WH,fill=RED),1190,650,ease((t-2.9)/.4))
    return fr
CHIP=card('લખણપુર','તા. સુખસર  •  જિ. દાહોદ',bs=52,ss=30)
def chrome(fr,t,wm):
    d=ImageDraw.Draw(fr,'RGBA')
    d.rectangle((0,H-70,1250,H),fill=WH);d.rectangle((1250,H-70,W,H),fill=RED)
    d.text((625,H-35),'ભારત સેતુ ન્યૂઝ',font=F(38),fill=RED,anchor='mm');d.text((1585,H-35),'લખણપુર, દાહોદ',font=F(36),fill=WH,anchor='mm')
    if wm:
        x,y=[(90,220),(1300,420),(700,300),(900,140)][int(t//5)%4];d.text((x,y),'ભારત સેતુ ન્યૂઝ',font=F(34,700),fill=(255,255,255,100))
    put(fr,LG,W-LG.width-30,20)
sp=ImageOps.fit(Image.open(A_+'sp.jpg').convert('RGB'),(760,760),centering=(.47,.45))
hs=Image.open(A_+'harsh_sanghavi_topi_cutout.png').convert('RGBA');hs=hs.crop(hs.getbbox());hs=hs.resize((int(hs.width*760/hs.height),760),Image.LANCZOS)
court=ImageOps.fit(Image.open(A_+'court_building_lawn_from_owner.jpg').convert('RGB'),(W,H))
def leader(kind,t):
    fr=Image.new('RGB',(W,H),(246,244,240));d=ImageDraw.Draw(fr);d.rectangle((1150,0,W,H),fill=NAVY)
    dx=int((1-ease(t/.4))*200)
    if kind=='hs':
        put(fr,hs,1535-hs.width//2+dx,H-70-hs.height)
        put(fr,card('ગૃહમંત્રી હર્ષ સંઘવી',bs=68,bc=NAVY),70,260,ease(t/.4))
        put(fr,card('ભાષણમાં કાયદો કડક,','તો લખણપુરમાં ઢીલો કેમ?',bs=62,ss=58),70,510,ease((t-1.5)/.4))
    else:
        fr.paste(sp,(1155+dx,200))
        put(fr,card('રવિરાજસિંહ જાડેજા','દાહોદ જિલ્લા પોલીસ વડા (SP)',bs=68,ss=44,bc=NAVY),70,260,ease(t/.4))
        put(fr,card('બંદોબસ્તમાં ચૂક કોની?','જવાબ આપશો, કે આગલા પથ્થરની રાહ?',bs=62,ss=44),70,530,ease((t-1.2)/.4))
    return fr
# timeline (positions in the long voice); BITE_AT = cut point in voice
BITE_AT=41.25;BS,BE=29.85,52.85;BL=BE-BS
def c(*a,**k): return [card(*a,**k)]
S=[(0,6.3,'map'),
 (6.3,11.2,214,2.0,c('સરપંચ રાધાબેન સામે અવિશ્વાસ','ટીડીઓની ખાસ સભા',bs=66)),
 (11.2,16.2,214,7.0,c('અહેવાલ: દરખાસ્ત મંજૂર!','ખુરશી ગઈ ને મગજ ગયો',bs=80,ss=48)),
 (16.2,20.6,203,0.5,c('આક્ષેપ: સરપંચના પતિ','અને સાગરીતોની માથાકૂટ',bs=76,ss=52)),
 (20.6,25.0,203,8.0,c('ચૂંટાય પત્ની, બાંયો ચડાવે પતિ?',bs=70,bc=WH,fill=RED)),
 (25.0,30.8,210,3.0,c('ખુરશી રે ખુરશી, તારા કેવા ખેલ,','મતમાં હાર્યા, તો પથ્થરની રેલમછેલ!',bs=60,ss=56)),
 (30.8,32.6,212,2.0,c('અસલી વાત હજી બાકી છે!',bs=88,bc=WH,fill=RED)),
 (32.6,38.3,213,1.0,c('પોલીસનો ડ્રોન ઓપરેટર ઘાયલ!','રક્ષક જ સલામત નહીં?',bs=72,ss=48)),
 (38.3,BITE_AT,208,2.0,c('ડી. આર. પટેલ','ડીવાયએસપી, ઝાલોદ',bs=72,bc=NAVY)),
 ('bite',),
 (BITE_AT,47.8,221,14.0,c('૧૨ પુરુષ, ૪ મહિલા ડિટેઇન','અહેવાલ મુજબ સરપંચ પણ',bs=72,ss=48)),
 (47.8,53.1,221,1.0,c('પહેલાંની તૈયારી ક્યાં હતી?',bs=80,bc=WH,fill=RED)),
 (53.1,58.0,'court',0,c('કર્મચારીને ઈજા: ૫ વર્ષ સુધી કેદ','ભારતીય ન્યાય સંહિતા, કલમ ૧૨૧(૧) • ગુનો સાબિત થાય તો',bs=62,ss=38)),
 (58.0,62.5,218,1.0,c('પંચ ત્યાં પરમેશ્વર નહીં...','લખણપુરમાં તો પંચ ત્યાં પથ્થર!',bs=60,ss=60)),
 (62.5,66.8,213,12.0,c('નસવાડી: ૪ નવેમ્બર ૨૦૨૬ • પથ્થરમારો','અહેવાલ: GSTV   •   સરકાર, શીખ્યા શું?',bs=58,ss=44)),
 (66.8,71.85,'hs'),(71.85,78.75,'sp'),
 (78.75,None,214,9.0,c('રિપોર્ટ: કિશોર ડબગર, દાહોદ',bs=70,bc=NAVY))]
def load(p,ss=0,t=None,af=None):
    cm=['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',p,'-vn']+(['-af',af] if af else [])+['-f','f32le','-ac','2','-ar',str(SR),'-']
    return np.frombuffer(subprocess.run(cm,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
def cutout(x,a,b):
    p,q=x[:int(a*SR)].copy(),x[int(b*SR):].copy();k=int(.008*SR);r=np.linspace(0,1,k)[:,None];p[-k:]*=r[::-1];q[:k]*=r
    return np.concatenate([p,q])
VO=cutout(load('long_clean.wav'),66.55,67.30);HV=cutout(load('hl_clean.wav')[:int(10.3*SR)],5.62,6.90)
CLV=load(A_+'closing_voice_youtube.wav');VLEN=len(VO)/SR
S[-1]=(78.75,VLEN+.2)+S[-1][2:]
HL=[(0,2.15,210,8.0,c('ખુરશી ગઈ... ને પથ્થર છૂટ્યા!',bs=88)),
 (2.15,5.65,214,3.0,c('પોલીસ બંદોબસ્ત હતો, તોય પથ્થર?','તો આ પથ્થરનો વરસાદ?!',bs=68,ss=56)),
 (5.65,7.22,221,19.0,c('લખણપુર: સળગતો સવાલ!',bs=88,bc=WH,fill=RED)),
 (7.22,9.02,213,6.0,c('જુઓ પૂરો અહેવાલ',bs=92,bc=WH,fill=RED))]
def scene(seg,dur,sink,at,hook=False):
    kind=seg[2];N=round((at+dur)*30)-round(at*30)
    FR=frames(kind,seg[3],dur) if isinstance(kind,int) else None
    for i in range(N):
        t=i/30
        if kind=='map': fr=mapframe(t)
        elif kind in('hs','sp'): fr=leader(kind,t)
        else:
            fr=zoom(next(FR) if FR else court,1.02+.06*t/dur)
            cd=seg[4][0];put(fr,cd,70-(1-ease(t/.35))*900,H-105-cd.height)
        if not hook and isinstance(kind,int): put(fr,CHIP,40,40)
        chrome(fr,at+t,isinstance(kind,int))
        sink.write(fr.tobytes())
CARD_D=len(CLV)/SR+.8
def endcard(sink):
    for i in range(int(CARD_D*30)):
        t=i/30;fr=Image.new('RGB',(W,H),(250,249,246));d=ImageDraw.Draw(fr)
        big=logo.resize((700,int(logo.height*700/logo.width)),Image.LANCZOS);put(fr,big,(W-700)/2,60,ease(t/.4))
        y=60+big.height+70
        d.text((960,y),'તમારા વિસ્તારના સ્થાનિક સમાચાર માટે',font=F(56),fill=DK,anchor='mm')
        bw=int(1000*(1+.03*np.sin(t*5)));d.rounded_rectangle((960-bw/2,y+60,960+bw/2,y+190),65,fill=RED)
        d.text((960,y+125),'સબસ્ક્રાઇબ કરો: ભારત સેતુ ન્યૂઝ',font=F(58),fill=WH,anchor='mm')
        d.text((960,y+260),'જાહેરાત માટે સંપર્ક કરો: 9326358974',font=F(44),fill=NAVY,anchor='mm')
        sink.write(fr.tobytes())
def bitescene(sink,at):
    N=round((at+BL)*30)-round(at*30);FR=frames(208,BS,BL)
    cds=[card('ડી. આર. પટેલ','ડીવાયએસપી, ઝાલોદ',bs=60,ss=38,bc=NAVY),card('“પંચાયત અને પોલીસ પર પથ્થરમારો”','ડીવાયએસપીનું નિવેદન',bs=56,ss=38)]
    for i in range(N):
        t=i/30;fr=next(FR).copy();cd=cds[0] if t<BL*.55 else cds[1];u=t if t<BL*.55 else t-BL*.55
        put(fr,cd,70-(1-ease(u/.35))*900,H-105-cd.height);chrome(fr,at+t,False);sink.write(fr.tobytes())
class Keep:
    def __init__(s): s.b=[];s.n=0
    def write(s,b):
        s.n+=1
        if s.n in(30,60,105) or s.n==1: s.b=[b]
if len(sys.argv)>1:
    ims=[]
    picks=HL[:2]+[x for x in S if x[0]!='bite']
    for seg in picks:
        k=Keep();d=3.5 if seg[2] in('map','hs','sp') else 1.0
        scene(seg,d,k,0);ims.append(Image.frombytes('RGB',(W,H),k.b[-1]))
    k=Keep();bitescene(k,0);ims.append(Image.frombytes('RGB',(W,H),k.b[-1]))
    k=Keep();endcard(k);ims.append(Image.frombytes('RGB',(W,H),k.b[-1]))
    n=(len(ims)+2)//3;sh=Image.new('RGB',(1920,360*n))
    for i,m in enumerate(ims): sh.paste(m.resize((640,360)),((i%3)*640,(i//3)*360))
    sh.save('stills.jpg');sys.exit()
def enc(out): return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-threads','2','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
e=enc('A.mp4')
for s in HL: scene(s,s[1]-s[0],e.stdin,s[0],True)
e.stdin.close();e.wait()
e=enc('C.mp4');at=0;starts=[];bite_start=None
for s in S:
    if s[0]=='bite': bite_start=at;bitescene(e.stdin,at);at+=BL;continue
    starts.append(at);scene(s,s[1]-s[0],e.stdin,at);at+=s[1]-s[0]
end_at=at;endcard(e.stdin);e.stdin.close();e.wait()
rms=lambda x:np.sqrt((x**2).mean())
def ding(f=1320,d=.45):
    t=np.arange(int(d*SR))/SR;x=(np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t))*np.exp(-t*9)*.08;return np.stack([x,x],1).astype(np.float32)
def whoosh(d=.35):
    n=int(d*SR);x=np.convolve(np.random.RandomState(1).randn(n),np.ones(24)/24,'same')*np.sin(np.linspace(0,np.pi,n))**2*.28;return np.stack([x,x],1).astype(np.float32)
mu=load(A_+'lokdayro_instrumental_90s.mp3');mu*=.022/rms(mu)
def bed(x,off):
    m=np.tile(mu,((off+len(x))//len(mu)+2,1));return x+m[off:off+len(x)]
def add(M,x,t,g=1):
    i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
na=round(HL[-1][1]*30)/30;A=np.zeros((int(na*SR),2),np.float32);add(A,HV,0);add(A,ding(660,.7),0,1.2)
for s in HL[1:]: add(A,whoosh(),s[0]-.1);add(A,ding(),s[0]+.2)
A=bed(A,0)
nc=(round(end_at*30)+int(CARD_D*30))/30;C=np.zeros((int(nc*SR),2),np.float32)
bite=load(clip(208),BS,BL,'highpass=f=100,afftdn=nr=10,loudnorm=I=-16:TP=-1.5')
k=int(.08*SR);r=np.linspace(0,1,k)[:,None];bite[:k]*=r;bite[-k:]*=r[::-1]
cut=int(BITE_AT*SR);add(C,VO[:cut],0);add(C,bite,bite_start);add(C,VO[cut:],bite_start+BL);add(C,CLV*(rms(VO)/rms(CLV)),end_at+.35)
for st in starts[1:]: add(C,whoosh(),st-.1);add(C,ding(),st+.15,.7)
C=bed(C,len(A))
for name,x in (('A',A),('C',C)):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','alimiter=limit=0.85:level=0',f'{name}.wav'],input=x.astype(np.float32).tobytes(),check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i','A.mp4','-i','A.wav','-i',A_+'BharatSetu_RedIntro_16x9.mp4','-i','C.mp4','-i','C.wav','-filter_complex',
 '[0:v]setsar=1[v0];[2:v]scale=1920:1080,fps=30,setsar=1,format=yuv420p[v1];[2:a]aresample=48000,aformat=channel_layouts=stereo[a1];[3:v]setsar=1[v2];[v0][1:a][v1][a1][v2][4:a]concat=n=3:v=1:a=1[v][a]',
 '-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','1_YouTube_Long_Lakhanpur_16x9.mp4'],check=True)
# chapter times
h=na+4.3
for n,v in zip(['map','vote','husband','drone','bite','detain','law','naswadi','minister'],[starts[0],starts[1],starts[3],starts[7],bite_start,starts[9],starts[11],starts[13],starts[14]]): print(n,int((h+v)//60),int((h+v)%60))
print('total',h+nc)
