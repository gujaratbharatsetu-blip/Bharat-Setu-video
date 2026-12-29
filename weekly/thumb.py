from build import *
im=Image.new('RGB',(W,H),(247,247,249));d=ImageDraw.Draw(im)
d.rectangle((0,0,W,150),fill=RED);d.text((55,80),'21 થી 27 ડિસેમ્બર 2026',font=f(92),fill='white',anchor='lm')
def put(n,h,x,bottom=H):
    p=cut(f'g/{n}.png');p=p.resize((int(p.width*h/p.height),h),Image.LANCZOS);s=Image.new('RGBA',p.size);s.putalpha(p.getchannel('A').point(lambda v:v*.4));s=s.filter(ImageFilter.GaussianBlur(16));im.paste(s,(x-14,bottom-h+8),s);im.paste(p,(x,bottom-h),p)
put('danabhai_bharwad_sinhbal',900,1000,1100)
def t(y,s,z,w,c):d.text((55,y),s,font=fit(s,z,w),fill=c,anchor='lm',stroke_width=12,stroke_fill='white')
t(345,'ટોપ 7',270,900,RED);t(590,'સમાચાર',210,900,GR)
d.rounded_rectangle((55,735,960,905),18,fill=RED);q='નંબર 1 કયો?';d.text((507,825),q,font=fit(q,130,850),fill=Y,anchor='mm')
q='આખા અઠવાડિયાનું ગુજરાત';d.text((55,995),q,font=fit(q,74,900),fill=NAVY,anchor='lm')
l=logo.copy();l=cut('/home/claude/repo/assets/brand/bharat_setu_logo.png');l.thumbnail((330,250));im.paste(l,(1575,10),l)
im.resize((1280,720),Image.LANCZOS).save('1_YouTube_Long_Top7_Thumbnail.jpg',quality=93)
