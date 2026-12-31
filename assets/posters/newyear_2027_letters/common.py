NY=open(__file__.replace('common.py','ny.py')).read()
exec(NY.split('people=[')[0])
header=NY[NY.index("    im=Image.new('RGB',(W,H)"):NY.index("    d.text((90,470)")]
footer=NY[NY.index('    d.rectangle([0,2215'):NY.index("    fn=f'NewYear")]
import textwrap
exec(textwrap.dedent(header))
d.text((1564,470),'તા. 1 જાન્યુઆરી 2027',font=N(34,700),fill=INK,anchor='rm')
d.text((W//2,600),'નૂતન વર્ષાભિનંદન 2027',font=N(104,900),fill=RED,anchor='mm')
d.line([(520,685),(1134,685)],fill=SAF,width=6)
d.text((110,810),'પ્રિય પત્રકાર મિત્રો,',font=N(62,900),fill=NAVY,anchor='lm')
y=930
for block,col,w in [
 (['ભારત સેતુ ન્યુઝ પરિવાર તરફથી આપ સૌને અને આપના પરિવારને','નવા વર્ષ 2027ની હાર્દિક શુભકામનાઓ.'],INK,700),
 (['ટાઢ, તડકો કે વરસાદ, તહેવાર હોય કે અડધી રાત,','ખબર પાછળ દોડતો પત્રકાર જ લોકોનો સાચો સેતુ છે.'],NAVY,900),
 (['આ નવા વર્ષમાં આપની કલમ નીડર રહે, કેમેરો સત્ય બતાવે','અને અવાજ છેવાડાના માણસ સુધી પહોંચે.'],INK,700),
 (['ઈશ્વર આપને સારું સ્વાસ્થ્ય, સલામતી,','સુખ, સમૃદ્ધિ અને સફળતા આપે.'],INK,700)]:
    for l in block:
        d.text((110,y),l,font=fit(l,48,1434,w),fill=col,anchor='lm');y+=80
    y+=46
cx,cy=330,2010
for r,wd in [(135,7),(117,3)]: d.ellipse([cx-r,cy-r,cx+r,cy+r],outline=NAVY,width=wd)
d.text((cx,cy-52),'ભારત સેતુ',font=N(36,900),fill=NAVY,anchor='mm');d.text((cx,cy+6),'2027',font=N(62,900),fill=RED,anchor='mm');d.text((cx,cy+62),'નવું વર્ષ',font=N(32,900),fill=NAVY,anchor='mm')
d.text((1560,1945),'સ્નેહ સહ,',font=N(42,700),fill=INK,anchor='rm')
d.text((1560,2030),'આશિષ વઘાસિયા',font=N(58,900),fill=NAVY,anchor='rm')
d.text((1560,2103),'ફાઉન્ડર, ભારત સેતુ ન્યુઝ',font=N(36,700),fill=RED,anchor='rm')
exec(textwrap.dedent(footer))
im.save(__file__.replace('common.py','NewYear_Letter_All_Journalists.jpg'),quality=94,dpi=(200,200))
