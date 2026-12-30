import os
from PIL import Image,ImageDraw,ImageFont
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','')
W,H=1080,1350;RED,NV,DK=(190,14,28),(24,42,110),(42,43,51)
def F(s,b=1): return ImageFont.truetype(R+'tools/fonts/'+('NotoGuj900.ttf' if b else 'Hind700.ttf'),s)
def fit(t,s,w,b=1):
    while F(s,b).getlength(t)>w: s-=2
    return F(s,b)
im=Image.new('RGB',(W,H),'white');d=ImageDraw.Draw(im)
l=Image.open(R+'assets/brand/newyear_2027/Final_Logo_ByeBye2026.png').convert('RGBA');l=l.crop(l.getbbox())
l=l.resize((520,round(l.height*520/l.width)),Image.LANCZOS);im.paste(l,(W-535,14),l)
d.rounded_rectangle((40,70,440,200),18,fill=RED);d.text((240,138),'મોરબી',font=F(76),fill='white',anchor='mm')
d.text((44,250),'નવી દિલ્હી • સંસદ ભવન',font=fit('નવી દિલ્હી • સંસદ ભવન',40,460),fill=NV,anchor='lm')
y=14+l.height
def c(y,t,s,col,b=1): d.text((W/2,y),t,font=fit(t,s,1000,b),fill=col,anchor='mm')
c(y+75,'મોરબીના મેયરની',92,DK)
c(y+200,'વડાપ્રધાન સાથે મુલાકાત',104,RED)
p=Image.open(R+'assets/photos/morbi_mayor_pm/morbi_mayor_sansad_group_2026-12.jpg').convert('RGB').crop((30,60,1575,630))
ph=round(p.height*W/p.width);py=y+265;im.paste(p.resize((W,ph),Image.LANCZOS),(0,py))
d.rectangle((0,py-8,W,py),fill=RED);d.rectangle((0,py+ph,W,py+ph+8),fill=NV)
t=py+ph+8
c(t+58,'શ્રી ઉત્તમભાઈ સુરાણીએ વડાપ્રધાન',48,DK)
c(t+118,'શ્રી નરેન્દ્રભાઈ મોદીજીની કરી શુભેચ્છા મુલાકાત',48,DK)
c(t+188,'મોરબી અને વાણંદ સમાજનું ગૌરવ વધ્યું',52,RED)
d.rectangle((0,H-90,W*0.62,H),fill=NV);d.rectangle((W*0.62,H-90,W,H),fill=RED)
a='રિપોર્ટર : નયનભાઈ રાવરાણી';d.text((30,H-44),a,font=fit(a,42,610),fill='white',anchor='lm')
d.text((W*0.81,H-44),'ભારત સેતુ ન્યૂઝ',font=fit('ભારત સેતુ ન્યૂઝ',40,370),fill='white',anchor='mm')
print(y,py,ph,t)
im.save(R+'assets/photos/morbi_mayor_pm/morbi_mayor_instagram_4x5.jpg',quality=95)
