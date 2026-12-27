import subprocess,sys;sys.path.insert(0,'/home/claude/pub/tv')
import googly as g
from toon import *
import toon
from multiprocessing import Pool
RED=(196,18,34);GN=(18,138,66);NV=(22,42,96)
K=INK
def svg(body,vb=(0,0,1920,1080)):
    return Image.open(io.BytesIO(cairosvg.svg2png(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb[0]:.1f} {vb[1]:.1f} {vb[2]:.1f} {vb[3]:.1f}">{body}</svg>'.encode(),output_width=1920,output_height=1080))).convert('RGBA')
def steps(t):
    s='<defs><linearGradient id="q" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd98a"/><stop offset="1" stop-color="#fff6e0"/></linearGradient></defs><rect width="1920" height="1080" fill="url(#q)"/>'
    s+=''.join(f'<path d="M960 1080 L{960+2200*math.cos(a+t*.12):.0f} {1080-2200*math.sin(a+t*.12):.0f} L{960+2200*math.cos(a+.13+t*.12):.0f} {1080-2200*math.sin(a+.13+t*.12):.0f}Z" fill="#fff" opacity=".35"/>' for a in [i*.26 for i in range(-3,14)])
    for i,(x,h,c,d) in enumerate(((300,200,'#4aa3e8','#2f7fc0'),(800,380,'#f59a23','#c9740c'),(1300,580,'#2fae5f','#1c8545'))):
        p=ease((t-.3-i*1.5)/.45);y=1080-h*p;s+=f'<g stroke="{K}" stroke-width="7" stroke-linejoin="round"><path d="M{x} {y} h500 v{h+20} h-500Z" fill="{c}"/><path d="M{x} {y} h500 v34 h-500Z" fill="{d}"/></g>'
    return s
def ease(p):p=min(1,max(0,p));return 1-(1-p)**3
def home(t):
    s=f'<rect width="1920" height="1080" fill="#ffe3b8"/><path d="M0 0 H1920 V90 H0Z" fill="#b8672f"/>'+''.join(f'<path d="M{x} 0 V90" stroke="#8f4c1f" stroke-width="8"/>' for x in range(60,1920,150))
    s+=f'<path d="M0 800 H1920 V1080 H0Z" fill="#c98a55"/><path d="M0 800 H1920" stroke="{K}" stroke-width="7"/><path d="M0 700 H1920 V800 H0Z" fill="#c4392c"/>'+''.join(f'<path d="M{x} 780 l30 -56 l30 56Z" fill="#fff3dc"/><circle cx="{x+60}" cy="750" r="9" fill="#ffd23c"/>' for x in range(10,1920,90))
    s+=f'<g stroke="{K}" stroke-width="8"><rect x="760" y="260" width="300" height="260" fill="#8fd3ff"/><path d="M910 260 V520 M760 390 H1060" /><rect x="740" y="520" width="340" height="26" fill="#a9662f"/></g><circle cx="990" cy="320" r="26" fill="#ffe36a"/>'
    s+=f'<g stroke="{K}" stroke-width="7" stroke-linejoin="round"><path d="M700 900 V830 M1210 900 V830" stroke-width="22"/><path d="M700 900 V830 M1210 900 V830" stroke="#8a5a34" stroke-width="12"/><rect x="676" y="800" width="558" height="44" rx="14" fill="#a9662f"/><path d="M690 802 H1220 V776 Q955 756 690 776Z" fill="#f4f0e4"/></g>'
    s+=f'<path d="M1150 0 V{200}" stroke="{K}" stroke-width="6"/><path d="M1090 240 Q1150 150 1210 240Z" fill="#ffce28" stroke="{K}" stroke-width="6"/><ellipse cx="1150" cy="250" rx="90" ry="34" fill="#fff6b0" opacity=".6"/>'
    return s
def shaadi(t):
    s='<defs><linearGradient id="n" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b1f5e"/><stop offset="1" stop-color="#7b3f8f"/></linearGradient></defs><rect width="1920" height="1080" fill="url(#n)"/>'+''.join(f'<circle cx="{(i*397)%1920}" cy="{(i*173)%420}" r="{2+i%3}" fill="#fff" opacity="{.4+.5*abs(math.sin(t*2+i)):.2f}"/>' for i in range(60))
    s+='<path d="M0 820 H1920 V1080 H0Z" fill="#a34a2f"/>'
    s+=f'<g stroke="{K}" stroke-width="7" stroke-linejoin="round"><path d="M690 330 H1230 V820 H1196 V400 H724 V820 H690Z" fill="#e23a4e"/><path d="M650 340 Q960 170 1270 340 Q1220 400 1160 350 Q1110 410 1060 352 Q1010 412 960 352 Q910 412 860 352 Q810 410 760 350 Q700 400 650 340Z" fill="#ffb81c"/></g>'
    C=('#ff5b5b','#ffd23c','#5be38a','#6bc7ff')
    for r,(y0,d) in enumerate(((60,70),(130,90))):
        pts=[(x,y0+d*abs(math.sin(x/240*math.pi+r))) for x in range(0,1930,48)];s+='<path d="M'+' L'.join(f'{x} {y:.0f}' for x,y in pts)+'" stroke="#20143c" stroke-width="5" fill="none"/>'+''.join(f'<circle cx="{x}" cy="{y+12:.0f}" r="13" fill="{C[(i+r)%4]}" opacity="{1 if (i+int(t*4))%2 else .45}"/>' for i,(x,y) in enumerate(pts))
    for i in range(7):   # guests eating in a row
        x=660+i*105;b=math.sin(t*6+i*1.4)*6;c=('#2f6fd6','#2fae5f','#e8a51c','#c4392c','#8a4fc0','#1aa5a5','#d9548f')[i];s+=f'<g transform="translate({x},{848+b:.1f})"><path d="M-44 60 Q-50 -10 0 -14 Q50 -10 44 60Z" fill="{c}" stroke="{K}" stroke-width="6"/><circle cy="-50" r="36" fill="#d79a66" stroke="{K}" stroke-width="6"/><path d="M-36 -56 Q-30 -98 0 -96 Q30 -98 36 -56 Q0 -76 -36 -56Z" fill="#26170f" stroke="{K}" stroke-width="5"/><circle cx="-12" cy="-48" r="4.5" fill="{K}"/><circle cx="12" cy="-48" r="4.5" fill="{K}"/>{mouth(0,-32,9,.5+.5*math.sin(t*11+i))}</g>'
    s+=f'<path d="M590 912 H1360 L1390 960 H560Z" fill="#fff3dc" stroke="{K}" stroke-width="7" stroke-linejoin="round"/>'+''.join(f'<g transform="translate({660+i*105},934)"><ellipse rx="40" ry="13" fill="#5cab4a" stroke="{K}" stroke-width="4"/><circle cx="-14" cy="-6" r="10" fill="#ffce28" stroke="{K}" stroke-width="3"/><circle cx="12" cy="-6" r="9" fill="#e2703a" stroke="{K}" stroke-width="3"/></g>' for i in range(7))
    return s
def coins(t,n=26):
    s=''
    for i in range(n):
        x=560+(i*271)%860;y=(t*430+i*157)%1250-120;w=abs(math.cos(t*5+i))*30+4;s+=f'<ellipse cx="{x}" cy="{y:.0f}" rx="{w:.0f}" ry="30" fill="#ffce28" stroke="#a96b06" stroke-width="6"/>'+(f'<ellipse cx="{x}" cy="{y:.0f}" rx="{w*.6:.0f}" ry="18" fill="none" stroke="#d99a10" stroke-width="4"/>' if w>14 else '')
    return s
def bubble(txt,w,tail):   # white speech balloon; tail 'l' or 'r'
    ft=f(62);L=[''];
    for x in txt.split():
        if ft.getlength((L[-1]+' '+x).strip())<=w-90:L[-1]=(L[-1]+' '+x).strip()
        else:L.append(x)
    w=int(max(ft.getlength(l) for l in L))+100;h=len(L)*80+62;S=2;k=Image.new('RGBA',((w+20)*S,(h+90)*S),(0,0,0,0));d=ImageDraw.Draw(k);ink=(58,36,24);tx=130 if tail=='l' else w-130;e=-70 if tail=='l' else 70
    P=[(tx-34,h-8),(tx+34,h-8),(tx+e,h+72)];d.rounded_rectangle((6*S,6*S,(w+6)*S,(h+6)*S),44*S,fill='white',outline=ink,width=8*S);d.polygon([(a*S,b*S) for a,b in P],fill='white');d.line([(P[0][0]*S,(h+2)*S),(P[2][0]*S,P[2][1]*S),(P[1][0]*S,(h+2)*S)],fill=ink,width=8*S,joint='curve');k=k.resize((w+20,h+90),Image.LANCZOS);d=ImageDraw.Draw(k)
    for i,l in enumerate(L):d.text((w/2+6,44+38+i*80),l,font=ft,fill=NV,anchor='mm')
    return k
def cal(n):
    k=Image.new('RGBA',(330,350),(0,0,0,0));d=ImageDraw.Draw(k);d.rounded_rectangle((8,28,322,342),26,fill='white',outline=(58,36,24),width=8);d.rounded_rectangle((8,28,322,112),26,fill=RED,outline=(58,36,24),width=8);d.text((165,72),'મહિનો',font=f(50),fill='white',anchor='mm');d.text((165,232),str(n),font=f(170),fill=NV,anchor='mm')
    for x in(90,240):d.rounded_rectangle((x-9,6,x+9,52),8,fill=(90,90,100))
    return k
CAL=[cal(i) for i in range(1,13)]
def card(a,b,c):
    k=Image.new('RGBA',(560,190),(0,0,0,0));d=ImageDraw.Draw(k);d.rounded_rectangle((6,6,554,184),34,fill='white',outline=(58,36,24),width=8);d.text((280,62),a,font=f(48),fill=NV,anchor='mm');d.text((280,130),b,font=f(66),fill=c,anchor='mm');return k
def wa():
    k=Image.new('RGBA',(900,300),(0,0,0,0));d=ImageDraw.Draw(k);d.rounded_rectangle((6,6,894,294),50,fill=(22,150,78),outline=(255,255,255),width=10);d.text((450,82),'દલાલ પૈસા માંગે? WhatsApp કરો',font=f(50),fill='white',anchor='mm');d.rounded_rectangle((60,132,840,264),34,fill='white');d.text((450,200),'93263 58974',font=f(108),fill=(10,104,54),anchor='mm');return k
B=dict(b1=bubble('કાકા, હું જન્મી એટલે સરકાર મને પૈસા આપે?',760,'r'),b2=bubble('હા બેટા! પણ પપ્પા ફોર્મ ભરે તો!',640,'l'),b3=bubble('ફોર્મ ક્યાં સુધીમાં ભરવાનું?',620,'r'),b4=bubble('તારા જન્મના એક વર્ષમાં જ!',600,'l'),b5=bubble('લગ્નમાં હજાર માણસ જમાડતાં યાદ રહે, ને ફોર્મ ભરવાનું ભૂલી જાય!',820,'l'),b6=bubble('આજે જ પંચાયતમાં જઈને પૂછો!',640,'l'),
 h0=big('તમારા હકનું',RED,170),h1=big('₹1,10,000',GN,170),s1=big('₹4,000',NV,96),s2=big('₹6,000',(190,90,0),110),s3=big('₹1,00,000',GN,92),t1=big('પહેલું ધોરણ',NV,54,w=9),t2=big('નવમું ધોરણ',NV,54,w=9),t3=big('18 વર્ષે',NV,64,w=10),h4=big('1 વર્ષ ગયું, એટલે લાખ ગયા!',RED,84),c1=card('બંનેની ભેગી આવક','₹2 લાખ સુધી',GN),c2=card('પહેલાં ત્રણ સંતાનમાંથી','બધી દીકરીને',RED),wa=wa(),e=big('કાલે નવી સહાય સાથે!',RED,74))
def talk(t):return max(0,.55*abs(math.sin(t*10.5))+.35*math.sin(t*6.3))
SC=[('v1',5.2),('v2',4.6),('st',6.4),('hm',6.6),('sh',5.4),('pn',6.2),('en',4.2)];ST=[sum(d for _,d in SC[:i]) for i in range(len(SC))];D=sum(d for _,d in SC)
def put(im,n,x,y,t,a,z=1e9):
    if a<=t<z:pop(im,B[n] if isinstance(n,str) else n,x,y,(t-a)/.28)
def zoom(c,x,y):w=1920/c;h=1080/c;return(min(max(0,x-w/2),1920-w),min(max(0,y-h/2),1080-h),w,h)
def fr(i):
    T=i/25;j=max(q for q,s in enumerate(ST) if T>=s);n,d=SC[j];t=T-ST[j]
    if n=='v1':
        im=svg(scene(T)+kaka(420,1010,1.05,T,0,.1)+dikri(1500,1010,1.3,T,talk(t) if t>1.7 else 0));im.alpha_composite(SG,(730,492));put(im,'h0',960,170,t,.2,1.7);put(im,'b1',1060,220,t,1.7)
    elif n=='v2':
        z=zoom(1+.35*ease(t/.6),620,520);im=svg(scene(T)+coins(t)+kaka(420,1010,1.05,T,talk(t),ease(t*3))+dikri(1160,1010,1.0,T*1.8,.6));im.alpha_composite(SG,(730,492));im=im.crop((int(z[0]),int(z[1]),int(z[0]+z[2]),int(z[1]+z[3]))).resize((1920,1080),Image.BICUBIC);put(im,'h1',1200,170,t,.3);put(im,'b2',1110,430,t,1.9)
    elif n=='st':
        hop=[(.6,.2),(1.8,0),(3.3,1),(4.8,2)];P=[(150,1050,.8),(420,880,.9),(920,700,1.02),(1420,500,1.0)];k=0;u=1
        for q,a in enumerate((1.0,2.5,4.0)):
            if t>=a:k=q+1;u=min(1,(t-a)/.4)
        a=P[max(0,k-1)];b=P[k];x=a[0]+(b[0]-a[0])*u;y=a[1]+(b[1]-a[1])*u-170*math.sin(math.pi*u)*(k>0);im=svg(steps(t)+dikri(x+110,y,b[2]*.86,T,.5))
        for q,(s,l,x,y) in enumerate((('s1','t1',550,960),('s2','t2',1050,830),('s3','t3',1550,660))):put(im,s,x,y,t,.6+q*1.5);put(im,l,x,y+(76 if q<2 else 100),t,.75+q*1.5)
    elif n=='hm':
        im=svg(home(T)+kaka(420,1030,1.05,T,talk(t) if t>2.0 else 0,ease((t-2)*3))+dikri(1530,1030,1.28,T,talk(t) if t<1.8 else 0,0));put(im,'b3',1150,190,t,.2,2.0)
        if t>=2:
            m=int(min(11,(t-2.5)*5.2)) if t>2.5 else 0;put(im,'b4',900,150,t,2.0,4.7);put(im,CAL[m],930,440,t,2.3);
            for q in range(1,m+1):
                a=(t-2.5)-q/5.2
                if 0<a<.7:
                    k=CAL[q-1].rotate(-a*160,expand=True,resample=Image.BILINEAR).resize((230,240));im.alpha_composite(k,(int(930+a*640-115),max(0,int(400-a*420+a*a*700-120))))
            put(im,'h4',960,130,t,4.7)
    elif n=='sh':
        im=svg(shaadi(T)+kaka(330,1040,1.08,T,talk(t),.6+.4*math.sin(t*5))+dikri(1640,1040,1.2,T,0,0));put(im,'b5',930,215,t,.4)
    elif n=='pn':
        im=svg(scene(T)+kaka(420,1010,1.05,T,talk(t) if t<2.4 else 0,ease(t*3))+dikri(1500,1010,1.3,T,.4));im.alpha_composite(SG,(730,492));put(im,'b6',830,210,t,.2,2.6);put(im,'c1',620+80,190,t,2.7);put(im,'c2',1290,190,t,3.5)
    else:
        im=svg(scene(T)+f'<rect width="1920" height="1080" fill="#0c1a48" opacity="{.45*ease(t*3):.2f}"/>'+kaka(330,1030,1.05,T,.4,1)+dikri(1610,1030,1.25,T,.5));put(im,'h0',960,190,t,.1);put(im,'wa',960,480,t,.6);put(im,'e',960,760,t,1.5)
    im.alpha_composite(LG,(1920-LG.width-28,24))
    if t<.16 and j:im=Image.blend(im.convert('RGB'),Image.new('RGB',im.size,'white'),1-t/.16)
    return im.convert('RGB').tobytes()
if __name__=='__main__':
    if len(sys.argv)>1:
        for q,x in enumerate((3.5,8.4,14.8,20.5,26,31.8,37.5)):Image.frombytes('RGB',(1920,1080),fr(int(x*25))).resize((960,540)).save(f'l{q}.jpg')
        sys.exit()
    SR=g.SR;S=np.zeros((int(D*SR),2),'f4');w=g.pcm(g.Q+'win.mp3',0,None);k=int(D-13.45)
    a=D-13.45
    for z in range(4):
        at=a-z*12.4
        if at<-12.4:break
        x=g.ramp(w if z==0 else w[:int(12.7*SR)],.3 if at>0 else .01,.3);c=max(0,int(-at*SR));x=x[c:];at=max(0,at);i=int(at*SR);n=min(len(x),len(S)-i);S[i:i+n]+=x[:n]*.55
    for z,(s,(n,d)) in enumerate(zip(ST,SC)):
        g.put(S,g.whoosh(),max(0,s-.1),.9)
        for q in dict(v1=(.2,1.7),v2=(.3,1.9),st=(.6,2.1,3.6),hm=(.2,2,2.3,4.7),sh=(.4,),pn=(.2,2.7,3.5),en=(.1,.6,1.5))[n]:g.put(S,g.ding(980+90*(int(q*10)%5)),s+q,.8)
    S.astype('f4').tofile('l.raw');p=subprocess.Popen(['ffmpeg','-v','quiet','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','25','-i','-','-f','f32le','-ar',str(SR),'-ac','2','-i','l.raw','-vf','scale=1280:720','-af','loudnorm=I=-16:TP=-1.5','-c:v','libx264','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-ar','44100','-shortest','-movflags','+faststart','/home/claude/out/Tamara_Haknu_Lambo_Namuno.mp4'],stdin=subprocess.PIPE)
    with Pool(2) as q:
        for b in q.imap(fr,range(int(D*25)),6):p.stdin.write(b)
    p.stdin.close();print(p.wait(),D)
