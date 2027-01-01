from PIL import Image,ImageDraw,ImageFont,ImageFilter
R="/home/claude/gujaratbharatsetu-blip/bharat-setu-video/"
F=lambda s,b=1:ImageFont.truetype(R+"tools/fonts/"+("NotoGuj900" if b else "Hind700")+".ttf",int(s),layout_engine=ImageFont.Layout.RAQM)
RED=(190,14,28);DK=(42,43,52);GR=(72,73,81);W,H=1080,1920
im=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED)
L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L=L.crop(L.getbbox());L.thumbnail((380,300),Image.LANCZOS);im.paste(L,((W-L.width)//2,38),L)
# photo panel
y0,h=350,660
bg=Image.linear_gradient("L").resize((W,h)).point(lambda v:244-int(v*.2));im.paste(Image.merge("RGB",(bg,bg,bg)),(0,y0))
p=Image.open("cut.png").convert("RGBA");p=p.crop(p.getbbox());ph=h-20;p=p.resize((int(p.width*ph/p.height),ph),Image.LANCZOS)
px,py=W-p.width-40,y0+h-ph
m=Image.new("L",(W,H));m.paste(p.getchannel("A"),(px,py));im.paste((90,90,98),mask=m.filter(ImageFilter.GaussianBlur(20)).point(lambda q:int(q*.5)));im.paste(p,(px,py),p)
fade=Image.linear_gradient("L").resize((W,90));im.paste((255,255,255),(0,y0+h-90),fade)
d=ImageDraw.Draw(im)
def fit(s,z,mw,b=1):
    while d.textlength(s,font=F(z,b))>mw: z-=2
    return F(z,b)
def box(x,y,s,f,fill,col):
    w=d.textlength(s,font=f)+56;d.rounded_rectangle((x,y,x+w,y+80),12,fill=fill);d.text((x+w/2,y+42),s,font=f,fill=col,anchor="mm")
box(40,370,"ભુજ • કચ્છ",F(40),RED,"white")
S=Image.open("/mnt/user-data/uploads/38092b12-image.jpg").convert("RGB");k=S.width/1171
A=S.crop([int(v*k) for v in (40,240,168,368)]).resize((230,230),Image.LANCZOS)
cm=Image.new("L",(920,920));ImageDraw.Draw(cm).ellipse((8,8,912,912),fill=255);cm=cm.resize((230,230),Image.LANCZOS)
im.paste(A,(60,740),cm)
d.text((45,565),"ACB",font=F(120),fill=RED,anchor="lm",stroke_width=10,stroke_fill="white")
d.text((48,670),"ટ્રેપ",font=F(110),fill=DK,anchor="lm",stroke_width=10,stroke_fill="white")
s="દારૂના કેસની ધમકી";d.text((W/2,1080),s,font=fit(s,120,W-80),fill=DK,anchor="mm")
s="₹5,000ની લાંચ!";d.text((W/2,1230),s,font=fit(s,150,W-90),fill=RED,anchor="mm")
for i,s in enumerate(["આરોપી: હેડ કોન્સ્ટેબલ મુકેશકુમાર શંકરજી માળી","એ-ડિવિઝન પોલીસ સ્ટેશન, ભુજમાં ફરજ","ACB મુજબ લાંચ લેતા ઝડપાયા","ટોલ ફ્રી 1064 પરની ફરિયાદથી કાર્યવાહી"]):
    y=1365+i*78;d.ellipse((58,y-11,80,y+11),fill=RED);d.text((102,y+2),s,font=fit(s,48,W-150),fill=GR,anchor="lm")
f=F(44);a=int(d.textlength("સ્રોત",font=f))+60;w=a+int(d.textlength("ACB ગુજરાત",font=f))+70;x=(W-w)//2;y=1665
d.rounded_rectangle((x,y,x+w,y+96),16,fill="white",outline=(200,200,206),width=3);d.rounded_rectangle((x,y,x+a,y+96),16,fill=RED)
d.text((x+a/2,y+50),"સ્રોત",font=f,fill="white",anchor="mm");d.text((x+a+(w-a)/2,y+50),"ACB ગુજરાત",font=f,fill=DK,anchor="mm")
d.rectangle((0,H-120,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-60),s,font=fit(s,50,W-80,0),fill="white",anchor="mm")
im.save("4_WhatsApp_Plate_Bhuj_ACB.jpg",quality=95,subsampling=0)
