"""Quiz "ગામડાંની ગુગલી" as slots of its own: question(...) about 35 s, answer(...) about 15 s.
The small picture shows silent clips of the day's stories; everything that must be read is also inside the middle 608 px."""
import subprocess,os,wave,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
R=os.environ.get('REPO','/home/claude/repo/');HERE=os.path.dirname(os.path.abspath(__file__))+'/';Q=HERE+'quiz/'
F=R+'tools/fonts/NotoGuj900.ttf';W,H=1920,1080;NW,NH=1258,708;NX=331;A,B,C=656,1264,960;T=708;SR=44100
RED=(196,18,34);DK=(140,0,16);Y=(255,206,40);NAVY=(18,36,84);ND=(8,18,48);GR=(38,38,46);WH=(255,255,255);GN=(18,138,66)
NAMES=os.environ.get('NAMES','1')=='1'   # 0: no winner can be shown yet, so nothing may promise one
f=lambda s:ImageFont.truetype(F,s)
def fit(t,s,w):
    while f(s).getlength(t)>w:s-=1
    return f(s)
def wrap(t,s,w):
    L=['']
    for x in t.split():
        if f(s).getlength((L[-1]+' '+x).strip())<=w:L[-1]=(L[-1]+' '+x).strip()
        else:L.append(x)
    return L
def grad(w,h,a,b):return Image.composite(Image.new('RGB',(w,h),b),Image.new('RGB',(w,h),a),Image.linear_gradient('L').resize((w,h)))
def rr(w,h,r):
    m=Image.new('L',(w*3,h*3));ImageDraw.Draw(m).rounded_rectangle((0,0,w*3-1,h*3-1),r*3,fill=255);return m.resize((w,h),Image.LANCZOS)
def layer(w,h):return Image.new('RGBA',(w,h),(0,0,0,0))
def box(im,x,y,w,h,r,a,b=None,sh=0):
    if sh:
        s=Image.new('L',(w+40,h+40));s.paste(rr(w,h,r),(20,20));s=s.filter(ImageFilter.GaussianBlur(9)).point(lambda v:int(v*.4));k=layer(w+40,h+40);k.putalpha(s);im.alpha_composite(k,(max(0,x-20),max(0,y-20+sh))) if im.mode=='RGBA' else im.paste((0,0,0),(x-20,y-20+sh),s)
    im.paste(grad(w,h,a,b or a),(x,y),rr(w,h,r))
def text(t,font,c,pad=14):
    b=font.getbbox(t,anchor='mm');w=int(b[2]-b[0])+2*pad;h=int(b[3]-b[1])+2*pad;k=layer(w,h);ImageDraw.Draw(k).text((pad-b[0],pad-b[1]),t,font=font,fill=c,anchor='mm');return k
def shell(l1='ગામડાંની',l2='ગુગલી',l3=None):
    l3=l3 or (('પહેલો','સાચો જવાબ','જીતે!') if NAMES else ('જવાબ','આવડે છે?','લખો!'))
    im=Image.new('RGB',(W,H));im.paste(grad(W,H,WH,(232,236,245)),(0,0));im.paste(grad(NX,H,RED,DK),(0,0));im.paste(grad(NX,H,NAVY,ND),(W-NX,0));d=ImageDraw.Draw(im);d.rectangle((NX,T,W-NX,T+7),fill=RED)
    c=NX//2;l=Image.open(R+'assets/brand/bharat_setu_logo.png').convert('RGBA');l=l.crop(l.getbbox());l.thumbnail((250,190));box(im,c-145,40,290,230,30,WH);im.paste(l,(c-l.width//2,155-l.height//2),l);d=ImageDraw.Draw(im)
    d.text((c,400),l1,font=fit(l1,74,300),fill=WH,anchor='mm');d.text((c,510),l2,font=fit(l2,122,290),fill=Y,anchor='mm');box(im,c-142,640,284,250,26,WH);d=ImageDraw.Draw(im)
    for i,t in enumerate(l3):d.text((c,700+i*68),t,font=fit(t,52,250),fill=RED,anchor='mm')
    return im
def title():
    k=layer(B-A,360);a=text('ગામડાંની',f(92),NAVY);b=text('ગુગલી',f(170),RED);k.alpha_composite(a,((B-A-a.width)//2,20));k.alpha_composite(b,((B-A-b.width)//2,128));return k
def qtext(q):
    w=B-A-16;s=54
    while len(wrap(q,s,w))>2:s-=1
    L=wrap(q,s,w);h=int(s*1.16);k=layer(B-A,150);d=ImageDraw.Draw(k)
    for i,l in enumerate(L):d.text(((B-A)/2,74+(i-(len(L)-1)/2)*h),l,font=f(s),fill=GR,anchor='mm')
    return k
OW,OH=(B-A-24)//2,88
def option(i,o,mode=0):
    """mode 0 plain, 1 right, 2 pale"""
    k=layer(OW+40,OH+44);box(k,20,20,OW,OH,18,GN if mode==1 else WH,(10,110,50) if mode==1 else (240,242,248),4);d=ImageDraw.Draw(k)
    if mode!=1:d.rounded_rectangle((20,20,20+OW-1,20+OH-1),18,outline=(205,210,224),width=2)
    box(k,29,30,66,68,14,WH if mode==1 else (172,176,188) if mode else RED,WH if mode==1 else (152,156,170) if mode else DK);d=ImageDraw.Draw(k);d.text((62,67),str(i+1),font=f(48),fill=GN if mode==1 else WH,anchor='mm');d.text((108,67),o,font=fit(o,44,OW-100),fill=WH if mode==1 else (150,154,166) if mode else NAVY,anchor='lm');return k
def opos(i):return A+6+(i%2)*(OW+12)-20,T+158+(i//2)*(OH+14)-20
def chat():
    k=layer(NX,700);d=ImageDraw.Draw(k);c=NX//2;d.text((c,120),'કોમેન્ટ',font=fit('કોમેન્ટ',84,290),fill=Y,anchor='mm');d.text((c,215),'કરો',font=f(84),fill=Y,anchor='mm')
    for i,t in enumerate(('જવાબ નંબર','પૂરું નામ','ગામનું નામ')):
        y=310+i*130;box(k,c-146,y,292,104,20,WH);d=ImageDraw.Draw(k);d.text((c,y+56),t,font=fit(t,52,264),fill=NAVY,anchor='mm')
    return k
def listen():
    k=layer(NX,700);d=ImageDraw.Draw(k);c=NX//2;d.text((c,250),'સવાલ',font=f(100),fill=Y,anchor='mm')
    for i,t in enumerate(('ધ્યાનથી','સાંભળો!')):d.text((c,370+i*84),t,font=f(64),fill=WH,anchor='mm')
    return k
def dial(n,p):
    s=3;k=layer(230*s,230*s);d=ImageDraw.Draw(k);d.ellipse((5*s,5*s,225*s,225*s),fill=(255,255,255,60));d.pieslice((5*s,5*s,225*s,225*s),-90,-90+360*p,fill=Y);d.ellipse((22*s,22*s,208*s,208*s),fill=RED);k=k.resize((230,230),Image.LANCZOS);ImageDraw.Draw(k).text((115,121),str(n),font=f(110),fill=WH,anchor='mm');return k
def small(n):   # the same countdown for an upright phone, above the question
    k=layer(130,96);box(k,5,6,120,84,42,NAVY);ImageDraw.Draw(k).text((65,51),str(n),font=f(58),fill=Y,anchor='mm');return k
# ---- sound
def pcm(p,ss=0,to=None,af='anull'):
    c=['ffmpeg','-v','error','-ss',str(ss)]+(['-to',str(to)] if to else [])+['-i',p,'-af',af,'-ac','2','-ar',str(SR),'-f','s16le','-'];return np.frombuffer(subprocess.run(c,capture_output=True,check=True).stdout,'<i2').reshape(-1,2).astype('f4')/32768
VC='highpass=f=80,equalizer=f=250:t=q:w=1:g=-2.5,equalizer=f=3200:t=q:w=1:g=3,equalizer=f=9000:t=q:w=1:g=1.5,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2,volume=1.15'
def put(b,x,t,g=1.):
    i=int(t*SR);n=min(len(x),len(b)-i);b[i:i+n]+=x[:n]*g
def ramp(x,a,z):
    x=x.copy();n=int(a*SR);x[:n]*=np.linspace(0,1,n)[:,None];n=int(z*SR);x[-n:]*=np.linspace(1,0,n)[:,None];return x
def duck(D,spans,hi,lo):
    e=np.full(int(D*SR),hi,'f4')
    for a,b in spans:e[int(max(0,a-.15)*SR):int((b+.15)*SR)]=lo
    k=int(.12*SR);c=np.cumsum(np.r_[np.zeros(k),e,np.full(k,e[-1])]);e=((c[k:]-c[:-k])/k)[:int(D*SR)];e[:k]=hi;return e[:,None]
def ding(hz=1320):
    t=np.arange(int(.7*SR))/SR;x=(np.sin(2*np.pi*hz*t)+.4*np.sin(2*np.pi*hz*2*t))*np.exp(-t*7)*.22;return np.stack([x,x],1).astype('f4')
def whoosh():
    r=np.random.default_rng(3).standard_normal(int(.35*SR));k=np.ones(12)/12;r=np.convolve(r,k,'same')*np.sin(np.linspace(0,np.pi,len(r)))**2*.5;return np.stack([r,r],1).astype('f4')
ENC=['-c:v','libx264','-preset','veryfast','-b:v','3600k','-maxrate','4000k','-bufsize','7000k','-profile:v','high','-level','4.1','-pix_fmt','yuv420p','-r','30','-g','60','-keyint_min','60','-sc_threshold','0','-bf','2','-c:a','aac','-b:a','128k','-ar','44100','-ac','2']
# ---- picture
def clips(cl,D):
    n=len(cl);each=D/n;c=['ffmpeg','-v','error']
    for p,s in cl:c+=['-ss',f'{s:.2f}','-t',f'{each+.2:.2f}','-i',p]
    fc=''.join(f'[{i}:v]fps=30,scale={NW}:{NH}:flags=bilinear,setsar=1,trim=duration={each:.3f},setpts=PTS-STARTPTS,fade=t=in:st=0:d=0.2:color=white[c{i}];' for i in range(n))+''.join(f'[c{i}]' for i in range(n))+f'concat=n={n}:v=1[v]'
    return subprocess.Popen(c+['-filter_complex',fc,'-map','[v]','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
def blend(fr,k,x,y,al=1.):
    """k: premade (rgb,alpha) of a layer"""
    rgb,a=k;h,w=a.shape[:2];x0,y0=max(0,x),max(0,y);x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0 or al<=0:return
    s=(slice(y0-y,y1-y),slice(x0-x,x1-x));m=a[s].astype('u2')
    if al<1:m=(m*al).astype('u2')
    d=fr[y0:y1,x0:x1];d[:]=((rgb[s].astype('u2')*m+d.astype('u2')*(255-m))//255).astype('u1')
def pre(k):
    z=np.asarray(k.convert('RGBA'));return z[...,:3].copy(),z[...,3:].copy()
def ease(p):p=min(1,max(0,p));return 1-(1-p)**3
def render(D,cl,snd,draw,out,sh=()):
    b=np.tanh(snd*1.05);wv=out+'.wav';w=wave.open(wv,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(b,-.98,.98)*32767).astype('<i2').tobytes());w.close()
    src=clips(cl,D+.3);base=np.asarray(shell(*sh)).copy();N=int(D*30)
    e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i',wv,'-map','0:v','-map','1:a','-af','loudnorm=I=-15:TP=-1.5:LRA=9','-t',f'{D:.3f}']+ENC+['-muxdelay','0','-muxpreload','0','-f','mpegts',out+'.tmp'],stdin=subprocess.PIPE);last=None
    for n in range(N):
        r=src.stdout.read(NW*NH*3);last=np.frombuffer(r,'u1').reshape(NH,NW,3) if len(r)==NW*NH*3 else last;fr=base.copy();fr[:NH,NX:NX+NW]=last;draw(fr,n/30);e.stdin.write(fr.tobytes())
    e.stdin.close()
    if e.wait():raise RuntimeError('encode')
    src.kill();os.remove(wv);os.replace(out+'.tmp',out)
def question(q,o,v,cl,out):
    """v=dict(f=voice file, q=(start,end), o=[start of each option], oe=end of the last)"""
    t0=5.0 if NAMES else 2.7;qs=t0-v['q'][0];ot=[qs+x for x in v['o']];oe=qs+v['oe'];ch=oe+.55;ce=ch+(9.3 if NAMES else 6.1);cd=ce-1.2;D=round((cd+10+1.1)*30)/30
    S=np.zeros((int(D*SR),2),'f4');M=Q+'suspense.mp3';cut=D-1.1-10.2   # the music's last ten seconds end on its hit at 43.4
    m=np.zeros_like(S);put(m,ramp(pcm(M,0,cut+.4),.01,.4),0);put(m,ramp(pcm(M,33.2,44.6),.4,.35),cut);sp=[(.7,t0-.3),(t0,oe),(ch,ce)];S+=m*duck(D,sp,.95,.34)
    c=Q+'common.mp3';put(S,pcm(c,0,4.4 if NAMES else 1.6,VC),.6 if NAMES else .4);put(S,pcm(v['f'],v['q'][0],v['oe']+.1,VC),t0);put(S,pcm(Q+'ask.mp3',0,None if NAMES else 6.12,VC),ch)
    put(S,whoosh(),t0-.35,.8)
    for i,x in enumerate(ot):put(S,ding(1050+130*i),x-.12)
    ti=pre(title());qt=pre(qtext(q));op=[pre(option(i,x)) for i,x in enumerate(o)];ck=pre(chat());ls=pre(listen());dl={};sm={}
    def draw(fr,t):
        a=ease(t/.45)*(1-ease((t-t0+.45)/.35));z=int((1-ease(t/.45))*120);blend(fr,ti,A,T+10+z,a)
        a=ease((t-t0+.15)/.35);blend(fr,qt,A,T+8+int((1-a)*40),a)
        for i,x in enumerate(ot):
            a=ease((t-x+.12)/.3);px,py=opos(i);blend(fr,op[i],px+int((1-a)*(-60 if i%2==0 else 60)),py,a)
        a=ease(t/.4)*(1-ease((t-ch+.45)/.3));blend(fr,ls,W-NX,0,a);a=ease((t-ch+.2)/.4);blend(fr,ck,W-NX+int((1-a)*NX),0,a)
        if t>=cd:
            r=max(0,10-(t-cd));n=int(np.ceil(r));p=r/10;k=(n,int(p*100))
            if k not in dl:dl[k]=pre(dial(*[n,p]))
            blend(fr,dl[k],W-NX//2-115,735)
            if n not in sm:sm[n]=pre(small(n))
            blend(fr,sm[n],C-65,16)
    render(D,cl,S,draw,out);return D
def answer(o,ans,v,cl,out,name=None,gam=None,nv=None,none=False,last=False,silent=0):
    """nv: voice file with the winner's name; none: nobody answered"""
    nv=Q+f'silent{silent}.mp3' if silent else nv;t1=3.7;S0=pcm(v['f'],v['a'][0],v['a'][1],VC);la=len(S0)/SR;t2=t1+.35+la+.45;X=pcm(nv,0,None,VC) if nv else pcm(Q+'nobody.mp3',0,4.42 if last else None,VC) if none else np.zeros((1,2),'f4');lx=len(X)/SR;D=round(max(t2+lx+2.2,t1+9)*30)/30
    S=np.zeros((int(D*SR),2),'f4');put(S,ramp(pcm(Q+'suspense.mp3',24,24+t1+.15),.05,.12),0,.45);w=pcm(Q+'win.mp3',0,D-t1);w=ramp(w,.005,min(1.2,len(w)/SR/3));m=np.zeros_like(S);put(m,w,t1);S+=m*duck(D,[(t1+.35,t1+.35+la),(t2,t2+lx)],.9,.36)
    put(S,pcm(Q+'common.mp3',15.3,18.3 if NAMES else 16.62,VC),.5);put(S,S0,t1+.35);put(S,X,t2)
    ti=pre(title());op=[[pre(option(i,x,0)),pre(option(i,x,1 if i==ans else 2))] for i,x in enumerate(o)];hd=pre(qtext('કોણ નીકળ્યું ગામનું ચતુર?' if NAMES else 'તમે શું જવાબ આપ્યો હતો?'));ok=pre(qtext('સાચો જવાબ'))
    k=layer(B-A,350);t=f'સાચો જવાબ: {ans+1}) {o[ans]}';box(k,20,12,B-A-40,72,34,GN,(10,110,50));d=ImageDraw.Draw(k);c=(B-A)/2;d.text((c,51),t,font=fit(t,46,520),fill=WH,anchor='mm')
    if name:d.text((c,122),'પહેલો સાચો જવાબ આપનાર',font=f(40),fill=GR,anchor='mm');d.text((c,202 if gam else 235),name,font=fit(name,88 if gam else 104,B-A-20),fill=RED,anchor='mm')
    if name and gam:box(k,int(c)-180,268,360,72,36,NAVY);ImageDraw.Draw(k).text((c,307),gam,font=fit(gam,52,320),fill=Y,anchor='mm')
    if not name:
        for i,l in enumerate((('શરમાઈ ગયા?','કોમેન્ટ કરો, નામ ચમકાવો!'),('લખ્યું કેમ નહીં?','આગલી વાર ઝડપ રાખજો!'))[silent-1] if silent else ('આખું ગામ સૂઈ ગયું?','કાલે ફરી મળીશું!' if last else 'આગલો સવાલ પકડો!') if none else ('તમારો સાચો પડ્યો?','નવા સવાલ આવતી કાલે' if last else 'આગલો સવાલ કલાક પછી')):d.text((c,165+i*88),l,font=fit(l,62,B-A-20),fill=(RED,NAVY)[i],anchor='mm')
    wn=pre(k);s=layer(NX,700);d=ImageDraw.Draw(s);c=NX//2;h='અભિનંદન!' if name else 'સાચો જવાબ';d.text((c,300),h,font=fit(h,90,270),fill=Y,anchor='mm')
    for i,l in enumerate(('નવા સવાલ','આવતી કાલે','ફરી મળીશું') if last else ('આગલો','સવાલ','કલાક પછી')):d.text((c,450+i*74),l,font=f(52),fill=WH,anchor='mm')
    sd=pre(s);s=layer(NX,700);d=ImageDraw.Draw(s)
    for i,l in enumerate(('દસ મિનિટ','પૂરી!')):d.text((c,290+i*110),l,font=fit(l,84,270),fill=(WH,Y)[i],anchor='mm')
    s0=pre(s);rng=np.random.default_rng(5);P=[(rng.integers(NX,W-NX),rng.random()*1.2,rng.integers(180,420),rng.integers(8,17),[(255,206,40),(196,18,34),(18,138,66),(255,255,255),(40,90,200)][rng.integers(5)],rng.random()*6) for _ in range(150)]
    def draw(fr,t):
        out_=ease((t-t2+.25)/.3)
        a=1-out_;blend(fr,hd if t<t1 else ok,A,T+8,a)
        for i in range(4):px,py=opos(i);blend(fr,op[i][t>=t1+.2],px,py,a*ease(t/.3))
        blend(fr,s0,W-NX,0,ease(t/.3)*(1-ease((t-t1+.3)/.3)));blend(fr,wn,A,T+14+int((1-out_)*60),out_);z=ease((t-t1)/.4);blend(fr,sd,W-NX+int((1-z)*NX),0,z)
        if t>t1 and name:
            u=t-t1
            for x,d0,v0,sz,col,ph in P:
                y=int(-20+(u-d0)*v0);xx=int(x+22*np.sin(ph+u*3));h=max(3,int(sz*abs(np.sin(ph+u*5))))
                if 0<=y<NH-20 and NX<=xx<W-NX-20:fr[y:y+h,xx:xx+sz]=col
    render(D,cl,S,draw,out);return D

def beat(kind,L):
    """one short thought, large: n navy, r red, y red box, w WhatsApp card, b subscribe button"""
    k=layer(B-A,352);c=(B-A)/2
    if kind=='w':
        box(k,8,20,B-A-16,312,34,(22,160,84),(10,104,54),5);d=ImageDraw.Draw(k);d.text((c,98),'WhatsApp કરો',font=fit('WhatsApp કરો',74,B-A-70),fill=WH,anchor='mm');box(k,26,164,B-A-52,140,26,WH);ImageDraw.Draw(k).text((c,238),L[0],font=fit(L[0],104,B-A-84),fill=(10,104,54),anchor='mm');return k
    if kind=='b':
        d=ImageDraw.Draw(k);d.text((c,82),L[0],font=fit(L[0],84,B-A-20),fill=NAVY,anchor='mm');box(k,20,160,B-A-40,150,75,RED,DK,6);ImageDraw.Draw(k).text((c,240),L[1],font=fit(L[1],92,B-A-90),fill=WH,anchor='mm');return k
    if kind=='y':box(k,8,14,B-A-16,324,34,RED,DK,5)
    n=len(L);s=[136,122,92][n-1]
    while any(f(s).getlength(l)>B-A-(60 if kind=='y' else 16) for l in L):s-=2
    h=s*1.2;d=ImageDraw.Draw(k)
    for i,l in enumerate(L):d.text((c,182+(i-(n-1)/2)*h),l,font=f(s),fill={'n':NAVY,'r':RED}.get(kind,Y if i==n-1 else WH) if kind!='n' or i<n-1 or n==1 else RED,anchor='mm')
    return k
def promo(seg,beats,left,right,cl,out,tag=False,music='win'):
    """seg=(start,end) in vaato.mp3; beats=[(second in vaato, kind, lines)]; tag: the call of the quiz closes it"""
    v0=.55;L=seg[1]-seg[0];e=v0+L;tl=4.4 if NAMES else 1.6;D=round((e+(tl+.9 if tag else 1.25))*30)/30;S=np.zeros((int(D*SR),2),'f4')
    m=pcm(Q+'win.mp3',0,None);k=int(max(0,13.45-D)*SR);m=m[k:]   # the dhol tune ends together with the picture
    if len(m)<len(S)-SR*2:   # longer than the tune: its first bars twice
        a=int((D-13.45)*SR);x=pcm(Q+'win.mp3',0,D-13.45+.3);z=np.zeros_like(S);put(z,ramp(x,.005,.3),0);put(z,ramp(m,.3,.3),a/SR);m=z
    M=np.zeros_like(S);put(M,ramp(m[:len(S)],.01,.25),0);sp=[(v0,e)]+([(e+.25,e+.25+tl)] if tag else []);S+=M*duck(D,sp,.8,.27)
    put(S,pcm(Q+'vaato.mp3',seg[0],seg[1],VC),v0)
    if tag:put(S,pcm(Q+'common.mp3',0,tl,VC),e+.25)
    bs=[(max(0,t-seg[0]+v0-.12),pre(beat(k,l)),k) for t,k,l in beats]
    if tag:bs.append((e+.2,pre(title()),'t'))
    for i,(t,_,k) in enumerate(bs):put(S,whoosh(),max(0,t-.12),.7);put(S,ding(990+110*i),t+.05,.8)
    s=layer(NX,1080);d=ImageDraw.Draw(s);c=NX//2;q=len(right);y=540-(q-1)*52
    for i,l in enumerate(right):d.text((c,y+i*104),l,font=fit(l,92,292),fill=Y if i%2 else WH,anchor='mm')
    sd=pre(s)
    def draw(fr,t):
        z=ease((t-.1)/.4);blend(fr,sd,W-NX+int((1-z)*NX),0,z);i=max([j for j,b in enumerate(bs) if t>=b[0]] or [0]);t0,(rgb,al),k=bs[i];u=t-t0;p=ease(u/.22);x=A;yy=T+14+int((1-p)*70)
        if k in 'bw' and u>.4:yy+=int(6*np.sin((u-.4)*7))
        blend(fr,(rgb,al),x,yy,p)
    render(D,cl,S,draw,out,left);return D
P=dict(
 vaat1=((0,11.5),[(1.29,'n',['પહેલાં','એક વાત!']),(2.815,'r',['રોડ','તૂટેલો છે?']),(4.93,'n',['પાણી','નથી આવતું?']),(6.06,'r',['કોઈ સાંભળતું','નથી?']),(7.37,'w',['93263 58974'])],('તમારા','ગામની',('વાત','ભારત સેતુ','પર!')),('ગામની','સમસ્યા','અમને','મોકલો'),False),
 vaat2=((12.6,21.35),[(12.73,'n',['ગામના','ખબર કાકા']),(14.0,'r',['પણ બધું','નથી કહેતા!']),(15.53,'n',['અમે','કહીએ છીએ!']),(16.78,'b',['ભારત સેતુને','સબ્સ્ક્રાઇબ કરો']),(19.68,'y',['જવાબ હમણાં જ','આવે છે!'])],(),('જવાબ','આવે છે','જોતા','રહો'),False),
 vaat3=((22.45,29.85),[(22.6,'n',['આ વખતે','રહી ગયા?']),(23.95,'r',['ચિંતા નહીં!']),(24.91,'y',['આગલો સવાલ','કલાક પછી']),(27.5,'n',['આ વખતે નામ','તમારું?'])],(),('આગલો','સવાલ','કલાક','પછી'),False),
 vaat4=((30.65,37.146),[(30.82,'y',['આગલો સવાલ','થોડી વારમાં!']),(33.85,'n',['ભાઈબંધને','બોલાવી લો!']),(35.4,'r',['કહેતા નહીં','કે રહી ગયા!'])],(),('આગલો','સવાલ','થોડી','વારમાં'),True))
if not NAMES:P['vaat3']=((22.45,27.4),P['vaat3'][1][:3],*P['vaat3'][2:])
def talk(k,cl,out):s,b,l,r,t=P[k];return promo(s,b,l,r,cl,out,t)
