import sys
sys.path.insert(0,"../thumb_white")
from thumb import white
from PIL import Image,ImageFilter
p=Image.open("officer.png");w=p.resize((p.width*3,p.height*3),Image.LANCZOS).filter(ImageFilter.UnsharpMask(3,70,2));w.save("officer_up.png")
white("bg.png","officer_up.png","બગદાણા","તા. મહુવા, જિ. ભાવનગર",[("લૂંટ ₹6,500ની","dark",130,450),("પકડવામાં","dark",130,620),("15+ દિવસ!","red",200,800)],"thumbnail_16x9.jpg",h=1000,x=1040,by=1080,cx=.3)
