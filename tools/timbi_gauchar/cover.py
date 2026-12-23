exec(open("thumb.py").read().split("W,H=1920,1080;S=")[0])
W,H=1080,1920;S=Image.open("src/scrub.jpg");im=Image.blend(cover(S,W,H,.7,.6),Image.new("RGB",(W,H),"white"),.80)
h=860;p=P.resize((int(P.width*h/P.height),h),Image.LANCZOS);x,y=(W-p.width)//2,440
g=Image.new("L",(W,H));g.paste(p.getchannel("A"),(x,y));im.paste((80,80,88),mask=g.filter(ImageFilter.GaussianBlur(20)).point(lambda q:int(q*.6)));im.paste(p,(x,y),p)
fd=Image.new("L",(W,H));fd.paste(Image.linear_gradient("L").resize((W,200)),(0,1060));ImageDraw.Draw(fd).rectangle((0,1260,W,H),fill=255);im.paste((255,255,255),mask=fd)
k=K(im);k.logo(W-320,205,300);k.tag(50,230,82,44)
for yy,s,z,c in((1300,"ગૌચર ગાયનું,",150,DK),(1470,"રાજ બાવળનું!",175,RED),(1605,"પત્ર કોણે લખવો પડ્યો?",80,GR)): k.t(W/2,yy,s,k.fit(s,z,W-90),c,"mm")
k.rp(W/2,1670,100,1);im.save("BharatSetu_Timbi_Gauchar_cover_9x16.jpg",quality=93)
