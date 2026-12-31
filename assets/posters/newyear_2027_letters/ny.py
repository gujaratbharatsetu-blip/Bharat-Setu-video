import re,json,random
from PIL import Image,ImageDraw,ImageFont,ImageOps
R='/home/claude/bharat-setu-video/'
W,H=1654,2339
RED=(190,20,30);NAVY=(16,36,90);SAF=(242,140,20);INK=(34,30,32);CREAM=(255,253,248)
def N(s,w=700): return ImageFont.truetype(R+f'tools/fonts/NotoGuj{w}.ttf',s,layout_engine=ImageFont.Layout.RAQM)
def fit(s,size,maxw,w=700):
    f=N(size,w)
    while f.getlength(s)>maxw: size-=2;f=N(size,w)
    return f
logo=Image.open(R+'assets/brand/bharat_setu_logo.png').convert('RGBA');logo=logo.crop(logo.getbbox())
def lg(w): return logo.resize((w,int(logo.height*w/logo.width)),Image.LANCZOS)
src=open(R+'website/map.js').read()
MAP=[(n,d) for n,d in re.findall(r'\["([^"]+)",\s*\d+,\s*\d+,\s*"([^"]+)"',src)]
def polys(d):
    assert not re.search(r'[A-KN-Ya-y]',d.replace('L','').replace('M','').replace('Z','').replace('z',''))
    out=[]
    for sub in d.split('M'):
        n=[float(v) for v in re.findall(r'-?\d+\.?\d*',sub)]
        if len(n)>5: out.append(list(zip(n[0::2],n[1::2])))
    return out
P={n:polys(d) for n,d in MAP}
xs=[x for v in P.values() for p in v for x,y in p];ys=[y for v in P.values() for p in v for x,y in p]
def gmap(district,w):
    k=w/(max(xs)-min(xs));h=int((max(ys)-min(ys))*k)
    im=Image.new('RGBA',(w*3,h*3));d=ImageDraw.Draw(im)
    for n,v in P.items():
        for p in v:
            q=[((x-min(xs))*k*3,(y-min(ys))*k*3) for x,y in p]
            d.polygon(q,fill=RED if n==district else (226,231,244),outline=(130,145,185))
    return im.resize((w,h),Image.LANCZOS)
def circle(path,size):
    im=ImageOps.fit(Image.open(path).convert('RGB'),(size,size),Image.LANCZOS,centering=(.5,.2))
    m=Image.new('L',(size*4,size*4));ImageDraw.Draw(m).ellipse([0,0,size*4-1,size*4-1],fill=255)
    return im,m.resize((size,size),Image.LANCZOS)
people=[
('rasid','રસીદ સુમરા','અમરેલી જિલ્લા પત્રકાર','રસીદભાઈ','અમરેલી',['અમરેલીની ખમીરવંતી ધરતીનો એક એક સાદ','આપની કલમ અને કેમેરાથી લોકો સુધી પહોંચે,','એ જ આ નવા વર્ષની અમારી આશા છે.']),
('aslam','અસ્લમ ગાહા','અમરેલી સહયોગી પત્રકાર','અસ્લમભાઈ','અમરેલી',['અમરેલીના ગામડાંની વાત સૌ સુધી પહોંચાડવામાં','આપનો સહયોગ અમારી મોટી તાકાત છે.','નવા વર્ષમાં આ સાથ વધુ ગાઢ બને.']),
('nayan','નયન રાવરાણી','રાજકોટ જિલ્લા રિપોર્ટર','નયનભાઈ','રાજકોટ',['રંગીલા રાજકોટની દરેક સાચી વાત','આપના માધ્યમથી ભારત સેતુ સુધી પહોંચે.','નવું વર્ષ નવી ઊર્જા અને નવી સિદ્ધિ લાવે.']),
('chirag','ચિરાગ સોલંકી','જેતપુર તાલુકા પત્રકાર','ચિરાગભાઈ','રાજકોટ',['જેતપુર પંથકના લોકોના પ્રશ્નોને','આપ વાચા આપતા રહો.','નવા વર્ષમાં આપનું નામ વધુ ઊજળું બને.']),
('rajak','રજાક નાયા','ગીર સોમનાથ જિલ્લા પત્રકાર','રજાકભાઈ','ગીર સોમનાથ',['સાવજની ધરતી ગીર સોમનાથનો અવાજ','આપ નીડરતાથી ઉઠાવતા રહો.','આજે આપનો જન્મદિવસ પણ છે, બમણી શુભેચ્છા!']),
('abbas','અબ્બાસ રવજાણી','મહુવા તાલુકા પત્રકાર','અબ્બાસભાઈ','ભાવનગર',['મહુવા પંથકના ગામેગામની હકીકત','આપ સૌની સામે લાવતા રહો.','નવું વર્ષ આપના માટે શુભ અને યશસ્વી રહે.']),
('kishor','કિશોરકુમાર ડબગર','દાહોદ જિલ્લા પત્રકાર','કિશોરભાઈ','દાહોદ',['દાહોદના છેવાડાના માણસની વાત','આપના થકી આખા ગુજરાત સુધી પહોંચે.','નવું વર્ષ આપને નવું બળ અને સફળતા આપે.']),
('narsinh','એન. વિશ્વકર્મા','કચ્છ જિલ્લા પત્રકાર','વિશ્વકર્માભાઈ','કચ્છ',['કચ્છના રણથી દરિયા સુધીની દરેક ખબર','આપની મહેનતથી લોકો સુધી પહોંચે.','આજે આપનો જન્મદિવસ પણ છે, બમણી શુભેચ્છા!'])]
pages=[]
for i,(pid,name,post,call,dist,lines) in enumerate(people,1):
    im=Image.new('RGB',(W,H),CREAM)
    wm=lg(1000);a=wm.getchannel('A').point(lambda v:v*14//255);wm.putalpha(a);im.paste(wm,((W-1000)//2,950),wm)
    d=ImageDraw.Draw(im)
    # header
    d.polygon([(0,0),(W,0),(W,40),(0,40)],fill=NAVY);d.polygon([(0,40),(760,40),(720,62),(0,62)],fill=RED)
    g=lg(380);im.paste(g,(90,95),g)
    d.text((510,150),'ભારત સેતુ ન્યુઝ',font=N(92,900),fill=RED,anchor='lm')
    d.text((514,245),'ગુજરાતનો અવાજ',font=N(44,900),fill=NAVY,anchor='lm')
    d.text((514,312),'ગુજરાતથી ભારત સુધીની દરેક ખબર',font=N(34,700),fill=INK,anchor='lm')
    for j,t in enumerate(['હેડ ઓફિસ: સુરત','bharatsetunews.com','WhatsApp: 93263 58974']):
        d.text((1570,150+j*60),t,font=N(32,700),fill=NAVY,anchor='rm')
    d.rectangle([70,390,1584,400],fill=NAVY);d.rectangle([70,408,1584,413],fill=SAF)
    d.text((90,470),f'ક્રમાંક: BSN/2027/{i:02d}',font=N(34,700),fill=INK,anchor='lm')
    d.text((1564,470),'તા. 1 જાન્યુઆરી 2027',font=N(34,700),fill=INK,anchor='rm')
    d.text((W//2,580),'નૂતન વર્ષાભિનંદન 2027',font=N(84,900),fill=RED,anchor='mm')
    d.line([(560,650),(1094,650)],fill=SAF,width=6)
    # recipient block
    ph,m=circle(R+f'website/team/{pid}.webp',300) if pid!='nayan' else (None,None)
    if ph:
        im.paste(ph,(1240,720),m);d.ellipse([1228,708,1552,1032],outline=NAVY,width=10);d.ellipse([1218,698,1562,1042],outline=SAF,width=4)
    d.text((110,750),'પ્રતિ,',font=N(38,700),fill=INK,anchor='lm')
    d.text((110,825),name,font=fit(name,70,1050,900),fill=NAVY,anchor='lm')
    d.text((110,900),post,font=N(40,700),fill=RED,anchor='lm')
    d.text((110,1040),f'પ્રિય {call},',font=N(48,900),fill=INK,anchor='lm')
    y=1130
    def para(ls,y,col=INK,w=700,size=43):
        for l in ls:
            d.text((110,y),l,font=fit(l,size,1420,w),fill=col,anchor='lm');y+=68
        return y+32
    y=para(['ભારત સેતુ પરિવાર તરફથી આપને અને આપના પરિવારને','નવા વર્ષ 2027ની હાર્દિક શુભકામનાઓ.'],y)
    y=para(lines,y,NAVY,900)
    y=para(['સત્ય સાથે ઊભા રહેવું અને લોકોનો અવાજ બનવું,','એ જ આપણા સૌનો સંકલ્પ. ઈશ્વર આપને સારું સ્વાસ્થ્ય,','સુખ અને સમૃદ્ધિ આપે.'],y)
    # district map and signature
    mp=gmap(dist,470);im.paste(mp,(90,1790),mp)
    d.text((325,1790+mp.height+28),f'આપનો જિલ્લો: {dist}',font=N(34,900),fill=RED,anchor='mm')
    cx,cy=870,1980
    for r,wd in [(125,7),(108,3)]: d.ellipse([cx-r,cy-r,cx+r,cy+r],outline=NAVY,width=wd)
    d.text((cx,cy-50),'ભારત સેતુ',font=N(34,900),fill=NAVY,anchor='mm');d.text((cx,cy+5),'2027',font=N(58,900),fill=RED,anchor='mm');d.text((cx,cy+58),'નવું વર્ષ',font=N(30,900),fill=NAVY,anchor='mm')
    d.text((1560,1930),'સ્નેહ સહ,',font=N(40,700),fill=INK,anchor='rm')
    d.text((1560,2010),'આશિષ વઘાસિયા',font=N(52,900),fill=NAVY,anchor='rm')
    d.text((1560,2078),'ફાઉન્ડર, ભારત સેતુ ન્યુઝ',font=N(34,700),fill=RED,anchor='rm')
    # footer
    d.rectangle([0,2215,W,H],fill=NAVY);d.rectangle([0,2203,W,2215],fill=RED)
    unit='ભારત સેતુ  •  ન્યુઝ  •  ';f=N(24,900)
    d.text((0,2244),unit*12,font=f,fill=(150,170,225),anchor='lm')
    d.text((W//2,2303),'bharatsetunews.com   •   WhatsApp: 93263 58974   •   સુરત',font=N(34,700),fill=(255,255,255),anchor='mm')
    fn=f'NewYear_Letter_{i:02d}_{pid}.jpg';im.save(fn,quality=94,dpi=(200,200));pages.append(fn)
ims=[Image.open(p) for p in pages]
ims[0].save('BharatSetu_NewYear_2027_Letters.pdf',save_all=True,append_images=ims[1:],resolution=200)
s=Image.new('RGB',(1656,1170),(70,70,70))
for i,a in enumerate(ims): s.paste(a.resize((414,585)),((i%4)*414,(i//4)*585))
s.save('/tmp/ny.jpg')
print(len(MAP))
