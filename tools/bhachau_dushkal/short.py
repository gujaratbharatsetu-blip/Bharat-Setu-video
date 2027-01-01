import sys,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
src=open('long.py').read()
exec(src[:src.index("V={")].replace("W,H=1920,1080","W,H=1080,1920"))
W,H=1080,1920
exec(src[src.index("V={"):src.index("def frames(")])
NY=[f.resize((510,308),Image.LANCZOS) for f in NY]
BH=920
def frames(k,ss,dur):
    p=subprocess.Popen(['ffmpeg','-v','error','-stream_loop','-1','-ss',str(ss),'-i',V[k],'-t',str(dur+.3),'-vf',f'fps=30,scale={W}:{BH}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{BH},unsharp=5:5:0.5','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    size=W*BH*3;last=None
    while True:
        b=p.stdout.read(size)
        if len(b)==size: last=Image.frombytes('RGB',(W,BH),b)
        yield last
def zoom(im,z):
    w,h=im.width/z,im.height/z;return im.resize(im.size,Image.BILINEAR,box=((im.width-w)/2,(im.height-h)/2,(im.width+w)/2,(im.height+h)/2))
PH={k:ImageOps.fit(Image.open(U+v).convert('RGB'),(W,BH),centering=(.5,.4)) for k,v in {'P1':'f2ee9afd-image.jpg','P3':'8c579471-image.jpg'}.items()}
def block(fg):
    bg=ImageOps.fit(fg,(135,240)).filter(ImageFilter.GaussianBlur(4)).resize((W,H),Image.BICUBIC).point(lambda v:int(v*.4))
    bg.paste(fg,(0,600));return bg
def box(lines,w=1000,fill=WH,bar=True):
    h=int(sum(s*1.4 for t,s,c in lines))+30
    im=Image.new('RGBA',(w,h));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,h-1),26,fill=fill)
    if bar: d.rounded_rectangle((0,0,20,h-1),10,fill=RED)
    y=15
    for t,s,c in lines:
        f=F(s)
        while f.getlength(t)>w-60: s-=2;f=F(s)
        d.text((w/2+8,y+s*.72),t,font=f,fill=c,anchor='mm');y+=s*1.4
    return im
PLACE=box([('વાગડ',104,RED),('તા. ભચાઉ • જિ. કચ્છ',38,DK)],w=500)
def bottom(fr):
    d=ImageDraw.Draw(fr);d.rectangle((0,H-120,560,H),fill=WH);d.rectangle((560,H-120,W,H),fill=RED)
    d.text((280,H-60),'ભારત સેતુ ન્યૂઝ',font=F(52),fill=RED,anchor='mm');d.text((820,H-60),'ભચાઉ, કચ્છ',font=F(48),fill=WH,anchor='mm')
def top(fr,t):
    put(fr,PLACE,30,215);put(fr,NY[int(t*24)%len(NY)],560,195)
def load(p,ss=0,t=None):
    c=['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',p,'-vn','-f','f32le','-ac','2','-ar',str(SR),'-']
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
exec(src[src.index("chain='"):src.index("def load(p")]) if "chain='" in src[:src.index("def load(p")] else None
base=open('long_base.py').read()
rms=lambda x:np.sqrt((x**2).mean())
def ding(f=1320,d=.45):
    t=np.arange(int(d*SR))/SR;x=(np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*2*f*t))*np.exp(-t*9)*.11;return np.stack([x,x],1).astype(np.float32)
def whoosh(d=.35):
    n=int(d*SR);x=np.convolve(np.random.RandomState(1).randn(n),np.ones(24)/24,'same')*np.sin(np.linspace(0,np.pi,n))**2*.35;return np.stack([x,x],1).astype(np.float32)
HV=load('hl_clean.wav');Q=load('q_clean.wav');HE=len(HV)/SR+.12;QE=HE+len(Q)/SR+.15
SEG=[(0,2.8,'v','h',2,box([('કચ્છ દુષ્કાળગ્રસ્ત!',98,RED),('જાહેરાતને 2 મહિના',54,DK)])),
 (2.8,5.5,'ph','P1',0,box([('ઘાસ પહોંચ્યું,',90,WH),('કે ખાલી કાગળ?',90,WH)],fill=RED,bar=False)),
 (5.5,8.2,'v','b',8,box([('“એક ટકો કામ નથી”',92,RED),('કોંગ્રેસનો આક્ષેપ',50,DK)])),
 (8.2,13.2,'ph','P3',0,box([('સરકારનો ઘાસનો આંકડો',78,RED),('ગાય પણ માથું પકડશે!',78,NAVY)])),
 (13.2,HE,'v','b',30,box([('જુઓ પૂરો અહેવાલ',92,WH)],fill=RED,bar=False)),
 (HE,QE,'v','b',45,box([('સરકાર, ગાય',96,RED),('જાહેરાત ખાય કે ઘાસ?',88,NAVY)]))]
TH=Image.open('1_YouTube_Long_Vagad_Thumbnail.jpg').convert('RGB').resize((840,472),Image.LANCZOS).convert('RGBA')
mu=load(R+'assets/music/lokdayro_instrumental_90s.mp3')
for VAR in sys.argv[1:]:
    YT=VAR=='YouTube';cta=load(R+f'assets/brand/cta_{VAR.lower()}.wav');cta*=rms(HV)/rms(cta);TOT=QE+len(cta)/SR+.2
    M=np.zeros((int(TOT*SR),2),np.float32)
    def add(x,t,g=1):
        i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
    add(HV,0);add(Q,HE);add(cta,QE)
    m=mu[8*SR:8*SR+len(M)];M[:len(m)]+=m*(.028/rms(m))
    for s in SEG[1:]: add(whoosh(),s[0]-.1);add(ding(),s[0]+.2)
    add(whoosh(),QE-.1);add(ding(660,.7),0,1.3)
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','alimiter=limit=0.85:level=0','mix.wav'],input=M.astype(np.float32).tobytes(),check=True)
    out=('2_YouTube_Short' if YT else '3_Instagram')+'_Vagad_Dushkal_9x16.mp4'
    e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i','mix.wav','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-shortest','-movflags','+faststart',out],stdin=subprocess.PIPE)
    cur=None;FR=None
    for i in range(int(TOT*30)):
        t=i/30
        if t<QE:
            k=next(j for j,s in enumerate(SEG) if t<s[1]);a,b,kind,arg,ss,c=SEG[k]
            if k!=cur: cur=k;FR=frames(arg,ss,b-a) if kind=='v' else None
            fg=next(FR) if kind=='v' else PH[arg]
            fr=block(zoom(fg,1.02+.07*(t-a)/(b-a)));top(fr,t)
            put(fr,c,40-(1-ease((t-a)/.3))*(900 if k else 0),1730-c.height)
            if k: ImageDraw.Draw(fr,'RGBA').text([(60,640),(700,660),(380,700)][k%3],'ભારત સેતુ ન્યૂઝ',font=F(36,700),fill=(255,255,255,110))
        else:
            u=t-QE;fr=block(PH['P1']).point(lambda v:int(v*.35));top(fr,t)
            put(fr,TH,120,620+(1-ease(u/.35))*120,ease(u/.35))
            d=ImageDraw.Draw(fr);r=62+int(7*np.sin(u*7));cx,cy=540,856
            d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=RED,outline=WH,width=6);d.polygon([(cx-18,cy-30),(cx-18,cy+30),(cx+32,cy)],fill=WH)
            put(fr,box([('નીચેની લિંક પર ક્લિક કરો' if YT else 'લિંક બાયોમાં છે',64,WH)],w=920,fill=RED,bar=False),80,1180,ease((u-.2)/.3))
            if YT and u>.5:
                o=13*np.sin(u*9)
                pts=[(x,y+o*.6) for x,y in [(960,1300),(1040,1370),(1030,1500),(910,1580),(720,1615)]];tip=[(600,1630+o*.6),(735,1565+o*.6),(742,1675+o*.6)]
                d.line(pts,fill=WH,width=52,joint='curve');d.polygon(tip,fill=RED,outline=WH,width=9);d.line(pts,fill=RED,width=34,joint='curve')
            if not YT: put(fr,box([('પૂરો અહેવાલ YouTube પર',54,DK)],w=920),80,1340,ease((u-.6)/.3))
        bottom(fr);dd=ImageDraw.Draw(fr);dd.rectangle((0,H-178,W,H-120),fill=NAVY);dd.text((540,H-149),'અહેવાલ: એન. વિશ્વકર્મા, ભચાઉ પત્રકાર, કચ્છ',font=F(36),fill=WH,anchor='mm');e.stdin.write(fr.tobytes())
    e.stdin.close();e.wait();print(out,TOT)
# cover
cv=Image.new('RGB',(W,H),(251,250,247))
ph=ImageOps.fit(Image.open(U+'f2ee9afd-image.jpg').convert('RGB'),(1080,900),centering=(.5,.35));cv.paste(ph,(0,930))
cm=Image.open(R+'assets/people/bhupendra_patel_cm_cutout.png').convert('RGBA');cm=cm.crop(cm.getbbox());cm=cm.resize((int(cm.width*800/cm.height),800),Image.LANCZOS)
put(cv,cm,W-cm.width+20,1030)
put(cv,NY[0],560,195)
d=ImageDraw.Draw(cv)
d.text((50,380),'વાગડ',font=F(160),fill=RED,anchor='lm');d.text((55,500),'તા. ભચાઉ • જિ. કચ્છ',font=F(44),fill=DK,anchor='lm')
d.text((55,640),'દુષ્કાળ જાહેર,',font=F(104),fill=DK,anchor='lm');d.text((55,800),'પણ ઘાસ ક્યાં?',font=F(128),fill=RED,anchor='lm')
d.rectangle((0,1830,W,H),fill=NAVY);d.text((540,1875),'અહેવાલ: એન. વિશ્વકર્મા, ભચાઉ પત્રકાર',font=F(40),fill=WH,anchor='mm')
cv.save('2_YouTube_Short_Vagad_Cover.jpg',quality=94)
