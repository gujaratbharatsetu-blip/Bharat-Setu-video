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
if __name__=="__main__":
    W,H=1080,1920;g=Image.linear_gradient("L").resize((W,H)).point(lambda v:255-int(v*.12));im=Image.merge("RGB",(g,g,g))
    q=doc(940);im.paste(q,(W-q.width+90,500),q);fd=Image.new("L",(W,H));fd.paste(Image.linear_gradient("L").resize((W,150)),(0,1160));ImageDraw.Draw(fd).rectangle((0,1310,W,H),fill=255);im.paste((240,240,242),mask=fd)
    frame(im,xr(470),24,880,-5);logo(im,300,-26,262);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="mm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=12,stroke_fill="white")
    t(40,345,"અમદાવાદ",F(140),RED,"lm");t(46,460,"સિવિલ હોસ્પિટલ, અસારવા",F(56,0),DK,"lm");s="છાતીમાં";t(W/2,1345,s,fit(d,s,150,W-90),DK);s="શું હતું?";t(W/2,1480,s,fit(d,s,165,W-90),RED);rep(d,W/2,1565,1,.95);im.save("3_Instagram_Ahmedabad_Civil_Chharo_Cover.jpg",quality=93,subsampling=0)
