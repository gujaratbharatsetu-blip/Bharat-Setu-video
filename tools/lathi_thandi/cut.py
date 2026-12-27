import cv2,sys
from rembg import remove,new_session
from PIL import Image
c=cv2.VideoCapture("c9.mp4");s=new_session("isnet-general-use");o=[]
for t in (1.2,2.0,2.4,3.0,4.1,6.0,8.0,12.8):
    c.set(cv2.CAP_PROP_POS_MSEC,t*1000);f=c.read()[1];o.append(f)
import numpy as np
cv2.imwrite("faces.jpg",np.vstack([np.hstack([cv2.resize(x[100:560,400:860],(460,460)) for x in o[i:i+4]]) for i in(0,4)]))
if len(sys.argv)>1:
    c.set(cv2.CAP_PROP_POS_MSEC,float(sys.argv[1])*1000);f=c.read()[1];im=Image.fromarray(f[...,::-1]).resize((2560,1440),Image.LANCZOS);r=remove(im,session=s);r.crop(r.getbbox()).save("man.png")
