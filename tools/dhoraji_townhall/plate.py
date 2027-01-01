from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
import subprocess,io
R="/home/claude/repo/";D="/home/claude/dhoraji/"
S=subprocess.run(['git','-C',R,'show','HEAD:tools/bhuj_acb/plate.py'],capture_output=True,text=True).stdout
F=lambda s,b=1:ImageFont.truetype(R+"tools/fonts/"+("NotoGuj900" if b else "Hind700")+".ttf",int(s),layout_engine=ImageFont.Layout.RAQM)
RED=(190,14,28);DK=(42,43,52);GR=(72,73,81);W,H=1080,1920
# approved Bhuj plate layout
exec(S[S.index('im=Image.new("RGB",(W,H),"white")'):S.index('p=Image.open("cut.png")')].replace('Image.open(R+"assets/brand/bharat_setu_logo.png")','Image.open(R+"assets/brand/bharat_setu_logo.png")'))
p=Image.open(D+"work/cut/chavda.png").convert("RGBA");p=p.crop(p.getbbox());ph=h-20;p=p.resize((int(p.width*ph/p.height),ph),Image.LANCZOS)
exec(S[S.index('px,py=W-p.width-40'):S.index('box(40,370')])
box(40,370,"ધોરાજી • રાજકોટ",F(40),RED,"white")
raw=subprocess.run(['ffmpeg','-v','error','-ss','1','-i',D+'raw/521.mp4','-frames:v','1','-f','image2pipe','-c:v','png','-'],capture_output=True).stdout
A=ImageOps.fit(Image.open(io.BytesIO(raw)).convert("RGB"),(230,230),Image.LANCZOS)
cm=Image.new("L",(920,920));ImageDraw.Draw(cm).ellipse((8,8,912,912),fill=255);cm=cm.resize((230,230),Image.LANCZOS)
im.paste(A,(60,740),cm)
d.text((45,565),"ટાઉન",font=F(110),fill=RED,anchor="lm",stroke_width=10,stroke_fill="white")
d.text((48,670),"હોલ",font=F(110),fill=DK,anchor="lm",stroke_width=10,stroke_fill="white")
s="સરદારના નામનો હોલ";d.text((W/2,1080),s,font=fit(s,120,W-80),fill=DK,anchor="mm")
s="લાદી રામભરોસે!";d.text((W/2,1230),s,font=fit(s,150,W-90),fill=RED,anchor="mm")
for i,s in enumerate(["લાદીઓ ઉખડી ગઈ, લિફ્ટ પણ બંધ","પ્રતિમાની છત્રીની કિનાર તૂટેલી","કોંગ્રેસ પ્રમુખ પ્રશાંત ચાવડાનો આક્ષેપ","નાગરિકોનો સવાલ: દેખરેખ કોની?"]):
    y=1365+i*78;d.ellipse((58,y-11,80,y+11),fill=RED);d.text((102,y+2),s,font=fit(s,48,W-150),fill=GR,anchor="lm")
f=F(44);v="નયન રાવરાણી, પત્રકાર";a=int(d.textlength("અહેવાલ",font=f))+60;w=a+int(d.textlength(v,font=f))+70;x=(W-w)//2;y=1665
d.rounded_rectangle((x,y,x+w,y+96),16,fill="white",outline=(200,200,206),width=3);d.rounded_rectangle((x,y,x+a,y+96),16,fill=RED)
d.text((x+a/2,y+50),"અહેવાલ",font=f,fill="white",anchor="mm");d.text((x+a+(w-a)/2,y+50),v,font=f,fill=DK,anchor="mm")
d.rectangle((0,H-120,W,H),fill=RED);s="ફોલો કરો: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-60),s,font=fit(s,50,W-80,0),fill="white",anchor="mm")
im.save(D+"build/4_WhatsApp_Plate_Dhoraji.jpg",quality=95,subsampling=0)
