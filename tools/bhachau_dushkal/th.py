import sys;sys.path.insert(0,'/tmp/kutch/repo/tools/thumb_white')
from PIL import Image
from thumb import white
Image.open('/mnt/user-data/uploads/f2ee9afd-image.jpg').convert('RGB').save('bg.jpg')
white('bg.jpg','/tmp/kutch/repo/assets/people/bhupendra_patel_cm_cutout.png','વાગડ','તા. ભચાઉ, જિ. કચ્છ',[('દુષ્કાળ જાહેર,','dark',92,420),('પણ ઘાસ ક્યાં?','red',140,590),('પશુ દીઠ સવા 2 કિલો પણ નહીં!','dark',58,760)],'Vagad_Thumbnail_16x9.jpg',rep=('એન. વિશ્વકર્મા','ભચાઉ પત્રકાર, કચ્છ'),h=880,x=1180,by=1080,cx=.5)
