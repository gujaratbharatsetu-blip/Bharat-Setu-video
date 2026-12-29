import subprocess,json,os,sys,wave,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=1920,1080;F='/home/claude/repo/tools/fonts/';f=lambda s,n='NotoGuj900.ttf':ImageFont.truetype(F+n,s);TX='Hind700.ttf'
RED=(196,18,34);GR=(55,55,62);NAVY=(22,42,96);Y=(255,214,60)
def fit(t,s,w,n='NotoGuj900.ttf'):
    while f(s,n).getlength(t)>w:s-=2
    return f(s,n)
def cut(p,box=None):
    im=Image.open(p).convert('RGBA');return im.crop(im.getbbox())
logo=cut('/home/claude/repo/assets/brand/bharat_setu_logo.png');logo.thumbnail((300,230))
ST=[ # n,key,ss,to,place,head,sub,date,rep,pic,kind
(7,'water',14.0,104.6,'જેતપુર','નળ ખોલો તો લાલ પાણી!','15 દિવસથી તંત્ર ક્યાં?','24 ડિસેમ્બર','ચિરાગ સોલંકી, જેતપુર તાલુકાના પત્રકાર',('water',57)),
(6,'zoo',13.2,109.6,'રાજકોટ','ઝૂમાં ઘૂસ્યો દીપડો!','બહાર કેમ નથી જતો?','25 ડિસેમ્બર','ઇન્દ્રજીત સાયરીયા, સહયોગી પત્રકાર, રાજકોટ',('zoo',21)),
(5,'chhata',14.1,125.4,'છતડીયા, ધારી','આખું ગામ પોલીસ સ્ટેશને!','ઝઘડો કોની વચ્ચે?','23 ડિસેમ્બર','રસીદ સુમરા, અમરેલી જિલ્લાના મુખ્ય પત્રકાર',"chhatadiya_gramjan"),
(4,'vahan',13.2,82.85,'રાજકોટ','ગાડી પર નામ લખવું ગુનો?','મામલો હાઈકોર્ટમાં','22 ડિસેમ્બર','ઇન્દ્રજીત સાયરીયા, સહયોગી પત્રકાર, રાજકોટ','nidatt_barot_rajkot'),
(3,'dungar',14.95,101.5,'ડુંગર, રાજુલા','35 વર્ષે ફરી ક્લાસમાં!','માથાં કોની સામે ઝૂક્યાં?','24 ડિસેમ્બર','ભારત સેતુ ન્યૂઝ ડેસ્ક','dungar_snehmilan_participant'),
(2,'ig',13.3,66.9,'જામનગર','IGની ઓચિંતી એન્ટ્રી!','પોલીસમાં દોડધામ','24 ડિસેમ્બર','ભારત સેતુ ન્યૂઝ ડેસ્ક','ig'),
(1,'cub',13.95,77.6,'જસાધાર, ગીર સોમનાથ','ખોળામાં સિંહબાળ!','પછી આવ્યું તેડું...','23 ડિસેમ્બર','રસીદ સુમરા, અમરેલી જિલ્લાના મુખ્ય પત્રકાર','danabhai_bharwad_sinhbal'),
(0,'cub2',15.95,126.6,'ઘોડાવડી નેસ, ગીર ગઢડા','ચેરમેન કોર્ટમાં!','પણ બચ્ચાં ક્યાં?','26 ડિસેમ્બર','રજાક નાયા, ગીર સોમનાથ જિલ્લાના મુખ્ય પત્રકાર','danabhai_bharwad_sinhbal')]
CD=2.5
def sound():
    r=44100;N=int(CD*r);o=np.zeros(N);rs=np.random.default_rng(3)
    def add(x,t,g):
        i=int(t*r);n=min(len(x),N-i);o[i:i+n]+=x[:n]*g
    u=np.arange(int(.5*r))/r;x=rs.standard_normal(len(u));k=np.hanning(24);x=np.convolve(x,k/k.sum(),'same');add(x*np.sin(np.pi*u/.5)**2,0,1.1)
    u=np.arange(int(1.2*r))/r;ph=2*np.pi*np.cumsum(46+70*np.exp(-u*22))/r;add(np.sin(ph)*np.exp(-u*4.5),.38,.95)
    u=np.arange(int(1.1*r))/r
    for q,g in((1318,.16),(1976,.10)):add(np.sin(2*np.pi*q*u)*np.exp(-u*5),.8,g)
    o=np.tanh(o);o[-3000:]*=np.linspace(1,0,3000)
    with wave.open('g/hit.wav','wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(r);w.writeframes((o*28000).astype('<i2').tobytes())
def card(s):
    n,k,ss,to,pl,a,b,day,rep,pic=s
    bg=Image.new('RGB',(W,H),(248,248,250))
    src=f'src/{k}.mp4';subprocess.run(['ffmpeg','-v','error','-y','-ss',str(ss+8),'-i',src,'-frames:v','1',f'p/bg_{k}.jpg'],check=True)
    g=Image.open(f'p/bg_{k}.jpg').convert('L').convert('RGB').filter(ImageFilter.GaussianBlur(14));bg=Image.blend(g,bg,.86)
    d=ImageDraw.Draw(bg);d.rectangle((0,0,W,12),fill=RED);d.rectangle((0,930,W,H),fill=RED)
    # progress 7..1
    d.text((60,1005),'ટોપ 7',font=f(74),fill=Y,anchor='lm');cur=max(n,1)
    for i,q in enumerate(range(7,0,-1)):
        x=430+i*195;c='white' if q>cur else Y if q==cur else (120,8,20)
        d.rounded_rectangle((x,955,x+165,1055),18,fill=c);d.text((x+82,1007),str(q),font=f(70),fill=RED if q>=cur else (225,120,130),anchor='mm')
    bg.save(f'g/{k}_bg.png')
    im=Image.new('RGBA',(W,H))
    if isinstance(pic,tuple):
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(pic[1]),'-i',f'src/{pic[0]}.mp4','-frames:v','1',f'p/pc_{k}.png'],check=True)
        p=Image.open(f'p/pc_{k}.png').convert('RGB');c={'water':(300,0,1440,640),'zoo':(120,95,1260,735)}[k];p=p.crop(c).resize((820,460),Image.LANCZOS)
        m=Image.new('L',p.size);ImageDraw.Draw(m).rounded_rectangle((0,0,819,459),26,fill=255)
        ImageDraw.Draw(im).rounded_rectangle((1036,336,1880,820),34,fill=(255,255,255,255));im.paste(p,(1048,348),m)
    else:
        p=cut(f'g/{pic}.png');h=700;w=int(p.width*h/p.height)
        if w>860:w=860;h=int(p.height*w/p.width)
        p=p.resize((w,h),Image.LANCZOS);x=1900-w-(0 if w>700 else 60)
        sh=Image.new('RGBA',p.size);sh.putalpha(p.getchannel('A').point(lambda v:v*.35));im.paste(sh.filter(ImageFilter.GaussianBlur(12)),(x-10,930-h+6));im.alpha_composite(p,(x,930-h))
    im.alpha_composite(logo,(1590,34));im.save(f'g/{k}_pic.png')
    im=Image.new('RGBA',(W,H));d=ImageDraw.Draw(im)
    d.ellipse((50,60,330,340),fill=RED+(255,));d.ellipse((66,76,314,324),outline='white',width=6)
    d.text((190,116),'નંબર',font=f(44),fill='white',anchor='mm');d.text((190,238),str(cur),font=f(150),fill=Y,anchor='mm')
    ft=fit(pl,92,1000);w=ft.getlength(pl);d.rounded_rectangle((365,85,365+w+60,215),16,fill=NAVY+(255,));d.text((395,152),pl,font=ft,fill='white',anchor='lm')
    t=('ભાગ 2  |  ' if n==0 else '')+day+'નો અહેવાલ';d.text((372,275),t,font=f(58,TX),fill=GR,anchor='lm')
    WD=960;L=[];c=''
    for z in a.split():
        if f(140).getlength((c+' '+z).strip())<=WD:c=(c+' '+z).strip()
        else:L.append(c);c=z
    L.append(c);y=450
    for l in L:d.text((60,y),l,font=fit(l,140,WD),fill=RED,anchor='lm',stroke_width=5,stroke_fill='white');y+=155
    d.text((62,y-12),b,font=fit(b,80,WD),fill=GR,anchor='lm',stroke_width=4,stroke_fill='white')
    q='અહેવાલ: '+rep;ft=fit(q,46,940,TX);w=ft.getlength(q);d.rounded_rectangle((60,845,60+w+40,912),12,fill=(255,255,255,255),outline=RED,width=3);d.text((80,880),q,font=ft,fill=NAVY,anchor='lm')
    im.save(f'g/{k}_txt.png')
def strip(t,name):
    ft=f(56);w=int(ft.getlength(t))+90;im=Image.new('RGBA',(w,104));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,103),18,fill=(255,255,255,255));d.rounded_rectangle((0,0,20,103),10,fill=RED+(255,));d.text((50,55),t,font=ft,fill=RED,anchor='lm');im.save(name)
V=['-c:v','libx264','-preset','veryfast','-crf','20','-maxrate','9000k','-bufsize','14000k','-pix_fmt','yuv420p','-r','30','-g','60','-c:a','aac','-b:a','192k','-ar','44100','-ac','2','-video_track_timescale','15360']
AF='aresample=44100,aformat=sample_fmts=fltp:channel_layouts=stereo'
def run(o,inp,fc,T):subprocess.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',fc,'-map','[v]','-map','[a]','-t',f'{T:.3f}']+V+[o],check=True);print(o,flush=True)
def rcard(s,test=None):
    k=s[1];inp=[]
    for q in('bg','pic','txt'):inp+=['-loop','1','-framerate','30','-t',str(CD),'-i',f'g/{k}_{q}.png']
    fc="[0]format=yuv420p[b];[b][1]overlay=x='1000*pow(max(0,1-t/0.45),3)':y=0[c];[c][2]overlay=x='-1300*pow(max(0,1-(t-0.12)/0.45),3)':y=0,fade=t=in:st=0:d=0.1:color=white,format=yuv420p,setsar=1[v];"+f'[3:a]{AF},volume=0.8[a]'
    run(f'out/{k}_0.mp4',inp+['-i','g/hit.wav'],fc,CD)
def rbody(s):
    n,k,ss,to=s[:4];D=round((to-ss)*30)/30;inp=['-ss',str(ss),'-t',str(D),'-i',f'src/{k}.mp4'];T=round(D*.42,2)
    fc='[0:v]fps=30,setsar=1,fade=t=in:st=0:d=0.15:color=white[x];'
    if n>1:
        inp+=['-i','g/tease.png'];fc+=f"[x][1]overlay=x=(W-w)/2:y='-120+158*min(1,(t-{T})/0.3)-158*max(0,min(1,(t-{T+5})/0.3))':enable='between(t,{T},{T+5.4})',format=yuv420p[v];"
    else:fc+='[x]format=yuv420p[v];'
    fc+=f'[0:a]{AF},loudnorm=I=-15:TP=-1.5:LRA=9,aresample=44100,afade=t=in:d=0.05,afade=t=out:st={D-.2:.2f}:d=0.2[a]'
    run(f'out/{k}_1.mp4',inp,fc,D)
def teaser():
    P=[('ig',0,4.15),('zoo',0,3.78),('cub',0,9.6)];inp=[];fc='';T=sum(p[2] for p in P)
    for i,(k,a,d) in enumerate(P):
        inp+=['-ss',str(a),'-t',str(d),'-i',f'src/{k}.mp4'];fc+=f'[{i}:v]fps=30,setsar=1,format=yuv420p[v{i}];[{i}:a]{AF},afade=t=in:d=0.02,afade=t=out:st={d-.06:.2f}:d=0.06[a{i}];'
    fc+=''.join(f'[v{i}][a{i}]' for i in range(3))+f"concat=3:v=1:a=1[q][w];[q][3]overlay=60:45:format=auto,format=yuv420p[v];[w]loudnorm=I=-15:TP=-1.5,aresample=44100[a]"
    run('out/a0.mp4',inp+['-i','g/top7.png'],fc,T)
def simple(o,src,ss,T,extra=''):
    run(o,['-ss',str(ss),'-t',str(T),'-i',src],f'[0:v]fps=30,scale=1920:1080,setsar=1,format=yuv420p[v];[0:a]{AF}{extra}[a]',T)
if __name__=='__main__':
    sound();strip('નંબર 1 હજી બાકી છે: ખોળામાં સિંહબાળ!','g/tease.png');strip('આ અઠવાડિયાના ટોપ 7 સમાચાર','g/top7.png')
    for s in ST:card(s)
    if 'cards' in sys.argv:sys.exit()
    teaser();simple('out/a1.mp4','/home/claude/repo/assets/brand/BharatSetu_RedIntro_16x9.mp4',0,4.3,',loudnorm=I=-15:TP=-1.5,aresample=44100')
    for s in ST:rcard(s);rbody(s)
    simple('out/z.mp4','src/chhata.mp4',125.5,5.3)
    L=['a0','a1']+[f'{s[1]}_{j}' for s in ST for j in(0,1)]+['z'];open('out/l.txt','w').write(''.join(f"file '{x}.mp4'\n" for x in L))
    O='1_YouTube_Long_Top7_Samachar_16x9.mp4';subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','out/l.txt','-c','copy','-movflags','+faststart',O],check=True);print('DONE')
