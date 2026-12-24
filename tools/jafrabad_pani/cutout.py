from rembg import remove,new_session
from PIL import Image
s=new_session("isnet-general-use")
a=Image.open("src/p14.jpg").convert("RGB");print(a.size)
q=a.crop((0,120,300,800));q=q.resize((q.width*3,q.height*3),Image.LANCZOS)
c=remove(q,session=s);c.save("man_cut.png");o=Image.new("RGB",c.size,(90,160,90));o.paste(c,(0,0),c);o.resize((450,1020)).save("/home/claude/w/cut.jpg")
