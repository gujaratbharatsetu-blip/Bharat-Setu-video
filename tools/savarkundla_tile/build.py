import re,sys,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
R='/tmp/repo/';SR=48000;V='/mnt/user-data/uploads/b8c02288-1000322635.mp4'
RED=(196,18,30);DK=(30,30,36);NAVY=(14,30,80);WH=(255,255,255);YE=(255,214,0)
def F(s,w=900): return ImageFont.truetype(R+f'tools/fonts/NotoGuj{w}.ttf',s,layout_engine=ImageFont.Layout.RAQM)
logo=Image.open(R+'assets/brand/bharat_setu_logo.png').convert('RGBA');logo=logo.crop(logo.getbbox())
def lg(w):
    l=logo.resize((w,int(logo.height*w/logo.width)),Image.LANCZOS);im=Image.new('RGBA',(l.width+30,l.height+30));s=Image.new('RGBA',im.size);s.paste((0,0,0,160),(15,19),l.getchannel('A'));im=s.filter(ImageFilter.GaussianBlur(7));im.alpha_composite(l,(15,15));return im
def put(fr,im,x,y,a=1.0):
    if a<=0: return
    if a<1: im=im.copy();im.putalpha(im.getchannel('A').point(lambda v:int(v*a)))
    fr.paste(im,(int(x),int(y)),im)
ease=lambda t:1-(1-min(1,max(0,t)))**3
def card(lines,w=None,fill=WH,center=False,maxw=1750):
    ws=max(F(s).getlength(t) for t,s,c in lines);w=w or min(int(ws)+100,maxw);h=int(sum(s*1.42 for t,s,c in lines))+30
    im=Image.new('RGBA',(w,h));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,h-1),24,fill=fill+(248,))
    d.rounded_rectangle((0,0,20,h),10,fill=RED if fill==WH else YE);y=15
    for t,s,c in lines:
        z=s
        while F(z).getlength(t)>w-80: z-=2
        d.text((w/2+8 if center else 52,y+s*.72),t,font=F(z),fill=c,anchor='mm' if center else 'lm');y+=s*1.42
    return im
def vid(ss,dur,rot=False):
    vf='fps=30'+(',transpose=2' if rot else '')
    w,h=(1248,704) if rot else (704,1248)
    p=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(dur),'-i',V,'-vf',vf,'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    n=w*h*3
    return [Image.frombytes('RGB',(w,h),p[i:i+n]) for i in range(0,len(p)-n+1,n)]
def zoom(im,z):
    W,H=im.size;w,h=W/z,H/z;return im.resize((W,H),Image.BICUBIC,box=((W-w)/2,(H-h)/2,(W+w)/2,(H+h)/2))
def blurbg(src,W,H,k=.45):
    return ImageOps.fit(src,(W//8,H//8)).filter(ImageFilter.GaussianBlur(3)).resize((W,H),Image.BICUBIC).point(lambda v:int(v*k))
def load(p,ss=0,t=None):
    c=['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',p,'-vn','-f','f32le','-ac','2','-ar',str(SR),'-']
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
rms=lambda x:np.sqrt((x**2).mean())
def ding(f=1320,d=.45):
    t=np.arange(int(d*SR))/SR;x=(np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t))*np.exp(-t*9)*.09;return np.stack([x,x],1).astype(np.float32)
def whoosh(d=.35):
    n=int(d*SR);x=np.convolve(np.random.RandomState(1).randn(n),np.ones(24)/24,'same')*np.sin(np.linspace(0,np.pi,n))**2*.3;return np.stack([x,x],1).astype(np.float32)
MU=load(R+'assets/music/lokdayro_instrumental_90s.mp3',ss=8)
def add(M,x,t,g=1):
    i=int(max(0,t)*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def bed(x,off=0):
    m=np.tile(MU,(len(x)//len(MU)+3,1))[off:off+len(x)];return x+m*(.025/rms(MU))
def wav(name,x): subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','alimiter=limit=0.85:level=0',name],input=x.astype(np.float32).tobytes(),check=True)
def enc(out,W,H,audio=None):
    return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-']+(['-i',audio,'-c:a','aac','-b:a','192k','-shortest'] if audio else [])+['-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-movflags','+faststart',out],stdin=subprocess.PIPE)
# ---------- 16:9
W,H=1920,1080;LG=lg(250)
src=open(R+'website/map.js').read()
def polys(d): return [list(zip(n[0::2],n[1::2])) for n in ([float(v) for v in re.findall(r'-?\d+\.?\d*',s)] for s in d.split('M')) if len(n)>5]
P=[(n,polys(d)) for n,d in re.findall(r'\["([^"]+)",\s*\d+,\s*\d+,\s*"([^"]+)"',src)]
xs=[x for _,pp in P for p in pp for x,y in p];ys=[y for _,pp in P for p in pp for x,y in p]
sc=min(1100/(max(xs)-min(xs)),850/(max(ys)-min(ys)))
T=lambda p:[((x-min(xs))*sc+80,(y-min(ys))*sc+110) for x,y in p]
def cen(n):
    q=T(max([p for m,pp in P if m==n for p in pp],key=len));return sum(x for x,y in q)/len(q),sum(y for x,y in q)/len(q)
def mapf(t,surat):
    fr=Image.new('RGB',(W,H),(12,22,52));d=ImageDraw.Draw(fr)
    for n,pp in P:
        for p in pp:
            hot=n=='અમરેલી' or (surat and n=='સુરત' and t>1.4)
            d.polygon(T(p),fill=(220,30,40) if hot else (48,66,112),outline=WH if hot else (150,170,215))
    a=cen('અમરેલી');b=cen('સુરત')
    r=30+(t*60)%60;c=b if surat and t>1.4 else a;d.ellipse((c[0]-r,c[1]-r,c[0]+r,c[1]+r),outline=YE,width=5)
    if surat:
        k=ease((t-.4)/1.2);m=(a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k)
        d.line((a,m),fill=YE,width=12);d.ellipse((m[0]-16,m[1]-16,m[0]+16,m[1]+16),fill=YE)
    return fr
def photo_bg(path,dim=.75):
    return ImageOps.fit(Image.open(R+path).convert('RGB'),(W,H),Image.LANCZOS).point(lambda v:int(v*dim))
court=photo_bg('assets/places/gujarat/court_building_lawn_from_owner.jpg',.65)
pst=photo_bg('assets/places/amreli/savarkundla_town_police_station.jpg',.8)
sp=Image.open(R+'assets/people/sp_amreli_sanjay_kharat.jpg').convert('RGB')
hs=Image.open(R+'assets/people/harsh_sanghavi_dycm_cutout.png').convert('RGBA');hs=hs.crop(hs.getbbox());hs=hs.resize((int(hs.width*900/hs.height),900),Image.LANCZOS)
if hs.width>800: hs=hs.resize((800,int(hs.height*800/hs.width)),Image.LANCZOS)
def portrait(img,y0,y1,x=None):
    c=img.crop((0,y0,704,y1));c=c.resize((int(704*1080/(y1-y0)),1080),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60,2))
    bg=blurbg(img,W,H);bg.paste(c,(x if x is not None else W-c.width-80,0));return bg
def steps_full(img):
    return portrait(img,300,1060)
# seg: start,end,kind,arg
SEG=[(0,4.0,'walk',3.0),(4.0,5.31,'walk',9.0),
(5.31,8.6,'map',False),(8.6,12.8,'walk',6.0),(12.8,18.1,'door',16.0),(18.1,25.0,'office',21.2),(25.0,31.4,'pst',0),(31.4,35.85,'court',0),
(35.85,38.2,'door',17.5),(38.2,43.0,'map',True),(43.0,47.2,'steps',35.1),(47.2,52.5,'office',24.0),(52.5,53.75,'sp',0),(53.75,61.65,'hs1',0),(61.65,69.0,'hs2',0),(69.0,73.46,'steps',35.2)]
def bg(k,arg,dur):
    if k=='walk':
        f=vid(arg,dur+.2);return lambda i,t:portrait(zoom(f[min(i,len(f)-1)],1+.04*t/dur),170,960)
    if k=='door':
        f=vid(arg,min(dur+.2,19.7-arg));return lambda i,t:portrait(f[min(i,len(f)-1)],60,1060)
    if k=='steps':
        f=vid(arg,min(dur+.2,39.6-arg));return lambda i,t:portrait(zoom(f[min(i,len(f)-1)],1+.05*t/dur),260,1060)
    if k=='office':
        f=vid(arg,min(dur+.2,30.6-arg),True);return lambda i,t:zoom(ImageOps.fit(f[min(i,len(f)-1)],(W,H),Image.BICUBIC),1+.04*t/dur)
    if k=='map': return lambda i,t:mapf(t,arg)
    if k=='pst': return lambda i,t:zoom(pst,1+.06*t/dur)
    if k=='court': return lambda i,t:zoom(court,1+.06*t/dur)
    if k=='sp':
        b=blurbg(sp,W,H);s=sp.resize((int(sp.width*900/sp.height),900),Image.LANCZOS);b.paste(s,(W-s.width-160,90));return lambda i,t:b.copy()
    def h(i,t):
        fr=Image.new('RGB',(W,H),(246,244,240));ImageDraw.Draw(fr).rectangle((1150,0,W,H),fill=NAVY)
        put(fr,hs,1535-hs.width//2+int((1-ease(t/.4))*150) if k=='hs1' else 1535-hs.width//2,H-70-hs.height);return fr
    return h
def over(fr,n,t,a):
    e=lambda d=0:ease((t-d)/.35)
    def low(c,d=0,y=None): put(fr,c,60-(1-e(d))*900,(y if y is not None else H-105-c.height))
    if n==0: low(card([('ધંધો ટાઇલ્સનો,',92,DK),('આરોપ માથું ફોડવાનો!',92,RED),('સાવરકુંડલા  •  જિ. અમરેલી',44,NAVY)]))
    elif n==1: low(card([('જુઓ પૂરો અહેવાલ',100,WH)],fill=RED))
    elif n==2: put(fr,card([('અમરેલી જિલ્લો',66,RED),('સાવરકુંડલા',82,NAVY)]),1240,300,e()); low(card([('લાદી-ટાઇલ્સના ધંધાનો હિસાબ બગડ્યો',66,RED)]),.6)
    elif n==3:
        low(card([('હિસાબ કોડીનો...',84,DK),('ને ઘા માથાનો!',96,RED)]) if t>2.2 else card([('હિસાબ કોડીનો...',84,DK)]))
    elif n==4: put(fr,card([('પોલીસ ફરિયાદ મુજબ',42,WH)],fill=RED),60,40); low(card([('ફરિયાદીના ઘરે પહોંચ્યાનો આરોપ',66,RED),('ઝઘડો અને હુમલો',52,DK)],maxw=1150))
    elif n==5: low(card([('પિતાને બચાવવા પુત્ર વચ્ચે પડ્યો',68,DK),('માથામાં એલ્યુમિનિયમની પટ્ટી માર્યાનો આરોપ',62,RED)]))
    elif n==6:
        put(fr,card([('સાવરકુંડલા ટાઉન પોલીસમાં ગુનો',66,WH)],fill=RED),60,140,e())
        for j,(s,d) in enumerate([('હત્યાની કોશિશ',.6),('ઈજા',2.0),('ધમકી',2.7),('હથિયારબંધી જાહેરનામાનો ભંગ',3.5)]): low(card([(s,68,RED)]),d,310+j*145)
    elif n==7: put(fr,card([('BNS કલમ 109: હત્યાની કોશિશ',78,DK),('ઈજા થઈ હોય તો',60,DK),('આજીવન કેદ સુધી!',120,RED)],center=True),(W-card([('BNS કલમ 109: હત્યાની કોશિશ',78,DK)],center=True).width)/2,300,e())
    elif n==8: low(card([('અસલી વાત હજી બાકી છે!',96,WH)],fill=RED))
    elif n==9: put(fr,card([('ગણતરીના કલાકોમાં',66,DK),('પોલીસ સુરત પહોંચી!',76,RED),('પોલીસના કહેવા મુજબ',40,NAVY)]),1180,330,e())
    elif n==10:
        put(fr,card([('સુરતથી ઝડપાયા',60,WH)],fill=RED),60,200,e())
        low(card([('નિલેષ ગોગનભાઈ સોલંકી',54,RED),('સાવરકુંડલા',40,DK)],w=780),.4,390); low(card([('હિતેષ મનસુખભાઈ જેઠવા',54,RED),('કામરેજ',40,DK)],w=780),1.6,560)
    elif n==11: low(card([('હિતેષ સામે અગાઉ પણ ગંભીર ગુના',72,RED),('કામરેજ પોલીસ સ્ટેશન  •  પોલીસના કહેવા મુજબ',44,DK)]))
    elif n==12: low(card([('પકડ્યા એ સારું!',84,RED),('SP અમરેલી: સંજય ખરાત',46,NAVY)]))
    elif n==13:
        put(fr,card([('નાયબ મુખ્યમંત્રી હર્ષ સંઘવી',56,NAVY),('ગૃહ ખાતું',42,DK)],maxw=1040),60,160,e())
        put(fr,card([('6 લાખથી વધુ ગુના',96,RED),('ગુજરાત, 2024  •  સ્રોત: NCRB',44,DK)],maxw=1040),60,480,e(3.2))
    elif n==14:
        put(fr,card([('અગાઉ ગંભીર ગુના હોય',60,DK),('તેના પર નજર કોણ રાખે છે?',68,RED)],maxw=1040),60,220,e())
        put(fr,card([('જાહેરનામું કાગળ પર,',66,WH),('ને પટ્ટી માથા પર?',74,WH)],fill=RED,maxw=1040),60,560,e(4.4))
    elif n==15: low(card([('અહેવાલ: અસ્લમ ગાહા',72,NAVY),('અમરેલી સહયોગી પત્રકાર  •  ભારત સેતુ',44,RED)]),.2)
    d=ImageDraw.Draw(fr,'RGBA')
    d.rectangle((0,H-70,1250,H),fill=WH);d.rectangle((1250,H-70,W,H),fill=RED)
    d.text((625,H-35),'ભારત સેતુ ન્યૂઝ',font=F(38),fill=RED,anchor='mm');d.text((1585,H-35),'સાવરકુંડલા, અમરેલી',font=F(36),fill=WH,anchor='mm')
    if n in (3,5,9,11): d.text([(90,300),(760,40)][(n//2)%2],'ભારત સેતુ ન્યૂઝ',font=F(34,700),fill=(255,255,255,120))
    put(fr,LG,W-LG.width-30,20)
def scene(n,sink):
    a,b,k,arg=SEG[n];N=round(b*30)-round(a*30);g=bg(k,arg,b-a)
    for i in range(N):
        fr=g(i,i/30);over(fr,n,i/30,a+i/30);sink.write(fr.tobytes())
CLV=load(R+'assets/brand/closing_voice_youtube.wav');CL_D=len(CLV)/SR+.5
def endcard(sink):
    big=logo.resize((760,int(logo.height*760/logo.width)),Image.LANCZOS)
    for i in range(int(CL_D*30)):
        t=i/30;fr=Image.new('RGB',(W,H),(250,249,246));d=ImageDraw.Draw(fr);put(fr,big,(W-760)/2,90,ease(t/.4));y=90+big.height+70
        d.text((960,y),'તમારા વિસ્તારના સ્થાનિક સમાચાર માટે',font=F(56),fill=DK,anchor='mm')
        bw=int(1000*(1+.03*np.sin(t*5)));d.rounded_rectangle((960-bw/2,y+60,960+bw/2,y+190),65,fill=RED)
        d.text((960,y+125),'સબસ્ક્રાઇબ કરો: ભારત સેતુ ન્યૂઝ',font=F(58),fill=WH,anchor='mm')
        d.text((960,y+270),'જાહેરાત માટે સંપર્ક કરો: 9326358974',font=F(44),fill=NAVY,anchor='mm')
        sink.write(fr.tobytes())
# ---------- thumbnail (white style)
def thumb():
    im=Image.new('RGB',(1280,720),(251,250,247))
    f=vid(36.0,.1)[0];ph=ImageOps.fit(f.crop((0,300,704,1060)),(720,720),Image.LANCZOS);m=Image.new('L',(720,720),255);dm=ImageDraw.Draw(m)
    for x in range(130): dm.line((x,0,x,720),fill=int(255*x/130))
    im.paste(ph,(560,0),m);d=ImageDraw.Draw(im)
    d.text((36,90),'સાવરકુંડલા',font=F(104),fill=RED,anchor='lm');d.text((42,180),'તા. સાવરકુંડલા  •  જિ. અમરેલી',font=F(36),fill=DK,anchor='lm')
    d.text((42,310),'ધંધો ટાઇલ્સનો,',font=F(74),fill=DK,anchor='lm');d.text((36,450),'ઘા',font=F(150),fill=RED,anchor='lm');d.text((36,590),'માથાનો!',font=F(128),fill=RED,anchor='lm')
    d.rectangle((0,660,640,720),fill=NAVY);d.text((24,690),'અહેવાલ: અસ્લમ ગાહા, અમરેલી સહયોગી પત્રકાર',font=F(27),fill=WH,anchor='lm')
    put(im,lg(240),1010,10);return im
TH=thumb();TH.save('1_YouTube_Long_Thumbnail_Savarkundla.jpg',quality=94)
VL=load('long_clean.wav')
if sys.argv[1]=='stills':
    ims=[TH.resize((640,360))]
    for n,(a,b,k,arg) in enumerate(SEG):
        g=bg(k,arg,b-a);i=int((b-a)*30*.85);fr=g(i,i/30);over(fr,n,i/30,a);ims.append(fr.resize((640,360)))
    s=Image.new('RGB',(1920,360*6))
    for i,m in enumerate(ims): s.paste(m,((i%3)*640,(i//3)*360))
    s.save('stills.jpg',quality=80);sys.exit()
HE=5.31
if sys.argv[1]=='long':
    for name,ns in (('A',range(2)),('C',range(2,len(SEG)))):
        e=enc(name+'.mp4',W,H)
        for n in ns: scene(n,e.stdin)
        if name=='C': endcard(e.stdin)
        e.stdin.close();e.wait()
    na=round(HE*30)/30
    A=np.zeros((int(na*SR),2),np.float32);add(A,VL[:int(HE*SR)],0);add(A,ding(660,.7),0,1.2);add(A,whoosh(),3.9);add(A,ding(),4.15);wav('A.wav',bed(A))
    body=(round(SEG[-1][1]*30)-round(HE*30))/30;nc=body+int(CL_D*30)/30
    C=np.zeros((int(nc*SR),2),np.float32);add(C,VL[int(HE*SR):],0);add(C,CLV*(rms(VL)/rms(CLV)),body+.15)
    for a,b,*_ in SEG[2:]: add(C,whoosh(),a-HE-.1)
    for tt in (9.0,25.6,27.0,28.9,33.0,43.4,44.8,57.0,66.1): add(C,ding(),tt-HE)
    wav('C.wav',bed(C,len(A)))
    subprocess.run(['ffmpeg','-v','error','-y','-i','A.mp4','-i','A.wav','-i',R+'assets/brand/BharatSetu_RedIntro_16x9.mp4','-i','C.mp4','-i','C.wav','-filter_complex',
     '[0:v]setsar=1[v0];[2:v]scale=1920:1080,fps=30,setsar=1,format=yuv420p[v1];[2:a]aresample=48000,aformat=channel_layouts=stereo[a1];[3:v]setsar=1[v2];[v0][1:a][v1][a1][v2][4:a]concat=n=3:v=1:a=1[v][a]',
     '-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','1_YouTube_Long_Savarkundla_16x9.mp4'],check=True)
