from PIL import Image,ImageOps,ImageFilter
import numpy as np,cv2
o=Image.open("/mnt/user-data/uploads/9fa9423f-image.jpg").convert("RGB");c=Image.open("mathukiya.png");a0=Image.new("L",o.size)
from rembg import remove,new_session
r=remove(o,session=new_session("isnet-general-use"));A=np.array(r.getchannel("A")).astype(float)
cx=358;m=np.zeros_like(A);w=min(cx,768-cx)
for x in range(w): m[:,cx+x]=A[:,cx-x]
B=A.copy();B[285:,cx+60:]=np.where(m[285:,cx+60:]>0,np.minimum(255,np.maximum(A[285:,cx+60:]*0,m[285:,cx+60:])),0)
B[:,cx+290:]=0
im=np.dstack([np.array(o),cv2.GaussianBlur(B.astype(np.uint8),(0,0),.8)]);im=Image.fromarray(im);im=im.crop(im.getbbox())
im=im.resize((im.width*3,im.height*3),Image.LANCZOS);im.putalpha(im.getchannel("A").point(lambda v:max(0,min(255,int((v-60)*1.6)))));im.save("mk.png")
h=Image.open("hirpara.png");h=h.resize((h.width*2,h.height*2),Image.LANCZOS);h.putalpha(h.getchannel("A").point(lambda v:max(0,min(255,int((v-70)*1.6)))));h.save("hp.png");print(im.size,h.size)
