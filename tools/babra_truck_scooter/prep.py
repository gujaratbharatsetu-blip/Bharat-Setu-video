from rembg import remove,new_session
from PIL import Image,ImageFilter,ImageEnhance
import numpy as np
s=new_session("isnet-general-use")
a=Image.open("q2.png").convert("RGB").crop((555,240,740,400));a=a.resize((a.width*6,a.height*6),Image.LANCZOS).filter(ImageFilter.UnsharpMask(5,80,2))
c=np.array(remove(a,session=s)).astype(np.float32);al=c[...,3];al=np.clip((al-110)/110,0,1)*255;c[...,3]=al;c[...,:3]=255*(c[...,:3]/255)**.88;Image.fromarray(c.astype(np.uint8)).save("cut_w.png")
import cv2
t=np.array(Image.open("cut_t.png"));h=cv2.cvtColor(t[...,:3],cv2.COLOR_RGB2HSV);m=cv2.inRange(h,(18,120,110),(36,255,255));m[:780]=0;m[:,:430]=0;m[:,620:]=0;ys,xs=np.where(m>0);x0,x1,y0,y1=[int(v) for v in (np.percentile(xs,3)-8,np.percentile(xs,97)+8,np.percentile(ys,3)-8,np.percentile(ys,97)+8)];print(x0,x1,y0,y1)
r=t[y0:y1,x0:x1,:3];t[y0:y1,x0:x1,:3]=cv2.GaussianBlur(r,(0,0),16);al=t[...,3].astype(np.float32);t[...,3]=(np.clip((al-100)/120,0,1)*255).astype(np.uint8);Image.fromarray(t).save("cut_t.png")
