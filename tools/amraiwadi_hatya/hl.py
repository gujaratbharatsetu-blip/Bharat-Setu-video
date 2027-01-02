import sys,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
R='/home/claude/bharat-setu-video/';B=open(R+'tools/jesar_theme/hl.py').read()
W,H=1080,1920;SR=48000
exec(B[B.index('RED='):B.index('def clip(n)')]); exec(B[B.index('logo=Image'):B.index('LG=lg')]); exec(B[B.index('def box'):B.index('BIG=box')]); exec(B[B.index('def load'):B.index('VO=load(')])
exec(B[B.index('rms=lambda'):B.index('for VAR in')])
CLA='/mnt/user-data/uploads/82bae0d3-1000322982.mp4';LG=lg(260)
def grab(ss,dur):
    p=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',CLA,'-t',str(dur+.3),'-vf','fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,unsharp=5:5:0.6','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    n=W*H*3;return [Image.frombytes('RGB',(W,H),p[i:i+n]) for i in range(0,len(p)-n+1,n)]
def zoom(f,z):
    w,h=W/z,H/z;return f.resize((W,H),Image.BILINEAR,box=((W-w)/2,(H-h)/2,(W+w)/2,(H+h)/2))
def bottom(fr):
    d=ImageDraw.Draw(fr);d.rectangle((0,H-120,500,H),fill=WH);d.rectangle((500,H-120,W,H),fill=RED)
    d.text((250,H-60),'ભારત સેતુ ન્યૂઝ',font=F(48),fill=RED,anchor='mm');d.text((790,H-60),'અમરાઈવાડી, અમદાવાદ',font=F(42),fill=WH,anchor='mm')
V=load('short_clean.wav');QS=len(V)/SR;T=load('long_clean.wav',ss=29.0,t=2.05)
T*=rms(V)/rms(T);n=int(.03*SR);T[-n:]*=np.linspace(1,0,n)[:,None]
QE=QS+len(T)/SR+.12
def cap(t1,t2=None,s=96,red2=True):
    return box([(t1,s,RED)],w=960) if t2 is None else box([(t1,s,RED),(t2,s,DK)],w=960)
S=[(0,1.9,.3,[(box([('અમરાઈવાડી',132,RED),('અમદાવાદ • સાંજે 7:30',56,DK)],w=980),0)]),
 (1.9,4.15,3.5,[(box([('તલવાર-છરી!',110,RED)],w=940),0),(box([('જાહેરમાં હત્યા!',110,WH)],w=940,fill=RED,bar=False),.6)]),
 (4.15,QS,6.5,[(box([('એક આરોપી',104,RED)],w=940),0),(box([('ક્યાં છુપાયો?',104,WH)],w=940,fill=RED,bar=False),.7)]),
 (QS,QE,9.6,[(box([('ભાઈસાહેબ ખાનગી...',92,WH)],w=960,fill=RED,bar=False),.5)])]
IG='ig' in sys.argv
cta=load(R+('assets/brand/cta_instagram.wav' if IG else 'assets/brand/cta_youtube.wav'));cta*=rms(V)/rms(cta);TOT=QE+len(cta)/SR+.1
assert TOT<=15,TOT
TH=Image.open('1_YouTube_Long_Amraiwadi_Hatya_Thumbnail.jpg').convert('RGB')
desk=box([('ભારત સેતુ ન્યુઝ ડેસ્ક',40,NAVY)],w=560)
FR=[grab(ss,b-a) for a,b,ss,_ in S]
def frame(t):
    if t<QE:
        k=next(i for i,s in enumerate(S) if s[0]<=t<s[1]);a,b,ss,cs=S[k]
        fr=zoom(FR[k][min(int((t-a)*30),len(FR[k])-1)],1.02+.08*(t-a)/(b-a));put(fr,LG,W-LG.width-20,170)
        y=1600
        for c,at in reversed(cs):
            y-=c.height
            if t-a>=at: put(fr,c,(W-c.width)/2-(1-ease((t-a-at)/.25))*900 if (k or at) else (W-c.width)/2,y)
            y-=18
        if 2.0<t<4.1: put(fr,desk,30,240)
    else:
        u=t-QE;fr=ImageOps.fit(FR[0][0],(135,240)).filter(ImageFilter.GaussianBlur(4)).resize((W,H),Image.BICUBIC).point(lambda v:int(v*.4));put(fr,LG,W-LG.width-20,170)
        put(fr,box([('અમરાઈવાડી, અમદાવાદ',66,RED)],w=880),100,520)
        tn=TH.resize((900,506),Image.LANCZOS).convert('RGBA');put(fr,tn,90,690+(1-ease(u/.35))*120,ease(u/.35))
        d=ImageDraw.Draw(fr);r=62+int(7*np.sin(u*7));cx,cy=540,943
        d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=RED,outline=WH,width=6);d.polygon([(cx-18,cy-30),(cx-18,cy+30),(cx+32,cy)],fill=WH)
        put(fr,box([('લિંક બાયોમાં છે' if IG else 'નીચેની લિંક પર ક્લિક કરો',62,WH)],w=880,fill=RED,bar=False),100,1240,ease((u-.2)/.3))
        if IG: put(fr,box([('પૂરો અહેવાલ YouTube પર',52,DK)],w=880),100,1400,ease((u-.6)/.3))
        elif u>.5:
            o=13*np.sin(u*9);pts=[(x,y+o*.6) for x,y in [(960,1300),(1040,1370),(1030,1500),(910,1580),(720,1615)]]
            tip=[(600,1630+o*.6),(735,1565+o*.6),(742,1675+o*.6)]
            d.line(pts,fill=WH,width=52,joint='curve');d.polygon(tip,fill=RED,outline=WH,width=9);d.line(pts,fill=RED,width=34,joint='curve')
    bottom(fr);return fr
cov=zoom(grab(5.0,.1)[0],1.02)
put(cov,lg(260),W-290,170)
c1=box([('અમરાઈવાડી',132,RED),('અમદાવાદ શહેર',56,DK)],w=980);c2=box([('આરોપી ક્યાં છુપાયો?',96,WH)],w=980,fill=RED,bar=False)
put(cov,c1,50,1170);put(cov,c2,50,1170+c1.height+20);bottom(cov);cov.save('3_Instagram_Amraiwadi_Hatya_Cover.jpg' if IG else '2_YouTube_Short_Amraiwadi_Hatya_Cover.jpg',quality=94)
if 'test' in sys.argv:
    ims=[cov]+[frame(t) for t in (.8,3.2,6.0,9.5,11.8,13.2)]
    sh=Image.new('RGB',(270*7,480),'white')
    for i,m in enumerate(ims): sh.paste(m.resize((270,480)),(i*270,0))
    sh.save('hl_stills.jpg',quality=88);print(TOT);sys.exit()
M=np.zeros((int(TOT*SR),2),np.float32)
def add(x,t,g=1):
    i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
add(V,0);add(T,QS+.05);add(cta,QE)
mu=load(R+'assets/music/lokdayro_instrumental_90s.mp3',ss=8,t=TOT+.5);mu*=.028/rms(mu);add(mu,0)
for a in (1.9,4.15,QS,QE): add(whoosh(),a-.1);add(ding(),a+.2)
add(ding(660,.7),0,1.2)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','alimiter=limit=0.85:level=0','hmix.wav'],input=M.tobytes(),check=True)
out='3_Instagram_Amraiwadi_Hatya_9x16.mp4' if IG else '2_YouTube_Short_Amraiwadi_Hatya_9x16.mp4'
e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i','hmix.wav','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],stdin=subprocess.PIPE)
for i in range(int(TOT*30)): e.stdin.write(frame(i/30).tobytes())
e.stdin.close();e.wait();print(out,TOT)
