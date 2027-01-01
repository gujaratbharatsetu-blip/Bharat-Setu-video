from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
R="/home/claude/kolithad/repo/"
F=lambda s,b=1:ImageFont.truetype(R+"tools/fonts/"+("NotoGuj900" if b else "Hind700")+".ttf",int(s),layout_engine=ImageFont.Layout.RAQM)
RED=(190,14,28);DK=(42,43,52);GR=(72,73,81);W,H=1080,1920
im=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED)
L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L=L.crop(L.getbbox());L.thumbnail((380,300),Image.LANCZOS);im.paste(L,((W-L.width)//2,38),L)
y0,h=350,660
ph=ImageOps.fit(Image.open("../raw/4083a7c9-image.jpg").convert("RGB"),(W,h),Image.LANCZOS,centering=(.5,.45))
m=Image.new("L",(W,h),255);md=ImageDraw.Draw(m)
for y in range(60):
    md.line((0,y,W,y),fill=int(255*y/60));md.line((0,h-1-y,W,h-1-y),fill=int(255*y/60))
im.paste(ph,(0,y0),m);d=ImageDraw.Draw(im)
def fit(s,z,mw,b=1):
    while d.textlength(s,font=F(z,b))>mw: z-=2
    return F(z,b)
s="કોલીથડ, તા. ગોંડલ • રાજકોટ";f=F(40);w=d.textlength(s,font=f)+56
d.rounded_rectangle((40,370,40+w,450),12,fill=RED);d.text((40+w/2,412),s,font=f,fill="white",anchor="mm")
s="નળ તો આપ્યો,";d.text((W/2,1080),s,font=fit(s,120,W-80),fill=DK,anchor="mm")
s="પાણી કોણ આપશે?";d.text((W/2,1230),s,font=fit(s,140,W-90),fill=RED,anchor="mm")
for i,s in enumerate(["પાણી માટે મહિલાઓ રસ્તા પર, રસ્તો રોક્યો","મહિલાઓ કહે છે: 8-10 દિવસે પાણી","માંગ: નર્મદાનું પાણી નિયમિત આપો","કાગળ પર ગુજરાત 100% ‘હર ઘર જળ’"]):
    y=1365+i*78;d.ellipse((58,y-11,80,y+11),fill=RED);d.text((102,y+2),s,font=fit(s,48,W-150),fill=GR,anchor="lm")
f=F(44);A,B="અહેવાલ","ભારત સેતુ ન્યૂઝ ડેસ્ક";a=int(d.textlength(A,font=f))+60;w=a+int(d.textlength(B,font=f))+70;x=(W-w)//2;y=1665
d.rounded_rectangle((x,y,x+w,y+96),16,fill="white",outline=(200,200,206),width=3);d.rounded_rectangle((x,y,x+a,y+96),16,fill=RED)
d.text((x+a/2,y+50),A,font=f,fill="white",anchor="mm");d.text((x+a+(w-a)/2,y+50),B,font=f,fill=DK,anchor="mm")
d.rectangle((0,H-120,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-60),s,font=fit(s,48,W-80),fill="white",anchor="mm")
im.save("4_WhatsApp_Plate_Kolithad_Pani.jpg",quality=95,subsampling=0)
