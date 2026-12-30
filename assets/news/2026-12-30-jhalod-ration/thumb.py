import sys,cv2,numpy as np;sys.path.insert(0,'/home/claude/w/repo/tools/thumb_white')
import subprocess
from thumb import *
p=Image.open('mla_cut.png').convert('RGBA');a=p.getchannel('A').filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1));p.putalpha(a);p.save('cut2.png')
Image.open('bg.jpg').save('bg.png')
toli={}
def nylogo(w,h):
    subprocess.run(['ffmpeg','-v','error','-y','-ss','14','-c:v','libvpx-vp9','-i',R+'assets/brand/newyear_2027/logo_toli_both.webm','-vf',f'scale={w}:{h}','-frames:v','1','-pix_fmt','rgba','nl.png'],check=True);return Image.open('nl.png').convert('RGBA')
def rep(d,cx,y):
    a,b='અહેવાલ','કિશોર ડબગર, દાહોદ જિલ્લા પત્રકાર';f=F(42);u=f.getlength(a)+48;v=f.getlength(b)+56;x=cx-(u+v)/2
    d.rounded_rectangle((x,y,x+u+v,y+96),14,fill='white',outline=(205,206,212),width=3);d.rounded_rectangle((x,y,x+u,y+96),14,fill=RED);d.text((x+u/2,y+50),a,font=f,fill='white',anchor='mm');d.text((x+u+v/2,y+50),b,font=f,fill=DK,anchor='mm')
def T(d,x,y,s,z,c,w,an='mm'):
    f=F(z)
    while f.getlength(s)>w: f=F(f.size-2)
    d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=10,stroke_fill='white')
def person(im,ph,x,by):
    q=Image.open('mla_cut.png').convert('RGBA');q=q.crop(q.getbbox());q=q.resize((int(q.width*ph/q.height),ph),Image.LANCZOS);G=Image.new('L',im.size);G.paste(q.getchannel('A'),(x,by-ph));im.paste('white',mask=G.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(2)));im.paste(q,(x,by-ph),q)
def bg(w,h):
    o=Image.open('/mnt/user-data/uploads/02c04869-image.jpg').convert('RGB')
    box=(650,0,1600,790) if w==1300 else (500,120,1600,120+round(1100*h/w))
    return ImageEnhance.Color(o.crop(box).resize((w,h),Image.LANCZOS)).enhance(1.15)
def fade_h(n,rev=False):
    m=Image.linear_gradient('L').resize((1080,n));return m.rotate(180) if rev else m
# 16:9
im=Image.new('RGB',(1920,1080),'white');im.paste(bg(1300,1080),(620,0));m=np.zeros((1080,1920),np.uint8);m[:]=np.clip((1060-np.arange(1920))/230,0,1)*255;im.paste((255,255,255),mask=Image.fromarray(m))
l=nylogo(490,296);im.paste(l,(1422,8),l);d=ImageDraw.Draw(im)
T(d,50,130,'ઝાલોદ-લીમડી',180,RED,860,'lm');T(d,56,270,'જિલ્લો દાહોદ',64,DK,820,'lm');T(d,50,500,'1 જાન્યુઆરીથી',165,DK,900,'lm');T(d,50,715,'રેશન અટકશે?',200,RED,900,'lm');rep(d,500,900)
im.save('1_YouTube_Long_Jhalod_Ration_Thumbnail.jpg',quality=94)
def tall(top,ph,bh):
    im=Image.new('RGB',(1080,1920),'white');im.paste(bg(1080,bh),(0,top));
    m=Image.new('L',(1080,1920));m.paste(fade_h(90,True),(0,top));m.paste(fade_h(120),(0,top+bh-120));m.paste(255,(0,top+bh,1080,1920));im.paste((255,255,255),mask=m);return im
# covers
im=tall(530,600,620);d=ImageDraw.Draw(im);l=nylogo(510,308);im.paste(l,(560,195),l)
T(d,50,280,'ઝાલોદ',150,RED,480,'lm');T(d,50,415,'લીમડી',150,RED,480,'lm');T(d,540,1270,'1 જાન્યુઆરીથી',150,DK,1000);T(d,540,1470,'રેશન અટકશે?',200,RED,1000);rep(d,540,1620)
im.save('2_YouTube_Short_Jhalod_Ration_Cover.jpg',quality=94);im.save('3_Instagram_Jhalod_Ration_Cover.jpg',quality=94)
# WhatsApp plate
im=tall(345,620,660);d=ImageDraw.Draw(im);d.rectangle((0,0,1080,16),fill=RED);l=nylogo(510,308);im.paste(l,(285,30),l)
d.rounded_rectangle((40,370,520,450),14,fill=RED);d.text((280,412),'ઝાલોદ • લીમડી • દાહોદ',font=F(38),fill='white',anchor='mm')
T(d,540,1070,'રેશન દુકાનદારોની ચીમકી',105,DK,1000);T(d,540,1230,'1 જાન્યુઆરીથી અસહકાર!',120,RED,1010)
for i,s in enumerate(['ઝાલોદના ધારાસભ્યને આવેદનપત્ર','માંગ: કમિશન વધારો, 97% શરત રદ','31 ડિસેમ્બર સુધીમાં ઉકેલ નહીં તો આંદોલન']):
    y=1370+i*80;d.ellipse((50,y-11,72,y+11),fill=RED);T(d,94,y+3,s,44,(70,70,78),950,'lm')
rep(d,540,1640);d.rectangle((0,1800,1080,1920),fill=RED);d.text((540,1862),'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',font=F(50,0),fill='white',anchor='mm')
im.save('4_WhatsApp_Plate_Jhalod_Ration.jpg',quality=94)
o=Image.new('RGB',(1700,720),'gray')
for x,n,s in ((0,'1_YouTube_Long_Jhalod_Ration_Thumbnail.jpg',(870,490)),(880,'2_YouTube_Short_Jhalod_Ration_Cover.jpg',(405,720)),(1290,'4_WhatsApp_Plate_Jhalod_Ration.jpg',(405,720))): o.paste(Image.open(n).resize(s,Image.LANCZOS),(x,0))
o.save('tt.jpg')
