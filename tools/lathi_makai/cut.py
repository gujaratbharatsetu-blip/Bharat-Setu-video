from rembg import remove,new_session
from PIL import Image
s=new_session('u2net_human_seg')
for src,out,box in (('accused.jpg','acc_cut.png',(0,60,606,860)),('sp.jpg','sp_cut.png',None)):
    im=Image.open(src).convert('RGB')
    if box: im=im.crop(box)
    r=remove(im,session=s); r=r.crop(r.getbbox()); r.save(out); print(out,r.size)
