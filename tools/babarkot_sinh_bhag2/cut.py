from rembg import remove,new_session
from PIL import Image,ImageFilter
import numpy as np,cv2
g=Image.open('group.jpg').convert('RGB')
c=g.crop((1290,570,1640,1030));c=c.resize((c.width*3,c.height*3),Image.LANCZOS).filter(ImageFilter.UnsharpMask(3,80,2));s=new_session('isnet-general-use')
r=remove(c,session=s,post_process_mask=False);r.save('acc0.png')
o=Image.new('RGB',r.size,(0,160,0));o.paste(r,(0,0),r);o.resize((700,920)).save('acc.jpg')
