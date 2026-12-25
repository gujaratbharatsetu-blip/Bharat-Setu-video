from jb import *
def rep(z=1.0):
    f=F(50*z,0);g=F(58*z);t="ભારત સેતુ ન્યૂઝ ડેસ્ક";a=int(tl("અહેવાલ",f)+56*z);w=a+int(tl(t,g)+70*z);h=int(130*z);p=30
    im=shadowed(w,h,p,16);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),16,fill="white");d.rounded_rectangle((p,p,p+a,p+h),16,fill=RED);d.rectangle((p+a-18,p,p+a,p+h),fill=RED)
    d.text((p+a/2,p+h/2+3),"અહેવાલ",font=f,fill="white",anchor="mm");d.text((p+a+(w-a)/2,p+h/2+4),t,font=g,fill=DK,anchor="mm");return im
