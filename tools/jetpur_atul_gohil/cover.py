from thumb import *
W,H=1080,1920
def mk(name):
    im=Image.new("RGB",(W,H),(250,250,250));p=person(800);place(im,p,170,465)
    fd=Image.new("L",(W,H));fd.paste(Image.linear_gradient("L").resize((W,110)),(0,1165));ImageDraw.Draw(fd).rectangle((0,1275,W,H),fill=255);im.paste((250,250,250),mask=fd)
    d=ImageDraw.Draw(im);logo(im,W-20,205,(300,230));t=lambda x,y,s,f,c,a="mm":d.text((x,y),s,font=f,fill=c,anchor=a,stroke_width=10,stroke_fill="white")
    t(36,285,"જેતપુર",F(200),RED,"lm");s="નવાગઢ, જિલ્લો રાજકોટ";t(44,435,s,fit(d,s,58,680,0),GR,"lm")
    s="ચાલતા ચાલતા";t(W/2,1345,s,fit(d,s,150,W-120),GR);s="ઢળી પડ્યા!";t(W/2,1510,s,fit(d,s,200,W-100),RED);s="41 વર્ષના અતુલભાઈ ગોહિલ";t(W/2,1655,s,fit(d,s,72,W-140),DK)
    w=240+d.textlength("ચિરાગ સોલંકી, જેતપુર",F(46));rep(d,(W-w)/2,1735);im.save(name,quality=93)
mk("2_YouTube_Short_Cover_Jetpur_Atul_Gohil.jpg")
Image.open("2_YouTube_Short_Cover_Jetpur_Atul_Gohil.jpg").resize((450,800)).save("t.jpg")
