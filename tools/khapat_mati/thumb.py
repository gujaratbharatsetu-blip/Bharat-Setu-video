import sys,os;R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','');sys.path.insert(0,R+'tools/thumb_white')
import cv2;from thumb import white
a=cv2.imread(R+'assets/photos/khapat_mati/khapat_tractor_trolley_still.png');a=a[92:407,99:478]
a=cv2.resize(a,None,fx=4,fy=4,interpolation=cv2.INTER_LANCZOS4);a=cv2.addWeighted(a,1.5,cv2.GaussianBlur(a,(0,0),4),-.5,6);cv2.imwrite('/tmp/bg.png',a)
white('/tmp/bg.png',R+'assets/people/bhupendra_patel_cm_cutout.png','ખાપટ','તા. ઉના, જિ. ગીર સોમનાથ',[('માટી ચોરીનો આક્ષેપ!','dark',118,420),('હિસાબ','red',190,578),('કોણ આપશે?','red',205,782)],sys.argv[1],('રજાક નાયા','જિલ્લા પત્રકાર, ગીર સોમનાથ'),h=850,x=1255,by=1090)
