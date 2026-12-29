from build import *
def bar(d,y,t,c,w=1080):d.rectangle((0,y,w,y+84),fill=c);d.text((w/2,y+45),t,font=f(50),fill='white',anchor='mm')
R=[('g/chhatadiya.jpg','d/n1.jpg'),('g/jamnagar_ig_visit.jpg','d/n2.jpg'),('g/jasadhar_sinhbal.jpg','d/n3.jpg')]
im=Image.new('RGB',(1080,100+3*318),'white');d=ImageDraw.Draw(im);d.rectangle((0,0,540,84),fill=(110,110,118));d.rectangle((540,0,1080,84),fill=RED);d.text((270,45),'અત્યારે',font=f(50),fill='white',anchor='mm');d.text((810,45),'નવું',font=f(50),fill='white',anchor='mm')
for i,(a,b) in enumerate(R):
    for j,p in enumerate((a,b)):im.paste(Image.open(p).convert('RGB').resize((524,295),Image.LANCZOS),(8+j*540,96+i*318))
im.save('/home/claude/out/Namuno_1_Thumbnail.jpg',quality=94)
im=Image.new('RGB',(1080,1400),'white');d=ImageDraw.Draw(im);bar(d,0,'અત્યારે',(110,110,118));im.paste(Image.open('d/lo.jpg').resize((1080,608),Image.LANCZOS),(0,84));bar(d,704,'નવું',RED);im.paste(Image.open('d/l2.jpg').resize((1080,608),Image.LANCZOS),(0,788));im.save('/home/claude/out/Namuno_2_Live.jpg',quality=94)
a=Image.open('d/Channel_Photo.png');im=Image.new('RGB',(1080,760),(225,226,230));d=ImageDraw.Draw(im);bar(d,0,'ચેનલનો નવો ફોટો',RED)
for s,x,y in((560,60,140),(200,720,170),(110,765,440),(64,788,620)):
    m=Image.new('L',(s*4,s*4));ImageDraw.Draw(m).ellipse((0,0,s*4-1,s*4-1),fill=255);im.paste(a.resize((s,s),Image.LANCZOS),(x,y),m.resize((s,s),Image.LANCZOS))
im.save('/home/claude/out/Namuno_3_Channel_Photo.jpg',quality=94)
