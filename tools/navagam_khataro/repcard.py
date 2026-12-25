from jb import *
NAME,POST="ઇન્દ્રજીત સાયરીયા","રાજકોટ જિલ્લા સહયોગી પત્રકાર"
def rep(z=1.0):
    f=F(50*z,0);g=F(54*z);k=F(36*z,0);a=int(tl("અહેવાલ",f)+56*z);w=a+int(max(tl(NAME,g),tl(POST,k))+64*z);h=int(150*z);p=30
    im=shadowed(w,h,p,16);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),16,fill="white");d.rounded_rectangle((p,p,p+a,p+h),16,fill=RED);d.rectangle((p+a-18,p,p+a,p+h),fill=RED)
    x=p+a+(w-a)/2;d.text((p+a/2,p+h/2+3),"અહેવાલ",font=f,fill="white",anchor="mm");d.text((x,p+h*.36),NAME,font=g,fill=DK,anchor="mm");d.text((x,p+h*.76),POST,font=k,fill=RED,anchor="mm");return im
