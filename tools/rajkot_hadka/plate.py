import sys;sys.path.insert(0,"/home/claude");import os;os.chdir("/home/claude/work")
exec(open("/home/claude/thumb.py").read().split("A=mk(")[0])
W,H=1080,1920;im=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED)
L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((360,275),Image.LANCZOS);im.paste(L,((W-L.width)//2,40),L)
w,h=1000,720;p=ImageOps.fit(rmc,(w,h),centering=(.5,.1));p=Image.blend(p,Image.new("RGB",p.size,"white"),.3);p.paste(ImageOps.fit(bones,(w,190)),(0,h-190));q=c.resize((int(c.width*600/c.height),600),Image.LANCZOS);p.paste(q,(w-q.width,h-660),q)
m=Image.new("L",(w,h));ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),26,fill=255);im.paste(p,(40,350),m)
def fit(s,z,mw,b=1):
  while d.textlength(s,F(z,b))>mw:z-=2
  return F(z,b)
def box(x,y,s,fs,col,h=76):
  f=F(fs,0);w0=d.textlength(s,f)+50;d.rounded_rectangle((x,y,x+w0,y+h),12,fill=col);d.text((x+w0/2,y+h/2+3),s,font=f,fill="white",anchor="mm")
box(60,312,"સોખડા, રાજકોટ",40,RED);box(60,1010,"પ્રતીકાત્મક ફોટો",28,(30,30,34),44)
d.text((W/2,1155),"દાટેલાં હાડકાં",font=fit("દાટેલાં હાડકાં",130,W-90),fill=DK,anchor="mm");d.text((W/2,1300),"વેચાયાં?",font=F(170),fill=RED,anchor="mm")
for i,s in enumerate(["મૃત ગૌવંશનાં હાડકાં કાઢી વેચવાનો આક્ષેપ","રિક્ષામાં ભરી લઈ જવાતાં હોવાનો આરોપ","અહેવાલો મુજબ, મનપાએ તપાસના આદેશ આપ્યા"]):
  y=1440+i*76;d.ellipse((70,y-11,92,y+11),fill=RED);d.text((116,y+3),s,font=fit(s,52,W-170,0),fill=GR,anchor="lm")
s="ઇન્દ્રજીત સાયરીયા";f=F(46);ww=d.textlength(s,f)+50;x=(W-ww-150)/2;y=1682;d.rounded_rectangle((x,y,x+150+ww,y+100),14,fill="white",outline=(205,205,210),width=3);d.rounded_rectangle((x,y,x+150,y+100),14,fill=RED);d.text((x+75,y+53),"અહેવાલ",font=F(38,0),fill="white",anchor="mm");d.text((x+150+ww/2,y+52),s,font=f,fill=DK,anchor="mm")
d.rectangle((0,H-110,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-53),s,font=fit(s,50,W-80,0),fill="white",anchor="mm");im.save("/home/claude/rj/BharatSetu_Rajkot_Hadka_WhatsApp_plate.jpg",quality=94)
