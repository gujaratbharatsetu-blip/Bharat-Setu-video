from PIL import Image,ImageDraw,ImageFilter
import numpy as np,cv2
im=Image.open('manoj.jpg').convert('RGB');a=np.array(im)
m=np.zeros((a.shape[0]+2,a.shape[1]+2),np.uint8);q=cv2.GaussianBlur(a,(3,3),0)
H,W=a.shape[:2]
for x,y in [(x,0) for x in range(0,W,40)]+[(0,y) for y in range(0,int(H*.75),40)]+[(W-1,y) for y in range(0,int(H*.75),40)]:
    if q[y,x].min()>215 and not m[y+1,x+1]: cv2.floodFill(q.copy(),m,(x,y),0,(3,3,3),(3,3,3),4|cv2.FLOODFILL_MASK_ONLY|(255<<8))
al=255-m[1:-1,1:-1];al=cv2.erode(al,np.ones((3,3),np.uint8));al=cv2.GaussianBlur(al,(0,0),1.2)
o=im.convert('RGBA');o.putalpha(Image.fromarray(al));o.save('manoj.png')
bg=Image.new('RGB',im.size,(20,90,40));bg.paste(o,(0,0),o);bg.resize((500,500)).save('mc.jpg')
