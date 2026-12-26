import thumb as t_
from thumb import *
W,H=1080,1920
def cover(out):
    im=Image.new("RGB",(W,H),"white");im.paste(cut(PU,0,330,1472,1880,W,1380),(0,0));put(im,JP,720,-30,1330)
    m=Image.new("L",(W,H));m.paste(Image.linear_gradient("L").resize((W,110)),(0,1190));ImageDraw.Draw(m).rectangle((0,1300,W,H),fill=255);im.paste("white",mask=m)
    logo(im,300,230,-26,205);d=ImageDraw.Draw(im);t=tx(d);t(40,300,"લીલીયા",F(180),RED);t(46,430,"જિ. અમરેલી",F(64,0),DK);nm(d,300,1165,46)
    s="ખાડો કોનો?";t(W/2,1385,s,fit(d,s,130,W-90),DK,"mm");s="ભોગ કોનો?";t(W/2,1535,s,fit(d,s,190,W-80),RED,"mm");s="બાઈક સાથે બે જણા અંદર!";t(W/2,1665,s,fit(d,s,80,W-110),DK,"mm");rep(d,W/2,1735,1.,1);im.save(out,quality=93)
cover("2_YouTube_Short_Cover_Liliya_Khado.jpg")
