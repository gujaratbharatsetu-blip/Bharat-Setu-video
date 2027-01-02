from PIL import Image;import glob
f=sorted(glob.glob('st/*.jpg'),key=lambda p:float(p[3:-4]));c=Image.new('RGB',(6*360,((len(f)+5)//6)*640),'white')
for i,p in enumerate(f):c.paste(Image.open(p).resize((360,640)),(i%6*360,i//6*640))
c.save('sheet.jpg',quality=85)
