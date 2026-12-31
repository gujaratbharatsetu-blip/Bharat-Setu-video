from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920
lg=Image.open('logo.png').convert('RGBA')
lg=lg.crop(lg.getchannel('A').point(lambda v:255 if v>20 else 0).getbbox())
def fit(w,h):
    im=lg.copy(); im.thumbnail((w,h),Image.LANCZOS); return im
def font(s,k='gujarati'):
    f=ImageFont.truetype(k+'.ttf',s)
    ax=f.get_variation_axes()
    f.set_variation_by_axes([700 if a['name'] in (b'Weight','Weight') else a['default'] for a in ax]); return f
def text(d,y,t,s,col):
    f=font(s)
    while d.textlength(t,font=f)>W-90: s-=2; f=font(s)
    d.text((W/2,y),t,font=f,fill=col,anchor='mm',stroke_width=4,stroke_fill=(30,10,0,255))
o=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(o)
s=fit(300,230); o.alpha_composite(s,(W-s.width-30,90))
# "AI" from the Latin file, the Gujarati word from the Gujarati file
x=40
for t,k in (('AI ','latin'),('દ્રશ્ય','gujarati')):
    f=font(36,k); d.text((x,1270),t,font=f,fill=(255,255,255,230),anchor='ls',stroke_width=3,stroke_fill=(0,0,0,220)); x+=d.textlength(t,font=f)
o.save('base.png')
e=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(e)
for y in range(H): d.line([(0,y),(W,y)],fill=(20,6,0,int(140*min(1,max(0,(y-150)/500)))))
b=fit(720,500); e.alpha_composite(b,((W-b.width)//2,320))
gold=(255,211,90,255); white=(255,255,255,255)
text(d,890,'આખા ગુજરાતને જોડતો ભારત સેતુ',66,gold)
def cities(y,names):
    f=font(46); g=64
    ws=[d.textlength(n,font=f) for n in names]; x=(W-sum(ws)-g*(len(names)-1))/2
    for i,(n,w) in enumerate(zip(names,ws)):
        d.text((x,y),n,font=f,fill=white,anchor='lm',stroke_width=3,stroke_fill=(30,10,0,255)); x+=w
        if i<len(names)-1: d.ellipse([x+g/2-7,y-7,x+g/2+7,y+7],fill=gold); x+=g
cities(985,['અમદાવાદ','સુરત','રાજકોટ']); cities(1055,['અમરેલી','વડોદરા','ભુજ'])
text(d,1155,'નવા વર્ષની હાર્દિક શુભકામના',66,white)
text(d,1222,'સબસ્ક્રાઇબ કરો  •  જય દ્વારિકાધીશ' if False else 'સબસ્ક્રાઇબ કરો  |  જય દ્વારિકાધીશ',46,gold)
f,fl=font(34),font(34,'latin')
parts=[('\u00a9 ',fl),('ભારત સેતુ ન્યૂઝ',f),(' | ',fl),('આ ગીત પરવાનગી વિના કોપી કરવું નહીં',f)]
x=(W-sum(d.textlength(t,font=q) for t,q in parts))/2
for t,q in parts:
    d.text((x,1290),t,font=q,fill=white,anchor='ls',stroke_width=3,stroke_fill=(30,10,0,255)); x+=d.textlength(t,font=q)
e.save('end.png')
