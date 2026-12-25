import cv2,numpy as np,subprocess,sys,math
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1)
W,H,FPS,DUR=1080,1920,30,32.5
R='/home/claude/bharat-setu-video/';F=R+'tools/fonts/'
names=['1_star','2_nativity','3_church','4_santa','5_tree'];C=[0,3.3,7.6,13.0,18.9,26.5]
S=[]
for n in names:
    im=cv2.imread(n+'.png')[:,:,::-1].copy();d=np.load(n+'_d.npy')
    b=im.astype('f4');lum=b[:,:,0]*.6+b[:,:,1]*.4;warm=np.clip((lum-150)/105,0,1)*np.clip((b[:,:,0]-b[:,:,2]*.9)/60,0,1)
    hl=(b*warm[:,:,None]).astype('u1');s=cv2.resize(hl,(288,512),interpolation=cv2.INTER_AREA)
    g=cv2.addWeighted(cv2.GaussianBlur(s,(0,0),4),.9,cv2.GaussianBlur(s,(0,0),16),1.3,0)
    S.append((im,d,cv2.resize(g,(1152,2048),interpolation=cv2.INTER_LINEAR)))
# camera keys: time, cx, cy, zoom (normalised)
K=[[(0,.49,.12,1.55),(1.6,.5,.42,1.06),(2.4,.5,.42,1.07),(3.35,.49,.12,3.2)],
   [(3.25,.51,.10,3.0),(4.2,.47,.43,1.16),(5.0,.47,.45,1.11),(6.8,.462,.452,1.13),(7.65,.80,.40,3.4)],
   [(7.55,.587,.60,3.8),(8.7,.587,.60,2.0),(10.0,.52,.56,1.35),(12.1,.5,.48,1.04),(13.05,.587,.12,3.0)],
   [(12.95,.458,.40,3.4),(14.0,.5,.42,1.35),(15.2,.52,.47,1.08),(18.0,.58,.50,1.24),(18.95,.475,.08,3.2)],
   [(18.85,.387,.05,3.2),(20.0,.45,.30,1.5),(21.6,.5,.5,1.03),(22.9,.49,.53,1.08),(25.6,.48,.545,1.12),(26.55,.387,.08,2.2)]]
LA=[(.49,.12),(.80,.40),(.587,.10),(.475,.066),(.387,.045)];LB=[None,(.51,.034),(.587,.60),(.458,.40),(.387,.045)]
from scipy.interpolate import PchipInterpolator
P=[[PchipInterpolator([k[0] for k in ks],[math.log(k[j]) if j==3 else k[j] for k in ks]) for j in (1,2,3)] for ks in K]
def cam(i,t):
    t=min(max(t,K[i][0][0]),K[i][-1][0]);x,y,z=[float(p(t)) for p in P[i]];z=math.exp(z)
    h=.5/z;return min(max(x,h),1-h),min(max(y,h),1-h),z
gx,gy=np.meshgrid((np.arange(270)+.5)/270,(np.arange(480)+.5)/480);gx=gx.astype('f4');gy=gy.astype('f4')
vig=1-.42*np.clip(((gx-.5)/.72)**2+((gy-.48)/.68)**2,0,1);dark=1-.55*np.clip((gy-.62)/.16,0,1)
VIG=cv2.resize((vig*dark*255).astype('u1'),(W,H));VIG=cv2.merge([VIG]*3)
# glow sprites
def sprite(n,p):
    y,x=np.mgrid[0:n,0:n];r=np.hypot(x-n/2+.5,y-n/2+.5)/(n/2);return np.clip(1-r,0,1)**p
fy,fx=np.mgrid[0:960,0:540].astype('f4')
def flare(img,px,py,a,t):
    if a<=.003:return img
    dx=(fx-px/2)/540;dy=(fy-py/2)/540;r=np.sqrt(dx*dx+dy*dy)+1e-3
    g=a*(.10/(r+.02))*.55+a**3*2.4*np.exp(-r*r*(1.6-1.3*a))
    ang=np.arctan2(dy,dx);g+=a*.16*np.exp(-r*3)*(np.abs(np.cos(ang*4+t*.5))**14+np.abs(np.cos(ang*3-t*.35))**20)
    g+=a*.35*np.exp(-np.abs(dy)*90)*np.exp(-np.abs(dx)*2.2)
    L=np.stack([g*255,g*232,g*178],2);L=cv2.resize(np.clip(L,0,255).astype('u1'),(W,H));return cv2.add(img,L)
rng=np.random.default_rng(7);NS=330
sn=np.stack([rng.random(NS),rng.random(NS),rng.random(NS)**2.2,rng.random(NS)*6.28],1)
SP=[np.dstack([ (sprite(s,1.1)*a*255).astype('u1')]*3) for s,a in ((5,.6),(9,.7),(15,.6),(31,.38),(61,.22))]
def add(img,sp,x,y,k,col=(1,1,1)):
    n=sp.shape[0];x=int(x-n/2);y=int(y-n/2);x0,y0,x1,y1=max(x,0),max(y,0),min(x+n,W),min(y+n,H)
    if x1<=x0 or y1<=y0:return
    q=(sp[y0-y:y1-y,x0-x:x1-x]*(np.array(col)*k)).astype('u1');img[y0:y1,x0:x1]=cv2.add(img[y0:y1,x0:x1],q)
def snow(img,t,k):
    for a,b,z,p in sn:
        sp=.05+.16*z;y=((b+t*sp)%1.08-.04)*H;x=((a+.018*math.sin(t*.9+p)+t*.012*(1+z))%1.06-.03)*W
        add(img,SP[min(4,int(z*5))],x,y,k)
def dust(img,t,k):
    for a,b,z,p in sn[:110]:
        y=((b-t*(.01+.03*z))%1)*H;x=((a+.03*math.sin(t*.5+p))%1)*W
        add(img,SP[min(2,int(z*3))],x,y,k*(.35+.65*abs(math.sin(t*1.3+p))),(1,.82,.45))
# text
def font(f,s):return ImageFont.truetype(F+f,s,layout_engine=ImageFont.Layout.RAQM)
def text(lines):
    L=Image.new('L',(W,H),0);cols=np.zeros((H,W,3),'f4');d=ImageDraw.Draw(L)
    for s,f,sz,y,c in lines:
        ft=font(f,sz)
        while d.textlength(s,font=ft)>930: sz-=2;ft=font(f,sz)
        d.text((W/2,y),s,font=ft,fill=255,anchor='mm')
        y0,y1=int(y-sz*.75),int(y+sz*.75);yy=np.linspace(0,1,y1-y0)[:,None]
        a,b=((255,246,214),(247,190,78)) if c=='g' else ((255,255,255),(236,236,240))
        cols[y0:y1]=((1-yy)*np.array(a)+yy*np.array(b))[:,None,:]
    al=np.array(L);sh=cv2.GaussianBlur(cv2.dilate(al,np.ones((5,5))),(0,0),9);gl=cv2.GaussianBlur(al,(0,0),26)
    ys=np.where(al.max(1)>0)[0];y0,y1=max(ys[0]-90,0),min(ys[-1]+90,H)
    return y0,al[y0:y1].astype('f4')/255,np.clip(sh[y0:y1].astype('f4')/255*1.25,0,1),gl[y0:y1].astype('f4')/255,cols[y0:y1]
NG,HB='NotoGuj900.ttf','Hind700.ttf'
T=[(.12,2.95,text([('એક તારો ચમક્યો...',NG,104,1460,'g')])),
   (4.2,7.2,text([('જગતને પ્રેમનો સંદેશ',NG,92,1450,'g'),('પ્રભુ ઈસુનો જન્મ',HB,58,1560,'w')])),
   (8.5,12.6,text([('એક જ્યોત...',NG,92,1430,'g'),('હજારો દિલમાં અજવાળું',HB,72,1545,'w')])),
   (14.3,18.45,text([('કોઈ એકના ઘરમાં',HB,68,1430,'w'),('અજવાળું તમે કરજો!',NG,96,1545,'g')])),
   (20.6,22.75,text([('ભારત સેતુ ન્યૂઝ પરિવાર તરફથી',HB,62,1610,'w')])),
   (22.9,26.25,text([('નાતાલની',NG,138,1562,'g'),('હાર્દિક શુભકામનાઓ',NG,92,1696,'g')]))]
xs=np.arange(W,dtype='f4')[None]/W
def puttext(img,tx,t0,t1,t):
    if not t0<=t<=t1:return
    y0,al,sh,gl,col=tx;u=min(1,(t-t0)/.75);o=min(1,(t1-t)/.3);rev=np.clip((u*1.35-xs)/.35,0,1)*o
    h=al.shape[0];reg=img[y0:y0+h].astype('f4');edge=np.exp(-((xs-(u*1.35-.12))/.09)**2)*(u<1)
    swp=np.exp(-((xs-((t-t0-1.0)/.9))/.07)**2)
    reg*=1-(sh*rev*.62)[:,:,None];reg+=(gl*rev*70)[:,:,None]*np.array([1,.72,.3])
    a=(al*rev)[:,:,None];reg=reg*(1-a)+(col+(swp*70+edge*90)[:,:,None])*a
    img[y0:y0+h]=np.clip(reg,0,255).astype('u1')
logo=Image.open(R+'assets/brand/bharat_setu_logo.png').convert('RGBA')
def blend(img,pil,x,y,a=1):
    p=np.array(pil).astype('f4');q=p[:,:,3:]/255*a;h,w=q.shape[:2];r=img[y:y+h,x:x+w];r[:]=(r*(1-q)+p[:,:,:3]*q).astype('u1')
def shadowed(l,b):
    q=Image.new('RGBA',(l.width+4*b,l.height+4*b));a=np.array(l.split()[3]);z=np.zeros((q.height,q.width),'u1');z[2*b:2*b+l.height,2*b:2*b+l.width]=a
    z=cv2.GaussianBlur(z,(0,0),b);k=np.zeros((q.height,q.width,4),'u1');k[:,:,3]=(z*.75).astype('u1');q=Image.fromarray(k);q.alpha_composite(l,(2*b,2*b));return q
small=shadowed(logo.resize((230,174),Image.LANCZOS),6)
# end card
bg=cv2.GaussianBlur(cv2.resize(S[4][0],(W,H),interpolation=cv2.INTER_AREA),(0,0),16);bg=(bg*.50).astype('u1')
big=logo.resize((760,575),Image.LANCZOS)
halo=np.zeros((480,270),'f4');yy,xx=np.mgrid[0:480,0:270];halo=np.exp(-(((xx-135)/105)**2+((yy-150)/80)**2))
HALO=cv2.resize((halo[:,:,None]*np.array([255,214,140])*.62).astype('u1'),(W,H))
E1=text([('નાતાલની હાર્દિક શુભકામનાઓ',NG,84,1010,'g'),('MERRY CHRISTMAS',HB,60,1115,'w')])
E3=text([('જાહેરાત માટે સંપર્ક કરો',HB,46,1455,'w'),('9326358974',HB,76,1535,'g')])
def btn():
    b=Image.new('RGBA',(800,124));d=ImageDraw.Draw(b);d.rounded_rectangle((0,0,799,123),62,fill=(212,16,24,255),outline=(255,226,150,255),width=4)
    d.text((400,64),'ફોલો કરો: ભારત સેતુ ન્યૂઝ',font=font(HB,54),fill='white',anchor='mm');return b
BT=btn()
BUG=np.load('bug/bug.npy',mmap_mode='r')
def bug(w):
    h=int(BUG.shape[1]*w/BUG.shape[2]);return [cv2.resize(np.ascontiguousarray(b),(w,h),interpolation=cv2.INTER_AREA) for b in BUG]
BS,BB=bug(330),bug(880)
def putbug(img,B,t,x,y,a=1.):
    b=B[int(round(t*30))%len(B)].astype('f4')*a;h,w=b.shape[:2];r=img[y:y+h,x:x+w];r[:]=(b[:,:,:3]+r*(1-b[:,:,3:]/255)).clip(0,255).astype('u1')
def frame(t):
    if t>=C[5]:
        u=t-C[5];z=1+.02*u;M=cv2.getRotationMatrix2D((W/2,H/2),0,z);img=cv2.warpAffine(bg,M,(W,H));img=cv2.add(img,HALO)
        snow(img,t,1)
        putbug(img,BB,t,(W-880)//2+8,215,min(1,u/.5))
        puttext(img,E1,C[5]+.35,99,t)
        if u>1.2:
            k=1+.025*math.sin((u-1.2)*5);b=BT.resize((int(800*k),int(124*k)),Image.LANCZOS);blend(img,b,(W-b.width)//2,1290-b.height//2,min(1,(u-1.2)/.3))
        puttext(img,E3,C[5]+1.7,99,t)
        a=max(0,1-u/.8);img=flare(img,540,560,a,t)
        if t>DUR-.4: img=(img*max(0,(DUR-t)/.4)).astype('u1')
        return img
    i=max(j for j in range(5) if t>=C[j]);im,d,gl=S[i];cx,cy,z=cam(i,t);h=.5/z
    u=cx-h+gx/z;v=cy-h+gy/z;D=cv2.remap(d,u*288-.5,v*512-.5,1,borderMode=cv2.BORDER_REPLICATE)-.4
    ph=t-C[i];sx=.011*math.sin(ph*.95-.9);push=.020*(ph/(C[i+1]-C[i])-.5)
    mu=u-D*sx-(u-.5)*D*push;mv=v-(v-.5)*D*push
    mu=cv2.resize(mu*1152-.5,(W,H),interpolation=1).astype('f4');mv=cv2.resize(mv*2048-.5,(W,H),interpolation=1).astype('f4')
    img=cv2.remap(im,mu,mv,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101);g=cv2.remap(gl,mu,mv,1,borderMode=cv2.BORDER_REFLECT_101)
    fl=.30+.10*math.sin(t*9.1)+.08*math.sin(t*14.7+1)+.05*math.sin(t*23+2)
    img=cv2.addWeighted(img,1,g,max(0,fl),0);img=cv2.multiply(img,VIG,scale=1/255)
    if i in(3,4):snow(img,t,.95)
    if i in(1,2):dust(img,t,.8)
    if i==0:dust(img,t,.35)
    pos=lambda q:((q[0]-cx+h)*z*W,(q[1]-cy+h)*z*H)
    a=np.clip(1-(C[i+1]-t)/.62,0,1)**2;img=flare(img,*pos(LA[i]),a,t)
    if i: a=np.clip(1-(t-C[i])/.75,0,1)**2;img=flare(img,*pos(LB[i]),a,t)
    if i==0:img=flare(img,*pos(LA[0]),.10+.03*math.sin(t*5),t)
    for a,b,tx in T:puttext(img,tx,a,b,t)
    putbug(img,BS,t,W-330-12,112);return img
if sys.argv[1]=='s':
    ts=[float(x) for x in sys.argv[2:]];cv2.imwrite('test.jpg',np.vstack([np.hstack([cv2.resize(frame(t),(405,720),interpolation=cv2.INTER_AREA) for t in ts[k:k+5]]) for k in range(0,len(ts),5)])[:,:,::-1],[1,88])
else:
    a,b=int(sys.argv[2]),int(sys.argv[3]);p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-threads','1',sys.argv[1]],stdin=subprocess.PIPE)
    for n in range(a,b):p.stdin.write(frame(n/FPS).tobytes())
    p.stdin.close();p.wait()
