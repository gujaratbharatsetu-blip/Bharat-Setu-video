import sys,glob,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
src=open('/tmp/w/repo/tools/jesar_theme/hl.py').read()
src=src.replace("R='/home/claude/bharat-setu-video/'","R='/tmp/w/repo/'")
exec(src.split("def clip(n)")[0])
def clip(n): return glob.glob(f'/mnt/user-data/uploads/*1000319{n}.mp4')[0]
exec("def frames"+src.split("def frames")[1].split("logo=Image.open")[0])
exec("logo=Image.open"+src.split("logo=Image.open",1)[1].split("BIG=box")[0])
sys.path.insert(0,R+'tools/thumb_white');from thumb import white
def logo_frames():
    w,h=510,308
    p=subprocess.Popen(['ffmpeg','-v','error','-stream_loop','-1','-c:v','libvpx-vp9','-i',R+'assets/brand/newyear_2027/logo_toli_welcome.webm','-vf',f'fps=30,scale={w}:{h}:flags=lanczos,format=rgba','-f','rawvideo','-pix_fmt','rgba','-'],stdout=subprocess.PIPE)
    while True: yield Image.frombytes('RGBA',(w,h),p.stdout.read(w*h*4))
# thumbnail
frames(579,1.0,.1)[0].resize((1696,956),Image.LANCZOS).save('thbg.png')
white('thbg.png',R+'assets/people/ramanbhai_solanki_minister_cutout.png','સાવરકુંડલા','જિ. અમરેલી  •  બે પંપ પર દરોડા' if False else 'જિ. અમરેલી  •  બાયોડીઝલ',
 [('બે પંપ સામે ફરિયાદ','dark',82,420),('સેમ્પલ','red',200,590),('ફેલ!','red',220,790)],'th.png',rep=('અસ્લમ ગાહા','અમરેલી સહયોગી પત્રકાર'),h=920,x=950,by=1080,cx=.45)
im=Image.open('th.png').convert('RGB');d=ImageDraw.Draw(im)
d.rounded_rectangle((1060,880,1890,1050),18,fill='white');d.rectangle((1060,880,1080,1050),fill=RED)
d.text((1485,930),'પુરવઠા મંત્રી રમણભાઈ સોલંકી',font=F(48),fill=NAVY,anchor='mm');d.text((1485,1005),'જવાબ આપો!',font=F(62),fill=RED,anchor='mm')
im.save('Savarkundla_Thumbnail_16x9.jpg',quality=93);TH=im.resize((1280,720),Image.LANCZOS)
BIG=box([('સાવરકુંડલા',88,RED),('જિ. અમરેલી',46,DK)],w=500)
SM=box([('સાવરકુંડલા',62,RED),('જિ. અમરેલી',36,DK)],w=500)
REP=box([('અહેવાલ: અસ્લમ ગાહા',40,NAVY),('અમરેલી સહયોગી પત્રકાર',32,RED)],w=500,center=False)
CAP=[box([('પંપ ચાલે, સેમ્પલ ફેલ!',84,RED)],w=960),box([('ટાંકીમાં કેટલો માલ?',84,WH)],w=960,fill=RED,bar=False),box([('આંકડો સાંભળી ચોંકશો!',84,RED)],w=960),box([('આ ઇંધણ આવ્યું ક્યાંથી?',80,WH)],w=960,fill=RED,bar=False)]
def bottom(fr):
    d=ImageDraw.Draw(fr);d.rectangle((0,H-120,480,H),fill=WH);d.rectangle((480,H-120,W,H),fill=RED)
    d.text((240,H-60),'ભારત સેતુ ન્યૂઝ',font=F(48),fill=RED,anchor='mm');d.text((780,H-60),'સાવરકુંડલા, અમરેલી',font=F(46),fill=WH,anchor='mm')
exec("def base"+src.split("def base")[1].split("# thumbnail")[0])
exec("def load"+src.split("def load")[1].split("VO=load")[0])
exec("rms=lambda"+src.split("rms=lambda")[1].split("for VAR in")[0])
VO=load('voice.mp3',CHAIN);QE=max(len(VO)/SR+.1,9.6)
segs=[(0,3.45,579,.8,360),(3.45,5.3,578,3.0,390),(5.3,7.6,576,1.0,420),(7.6,QE,575,3.0,360)]
FR=[frames(n,ss,b-a) for a,b,n,ss,cx in segs]
tn=TH.resize((800,450),Image.LANCZOS).convert('RGBA')
bgE=ImageOps.fit(FR[0][0],(135,240)).filter(ImageFilter.GaussianBlur(4)).resize((W,H),Image.BICUBIC).point(lambda v:int(v*.4))
for VAR in ('YouTube','Instagram'):
    YT=VAR=='YouTube';cta=load(R+f'assets/brand/cta_{VAR.lower()}.wav');cta*=rms(VO)/rms(cta);TOT=QE+len(cta)/SR+.15
    M=np.zeros((int(TOT*SR),2),np.float32)
    def add(x,t,g=1):
        i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
    add(VO,0);add(cta,QE)
    mu=load(R+'assets/music/lokdayro_instrumental_90s.mp3',ss=8,t=TOT+.5);mu*=.03/rms(mu);add(mu,0)
    for a in (3.45,5.3,7.6,QE): add(whoosh(),a-.1);add(ding(),a+.2)
    add(ding(660,.7),0,1.3)
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','alimiter=limit=0.85:level=0','mix.wav'],input=M.tobytes(),check=True)
    out=f'2_{"YouTube_Short" if YT else "Instagram"}_Savarkundla_Biodiesel_9x16.mp4'
    e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i','mix.wav','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],stdin=subprocess.PIPE)
    NL=logo_frames()
    for i in range(int(TOT*30)):
        t=i/30;lf=next(NL)
        if t<QE:
            k=sum(t>=s[0] for s in segs)-1;a,b,n,ss,cx=segs[k];j=min(int((t-a)*30),len(FR[k])-1)
            fr=base(FR[k][j],cx,1.0+.08*(t-a)/(b-a))
            put(fr,BIG if t<2.0 else SM,30,205)
            if 3.45<t<7.6: put(fr,REP,30,450,ease((t-3.45)/.3))
            c=CAP[k];put(fr,c,(W-c.width)/2-((1-ease((t-a)/.3))*900 if k else 0),1285-c.height)
            if k:
                d=ImageDraw.Draw(fr,'RGBA');d.text([(60,1360),(640,1440),(330,580),(80,1420)][k],'ભારત સેતુ ન્યૂઝ',font=F(36,700),fill=(255,255,255,110))
            bottom(fr)
        else:
            u=t-QE;fr=bgE.copy();put(fr,SM,30,205)
            q=CAP[3];put(fr,q,(W-q.width)/2,560)
            put(fr,tn,140,735+(1-ease(u/.35))*120,ease(u/.35))
            d=ImageDraw.Draw(fr);r=62+int(7*np.sin(u*7));cx,cy=540,960
            d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=RED,outline=WH,width=6);d.polygon([(cx-18,cy-30),(cx-18,cy+30),(cx+32,cy)],fill=WH)
            p=box([('નીચેની લિંક પર ક્લિક કરો' if YT else 'લિંક બાયોમાં છે',62,WH)],w=880,fill=RED,bar=False);put(fr,p,100,1212,ease((u-.2)/.3))
            if YT and u>.5:
                o=13*np.sin(u*9);pts=[(960,1270),(1040,1340),(1030,1470),(910,1550),(720,1585)]
                pts=[(x,y+o*.6) for x,y in pts];tip=[(600,1600+o*.6),(735,1535+o*.6),(742,1645+o*.6)]
                d.line(pts,fill=WH,width=52,joint='curve');d.polygon(tip,fill=RED,outline=WH,width=9);d.line(pts,fill=RED,width=34,joint='curve')
            if not YT: put(fr,box([('પૂરો અહેવાલ YouTube પર',52,DK)],w=880),100,1390,ease((u-.6)/.3))
        put(fr,lf,560,195)
        if i in (30,150,240,int(QE*30)+45): fr.resize((360,640)).save(f'st_{VAR}_{i}.jpg')
        e.stdin.write(fr.tobytes())
    e.stdin.close();e.wait();print(out,TOT)
