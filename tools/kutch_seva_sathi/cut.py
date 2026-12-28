from rembg import remove,new_session
from PIL import Image,ImageFilter
import numpy as np,cv2
g=Image.open('pa.jpg').convert('RGB');c=g.crop((530,470,775,960));c=c.resize((c.width*4,c.height*4),Image.LANCZOS).filter(ImageFilter.UnsharpMask(3,70,2))
s=new_session('isnet-general-use');r=remove(c,session=s);r.save('neta.png')
g=Image.open('pb.jpg').convert('RGB');c=g.crop((470,570,685,960));c=c.resize((c.width*4,c.height*4),Image.LANCZOS).filter(ImageFilter.UnsharpMask(3,70,2));q=remove(c,session=s);q.save('mic.png')
o=Image.new('RGB',(r.width+q.width,r.height),(0,150,0));o.paste(r,(0,0),r);o.paste(q,(r.width,0),q);o.resize((o.width//2,o.height//2)).save('cc.jpg')
