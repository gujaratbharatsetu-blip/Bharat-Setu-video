from PIL import Image,ImageDraw,ImageFilter,ImageChops
r=Image.open('off2.png');k=r.width/504
m=Image.new('L',r.size);d=ImageDraw.Draw(m)
M=[(75,10),(150,10),(162,120),(178,150),(184,250),(190,350),(196,450),(205,600),(8,600),(20,360),(12,230),(10,150),(72,112)]
W=[(290,88),(385,88),(376,172),(420,196),(470,218),(504,225),(504,252),(440,252),(413,240),(408,335),(440,430),(452,510),(442,600),(272,600),(268,330),(243,300),(243,230),(272,182),(302,172)]
for p in(M,W): d.polygon([(x*k,y*k) for x,y in p],fill=255)
m=m.filter(ImageFilter.GaussianBlur(3));a=r.getchannel('A').point(lambda v:max(0,min(255,int((v-90)*2))));f=Image.new('L',r.size);ImageDraw.Draw(f).polygon([(x*k,y*k) for x,y in [(318,128),(365,126),(371,145),(374,160),(362,178),(328,178)]],fill=255);a=ImageChops.lighter(a,f);r.putalpha(ImageChops.multiply(a,m));r.save('officers.png')
o=Image.new('RGB',r.size,'white');o.paste(r,(0,0),r);o.resize((504,600)).save('cut.jpg')
