import re,json,base64
from playwright.sync_api import sync_playwright
maps=open('/home/claude/r/website/map.js',encoding='utf-8').read()
M=re.findall(r'\["([^"]+)", (\d+), (\d+), "([^"]+)"\]',maps); assert len(M)==34
R={'અમરેલી':['રસીદ સુમરા (જિલ્લા)','અસ્લમ ગાહા (સહયોગી)','ઋત્વિક રાઠોડ (ધારી)'],'રાજકોટ':['નયન રાવરાણી (જિલ્લા)','ચિરાગ સોલંકી (જેતપુર)'],'ગીર સોમનાથ':['રજાક નાયા (જિલ્લા)'],'ભાવનગર':['અબ્બાસ રવજાણી (મહુવા)'],'દાહોદ':['કિશોરકુમાર ડબગર (જિલ્લા)','અમરતભાઈ ડબગર (ફતેપુરા)'],'કચ્છ':['એન. વિશ્વકર્મા (જિલ્લા)']}
assert sum(map(len,R.values()))==10 and set(R)<={m[0] for m in M}
NG={'ગીર સોમનાથ':(0,12),'સાબરકાંઠા':(4,-6),'મહેસાણા':(-4,6),'નવસારી':(-8,4),'તાપી':(8,0)}
paths=labels=''
for d,x,y,p in M:
    x,y=int(x),int(y); on=d in R; hq=d=='સુરત'
    paths+=f'<path d="{p}" fill="{"#101c48" if hq else "#be1228" if on else "#e6e8ee"}" stroke="#fff" stroke-width="2"/>'
    a,b=NG.get(d,(0,0)); t={'દેવભૂમિ દ્વારકા':'દ્વારકા'}.get(d,d)
    if d=='ગીર સોમનાથ': labels+=f'<text x="{x-20}" y="{y+66}" class="o">{t}</text><circle cx="{x}" cy="{y+12}" r="15" fill="#fff" stroke="#101c48" stroke-width="3"/><text x="{x}" y="{y+19}" class="n">{len(R[d])}</text>'; continue
    labels+=f'<text x="{x+a}" y="{y+b+5}" class="{"w" if on or hq else "g"}">{t}</text>'
    if on: labels+=f'<circle cx="{x}" cy="{y+28}" r="15" fill="#fff" stroke="#101c48" stroke-width="3"/><text x="{x}" y="{y+35}" class="n">{len(R[d])}</text>'
b64=lambda p:base64.b64encode(open(p,'rb').read()).decode()
F='/home/claude/r/tools/fonts/NotoGuj%d.ttf'
cards=''.join(f'<div class="c"><h3>{d} <small>{len(l)}</small></h3>'+''.join(f'<p>{n}</p>' for n in l)+'</div>' for d,l in R.items())
html=f'''<!doctype html><meta charset="utf-8"><style>
@font-face{{font-family:g;font-weight:700;src:url(data:font/ttf;base64,{b64(F%700)})}}@font-face{{font-family:g;font-weight:900;src:url(data:font/ttf;base64,{b64(F%900)})}}
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1240px;height:1754px;font-family:g;font-weight:700;color:#101c48;background:#fff;display:flex;flex-direction:column}}
.top{{border-top:20px solid #be1228;text-align:center;padding:14px}}.top img{{height:150px}}
h1{{background:#101c48;color:#fff;text-align:center;font-size:48px;font-weight:900;padding:8px}}
svg{{width:1180px;margin:14px auto 0;display:block}}text{{text-anchor:middle;font-family:g}}.g{{font-size:15px;fill:#4a4f60}}.w{{font-size:19px;font-weight:900;fill:#fff}}.o{{font-size:19px;font-weight:900;fill:#be1228}}.n{{font-size:20px;font-weight:900;fill:#101c48}}
.key{{display:flex;justify-content:center;gap:34px;font-size:22px;margin:12px}}.key i{{display:inline-block;width:22px;height:22px;margin-right:8px;vertical-align:-3px}}
.list{{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;padding:6px 40px}}.c{{border:3px solid #be1228;border-radius:12px;padding:8px 14px}}h3{{color:#be1228;font-size:27px;font-weight:900}}h3 small{{float:right}}p{{font-size:22px;line-height:1.6}}
footer{{margin-top:auto;background:#101c48;color:#fff;text-align:center;font-size:28px;font-weight:900;padding:14px}}</style>
<div class="top"><img src="data:image/png;base64,{b64('/home/claude/r/tools/office_posters/logo_digital.png')}"></div><h1>ગુજરાતમાં ભારત સેતુ પત્રકાર નેટવર્ક 2027</h1>
<svg viewBox="0 0 1000 780">{paths}{labels}</svg>
<div class="key"><span><i style="background:#be1228"></i>પત્રકાર નિમાયા: 6 જિલ્લા</span><span><i style="background:#101c48"></i>હેડ ઓફિસ: સુરત</span><span><i style="background:#e6e8ee"></i>બાકી: 27 જિલ્લા</span></div>
<div class="list">{cards}</div><footer>કુલ 10 પત્રકાર  |  WhatsApp: 93263 58974  |  bharatsetunews.com</footer>'''
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1240,'height':1754},device_scale_factor=2)
    g.set_content(html); g.evaluate('document.fonts.ready')
    print(g.evaluate('document.body.scrollHeight'),g.evaluate("document.querySelector('footer').getBoundingClientRect().top - document.querySelector('.list').getBoundingClientRect().bottom"))
    g.screenshot(path='/home/claude/idc/BharatSetu_Gujarat_Map_A4.png'); b.close()
from PIL import Image
im=Image.open('/home/claude/idc/BharatSetu_Gujarat_Map_A4.png').convert('RGB')
im.save('/home/claude/idc/BharatSetu_Gujarat_Map_A4.jpg',quality=95,dpi=(300,300),subsampling=0); im.save('/home/claude/idc/BharatSetu_Gujarat_Map_A4.pdf',resolution=300,quality=95,subsampling=0)
print(im.size)
