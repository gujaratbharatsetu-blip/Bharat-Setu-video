import numpy as np,cv2,subprocess,math
from PIL import Image
raw=subprocess.run(['ffmpeg','-v','error','-i','santa_dance.mp4','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
V=np.frombuffer(raw,'u1').reshape(-1,1280,720,3);print(V.shape)
S=[]
for f in V:
    f=f.astype('f4');mx=np.maximum(f[:,:,0],f[:,:,2]);d=f[:,:,1]-mx
    a=1-np.clip((d-14)/(150-14),0,1);a=np.clip((a-.10)/.85,0,1)
    g=np.minimum(f[:,:,1],mx*.98+1);rgb=np.dstack([f[:,:,0],g,f[:,:,2]])
    # un-premultiply green mix on the edge
    rgb=np.where(a[:,:,None]>.05,(rgb/np.maximum(a[:,:,None],.35)).clip(0,255)*(a[:,:,None]<.95)+rgb*(a[:,:,None]>=.95),0)
    S.append(np.dstack([rgb,a*255]).clip(0,255).astype('u1'))
al=np.max([s[:,:,3] for s in S],0);ys,xs=np.where(al>40);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;print(x0,x1,y0,y1)
S=[s[y0:y1,x0:x1] for s in S]
L=Image.open('BharatSetu_Logo_MerryChristmas_NoBackground.png').convert('RGBA');H=Image.open('santa_hat_real.png').convert('RGBA')
padT,padL=300,130;CW,CH=L.width+padL+150,L.height+padT+14
base=Image.new('RGBA',(CW,CH));base.alpha_composite(L,(padL,padT))
big=Image.new('RGBA',(1500,1500));big.alpha_composite(H,(750-615,750-800));k=.40;bx,by=padL+1304,padT+82
SH=640;K=SH/(y1-y0);foot=(padL+185,padT+438)   # feet stand on the letter ભા
W=900;OH=int(CH*W/CW)//2*2
tag=np.array(L)[940:1050];n=len(S)
gold=(np.array(L)[:,:,0].astype(int)-np.array(L)[:,:,2]>70)&(np.array(L)[:,:,1]>70)&(np.arange(L.height)[:,None]>938);X,Y=np.meshgrid(np.arange(L.width),np.arange(L.height))
F=[]
for i in range(n):
    p=2*math.pi*i/n;C=base.copy()
    q=X-Y*.4;pos=-300+((i/n*2)%1)*2000;sw=np.exp(-((q-pos)/38)**2)*gold*210
    s=np.zeros((L.height,L.width,4),'u1');s[:,:,:3]=(255,252,225);s[:,:,3]=sw.astype('u1');C.alpha_composite(Image.fromarray(s),(padL,padT))
    h=big.rotate(-17+3.2*math.sin(p*4),Image.BICUBIC,center=(750,750)).resize((600,600),Image.LANCZOS);lay=Image.new('RGBA',C.size);lay.paste(h,(int(bx-300),int(by-300-5*abs(math.sin(p*4)))))
    a=np.array(lay.split()[3]);sh=cv2.GaussianBlur(np.roll(a,14,0),(0,0),9)*.7*(np.array(C.split()[3])/255);z=np.zeros((*a.shape,4),'u1');z[:,:,3]=sh.astype('u1');C.alpha_composite(Image.fromarray(z));C.alpha_composite(lay)
    t=Image.fromarray(S[i]).resize((int((x1-x0)*K),SH),Image.LANCZOS);ox=int(foot[0]-(360-x0)*K);oy=foot[1]-SH
    lay=Image.new('RGBA',C.size);lay.paste(t,(ox,oy));C.alpha_composite(lay)
    c=np.array(C).astype('f4');c[:,:,:3]*=c[:,:,3:]/255;c=cv2.resize(c,(W,OH),interpolation=cv2.INTER_AREA);F.append(c.clip(0,255).astype('u1'))
np.save('bug/bug.npy',np.array(F))   # premultiplied RGBA
o=Image.new('RGB',(W*3,OH*2))
for j,i in enumerate((0,30,62,75,95,125)):
    c=F[i].astype('f4');b=np.array([(255,255,255),(24,44,80),(120,150,120)][j%3]);o.paste(Image.fromarray((c[:,:,:3]+b*(1-c[:,:,3:]/255)).clip(0,255).astype('u1')),((j%3)*W,(j//3)*OH))
o.resize((W*2,OH*4//3)).save('v.jpg')
