from PIL import Image,ImageDraw,ImageFont
W,H=1080,1350
F='fonts/Gu.ttf'
im=Image.new('RGB',(W,H),'white')
p=Image.open('/mnt/user-data/uploads/9d866642-image.jpg').convert('RGB')
ph=820; s=max(W/p.width,ph/p.height); p=p.resize((int(p.width*s)+1,int(p.height*s)+1))
x=(p.width-W)//2; y=(p.height-ph)//2
im.paste(p.crop((x,y,x+W,y+ph)),(0,0))
lg=Image.open('bharat_setu_logo.png').convert('RGBA'); lg=lg.resize((170,int(lg.height*170/lg.width)))
im.paste(lg,(W-195,25),lg)
d=ImageDraw.Draw(im)
def t(y,s,sz,fill):
    f=ImageFont.truetype(F,sz)
    while d.textlength(s,font=f)>W-60: sz-=2; f=ImageFont.truetype(F,sz)
    d.text((W/2,y),s,font=f,fill=fill,anchor='mm')
d.rectangle((0,ph,W,ph+10),fill=(200,20,30))
t(895,'પંખીડાં રે,',96,(12,30,84))
t(1010,'પાછાં આવજો',96,(200,20,30))
t(1110,'ખાંભલીયા (રાજુલા)ની સાંજ, હજારો પક્ષીઓની ઉડાન',46,(30,30,30))
d.rectangle((0,1170,W,H),fill=(12,30,84))
t(1228,'પૂરો વીડિયો YouTube પર જુઓ',52,(255,212,60))
t(1297,'ભારત સેતુ (BHARAT SETU) ન્યૂઝ',44,'white')
im.save('out/4_WhatsApp_Plate_Pankhida.jpg',quality=93)
