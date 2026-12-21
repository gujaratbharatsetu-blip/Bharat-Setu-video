import sys; sys.argv=["x","169","A","0"]
exec(open("build.py").read().split("# ---------- media sources")[0])
from PIL import ImageOps, ImageEnhance
LOGO=Image.open(REPO+"assets/brand/bharat_setu_logo.png").convert("RGBA")
def fr(t,g=.68):
    c=cv2.VideoCapture(K+"src/crowd.mp4");c.set(cv2.CAP_PROP_POS_MSEC,t*1000);f=c.read()[1]
    f=cv2.LUT(f,np.array([255*(i/255)**g for i in range(256)],np.uint8)); f=cv2.resize(f,None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4); f=cv2.bilateralFilter(f,7,30,7)
    return Image.fromarray(f[:,:,::-1])
T=3.55
def block(txt,s,bg,fg,mw):
    t=text_img(txt,F900,s,fg)
    if t.width>mw-60: t=t.resize((mw-60,int(t.height*(mw-60)/t.width)),Image.LANCZOS)
    im=Image.new("RGBA",(t.width+60,t.height+44),bg+(255,)); im.alpha_composite(t,(30,22)); return im
def stampi(s):
    t=text_img("1 મોત, 2 ઈજાગ્રસ્ત",F900,s,RED); im=Image.new("RGBA",(t.width+56,t.height+44),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle([3,3,im.width-4,im.height-4],16,fill=WHITE,outline=RED,width=8); im.alpha_composite(t,(28,22)); return im.rotate(-5,expand=True,resample=Image.BICUBIC)
def paste(im,a,x,y): im.alpha_composite(a,(int(x),int(y)))
f=fr(T)
# 16:9: scene on the right, text left
im=Image.new("RGBA",(1280,720)); bg=ImageOps.fit(f,(1280,720)).filter(ImageFilter.GaussianBlur(26)); im.paste(ImageEnhance.Brightness(bg).enhance(.45),(0,0))
cr=f.crop((720,330,1700,1440)); ph=cr.resize((636,720),Image.LANCZOS); im.paste(ph,(644,0)); d=ImageDraw.Draw(im); d.rectangle([632,0,643,720],fill=WHITE)
paste(im,pill("જાફરાબાદ | સામા કાંઠા",H700,38,RED,WHITE,26,14,0),0,34)
a=block("એક પળમાં બધું ખતમ!",88,NAVY,YEL,630); b=block("સામા કાંઠે શું થયું?",88,RED,YEL,630)
paste(im,a,0,210); paste(im,b,0,216+a.height); s=stampi(60); paste(im,s,60,480)
w=230; paste(im,LOGO.resize((w,int(LOGO.height*w/LOGO.width)),Image.LANCZOS),1280-w-18,14)
p=pill("ઘટના સ્થળનું દ્રશ્ય",H600,30,NAVY,WHITE,18,10,0); paste(im,p,644,720-p.height-18); im.convert("RGB").save("work/thumb_16x9.jpg",quality=93)
# 9:16
im=Image.new("RGBA",(1080,1920)); bg=ImageOps.fit(f,(1080,1920)).filter(ImageFilter.GaussianBlur(30)); im.paste(ImageEnhance.Brightness(bg).enhance(.4),(0,0))
cr=f.crop((720,330,1700,1440)); im.paste(cr.resize((1080,1223),Image.LANCZOS),(0,190))
paste(im,pill("જાફરાબાદ | સામા કાંઠા",H700,46,RED,WHITE,28,16,0),0,60)
a=block("એક પળમાં બધું ખતમ!",120,NAVY,YEL,1080); b=block("સામા કાંઠે શું થયું?",120,RED,YEL,1080)
paste(im,a,0,1240); paste(im,b,0,1246+a.height); s=stampi(74); paste(im,s,(1080-s.width)//2,1256+a.height+b.height+20)
w=300; paste(im,LOGO.resize((w,int(LOGO.height*w/LOGO.width)),Image.LANCZOS),1080-w-24,24); im.convert("RGB").save("work/cover_9x16.jpg",quality=93)
