from jb import *
def rep(n,z=1.0):
    f=F(50*z,0);a=int(tl("અહેવાલ",f))+56;w=a+int(tl(n,f))+70;h=int(100*z);p=30
    im=shadowed(w,h,p,16);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),16,fill="white");d.rounded_rectangle((p,p,p+a,p+h),16,fill=RED)
    d.text((p+a/2,p+h/2+3),"અહેવાલ",font=f,fill="white",anchor="mm");d.text((p+a+(w-a)/2,p+h/2+3),n,font=f,fill=DK,anchor="mm");return im
if __name__=="__main__": rep("ઇન્દ્રજીત સાયરીયા",1.1).save("rep.png")
