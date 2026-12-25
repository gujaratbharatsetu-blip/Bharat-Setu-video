from PIL import ImageEnhance
from scenes import *
src=open('../repo/tools/navagam_khataro/thumb.py').read()
ns={};exec(src.split("def rep(d")[0],ns);logo,frame,fit,pill,en=(ns[k] for k in("logo","frame","fit","pill","en"))
def rep(d,x,y,c=0,z=1.):
    f,g=F(46*z,0),F(52*z);t="ભારત સેતુ ન્યૂઝ ડેસ્ક";a=d.textlength("અહેવાલ",f)+46*z;w=a+d.textlength(t,g)+54*z;h=110*z;x=x-w/2 if c else x
    d.rounded_rectangle((x,y,x+w,y+h),14,fill="white",outline=(200,200,206),width=3);d.rounded_rectangle((x,y,x+a,y+h),14,fill=RED);d.text((x+a/2,y+h/2+3),"અહેવાલ",font=f,fill="white",anchor="mm");d.text((x+a+(w-a)/2,y+h/2+3),t,font=g,fill=DK,anchor="mm")
def doc(h):
    p=Image.open("cut.png").convert("RGBA").crop((204,10,775,520));k=h/p.height;q=p.resize((int(p.width*k),h),Image.LANCZOS);a=q.getchannel("A").point(lambda v:max(0,min(255,int((v-90)*2.2))));r=en(q.convert("RGB"),1.1).convert("RGBA");r.putalpha(a);return r
def xr(w,box=(600,0,1130,398)):
    p=Image.open("raw/xray.jpg").convert("RGB").crop(box);k=w/p.width;p=en(p.resize((w,int(p.height*k)),Image.LANCZOS),1.02);d=ImageDraw.Draw(p);x,y=(863-box[0])*k,(60-box[1])*k;r=46*k
    for q,c,l in((r+5,"white",22),(r,(215,16,30),14)): d.ellipse((x-q,y-q,x+q,y+q),outline=c,width=l)
    return p

from PIL import ImageOps
W,H=1080,1920;im=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED);logo(im,350,365,36)
def ph(p,w,h,c=(.5,.5)): return ImageOps.fit(en(p.convert("RGB"),1.04),(w,h),Image.LANCZOS,centering=c)
def rr(p,x,y):
    m=Image.new("L",p.size);ImageDraw.Draw(m).rounded_rectangle((0,0,p.width-1,p.height-1),24,fill=255);im.paste(p,(x,y),m)
rr(ph(Image.open("dr.png").crop((230,0,770,576)),580,720),460,390);rr(ph(Image.open("raw/civ3.jpg"),404,352,(.42,.5)),40,390);rr(xr(404,(640,0,1100,403)),40,758)
d=ImageDraw.Draw(im);pill(d,60,352,78,"સિવિલ હોસ્પિટલ, અમદાવાદ",F(42,0))
s="1 મહિનાથી ઉધરસ,";d.text((W/2,1205),s,font=fit(d,s,96,W-90),fill=DK,anchor="mm");s="છાતીમાં શું હતું?";d.text((W/2,1340),s,font=fit(d,s,160,W-80),fill=RED,anchor="mm")
for i,s in enumerate(["રાજસ્થાનના સાડા ચાર વર્ષના બાળકનો કેસ","છાતી ખોલ્યા વિના જ તબીબોએ વસ્તુ બહાર કાઢી","સિક્કા, લખોટી બાળકોથી દૂર રાખો"]):
    y=1465+i*72;d.ellipse((70,y-11,92,y+11),fill=RED);d.text((116,y+3),s,font=fit(d,s,52,W-170,0),fill=GR,anchor="lm")
rep(d,W/2,1668,1,.95);d.rectangle((0,H-120,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-58),s,font=fit(d,s,50,W-80,0),fill="white",anchor="mm");im.save("4_WhatsApp_Plate_Ahmedabad_Civil_Chharo.jpg",quality=94,subsampling=0)
