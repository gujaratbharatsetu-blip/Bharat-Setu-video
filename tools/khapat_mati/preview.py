import jb,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
R=jb.R
def logo0(w):
    l=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");l=l.crop(l.getbbox());w=int(w*.80);l=l.resize((w,int(l.height*w/l.width)),3)
    im=Image.new("RGBA",(l.width+30,l.height+30));s=Image.new("RGBA",im.size);s.paste((0,0,0,150),(15,18),l.getchannel("A"));im=s.filter(ImageFilter.GaussianBlur(7));im.alpha_composite(l,(15,15));return [np.array(im)]
jb.santa=logo0
from jb import *
T=Theme(False,"ખાપટ, તા. ઉના, જિ. ગીર સોમનાથ");rd=lambda p:cv2.imread(R+p)
trac=rd('assets/photos/khapat_mati/khapat_tractor_trolley_still.png')[90:359]
def person(cut,bg,h,l1,segs,out,cx=.5,cy=.5,z=1.,soft=0):
    fr=cv2.GaussianBlur(T.fit(bg,cx,cy,z),(0,0),5);fr=cv2.convertScaleAbs(fr,alpha=.8,beta=25)
    p=Image.open(R+cut).convert('RGBA');p=p.crop(p.getbbox());p=p.resize((int(p.width*h/p.height),h),3);a=np.array(p)
    if soft: p.putalpha(Image.fromarray((np.array(p.getchannel('A'))*np.clip(np.minimum(np.arange(p.width),np.arange(p.width)[::-1])/110,0,1)).astype(np.uint8)));a=np.array(p)
    e=Image.new('L',(p.width+40,h+40));e.paste(p.getchannel('A'),(20,20));e=e.filter(ImageFilter.MaxFilter(9));w=Image.new('RGBA',e.size,'white');w.putalpha(e)
    if soft: w.putalpha(0)
    X=(T.W-p.width)//2;Y=T.H-T.bh-h+(0 if h<970 else h-960);T.blit(fr,np.array(w),X-20,Y-20);T.blit(fr,a,X,Y);fin(fr,l1,segs,out)
def fin(fr,l1,segs,out):
    T.blit(fr,T.ov,0,0);T.logo(fr,0);c=T.card(l1,segs);T.blit(fr,c,(T.W-c.shape[1])//2,T.H-T.bh-c.shape[0]-22);cv2.imwrite(out,fr)
person('assets/people/bhupendra_patel_cm_cutout.png',trac,930,'ખાતું કોની પાસે?',[('મુખ્યમંત્રી ',0),('ભૂપેન્દ્રભાઈ પટેલ',1)],'/tmp/p1.png')
sd=rd('assets/places/gir_somnath/una_police_station.jpg')[40:524,200:1060]
person('assets/people/harsh_sanghavi_dycm_cutout.png',sd,1300,'ટ્રેક્ટર દેખાયું?',[('ગૃહ ખાતું: ',0),('હર્ષભાઈ સંઘવી',1)],'/tmp/p2.png',soft=1)
fin(T.fit(rd('assets/places/gir_somnath/jilla_seva_sadan_gir_somnath.jpg')[137:],.5,.5),'હાજર કે ગેરહાજર?',[('જિલ્લા સેવા સદન, ',0),('ગીર સોમનાથ',1)],'/tmp/p3.png')
fin(T.fit(sd,.5,.4),'હાજર કે ગેરહાજર?',[('પોલીસ સ્ટેશન, ',0),('ઉના',1)],'/tmp/p4.png')
q=[cv2.resize(cv2.imread(f'/tmp/p{i}.png'),(960,540),interpolation=cv2.INTER_AREA) for i in(1,2,3,4)];g=np.full((1090,1930,3),255,np.uint8);g[:540,:960]=q[0];g[:540,970:]=q[1];g[550:,:960]=q[2];g[550:,970:]=q[3];cv2.imwrite('/tmp/Khapat_Frames.jpg',g)
