import sys,os;R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','');sys.path.insert(0,R+'tools/thumb_white')
from thumb import white
import numpy as np;from PIL import Image
q=Image.open(R+'assets/people/jetpur_pinddaan_priest_cutout.png').convert('RGBA');a=np.array(q.crop(q.getbbox()));h,w=a.shape[:2];k=h/1010
y,x=np.mgrid[:h,:w];b=(x<105*k)&(y>712*k)&(a[...,0].astype(int)-a[...,2]<60);a[...,3][b]=0;a[...,3][(x<16*k)&(y>650*k)]=0
Image.fromarray(a).save('/tmp/_man.png')
white(R+'assets/photos/jetpur_pradushan_pinddaan/clip_584.jpg','/tmp/_man.png','કેરાળી','તા. જેતપુર, જિ. રાજકોટ',[('પ્રદૂષણનું પિંડદાન!','dark',118,420),('મરનાર હજી','red',200,590),('જીવે છે?','red',215,770)],sys.argv[1],('ચિરાગ સોલંકી','જેતપુર તાલુકા પત્રકાર'),h=1010,x=1010,by=1090)
