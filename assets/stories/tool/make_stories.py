# BHARAT SETU daily stories: python3 make_stories.py data_story.json outdir
import json,sys,pathlib
from playwright.sync_api import sync_playwright
R=pathlib.Path(__file__).resolve().parents[3]; d=json.load(open(sys.argv[1])); out=pathlib.Path(sys.argv[2]); out.mkdir(exist_ok=True)
u=lambda p:(R/p).as_uri()
CSS=f"""
@font-face{{font-family:H;src:url({u('tools/fonts/Hind700.ttf')});font-weight:700}}
@font-face{{font-family:H;src:url({u('tools/fonts/Hind600.ttf')});font-weight:600}}
@font-face{{font-family:N;src:url({u('tools/fonts/NotoGuj900.ttf')})}}
*{{box-sizing:border-box;margin:0}} body{{width:1080px;height:1920px;position:relative;overflow:hidden;background:var(--d);font-family:H,N,sans-serif;font-weight:700;color:var(--ink)}}
.bl{{position:absolute;inset:-60px;background-size:cover;background-position:50% 50%;filter:blur(34px) saturate(1.1);opacity:.55}}
.ti{{position:absolute;inset:0;background:linear-gradient(180deg,transparent 0,var(--m) 48%,var(--d) 100%);opacity:.93}}
.ph{{position:absolute;inset:0 0 auto 0;height:1020px;background-size:cover;-webkit-mask-image:linear-gradient(180deg,#000 58%,transparent)}}
.sh{{position:absolute;inset:0;background:radial-gradient(760px 520px at 88% 15%,rgba(0,0,0,.62),transparent 72%),linear-gradient(180deg,rgba(0,0,0,.28),transparent 22%),linear-gradient(180deg,transparent 22%,var(--s) 43%,transparent 56%)}}
.lg{{position:absolute;right:46px;top:178px;width:330px;filter:drop-shadow(0 10px 18px rgba(0,0,0,.55))}}
.hd{{position:absolute;left:56px;right:56px;top:0;height:800px;display:flex;flex-direction:column;justify-content:flex-end;color:#fff}}
.k{{align-self:flex-start;background:var(--a);color:var(--ink);font-size:38px;line-height:1.3;padding:12px 24px 5px;border-radius:12px}}
.kr{{display:flex;align-items:center;gap:20px}} .dt{{font-size:32px;line-height:1.3;padding-top:7px;color:#fff;text-shadow:0 0 10px #000,0 2px 8px #000,0 0 20px #000}}
h1{{font-family:N;font-size:116px;line-height:1.28;margin-top:12px;font-weight:400;text-shadow:0 6px 22px rgba(0,0,0,.5)}} h1 b{{color:var(--a);font-weight:400}}
.bd{{position:absolute;top:840px;left:36px;right:36px;height:832px;padding:34px 36px 0;background:rgba(255,255,255,.965);border-radius:40px;box-shadow:0 24px 60px rgba(0,0,0,.35)}}
.ft{{position:absolute;bottom:92px;left:56px;right:56px;color:#fff;font-size:36px;line-height:1.3;display:flex;justify-content:space-between}} .ft span:first-child{{color:var(--a)}}
.src{{position:absolute;left:56px;right:56px;top:1688px;font-size:25px;line-height:1.4;font-weight:600;color:rgba(255,255,255,.85)}}
.red{{color:var(--r)}} .num{{font-family:H;white-space:nowrap}}
"""
TH=dict(morning='--m:#8a3212;--d:#3c1208;--s:rgba(70,20,6,.62);--a:#ffc83d;--r:#c8420f;--ink:#3a1509;--t:#fff1e2',
 fuel='--m:#7d0f1b;--d:#26040a;--s:rgba(45,4,10,.6);--a:#ffd447;--r:#b9121f;--ink:#33090f;--t:#fdeeee',
 gold='--m:#0d4a3b;--d:#04201a;--s:rgba(3,28,22,.62);--a:#f5cf6b;--r:#a8142a;--ink:#08322a;--t:#eaf5f0')
X={'gold.jpg':'.ph{inset:30px auto auto -70px;width:900px;height:640px;background-size:100% auto;background-repeat:no-repeat;-webkit-mask-image:radial-gradient(56% 56% at 50% 50%,#000 60%,transparent)}.bl{opacity:.22}.sh{background:linear-gradient(180deg,transparent 18%,var(--s) 30%,transparent 48%)}'}
def page(bg,pos,kick,title,body,src):
    th=TH[bg.split('.')[0]]; im=u('assets/stories/bg/'+bg)
    return f"""<meta charset=utf-8><style>:root{{{th}}}{CSS}{X.get(bg,'')}</style><div class=bl style="background-image:url({im})"></div><div class=ti></div><div class=ph style="background-image:url({im});background-position:{pos}"></div><div class=sh></div>
<div class=hd><div class=kr><div class=k>{kick}</div></div><h1>{title}</h1></div><img class=lg src="{u('assets/brand/bharat_setu_logo.png')}">
<div class=bd>{body}</div><div class=src>{src}</div><div class=ft><span>ફોલો કરો ભારત સેતુ ન્યૂઝ</span><span style='font-size:32px'>{d['date']}, {d['weekday']}</span></div>"""
m,f,k=d['morning'],d['fuel'],d.get('market')
cell="style='flex:1;background:var(--t);border-radius:22px;padding:24px 30px 16px'"
lab="style='font-size:36px;color:color-mix(in srgb,var(--ink) 68%,white);line-height:1.3'"
sp=f"<div style='background:var(--a);border-radius:18px;padding:20px 30px 10px;font-size:46px;line-height:1.35;text-align:center'>{m['special']}</div>" if m.get('special') else ''
P={}
c4=''.join(f"<div style='background:var(--t);border-radius:22px;padding:22px 6px 14px'><div style='font-size:31px;line-height:1.3;opacity:.72'>{x}</div><div class='num{' red' if i>1 else ''}' style='font-size:54px;line-height:1.25'>{y}</div></div>" for i,(x,y) in enumerate([c for c in [('સૂર્યોદય',m['sunrise']),('સૂર્યાસ્ત',m['sunset']),('મહત્તમ',m['tmax']+'°' if m.get('tmax') else ''),('લઘુત્તમ',m['tmin']+'°' if m.get('tmin') else '')] if c[1]]))
nc4=c4.count('border-radius:22px')
P['1_suprabhat']=page('morning.jpg','50% 60%','સુપ્રભાત','શુભ સવાર, <b>સુરત</b>',f"""
<div style='display:flex;align-items:center;gap:34px'><div class=num style='font-size:210px;line-height:1;color:var(--r);height:190px'>{d['day']}</div><div style='font-size:62px;line-height:1.3'>{d['month']}<br><span class=red>{d['weekday']}</span></div></div>
<div style='margin:16px 0 22px;border-left:12px solid var(--r);padding-left:28px'><div style='font-family:N;font-weight:400;font-size:72px;line-height:1.35'>{m['tithi']}</div><div style='font-size:36px;color:color-mix(in srgb,var(--ink) 68%,white);line-height:1.3'>{m['tithi_note']}</div></div>
<div style='display:grid;grid-template-columns:repeat({nc4},1fr);gap:14px;margin-bottom:22px;text-align:center'>{c4}</div>
<div style='display:flex;justify-content:space-between;font-size:42px;margin-bottom:18px'><span>વિક્રમ સંવત {m['samvat']}</span><span>ચંદ્ર રાશિ: <span class=red>{m['rashi']}</span></span></div>{sp}""",m['source'])
tag=lambda t:f"<div style='background:var(--m);color:#fff;border-radius:18px;padding:20px 26px 10px;font-size:42px;line-height:1.35;text-align:center'>{t}</div>"
G="display:grid;grid-template-columns:1.75fr 1.1fr .85fr"
rows=''.join(f"<div style='{G};align-items:baseline;padding:30px 14px 18px;border-bottom:3px solid var(--t);line-height:1.3'><span style='font-size:52px'>{r[0]} <span style='font-size:30px;color:color-mix(in srgb,var(--ink) 68%,white)'>{r[1]}</span></span><span class='num red' style='font-size:62px;text-align:right'>₹{r[2]}</span><span class=num style='font-size:34px;color:color-mix(in srgb,var(--ink) 68%,white);text-align:right'>{r[3]}</span></div>" for r in f['rows'])
P['2_indhan']=page('fuel.jpg','50% 62%',f['asof'],'પેટ્રોલ-ડીઝલ<br><b>સુરતમાં કેટલું?</b>',f"""
<div style='{G};background:var(--m);color:#fff;border-radius:16px;padding:18px 14px 8px;font-size:38px;line-height:1.3;text-align:right'><span style='text-align:left'>ઇંધણ</span><span>ભાવ</span><span>તારીખ</span></div>{rows}
<div style='height:30px'></div>{tag(f['tag'])}""",f['source'])
def chg(v):
    if not v: return "<div style='height:45px'></div>"
    dn=v.startswith('-'); c='#c4161c' if dn else '#0b7d3e'
    return f"<div class=num style='font-size:36px;line-height:1.25;color:{c}'><svg width=26 height=23 viewBox='0 0 34 30'><path d='{'M0 2H34L17 30Z' if dn else 'M0 28H34L17 0Z'}' fill='{c}'/></svg> {v.lstrip('+-')}</div>"
def block(r):
    c=lambda x,l:f"<div style='background:var(--t);text-align:center;border-left:{l}'><div style='background:var(--m);color:var(--a);font-size:42px;line-height:1.3;padding:15px 0 7px'>{x[0]}</div><div class=num style='font-size:55px;line-height:1.2;padding-top:20px'>{x[1]}</div>{chg(x[2])}"+(f"<div style='font-size:27px;line-height:1.3;opacity:.75'>{x[3]}</div>" if x[3] else '')+"<div style='height:16px'></div></div>"
    return f"<div style='display:grid;grid-template-columns:230px {'1fr 1fr' if len(r)>3 else '1fr'};border-radius:24px;overflow:hidden;margin-bottom:26px'><div style='background:var(--d);color:#fff;display:flex;flex-direction:column;justify-content:center;text-align:center;font-size:40px;line-height:1.3;padding:8px'>{r[0]}<span style='font-size:30px;color:var(--a)'>{r[1]}</span></div>{c(r[2],'0')}{c(r[3],'4px solid #fff') if len(r)>3 else ''}</div>"
if k: P['3_bajar']=page('gold.jpg','50% 50%',k['asof'],k.get('title','સુરત બજાર<br><b>સોનું-ચાંદી</b>'),''.join(block(k[x]) for x in ('idx','metal','fx') if k.get(x)),k['source'])
# choghadiya: 8 equal parts from sunrise to sunset, first one fixed by weekday (0=Monday)
import datetime
CY=['ઉદ્વેગ','ચલ','લાભ','અમૃત','કાળ','શુભ','રોગ']; GOOD={'ચલ','લાભ','અમૃત','શુભ'}
wd=datetime.date.fromisoformat(d['iso']).weekday(); st=[3,6,2,5,1,4,0][wd]
mn=lambda t,pm:int(t[:2])%12*60+int(t[3:])+(720 if pm else 0); r0,r1=mn(m['sunrise'],0),mn(m['sunset'],1)
hm=lambda x:f"{((int(x+.5)//60)-1)%12+1:02d}:{int(x+.5)%60:02d}"
cr=''
for i in range(8):
    n=CY[(st+i)%7]; g=n in GOOD; q=(r1-r0)/8
    cr+=f"<div style='display:grid;grid-template-columns:1fr 1.5fr 1fr;align-items:center;font-size:42px;line-height:1.3;padding:14px 24px 6px;margin-bottom:17px;border-radius:14px;background:{'#dff3e4' if g else 'var(--t)'}'><span style='color:{'#0b6b34' if g else 'var(--ink)'}'>{n}</span><span class=num style='text-align:center'>{hm(r0+q*i)} થી {hm(r0+q*(i+1))}</span><span style='text-align:right;font-size:34px;color:{'#0b6b34' if g else '#b3261e'}'>{'શુભ સમય' if g else 'ટાળવો'}</span></div>"
P['4_choghadiya']=page('morning.jpg','50% 60%','દિવસના ચોઘડિયા','આજના <b>ચોઘડિયા</b>',cr,'ગણતરી સુરતના સૂર્યોદય-સૂર્યાસ્ત પ્રમાણે. પરંપરાગત માન્યતા આધારિત.')
only=sys.argv[3].split(',') if len(sys.argv)>3 else None
if only: P={k_:v for k_,v in P.items() if k_[0] in only}
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920})
    for n,h in P.items():
        t=R/f'_{n}.html'; t.write_text(h); pg.goto(t.as_uri()); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
        o=pg.evaluate("()=>{const b=document.querySelector('.bd');return [Math.round(b.lastElementChild.getBoundingClientRect().bottom),document.querySelector('h1').offsetHeight]}"); print(n,'content bottom',o)
        pg.screenshot(path=str(out/f'BharatSetu_Surat_{n}.jpg'),type='jpeg',quality=93); t.unlink()
    b.close()
