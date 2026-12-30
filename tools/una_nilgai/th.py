import sys;R='/home/claude/repo/';sys.path.insert(0,R+'tools/thumb_white')
from thumb import *
white('b1.png',R+'assets/people/nitin_gadkari_cutout.png','ઉના','તા. ઉના, જિ. ગીર સોમનાથ',[('નીલગાય આડે આવી,','dark',96,420),('કારનો','red',170,590),('કચ્ચરઘાણ!','red',170,770)],'1_YouTube_Long_Una_Nilgai_Thumbnail.jpg',rep=('રસીદ સુમરા','અમરેલી જિલ્લા પત્રકાર'),h=640,x=1330,by=1085,cx=.5)
im=Image.open('1_YouTube_Long_Una_Nilgai_Thumbnail.jpg');d=ImageDraw.Draw(im);f=F(52);s='ગડકરી સાહેબ, જવાબ?';w=f.getlength(s)+56
d.rounded_rectangle((1895-w,975,1895,1065),16,fill=RED,outline='white',width=4);d.text((1895-w/2,1022),s,font=f,fill='white',anchor='mm');im.save('1_YouTube_Long_Una_Nilgai_Thumbnail.jpg',quality=94)
