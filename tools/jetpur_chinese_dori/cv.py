import sys;sys.path.insert(0,'/home/claude/bsv/tools/thumb_white')
from thumb import *
PP=R+'assets/people/harsh_sanghavi_dycm_cutout.png'
src=open('/home/claude/repo/tools/syed_rajpara_gatar/cover.py').read()
exec(src[src.index("def edge("):src.index("def desk(")])
exec(src[src.index("def base("):src.index("NM=")])
def desk(d,cx,y):
    a,b='અહેવાલ','ભારત સેતુ ન્યુઝ ડેસ્ક, જેતપુર';f=F(42);u=f.getlength(a)+48;v=f.getlength(b)+56;x=cx-(u+v)/2
    d.rounded_rectangle((x,y,x+u+v,y+96),14,fill='white',outline=(205,206,212),width=3);d.rounded_rectangle((x,y,x+u,y+96),14,fill=RED);d.text((x+u/2,y+50),a,font=f,fill='white',anchor='mm');d.text((x+u+v/2,y+50),b,font=f,fill=DK,anchor='mm')
NM='Jetpur_Chinese_Dori'
im=base(400,840,870,540);logo(im,290,760,70);d=ImageDraw.Draw(im)
T(d,50,280,'જેતપુર',190,RED,980,'lm');T(d,56,412,'જિ. રાજકોટ',54,DK,980,'lm');T(d,540,1340,'ફિરકી પકડાઈ,',140,DK,1000);T(d,540,1500,'મોકલી કોણે?',180,RED,1000);desk(d,540,1625)
for p in ('2_YouTube_Short','3_Instagram'): im.save(f'{p}_{NM}_Cover.jpg',quality=94)
im=base(330,720,740,420);d=ImageDraw.Draw(im);d.rectangle((0,0,1080,16),fill=RED);logo(im,340,370,36)
d.rounded_rectangle((30,360,500,440),14,fill=RED);d.text((265,402),'જેતપુર, જિ. રાજકોટ',font=F(46),fill='white',anchor='mm')
T(d,540,1130,'194 ચાઈનીઝ ફિરકી પકડાઈ!',105,DK,1000);T(d,540,1292,'મોકલી કોણે?',160,RED,1000)
for i,t in enumerate(['કુલ કિંમત ₹77,600','4 શખ્સો સામે કાર્યવાહી: પોલીસ','કામગીરી: જેતપુર સિટી પોલીસ']):
    y=1410+i*72;d.ellipse((60,y-11,82,y+11),fill=RED);T(d,106,y+3,t,48,(75,75,82),910,'lm',0)
desk(d,540,1650);d.rectangle((0,1800,1080,1920),fill=RED);d.text((540,1862),'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',font=F(50,0),fill='white',anchor='mm')
im.save(f'4_WhatsApp_Plate_{NM}.jpg',quality=94)
