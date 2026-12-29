# FINAL New Year logo: Tiku (left) reports, Jeet (right) films, original logo between them. AI clip duo.mp4 (green) keyed here.
# BIG BOARD version (asked 30 Dec): original logo complete, large hanging board below. strip: "બાય બાય 2026", turns to "વેલકમ 2027" as Tiku points up. 10 s seamless loop, 24 fps. python3 duo.py [t ..]
import numpy as np,cv2,subprocess,sys,os,math
sys.path.insert(0,'..');os.chdir(os.path.dirname(os.path.abspath(__file__)))
from PIL import Image,ImageDraw
import ny
ny.PX,ny.PY,ny.PW,ny.PH=20,ny.LY+ny.lg.height+30,1000,262
def _pg(a,b,bg,ca,cb):
    P,Q=ny.PW,ny.PH;im=Image.new("RGBA",(P,Q));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,P-1,Q-1),30,fill=bg+(255,),outline=((255,255,255) if bg!=(255,255,255) else ny.NAVY)+(255,),width=9)
    k=230
    while d.textlength(a,font=ny.F(k*.82))+d.textlength(b,font=ny.F(k))+k*.22>P-60:k-=2
    f,g=ny.F(k*.82),ny.F(k);wa,wb=d.textlength(a,font=f),d.textlength(b,font=g);x=(P-wa-wb-k*.22)/2;y=Q/2+k*.40
    d.text((x,y),a,font=f,fill=ca,anchor="ls");d.text((x+wa+k*.22,y),b,font=g,fill=cb,anchor="ls");return im
ny.BYE=_pg("બાય બાય","2026",(255,255,255),ny.NAVY,ny.RED);ny.WEL=_pg("વેલકમ","2027",ny.RED,(255,255,255),ny.Y)
def board(t): return ny.frame(0 if t<6.3 else 2.5+t-6.3 if t<7.1 else 5.2+t-9.2 if t>=9.2 else 3.3+(t-7.1)%.952)
W,H=1950,1070;K=.80;FPS=24;SX0,SY0,SX1,SY1=95,603,806,662;T1,T2=6.35,9.75
es=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
raw=np.frombuffer(subprocess.run("ffmpeg -v error -i duo.mp4 -f rawvideo -pix_fmt rgb24 -".split(),capture_output=True).stdout,np.uint8).reshape(-1,1440,1440,3)[:240]
def words(a,b):
    im=Image.new("RGBA",(SX1-SX0,SY1-SY0));d=ImageDraw.Draw(im);f=ny.F(61);wa,wb=d.textlength(a,font=f),d.textlength(b,font=f);x=(im.width-wa-wb-22)/2;y=im.height*.9
    d.text((x,y),a,font=f,fill=ny.NAVY,anchor="ls");d.text((x+wa+22,y),b,font=f,fill=ny.RED,anchor="ls")
    for s in(-1,1):X=im.width/2+s*(im.width/2-6);d.line((X,im.height/2,X-s*(x-34),im.height/2),fill=ny.RED,width=6)
    return im
BY,WE=words("બાય બાય","2026"),words("વેલકમ","2027")
def strip(t):
    im=Image.new("RGBA",(SX1-SX0,SY1-SY0),(253,253,253,255));h=im.height
    def roll(a,b,u): v=int(h*es(u));im.paste(a.crop((0,v,a.width,h)),(0,0),a.crop((0,v,a.width,h))) if v<h else 0;im.paste(b.crop((0,0,b.width,v)),(0,h-v),b.crop((0,0,b.width,v))) if v>0 else 0
    if t<T1: im.alpha_composite(BY)
    elif t<T2: roll(BY,WE,(t-T1)/.35)
    else: roll(WE,BY,(t-T2)/.24)
    return im
def key(f):
    f=f.astype(np.float32)/255;r,g,b=f[...,0],f[...,1],f[...,2];m=np.maximum(r,b);d=(g-m)/np.maximum(g,.02);a=1-np.clip((d-.14)/.30,0,1);a[g<.10]=1
    n,l,s,_=cv2.connectedComponentsWithStats((a>.35).astype(np.uint8));keep=np.zeros(n,bool)
    for i in range(1,n): keep[i]=s[i,4]>500
    a=a*cv2.dilate(keep[l].astype(np.uint8),np.ones((7,7))) ;g=np.minimum(g,m*1.01);return np.dstack([r*a,g*a,b*a,a]),(l,s)
def split(q,ls):  # two people -> two layers, by connected parts; a narrow column decides only if they touch
    l,s=ls;big=[i for i in np.argsort(-s[1:,4])+1][:2]
    col=(q[...,3]>.35).sum(0);x0=480;c=x0+int(np.argmin(cv2.blur(col[x0:800].astype(np.float32)[None],(5,1))[0]))
    L,R=q.copy(),q.copy()
    if len(big)==2 and s[big[1],4]>60000:
        a,b=sorted(big,key=lambda i:s[i,0]);da=cv2.distanceTransform((l!=a).astype(np.uint8),cv2.DIST_L2,3);db=cv2.distanceTransform((l!=b).astype(np.uint8),cv2.DIST_L2,3);m=(da<=db)[...,None];return q*m,q*~m,True
    L[:,c:]=0;R[:,:c]=0;return L,R,False
def rim(q):  # thin light edge so black hair and camera stay visible on dark footage, plus soft shadow
    A=cv2.GaussianBlur(cv2.dilate(q[...,3],cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7))),(0,0),1.1);o=np.dstack([A]*4)*(1-q[...,3:])+q
    s=cv2.GaussianBlur(np.roll(A,(6,5),(0,1)),(0,0),7)*.4;S=np.zeros_like(o);S[...,3]=s;return o+S*(1-o[...,3:])
def place(q,x,feet=1336): return rim(cv2.warpAffine(q,np.float32([[K,0,x],[0,K,1050-feet*K]]),(W,H),flags=cv2.INTER_AREA))
def frame(i):
    q,ls=key(raw[i%240]);L,R,ok=split(q,ls);im=Image.new("RGBA",(W,H));im.alpha_composite(board((i%240)/FPS),(410,0));F=np.array(im).astype(np.float32)/255;F[...,:3]*=F[...,3:]
    for p in(place(L,-35),place(R,805)): F=p+F*(1-p[...,3:])
    if i%24<13: # REC light
        pass
    a=F[...,3:];return (np.clip(np.dstack([np.where(a>0,F[...,:3]/np.maximum(a,1e-4),0),a]),0,1)*255).astype(np.uint8),ok
if __name__=="__main__":
    ts=[float(x) for x in sys.argv[1:]]
    if ts:
        c=Image.new("RGB",(1950,535*((len(ts)+1)//2)),(60,75,90))
        for j,t in enumerate(ts): f,ok=frame(int(t*24));q=Image.fromarray(f).resize((975,535),Image.LANCZOS);c.paste(q,(j%2*975,j//2*535),q);print(t,ok)
        c.save("k.jpg");sys.exit()
    from multiprocessing import Pool
    with Pool() as p: r=p.map(frame,range(240),4)
    print("touching frames:",sum(not x[1] for x in r));fr=[x[0] for x in r]
    Image.fromarray(fr[70]).save("../out/BharatSetu_Logo_NewYear_Board_ByeBye2026.png");Image.fromarray(fr[176]).save("../out/BharatSetu_Logo_NewYear_Board_Welcome2027.png")
    b=Image.open(ny.R+"assets/places/gujarat/court_building_lawn_from_owner.jpg").convert("RGB");k=max(1920/b.width,1080/b.height);b=b.resize((int(b.width*k)+1,int(b.height*k)+1),Image.LANCZOS).crop((0,0,1920,1080))
    yy=np.linspace(0,1,1080)[:,None,None];bg=Image.fromarray(np.uint8(np.broadcast_to((np.array([.97,.98,1])*(1-yy)+np.array([.82,.87,.94])*yy)*255,(1080,1920,3))))
    def v(sz,pf,o): return subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt",pf,"-s",sz,"-r","24","-i","-"]+o,stdin=subprocess.PIPE)
    m=v(f"{W}x{H}","rgba",["-vf","scale=976:-2","-c:v","prores_ks","-profile:v","4444","-qscale:v","14","-pix_fmt","yuva444p10le","../out/BharatSetu_NewYearLogo_BigBoard_NoBackground.mov"])
    s=v("1920x1080","rgb24",["-c:v","libx264","-crf","17","-pix_fmt","yuv420p","-movflags","+faststart","../out/Sample_NewYear_Logo_Big_Board.mp4"])
    for f in fr: m.stdin.write(f.tobytes())
    for f in fr: x=bg.copy();q=Image.fromarray(f);q=q.resize((1860,1021),Image.LANCZOS);x.paste(q,(30,30),q);s.stdin.write(x.tobytes())
    for f in fr: x=b.copy();q=Image.fromarray(f).resize((600,329),Image.LANCZOS);x.paste(q,(1920-606,8),q);s.stdin.write(x.tobytes())
    for p in(m,s): p.stdin.close();p.wait()
