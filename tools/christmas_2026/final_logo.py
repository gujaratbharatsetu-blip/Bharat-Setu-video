import numpy as np,cv2
from PIL import Image
H=Image.open('santa_hat_real.png').convert('RGBA');print(H.size,H.getextrema()[3],H.getbbox())
L=Image.open('BharatSetu_Logo_MerryChristmas_NoBackground.png').convert('RGBA')
k=.40;ax,ay=615,800;ang=-17;pad=300
C=Image.new('RGBA',(L.width+260,L.height+pad+20));C.alpha_composite(L,(60,pad))
big=Image.new('RGBA',(1500,1500));big.alpha_composite(H,(750-ax,750-ay));big=big.rotate(ang,Image.BICUBIC,center=(750,750)).resize((int(1500*k),)*2,Image.LANCZOS)
bx,by=60+1304,pad+82;X,Y=int(bx-750*k),int(by-750*k)
F=Image.new('RGBA',C.size);F.paste(big,(X,Y));a=np.array(F.split()[3])
sh=cv2.GaussianBlur(np.roll(a,14,0),(0,0),9)*.7*(np.array(C.split()[3])/255)
s=np.zeros((*a.shape,4),'u1');s[:,:,3]=sh.astype('u1');C.alpha_composite(Image.fromarray(s));C.alpha_composite(F)
b=C.getbbox();C=C.crop((b[0]-12,b[1]-12,b[2]+12,b[3]+12));C.save('BharatSetu_Logo_MerryChristmas_SantaHat.png');print(C.size)
def on(c,l,n=1000):B=Image.new('RGBA',(n,n),c);q=l.resize((n-40,int(l.height*(n-40)/l.width)),Image.LANCZOS);B.alpha_composite(q,(20,max(0,(n-q.height)//2)));return B.convert('RGB')
o=Image.new('RGB',(3000,1000));o.paste(on((255,255,255,255),C),(0,0));o.paste(on((28,48,70,255),C),(1000,0));o.paste(on((120,150,120,255),C.crop((C.width-620,0,C.width,600))),(2000,0));o.save('v.jpg')
