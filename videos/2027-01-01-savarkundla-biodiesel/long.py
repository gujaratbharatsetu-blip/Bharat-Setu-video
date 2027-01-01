import sys,glob,re,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
exec(open('common.py').read())
def clip(n): return glob.glob(f'/mnt/user-data/uploads/*1000319{n}.mp4')[0]
def frames(n,ss,dur):
    p=subprocess.Popen(['ffmpeg','-v','error','-stream_loop','-1','-ss',str(ss),'-i',clip(n),'-t',str(dur+.3),'-vf','fps=30,scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,unsharp=5:5:0.5','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    last=None
    for _ in range(int(dur*30)+2):
        b=p.stdout.read(W*H*3)
        if len(b)==W*H*3: last=Image.frombytes('RGB',(W,H),b)
        yield last
    p.kill()
def zoom(im,z):
    w,h=W/z,H/z;return im.resize((W,H),Image.BILINEAR,box=((W-w)/2,(H-h)/2,(W+w)/2,(H+h)/2))
def logo_frames(w,h):
    p=subprocess.Popen(['ffmpeg','-v','error','-stream_loop','-1','-c:v','libvpx-vp9','-i',R+'assets/brand/newyear_2027/logo_toli_welcome.webm','-vf',f'fps=30,scale={w}:{h}:flags=lanczos,format=rgba','-f','rawvideo','-pix_fmt','rgba','-'],stdout=subprocess.PIPE)
    while True: yield Image.frombytes('RGBA',(w,h),p.stdout.read(w*h*4))
NL=logo_frames(490,296)
# map
ms=open(R+'website/map.js').read()
MAP=[(n,d) for n,d in re.findall(r'\["([^"]+)",\s*\d+,\s*\d+,\s*"([^"]+)"',ms)]
def polys(d): return [list(zip(n[0::2],n[1::2])) for n in ([float(v) for v in re.findall(r'-?\d+\.?\d*',s)] for s in d.split('M')) if len(n)>5]
P=[(n,polys(d)) for n,d in MAP]
xs=[x for _,pp in P for p in pp for x,y in p];ys=[y for _,pp in P for p in pp for x,y in p]
assert any(n=='અમરેલી' for n,_ in P)
def mapframe(t):
    fr=Image.new('RGB',(W,H),(12,22,52));sc=min(1150/(max(xs)-min(xs)),880/(max(ys)-min(ys)))
    T=lambda p:[((x-min(xs))*sc+60,(y-min(ys))*sc+110) for x,y in p]
    d=ImageDraw.Draw(fr)
    am=[p for n,pp in P if n=='અમરેલી' for p in pp]
    for n,pp in P:
        for p in pp: d.polygon(T(p),fill=(48,66,112),outline=(150,170,215))
    a=ease((t-.3)/.5)
    for p in am: d.polygon(T(p),fill=tuple(int(c0+(c1-c0)*a) for c0,c1 in zip((48,66,112),(220,30,40))),outline=WH,width=3)
    q=T(max(am,key=len));cx=sum(x for x,y in q)/len(q);cy=sum(y for x,y in q)/len(q)
    r=30+(t*60)%60;d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=YE,width=5)
    put(fr,card('અમરેલી જિલ્લો',bs=76),1230,380,ease((t-.4)/.4))
    put(fr,card('સાવરકુંડલા',bs=92,bc=WH,fill=RED),1230,540,ease((t-1.2)/.4))
    put(fr,card('બે સ્થળે બાયોડીઝલ',bs=62),1230,720,ease((t-2.6)/.4))
    return fr
def bg(path=None,dark=.38):
    if not path: 
        g=Image.new('RGB',(W,H),(14,26,62));return g
    return ImageOps.fit(Image.open(R+path).convert('RGB'),(W,H)).filter(ImageFilter.GaussianBlur(3)).point(lambda v:int(v*dark))
def text(fr,x,y,s,size,c,a=1,anc='mm'):
    if a<=0: return
    l=Image.new('RGBA',(W,H));d=ImageDraw.Draw(l);f=F(size)
    while f.getlength(s)>1800: size-=2;f=F(size)
    d.text((x,y),s,font=f,fill=c+(int(255*a),),anchor=anc,stroke_width=3,stroke_fill=(0,0,0,int(150*a)));fr.paste(l,(0,0),l)
def site(t,kicker,road,name,litres,value,extra):
    fr=bg();d=ImageDraw.Draw(fr);d.rectangle((0,0,W,16),fill=RED)
    put(fr,card(kicker,bs=48,bc=WH,fill=RED),90,90,ease(t/.3))
    text(fr,90,290,road,52,(190,205,240),ease((t-.3)/.3),'lm')
    text(fr,90,390,name,96,WH,ease((t-.6)/.3),'lm')
    n=int(round(litres*ease((t-2.2)/1.4)/100)*100)
    text(fr,90,570,f'{n:,} લીટર',180,YE,ease((t-2.2)/.3),'lm')
    text(fr,90,740,'કિંમત: '+value,84,WH,ease((t-4.2)/.3),'lm')
    put(fr,card(extra,bs=50),90,850,ease((t-6)/.3))
    return fr
def total(t):
    fr=bg();put(fr,card('બંને સ્થળ મળીને',bs=56,bc=WH,fill=RED),90,100,ease(t/.3))
    for i,(l,v,m) in enumerate((('મૈત્રી',4000,'4,000 લીટર'),('બી.ડી.એસ.',24000,'24,000 લીટર'))):
        y=300+i*130;a=ease((t-.3-i*.3)/.6);d=ImageDraw.Draw(fr);d.rounded_rectangle((470,y,470+int(900*v/24000*a)+4,y+80),14,fill=YE if i else (120,160,230))
        text(fr,440,y+40,l,52,WH,a,'rm');text(fr,490+int(900*v/24000*a),y+40,m,46,WH,a,'lm')
    text(fr,960,660,'કુલ 28,000 લીટર',150,YE,ease((t-1)/.4));text(fr,960,850,'કિંમત: 24.80 લાખ રૂપિયા',96,WH,ease((t-2.2)/.4));return fr
def person(path,h):
    im=Image.open(R+path).convert('RGBA');return im.resize((int(im.width*h/im.height),h),Image.LANCZOS)
SOL=person('assets/people/ramanbhai_solanki_minister_cutout.png',620)
k=ImageOps.fit(Image.open(R+'website/neta/m97.webp').convert('RGB'),(470,470),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,80,2))
def leaders(t):
    fr=Image.new('RGB',(W,H),(246,244,240));d=ImageDraw.Draw(fr);d.rectangle((0,0,W,16),fill=RED)
    put(fr,card('જવાબ આપો!',bs=84,bc=WH,fill=RED),90,60,ease(t/.3))
    a=ease((t-.2)/.4);put(fr,SOL,240,230,a)
    b=ease((t-1.8)/.4)
    if b>0: put(fr,k.convert('RGBA'),1210,330,b)
    put(fr,card('રમણભાઈ સોલંકી','અન્ન અને નાગરિક પુરવઠા મંત્રી',bs=58,ss=34,bc=NAVY),230,820,a)
    put(fr,card('મહેશ કસવાળા','ધારાસભ્ય, સાવરકુંડલા',bs=58,ss=34,bc=NAVY),1200,820,b)
    put(fr,card('ગાડીમાં ભરાયું,','એનો હિસાબ કોણ આપશે?',bs=54,ss=46),740,400,ease((t-4.5)/.4))
    return fr
court='assets/places/gujarat/court_building_lawn_from_owner.jpg'
def law1(t):
    fr=bg(court,.4);put(fr,card('આવશ્યક ચીજવસ્તુ ધારો, કલમ 7',bs=60,bc=WH,fill=RED),90,120,ease(t/.3))
    text(fr,960,450,'3 મહિનાથી 7 વર્ષ',170,YE,ease((t-2)/.4));text(fr,960,640,'સુધીની જેલ અને દંડની જોગવાઈ',80,WH,ease((t-3.2)/.4));return fr
def law2(t,abs_t):
    fr=bg(court,.4);put(fr,card('જ્વલનશીલ પદાર્થમાં બેદરકારી (BNS 287)',bs=56,bc=WH,fill=RED),90,120,ease(t/.3))
    text(fr,960,390,'6 મહિના સુધી જેલ',130,YE,ease((t-1)/.4));text(fr,960,540,'કે 2,000 રૂપિયા દંડ, અથવા બંને',72,WH,ease((t-2)/.4))
    put(fr,card('આ ફરિયાદમાં કઈ કલમ લાગી, તે જાણવા મળ્યું નથી','આરોપ કોર્ટમાં સાબિત થવાના બાકી છે',bs=52,ss=44),90,700,ease((abs_t-100.9)/.4))
    return fr
PS=ImageOps.fit(Image.open(R+'assets/places/amreli/savarkundla_rural_police_station.jpg').convert('RGB'),(W,H),Image.LANCZOS,centering=(.5,.15))
def police(t):
    fr=zoom(PS,1.0+.012*t);put(fr,card('ફાઇલ તસવીર',bs=30),40,190)
    put(fr,card('બે અલગ-અલગ ફરિયાદ','સાવરકુંડલા તાલુકા પોલીસ સ્ટેશન',bs=76,ss=44),70,610,ease((t-.3)/.3))
    put(fr,card('ફરિયાદી: મામલતદાર સુરેશભાઈ બાલાભાઈ દેસાઈ',bs=46,bc=NAVY),70,850,ease((t-1)/.3))
    return fr
C=lambda *a,**k:card(*a,**k)
HE=8.75;BS=9.0
chain_=chain
subprocess.run(['ffmpeg','-v','error','-y','-i','long_voice.mp3','-af',chain_,'-ar',str(SR),'long_clean.wav'],check=True)
VO=load('long_clean.wav');END=len(VO)/SR
CL=load(R+'assets/brand/closing_voice_youtube.wav');CL_D=len(CL)/SR+.5
HL=[(0,3.3,579,.5,C('પંપ ચાલે, સેમ્પલ ફેલ!','સાવરકુંડલા  •  જિ. અમરેલી',bs=100,ss=48)),
 (3.3,5.0,578,2.0,C('ટાંકીમાં કેટલો માલ?',bs=100,bc=WH,fill=RED)),
 (5.0,7.15,576,1.0,C('આંકડો સાંભળશો તો ચોંકશો!',bs=92)),
 (7.15,HE,575,3.0,C('જુઓ પૂરો અહેવાલ',bs=100,bc=WH,fill=RED))]
BODY=[(BS,15.4,'map'),
 (15.4,21.0,575,1.0,C('અગાઉના સેમ્પલ ફેલ!','બે જગ્યાએ ગેરકાયદેસર વેપારનો પર્દાફાશ',bs=80,ss=44)),
 (21.0,25.65,police),
 (25.65,35.9,lambda t:site(t,'પહેલું સ્થળ','સાવરકુંડલા–અમરેલી રોડ','મૈત્રી એન્ટરપ્રાઇઝ',4000,'3.68 લાખ રૂપિયા','પરવાનો નહીં (ફરિયાદ મુજબ)')),
 (35.9,44.0,lambda t:site(t,'બીજું સ્થળ','સાવરકુંડલા–મહુવા રોડ','બી.ડી.એસ. એન્ટરપ્રાઇઝ',24000,'21.12 લાખ રૂપિયા','પરવાનો નહીં (ફરિયાદ મુજબ)')),
 (44.0,47.85,578,4.0,C('ખૂલી ટાંકી તો 21 લાખની!',bs=92,bc=WH,fill=RED)),
 (47.85,54.4,total),
 (54.4,59.85,576,.3,C('આવ્યું ક્યાંથી?','કોની નજર સામે ઊતર્યું?',bs=100,ss=54)),
 (59.85,68.0,lambda t:site_h(t,'ઈશ્વરીયા, અમરેલી','24 જુલાઈએ દરોડો, સેમ્પલ ફેલ','5.40 લાખનો જથ્થો જપ્ત','અહેવાલ: ગુજરાત સમાચાર')),
 (68.0,70.7,lambda t:site_h(t,'ઊંટવડ, તા. બાબરા','પંપ સીઝ','','અહેવાલ: સંદેશ')),
 (70.7,75.95,579,2.0,C('પકડાય ત્યારે પંપ,','ન પકડાય ત્યાં સુધી ધંધો!',bs=90,ss=60)),
 (75.95,86.05,leaders),
 (86.05,92.4,law1),
 (92.4,103.95,lambda t:law2(t,t+92.4)),
 (103.95,108.35,578,0.5,C('મોટા માથા સુધી પહોંચશે?','કોમેન્ટમાં લખો',bs=80,ss=48,bc=WH,fill=RED)),
 (108.35,END+.2,579,5.0,C('અસ્લમ ગાહા','અમરેલી સહયોગી પત્રકાર  •  ભારત સેતુ',bs=72,bc=NAVY))]
def site_h(t,place,what,amt,srcs):
    fr=bg();put(fr,C('આ પહેલો કિસ્સો નથી',bs=60,bc=WH,fill=RED),90,100,ease(t/.3))
    text(fr,960,400,place,110,WH,ease((t-.3)/.3));text(fr,960,570,what,86,YE,ease((t-1)/.3))
    if amt: text(fr,960,710,amt,86,WH,ease((t-3)/.3))
    put(fr,C(srcs,bs=34,bc=DK),90,880,ease((t-.5)/.3));return fr
chip=C('સાવરકુંડલા','જિ. અમરેલી',bs=54,ss=32)
def chrome(fr,t,foot):
    d=ImageDraw.Draw(fr,'RGBA')
    d.rectangle((0,H-70,1250,H),fill=WH);d.rectangle((1250,H-70,W,H),fill=RED)
    d.text((625,H-35),'ભારત સેતુ ન્યૂઝ',font=F(38),fill=RED,anchor='mm');d.text((1585,H-35),'સાવરકુંડલા, અમરેલી',font=F(36),fill=WH,anchor='mm')
    if foot:
        x,y=[(90,330),(1300,480),(120,500),(800,160)][int(t//5)%4];d.text((x,y),'ભારત સેતુ ન્યૂઝ',font=F(34,700),fill=(255,255,255,100))
    put(fr,next(NL),1422,8)
def render(seg,sink,hook=False,samples=None):
    a,b,n=seg[:3];N=round(b*30)-round(a*30);FR=None
    if isinstance(n,int): ss,c=seg[3],seg[4];FR=frames(n,ss,b-a)
    for i in range(N):
        t=i/30
        if n=='map': fr=mapframe(t)
        elif callable(n): fr=n(t)
        else:
            fr=zoom(next(FR),1.02+.05*t/(b-a))
            if not hook: put(fr,chip,40,40)
            put(fr,c,70-(1-ease(t/.35))*900,H-110-c.height)
        chrome(fr,a+t,FR is not None)
        sink.write(fr.tobytes())
def endcard(sink):
    for i in range(int(CL_D*30)):
        t=i/30;fr=Image.new('RGB',(W,H),(250,249,246));d=ImageDraw.Draw(fr)
        big=logo.resize((640,int(logo.height*640/logo.width)),Image.LANCZOS);put(fr,big,(W-640)/2,90,ease(t/.4))
        y=90+big.height+70
        d.text((960,y),'તમારા વિસ્તારના સ્થાનિક સમાચાર માટે',font=F(56),fill=DK,anchor='mm')
        s=1+.03*np.sin(t*5);bw=int(1000*s);d.rounded_rectangle((960-bw/2,y+60,960+bw/2,y+190),65,fill=RED)
        d.text((960,y+125),'સબસ્ક્રાઇબ કરો: ભારત સેતુ ન્યૂઝ',font=F(58),fill=WH,anchor='mm')
        d.text((960,y+270),'જાહેરાત માટે સંપર્ક કરો: 9326358974',font=F(44),fill=NAVY,anchor='mm')
        sink.write(fr.tobytes())
def enc(out): return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
if len(sys.argv)>1:
    ims=[]
    for seg in [HL[0]]+BODY:
        a,b,n=seg[:3];u=(b-a)*.92
        if n=='map': fr=mapframe(u)
        elif callable(n): fr=n(u)
        else:
            fr=list(frames(n,seg[3],1))[5].copy();c=seg[4];put(fr,chip,40,40);put(fr,c,70,H-110-c.height)
        chrome(fr,a+u,isinstance(n,int));ims.append(fr)
    s=Image.new('RGB',(1920,((len(ims)+2)//3)*360))
    for i,m in enumerate(ims): s.paste(m.resize((640,360)),((i%3)*640,(i//3)*360))
    s.save('stills.jpg',quality=85);sys.exit()
e=enc('A.mp4')
for s in HL: render(s,e.stdin,hook=True)
e.stdin.close();e.wait()
e=enc('C.mp4')
for s in BODY: render(s,e.stdin)
endcard(e.stdin);e.stdin.close();e.wait()
mu=load(R+'assets/music/lokdayro_instrumental_90s.mp3')
def bed(x,off=0):
    n=len(x);m=np.tile(mu,((n+off)//len(mu)+2,1))[off:off+n];return x+m*(.025/rms(mu))
def add(M,x,t,g=1):
    i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
na=sum(round(b*30)-round(a*30) for a,b,*_ in HL)/30
A=np.zeros((int(na*SR),2),np.float32);add(A,VO[:int(HE*SR)],0);add(A,ding(660,.7),0,1.2)
for s in HL[1:]: add(A,whoosh(),s[0]-.1);add(A,ding(),s[0]+.2)
A=bed(A)
nb=sum(round(b*30)-round(a*30) for a,b,*_ in BODY)/30
Cx=np.zeros((int((nb+int(CL_D*30)/30)*SR),2),np.float32);add(Cx,VO[int(BS*SR):],0);add(Cx,CL*(rms(VO)/rms(CL)),nb+.1)
for s in BODY: add(Cx,whoosh(),max(0,s[0]-BS-.1))
for tt in (29,39,50,66,76.2,88,101): add(Cx,ding(),tt-BS)
Cx=bed(Cx,len(A))
for name,x in (('A',A),('C',Cx)):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','alimiter=limit=0.85:level=0',f'{name}.wav'],input=x.astype(np.float32).tobytes(),check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i','A.mp4','-i','A.wav','-i',R+'assets/brand/BharatSetu_RedIntro_16x9.mp4','-i','C.mp4','-i','C.wav','-filter_complex',
 '[0:v]setsar=1[v0];[2:v]scale=1920:1080,fps=30,setsar=1,format=yuv420p[v1];[2:a]aresample=48000,aformat=channel_layouts=stereo[a1];[3:v]setsar=1[v2];[v0][1:a][v1][a1][v2][4:a]concat=n=3:v=1:a=1[v][a]',
 '-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','1_YouTube_Long_Savarkundla_Biodiesel_16x9.mp4'],check=True)
