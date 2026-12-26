from rembg import remove,new_session
from PIL import Image
s=new_session("isnet-general-use")
for i,o in(("/mnt/user-data/uploads/6a611bfe-image.jpg","hirpara.png"),("/mnt/user-data/uploads/9fa9423f-image.jpg","mathukiya.png")):
    im=remove(Image.open(i).convert("RGB"),session=s,post_process_mask=False);im=im.crop(im.getbbox());im.save(o);print(o,im.size)
a,b=Image.open("hirpara.png"),Image.open("mathukiya.png");w=Image.new("RGB",(1800,720),(40,160,90));w.paste(a,(0,0),a);w.paste(b,(960,200),b);w.save("cut.jpg")
