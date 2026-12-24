s=open('/home/claude/repo/tools/chhatadiya/short10.py').read()
import re
def r(a,b):
    global s
    assert a in s,a;s=s.replace(a,b)
i=s.index('hE=xE=');j=s.index('def mk():')
s=s[:i]+'''qE=5.3;EL=3.9;TOT=qE+EL
SG=[("715",.95,.75,0,1.95),("654",19.4,1,1.95,3.6),("721",3.4,1,3.6,qE)]
CD=[(0,3.5,LA[0][2]),(3.6,qE,LA[1][2])]
'''+s[j:]
r("BharatSetu_Chhatadiya_thumbnail_16x9.jpg","BharatSetu_Jafrabad_NetraCamp_thumbnail_16x9.jpg");r("BharatSetu_Chhatadiya_10sec","BharatSetu_Jafrabad_NetraCamp_10sec")
r('raw/960.mp4",5,1','raw/654.mp4",9,1')
s=re.sub(r'\n    if t>=xE:.*','',s)
i=s.index('for (k,a,b),t in zip');j=s.index('put(fade(bed(TOT')
s=s[:i]+'put(fade(VO[:int(5.2*SR)]),0);put(fade(VO[int(5.27*SR):int(6.6*SR)]),qE+.35)\n'+s[j:]
r('load("raw/966.mp4",0,6.9,','load("raw/654.mp4",8,13.5,')
open('short10.py','w').write(s)
p=open('/home/claude/repo/tools/chhatadiya/plate.py').read()
i=p.index('W,H=1080,1920')
p='from thumb_base import *\n'+p[i:]
i=p.index('b=Image.open("bg.png")');j=p.index('def fit(')
p=p[:i]+'''w,h=W-80,640;b=Image.open("bg.png").convert("RGB");r=max(w/b.width,h/b.height);b=b.resize((int(b.width*r)+1,int(b.height*r)+1),Image.LANCZOS);y0=int((b.height-h)*.75);ph=Image.blend(b.crop(((b.width-w)//2,y0,(b.width-w)//2+w,y0+h)).filter(ImageFilter.GaussianBlur(2)),Image.new("RGB",(w,h),"white"),.45)
def put(P,hh,x):
    q=P.resize((int(P.width*hh/P.height),hh),Image.LANCZOS);g=Image.new("L",ph.size);g.paste(q.getchannel("A"),(x,h-hh));ph.paste((40,40,48),mask=g.filter(ImageFilter.GaussianBlur(18)).point(lambda v:int(v*.6)));ph.paste(q,(x,h-hh),q)
put(BM,600,-10);put(HS,575,w-565)
m=Image.new("L",ph.size);ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),26,fill=255);im.paste(ph,(40,390),m)
'''+p[j:]
i=p.index('f=F(40,0);w0');p=p[:i]+'''f=F(40,0);w0=d.textlength("જાફરાબાદ, અમરેલી",f)+50;pill(60+w0/2,352,76,"જાફરાબાદ, અમરેલી",f,RED)
def nm(cx,y,s,r_):
    a,b_=F(42),F(29,0);w_=max(d.textlength(s,a),d.textlength(r_,b_))+44;d.rounded_rectangle((cx-w_/2,y,cx+w_/2,y+98),12,fill="white",outline=(205,205,210),width=3);d.rectangle((cx-w_/2,y+8,cx-w_/2+9,y+90),fill=RED);d.text((cx+4,y+34),s,font=a,fill=RED,anchor="mm");d.text((cx+4,y+75),r_,font=b_,fill=DK,anchor="mm")
nm(270,958,"ભરતભાઈ મેર","બક્ષીપંચ મોરચા ઉપપ્રમુખ");nm(770,958,"હીરાભાઈ સોલંકી","ધારાસભ્ય, રાજુલા")
s="આંખનું ઓપરેશન મફત!";d.text((W/2,1165),s,font=fit(s,130,W-90),fill=RED,anchor="mm");s="જાફરાબાદમાં નિઃશુલ્ક નેત્ર કેમ્પ";d.text((W/2,1300),s,font=fit(s,90,W-100),fill=DK,anchor="mm")
for i,s in enumerate(["24 ડિસેમ્બર, નગરપાલિકા ટાઉનહોલ","વિરનગર આંખની હોસ્પિટલના તબીબોએ તપાસ કરી","જરૂરિયાતમંદોને દવા અને નેત્રમણિ નિઃશુલ્ક","મોટી સંખ્યામાં દર્દીઓએ લાભ લીધો"]):
    y=1430+i*84;d.ellipse((70,y-11,92,y+11),fill=RED);d.text((116,y+3),s,font=fit(s,54,W-170,0),fill=GR,anchor="lm")
d.rectangle((0,H-120,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-58),s,font=fit(s,50,W-80,0),fill="white",anchor="mm")
im.save("BharatSetu_Jafrabad_NetraCamp_WhatsApp_plate.jpg",quality=94)
'''
open('plate.py','w').write(p)
t=open('../netra/thumb.py').read();open('thumb_base.py','w').write(t[:t.index('def mk(')])
