import sys,os
R0=open('/home/claude/xmas/render2.py').read()
os.chdir('/home/claude/xmas');_a=sys.argv;src=R0.split("def frame(t):")[0]
src=src.replace("names=['1_star','2_nativity','3_church','4_santa','5_tree'];C=[0,3.3,7.6,13.0,18.9,26.5]","names=['5_tree'];C=[0,1]")
i=src.index("# camera keys");j=src.index("gx,gy=np.meshgrid");src=src[:i]+src[j:]
i=src.index("NG,HB=");j=src.index("xs=np.arange(W");src=src[:i]+"NG,HB='NotoGuj900.ttf','Hind700.ttf'\n"+src[j:]
i=src.index("# end card\n");j=src.index("def btn()");src=src[:i]+src[j:]
exec(src);os.chdir('/home/claude/song')
BT=btn();DUR=51.4;BEAT=60/152
G={}
for n in ['gir','somnath','sou','ahmedabad','surat','rajkot','kutch','church','garba']:
    im=cv2.imread(n+'_p.png')[:,:,::-1].copy();G[n]=(im,np.load(n+'_d.npy'))
cap=subprocess.run(['ffmpeg','-v','error','-i','garba.mp4','-vf','scale=1080:1920:flags=lanczos,unsharp=5:5:0.5','-f','rawvideo','-pix_fmt','rgb24','garba.raw','-y']) if not os.path.exists('garba.raw') else 0
GV=np.memmap('garba.raw','u1','r').reshape(-1,H,W,3);SN=np.load('santa.npy',mmap_mode='r')
GFPS=24
# scene: start, image, (cx,cy,z) from, to, big, small
SC=[(3.9,'gir',(.42,.40,1.45),(.50,.45,1.12),'સાન્તા નીકળ્યા','ગુજરાતની સફરે!'),
 (9.0,'ahmedabad',(.5,.4,1.25),(.5,.4,1.33),'',''),(9.79,'surat',(.5,.35,1.2),(.5,.35,1.28),'',''),(10.58,'kutch',(.5,.38,1.2),(.5,.38,1.28),'',''),(11.37,'church',(.5,.48,1.2),(.5,.48,1.28),'',''),
 (12.16,'gir',(.72,.52,1.75),(.56,.48,1.18),'ગીરનો સાવજ','કેમ છો, સાન્તા?'),
 (14.5,'somnath',(.62,.42,1.22),(.5,.5,1.03),'સોમનાથ','જિલ્લો ગીર સોમનાથ'),
 (18.7,'sou',(.56,.47,1.12),(.51,.495,1.015),'સ્ટેચ્યૂ ઓફ યુનિટી','એકતાનગર, જિલ્લો નર્મદા'),
 (21.65,'ahmedabad',(.40,.52,1.5),(.5,.47,1.06),'અમદાવાદ','પોળની પતંગબાજી'),
 (25.2,'GV',0,0,'વડોદરા','ગરબાની રમઝટ'),
 (28.4,'surat',(.45,.28,1.6),(.5,.42,1.10),'સુરત','ગરમાગરમ ખાવસા'),
 (32.05,'rajkot',(.48,.32,1.55),(.5,.44,1.08),'રાજકોટ','તીખા તમતમતા ઘૂઘરા'),
 (35.5,'kutch',(.46,.30,1.5),(.5,.46,1.06),'કચ્છ','ધોળા રણની મોજ'),
 (38.45,'church',(.46,.52,1.6),(.55,.45,1.13),'મેરી ક્રિસમસ','કેમ છો, ગુજરાત!')]
END=45.75
ends=[s[0] for s in SC[1:]]+[END]
def card(big,small):
    b=font(NG,104);s=font(HB,54);d=ImageDraw.Draw(Image.new('L',(9,9)));z=104
    while d.textlength(big,font=b)>820:z-=2;b=font(NG,z)
    w=int(max(d.textlength(big,font=b),d.textlength(small,font=s)))+110;I=Image.new('RGBA',(w+60,280));q=np.zeros((280,w+60),'u1');q[36:246,30:w+30]=255;q=cv2.GaussianBlur(q,(0,0),12)
    k=np.zeros((280,w+60,4),'u1');k[:,:,3]=q*.55;I=Image.fromarray(k);d=ImageDraw.Draw(I);d.rounded_rectangle((30,26,w+30,236),26,fill=(255,255,255,250));d.rounded_rectangle((30,26,52,236),11,fill=(214,12,20,255));d.rectangle((42,26,52,236),fill=(214,12,20,255))
    d.text((41+w/2,100),big,font=b,fill=(210,10,18,255),anchor='mm');d.text((41+w/2,192),small,font=s,fill=(60,62,72,255),anchor='mm');return I
CARD=[card(s[4],s[5]) if s[4] else None for s in SC]
def still(n,t,u,a,b,ph):
    im,d=G[n];e=1-(1-u)**2.2;cx,cy=[a[k]+(b[k]-a[k])*e for k in(0,1)];z=math.exp(math.log(a[2])+(math.log(b[2])-math.log(a[2]))*e)
    bp=(t+15.4-19.4)/BEAT;pulse=math.exp(-(bp%1)*4.2);z*=1+.013*pulse
    h=.5/z;cx=min(max(cx,h),1-h);cy=min(max(cy,h),1-h)
    U=cx-h+gx/z;V=cy-h+gy/z;D=cv2.remap(d,U*288-.5,V*512-.5,1,borderMode=cv2.BORDER_REPLICATE)-.35
    sway=.0085*math.sin(math.pi*bp)+.010*math.sin(ph*1.1);mu=U-D*sway;mv=V+D*.006*pulse-(V-.5)*D*.03*(u-.5)
    mu=cv2.resize(mu*1152-.5,(W,H),interpolation=1).astype('f4');mv=cv2.resize(mv*2048-.5,(W,H),interpolation=1).astype('f4')
    return cv2.remap(im,mu,mv,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101)
low=np.clip((np.arange(H)-1250)/420,0,1)*.42;LOW=np.repeat(((1-low)*255).astype('u1')[:,None],W,1);LOW=cv2.merge([LOW]*3)
CF=np.random.default_rng(11);cf=np.stack([CF.random(90),CF.random(90),CF.random(90),CF.random(90)*6.28],1);CC=[(255,205,60),(230,30,40),(40,160,80),(255,255,255),(30,90,220),(255,120,30)]
def confetti(img,t,k=1.):
    for i,(a,b,z,p) in enumerate(cf):
        y=((b+t*(.10+.12*z))%1.1-.05)*H;x=((a+.03*math.sin(t*1.6+p))%1)*W;s=7+11*z;c=abs(math.cos(t*5+p))*s+2;an=t*2.5+p
        dx,dy=math.cos(an),math.sin(an);pts=np.array([(x+dx*s-dy*c*.5,y+dy*s+dx*c*.5),(x-dx*s-dy*c*.5,y-dy*s+dx*c*.5),(x-dx*s+dy*c*.5,y-dy*s-dx*c*.5),(x+dx*s+dy*c*.5,y+dy*s-dx*c*.5)])
        cv2.fillConvexPoly(img,np.round(pts*8).astype('i4'),CC[i%6],cv2.LINE_AA,3)
def santa(img,t,cx,foot,h):
    f=SN[int(t*30)%len(SN)];w=int(f.shape[1]*h/f.shape[0]);q=cv2.resize(np.ascontiguousarray(f),(w,h),interpolation=cv2.INTER_AREA).astype('f4');x=int(cx-w/2);y=foot-h
    cv2.ellipse
    sh=np.zeros((H//4,W//4),'u1');cv2.ellipse(sh,(int(cx/4),foot//4-4),(int(h*.085),int(h*.016)),0,0,360,170,-1,cv2.LINE_AA);sh=cv2.resize(cv2.GaussianBlur(sh,(0,0),5),(W,H));r=img[foot-120:foot+90];r[:]=(r*(1-sh[foot-120:foot+90,:,None]/255.)).astype('u1')
    r=img[y:y+h,x:x+w];r[:]=(q[:,:,:3]+r*(1-q[:,:,3:]/255)).clip(0,255).astype('u1')
TB=cv2.GaussianBlur(cv2.resize(G['church'][0],(W,H),interpolation=cv2.INTER_AREA),(0,0),13);TB=(TB*.72).astype('u1')
mp=np.array(Image.open(R+'assets/graphics/gujarat_map_navy.png').resize((1000,802),Image.LANCZOS))[:,:,3];MA=np.zeros((H,W),'u1');MA[330:1132,40:1040]=mp
edge=cv2.morphologyEx(MA,cv2.MORPH_GRADIENT,np.ones((7,7)));MG=cv2.GaussianBlur(edge,(0,0),16)
T1=text([('કેમ છો,',NG,120,1370,'w'),('ક્રિસમસ!',NG,176,1525,'g')])
E1=text([('નાતાલની હાર્દિક શુભકામનાઓ',NG,84,1010,'g'),('MERRY CHRISTMAS',HB,60,1115,'w')]);E3=text([('જાહેરાત માટે સંપર્ક કરો',HB,46,1455,'w'),('9326358974',HB,76,1535,'g')])
EBG=(cv2.GaussianBlur(TB,(0,0),8)*.62).astype('u1')
def frame(t):
    if t<SC[0][0]:
        img=TB.copy();p=.85+.15*math.sin(t*5);f=MA[:,:,None]/255.;img=(img*(1-.62*f)+np.array([150,12,20])*.62*f)
        img=(img+edge[:,:,None]*np.array([1,.82,.38])*.9+MG[:,:,None]*np.array([1,.7,.25])*.8*p).clip(0,255).astype('u1')
        img=cv2.multiply(img,LOW,scale=1/255);confetti(img,t);k=min(1,t/.35);santa(img,t,540,int(1265+240*(1-k)**3),850);puttext(img,T1,-.55,SC[0][0]+9,t)
    elif t<END:
        i=max(j for j in range(len(SC)) if t>=SC[j][0]);t0,n,a,b=SC[i][:4];t1=ends[i];u=(t-t0)/(t1-t0)
        if n=='GV':
            k=min(int(round((t-t0)*30)),len(GV)-1);img=np.array(GV[k])
        else:img=still(n,t,u,a,b,t-t0)
        if CARD[i]is not None:
            img=cv2.multiply(img,LOW,scale=1/255)
        if n in('church','gir','GV') and (i in(0,13) or n=='GV'):confetti(img,t)
        if n in('kutch','somnath','rajkot','surat','sou'):snow(img,t,.45)
        if CARD[i]is not None and t>t0+.12:
            v=min(1,(t-t0-.12)/.38);s=1+2.2*(v-1)**3+1.2*(v-1)**2 if v<1 else 1;s=max(.05,s);c=CARD[i];c=c.resize((max(2,int(c.width*s)),max(2,int(c.height*s))),Image.LANCZOS) if s!=1 else c
            blend(img,c,max(0,(W-c.width)//2),(1715 if n=='sou' else 1530)-c.height//2,min(1,v*1.6)*min(1,(t1-t)/.12+.01))
    else:
        u=t-END;M=cv2.getRotationMatrix2D((W/2,H/2),0,1+.02*u);img=cv2.warpAffine(EBG,M,(W,H));confetti(img,t);putbug(img,BB,t,(W-880)//2+8,215,min(1,u/.4))
        puttext(img,E1,END+.3,99,t)
        if u>1.1:
            k=1+.025*math.sin((u-1.1)*5);bb=BT.resize((int(800*k),int(124*k)),Image.LANCZOS);blend(img,bb,(W-bb.width)//2,1290-bb.height//2,min(1,(u-1.1)/.3))
        puttext(img,E3,END+1.5,99,t)
    fl=0
    for c in [s[0] for s in SC]+[END]:
        if c<=t<c+.17:fl=max(fl,.62*(1-(t-c)/.17))
    if fl:img=cv2.addWeighted(img,1-fl,np.full_like(img,(255,244,214)) if 0 else np.broadcast_to(np.array([255,244,214],'u1'),img.shape).copy(),fl,0)
    if t<END:putbug(img,BS,t,W-330-12,112)
    if t>DUR-.35:img=(img*max(0,(DUR-t)/.35)).astype('u1')
    return img
if sys.argv[1]=='s':
    ts=[float(x) for x in sys.argv[2:]];cv2.imwrite('v.jpg',np.vstack([np.hstack([cv2.resize(frame(t),(330,587),interpolation=cv2.INTER_AREA) for t in ts[k:k+6]]) for k in range(0,len(ts),6)])[:,:,::-1],[1,88])
else:
    a,b=int(sys.argv[2]),int(sys.argv[3]);p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-threads','1',sys.argv[1]],stdin=subprocess.PIPE)
    for n in range(a,b):p.stdin.write(frame(n/FPS).tobytes())
    p.stdin.close();p.wait()
