import sys,subprocess,glob,re,numpy as np
src=open('/tmp/bsv/tools/jesar_theme/long.py').read()
R='/tmp/bsv/'
head=src[:src.index('def clip(n)')].replace("R='/home/claude/bharat-setu-video/'","R='/tmp/bsv/'")
exec(head)
U='/mnt/user-data/uploads/'
SR_=R+'videos/2026-12-30-syed-rajpara-gatar/clips/'
def path(n): return SR_+n+'.mp4' if n.startswith('c4') else glob.glob(U+'*'+n+'.mp4')[0]
def probe(p): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]))
def frames(n,ss,dur):
    p=subprocess.Popen(['ffmpeg','-v','error','-stream_loop','-1','-ss',str(ss),'-i',path(n),'-t',str(dur+.3),'-an','-vf','fps=30,scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,unsharp=5:5:0.5','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    last=None;size=W*H*3
    for _ in range(int(dur*30)+2):
        b=p.stdout.read(size)
        if len(b)==size: last=Image.frombytes('RGB',(W,H),b)
        yield last
def photo(n): return ImageOps.fit(Image.open(n if n.startswith('/') else glob.glob(U+n+'-image.jpg')[0]).convert('RGB'),(W,H),Image.LANCZOS)
def zoom(im,z):
    w,h=W/z,H/z;return im.resize((W,H),Image.BILINEAR,box=((W-w)/2,(H-h)/2,(W+w)/2,(H+h)/2))
s=open(R+'website/map.js').read()
def polys(d):
    return [list(zip(n[0::2],n[1::2])) for n in ([float(v) for v in re.findall(r'-?\d+\.?\d*',q)] for q in d.split('M')) if len(n)>5]
P=[(n,polys(d)) for n,d in re.findall(r'\["([^"]+)",\s*\d+,\s*\d+,\s*"([^"]+)"',s)]
xs=[x for _,pp in P for p in pp for x,y in p];ys=[y for _,pp in P for p in pp for x,y in p]
def mapframe(t):
    fr=Image.new('RGB',(W,H),(12,22,52));sc=min(1150/(max(xs)-min(xs)),880/(max(ys)-min(ys)))
    T=lambda p:[((x-min(xs))*sc+80,(y-min(ys))*sc+90) for x,y in p];d=ImageDraw.Draw(fr)
    for n,pp in P:
        for p in pp: d.polygon(T(p),fill=(48,66,112),outline=(150,170,215))
    bh=[p for n,pp in P if n=='ગીર સોમનાથ' for p in pp];a=ease((t-.3)/.5)
    for p in bh: d.polygon(T(p),fill=tuple(int(c0+(c1-c0)*a) for c0,c1 in zip((48,66,112),(220,30,40))),outline=WH,width=3)
    q=T(max(bh,key=len));cx=sum(x for x,y in q)/len(q);cy=sum(y for x,y in q)/len(q)
    r=30+(t*60)%60;d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=YE,width=5)
    put(fr,card('ગીર સોમનાથ જિલ્લો',bs=62),1190,330,ease((t-.4)/.4))
    put(fr,card('ગીર ગઢડા તાલુકો',bs=62),1190,480,ease((t-1.2)/.4))
    put(fr,card('હારમડીયા ગામ',bs=82,bc=WH,fill=RED),1190,630,ease((t-2.0)/.4))
    return fr
m=re.search(r"^chain=.*?^VO=",src,re.S|re.M).group(0)[:-3];exec(m)
subprocess.run(['ffmpeg','-v','error','-y','-i','vo.mp3','-af',chain,'-ar','48000','-ac','2','long_clean.wav'],check=True)
exec(src[src.index("VO=load('long_clean.wav')"):src.index('HE=8.93')])
HE=9.1;CL=len(VO)/SR
CV=load(R+'assets/brand/closing_voice_youtube.wav');CV*=rms(VO)/rms(CV);CL_D=len(CV)/SR+.8
def neta(n,h=600):
    im=Image.open(R+f'website/neta/{n}.webp').convert('RGB');return im.resize((int(im.width*h/im.height),h),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,80,2))
N1,N2=neta('m93'),neta('m22')
def leader(k,t):
    fr=Image.new('RGB',(W,H),(246,244,240));d=ImageDraw.Draw(fr);d.rectangle((1230,0,W,H),fill=(14,30,80))
    im=N1 if k=='mla' else N2;x=1575-im.width//2+int((1-ease(t/.4))*200)
    d.rectangle((x-10,230,x+im.width+10,250+im.height),fill=WH);fr.paste(im,(x,240))
    if k=='mla':
        put(fr,card('ધારાસભ્ય કાળુભાઈ રાઠોડ','ઉના  •  ભાજપ',bs=58,ss=40,bc=NAVY),70,240,ease(t/.4))
        put(fr,card('આ રસ્તે ચાલીને બતાવશો?',bs=68,bc=WH,fill=RED),70,520,ease((t-1.4)/.4))
    else:
        put(fr,card('પંચાયત મંત્રી ઋષિકેશ પટેલ',bs=58,bc=NAVY),70,240,ease(t/.4))
        put(fr,card('સ્વચ્છતા કાગળ પર છે','કે ગામમાં?',bs=70,ss=64,bc=WH,fill=RED),70,520,ease((t-1.2)/.4))
    return fr
def C(a,b=None,**k): return card(a,b,**k)
R_=dict(bc=WH,fill=RED)
SS=R+'assets/places/gir_somnath/taluka_seva_sadan_girgadhada.jpg'
HL=[(0,2.35,'1000323314',1.0,C('રસ્તો શોધો તો ઇનામ!','હારમડીયા  •  તા. ગીર ગઢડા  •  જિ. ગીર સોમનાથ',bs=100,ss=46)),
 (2.35,5.6,'1000323315',6.0,C('ગટરનું રાજ, તંત્ર ગુમ!',bs=100,**R_)),
 (5.6,7.15,'p:1280a571',0,C('પણ મચ્છરોએ તો અહીં...',bs=96)),
 (7.15,HE,'c414',1.0 ,C('જુઓ પૂરો અહેવાલ',bs=96,**R_))]
HL[3]=(7.15,HE,'1000323316',1.0,HL[3][4])
BODY=[(HE,13.1,'map',0,None),
 (13.1,17.3,'1000323316',4.0,[(0,C('આ નદી નથી, નહેર પણ નથી...',bs=72)),(2.2,C('આ છે ગામનો રસ્તો!',bs=96,**R_))]),
 (17.3,20.3,'p:2df207fb',0,C('ગામ હોય ત્યાં ઉકરડો હોય...',bs=76)),
 (20.3,23.4,'p:84f80dd3',0,C('અહીં ઉકરડો છે, ને વચ્ચે ગામ!',bs=80,**R_)),
 (23.4,31.0,'1000323314',5.0,[(0,C('ઠેરઠેર કચરો, ગંદું પાણી',bs=80)),(3.6,C('સફાઈ વ્યવસ્થા ખાડે','ગ્રામજનોનો આક્ષેપ',bs=76,ss=46))]),
 (31.0,34.8,'p:99b3db10',0,C('રોગચાળો ફેલાય તો','જવાબ કોણ આપશે?',bs=76,ss=64)),
 (34.8,44.9,'1000323315',0.5,[(0,C('ગટર આવી ઘરને દ્વાર,','સાહેબ ગયા બહારગામ!',bs=72,ss=60,**R_)),(4.9,C('મચ્છર બોલ્યા ગણગણ કરતા,','હવે આ અમારું ગામ!',bs=72,ss=60,**R_))]),
 (44.9,49.95,'p:1280a571',0,C('વસ્તી: 6,439','2011ની વસ્તી ગણતરી',bs=96,ss=46)),
 (49.95,55.95,'p:'+SS,0,[(0,C('₹650 કરોડ','નિર્મળ ગ્રામ યોજના (ગ્રામીણ સ્વચ્છતા)  •  રાજ્ય બજેટ 2026-27',bs=120,ss=44)),(3.6,C('હારમડીયાના ભાગે શું?','તાલુકા સેવા સદન, ગીર ગઢડા',bs=80,ss=44))]),
 (55.95,60.7,'1000323314',11.0,C('સાવરણો કે ખાલી ભાષણ?',bs=90,**R_)),
 (60.7,62.8,'1000323316',0.5,C('અસલી વાત હજી બાકી છે!',bs=88,**R_)),
 (62.8,66.4,'c416',2.0,C('સૈયદ રાજપરા, તા. ઉના','અમારો 30 ડિસેમ્બર 2026નો અહેવાલ',bs=76,ss=44)),
 (66.4,70.5,'c414',3.0,C('ગામ બદલાયું,','ગંદકી એની એ!',bs=84,ss=72,**R_)),
 (70.5,74.7,'mla',0,None),
 (74.7,79.1,'min',0,None),
 (79.1,86.3,'p:0e2280dd',0,[(0,C('તાત્કાલિક સફાઈ કરો','બેદરકારોની જવાબદારી નક્કી કરો  •  ગ્રામજનોની માંગ',bs=80,ss=44)),(5.3,C('નહીં તો ઉગ્ર રજૂઆત!',bs=88,**R_))]),
 (86.3,CL,'1000323315',11.0,C('રજાક નાયા','જિલ્લા પત્રકાર, ગીર સોમનાથ  •  ભારત સેતુ',bs=80,ss=44,bc=NAVY))]
chipP=C('હારમડીયા','તા. ગીર ગઢડા  •  જિ. ગીર સોમનાથ',bs=54,ss=30)
def chrome(fr,t,wm):
    d=ImageDraw.Draw(fr,'RGBA')
    d.rectangle((0,H-70,1250,H),fill=WH);d.rectangle((1250,H-70,W,H),fill=RED)
    d.text((625,H-35),'ભારત સેતુ ન્યૂઝ',font=F(38),fill=RED,anchor='mm');d.text((1585,H-35),'ગીર ગઢડા, ગીર સોમનાથ',font=F(36),fill=WH,anchor='mm')
    if wm:
        x,y=[(90,200),(1300,420),(120,480),(900,120)][int(t//5)%4];d.text((x,y),'ભારત સેતુ ન્યૂઝ',font=F(34,700),fill=(255,255,255,110))
    put(fr,LG,W-LG.width-30,20)
def scene(seg,sink,hook=False,only=None):
    a,b,n,ss,c=seg;N=round(b*30)-round(a*30);foot=n not in('map','mla','min')
    FR=frames(n,ss,b-a) if foot and not n.startswith('p:') else None
    PH=photo(n[2:]) if n.startswith('p:') else None
    for i in range(N):
        t=i/30
        if n=='map': fr=mapframe(t)
        elif n in('mla','min'): fr=leader(n,t)
        else:
            fr=next(FR) if FR else PH
            if only is not None and i!=only: continue
            fr=zoom(fr,1.02+.07*t/(b-a))
        if only is not None and i!=only: continue
        if c is not None:
            if isinstance(c,list): t0,cc=[x for x in c if x[0]<=t][-1]
            else: t0,cc=0,c
            put(fr,cc,70-(1-ease((t-t0)/.35))*900,H-110-cc.height)
        if foot and not hook: put(fr,chipP,40,40)
        chrome(fr,a+t,foot);sink.write(fr.tobytes())
exec(src[src.index('def endcard(sink):'):src.index('def enc(out):')])
exec(src[src.index('def enc(out):'):src.index('if len(sys.argv)>1:')])
def thumb():
    im=Image.new('RGB',(1280,720),(251,250,247))
    ph=ImageOps.fit(Image.open(glob.glob(U+'2df207fb-image.jpg')[0]).convert('RGB'),(700,720),centering=(.62,.5));m=Image.new('L',ph.size,255);dm=ImageDraw.Draw(m)
    for x in range(130): dm.line((x,0,x,720),fill=int(255*x/130))
    im.paste(ph,(580,0),m);d=ImageDraw.Draw(im)
    d.text((40,105),'હારમડીયા',font=F(130),fill=RED,anchor='lm');d.text((45,210),'તા. ગીર ગઢડા  •  જિ. ગીર સોમનાથ',font=F(34),fill=DK,anchor='lm')
    d.text((40,325),'ગામ કે',font=F(96),fill=DK,anchor='lm');d.text((40,460),'ગટરનું રાજ?',font=F(100),fill=RED,anchor='lm')
    d.rectangle((0,640,1280,720),fill=NAVY);d.text((40,680),'અહેવાલ: રજાક નાયા, જિલ્લા પત્રકાર, ગીર સોમનાથ',font=F(34),fill=WH,anchor='lm')
    p=neta('m93',300);x=1240-p.width;d.rectangle((x-8,262,x+p.width+8,640),fill=WH);im.paste(p,(x,270))
    d.rectangle((x-8,578,x+p.width+8,640),fill=RED);d.text((x+p.width/2,609),'MLA કાળુભાઈ',font=F(28),fill=WH,anchor='mm')
    l=lg(230);put(im,l,1280-l.width-10,5);return im
TH=thumb();TH.save('1_YouTube_Long_Harmadiya_Thumbnail.jpg',quality=94)
if len(sys.argv)>1:
    got=[]
    class K:
        def write(s,b): got.append(Image.frombytes('RGB',(W,H),b))
    for seg in HL[:1]+[BODY[i] for i in (0,1,6,8,11,13,14,16)]:
        scene(seg,K(),hook=seg in HL,only=int((seg[1]-seg[0])*30*.8))
    endcard(type('L',(),{'write':lambda s,b:None})() ) if False else None
    sh=Image.new('RGB',(1920,1080))
    for i,m in enumerate(got[:9]): sh.paste(m.resize((640,360)),((i%3)*640,(i//3)*360))
    sh.save('stills.jpg');sys.exit()
e=enc('A.mp4')
for x in HL: scene(x,e.stdin,hook=True)
e.stdin.close();e.wait()
e=enc('C.mp4')
for x in BODY: scene(x,e.stdin)
endcard(e.stdin);e.stdin.close();e.wait()
mu=load(R+'assets/music/lokdayro_instrumental_90s.mp3')
def bed(x,off=0):
    n=len(x);mm=np.tile(mu,((n+off)//len(mu)+2,1))[off:off+n];return x+mm*(.025/rms(mu))
def add(M,x,t,g=1):
    i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
na=sum(round(b*30)-round(a*30) for a,b,*_ in HL)/30
A=np.zeros((int(na*SR),2),np.float32);add(A,VO[:int(HE*SR)],0);add(A,ding(660,.7),0,1.2)
for x in HL[1:]: add(A,whoosh(),x[0]-.1);add(A,ding(),x[0]+.2)
A=bed(A)
nb=sum(round(b*30)-round(a*30) for a,b,*_ in BODY)/30;nc=nb+int(CL_D*30)/30
Cc=np.zeros((int(nc*SR),2),np.float32);add(Cc,VO[int(HE*SR):],0);add(Cc,CV,nb+.15)
for x in BODY: add(Cc,whoosh(),max(0,x[0]-HE-.1))
for tt in (15.3,35.0,39.8,50.0,66.5,71.9,75.9,84.4): add(Cc,ding(),tt-HE)
Cc=bed(Cc,len(A))
for name,x in (('A',A),('C',Cc)):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','alimiter=limit=0.85:level=0',f'{name}.wav'],input=x.astype(np.float32).tobytes(),check=True)
fc=src[src.index("'[0:v]setsar=1[v0]"):]
fc=fc[1:fc.index("',\n")] if "',\n" in fc else fc[1:fc.index("',")]
subprocess.run(['ffmpeg','-v','error','-y','-i','A.mp4','-i','A.wav','-i',R+'assets/brand/BharatSetu_RedIntro_16x9.mp4','-i','C.mp4','-i','C.wav','-filter_complex',fc,'-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','1_YouTube_Long_Harmadiya_16x9.mp4'],check=True)
