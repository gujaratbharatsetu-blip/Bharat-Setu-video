from PIL import ImageOps
from jb import *
src=open('/home/claude/repo/tools/navagam_khataro/thumb.py').read()
ns={};exec(src.split("def rep(d")[0].replace("BharatSetu_Logo_MerryChristmas_SantaHat","bharat_setu_logo"),ns);logo,frame,fit,pill,en=(ns[k] for k in("logo","frame","fit","pill","en"))
def rep(d,x,y,c=0,z=1.):
    f,g=F(46*z,0),F(52*z);t="નયનભાઈ રાવરાણી";a=d.textlength("અહેવાલ",f)+46*z;w=a+d.textlength(t,g)+54*z;h=110*z;x=x-w/2 if c else x
    d.rounded_rectangle((x,y,x+w,y+h),14,fill="white",outline=(200,200,206),width=3);d.rounded_rectangle((x,y,x+a,y+h),14,fill=RED);d.text((x+a/2,y+h/2+3),"અહેવાલ",font=f,fill="white",anchor="mm");d.text((x+a+(w-a)/2,y+h/2+3),t,font=g,fill=DK,anchor="mm")
def man(h):
    p=Image.open("c8_cut.png").convert("RGBA");p=p.crop(p.getbbox());k=h/p.height;q=p.resize((int(p.width*k),h),Image.LANCZOS);a=q.getchannel("A").point(lambda v:max(0,min(255,int((v-110)*2.2))));r=en(q.convert("RGB"),1.08).convert("RGBA");r.putalpha(a);return r
def fr(n,box,w): p=Image.open(n).convert("RGB").crop(box);return en(p.resize((w,int(w*p.height/p.width)),Image.LANCZOS),1.06)
BL=lambda w:fr("../c5.png",(110,90,930,560),w)
def bg(W,H): g=Image.linear_gradient("L").resize((W,H)).point(lambda v:255-int(v*.12));return Image.merge("RGB",(g,g,g))
def T_(d,o=12): return lambda x,y,s,f,c,an="mm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=o,stroke_fill="white")
W,H=1920,1080;im=bg(W,H);q=man(960);im.paste(q,(W-q.width+20,H-960),q);frame(im,BL(450),700,715,-4);logo(im,300,-22,16);d=ImageDraw.Draw(im);t=T_(d)
pill(d,60,50,92,"રાજકોટ: VYO ભાગવત કથા",F(52,0));s="ખુરશી વિશે";t(56,300,s,fit(d,s,215,900),DK,"lm");s="શું કહ્યું?";t(56,535,s,fit(d,s,255,900),RED,"lm");s="કથાના મંચ પર સંઘવી";t(60,745,s,fit(d,s,76,560),GR,"lm");rep(d,60,900,0,.95);im.save("1_YouTube_Long_Rajkot_VYO_Katha_Thumbnail.jpg",quality=93,subsampling=0)
def cover(n,ly,py,ty,z):
    W,H=1080,1920;im=bg(W,H);q=man(1000);im.paste(q,((W-q.width)//2+70,py),q);fd=Image.new("L",(W,H));e=py+800;fd.paste(Image.linear_gradient("L").resize((W,150)),(0,e));ImageDraw.Draw(fd).rectangle((0,e+150,W,H),fill=255);im.paste((240,240,242),mask=fd)
    logo(im,280,-26,ly);d=ImageDraw.Draw(im);t=T_(d);t(40,ly+75,"રાજકોટ",F(150),RED,"lm");t(46,ly+195,"VYO ભાગવત કથા",F(60,0),DK,"lm")
    s="ખુરશી વિશે";t(W/2,ty,s,fit(d,s,165,W-90),DK);s="શું કહ્યું?";t(W/2,ty+165,s,fit(d,s,z,W-90),RED);rep(d,W/2,ty+270,1,.95);im.save(n,quality=93,subsampling=0)
cover("2_YouTube_Short_Rajkot_VYO_Katha_Cover.jpg",200,440,1340,195);cover("3_Instagram_Rajkot_VYO_Katha_Cover.jpg",270,480,1320,185)
W,H=1080,1920;im=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED);logo(im,330,365,30)
def rr(p,x,y): m=Image.new("L",p.size);ImageDraw.Draw(m).rounded_rectangle((0,0,p.width-1,p.height-1),24,fill=255);im.paste(p,(x,y),m)
ph=lambda n,w,h,c=(.5,.5):ImageOps.fit(en(Image.open(n).convert("RGB"),1.05),(w,h),Image.LANCZOS,centering=c)
rr(ph("../c5.png",1000,520,(.5,.6)),40,390);rr(ph("../c8.png",490,270,(.5,.2)),40,930);rr(ph("../s3.png",490,270,(.5,.9)).crop((0,0,490,270)),550,930);d=ImageDraw.Draw(im);pill(d,60,352,78,"રાજકોટ: VYO ભાગવત કથા",F(42,0))
s="ખુરશી કામચલાઉ,";d.text((W/2,1285),s,font=fit(d,s,110,W-90),fill=DK,anchor="mm");s="સત્સંગ કાયમી!";d.text((W/2,1415),s,font=fit(d,s,140,W-80),fill=RED,anchor="mm")
for i,s in enumerate(["કથાના મંચ પરથી બોલ્યા નાયબ મુખ્યમંત્રી હર્ષ સંઘવી","વ્રજરાજકુમારજી મહોદયના આશીર્વાદ લીધા","મુખ્ય મનોરથી જયેશ રાદડીયા સાથે રહ્યા"]):
    y=1525+i*58;d.ellipse((70,y-10,90,y+10),fill=RED);d.text((112,y+3),s,font=fit(d,s,46,W-170,0),fill=GR,anchor="lm")
rep(d,W/2,1690,1,.88);d.rectangle((0,H-114,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-55),s,font=fit(d,s,50,W-80,0),fill="white",anchor="mm");im.save("4_WhatsApp_Plate_Rajkot_VYO_Katha.jpg",quality=94,subsampling=0)
o=Image.new("RGB",(2000,560),(90,90,90));x=0
for n,s in(("1_YouTube_Long_Rajkot_VYO_Katha_Thumbnail.jpg",(995,560)),("2_YouTube_Short_Rajkot_VYO_Katha_Cover.jpg",(315,560)),("3_Instagram_Rajkot_VYO_Katha_Cover.jpg",(315,560)),("4_WhatsApp_Plate_Rajkot_VYO_Katha.jpg",(315,560))): o.paste(Image.open(n).resize(s,Image.LANCZOS),(x,0));x+=s[0]+15
o.save("tt.jpg",quality=92)
