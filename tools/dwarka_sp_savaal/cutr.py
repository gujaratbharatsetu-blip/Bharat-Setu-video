from rembg import remove,new_session
from PIL import Image,ImageEnhance
im=Image.open("fr_15.png").convert("RGB").resize((1434,2550),Image.LANCZOS)
o=remove(im,session=new_session("u2net_human_seg"));o=o.crop(o.getbbox());o.save("rahul.png");print(o.size)
b=Image.new("RGB",o.size,(136,170,204));b.paste(o,mask=o);b.resize((o.width//2,o.height//2)).save("rahul_chk.jpg")
