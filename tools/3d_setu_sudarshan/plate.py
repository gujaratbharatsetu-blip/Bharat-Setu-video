import base64,threading,http.server,functools
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
def serve(d):
    sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=d));threading.Thread(target=sv.serve_forever,daemon=True).start();return sv.server_port
pw=sync_playwright().start();b=pw.chromium.launch(args=['--ignore-gpu-blocklist']);g=b.new_page()
g.goto(f'http://127.0.0.1:{serve("pub")}/index.html?w=1080');g.wait_for_function('window.ready',timeout=240000)
d=g.evaluate("async()=>{await frame(13.6);const c=document.createElement('canvas');c.width=1080;c.height=1920;c.getContext('2d').drawImage(raw().cv,0,0,1080,1920);return c.toDataURL('image/jpeg',.95)}")
open('/home/claude/w/out/scene.jpg','wb').write(base64.b64decode(d[23:]))
F='/home/claude/repo/tools/fonts'
h=f'''<meta charset=utf8><style>@font-face{{font-family:N;src:url(repo/tools/fonts/NotoGuj900.ttf)}}@font-face{{font-family:H;src:url(repo/tools/fonts/Hind700.ttf)}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;position:relative;overflow:hidden;background:#fff;font-family:H;color:#262b38}}body>*{{position:absolute}}
.i{{left:0;top:330px;width:1080px;height:735px;background:url(w/out/scene.jpg) 0 -650px/1080px;-webkit-mask-image:linear-gradient(transparent,#000 8%,#000 86%,transparent)}}
.h{{left:0;right:0;text-align:center;white-space:nowrap;font-family:N;line-height:1.25}}
ul{{left:62px;top:1385px;list-style:none;padding:0}}li{{font-size:47px;line-height:72px;padding-left:46px;position:relative;color:#4b4b50;white-space:nowrap}}li:before{{content:"";position:absolute;left:0;top:20px;width:22px;height:22px;border-radius:50%;background:#bf0f1b}}
.r{{left:50%;transform:translateX(-50%);top:1650px;display:flex;white-space:nowrap;font-size:41px;line-height:60px;border:3px solid #ccd;border-radius:14px;overflow:hidden}}.r b{{background:#bf0f1b;color:#fff;padding:18px 26px}}.r span{{padding:18px 26px}}</style>
<div style="left:0;right:0;top:0;height:16px;background:#bf0f1b"></div><img src=repo/assets/brand/bharat_setu_logo.png style="left:370px;top:36px;width:340px"><div class=i></div>
<div style="left:50px;top:360px;background:#bf0f1b;color:#fff;font-size:44px;line-height:1;padding:22px 34px 14px;border-radius:12px">ઓખા - બેટ દ્વારકા</div>
<div class=h style="top:1050px;font-size:100px">500 મીટર, થાંભલો નહીં!</div><div class=h style="top:1195px;font-size:132px;color:#bf0f1b">તો પડતો કેમ નથી?</div>
<ul><li>દરિયાની વચ્ચે 500 મીટરનો ગાળો</li><li>એક થાંભલો 130 મીટર ઊંચો</li><li>તમારા ગામના નાળા પર પુલ ક્યારે?</li></ul>
<div class=r><b>3D સેતુ</b><span>જુઓ 3D એનિમેશનમાં, સહેલી ભાષામાં</span></div>
<div style="left:0;right:0;bottom:0;height:120px;background:#bf0f1b;color:#fff;font-size:46px;line-height:128px;text-align:center">પૂરો વીડિયો YouTube પર: ભારત સેતુ ન્યૂઝ</div>'''
open('/home/claude/plate.html','w').write(h)
p=b.new_page(viewport={'width':1080,'height':1920});p.goto(f'http://127.0.0.1:{serve("/home/claude")}/plate.html');p.evaluate('document.fonts.ready');p.wait_for_timeout(700)
print(p.evaluate("[...document.querySelectorAll('.h,li,.r')].map(e=>{const r=document.createRange();r.selectNodeContents(e);return Math.round(r.getBoundingClientRect().width)})"))
p.screenshot(path='out/4_WhatsApp_Plate_Sudarshan_Setu.jpg',type='jpeg',quality=93);b.close();pw.stop()
