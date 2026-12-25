from rembg import remove,new_session
from PIL import Image
s=new_session('u2net_human_seg')
for a,b,z in(('k0.png','kanak.png',3),('r0.png','raghav.png',2)):
    i=Image.open(a).convert('RGB');i=i.resize((i.width*z,i.height*z),Image.LANCZOS);o=remove(i,session=s,post_process_mask=True);o=o.crop(o.getbbox());o.save(b);print(o.size)
w=Image.new('RGB',(1600,800),(60,160,90));x=0
for b in('kanak.png','raghav.png'):
    p=Image.open(b);p.thumbnail((790,790));w.paste(p,(x,0),p);x+=800
w.save('cc.jpg')
