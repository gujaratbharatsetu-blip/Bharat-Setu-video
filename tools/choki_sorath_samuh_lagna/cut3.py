
from rembg import remove,new_session
from PIL import Image,ImageDraw,ImageFilter
a=Image.open("n.png").convert("RGB")
z=lambda p:[(230+x/4,70+y/4) for x,y in p]
R=z([(575,80),(620,200),(655,330),(700,480),(695,640),(790,720),(850,780),(945,850),(1005,970),(1070,1180),(1132,1370),(1112,1450),(1112,1600),(1075,1640)])+[(848,480),(848,0),(374,0)]
L=z([(150,60),(140,330),(95,440),(60,480),(60,640),(110,690),(-60,745)])+[(150,270),(150,0)]
b=a.copy();d=ImageDraw.Draw(b);d.polygon(R,fill=(90,160,90))
c=b.crop((100,60,520,480));c=c.resize((1260,1260),3);r=remove(c,session=new_session("u2net_human_seg"))
m=Image.new("L",(848*3,480*3),255);d=ImageDraw.Draw(m)
for P in(R,L): d.polygon([(x*3,y*3) for x,y in P],fill=0)
m=m.crop((300,180,1560,1440)).filter(ImageFilter.GaussianBlur(2.5))
from PIL import ImageChops
q=a.crop((100,60,520,480)).resize((1260,1260),3).convert("RGBA");q.putalpha(ImageChops.multiply(r.getchannel("A"),m));q.save("bapu_cut.png")
o=Image.new("RGB",(1260,1260),"white");o.paste(q,(0,0),q);o.save("cc.jpg")
