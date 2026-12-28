import sys,subprocess;sys.path.insert(0,'/home/claude/repo/tools/thumb_white')
from thumb import *
import cv2
N='Babarkot_Sinh_Bhag2';PP='acc.png'
def still(t): 
    c=cv2.VideoCapture('lion.mp4');c.set(1,int(t*30));return c.read()[1]
def sharp(a,k):
    a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_LANCZOS4);return cv2.addWeighted(a,1.55,cv2.GaussianBlur(a,(0,0),4),-.55,0)
f=cv2.copyMakeBorder(still(9.2),0,0,0,200,cv2.BORDER_REFLECT);x0,y0=82,250;cv2.imwrite('bgl.png',sharp(f[y0:y0+360,x0:x0+433],4))
f=still(9.2);cv2.imwrite('bgt.png',sharp(f[250:250+214,0:480],4))
BH=('bgl.png',PP,'બાબરકોટ','તા. જાફરાબાદ, જિ. અમરેલી')
white(*BH,[('ધોકાવાળાની','dark',165,440),('ધરપકડ!','red',260,660)],f'1_YouTube_Long_{N}_Thumbnail.jpg',h=880,x=1290,by=1100)
white(*BH,[('સાવજ સામે ધોકો,','dark',150,440),('પછી શું થયું?','red',200,660)],'end_card.jpg',h=880,x=1290,by=1100)
def chip(im,x,y,z=64):
    d=ImageDraw.Draw(im);t='ભાગ 2';f=F(z);w=int(f.getlength(t))+70;h=int(z*1.7);d.rounded_rectangle((x,y,x+w,y+h),18,fill=DK);d.text((x+w/2,y+h/2+4),t,font=f,fill='white',anchor='mm')
im=Image.open(f'1_YouTube_Long_{N}_Thumbnail.jpg');chip(im,50,850,90);im.save(f'1_YouTube_Long_{N}_Thumbnail.jpg',quality=94)
import re
src=subprocess.run(['git','-C','/home/claude/pub','show','HEAD:tools/khapat_mati/cover.py'],capture_output=True,text=True).stdout
exec(src[src.index('def edge('):src.index("im=base(400")].replace("1080-p.width+20","PX"))
PX=590;im=base(440,700,760,590);logo(im,300,754,170);d=ImageDraw.Draw(im)
T(d,50,280,'બાબરકોટ',190,RED,640,'lm');T(d,56,412,'તા. જાફરાબાદ, જિ. અમરેલી',58,DK,680,'lm');T(d,540,1360,'સાવજ સામે ધોકો,',140,DK,1000);T(d,540,1540,'પછી શું થયું?',200,RED,1000);chip(im,425,1670,70)
for n in('2_YouTube_Short','3_Instagram'): im.save(f'{n}_{N}_Cover.jpg',quality=94)
PX=620;im=base(330,630,740,400);d=ImageDraw.Draw(im);d.rectangle((0,0,1080,16),fill=RED);logo(im,340,370,36)
d.rounded_rectangle((30,340,560,412),12,fill=RED);d.text((295,378),'બાબરકોટ, જાફરાબાદ | ભાગ 2',font=F(38),fill='white',anchor='mm')
T(d,540,1140,'સાવજ સામે ધોકો,',115,DK,1000);T(d,540,1300,'હવે ધરપકડ!',165,RED,1000)
for i,s in enumerate(['જાફરાબાદ વનવિભાગે આરોપી સામે ગુનો નોંધ્યો','વીડિયો વાયરલ થયા બાદ RFOએ આદેશ આપ્યો','આરોપીને કોર્ટમાં રજૂ કરવા લઈ જવાયો','સવાલ: વનવિભાગનું પેટ્રોલિંગ ક્યાં હતું?']):
    y=1425+i*82;d.ellipse((60,y-11,82,y+11),fill=RED);T(d,106,y+3,s,50,(75,75,82),910,'lm',0)
d.rectangle((0,1800,1080,1920),fill=RED);d.text((540,1862),'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',font=F(50,0),fill='white',anchor='mm')
im.save(f'4_WhatsApp_Plate_{N}.jpg',quality=94)
o=Image.new('RGB',(1700,720),'gray')
for i,(n,s) in enumerate(((f'1_YouTube_Long_{N}_Thumbnail.jpg',(870,490)),(f'2_YouTube_Short_{N}_Cover.jpg',(405,720)),(f'4_WhatsApp_Plate_{N}.jpg',(405,720)))): o.paste(Image.open(n).resize(s,Image.LANCZOS),((0,880,1290)[i],0))
o.save('tt.jpg')
