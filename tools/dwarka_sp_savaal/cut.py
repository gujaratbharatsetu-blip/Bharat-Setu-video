import sys
from rembg import remove,new_session
from PIL import Image,ImageOps
s=new_session("isnet-general-use")
R="/home/claude/repo/assets/"
for n,f in dict(sp="people/jayrajsinh_vala_sp_dwarka_uniform.jpg",mb="people/morari_bapu_portrait.jpg",kg="people/kirtidan_gadhvi_mic.jpg").items():
    im=ImageOps.exif_transpose(Image.open(R+f)).convert("RGB");k=max(1,1100/im.height);im=im.resize((int(im.width*k),int(im.height*k)),Image.LANCZOS)
    o=remove(im,session=s,post_process_mask=False);o=o.crop(o.getbbox());o.save(n+".png");print(n,o.size)
