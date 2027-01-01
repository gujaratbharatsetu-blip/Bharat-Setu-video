from com import *
from rembg import remove,new_session
p=R+'assets/people/mahesh_kaswala_mla_savarkundla.jpg'
cut=remove(Image.open(p).convert('RGB'),session=new_session('u2net_human_seg'));cut=cut.crop(cut.getbbox());cut.save(R+'assets/people/mahesh_kaswala_mla_savarkundla_cutout.png')
logo=logo_frames((400,242),1,off=13)[0]
def thumb():
    im=Image.new('RGB',(1280,720),(251,250,247))
    ph=video('A',28.0,.1,'null',864,496)[0].crop((40,40,496,496)).resize((720,720),Image.LANCZOS)
    ph=ph.filter(ImageFilter.UnsharpMask(2,90,2))
    m=Image.new('L',(720,720),255);dm=ImageDraw.Draw(m)
    for x in range(140): dm.line((x,0,x,720),fill=int(255*x/140))
    im.paste(ph,(560,0),m)
    d=ImageDraw.Draw(im)
    d.text((40,95),'ખોડિયાણા',font=F(122),fill=RED,anchor='lm');d.text((46,190),'તા. સાવરકુંડલા  •  જિ. અમરેલી',font=F(36),fill=DK,anchor='lm')
    d.text((46,305),'રાતે ગામની બજારમાં',font=F(54),fill=DK,anchor='lm');d.text((40,430),'2 ડાલામથ્થા!',font=F(100),fill=RED,anchor='lm')
    d.text((46,560),'ચોકી કોણ કરશે?',font=F(66),fill=DK,anchor='lm')
    d.rectangle((0,645,640,720),fill=NAVY);d.text((30,682),'ભારત સેતુ ન્યૂઝ  •  CCTVમાં કેદ',font=F(30),fill=WH,anchor='lm')
    c=cut.resize((int(cut.width*500/cut.height),500),Image.LANCZOS);put(im,c,1280-c.width+30,220)
    put(im,logo,880,0);return im
if __name__=='__main__': thumb().save('1_YouTube_Long_Thumbnail_Khodiyana.jpg',quality=94)
