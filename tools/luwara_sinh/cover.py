import sys;sys.path.insert(0,'/home/claude/bsv/tools/thumb_white')
from thumb import *
white('tbg.png','am_cut.png','લુવારા','તા. સાવરકુંડલા, જિ. અમરેલી',[('રાત્રે 3 વાગ્યે','dark',130,500),('ઘરઆંગણે','red',190,665),('વનરાજા!','red',190,850)],'th.jpg',rep=None,h=640,x=1440,by=1080,cx=.5)
im=Image.open('th.jpg');d=ImageDraw.Draw(im);f=F(36);t='વનમંત્રી અર્જુન મોઢવાડિયા';w=f.getlength(t)+40;d.rounded_rectangle((1900-w,990,1900,1062),12,fill=RED,outline='white',width=4);d.text((1900-w/2,1028),t,font=f,fill='white',anchor='mm')
a,b='અહેવાલ','પત્રકાર રસીદ સુમરા, જાફરાબાદ';u=f.getlength(a)+44;v=f.getlength(b)+48;d.rounded_rectangle((50,975,50+u+v,1053),12,fill='white',outline=(205,206,212),width=3);d.rounded_rectangle((50,975,50+u,1053),12,fill=RED);d.text((50+u/2,1016),a,font=f,fill='white',anchor='mm');d.text((50+u+v/2,1016),b,font=f,fill=DK,anchor='mm')
im.resize((1280,720),Image.LANCZOS).save('1_YouTube_Long_Luwara_Sinh_Thumbnail.jpg',quality=93)
