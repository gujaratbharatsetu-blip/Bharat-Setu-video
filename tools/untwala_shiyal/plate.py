exec(open('build.py').read().split("def box(")[0])
im=Image.new('RGB',(1080,1350),(251,250,247)); d=ImageDraw.Draw(im)
def T(y,t,s,c,x=540,maxw=1000):
    while d.textlength(t,font=F(s))>maxw: s-=2
    d.text((x,y),t,font=F(s),fill=c,anchor='mm')
l=lg(230); im.paste(l,(1080-l.width-25,20),l)
d.text((45,85),'ઊંટવાળા',font=F(104),fill=RED,anchor='lm')
d.text((48,180),'તા. ઉના  •  જિ. ગીર સોમનાથ',font=F(34),fill=DK,anchor='lm')
ph=ImageOps.fit(PH,(1080,640),centering=(.5,.6)); im.paste(ph,(0,235))
T(955,'સીમમાં શિયાળનો આતંક!',86,DK); T(1065,'એક ઘરના 3 જણ ઘાયલ',92,RED)
T(1170,'ખેડૂત ખેતી કરે કે લાઠીદાવ શીખે?',40,DK)
d.rectangle((0,1225,1080,1350),fill=NAVY); T(1288,'અહેવાલ: રજાક નાયા, જિલ્લા પત્રકાર, ગીર સોમનાથ',36,WH)
im.save('4_WhatsApp_Plate_Untwala.jpg',quality=94)
