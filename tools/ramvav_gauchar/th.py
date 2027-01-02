from PIL import Image,ImageFilter
from rembg import remove,new_session
import sys; sys.path.insert(0,'/tmp/bsr/tools/thumb_white')
from thumb import white
im=Image.open('p8.png').convert('RGB').crop((480,90,1160,1000))
c=remove(im,session=new_session('u2net_human_seg'),post_process_mask=True)
a=c.getchannel('A').filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1));c.putalpha(a);c.save('person.png')
white('ban.png','person.png','રામવાવ','તા. રાપર, જિ. કચ્છ',[("ગાયનું ઘાસ","dark",140,420),("ગયું ક્યાં?","red",170,590),("ચોથી વાર અનશન!","dark",104,760)],'1_Thumbnail_Ramvav.jpg',rep=('એન. વિશ્વકર્મા','પત્રકાર, ભચાઉ, કચ્છ'),h=900,x=1180,by=1080,cx=.3)
