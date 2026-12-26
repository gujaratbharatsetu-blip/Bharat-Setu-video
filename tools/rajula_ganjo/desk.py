exec(open("/home/claude/repo/tools/rajkot_zoo_dipdo/thumb.py").read().split("DR=Image.open")[0])
def desk(d,x,y,c=0,z=1.):
    n,p="રસીદ સુમરા","રિપોર્ટર";f,g,k=F(44*z,0),F(56*z),F(38*z,0);a=d.textlength("અહેવાલ",f)+46*z;w=a+max(d.textlength(n,g),d.textlength(p,k))+64*z;h=136*z;x=x-w/2 if c else x
    d.rounded_rectangle((x,y,x+w,y+h),14,fill="white",outline=(200,200,206),width=3);d.rounded_rectangle((x,y,x+a,y+h),14,fill=RED);d.text((x+a/2,y+h/2+3),"અહેવાલ",font=f,fill="white",anchor="mm");m=x+a+(w-a)/2;d.text((m,y+h*.36),n,font=g,fill=DK,anchor="mm");d.text((m,y+h*.77),p,font=k,fill=RED,anchor="mm")
