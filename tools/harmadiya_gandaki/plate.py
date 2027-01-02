src=open('build.py').read()
exec(src[:src.index('def thumb():')])
im=Image.new('RGB',(1080,1350),(251,250,247)); d=ImageDraw.Draw(im)
def T(y,t,s,c,x=540,maxw=1000):
    while d.textlength(t,font=F(s))>maxw: s-=2
    d.text((x,y),t,font=F(s),fill=c,anchor='mm')
l=lg(230); put(im,l,1080-l.width-25,20)
d.text((45,85),'હારમડીયા',font=F(104),fill=RED,anchor='lm')
d.text((48,180),'તા. ગીર ગઢડા  •  જિ. ગીર સોમનાથ',font=F(34),fill=DK,anchor='lm')
ph=ImageOps.fit(Image.open(U+'2df207fb-image.jpg').convert('RGB'),(1080,640),centering=(.5,.5)); im.paste(ph,(0,235))
T(955,'ગામમાં ગંદકીના ઢગલા',86,DK); T(1065,'ને તંત્ર ઊંઘમાં?',92,RED)
T(1170,'તાત્કાલિક સફાઈ કરો, નહીં તો ઉગ્ર રજૂઆતની ચીમકી',36,DK)
d.rectangle((0,1225,1080,1350),fill=NAVY); T(1288,'અહેવાલ: રજાક નાયા, જિલ્લા પત્રકાર, ગીર સોમનાથ',36,WH)
im.save('/home/claude/har/4_WhatsApp_Plate_Harmadiya.jpg',quality=94)
