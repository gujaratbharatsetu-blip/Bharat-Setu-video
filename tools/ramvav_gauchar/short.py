import sys,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
R='/tmp/bsr/';W,H=1080,1920;SR=48000;V='/mnt/user-data/uploads/1000323007.mp4'
RED=(196,18,30);DK=(30,30,36);NAVY=(14,30,80);WH=(255,255,255)
def F(s,w=900): return ImageFont.truetype(R+f'tools/fonts/NotoGuj{w}.ttf',s,layout_engine=ImageFont.Layout.RAQM)
def frames(ss,dur):
    p=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',V,'-t',str(dur+.3),'-vf','fps=30','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    n=640*360*3;return [Image.frombytes('RGB',(640,360),p[i:i+n]) for i in range(0,len(p)-n+1,n)]
logo=Image.open(R+'assets/brand/bharat_setu_logo.png').convert('RGBA');logo=logo.crop(logo.getbbox())
def lg(w):
    l=logo.resize((w,int(logo.height*w/logo.width)),Image.LANCZOS);im=Image.new('RGBA',(l.width+30,l.height+30));s=Image.new('RGBA',im.size);s.paste((0,0,0,160),(15,19),l.getchannel('A'));im=s.filter(ImageFilter.GaussianBlur(7));im.alpha_composite(l,(15,15));return im
LG=lg(280)
def box(lines,w=None,fill=WH,bar=True,center=True,pad=30):
    ws=max(F(s).getlength(t) for t,s,c in lines);w=w or int(ws)+2*pad+30;h=int(sum(s*1.4 for t,s,c in lines))+pad
    im=Image.new('RGBA',(w,h));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,h-1),24,fill=fill)
    if bar: d.rounded_rectangle((0,0,20,h-1),10,fill=RED)
    y=pad/2
    for t,s,c in lines:
        f=F(s)
        while f.getlength(t)>w-60: s-=2;f=F(s)
        d.text((w/2+8 if center else 44,y+s*.74),t,font=f,fill=c,anchor='mm' if center else 'lm');y+=s*1.4
    return im
def put(fr,im,x,y,a=1.0):
    if a<=0: return
    if a<1: im=im.copy();im.putalpha(im.getchannel('A').point(lambda v:int(v*a)))
    fr.paste(im,(int(x),int(y)),im)
ease=lambda t:1-(1-min(1,max(0,t)))**3
BIG=box([('રામવાવ',110,RED),('તા. રાપર  •  જિ. કચ્છ',46,DK)],w=860,pad=20)
SM=box([('રામવાવ',66,RED),('રાપર  •  કચ્છ',40,DK)],w=500)
NAME=box([('અરજદાર: શિવુભા દેશળજી જાડેજા',48,NAVY),('ભચાઉ પ્રાંત કચેરી ખાતે અનશન',38,RED)],w=860,center=False)
REP=box([('અહેવાલ: એન. વિશ્વકર્મા',44,NAVY),('પત્રકાર, ભચાઉ, કચ્છ',34,RED)],w=620,center=False)
C1=box([('ગાયનું ઘાસ ગયું ક્યાં?',88,RED)],w=980)
C2=box([('હાઈકોર્ટે કહ્યું, હટાવો!',84,WH)],w=980,fill=RED,bar=False)
C3=box([('પોલીસ ફરિયાદ પણ થઈ',84,RED)],w=980)
C4=box([('તોય ચોથી વાર અનશન!',90,WH)],w=980,fill=RED,bar=False)
C5=box([('તંત્ર કરે છે શું?',104,RED)],w=980)
C6=box([('જુઓ પૂરો અહેવાલ',92,WH)],w=980,fill=RED,bar=False)
def bg_of(src): return ImageOps.fit(src,(135,240)).filter(ImageFilter.GaussianBlur(4)).resize((W,H),Image.BICUBIC).point(lambda v:int(v*.45))
def base(src,cx,z):
    fr=bg_of(src)
    if cx is None:
        cw,ch=640/z,360/z;x=(640-cw)/2;y=(360-ch)/2
        fr.paste(src.resize((W,608),Image.LANCZOS,box=(x,y,x+cw,y+ch)).filter(ImageFilter.UnsharpMask(2,80,2)),(0,530));return fr
    bh=940;ch=360/z;cw=ch*W/bh;x=min(max(cx*640-cw/2,0),640-cw);y=(360-ch)/2
    fr.paste(src.resize((W,bh),Image.LANCZOS,box=(x,y,x+cw,y+ch)).filter(ImageFilter.UnsharpMask(2,80,2)),(0,590));return fr
def bottom(fr):
    d=ImageDraw.Draw(fr);d.rectangle((0,H-120,560,H),fill=WH);d.rectangle((560,H-120,W,H),fill=RED)
    d.text((280,H-60),'ભારત સેતુ ન્યૂઝ',font=F(52),fill=RED,anchor='mm');d.text((820,H-60),'રાપર, કચ્છ',font=F(48),fill=WH,anchor='mm')
def load(p,af=None,ss=0,t=None):
    c=['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',p,'-vn']+(['-af',af] if af else [])+['-f','f32le','-ac','2','-ar',str(SR),'-']
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
rms=lambda x:np.sqrt((x**2).mean())
def ding(f=1320,d=.45):
    t=np.arange(int(d*SR))/SR;x=(np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t))*np.exp(-t*9)*.1;return np.stack([x,x],1).astype(np.float32)
def whoosh(d=.35):
    n=int(d*SR);x=np.convolve(np.random.RandomState(1).randn(n),np.ones(24)/24,'same')*np.sin(np.linspace(0,np.pi,n))**2*.32;return np.stack([x,x],1).astype(np.float32)
VO=load('hl_clean.wav');VE=len(VO)/SR+.1
BS,BD=21.44,2.65
BITE=load(V,'highpass=f=100,afftdn=nf=-25,loudnorm=I=-16:TP=-1.5',BS,BD);BITE*=rms(VO)/rms(BITE)
BITE[:int(.05*SR)]*=np.linspace(0,1,int(.05*SR))[:,None];BITE[-int(.03*SR):]*=np.linspace(1,0,int(.03*SR))[:,None]
QE=VE+len(BITE)/SR
# (start,end,source_time,cx,zoom,card)
SEG=[(0,2.45,0.5,.41,1.0,C1),(2.45,4.35,20.0,.46,1.06,C2),(4.35,6.05,50.2,None,1.0,C3),(6.05,9.55,30.0,.43,1.04,C4),
     (9.55,10.9,60.0,.25,1.0,C5),(10.9,VE,88.0,.25,1.08,C6),(VE,QE,BS,.42,1.08,NAME)]
FR=[frames(ss,b-a) for a,b,ss,cx,z,c in SEG]
TH=Image.open('1_Thumbnail_Ramvav.jpg').convert('RGB')
tn=TH.resize((800,450),Image.LANCZOS).convert('RGBA')
for VAR in ('YouTube','Instagram'):
    YT=VAR=='YouTube';cta=load(R+f'assets/brand/cta_{VAR.lower()}.wav');cta*=rms(VO)/rms(cta);TOT=QE+len(cta)/SR+.25
    M=np.zeros((int(TOT*SR),2),np.float32)
    def add(x,t,g=1):
        i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
    add(VO,0);add(BITE,VE);add(cta,QE)
    mu=load(R+'assets/music/lokdayro_instrumental_90s.mp3',ss=8,t=TOT+.5);mu*=.028/rms(mu);add(mu,0)
    for a in (2.45,4.35,6.05,9.55,10.9,QE): add(whoosh(),a-.15);add(ding(),a+.1,.8)
    add(ding(660,.7),0,1.3)
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','alimiter=limit=0.85:level=0','mix.wav'],input=M.tobytes(),check=True)
    out=f'2_YouTube_Short_Ramvav_9x16.mp4' if YT else '3_Instagram_Ramvav_9x16.mp4'
    test=len(sys.argv)>1
    if not test:
        e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i','mix.wav','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],stdin=subprocess.PIPE)
    bgE=bg_of(FR[0][0])
    idx=[int(t*30) for t in (1.0,3.5,5.2,8,10.2,11.8,13.5,QE+1.5)] if test else range(int(TOT*30))
    stills=[]
    for i in idx:
        t=i/30
        if t<QE:
            k=next(n for n,s in enumerate(SEG) if s[0]<=t<s[1]);a,b,ss,cx,z,c=SEG[k]
            j=min(int((t-a)*30),len(FR[k])-1);fr=base(FR[k][j],cx,z+.07*(t-a)/(b-a))
            put(fr,LG,760,200)
            if t<2.45: put(fr,BIG,30,425)
            else: put(fr,SM,30,210)
            if 6.2<t<10.8: put(fr,REP,30,440,ease((t-6.2)/.3))
            if k==6: put(fr,c,40,1290-c.height,ease((t-a)/.25))
            else: put(fr,c,(W-c.width)/2-(1-ease((t-a)/.25))*900*(k>0),1290-c.height)
            d=ImageDraw.Draw(fr,'RGBA');wx,wy=[(60,1400),(600,1500),(330,1600)][k%3];d.text((wx,wy),'ભારત સેતુ ન્યૂઝ',font=F(36,700),fill=(255,255,255,110))
        else:
            u=t-QE;fr=bgE.copy();put(fr,LG,760,200);put(fr,SM,30,210)
            put(fr,C4,(W-C4.width)/2,520)
            put(fr,tn,140,730+(1-ease(u/.35))*120,ease(u/.35))
            d=ImageDraw.Draw(fr);r=62+int(7*np.sin(u*7));cx,cy=540,955
            d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=RED,outline=WH,width=6);d.polygon([(cx-18,cy-30),(cx-18,cy+30),(cx+32,cy)],fill=WH)
            p=box([('નીચેની લિંક પર ક્લિક કરો' if YT else 'લિંક બાયોમાં છે',62,WH)],w=880,fill=RED,bar=False);put(fr,p,100,1215,ease((u-.2)/.3))
            if YT and u>.5:
                o=13*np.sin(u*9)
                pts=[(960,1275),(1040,1345),(1030,1475),(910,1555),(720,1590)];pts=[(x,y+o*.6) for x,y in pts];tip=[(600,1605+o*.6),(735,1540+o*.6),(742,1650+o*.6)]
                d.line(pts,fill=WH,width=52,joint='curve');d.polygon(tip,fill=RED,outline=WH,width=9);d.line(pts,fill=RED,width=34,joint='curve')
            if not YT: put(fr,box([('પૂરો અહેવાલ YouTube પર',52,DK)],w=880),100,1395,ease((u-.6)/.3))
        bottom(fr)
        if test: stills.append(fr.resize((360,640)))
        else: e.stdin.write(fr.tobytes())
    if test:
        s=Image.new('RGB',(1440,1280))
        for n,f in enumerate(stills): s.paste(f,(n%4*360,n//4*640))
        s.save('short_test.jpg');break
    e.stdin.close();e.wait();print(out,TOT)
