# thumbnail, covers and WhatsApp plate for the Sanjeli liquor truck
import sys;sys.path.insert(0,'/home/claude/repo/tools/thumb_white')
from thumb import *
from PIL import ImageOps
tm=Image.open('team_photo.jpg').convert('RGB');HSC=R+'assets/people/harsh_sanghavi_dycm_cutout.png'
import numpy as np
_p=Image.open(HSC).convert('RGBA');_p=_p.crop(_p.getbbox());_a=np.array(_p);_a[...,3]=(_a[...,3]*np.clip(np.arange(_p.width)/170,0,1)[None,:]).astype(np.uint8);_a[:,:2,3]=np.maximum(_a[:,:2,3],1);HSC='hs_feather.png';Image.fromarray(_a).save(HSC)
b=tm.crop((0,780,480,1420));b=b.resize((1440,1920),Image.LANCZOS).filter(ImageFilter.UnsharpMask(3,60));b.save('bgl.png');b.save('bgt.png')
NM='Sanjeli_Daru';N1=f'1_YouTube_Long_{NM}_Thumbnail.jpg'
white('bgl.png',HSC,'સંજેલી','તા. સંજેલી, જિ. દાહોદ',[('ટ્રકમાં ચોરખાનું!','dark',130,420),('હર્ષભાઈ,','red',190,590),('જવાબ આપો!','red',190,785)],N1,rep=('કિશોર ડબગર','દાહોદ જિલ્લા પત્રકાર'),h=1660,x=850,by=1775,cx=.2)
s=open('/home/claude/repo/tools/anjar_king/cover.py').read();exec(s[s.index('def edge('):s.index('im=base(470')].replace('(1080-p.width)//2+30','PX').replace('PP','HSC').replace('એન. વિશ્વકર્મા, કચ્છ જિલ્લા પત્રકાર','કિશોર ડબગર, દાહોદ જિલ્લા પત્રકાર'))
PX=60;im=base(470,1420,790,480);logo(im,300,754,200);d=ImageDraw.Draw(im)
T(d,50,280,'સંજેલી',200,RED,680,'lm');T(d,56,412,'તા. સંજેલી, જિ. દાહોદ',58,DK,640,'lm');T(d,540,1330,'ટ્રકમાં ચોરખાનું!',150,DK,1000);T(d,540,1500,'હર્ષભાઈ, જવાબ આપો!',190,RED,1000);desk(d,540,1630)
for n in('2_YouTube_Short','3_Instagram'): im.save(f'{n}_{NM}_Cover.jpg',quality=94)
im=Image.new('RGB',(1080,1920),'white');d=ImageDraw.Draw(im);d.rectangle((0,0,1080,16),fill=RED);logo(im,340,370,36)
d.rounded_rectangle((50,350,600,430),14,fill=RED);d.text((325,392),'સંજેલી, જિ. દાહોદ',font=F(46),fill='white',anchor='mm')
p=tm.crop((0,430,1960,1659-50));h=750;p=ImageOps.fit(p,(980,h),centering=(.6,.4));m=Image.new('L',(980,h));ImageDraw.Draw(m).rounded_rectangle((0,0,979,h-1),24,fill=255);im.paste(p,(50,455),m)
T(d,540,1290,'ટ્રકના ચોરખાનામાંથી',110,DK,1000);T(d,540,1430,'18,864 બોટલ દારૂ!',150,RED,1000)
for i,x in enumerate(['દાહોદ LCBએ ₹40.50 લાખનો મુદ્દામાલ કબજે કર્યો','બાડમેર (રાજસ્થાન)નો ડ્રાઇવર ઝડપાયો','સવાલ: દારૂ મંગાવનાર ક્યારે પકડાશે?']):
    y=1535+i*58;d.ellipse((60,y-10,80,y+10),fill=RED);T(d,104,y+3,x,46,(75,75,82),910,'lm',0)
desk(d,540,1698);d.rectangle((0,1815,1080,1920),fill=RED);d.text((540,1870),'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',font=F(50,0),fill='white',anchor='mm')
im.save(f'4_WhatsApp_Plate_{NM}.jpg',quality=94)
o=Image.new('RGB',(1920,720),'gray')
for i,(n,s) in enumerate(((N1,(1080,608)),(f'2_YouTube_Short_{NM}_Cover.jpg',(405,720)),(f'4_WhatsApp_Plate_{NM}.jpg',(405,720)))): o.paste(Image.open(n).resize(s,Image.LANCZOS),((0,1090,1505)[i],0))
o.save('tt.jpg')
