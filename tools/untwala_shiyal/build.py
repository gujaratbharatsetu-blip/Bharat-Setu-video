import subprocess,numpy as np,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
R='/tmp/bsv/';U='/mnt/user-data/uploads/';W,H=1080,1920;SR=48000
RED=(196,18,30);DK=(30,30,36);NAVY=(14,30,80);WH=(255,255,255)
def F(s,w=900): return ImageFont.truetype(R+f'tools/fonts/NotoGuj{w}.ttf',s,layout_engine=ImageFont.Layout.RAQM)
import os,glob,tempfile
class Seq:
    def __init__(s,p,vw,vh,ss,dur):
        d=tempfile.mkdtemp();subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',p,'-t',str(dur+.2),'-vf',f'fps=30,scale={vw}:{vh}','-q:v','2',d+'/%05d.jpg'],check=True);s.f=sorted(glob.glob(d+'/*.jpg'))
    def __len__(s): return len(s.f)
    def __getitem__(s,i): return Image.open(s.f[i]).convert('RGB')
frames=Seq
A=U+'2e068c0c-1000323791.mp4';B=U+'ecbd8149-1000323781.mp4';PH=ImageOps.exif_transpose(Image.open(U+'bf62c4e9-image.jpg')).convert('RGB')
logo=Image.open(R+'assets/brand/bharat_setu_logo.png').convert('RGBA');logo=logo.crop(logo.getbbox())
def lg(w):
    l=logo.resize((w,int(logo.height*w/logo.width)),Image.LANCZOS);im=Image.new('RGBA',(l.width+30,l.height+30));s=Image.new('RGBA',im.size);s.paste((0,0,0,160),(15,19),l.getchannel('A'));im=s.filter(ImageFilter.GaussianBlur(7));im.alpha_composite(l,(15,15));return im
LG=lg(270)
def box(lines,w=None,pad=30,fill=WH,bar=True):
    ws=max(F(s).getlength(t) for t,s,c in lines);w=w or int(ws)+2*pad+20;h=int(sum(s*1.4 for t,s,c in lines))+pad
    im=Image.new('RGBA',(w,h));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,h-1),24,fill=fill)
    if bar: d.rounded_rectangle((0,0,20,h-1),10,fill=RED)
    y=pad/2
    for t,s,c in lines:
        f=F(s)
        while f.getlength(t)>w-56: s-=2;f=F(s)
        d.text((w/2+8,y+s*.72),t,font=f,fill=c,anchor='mm');y+=s*1.4
    return im
def put(fr,im,x,y,a=1.0):
    if a<=0: return
    if a<1: im=im.copy();im.putalpha(im.getchannel('A').point(lambda v:int(v*a)))
    fr.paste(im,(int(x),int(y)),im)
ease=lambda t:1-(1-min(1,max(0,t)))**3
BIG=box([('ઊંટવાળા',150,RED),('તા. ઉના  •  જિ. ગીર સોમનાથ',54,DK)],w=1000)
SM=box([('ઊંટવાળા',66,RED),('ઉના  •  ગીર સોમનાથ',34,DK)],w=540)
def cap(a,b,s=80): 
    l=[(a,s,RED)]+([(b,50,DK)] if b else []);return box(l,w=960)
def leader(p,name,post):
    im=Image.new('RGBA',(490,600));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,489,599),24,fill=WH)
    ph=Image.open(p).convert('RGBA');bg=Image.new('RGBA',ph.size,(232,232,236,255));bg.alpha_composite(ph)
    im.paste(ImageOps.fit(bg.convert('RGB'),(460,450),centering=(.5,.15)),(15,15))
    for t,s,c,y in ((name,44,RED,505),(post,34,DK,562)):
        f=F(s)
        while f.getlength(t)>460: s-=2;f=F(s)
        d.text((245,y),t,font=f,fill=c,anchor='mm')
    return im
L1=leader(R+'assets/people/arjun_modhwadia_van_mantri.png','અર્જુન મોઢવાડિયા','વનમંત્રી')
L2=leader(R+'website/neta/m93.webp','કાળુભાઈ રાઠોડ','ધારાસભ્ય, ઉના')
REP=box([('અહેવાલ: રજાક નાયા',58,NAVY),('જિલ્લા પત્રકાર, ગીર સોમનાથ',42,RED)],w=860)
# segments: start, end, source, src-start, caption
T=[(0,1.9,'A',0.3,cap('શિયાળનો આતંક!',None,96)),
(1.9,4.4,'P',(.68,.57),cap('એક ઘરના 3 જણ','હોસ્પિટલ ભેગા!')),
(4.4,7.9,'B',0.0,cap('વાડીમાં હુમલો','ભાદરવા વાડી, ઊંટવાળા',72)),
(7.9,11.47,'P',(.35,.55),cap('દંપતી અને પિતા ઘાયલ','વિક્રમભાઈ, સંગીતાબેન, પાંચુભાઈ',68)),
(11.47,12.84,'A',3.0,cap('બચાવમાં કોણ?',None,90)),
(12.84,14.94,'A',4.4,cap('પોતાની લાકડી!',None,90)),
(14.94,18.5,'B',6.0,cap('શિયાળ પકડવા','જસાધાર વન વિભાગની ટીમ')),
(18.5,21.95,'B',10.0,cap('તંત્ર તાણે','ફાઈલ ભણી!',92)),
(21.95,26.2,'P',(.75,.6),cap('અગાઉ દીપડાનો હુમલો','50 વર્ષના ખેડૂત પર (સ્રોત: ગુજરાત ફર્સ્ટ)',70)),
(26.2,28.66,'A',6.0,cap('ખેતી કે લાઠીદાવ?',None,84)),
(28.66,33.1,'L',0,cap('જવાબ આપો!',None,90)),
(33.1,35.0,'L',0,cap('સીમમાં પેટ્રોલિંગ ક્યારે?',None,70)),
(35.0,38.9,'A',1.5,None)]
SRC={}
for i,(a,b,k,ss,c) in enumerate(T):
    if k=='A': SRC[i]=frames(A,1080,1920,min(ss,8.9-(b-a)-.1),b-a)
    if k=='B': SRC[i]=frames(B,1920,1080,ss,b-a)
bgP=ImageOps.fit(PH,(135,240)).filter(ImageFilter.GaussianBlur(4)).resize((W,H),Image.BICUBIC).point(lambda v:int(v*.45))
def wide(img,cx,cy,z):
    bg=ImageOps.fit(img,(135,240)).filter(ImageFilter.GaussianBlur(4)).resize((W,H),Image.BICUBIC).point(lambda v:int(v*.45))
    bh=1150;ch=img.height/z;cw=ch*W/bh;x=min(max(cx*img.width-cw/2,0),img.width-cw);y=min(max(cy*img.height-ch/2,0),img.height-ch)
    bg.paste(img.resize((W,bh),Image.LANCZOS,box=(x,y,x+cw,y+ch)),(0,430));return bg
def bottom(fr):
    d=ImageDraw.Draw(fr);d.rectangle((0,H-120,560,H),fill=WH);d.rectangle((560,H-120,W,H),fill=RED)
    d.text((280,H-60),'ભારત સેતુ ન્યૂઝ',font=F(52),fill=RED,anchor='mm');d.text((820,H-60),'ઉના, ગીર સોમનાથ',font=F(44),fill=WH,anchor='mm')
def story(t):
    i=next(i for i,s in enumerate(T) if t<s[1]) if t<T[-1][1] else len(T)-1
    a,b,k,ss,c=T[i];p=min(1,(t-a)/(b-a))
    if k=='A':
        f=SRC[i][min(int((t-a)*30),len(SRC[i])-1)];z=1+.07*p;cw,ch=W/z,H/z
        fr=f.resize((W,H),Image.BICUBIC,box=((W-cw)/2,(H-ch)/2,(W+cw)/2,(H+ch)/2))
    elif k=='B': fr=wide(SRC[i][min(int((t-a)*30),len(SRC[i])-1)],.45,.5,1+.08*p)
    elif k=='P': fr=wide(PH,ss[0],ss[1],1.05+.15*p)
    else:
        fr=bgP.copy();u=t-28.66
        put(fr,L1,35,440+(1-ease(u/.4))*200,ease(u/.4));put(fr,L2,555,440+(1-ease((u-1.2)/.4))*200,ease((u-1.2)/.4))
    put(fr,LG,765,190)
    if t<1.9: put(fr,BIG,40,440)
    else: put(fr,SM,30,215)
    if c is not None: put(fr,c,(W-c.width)/2-(0 if i==0 else (1-ease((t-a)/.25))*900),1300-c.height)
    else: put(fr,REP,110,1300-REP.height,ease((t-a)/.3))
    wx,wy=[(60,1350),(640,1420),(340,1520)][int(t/5)%3]
    ImageDraw.Draw(fr,'RGBA').text((wx,wy),'ભારત સેતુ ન્યૂઝ',font=F(36,700),fill=(255,255,255,110))
    bottom(fr);return fr
def endcard(yt,u):
    fr=Image.new('RGB',(W,H),(251,250,247));l=lg(720);put(fr,l,(W-l.width)/2,200);d=ImageDraw.Draw(fr)
    d.text((540,900),'તમારા વિસ્તારના',font=F(66),fill=DK,anchor='mm');d.text((540,995),'સ્થાનિક સમાચાર માટે',font=F(66),fill=DK,anchor='mm')
    b=box([(('સબસ્ક્રાઇબ કરો' if yt else 'ફોલો કરો')+': ભારત સેતુ ન્યૂઝ',60,WH)],w=940,fill=RED,bar=False);put(fr,b,70,1100,ease(u/.3))
    d.text((540,1340),'જાહેરાત માટે સંપર્ક કરો',font=F(50,700),fill=DK,anchor='mm');d.text((540,1440),'9326358974',font=F(90),fill=NAVY,anchor='mm');return fr
def load(p,af=None,ss=0,t=None):
    c=['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',p,'-vn']+(['-af',af] if af else [])+['-f','f32le','-ac','2','-ar',str(SR),'-']
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
CHAIN='highpass=f=80,equalizer=f=250:t=q:w=1:g=-2.5,equalizer=f=3200:t=q:w=1:g=3,equalizer=f=9000:t=q:w=1:g=1.5,deesser=i=0.3,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2,aecho=0.8:0.5:18:0.06,loudnorm=I=-16:TP=-1.5'
VO=load('voice.mp3',CHAIN);QE=T[-1][1];rms=lambda x:np.sqrt((x**2).mean())
def ding(f=1320,d=.45):
    t=np.arange(int(d*SR))/SR;x=(np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t))*np.exp(-t*9)*.09;return np.stack([x,x],1).astype(np.float32)
def whoosh(d=.35):
    n=int(d*SR);x=np.convolve(np.random.RandomState(1).randn(n),np.ones(24)/24,'same')*np.sin(np.linspace(0,np.pi,n))**2*.3;return np.stack([x,x],1).astype(np.float32)
def render(yt):
    cl=load(R+'assets/brand/'+('closing_voice_youtube.wav' if yt else 'closing_voice.wav'));cl*=rms(VO)/rms(cl);TOT=QE+len(cl)/SR+.3
    M=np.zeros((int(TOT*SR),2),np.float32)
    def add(x,t,g=1):
        i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
    add(VO,0);add(cl,QE+.1)
    mu=load(R+'assets/music/lokdayro_instrumental_90s.mp3',ss=8,t=TOT+.5);mu*=.03/rms(mu);add(mu,0)
    add(ding(660,.7),0,1.3)
    for a,*_ in T[1:]+[(QE,)]: add(whoosh(),a-.15);add(ding(),a+.1,.7)
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','alimiter=limit=0.85:level=0','mix.wav'],input=M.tobytes(),check=True)
    out=('1_YouTube_Short' if yt else '2_Instagram')+'_Untwala_Shiyal_9x16.mp4'
    e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i','mix.wav','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],stdin=subprocess.PIPE)
    for i in range(int(TOT*30)):
        t=i/30;e.stdin.write((story(t) if t<QE else endcard(yt,t-QE)).tobytes())
    e.stdin.close();e.wait();print(out,TOT)
def cover():
    im=Image.new('RGB',(W,H),(251,250,247));ph=ImageOps.fit(PH,(1080,1000),centering=(.75,.5))
    m=Image.new('L',(1080,1000),255);d=ImageDraw.Draw(m)
    for y in range(150): d.line((0,y,1080,y),fill=int(255*y/150))
    im.paste(ph,(0,800),m);d=ImageDraw.Draw(im);put(im,lg(250),765,190)
    for t,s,c,y in (('ઊંટવાળા',170,RED,500),('તા. ઉના  •  જિ. ગીર સોમનાથ',50,DK,635),('શિયાળનો આતંક!',112,RED,760),('એક ઘરના 3 જણ પર હુમલો',68,DK,875)):
        d.text((540,y),t,font=F(s),fill=c,anchor='mm')
    d.rectangle((0,1600,W,1690),fill=NAVY);d.text((540,1645),'અહેવાલ: રજાક નાયા, જિલ્લા પત્રકાર, ગીર સોમનાથ',font=F(34),fill=WH,anchor='mm')
    im.save('1_Cover_Untwala_9x16.jpg',quality=93)
if sys.argv[1]=='stills':
    cover();s=Image.new('RGB',(2160,1920),'black')
    for n,t in enumerate([0.8,3.0,6,9.5,13.5,24,31,37]):
        s.paste(story(t).resize((540,960)),((n%4)*540,(n//4)*960))
    s.save('stills.jpg',quality=85)
else: render(True);render(False);cover()
