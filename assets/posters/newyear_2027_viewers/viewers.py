import os
here=os.path.dirname(os.path.abspath(__file__))
C=here+'/../newyear_2027_letters/common.py'
exec(open(C).read().replace('__file__',repr(C)).split('import textwrap')[0])
i=9
exec(textwrap.dedent(header) if 'textwrap' in dir() else __import__('textwrap').dedent(header))
def t(x,y,s,size=43,w=700,col=INK,anchor='lm',mw=1434): d.text((x,y),s,font=fit(s,size,mw,w),fill=col,anchor=anchor)
t(90,470,'ક્રમાંક: BSN/2027/09',34,700)
t(1564,470,'તા. 1 જાન્યુઆરી 2027',34,700,INK,'rm')
t(W//2,580,'નૂતન વર્ષાભિનંદન 2027',84,900,RED,'mm')
d.line([(560,650),(1094,650)],fill=SAF,width=6)
t(110,750,'પ્રતિ,',38)
t(110,825,'ભારત સેતુના વ્હાલા દર્શકો',70,900,NAVY)
t(110,900,'આખું ગુજરાત',40,700,RED)
t(110,1040,'પ્રિય દર્શક મિત્રો,',48,900)
def para(ls,y,col=INK,w=700):
    for l in ls: t(110,y,l,43,w,col); y+=68
    return y+32
y=para(['ભારત સેતુ પરિવાર તરફથી આપને અને આપના પરિવારને','નવા વર્ષ 2027ની હાર્દિક શુભકામનાઓ.'],1130)
y=para(['આપનો પ્રેમ અને સાથ જ અમારી સાચી મૂડી છે.','આપના ગામનો સવાલ અમે સીધો પૂછતા રહીશું.','કોઈ પ્રશ્ન હોય તો અમને WhatsApp કરો.'],y,NAVY,900)
y=para(['સત્ય સાથે ઊભા રહેવું અને લોકોનો અવાજ બનવું,','એ જ આપણા સૌનો સંકલ્પ. ઈશ્વર આપને સારું સ્વાસ્થ્ય,','સુખ અને સમૃદ્ધિ આપે.'],y)
mw=470;k=mw/(max(xs)-min(xs));mh=int((max(ys)-min(ys))*k)
g3=Image.new('RGBA',(mw*3,mh*3));gd=ImageDraw.Draw(g3)
for v in P.values():
    for p in v: gd.polygon([((x-min(xs))*k*3,(y_-min(ys))*k*3) for x,y_ in p],fill=RED,outline=(255,255,255))
mp=g3.resize((mw,mh),Image.LANCZOS);im.paste(mp,(90,1790),mp)
t(325,1790+mh+28,'આપનું ગુજરાત',34,900,RED,'mm')
cx,cy=870,1980
for r,wd in [(125,7),(108,3)]: d.ellipse([cx-r,cy-r,cx+r,cy+r],outline=NAVY,width=wd)
t(cx,cy-50,'ભારત સેતુ',34,900,NAVY,'mm');t(cx,cy+5,'2027',58,900,RED,'mm');t(cx,cy+58,'નવું વર્ષ',30,900,NAVY,'mm')
t(1560,1930,'સ્નેહ સહ,',40,700,INK,'rm')
t(1560,2010,'આશિષ વઘાસિયા',52,900,NAVY,'rm')
t(1560,2078,'ફાઉન્ડર, ભારત સેતુ ન્યુઝ',34,700,RED,'rm')
exec(__import__('textwrap').dedent(footer))
im.save(here+'/BharatSetu_Darshak_Patra_2027.jpg',quality=94,dpi=(200,200))
im.save(here+'/BharatSetu_Darshak_Patra_2027.pdf',resolution=200)
