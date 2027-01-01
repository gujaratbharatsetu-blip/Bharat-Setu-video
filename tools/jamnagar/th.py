import sys
from PIL import Image
from rembg import remove,new_session
sys.path.insert(0,'/home/claude/bharat-setu-video/tools/thumb_white')
from thumb import white
s=Image.open('p34.png').convert('RGB');W=s.width
p=remove(s.crop((int(W*.29),0,int(W*.71),s.height)),session=new_session('u2net_human_seg'));p.save('person.png')
# blurred evidence background
import re,numpy as np
from PIL import ImageFilter
e=Image.open('ev2.png').convert('RGB')
src=open('build.py').read();boxes=eval(re.search(r'\[\(266,236.*?\]',src,re.S).group(0))
for b in boxes: e.paste(e.crop(b).filter(ImageFilter.GaussianBlur(9)),b[:2])
e.save('evb.png')
white('evb.png','person.png','જામનગર','તા. જામનગર, જિ. જામનગર',[('નકલી IPS','dark',170,470),('ઝડપાયો!','red',170,660),('કમરે એરગન, રોફ સાહેબનો','dark',66,810)],'thumb.jpg',rep=('અસ્લમ ગાહા','અમરેલી સહયોગી પત્રકાર'),h=940,x=880,by=1085,cx=.7)
