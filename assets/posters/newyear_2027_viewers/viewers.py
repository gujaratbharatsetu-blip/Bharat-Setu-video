import os
here=os.path.dirname(os.path.abspath(__file__))
C=here+'/../newyear_2027_letters/common.py'
exec(open(C).read().replace('__file__',repr(C)).split('import textwrap')[0])
logo=Image.open(R+'assets/brand/newyear_2027/Final_Logo_Welcome2027.png').convert('RGBA');logo=logo.crop(logo.getbbox())
i=0
exec(textwrap.dedent(header) if 'textwrap' in dir() else __import__('textwrap').dedent(header))
def t(x,y,s,size=43,w=700,col=INK,anchor='lm',mw=1434): d.text((x,y),s,font=fit(s,size,mw,w),fill=col,anchor=anchor)
t(110,475,'ભારત સેતુના દર્શકો માટે',34,900,NAVY)
t(1564,475,'તા. 1 જાન્યુઆરી 2027',34,700,INK,'rm')
t(W//2,590,'નૂતન વર્ષાભિનંદન 2027',92,900,RED,'mm')
d.line([(560,665),(1094,665)],fill=SAF,width=6)
t(110,770,'વ્હાલા દર્શક મિત્રો,',56,900,NAVY)
def para(ls,y,col=INK,w=700):
    for l in ls: t(110,y,l,43,w,col); y+=68
    return y+38
y=para(['ભારત સેતુ પરિવાર તરફથી આપને અને આપના પરિવારને','નવા વર્ષ 2027ની હાર્દિક શુભકામનાઓ.'],870)
y=para(['આપે અમારા સમાચાર જોયા, કોમેન્ટ કરી, આગળ મોકલ્યા અને','અમારી ભૂલ પણ બતાવી. આપનો આ પ્રેમ જ અમારી સાચી મૂડી છે.'],y)
y=para(['નવા વર્ષમાં અમારો સંકલ્પ છે કે ગામનો ખાડો હોય કે','ગાંધીનગરનો વાયદો, આપનો સવાલ અમે સીધો પૂછીશું.'],y,NAVY,900)
y=para(['આપના ગામ કે વિસ્તારમાં કોઈ પ્રશ્ન હોય તો ફોટો કે વિડિયો','સાથે અમને WhatsApp કરો. ખરાઈ કરીને અમે તેને વાચા આપીશું.'],y)
y=para(['ઈશ્વર આપને સારું સ્વાસ્થ્ય, સુખ અને સમૃદ્ધિ આપે.'],y)
# tip box
by=y+10
d.rounded_rectangle([110,by,1544,by+175],radius=28,fill=(253,238,236),outline=RED,width=4)
t(W//2,by+58,'“તમારા ગામનું સત્ય, ભારત સેતુ પર”',56,900,RED,'mm',1360)
t(W//2,by+130,'WhatsApp: 93263 58974',42,900,NAVY,'mm')
assert by+175<1900, by
cx,cy=330,2045
for r,wd in [(125,7),(108,3)]: d.ellipse([cx-r,cy-r,cx+r,cy+r],outline=NAVY,width=wd)
t(cx,cy-50,'ભારત સેતુ',34,900,NAVY,'mm');t(cx,cy+5,'2027',58,900,RED,'mm');t(cx,cy+58,'નવું વર્ષ',30,900,NAVY,'mm')
t(1560,1970,'સ્નેહ સહ,',40,700,INK,'rm')
t(1560,2050,'આશિષ વઘાસિયા',54,900,NAVY,'rm')
t(1560,2120,'ફાઉન્ડર, ભારત સેતુ ન્યુઝ',34,700,RED,'rm')
exec(__import__('textwrap').dedent(footer))
im.save(here+'/BharatSetu_Darshak_Patra_2027.jpg',quality=94,dpi=(200,200))
im.save(here+'/BharatSetu_Darshak_Patra_2027.pdf',resolution=200)
