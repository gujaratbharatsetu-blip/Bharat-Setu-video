from common import *
def still(src,t,w,h): return ImageOps.fit(frames(src,t,.1,'scale=848:478',848,478)[0],(w,h),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,70,2))
def thumb():
    im=Image.new('RGB',(1280,720),(251,250,247))
    m=Image.new('L',(820,720),255);dm=ImageDraw.Draw(m)
    for x in range(200): dm.line((x,0,x,720),fill=int(255*x/200))
    im.paste(still('a',2,820,720),(460,0),m)
    k=kas(520);put(im,k,1280-k.width-10,660-k.height)
    d=ImageDraw.Draw(im)
    d.text((36,105),'હાથસણી',font=F(130),fill=RED,anchor='lm');d.text((44,212),'તા. સાવરકુંડલા  •  જિ. અમરેલી',font=F(36),fill=DK,anchor='lm')
    d.text((42,325),'રોડ છે કે',font=F(82),fill=DK,anchor='lm');d.text((36,455),'કપચીનું',font=F(138),fill=RED,anchor='lm');d.text((36,595),'ગોડાઉન?',font=F(138),fill=RED,anchor='lm')
    d.rectangle((0,660,1280,720),fill=NAVY);d.text((30,690),'અહેવાલ: અસ્લમ ગાહા, અમરેલી સહયોગી પત્રકાર',font=F(30),fill=WH,anchor='lm')
    put(im,lg(250),1000,10);return im
def tall(H,foot):
    W=1080;im=Image.new('RGB',(W,H),(251,250,247));top=480 if H>1500 else 450
    m=Image.new('L',(W,H-top),255);dm=ImageDraw.Draw(m)
    for y in range(110): dm.line((0,y,W,y),fill=int(255*y/110))
    im.paste(still('a',2,W,H-top),(0,top),m)
    y0=250 if H>1500 else 0
    k=kas(int(H*.30));put(im,k,W-k.width-20,H-(380 if H>1500 else 140)-k.height)
    d=ImageDraw.Draw(im)
    d.text((44,y0+110),'હાથસણી',font=F(140),fill=RED,anchor='lm');d.text((50,y0+212),'તા. સાવરકુંડલા  •  જિ. અમરેલી',font=F(40),fill=DK,anchor='lm')
    d.text((50,y0+305),'રોડ છે કે',font=F(72),fill=DK,anchor='lm');d.text((46,y0+410),'કપચીનું ગોડાઉન?',font=F(104),fill=RED,anchor='lm')
    if foot:
        d.rectangle((0,H-140,W,H-72),fill=NAVY);d.text((540,H-106),'અહેવાલ: અસ્લમ ગાહા, અમરેલી સહયોગી પત્રકાર',font=F(34),fill=WH,anchor='mm')
        d.rectangle((0,H-72,W,H),fill=RED);d.text((540,H-36),'પૂરો અહેવાલ: YouTube પર ભારત સેતુ ન્યૂઝ',font=F(36),fill=WH,anchor='mm')
    put(im,lg(240),815,y0+12 if H>1500 else 12);return im
