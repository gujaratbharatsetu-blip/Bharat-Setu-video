# thumbnail, covers and WhatsApp plate for the Kukma murder case
import sys;sys.path.insert(0,'/home/claude/repo/tools/thumb_white')
from thumb import *
from PIL import ImageOps
import cv2
def fr(p,t): c=cv2.VideoCapture(p);c.set(0,t*1000);_,f=c.read();return Image.fromarray(f[...,::-1])
A=fr('a.mp4',4);A.save('bg0.png');NM='Kukma_Hatya';N1=f'1_YouTube_Long_{NM}_Thumbnail.jpg';OF='vs.png'
o=Image.open(OF).convert('RGBA');a=np.array(o);a[1395:,:,3]=0;o=Image.fromarray(a);o=o.crop(o.getbbox());o.save('officer.png');OF='officer.png'
b=A.resize((1920,1080),Image.LANCZOS).filter(ImageFilter.UnsharpMask(3,60));b.save('bgl.png')
white('bgl.png',OF,'કુકમા','તા. ભુજ, જિ. કચ્છ',[('કારમાં હત્યા, પણ','dark',120,420),('પહેલો પ્લાન','red',190,590),('શું હતો?','red',190,785)],N1,rep=('ભારત સેતુ બ્યુરો','ભુજ, કચ્છ'),h=900,x=1130,by=1080,cx=.02)
s=open('/home/claude/repo/tools/anjar_king/cover.py').read();exec(s[s.index('def edge('):s.index('im=base(470')].replace('PP','OF').replace('એન. વિશ્વકર્મા, કચ્છ જિલ્લા પત્રકાર','ભારત સેતુ બ્યુરો, ભુજ-કચ્છ'))
A.crop((0,150,1280,720)).resize((1920,855),Image.LANCZOS).save('bgt.png')
im=base(470,800,790,480);logo(im,300,754,200);d=ImageDraw.Draw(im)
T(d,50,280,'કુકમા',200,RED,680,'lm');T(d,56,412,'તા. ભુજ, જિ. કચ્છ',58,DK,640,'lm');T(d,540,1330,'કારમાં હત્યા, પણ',150,DK,1000);T(d,540,1500,'પહેલો પ્લાન શું હતો?',190,RED,1000);desk(d,540,1630)
for n in('2_YouTube_Short','3_Instagram'): im.save(f'{n}_{NM}_Cover.jpg',quality=94)
im=Image.new('RGB',(1080,1920),'white');d=ImageDraw.Draw(im);d.rectangle((0,0,1080,16),fill=RED);logo(im,340,370,36)
d.rounded_rectangle((50,350,560,430),14,fill=RED);d.text((305,392),'કુકમા, જિ. કચ્છ',font=F(46),fill='white',anchor='mm')
h=750;p=ImageOps.fit(A,(980,h),centering=(.45,.5));m=Image.new('L',(980,h));ImageDraw.Draw(m).rounded_rectangle((0,0,979,h-1),24,fill=255);im.paste(p,(50,455),m)
T(d,540,1290,'કુકમા પાસે કારમાં હત્યા',110,DK,1000);T(d,540,1430,'ચાર આરોપી ઝડપાયા!',150,RED,1000)
for i,x in enumerate(['રતનાલના કાનજી માતા (આહીર)ની હત્યા','પોલીસ: પૈસાની લેતીદેતી, ₹1 લાખ લેવા બોલાવ્યા','સવાલ: ગુના પહેલાં કાયદાનો ડર કેમ નહીં?']):
    y=1535+i*58;d.ellipse((60,y-10,80,y+10),fill=RED);T(d,104,y+3,x,46,(75,75,82),910,'lm',0)
desk(d,540,1698);d.rectangle((0,1815,1080,1920),fill=RED);d.text((540,1870),'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',font=F(50,0),fill='white',anchor='mm')
im.save(f'4_WhatsApp_Plate_{NM}.jpg',quality=94)
o=Image.new('RGB',(1920,720),'gray')
for i,(n,s) in enumerate(((N1,(1080,608)),(f'2_YouTube_Short_{NM}_Cover.jpg',(405,720)),(f'4_WhatsApp_Plate_{NM}.jpg',(405,720)))): o.paste(Image.open(n).resize(s,Image.LANCZOS),((0,1090,1505)[i],0))
o.save('tt.jpg')
