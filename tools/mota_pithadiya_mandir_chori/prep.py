import numpy as np
from PIL import Image,ImageEnhance,ImageFilter
import cv2
from rembg import remove,new_session
# man
r=np.array(Image.open("cut_ca3.4.png"));a=r[...,3].astype(int);H,W=a.shape;Y,X=np.mgrid[:H,:W]
a[X<566]=0;a[(X<900)&(Y>572)]=0;a[X>1260]=0;a=np.clip((a-110)*2,0,255).astype(np.uint8)
n,l,s,_=cv2.connectedComponentsWithStats((a>60).astype(np.uint8));k=1+np.argmax(s[1:,4]);a[l!=k]=0
rgb=r[...,:3].astype(np.float32)/255;g=rgb.mean(2,keepdims=True);rgb=np.clip((g+(rgb-g)*.5)*1.25-.03,0,1)
o=Image.fromarray(np.dstack([(rgb*255).astype(np.uint8),a]));o=o.crop(o.getchannel("A").getbbox());o.save("man.png");print(o.size)
# temple layers
t=Image.open("raw/temple.jpg").convert("RGB");print(t.size)
m=np.array(remove(t,session=new_session("isnet-general-use")).getchannel("A"));im=np.array(t)
hsv=cv2.cvtColor(im,cv2.COLOR_RGB2HSV);sky=((hsv[...,0]>92)&(hsv[...,0]<125)&(hsv[...,2]>90)&(hsv[...,1]>35))
Image.fromarray(np.dstack([im,m])).save("temple_cut.png")
b=Image.new("RGB",(1800,900),(230,120,120))
p=o.resize((int(o.width*880/o.height),880));b.paste(p,(0,10),p);q=Image.open("temple_cut.png").resize((660,880));b.paste(q,(1000,10),q);b.save("pv.jpg")
