import sys,cv2,numpy as np;sys.path.insert(0,'/home/claude/w/repo/tools/thumb_white')
from thumb import *
p=Image.open('isudan_cut.png').convert('RGBA');a=p.getchannel('A').filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1));p.putalpha(a);p.save('cut2.png')
subprocess=__import__('subprocess')
for n,t,flt in (('bg.png','150','crop=250:225:582:235,scale=1300:1170:flags=lanczos,unsharp'),):
    subprocess.run(['ffmpeg','-v','error','-y','-ss',t,'-i','src.mp4','-vf',flt,'-frames:v','1',n],check=True)
toli={}
def nylogo(w,h):
    subprocess.run(['ffmpeg','-v','error','-y','-ss','14','-c:v','libvpx-vp9','-i',R+'assets/brand/newyear_2027/logo_toli_both.webm','-vf',f'scale={w}:{h}','-frames:v','1','-pix_fmt','rgba','nl.png'],check=True);return Image.open('nl.png').convert('RGBA')
def rep(d,cx,y):
    a,b='અહેવાલ','અસ્લમ ગાહા';f=F(42);u=f.getlength(a)+48;v=f.getlength(b)+56;x=cx-(u+v)/2
    d.rounded_rectangle((x,y,x+u+v,y+96),14,fill='white',outline=(205,206,212),width=3);d.rounded_rectangle((x,y,x+u,y+96),14,fill=RED);d.text((x+u/2,y+50),a,font=f,fill='white',anchor='mm');d.text((x+u+v/2,y+50),b,font=f,fill=DK,anchor='mm')
def T(d,x,y,s,z,c,w,an='mm'):
    f=F(z)
    while f.getlength(s)>w: f=F(f.size-2)
    d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=10,stroke_fill='white')
def person(im,ph,x,by):
    q=Image.open('cut2.png');q=q.crop(q.getbbox());q=q.resize((int(q.width*ph/q.height),ph),Image.LANCZOS);G=Image.new('L',im.size);G.paste(q.getchannel('A'),(x,by-ph));im.paste('white',mask=G.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(2)));im.paste(q,(x,by-ph),q)
def bg(w,h):
    b=Image.open('bg.png').convert('RGB');s=max(w/b.width,h/b.height);b=b.resize((round(b.width*s),round(b.height*s)),Image.LANCZOS);return ImageEnhance.Color(b.crop((0,b.height-h,w,b.height))).enhance(1.15)
def fade_h(n,rev=False):
    m=Image.linear_gradient('L').resize((1080,n));return m.rotate(180) if rev else m
# 16:9
im=Image.new('RGB',(1920,1080),'white');im.paste(bg(1300,1080),(620,0));m=np.zeros((1080,1920),np.uint8);m[:]=np.clip((1060-np.arange(1920))/230,0,1)*255;im.paste((255,255,255),mask=Image.fromarray(m))
person(im,800,960,1080);l=nylogo(490,296);im.paste(l,(1422,8),l);d=ImageDraw.Draw(im)
T(d,50,130,'દ્વારકા-કચ્છ',180,RED,840,'lm');T(d,56,270,'જામનગર • પોરબંદર',60,DK,820,'lm');T(d,50,500,'દુષ્કાળ છે...',165,DK,900,'lm');T(d,50,715,'અરજી ક્યાં?',200,RED,900,'lm');rep(d,320,900)
im.save('1_YouTube_Long_Dushkal_Sahay_Thumbnail.jpg',quality=94)
def tall(top,ph,bh):
    im=Image.new('RGB',(1080,1920),'white');im.paste(bg(1080,bh),(0,top));person(im,ph,250,top+bh)
    m=Image.new('L',(1080,1920));m.paste(fade_h(90,True),(0,top));m.paste(fade_h(120),(0,top+bh-120));m.paste(255,(0,top+bh,1080,1920));im.paste((255,255,255),mask=m);return im
# covers
im=tall(530,600,620);d=ImageDraw.Draw(im);l=nylogo(510,308);im.paste(l,(560,195),l)
T(d,50,280,'દ્વારકા',150,RED,480,'lm');T(d,50,415,'કચ્છ',150,RED,480,'lm');T(d,540,1270,'દુષ્કાળ છે...',150,DK,1000);T(d,540,1470,'અરજી ક્યાં?',200,RED,1000);rep(d,540,1620)
im.save('2_YouTube_Short_Dushkal_Sahay_Cover.jpg',quality=94);im.save('3_Instagram_Dushkal_Sahay_Cover.jpg',quality=94)
# WhatsApp plate
im=tall(345,620,660);d=ImageDraw.Draw(im);d.rectangle((0,0,1080,16),fill=RED);l=nylogo(510,308);im.paste(l,(285,30),l)
d.rounded_rectangle((40,370,520,450),14,fill=RED);d.text((280,412),'દેવભૂમિ દ્વારકા • કચ્છ',font=F(38),fill='white',anchor='mm')
T(d,540,1070,'દુષ્કાળ જાહેર, પણ...',105,DK,1000);T(d,540,1230,'કેન્દ્ર પાસે સહાય માગી જ નહીં!',120,RED,1010)
for i,s in enumerate(['5 રાજ્યોએ NDRF પાસે ₹78 હજાર કરોડથી વધુ માગ્યા','લોકસભામાં લેખિત જવાબ: ગુજરાતની માગ નથી','4 જિલ્લાના 23 તાલુકામાં દુષ્કાળ']):
    y=1370+i*80;d.ellipse((50,y-11,72,y+11),fill=RED);T(d,94,y+3,s,44,(70,70,78),950,'lm')
rep(d,540,1640);d.rectangle((0,1800,1080,1920),fill=RED);d.text((540,1862),'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',font=F(50,0),fill='white',anchor='mm')
im.save('4_WhatsApp_Plate_Dushkal_Sahay.jpg',quality=94)
o=Image.new('RGB',(1700,720),'gray')
for x,n,s in ((0,'1_YouTube_Long_Dushkal_Sahay_Thumbnail.jpg',(870,490)),(880,'2_YouTube_Short_Dushkal_Sahay_Cover.jpg',(405,720)),(1290,'4_WhatsApp_Plate_Dushkal_Sahay.jpg',(405,720))): o.paste(Image.open(n).resize(s,Image.LANCZOS),(x,0))
o.save('tt.jpg')
