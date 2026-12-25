from PIL import ImageEnhance
from sc import *
src=open('../repo/tools/navagam_khataro/thumb.py').read()
ns={};exec(src.split("def rep(d")[0],ns);logo,frame,fit,pill,en=(ns[k] for k in("logo","frame","fit","pill","en"))
def rep(d,x,y,c=0,z=1.):
    f,g=F(46*z,0),F(52*z);t="રસીદ સુમરા, અમરેલી";a=d.textlength("અહેવાલ",f)+46*z;w=a+d.textlength(t,g)+54*z;h=110*z;x=x-w/2 if c else x
    d.rounded_rectangle((x,y,x+w,y+h),14,fill="white",outline=(200,200,206),width=3);d.rounded_rectangle((x,y,x+a,y+h),14,fill=RED);d.text((x+a/2,y+h/2+3),"અહેવાલ",font=f,fill="white",anchor="mm");d.text((x+a+(w-a)/2,y+h/2+3),t,font=g,fill=DK,anchor="mm")
def man(h):
    p=Image.open("cut.png").convert("RGBA");p=p.crop(p.getchannel("A").point(lambda v:255*(v>60)).getbbox());k=h/p.height;q=p.resize((int(p.width*k),h),Image.LANCZOS);a=q.getchannel("A").point(lambda v:max(0,min(255,int((v-90)*2.2))));r=en(q.convert("RGB"),1.15).filter(ImageFilter.UnsharpMask(3,90,2)).convert("RGBA");r.putalpha(a);return r
def box(w):
    subprocess.run("ffmpeg -v error -y -ss 1.2 -i raw/in.mp4 -frames:v 1 b.png",shell=True);p=Image.open("b.png").convert("RGB").crop((40,300,472,700));p=ImageEnhance.Brightness(en(p.resize((w,int(400*w/432)),Image.LANCZOS),1.15)).enhance(1.35);return p
if __name__=="__main__":
    W,H=1920,1080;g=Image.linear_gradient("L").resize((W,H)).point(lambda v:255-int(v*.12));im=Image.merge("RGB",(g,g,g))
    q=man(850);im.paste(q,(W-q.width+60,H-850),q);frame(im,box(400),770,640,-5);logo(im,330,-16,12);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="lm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=12,stroke_fill="white")
    pill(d,60,50,92,"અમરેલી",F(60,0));s="પોલીસના ગ્રાઉન્ડમાં";t(56,270,s,fit(d,s,150,1130),DK);s="બેટરી ગાયબ?";t(56,480,s,fit(d,s,210,1080),RED);s="ડ્રાઈવરનો";t(60,690,s,F(100),GR);t(60,825,"આક્ષેપ",F(130),RED);rep(d,60,935,0,1.0);im.save("1_YouTube_Long_Amreli_Police_HQ_Gadi_Thumbnail.jpg",quality=93,subsampling=0)
    W,H=1080,1920;g=Image.linear_gradient("L").resize((W,H)).point(lambda v:255-int(v*.12));im=Image.merge("RGB",(g,g,g))
    q=man(880);im.paste(q,(W-q.width+190,440),q);fd=Image.new("L",(W,H));fd.paste(Image.linear_gradient("L").resize((W,150)),(0,1130));ImageDraw.Draw(fd).rectangle((0,1280,W,H),fill=255);im.paste((238,238,240),mask=fd)
    frame(im,box(420),24,820,-5);logo(im,300,-26,190);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="mm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=12,stroke_fill="white")
    t(40,275,"અમરેલી",F(150),RED,"lm");t(46,395,"પોલીસ હેડક્વાર્ટર",F(60,0),DK,"lm");s="પોલીસના ગ્રાઉન્ડમાં";t(W/2,1345,s,fit(d,s,150,W-90),DK);s="બેટરી ગાયબ?";t(W/2,1505,s,fit(d,s,200,W-90),RED);t(W/2,1640,"ડ્રાઈવરનો આક્ષેપ",F(72),GR);rep(d,W/2,1720,1,1.05);im.save("2_YouTube_Short_Amreli_Police_HQ_Gadi_Cover.jpg",quality=93,subsampling=0)
