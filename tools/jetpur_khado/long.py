import re,sys,subprocess,glob,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps,ImageEnhance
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
    while F(bs).getlength(big)>1650: bs-=2
    w=F(bs).getlength(big)
    if small: w=max(w,F(ss,700).getlength(small))
    w=int(w)+90;h=int(bs*1.45)+(int(ss*1.6) if small else 0)+24
    im=Image.new('RGBA',(w,h));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,h-1),22,fill=fill+(248,))
    d.rounded_rectangle((0,0,20,h-1),10,fill=RED if fill==WH else YE)
    d.text((52,12+bs*.72),big,font=F(bs),fill=bc,anchor='lm')
    if small: d.text((52,12+bs*1.45+ss*.75),small,font=F(ss,700),fill=DK if fill==WH else WH,anchor='lm')
    return im
rc=lambda b,s=None,**k:card(b,s,bc=WH,fill=RED,**k)
def path(n): return glob.glob(f'/mnt/user-data/uploads/*1000321{n}.mp4')[0]
def frames(n,ss,dur):
    p=subprocess.Popen(['ffmpeg','-v','error','-stream_loop','-1','-ss',str(ss),'-i',path(n),'-t',str(dur+.4),'-vf','fps=30,scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,unsharp=5:5:0.5','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    last=None
    while True:
        b=p.stdout.read(W*H*3)
        if len(b)==W*H*3: last=Image.frombytes('RGB',(W,H),b)
        yield last
def zoom(im,z,cx=.5,cy=.5):
    w,h=W/z,H/z;x=min(max(cx*W-w/2,0),W-w);y=min(max(cy*H-h/2,0),H-h);return im.resize((W,H),Image.BILINEAR,box=(x,y,x+w,y+h))
# map
src=open(R+'website/map.js').read()
MAP=re.findall(r'\["([^"]+)",\s*\d+,\s*\d+,\s*"([^"]+)"',src)
def polys(d): return [list(zip(n[0::2],n[1::2])) for n in ([float(v) for v in re.findall(r'-?\d+\.?\d*',s)] for s in d.split('M')) if len(n)>5]
P=[(n,polys(d)) for n,d in MAP]
xs=[x for _,pp in P for p in pp for x,y in p];ys=[y for _,pp in P for p in pp for x,y in p]
def mapframe(t):
    fr=Image.new('RGB',(W,H),(12,22,52));sc=min(1150/(max(xs)-min(xs)),880/(max(ys)-min(ys)))
    T=lambda p:[((x-min(xs))*sc+80,(y-min(ys))*sc+90) for x,y in p]
    d=ImageDraw.Draw(fr);bh=[p for n,pp in P if n=='રાજકોટ' for p in pp]
    for n,pp in P:
        for p in pp: d.polygon(T(p),fill=(48,66,112),outline=(150,170,215))
    a=ease((t-.3)/.5)
    for p in bh: d.polygon(T(p),fill=tuple(int(c0+(c1-c0)*a) for c0,c1 in zip((48,66,112),(220,30,40))),outline=WH,width=3)
    q=T(max(bh,key=len));cx=sum(x for x,y in q)/len(q);cy=sum(y for x,y in q)/len(q)
    r=30+(t*60)%60;d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=YE,width=5)
    put(fr,card('રાજકોટ જિલ્લો',bs=66),1230,300,ease((t-.4)/.4))
    put(fr,card('જેતપુર તાલુકો',bs=66),1230,450,ease((t-.9)/.4))
    put(fr,rc('થાણાગાલોળ – ખીરસરા',bs=58),1150,600,ease((t-1.5)/.4))
    return fr
# night graphic
def night(t,dur):
    fr=Image.new('RGB',(W,H),(10,16,40));d=ImageDraw.Draw(fr,'RGBA')
    rnd=np.random.RandomState(4)
    for _ in range(90): x,y=rnd.randint(0,W),rnd.randint(0,450);d.ellipse((x,y,x+3,y+3),fill=(255,255,255,120))
    d.ellipse((1300,130,1390,220),fill=(230,232,210))
    g=700;d.rectangle((0,g,W,H),fill=(74,58,42));d.polygon([(1000,g),(1090,1000),(1560,1000),(1600,g)],fill=(22,17,14))
    d.line((0,g,1000,g),fill=(160,140,110),width=12);d.line((1600,g,W,g),fill=(160,140,110),width=12)
    p=t/dur;x=-100+min(p/.55,1)*1120;y=g-52;ang=0
    if p>.55:
        q=min((p-.55)/.25,1);x=1020+q*230;y=g-52+q*q*215;ang=-q*70
    b=Image.new('RGBA',(360,300));bd=ImageDraw.Draw(b);c=(205,212,230,255)
    for wx in (110,250): bd.ellipse((wx-40,170,wx+40,250),outline=c,width=11)
    bd.line([(110,210),(160,165),(220,165),(250,210)],fill=c,width=13);bd.line([(160,165),(140,150),(200,150),(225,130),(250,210)],fill=c,width=11)
    bd.line([(175,150),(185,90),(232,130)],fill=c,width=15,joint='curve');bd.ellipse((166,42,212,88),fill=c)
    if p<.55: d.polygon([(x+80,y-30),(x+430,g),(x+190,g)],fill=(255,240,170,55))
    put(fr,b.rotate(ang,resample=Image.BICUBIC,center=(180,190)),x-180,y-200)
    if p>.62:
        put(fr,card('બેરિકેડ નહીં • રેડિયમ નહીં',bs=70),160,170,ease((p-.62)/.12))
    put(fr,card('ગ્રાફિક્સ (પ્રતીકાત્મક)',bs=36,bc=DK),60,960)
    return fr
court=ImageOps.fit(Image.open(R+'assets/places/gujarat/court_building_lawn_from_owner.jpg').convert('RGB'),(W,H))
def law(t,abs_t,sw):
    fr=zoom(court,1.02+.004*t);fr=ImageEnhance.Brightness(fr).enhance(.75)
    if abs_t<sw[0]:
        put(fr,card('BNS કલમ ૧૨૫(બ)','બેદરકારીથી ગંભીર ઈજા',bs=96,ss=54),110,250,ease(t/.4))
        put(fr,rc('૩ વર્ષ સુધી કેદ','₹૧૦,૦૦૦ સુધી દંડ, અથવા બંને',bs=90,ss=52),110,550,ease((t-2.5)/.4))
    elif abs_t<sw[1]:
        put(fr,card('BNS કલમ ૨૮૫','જાહેર રસ્તે જોખમ ઊભું કરવું',bs=96,ss=54),110,300,ease((abs_t-sw[0])/.4))
        put(fr,rc('₹૫,૦૦૦ સુધી દંડ',bs=90),110,620,ease((abs_t-sw[0]-1)/.4))
    else: put(fr,card('ફરિયાદ કોની સામે?','કોન્ટ્રાક્ટર, કે નજર રાખનારા સાહેબો?',bs=100,ss=54),110,420,ease((abs_t-sw[1])/.4))
    put(fr,card('ગુજરાત હાઈકોર્ટ • ફાઇલ ફોટો',bs=32,bc=DK),W-560,H-160)
    return fr
def tile(p,label):
    im=ImageOps.fit(Image.open(R+p).convert('RGB'),(760,428));c=Image.new('RGBA',(784,540),WH+(255,));c.paste(im,(12,12));d=ImageDraw.Draw(c);d.text((392,490),label,font=F(36),fill=RED,anchor='mm');return c
T1=tile('assets/thumbnails/jetpur_ladi_road_thumbnail_16x9.jpg','લાડી રોડ • ૨૪ ડિસે. ૨૦૨૬')
T2=tile('videos/2026-12-28-bordi-samadhiyala-cc-road/1_YouTube_Long_Bordi_Samadhiyala_CC_Road_Thumbnail.jpg','બોરડી સમઢિયાળા • ડિસે. ૨૦૨૬')
def old(t):
    fr=Image.new('RGB',(W,H),(14,30,80))
    put(fr,rc('જૂનો હિસાબ: આ જ જેતપુર પંથક',bs=62),70,60,ease(t/.3))
    put(fr,T1,110-int((1-ease((t-.8)/.4))*900),280,ease((t-.8)/.4));put(fr,T2,1020+int((1-ease((t-3)/.4))*900),280,ease((t-3)/.4))
    put(fr,card('કાગવડ પુલ અકસ્માત • ડિસે. ૨૦૨૬',bs=46),560,860,ease((t-5)/.4))
    return fr
mla=Image.open(R+'assets/people/jayesh_radadiya_cutout.png').convert('RGBA');mla=mla.crop(mla.getbbox());mla=mla.resize((int(mla.width*880/mla.height),880),Image.LANCZOS)
def leader(t,abs_t,sw):
    fr=Image.new('RGB',(W,H),(246,244,240));d=ImageDraw.Draw(fr);d.rectangle((1230,0,W,H),fill=NAVY)
    put(fr,mla,1575-mla.width//2+int((1-ease(t/.4))*300),H-70-mla.height)
    put(fr,card('ધારાસભ્ય જયેશ રાદડિયા','જેતપુર  •  ફાઇલ ફોટો',bs=64,ss=38,bc=NAVY),70,200,ease(t/.4))
    if abs_t<sw: put(fr,card('રાત્રે આ રસ્તે','એક આંટો મારશો, સાહેબ?',bs=84,ss=60),70,480,ease((t-2)/.4))
    else: put(fr,card('ગુજરાત સરકાર,','ખાડા પર લાલ પટ્ટીનું બજેટ નથી?',bs=84,ss=56),70,480,ease((abs_t-sw)/.4))
    return fr
def chrome(fr,t,wm):
    d=ImageDraw.Draw(fr,'RGBA')
    d.rectangle((0,H-70,1250,H),fill=WH);d.rectangle((1250,H-70,W,H),fill=RED)
    d.text((625,H-35),'ભારત સેતુ ન્યૂઝ',font=F(38),fill=RED,anchor='mm');d.text((1585,H-35),'જેતપુર, રાજકોટ',font=F(36),fill=WH,anchor='mm')
    if wm:
        x,y=[(90,200),(1300,420),(120,480),(900,120)][int(t//5)%4];d.text((x,y),'ભારત સેતુ ન્યૂઝ',font=F(34,700),fill=(255,255,255,100))
    put(fr,LG,W-LG.width-30,20)
chip=card('થાણાગાલોળ – ખીરસરા','તા. જેતપુર  •  જિ. રાજકોટ',bs=48,ss=30)
# ---- timeline: (voice start, voice end, [(dur_weight_end, kind, args)])
BITES={'b1':(690,5.9,14.1,'સંજય ગોહિલ','ઇજાગ્રસ્ત યુવક'),'b2':(682,12.8,20.1,'જીતેશભાઈ ગોહેલ','સ્થાનિક'),'b3':(687,4.1,12.2,'રમણીકભાઈ ઉંડાણ','સ્થાનિક')}
# shot: (end_time_in_voice, kind, clip, ss, card)
HL=[(2.15,'v',692,.3,card('ખાડો ખોદે કોઈ,','ને પડે કોઈ!',bs=100,ss=84)),
    (4.45,'v',730,.5,rc('જેતપુરમાં કહેવત બદલાઈ!',bs=84)),
    (7.35,'v',685,.5,card('રાત્રે યુવક નીકળ્યો... રસ્તો ગાયબ!',bs=76)),
    (11.05,'v',694,.5,card('તંત્ર એક ચીજ ભૂલી ગયું...','કઈ?',bs=76,ss=64)),
    (13.5,'v',686,.5,rc('જુઓ પૂરો અહેવાલ',bs=100))]
BODY=[(16.25,'map'),
 (21.95,'v',731,.5,card('પુલનું કામ ચાલુ','થાણાગાલોળ અને ખીરસરા વચ્ચે')),
 (23.75,'v',694,2.5,card('ઊંડો ખાડો ખોદાયો',bs=84)),
 (25.45,'v',732,2.0,rc('બેરિકેડ? નહીં!',bs=100)),
 (27.2,'v',685,2.5,rc('રેડિયમ પટ્ટા? નહીં!',bs=100)),
 (29.8,'v',730,3.0,rc('ખાડાનું ચેતવણી બોર્ડ? નહીં!',bs=90)),
 (35.9,'night'),
 (37.65,'v',699,.5,card('બંને હાથમાં ફ્રેક્ચર','સંજયભાઈ ગોહિલ  •  થાણાગાલોળ')),
 (40.9,'v',683,.5,card('સિદ્ધપરા હોસ્પિટલ, જેતપુર','સારવાર ચાલુ')),
 (43.5,'v',692,3.0,card('વાહનને પણ મોટું નુકસાન')),
 'b1',
 (46.4,'v',729,.2,rc('અસલી વાત હજી બાકી છે!',bs=92)),
 (51.9,'z',729,1.5,card('બોર્ડ તો છે!','ભારે વાહનોને નબળા પુલની ચેતવણી',bs=84,ss=50)),
 (54.6,'v',730,2.0,card('ખાડા વિશે એક અક્ષર નહીં!',bs=84)),
 (57.9,'v',692,1.0,card('"હું ક્યાં ભારે વાહન છું!"','બાઈકવાળો શું સમજે?')),
 (65.0,'v',694,1.0,rc('ખાડો ખોદ્યો હોંશે હોંશે,','બોર્ડ ભૂલ્યા ભાઈ...  પડે એ જાણે, સાહેબને શું કાંઈ!',bs=70,ss=46)),
 'b2','b3',
 (88.3,'law'),
 (99.05,'old'),
 (110.3,'leader'),
 (115.5,'v',732,.5,card('ગ્રામજનોમાં ભારે રોષ','જવાબદારો સામે કડક કાર્યવાહીની માગ')),
 (119.65,'v',730,5.0,rc('બીજો કોઈ પડે એની રાહ જુઓ છો?',bs=76)),
 (123.14,'v',685,3.0,card('ચિરાગ સોલંકી','જેતપુર તાલુકા પત્રકાર  •  ભારત સેતુ',bs=80,bc=NAVY))]
LAWSW=(77.4,83.5); LEADSW=104.0   # tuned to pauses
LAWSW=(77.4,85.3)
HE=13.5
chain='highpass=f=90,afftdn=nf=-25,acompressor=threshold=-20dB:ratio=3:attack=8:release=150:makeup=2,loudnorm=I=-16:TP=-1.5'
def load(p,ss=0,t=None,af=None):
    c=['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',p,'-vn']+(['-af',af] if af else [])+['-f','f32le','-ac','2','-ar',str(SR),'-']
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
rms=lambda x:np.sqrt((x**2).mean())
VO=load('vo.wav')
def seg(a,b):
    x=VO[int(a*SR):int(b*SR)].copy();k=int(.02*SR);x[:k]*=np.linspace(0,1,k)[:,None];x[-k:]*=np.linspace(1,0,k)[:,None];return x
# flatten body into items
items=[];cur=14.4
for s in BODY:
    if isinstance(s,str):
        n,a,b,nm,ro=BITES[s];N=round((b-a)*30)
        items.append((N,'bite',(n,a,card(nm,ro,bs=58,ss=36,bc=NAVY)),None,None))
    else:
        e=s[0];N=round((e-cur)*30);items.append((N,s[1],s[2:],cur,e));cur=e
cl=load(R+'assets/brand/closing_voice_youtube.wav');cl*=rms(VO)/rms(cl)
CLN=int((len(cl)/SR+1.0)*30)
def render(N,kind,args,a,sink,hook=False):
    FR=frames(args[0],args[1],N/30) if kind in ('v','z','bite') else None
    for i in range(N):
        t=i/30;abs_t=(a or 0)+t
        if kind=='map': fr=mapframe(t)
        elif kind=='night': fr=night(t,N/30)
        elif kind=='law': fr=law(t,abs_t,LAWSW)
        elif kind=='old': fr=old(t)
        elif kind=='leader': fr=leader(t,abs_t,LEADSW)
        else:
            fr=next(FR)
            if kind=='z': fr=zoom(fr,1+1.3*ease((t-.3)/1.5),.24,.33)
            else: fr=zoom(fr,1.02+.06*i/N)
            c=args[2]
            put(fr,c,70-(1-ease(t/.35))*900,H-110-c.height)
            if kind=='bite': put(fr,rc('બાઈટ',bs=40),70,H-125-c.height-90)
            put(fr,chip,40,40)
        chrome(fr,abs_t,wm=kind in ('v','z'))
        sink.write(fr.tobytes())
def endcard(sink):
    big=logo.resize((760,int(logo.height*760/logo.width)),Image.LANCZOS)
    for i in range(CLN):
        t=i/30;fr=Image.new('RGB',(W,H),(250,249,246));d=ImageDraw.Draw(fr);put(fr,big,(W-760)//2,90,ease(t/.4));y=90+big.height+70
        d.text((960,y),'તમારા વિસ્તારના સ્થાનિક સમાચાર માટે',font=F(56),fill=DK,anchor='mm')
        bw=int(1000*(1+.03*np.sin(t*5)));d.rounded_rectangle((960-bw//2,y+60,960+bw//2,y+190),65,fill=RED)
        d.text((960,y+125),'સબસ્ક્રાઇબ કરો: ભારત સેતુ ન્યૂઝ',font=F(58),fill=WH,anchor='mm')
        d.text((960,y+270),'જાહેરાત માટે સંપર્ક કરો: 9326358974',font=F(44),fill=NAVY,anchor='mm')
        sink.write(fr.tobytes())
def enc(out): return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
hl=[];cur=0
for e,k,n,ss,c in HL: hl.append((round(e*30)-round(cur*30),k,(n,ss,c),cur));cur=e
if len(sys.argv)>1:
    ims=[]
    class K:
        def __init__(s): s.b=[]
        def write(s,b): s.b.append(b); s.b[:]=s.b[-1:]
    picks=[(hl[0][0],'v',hl[0][2],0)]+[(it[0],it[1],it[2],it[3]) for it in items if it[1] in('map','night','law','old','leader','z','bite')]
    for N,k,ar,a in picks:
        kk=K();render(int(N*.85),k,ar,a,kk);ims.append(Image.frombytes('RGB',(W,H),kk.b[0]))
    s=Image.new('RGB',(1920,360*((len(ims)+2)//3)))
    for i,m in enumerate(ims): s.paste(m.resize((640,360)),((i%3)*640,(i//3)*360))
    s.save('stills.jpg');sys.exit()
e=enc('A.mp4')
for N,k,ar,a in hl: render(N,k,ar,a,e.stdin,hook=True)
e.stdin.close();e.wait()
e=enc('C.mp4')
for N,k,ar,a,b in items: render(N,k,ar,a,e.stdin)
endcard(e.stdin);e.stdin.close();e.wait()
# audio
mu=load(R+'assets/music/lokdayro_instrumental_90s.mp3')
def bed(x,off=0,duck=None):
    n=len(x);m=np.tile(mu,((n+off)//len(mu)+2,1))[off:off+n]*(.022/rms(mu))
    if duck is not None: m=m*duck[:n,None]
    return x+m
def add(M,x,t,g=1):
    i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def ding(f=1320,d=.45):
    t=np.arange(int(d*SR))/SR;x=(np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t))*np.exp(-t*9)*.08;return np.stack([x,x],1).astype(np.float32)
def whoosh(d=.35):
    n=int(d*SR);x=np.convolve(np.random.RandomState(1).randn(n),np.ones(24)/24,'same')*np.sin(np.linspace(0,np.pi,n))**2*.25;return np.stack([x,x],1).astype(np.float32)
def thud():
    t=np.arange(int(.6*SR))/SR;x=np.sin(2*np.pi*(90-60*t)*t)*np.exp(-t*7)*.5;return np.stack([x,x],1).astype(np.float32)
na=sum(h[0] for h in hl)/30
A=np.zeros((int(round(na*SR)),2),np.float32);add(A,seg(0,HE),0);add(A,ding(660,.7),0,1.2);tt=0
for N,k,ar,a in hl:
    if tt: add(A,whoosh(),tt-.1);add(A,ding(),tt+.2)
    tt+=N/30
A=bed(A)
total=(sum(i[0] for i in items)+CLN)/30
C=np.zeros((int(round(total*SR)),2),np.float32);duck=np.ones(len(C),np.float32);tt=0
for N,k,ar,a,b in items:
    d=N/30;add(C,whoosh(),max(0,tt-.1))
    if k=='bite':
        add(C,load(path(ar[0]),ar[1],d,chain),tt);duck[int(tt*SR):int((tt+d)*SR)]=.3
    else:
        add(C,seg(a,b),tt)
        if k=='night': add(C,thud(),tt+d*.8)
        if k in('law','old','leader'): add(C,ding(),tt+.3)
    tt+=d
add(C,ding(),tt+.2);add(C,cl,tt+.3)
C=bed(C,len(A),duck)
for name,x in (('A',A),('C',C)):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','alimiter=limit=0.85:level=0',f'{name}.wav'],input=x.astype(np.float32).tobytes(),check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i','A.mp4','-i','A.wav','-i',R+'assets/brand/BharatSetu_RedIntro_16x9.mp4','-i','C.mp4','-i','C.wav','-filter_complex',
 '[0:v]setsar=1[v0];[1:a]aresample=48000[a0];[2:v]scale=1920:1080,fps=30,setsar=1,format=yuv420p[v1];[2:a]aresample=48000,aformat=channel_layouts=stereo[a1];[3:v]setsar=1[v2];[v0][a0][v1][a1][v2][4:a]concat=n=3:v=1:a=1[v][a]',
 '-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','1_YouTube_Long_Jetpur_Khado_16x9.mp4'],check=True)
