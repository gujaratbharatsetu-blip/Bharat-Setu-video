import sys,re,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
R='/tmp/kutch/repo/';U='/mnt/user-data/uploads/';W,H=1920,1080;SR=48000
base=open('long_base.py').read()
# reuse helpers from the approved theme
exec(base[base.index("RED=(196"):base.index("logo=Image.open")])
logo=Image.open(R+'assets/brand/bharat_setu_logo.png').convert('RGBA');logo=logo.crop(logo.getbbox())
exec(base[base.index("def put("):base.index("def clip(n)")])
def ny():
    p=subprocess.run(['ffmpeg','-v','error','-c:v','libvpx-vp9','-i',R+'assets/brand/newyear_2027/logo_toli_welcome.webm','-vf','scale=490:296','-f','rawvideo','-pix_fmt','rgba','-'],capture_output=True).stdout
    n=490*296*4;return [Image.frombytes('RGBA',(490,296),p[i:i+n]) for i in range(0,len(p)-n+1,n)]
NY=ny();print('logo frames',len(NY))
V={'b':U+'532b39c3-1000321096.mp4','p':U+'f0bd04f3-1000321094.mp4','h':U+'a7b5541a-1000321095.mp4'}
def frames(k,ss,dur):
    p=subprocess.Popen(['ffmpeg','-v','error','-stream_loop','-1','-ss',str(ss),'-i',V[k],'-t',str(dur+.3),'-vf','fps=30,scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,unsharp=5:5:0.5','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    size=W*H*3;last=None
    for _ in range(int(dur*30)+2):
        b=p.stdout.read(size)
        if len(b)==size: last=Image.frombytes('RGB',(W,H),b)
        yield last
def zoom(im,z):
    w,h=W/z,H/z;return im.resize((W,H),Image.BILINEAR,box=((W-w)/2,(H-h)/2,(W+w)/2,(H+h)/2))
PH={k:ImageOps.fit(Image.open(U+v).convert('RGB'),(W,H),centering=(.5,.4)) for k,v in {'P1':'f2ee9afd-image.jpg','P2':'aa37cb84-image.jpg','P3':'8c579471-image.jpg'}.items()}
def lower(big,small=None,**kw): return card(big,small,**kw)
# map
src=open(R+'website/map.js').read()
MAP=[(n,d) for n,d in re.findall(r'\["([^"]+)",\s*\d+,\s*\d+,\s*"([^"]+)"',src)]
def polys(d): return [list(zip(n[0::2],n[1::2])) for n in ([float(v) for v in re.findall(r'-?\d+\.?\d*',s)] for s in d.split('M')) if len(n)>5]
P=[(n,polys(d)) for n,d in MAP]
xs=[x for _,pp in P for p in pp for x,y in p];ys=[y for _,pp in P for p in pp for x,y in p]
KP=[p for n,pp in P if n=='કચ્છ' for p in pp];kx=[x for p in KP for x,y in p];ky=[y for p in KP for x,y in p]
def geo(lon,lat): return (min(xs)+(lon-68.16)/(74.48-68.16)*(max(xs)-min(xs)), max(ys)-(lat-20.12)/(24.71-20.12)*(max(ys)-min(ys)))
def mapframe(t,dots):
    fr=Image.new('RGB',(W,H),(12,22,52));d=ImageDraw.Draw(fr)
    sc=min(1180/(max(kx)-min(kx)),760/(max(ky)-min(ky)))
    z=sc*(.9+.1*ease(t/3));cx,cy=(min(kx)+max(kx))/2,(min(ky)+max(ky))/2
    T=lambda q:((q[0]-cx)*z+690,(q[1]-cy)*z+600)
    for n,pp in P:
        for p in pp: d.polygon([T(q) for q in p],fill=(48,66,112),outline=(150,170,215))
    a=ease((t-.2)/.5)
    for p in KP: d.polygon([T(q) for q in p],fill=tuple(int(c0+(c1-c0)*a) for c0,c1 in zip((48,66,112),(190,40,45))),outline=WH)
    for i,(name,lon,lat) in enumerate(dots):
        if t<.6+i*.5: continue
        x,y=T(geo(lon,lat));r=12+int(5*np.sin(t*6))
        d.ellipse((x-r,y-r,x+r,y+r),fill=YE,outline=WH,width=3)
        d.text((x+24,y),name,font=F(44),fill=WH,anchor='lm',stroke_width=5,stroke_fill=(12,22,52))
    return fr
def gfx(title):
    fr=Image.new('RGB',(W,H),(247,245,240));d=ImageDraw.Draw(fr)
    d.rectangle((0,0,W,16),fill=RED);d.text((80,120),title,font=F(74),fill=NAVY,anchor='lm');d.rectangle((80,190,520,202),fill=RED)
    return fr
mem=Image.open(U+'2c5bd3e9-image.jpg').convert('RGB');mem=mem.resize((int(mem.width*680/mem.height),680),Image.LANCZOS).convert('RGBA')
def row(no,head,sub):
    im=Image.new('RGBA',(1150,150));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,1149,149),24,fill=WH,outline=(200,200,208),width=3)
    d.ellipse((24,30,114,120),fill=RED);d.text((69,75),no,font=F(52),fill=WH,anchor='mm')
    d.text((146,50),head,font=F(50),fill=NAVY,anchor='lm');d.text((146,112),sub,font=F(34,700),fill=DK,anchor='lm');return im
ROWS=[(1.26,row('1','તાલુકા અછત રાહત સમિતિ','હજી બની નથી, એવો આક્ષેપ')),(6.66,row('2','ગામડાંમાં ઘાસડેપો','ઝડપથી શરૂ કરો')),(9.36,row('3','ખડીર અને દૂરનાં ગામોમાં રોજગાર','ગરીબોની હિજરત શરૂ થયાનું કહેવાય છે')),(15.26,row('4','પીવાનું પાણી','આવેદન મુજબ: લોકો હજારો રૂપિયા ખર્ચવા મજબૂર'))]
def g_demand(t):
    fr=gfx('ચાર માગણીઓ');put(fr,mem,1300,330,ease(t/.4))
    for i,(at,im) in enumerate(ROWS): put(fr,im,70-(1-ease((t-at)/.4))*1300,260+i*172,1 if t>=at else 0)
    return fr
def big(fr,y,text,size,col,a=1.0,x=80):
    if a<=0: return
    d=ImageDraw.Draw(fr);d.text((x+(1-a)*-60,y),text,font=F(size),fill=col,anchor='lm')
def g_fig(t):
    fr=gfx('સરકારનો પોતાનો આંકડો  (3 ડિસેમ્બર સુધી)')
    big(fr,320,'પશુ: 9,07,130',104,NAVY,ease((t-1.4)/.4))
    big(fr,480,'ઘાસ: આશરે 20 લાખ કિલો',104,NAVY,ease((t-5)/.4))
    if t>7.9:
        im=card('પશુ દીઠ સવા 2 કિલો પણ નહીં!',bs=100,bc=WH,fill=RED);put(fr,im,80,590,ease((t-7.9)/.4))
    big(fr,870,'ગાય એમાં કેટલા દિવસ કાઢે?',76,RED,ease((t-11)/.4))
    big(fr,960,'સ્ત્રોત: 5 ડિસેમ્બરની સમીક્ષા બેઠકનો અહેવાલ • ગણતરી: ભારત સેતુ',30,DK,1)
    return fr
def photo(path,h,pos=(.5,.3),w=None):
    im=Image.open(path).convert('RGB');im=ImageOps.fit(im,(w or h,h),Image.LANCZOS,centering=pos)
    o=Image.new('RGB',((w or h)+20,h+20),WH);o.paste(im,(10,10));return o.convert('RGBA')
pj=photo(R+'website/neta/m1.webp',560)
def g_mla(t):
    fr=gfx('ખુદ ભાજપના ધારાસભ્ય શું કહે છે?');put(fr,pj,1260,320,ease(t/.4))
    big(fr,320,'પ્રદ્યુમનસિંહ જાડેજા',84,NAVY,ease((t-1.5)/.4));big(fr,420,'ધારાસભ્ય, અબડાસા (ભાજપ)',48,DK,ease((t-1.5)/.4))
    big(fr,530,'વડાપ્રધાનને પત્ર',60,DK,ease((t-4)/.4))
    put(fr,card('“રાહત પૂરતી પહોંચતી નથી”',bs=82,bc=WH,fill=RED),80,620,ease((t-6)/.4))
    big(fr,850,'અબડાસા • નખત્રાણા • લખપત',62,RED,ease((t-7)/.4))
    big(fr,960,'સ્ત્રોત: અકિલા',32,DK)
    return fr
def g_2018(t):
    fr=gfx('જૂનો હિસાબ: 2018 નો દુષ્કાળ')
    put(fr,card('પહેલો ઢોરવાડો છેક ડિસેમ્બરના અંતે',bs=84),80,320,ease((t-1.5)/.4))
    put(fr,card('ત્યાં સુધીમાં હજારો પશુપાલકોની હિજરત',bs=76,bc=WH,fill=RED),80,540,ease((t-5)/.4))
    big(fr,800,'આ વખતે પણ એ જ રસ્તો?',76,NAVY,ease((t-7.5)/.4));big(fr,960,'સ્ત્રોત: The Wire',32,DK)
    return fr
cm=Image.open(R+'assets/people/bhupendra_patel_cm_cutout.png').convert('RGBA');cm=cm.crop(cm.getbbox())
cmb=Image.new('RGB',(520,520),(225,232,244));c2=cm.resize((int(cm.width*510/cm.height),510),Image.LANCZOS);cmb.paste(c2,((520-c2.width)//2,10),c2)
def frame(im):
    o=Image.new('RGB',(540,540),WH);o.paste(im,(10,10));return o.convert('RGBA')
MEET=[(0.2,frame(cmb),'ભૂપેન્દ્ર પટેલ','મુખ્યમંત્રી'),(4.6,photo(R+'website/neta/m65.webp',520),'કાંતિલાલ અમૃતિયા','પ્રભારી મંત્રી, કચ્છ'),(6.4,photo('/tmp/kutch/people/virendrasinh_jadeja_rapar_mla.jpg',520,(.45,.3)),'વીરેન્દ્રસિંહ જાડેજા','ધારાસભ્ય, રાપર')]
def g_meet(t):
    fr=gfx('5 ડિસેમ્બર: ગાંધીધામમાં અછત સમીક્ષા બેઠક');d=ImageDraw.Draw(fr)
    for i,(at,im,n,s) in enumerate(MEET):
        x=75+i*615;a=ease((t-at)/.4)
        if t<at: continue
        put(fr,im,x,280+(1-a)*80,a);d.text((x+270,875),n,font=F(52),fill=NAVY,anchor='mm');d.text((x+270,950),s,font=F(36,700),fill=RED,anchor='mm')
    return fr
def chrome(fr,t,wm=True):
    d=ImageDraw.Draw(fr,'RGBA')
    d.rectangle((0,H-70,1250,H),fill=WH);d.rectangle((1250,H-70,W,H),fill=RED)
    d.text((625,H-35),'ભારત સેતુ ન્યૂઝ',font=F(38),fill=RED,anchor='mm');d.text((1585,H-35),'ભચાઉ, કચ્છ',font=F(36),fill=WH,anchor='mm')
    if wm:
        x,y=[(90,220),(1150,420),(120,480),(800,130)][int(t//5)%4];d.text((x,y),'ભારત સેતુ ન્યૂઝ',font=F(34,700),fill=(255,255,255,100))
    put(fr,NY[int(t*24)%len(NY)],1422,8)
chipP=card('વાગડ','તા. ભચાઉ  •  જિ. કચ્છ',bs=54,ss=30)
VO=load=None
exec(base[base.index("def load(p"):base.index("rms=lambda")].replace("VO=load('long_clean.wav')",""))
exec(base[base.index("chain='"):base.index("def load(p")])
exec(base[base.index("rms=lambda"):base.index("HE=8.93")])
VO=load('long_clean.wav');HV=load('hl_clean.wav');BI=load(V['b'],79.25,11.9);CV=load(R+'assets/brand/closing_voice_youtube.wav')
BI=load('bite_clean.wav');CV*=rms(VO)/rms(CV)
HE=round(len(HV)/SR*30+4)/30;CUT=41.4;BD=len(BI)/SR
# segments: (duration,kind,arg,ss,overlay[(delay,image,y)])
def S(a,b,kind,arg=None,ss=0,ov=()): return (b-a,kind,arg,ss,ov,a)
def L(c,delay=0,y=None): return (delay,c,y)
HL=[S(0,2.8,'v','h',2,[L(card('કચ્છ દુષ્કાળગ્રસ્ત!','જાહેરાતને 2 મહિના  •  વાગડ, તા. ભચાઉ',bs=100,ss=48))]),
 S(2.8,5.5,'ph','P1',0,[L(card('ઘાસ પહોંચ્યું, કે ખાલી કાગળ?',bs=92,bc=WH,fill=RED))]),
 S(5.5,8.2,'v','b',8,[L(card('“એક ટકો કામ નથી”','કોંગ્રેસનો આક્ષેપ',bs=96,ss=48))]),
 S(8.2,13.2,'ph','P3',0,[L(card('સરકારનો પોતાનો ઘાસનો આંકડો...',bs=80)),L(card('ગાય પણ માથું પકડશે!',bs=96,bc=WH,fill=RED),2.6,600)]),
 S(13.2,HE,'v','b',30,[L(card('જુઓ પૂરો અહેવાલ',bs=100,bc=WH,fill=RED))])]
KD=[('ભુજ',69.67,23.25),('ભચાઉ',70.34,23.29),('રાપર',70.65,23.57),('ખડીર',70.22,23.86)]
def R_(a,b,*x,**k): return S(a,b,*x,**k)
BODY=[S(0,5.98,'map',[],0,[L(card('કચ્છ જિલ્લો','26 ઑક્ટોબરે દુષ્કાળગ્રસ્ત જાહેર',bs=54,ss=34),1.2,330)]),
 S(5.98,11.85,'map',KD[1:],0,[L(card('વાગડ','ભચાઉ • રાપર',bs=72,ss=40),.3,300),L(card('“એક ટકો કામ નથી”','કોંગ્રેસનો આક્ષેપ',bs=54,ss=34,bc=WH,fill=RED),2.5,530)]),
 S(11.85,15.5,'v','p',0,[L(card('1 જાન્યુઆરી','પ્રાંત કચેરી, ભચાઉ'))]),
 S(15.5,20.14,'v','h',0,[L(card('મુખ્યમંત્રીના નામે આવેદનપત્ર','ખીમાભાઈ ઢીલા, ભચાઉ તાલુકા કોંગ્રેસ પ્રમુખ સહિત આગેવાનો',bs=70))]),
 S(20.14,41.4,'g',g_demand),
 (BD,'v','b',79.25,[L(card('ભરતભાઈ ઠક્કર','પ્રદેશ કોંગ્રેસ આગેવાન',bs=76,ss=44))],'bite'),
 S(41.4,49.68,'ph','P2',0,[L(card('“આગ લાગે ત્યારે કૂવો ખોદવા ન બેસાય”',bs=68)),L(card('અહીં તો સમિતિ જ ખોદાઈ નથી!','કોંગ્રેસનો આક્ષેપ',bs=72,bc=WH,fill=RED),4.2,560)]),
 S(49.68,55.08,'v','b',45,[L(card('ઘાસ ક્યાં, ને પાણી ક્યાં?','ફાઇલ ફરે છે અહીં ને ત્યાં!',bs=84,ss=56))]),
 S(55.08,57.55,'ph','P1',0,[L(card('અસલી વાત હજી બાકી છે!',bs=100,bc=WH,fill=RED))]),
 S(57.55,70.9,'g',g_fig),S(70.9,83.4,'g',g_mla),S(83.4,93.3,'g',g_2018),S(93.3,102.8,'g',g_meet),
 S(102.8,107.9,'v','h',6,[L(card('સાહેબો, બેઠક તો થઈ ગઈ...','ખડીરમાં ઘાસ અને પાણી ક્યારે પહોંચશે?',bs=70,ss=54))]),
 S(107.9,len(VO)/SR+.4,'v','b',60,[L(card('એન. વિશ્વકર્મા','ભચાઉ પત્રકાર, કચ્છ  •  ભારત સેતુ',bs=80,bc=NAVY))])]
def layout(segs):
    out=[];t=0
    for s in segs:
        n=round((t+s[0])*30)-round(t*30);out.append((round(t*30)/30,n,s));t+=s[0]
    return out,round(t*30)/30
HLs,na=layout(HL);BDs,nb=layout(BODY)
def scene(start,N,seg,sink,hook):
    dur,kind,arg,ss,ov,tag=seg
    FR=frames(arg,ss,dur) if kind=='v' else None
    for i in range(N):
        t=i/30
        if kind=='v': fr=zoom(next(FR),1.02+.05*t/dur)
        elif kind=='ph': fr=zoom(PH[arg],1.0+.08*t/dur)
        elif kind=='map': fr=mapframe(t,arg)
        else: fr=arg(t)
        for delay,c,y in ov:
            if t<delay: continue
            if kind=='map': put(fr,c,1330,y,ease((t-delay)/.4))
            else: put(fr,c,70-(1-ease((t-delay)/.35))*900,(y if y is not None else H-110-c.height))
        if not hook and kind in ('v','ph'): put(fr,chipP,40,40)
        chrome(fr,start+t,wm=kind in ('v','ph'))
        sink.write(fr.tobytes())
CL_D=len(CV)/SR+.8
def endcard(sink,t0):
    for i in range(int(CL_D*30)):
        t=i/30;fr=Image.new('RGB',(W,H),(250,249,246));d=ImageDraw.Draw(fr)
        b=logo.resize((640,int(logo.height*640/logo.width)),Image.LANCZOS);put(fr,b,(W-640)/2,90,ease(t/.4));y=90+b.height+70
        d.text((960,y),'તમારા વિસ્તારના સ્થાનિક સમાચાર માટે',font=F(56),fill=DK,anchor='mm')
        d.rounded_rectangle((460,y+60,1460,y+190),65,fill=RED);d.text((960,y+125),'સબસ્ક્રાઇબ કરો: ભારત સેતુ ન્યૂઝ',font=F(58),fill=WH,anchor='mm')
        d.text((960,y+270),'જાહેરાત માટે સંપર્ક કરો: 9326358974',font=F(44),fill=NAVY,anchor='mm')
        put(fr,NY[int((t0+t)*24)%len(NY)],1422,8)
        sink.write(fr.tobytes())
def enc(o): return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',o],stdin=subprocess.PIPE)
if len(sys.argv)>1:
    picks=[(HLs,0),(HLs,3),(BDs,0),(BDs,1),(BDs,4),(BDs,5),(BDs,6),(BDs,9),(BDs,10),(BDs,11),(BDs,12),(BDs,14)]
    S_=Image.new('RGB',(1920,1440))
    for i,(L_,k) in enumerate(picks):
        st,N,seg=L_[k];dur,kind,arg,ss,ov,tag=seg;got=[]
        class K:
            def write(s,b):
                got.append(b)
                if len(got)>1: got.pop(0)
        scene(st,N,seg,K(),L_ is HLs);S_.paste(Image.frombytes('RGB',(W,H),got[-1]).resize((640,360)),((i%3)*640,(i//3)*360))
    S_.save('stills.jpg',quality=85);sys.exit()
e=enc('A.mp4')
for st,N,s in HLs: scene(st,N,s,e.stdin,True)
e.stdin.close();e.wait()
e=enc('C.mp4')
for st,N,s in BDs: scene(st,N,s,e.stdin,False)
endcard(e.stdin,nb);e.stdin.close();e.wait()
mu=load(R+'assets/music/lokdayro_instrumental_90s.mp3')
def bed(x,off=0,g=.025):
    n=len(x);m=np.tile(mu,((n+off)//len(mu)+2,1))[off:off+n];return x+m*(g/rms(mu))
def add(M,x,t,g=1):
    i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
A=np.zeros((int(round(na*30))*SR//30,2),np.float32);add(A,HV,0);add(A,ding(660,.7),0,1.2)
for st,N,s in HLs[1:]: add(A,whoosh(),st-.1);add(A,ding(),st+.2)
A=bed(A)
nc=nb+int(CL_D*30)/30
C=np.zeros((int(round(nc*30))*SR//30,2),np.float32)
bs=BDs[5][0]
add(C,VO[:int(CUT*SR)],0);add(C,BI,bs);add(C,VO[int(CUT*SR):],bs+BD);add(C,CV,nb+.2)
for st,N,s in BDs: add(C,whoosh(),max(0,st-.1))
for k,ds in ((4,(1.26,6.66,9.36,15.26)),(9,(1.4,5,7.9)),(10,(6,)),(11,(1.5,5)),(12,(.2,4.6,6.4))):
    for x in ds: add(C,ding(),BDs[k][0]+x)
C=bed(C,len(A))
for name,x in (('A',A),('C',C)):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','alimiter=limit=0.85:level=0',f'{name}.wav'],input=x.astype(np.float32).tobytes(),check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i','A.mp4','-i','A.wav','-i',R+'assets/brand/BharatSetu_RedIntro_16x9.mp4','-i','C.mp4','-i','C.wav','-filter_complex',
 '[0:v]setsar=1[v0];[2:v]scale=1920:1080,fps=30,setsar=1,format=yuv420p[v1];[2:a]aresample=48000,aformat=channel_layouts=stereo[a1];[3:v]setsar=1[v2];[v0][1:a][v1][a1][v2][4:a]concat=n=3:v=1:a=1[v][a]',
 '-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','1_YouTube_Long_Vagad_Dushkal_16x9.mp4'],check=True)
print('HL',na,'bite at',bs,'body',nb,[round(na+4+s[0]) for s in BDs])
