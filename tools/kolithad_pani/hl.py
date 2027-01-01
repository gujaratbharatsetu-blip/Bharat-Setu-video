import sys,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
src=open('../repo/tools/jesar_theme/hl.py').read().replace('/home/claude/bharat-setu-video/','/home/claude/kolithad/repo/')
exec(src[src.index("R="):src.index("def clip(n)")])
exec(src[src.index("logo=Image.open"):src.index("BIG=box(")])
exec(src[src.index("def load(p,af"):src.index("CHAIN=")])
exec(src[src.index("rms=lambda"):src.index("for VAR in")])
V={'crowd':'9a0bbfdf-1000321233','pan':'349ff8a2-1000321236','bite':'5c596896-1000321235'}
def frames(n,ss,dur):
    p=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',f'../raw/{V[n]}.mp4','-t',str(dur+.3),'-vf','fps=30,scale=848:478','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    s=848*478*3
    return [Image.frombytes('RGB',(848,478),p[i:i+s]) for i in range(0,len(p)-s+1,s)]
def base(s,cx,zoom):
    bg=ImageOps.fit(s,(135,240)).filter(ImageFilter.GaussianBlur(4)).resize((W,H),Image.BICUBIC).point(lambda v:int(v*.45))
    bh=920;ch=478/zoom;cw=ch*W/bh;x=min(max(cx-cw/2,0),848-cw);y=(478-ch)/2
    bg.paste(s.resize((W,bh),Image.LANCZOS,box=(x,y,x+cw,y+ch)).filter(ImageFilter.UnsharpMask(2,60,2)),(0,640));return bg
def bottom(fr):
    d=ImageDraw.Draw(fr);d.rectangle((0,H-120,560,H),fill=WH);d.rectangle((560,H-120,W,H),fill=RED)
    d.text((280,H-60),'ભારત સેતુ ન્યૂઝ',font=F(52),fill=RED,anchor='mm');d.text((820,H-60),'કોલીથડ, ગોંડલ',font=F(48),fill=WH,anchor='mm')
BIG=box([('કોલીથડ',170,RED),('તા. ગોંડલ  •  જિ. રાજકોટ',56,DK)],w=1000)
SM=box([('કોલીથડ',74,RED),('ગોંડલ  •  રાજકોટ',40,DK)],w=540)
C=lambda s,red=False: box([(s,80,WH if red else RED)],w=900,fill=RED if red else WH,bar=not red)
CAP=[C('સરકાર કહે: 100% નળ!'),C('બહેનો પૂછે છે...',True),C('પાણી કોણ આપશે?'),C('જુઓ પૂરો અહેવાલ',True)]
Q=box([('તમારા ગામમાં પાણી',72,RED),('કેટલા દિવસે આવે?',72,DK)],w=900)
TH=Image.open('Kolithad_Thumbnail_16x9.jpg').convert('RGBA').resize((800,450),Image.LANCZOS)
VO=load('short_clean.wav');QE=9.0;CT=len(VO)/SR+.1
segs=[(0,2.9,'crowd',0,424,1.0),(2.9,5.35,'pan',0,424,1.0),(5.35,7.72,'bite',1.0,400,1.0),(7.72,QE,'crowd',6,424,1.06)]
FR=[frames(n,ss,b-a) for a,b,n,ss,cx,z in segs]
bgE=ImageOps.fit(FR[0][0],(135,240)).filter(ImageFilter.GaussianBlur(4)).resize((W,H),Image.BICUBIC).point(lambda v:int(v*.4))
def frame(t,YT,TOT):
    if t<QE:
        k=next(i for i,s in enumerate(segs) if s[0]<=t<s[1]);a,b,n,ss,cx,z=segs[k];j=min(int((t-a)*30),len(FR[k])-1)
        fr=base(FR[k][j],cx,z+.08*(t-a)/(b-a));put(fr,LG,750,190)
        if t<2.0: put(fr,BIG,40,440)
        else: put(fr,SM,30,200)
        c=CAP[k];put(fr,c,(W-c.width)/2-((1-ease((t-a)/.3))*900 if k else 0),1285-c.height)
        if k: ImageDraw.Draw(fr,'RGBA').text([(60,1470),(640,1500),(60,1500)][k-1],'ભારત સેતુ ન્યૂઝ',font=F(36,700),fill=(255,255,255,110))
        bottom(fr)
    else:
        u=t-QE;fr=bgE.copy();put(fr,LG,750,190);put(fr,SM,30,200)
        put(fr,Q,(W-Q.width)/2,460)
        put(fr,TH,140,735+(1-ease(u/.35))*120,ease(u/.35))
        d=ImageDraw.Draw(fr);r=62+int(7*np.sin(u*7));cx,cy=540,960
        d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=RED,outline=WH,width=6);d.polygon([(cx-18,cy-30),(cx-18,cy+30),(cx+32,cy)],fill=WH)
        p=box([('જવાબ અહીં છે, દબાવો!' if YT else 'લિંક બાયોમાં છે',62,WH)],w=880,fill=RED,bar=False);put(fr,p,100,1212,ease((u-.2)/.3))
        if YT and u>.5:
            o=13*np.sin(u*9);pts=[(960,1270),(1040,1340),(1030,1470),(910,1550),(720,1585)]
            pts=[(x,y+o*.6) for x,y in pts];tip=[(600,1600+o*.6),(735,1535+o*.6),(742,1645+o*.6)]
            d.line(pts,fill=WH,width=52,joint='curve');d.polygon(tip,fill=RED,outline=WH,width=9);d.line(pts,fill=RED,width=34,joint='curve')
        if not YT: put(fr,box([('પૂરો અહેવાલ YouTube પર',52,DK)],w=880),100,1390,ease((u-.6)/.3))
    return fr
mu0=load(R+'assets/music/lokdayro_instrumental_90s.mp3',ss=8,t=25)
for VAR in (sys.argv[1:] or ['YouTube']):
    YT=VAR=='YouTube';cta=load(R+f'assets/brand/cta_{VAR.lower()}.wav');cta*=rms(VO)/rms(cta);TOT=CT+len(cta)/SR+.15
    M=np.zeros((int(TOT*SR),2),np.float32)
    def add(x,t,g=1):
        i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
    add(VO,0);add(cta,CT)
    mu=mu0.copy();mu*=.03/rms(mu);add(mu,0)
    for a in (2.9,5.35,7.72,QE): add(whoosh(),a-.1);add(ding(),a+.1,.8)
    add(ding(660,.7),0,1.3)
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','alimiter=limit=0.85:level=0','mix.wav'],input=M.tobytes(),check=True)
    out=('2_YouTube_Short' if YT else '3_Instagram')+'_Kolithad_Pani_9x16.mp4'
    e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i','mix.wav','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],stdin=subprocess.PIPE)
    for i in range(int(TOT*30)): e.stdin.write(frame(i/30,YT,TOT).tobytes())
    e.stdin.close();assert e.wait()==0;print(out,TOT)
    if YT: frame(1.2,True,TOT).save('Kolithad_Short_Cover_9x16.jpg',quality=93)
