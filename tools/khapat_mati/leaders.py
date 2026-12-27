"""framed leader photo on the left, place on the right (replaces the soft-edged cut-out of the home minister)"""
import re
s=open('preview.py').read();exec(s[:s.index("def person(")]+s[s.index("def fin("):s.index("person('assets")].replace("(T.W-c.shape[1])//2","CX-c.shape[1]//2").replace("T.H-T.bh-c.shape[0]-22","T.H-T.bh-c.shape[0]-60"))
CX=1290
def frame(img,box,w,h,name,role):
    p=Image.open(R+img).convert('RGB').crop(box);p=p.resize((w,h),3);k=np.array(p);k=cv2.addWeighted(k,1.35,cv2.GaussianBlur(k,(0,0),2.2),-.35,0);p=Image.fromarray(k)
    b=16;sh=150;W,H=w+2*b,h+2*b+sh;im=shadowed(W,H);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+W,30+H),20,fill='white');im.paste(p,(30+b,30+b))
    y=30+b+h;d.rounded_rectangle((30,y+8,30+W,30+H),20,fill=RED);d.rectangle((30,y+8,30+W,y+40),fill=RED)
    f=F(62)
    while tl(name,f)>W-50:f=F(f.size-2)
    d.text((30+W/2,y+58),name,font=f,fill='white',anchor='mm');d.text((30+W/2,y+122),role,font=F(38,0),fill='white',anchor='mm');return np.array(im)
def scene(bg,crop,ph,l1,segs,out,blur=0):
    fr=T.fit(bg,*crop);
    if blur: fr=cv2.GaussianBlur(fr,(0,0),blur)
    T.blit(fr,ph,90,(T.H-T.bh-ph.shape[0])//2);fin(fr,l1,segs,out)
st=rd('assets/places/gir_somnath/una_police_station.jpg');st=cv2.copyMakeBorder(st[70:470,0:1010],0,0,335,0,cv2.BORDER_REFLECT)
hs=frame('assets/people/harsh_sanghavi_dycm_portrait.jpg',(130,40,830,840),610,697,'હર્ષભાઈ સંઘવી','નાયબ મુખ્યમંત્રી, ગૃહ ખાતું')
scene(st,(.62,.4,1.0),hs,'ટ્રેક્ટર દેખાયું?',[('ઉના ',0),('પોલીસને સવાલ',1)],'/tmp/l1.png')
kr=frame('website/neta/m93.webp',(0,0,260,260),600,600,'કાળુભાઈ રાઠોડ','ધારાસભ્ય, ઉના')
scene(trac,(.62,.5,1.12),kr,'ક્યારે બોલશો?',[('માટી તમારા જ ',0),('મતવિસ્તારની છે',1)],'/tmp/l2.png')
a,b=[cv2.imread(f'/tmp/l{i}.png') for i in(1,2)];g=np.full((2180,1920,3),255,np.uint8);g[:1080]=a;g[1100:]=b;cv2.imwrite('/home/claude/khapat/Khapat_Netao_Frames.jpg',cv2.resize(g,(1280,1453),interpolation=cv2.INTER_AREA),[1,92])
