# WhatsApp plate with the accused and PI Rana; same layout and text as thumb.py's plate
C2=open('cover2.py').read();exec(C2[:C2.index('PX=510')])
N='4_WhatsApp_Plate_Jesawada_Bogus_Doctor.jpg'
PX=510;im=base(330,630,640,400);p=Image.open(A+'jesawada_accused_kalidas_haldar_cutout.png').convert('RGBA');p=p.crop(p.getbbox());h=480;p=p.resize((int(p.width*h/p.height),h),Image.LANCZOS);edge(im,p,30,530)
m=Image.new('L',im.size);m.paste(Image.linear_gradient('L').resize((1080,60)),(0,930));m.paste(255,(0,990,1080,1920));im.paste((255,255,255),mask=m);logo(im,340,370,36);d=ImageDraw.Draw(im);d.rectangle((0,0,1080,16),fill=RED)
exec(C2[C2.index('def tag('):C2.index('tag(265')])
tag(265,935,'આરોપી',RED);tag(790,935,'પી.આઈ. એસ.જે. રાણા',(16,66,140))
TB=open('thumb.py').read();a=TB.index("d.rounded_rectangle((30,350");exec(TB[a:TB.index("im.save(f'4_")])
im.save(N,quality=94)
