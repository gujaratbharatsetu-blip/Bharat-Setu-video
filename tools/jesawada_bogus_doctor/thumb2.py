# long-video thumbnail with the accused and PI Rana, each with a name tag so nobody mixes them up
import sys;sys.path.insert(0,'/home/claude/repo/tools/thumb_white')
from thumb import *
O='1_YouTube_Long_Jesawada_Bogus_Doctor_Thumbnail.jpg';P=R+'assets/people/'
white('bgt.png',P+'sj_rana_pi_sog_dahod_cutout.png','જેસાવાડા','તા. ગરબાડા, જિ. દાહોદ',[('ડિગ્રી વગરનો ડોક્ટર?','dark',150,410),('પોલીસની કલમો','red',170,560),('નરમ કેમ?','red',230,745)],O,rep=('કિશોર ડબગર','દાહોદ જિલ્લા પત્રકાર'),h=830,x=1270,by=1085,cx=.1)
im=Image.open(O).convert('RGB');p=Image.open(P+'jesawada_accused_kalidas_haldar_cutout.png').convert('RGBA');p=p.crop(p.getbbox());h=600;p=p.resize((int(p.width*h/p.height),h),Image.LANCZOS);x,y=875,1085-h
G=Image.new('L',im.size);G.paste(p.getchannel('A'),(x,y));im.paste('white',mask=G.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(2)));im.paste(p,(x,y),p);d=ImageDraw.Draw(im)
def tag(cx,cy,t,c):
    f=F(44);w=f.getlength(t)+44;d.rounded_rectangle((cx-w/2,cy-38,cx+w/2,cy+38),12,fill=c,outline='white',width=4);d.text((cx,cy+3),t,font=f,fill='white',anchor='mm')
tag(1125,1020,'આરોપી',RED);tag(1640,1020,'પી.આઈ. એસ.જે. રાણા',(16,66,140));im.save(O,quality=94)
