import sys;sys.path.insert(0,'/home/claude/repo/tools/thumb_white')
from PIL import Image,ImageOps
from thumb import white
ph=ImageOps.exif_transpose(Image.open('/mnt/user-data/uploads/6643c9b4-image.jpg')).convert('RGB').rotate(90,expand=True);ph.save('ph_rot.jpg',quality=95)
white('ph_rot.jpg','/home/claude/dhari/minister.png','રામગઢ','તા. ધારી, જિ. અમરેલી',[('વાડીમાંથી મળ્યો','dark',80,400),('દીપડાનો','red',170,545),('મૃતદેહ!','red',170,730)],'1_YouTube_Long_Thumbnail_16x9.jpg',rep=('અસ્લમ ગાહા','અમરેલી સહયોગી પત્રકાર'),h=780,x=1330,by=1080,cx=.2)
