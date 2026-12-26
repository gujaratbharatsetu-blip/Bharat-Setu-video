from jb import *
a=cv2.imread("rep.png");m=np.zeros(a.shape[:2],np.uint8);cv2.fillPoly(m,[np.array([[828,975],[858,975],[878,1000],[866,1062],[846,1100],[800,1098],[790,1060],[792,1010]])],255);a=cv2.inpaint(a,cv2.dilate(m,np.ones((7,7),np.uint8)),9,cv2.INPAINT_TELEA)
cv2.imwrite("rep.png",a)
s=cv2.imread("swag.png");r=s[245:350,1165:1335];hs=cv2.cvtColor(r,cv2.COLOR_BGR2HSV);g=cv2.cvtColor(r,cv2.COLOR_BGR2GRAY);med=cv2.medianBlur(g,51);mk=((med.astype(int)-g)>14).astype(np.uint8)*255;mk[:, :25]=0;mk=cv2.dilate(mk,np.ones((9,9),np.uint8));s[245:350,1165:1335]=cv2.inpaint(r,mk,7,cv2.INPAINT_TELEA);s[255:335,1190:1325]=cv2.GaussianBlur(s[255:335,1190:1325],(0,0),6);cv2.imwrite("swag.png",s)
d=Image.open("duo.png").convert("RGB")
for x0,y0,x1,y1,sl in((644,896,812,1026,0),(1232,960,1382,1088,0)):
    w=x1-x0;t=Image.new("RGBA",(w,y1-y0));q=ImageDraw.Draw(t);f=F(w*.30);q.text((w/2,(y1-y0)*.34),"ભારત",font=f,fill=(255,255,255,240),anchor="mm");q.text((w/2,(y1-y0)*.70),"સેતુ",font=f,fill=(255,255,255,240),anchor="mm");d.paste(t,(x0,y0),t)
d.save("duo.png");a=Image.fromarray(np.hstack([a[640:1140,600:1200],s[150:650,1000:1600]])[...,::-1]);b=d.crop((500,700,1500,1200));o=Image.new("RGB",(1200,1000));o.paste(a,(0,0));o.paste(b,(0,500));o.save("z.jpg")
