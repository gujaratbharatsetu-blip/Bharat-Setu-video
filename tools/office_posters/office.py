from PIL import Image,ImageDraw,ImageFont,ImageOps
F='/home/claude/r/tools/fonts/NotoGuj%d.ttf'; T='/home/claude/r/website/team/'
f=lambda s,w=700:ImageFont.truetype(F%w,s)
RED,NAVY=(190,18,40),(16,28,72); W,H=2480,3508
im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im)
d.rectangle((0,0,W,40),fill=RED)
lg=Image.open('/home/claude/r/tools/office_posters/logo_digital.png').convert('RGBA'); lg=lg.crop(lg.getbbox()); lg.thumbnail((900,300),Image.LANCZOS)
im.paste(lg,((W-lg.width)//2,65),lg)
d.rectangle((0,385,W,545),fill=NAVY); d.text((W//2,465),'ભારત સેતુ પત્રકાર ટીમ 2027',font=f(96,900),fill='white',anchor='mm')
d.text((W//2,615),'ફાઉન્ડર અને તંત્રી: આશિષ વઘાસિયા  |  હેડ ઓફિસ: સુરત',font=f(58,900),fill=RED,anchor='mm')
A=[('રસીદ સુમરા','અમરેલી જિલ્લો','rasid'),('નયન રાવરાણી','રાજકોટ જિલ્લો',None),('રજાક નાયા','ગીર સોમનાથ જિલ્લો','rajak'),('કિશોરકુમાર ડબગર','દાહોદ જિલ્લો','kishor'),('એન. વિશ્વકર્મા','કચ્છ જિલ્લો','narsinh')]
B=[('અસ્લમ ગાહા','સહયોગી, અમરેલી','aslam'),('ઋત્વિક રાઠોડ','ધારી તાલુકો, અમરેલી','rutvik'),('ચિરાગ સોલંકી','જેતપુર તાલુકો, રાજકોટ','chirag'),('અબ્બાસ રવજાણી','મહુવા તાલુકો, ભાવનગર','abbas'),('અમરતભાઈ ડબગર','ફતેપુરા તાલુકો, દાહોદ','amarat')]
def section(y,title,L,start):
    d.rounded_rectangle((100,y,W-100,y+100),24,fill=RED); d.text((W//2,y+50),title,font=f(58,900),fill='white',anchor='mm'); y+=130
    for i,(n,a,p) in enumerate(L):
        row,col=divmod(i,3); k=3 if row==0 else len(L)-3
        x=(W-k*760)//2+col*760+380; yy=y+row*600
        box=(x-170,yy,x+170,yy+425)
        if p: im.paste(ImageOps.fit(Image.open(T+p+'.webp').convert('RGB'),(340,425),Image.LANCZOS),box[:2])
        else:
            d.rectangle(box,fill=(232,234,240)); d.text((x,yy+212),n[0],font=f(150,900),fill=NAVY,anchor='mm')
        d.rectangle(box,outline=RED,width=7)
        d.ellipse((x-215,yy-5,x-125,yy+85),fill=NAVY); d.text((x-170,yy+40),str(start+i),font=f(48,900),fill='white',anchor='mm')
        d.text((x,yy+478),n,font=f(62,900),fill=NAVY,anchor='mm')
        d.text((x,yy+548),a,font=f(46),fill=RED,anchor='mm')
    return y+1200
y=section(680,'જિલ્લા પત્રકાર',A,1)
y=section(y+15,'સહયોગી અને તાલુકા પત્રકાર',B,6)
d.rectangle((0,H-140,W,H),fill=NAVY); d.text((W//2,H-70),'WhatsApp: 93263 58974  |  bharatsetunews.com',font=f(56,900),fill='white',anchor='mm')
print(y)
im.save('/home/claude/idc/BharatSetu_Office_Poster_A4.jpg',quality=95,dpi=(300,300),subsampling=0)
im.save('/home/claude/idc/BharatSetu_Office_Poster_A4.pdf',resolution=300,quality=95,subsampling=0)
