from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
R='/home/claude/bharat-setu-video/';W,H=1080,1920
RED=(196,18,30);DK=(30,30,36);GR=(70,70,78);NAVY=(14,30,80)
def F(s,w=900): return ImageFont.truetype(R+f'tools/fonts/NotoGuj{w}.ttf',s,layout_engine=ImageFont.Layout.RAQM)
L=Image.open(R+'assets/brand/bharat_setu_logo.png').convert('RGBA');L=L.crop(L.getbbox())
acc=Image.open('acc_cut.png').convert('RGBA')
def base():
    im=Image.new('RGB',(W,H),(251,250,247));return im,ImageDraw.Draw(im)
def logo(im,w,y,x=None):
    l=L.resize((w,int(L.height*w/L.width)),Image.LANCZOS);im.paste(l,((W-w)//2 if x is None else x,y),l);return l.height
def photo(im,y,h,ah):
    ph=ImageOps.fit(Image.open('ps1.jpg').convert('RGB'),(W-80,h),Image.LANCZOS,centering=(.5,.35))
    ph=Image.blend(ph,Image.new('RGB',ph.size,'white'),.12)
    a=acc.resize((int(acc.width*ah/acc.height),ah),Image.LANCZOS);px,py=ph.width-a.width,h-ah
    g=Image.new('L',ph.size);g.paste(a.getchannel('A'),(px,py));ph.paste((20,20,26),mask=g.filter(ImageFilter.GaussianBlur(18)).point(lambda q:int(q*.6)));ph.paste(a,(px,py),a)
    m=Image.new('L',ph.size);ImageDraw.Draw(m).rounded_rectangle((0,0,ph.width-1,h-1),26,fill=255);im.paste(ph,(40,y),m)
    d=ImageDraw.Draw(im);s='ફરિયાદી મુજબ આરોપી';f=F(30);w=d.textlength(s,f)+36;x=W-56-w;d.rounded_rectangle((x,y+h-68,x+w,y+h-16),10,fill=NAVY);d.text((x+w/2,y+h-39),s,font=f,fill='white',anchor='mm')
def fit(d,s,z,mw,wt=900):
    while d.textlength(s,F(z,wt))>mw: z-=2
    return F(z,wt)
def text(d,y,s,z,c,wt=900): d.text((W/2,y),s,font=fit(d,s,z,W-90,wt),fill=c,anchor='mm')
def pill(d,x,y,s,z=42,fill=RED):
    f=F(z);w=d.textlength(s,f)+50;d.rounded_rectangle((x,y,x+w,y+z*1.9),12,fill=fill);d.text((x+w/2,y+z*.98),s,font=f,fill='white',anchor='mm')
def desk(d,y):
    f=F(40);n='ભારત સેતુ ન્યુઝ ડેસ્ક';w=d.textlength(n,f)+60;x=(W-170-w)/2
    d.rounded_rectangle((x,y,x+170+w,y+92),14,fill='white',outline=(205,205,210),width=3);d.rounded_rectangle((x,y,x+170,y+92),14,fill=RED)
    d.text((x+85,y+48),'અહેવાલ',font=F(38),fill='white',anchor='mm');d.text((x+170+w/2,y+48),n,font=f,fill=NAVY,anchor='mm')

# Instagram cover: everything important inside the 4:5 grid crop (y 285-1635)
im,d=base();logo(im,230,300,W-270)
d.text((50,380),'લાઠી',font=F(150),fill=RED,anchor='lm');d.text((56,500),'તા. લાઠી  •  જિ. અમરેલી',font=F(42),fill=DK,anchor='lm')
photo(im,560,590,570)
text(d,1230,'30 ટન મકાઈ?',110,DK);text(d,1380,'લાખો ગયા,',140,RED);text(d,1540,'માલ ગાયબ!',140,RED)
im.save('3_Instagram_Cover_9x16.jpg',quality=94,subsampling=0)

# WhatsApp plate
im,d=base();d.rectangle((0,0,W,16),fill=RED);lh=logo(im,340,46)
photo(im,390,640,600);pill(d,60,352,'સરકારી પીપળવા, તા. લાઠી, જિ. અમરેલી',34)
text(d,1120,'30 ટન મકાઈ?',120,DK);text(d,1275,'લાખો ગયા, માલ ગાયબ!',130,RED)
for i,s in enumerate(['ફેસબુક પર જાહેરાત જોઈ ₹5,39,100 ચૂકવ્યા','લાઠી પોલીસમાં FIR: 05/10/2026','ફરિયાદીનો આરોપ: હજી કાર્યવાહી નહીં']):
    y=1410+i*82;d.ellipse((60,y-11,82,y+11),fill=RED);d.text((104,y+3),s,font=fit(d,s,52,W-150,700),fill=GR,anchor='lm')
desk(d,1665)
d.rectangle((0,H-120,W,H),fill=RED);s='પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ';d.text((W/2,H-58),s,font=fit(d,s,50,W-80),fill='white',anchor='mm')
im.save('4_WhatsApp_Plate_Lathi_Makai.jpg',quality=94,subsampling=0)
