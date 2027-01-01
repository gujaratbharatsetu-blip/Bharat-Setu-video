import sys,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
R='/home/claude/repo/';D='/home/claude/dhoraji/';W,H=1080,1920;SR=48000
S=open(R+'tools/jesar_theme/hl.py').read()
def part(a,b): return S[S.index(a):S.index(b)]
RED=(196,18,30);DK=(30,30,36);NAVY=(14,30,80);WH=(255,255,255)
exec(part('def F(','def clip('));exec(part('logo=Image','BIG=box'));exec(part('def base(','# thumbnail 16:9'));exec(part('def load(','VO=load('));exec(part('rms=lambda','for VAR in'))
def frames(n,ss,dur):
    p=subprocess.run(['ffmpeg','-v','error','-stream_loop','-1','-ss',str(ss),'-i',D+f'raw/{n}.mp4','-t',str(dur+.4),'-vf','fps=30,scale=848:478:flags=lanczos','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return [Image.frombytes('RGB',(848,478),p[i:i+848*478*3]) for i in range(0,len(p)-848*478*3+1,848*478*3)]
def bottom(fr):
    d=ImageDraw.Draw(fr);d.rectangle((0,H-120,560,H),fill=WH);d.rectangle((560,H-120,W,H),fill=RED)
    d.text((280,H-60),'ભારત સેતુ ન્યૂઝ',font=F(52),fill=RED,anchor='mm');d.text((820,H-60),'ધોરાજી, રાજકોટ',font=F(48),fill=WH,anchor='mm')
PL=box([('ધોરાજી',92,RED),('તા. ધોરાજી  •  જિ. રાજકોટ',44,DK)],w=700)
REP=box([('અહેવાલ: નયન રાવરાણી',48,NAVY),('પત્રકાર',36,RED)],w=640,center=False)
def red(t,s=84): return box([(t,s,WH)],w=980,fill=RED,bar=False)
def white(t,s=84): return box([(t,s,RED)],w=980)
hv=D+'work/hl_clean.wav';VO=load(hv,ss=0,t=10.05);Q=load(hv,ss=10.5);QS=10.15;QE=QS+len(Q)/SR+.15
segs=[(0,2.27,521,1.0,430,white('ટાઉનહોલ સરદારના નામનો',80)),(2.27,3.8,528,4.6,424,red('લાદી રામભરોસે!',100)),(3.8,5.28,513,9.0,424,white('પગ મૂકો ત્યાં ઉખડે!')),
 (5.28,6.9,527,1.0,424,white('લિફ્ટ રજા પર?',100)),(6.9,8.65,522,1.0,424,white('પ્રજાના પૈસા ગયા ક્યાં?')),(8.65,QS,525,0.5,424,red('જુઓ પૂરો અહેવાલ',92)),(QS,QE,528,8.0,424,white('તમારા ગામના ટાઉનહોલની હાલત કેવી?',64))]
FR=[frames(n,ss,b-a) for a,b,n,ss,cx,c in segs]
def cover():
    fr=base(frames(521,1.0,.1)[0],430,1.0);put(fr,LG,750,90);put(fr,PL,40,300)
    ch=Image.open(D+'work/cut/chavda.png').convert('RGBA');h=820;ch=ch.resize((int(ch.width*h/ch.height),h),Image.LANCZOS);put(fr,ch,W-ch.width+60,H-120-h)
    put(fr,white('સરદાર ટાઉનહોલમાં',80),50,590);put(fr,red('લાદી રામભરોસે!',120),50,740)
    put(fr,box([('નયન રાવરાણી, પત્રકાર',42,NAVY)],w=600),30,1680);bottom(fr);fr.save('2_Short_Cover_Dhoraji.jpg',quality=93);return fr
CV=cover()
mu=load(R+'assets/music/lokdayro_instrumental_90s.mp3')
for VAR in ('YouTube','Instagram'):
    YT=VAR=='YouTube';cta=load(R+f'assets/brand/cta_{VAR.lower()}.wav');cta*=rms(VO)/rms(cta);TOT=QE+len(cta)/SR+.15
    M=np.zeros((int(TOT*SR),2),np.float32)
    def add(x,t,g=1):
        i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
    add(VO,0);add(Q,QS);add(cta,QE);m=mu[8*SR:8*SR+len(M)].copy();add(m*(.025/rms(m)),0)
    for a,*_ in segs[1:]: add(whoosh(),a-.1);add(ding(),a+.15,.8)
    add(whoosh(),QE-.1);add(ding(660,.7),0,1.3)
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','alimiter=limit=0.85:level=0','smix.wav'],input=M.tobytes(),check=True)
    out='2_YouTube_Short_Dhoraji_Townhall_9x16.mp4' if YT else '3_Instagram_Dhoraji_Townhall_9x16.mp4'
    e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i','smix.wav','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-shortest','-movflags','+faststart',out],stdin=subprocess.PIPE)
    end=CV.resize((450,800),Image.LANCZOS).convert('RGBA');bgE=ImageOps.fit(FR[0][0],(135,240)).filter(ImageFilter.GaussianBlur(4)).resize((W,H),Image.BICUBIC).point(lambda v:int(v*.4))
    for i in range(int(TOT*30)):
        t=i/30
        if t<QE:
            k=max(j for j,s in enumerate(segs) if s[0]<=t);a,b,n,ss,cx,c=segs[k];j=min(int((t-a)*30),len(FR[k])-1)
            fr=base(FR[k][j],cx,1+.08*(t-a)/(b-a));put(fr,LG,750,190);put(fr,PL,30,200)
            if 3.0<t<6.5: put(fr,REP,30,660,ease((t-3)/.3))
            put(fr,c,(W-c.width)/2-(1-ease((t-a)/.3))*900 if k else (W-c.width)/2,1520-c.height);bottom(fr)
        else:
            u=t-QE;fr=bgE.copy();put(fr,LG,750,90);put(fr,end,315,390+(1-ease(u/.35))*120,ease(u/.35))
            p=red('નીચેની લિંક પર ક્લિક કરો' if YT else 'લિંક બાયોમાં છે',68);put(fr,p,50,1240,ease((u-.2)/.3))
            d=ImageDraw.Draw(fr)
            if YT and u>.5:
                o=13*np.sin(u*9);tip=1640+o
                d.line([(180,1420),(180,tip-60)],fill=WH,width=52);d.polygon([(110,tip-80),(250,tip-80),(180,tip+30)],fill=RED,outline=WH,width=9);d.line([(180,1420),(180,tip-70)],fill=RED,width=34)
            if not YT: put(fr,box([('પૂરો અહેવાલ YouTube પર',52,DK)],w=880),100,1420,ease((u-.6)/.3))
        e.stdin.write(fr.tobytes())
    e.stdin.close();e.wait();print(out,round(TOT,2))
