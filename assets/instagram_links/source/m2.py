import base64
from playwright.sync_api import sync_playwright as P
b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
F='package/files/baloo-bhai-2-%s-800-normal.woff2'
logo='data:image/png;base64,'+b('repo/assets/brand/bharat_setu_logo.png')
W='fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"'
I=[("1_YouTube","#d3121b","#8d0a10","વિડિયો",'<circle cx="50" cy="50" r="44" fill="#fff"/><path d="M40 29L72 50L40 71Z" fill="#c1121b"/>'),
("2_Khabar_Moklo","#f08a00","#b85c00","ખબર આપો",f'<path d="M12 40v20h16l38 22V18L28 40z" fill="#fff"/><path d="M30 64l6 24h12l-5-18z" fill="#fff"/><path d="M78 36q10 14 0 28M88 25q18 25 0 50" {W}/>'),
("3_App","#123a8c","#0a1f52","એપ",f'<rect x="25" y="4" width="50" height="92" rx="9" fill="#fff"/><path d="M50 26v32M36 46l14 14 14-14M36 74h28" fill="none" stroke="#123a8c" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'),
("4_WhatsApp_Group","#159a4b","#0a5e2c","ગ્રુપ",'<g fill="#fff"><circle cx="22" cy="36" r="11"/><circle cx="78" cy="36" r="11"/><path d="M2 76q0-24 20-24 8 0 13 5-9 8-9 19zM98 76q0-24-20-24-8 0-13 5 9 8 9 19z"/><circle cx="50" cy="30" r="15"/><path d="M27 84q0-34 23-34t23 34z"/></g>'),
("5_Website",None,None,"વેબસાઇટ",''),
("6_Facebook","#2a62c9","#163c86","ફોલો",'<path d="M50 88C20 66 8 52 8 34 8 20 18 11 30 11q13 0 20 12Q57 11 70 11c12 0 22 9 22 23 0 18-12 32-42 54z" fill="#fff"/>'),
("7_X","#2b2b2b","#000","ન્યૂઝ",'<path d="M58 2L18 56h26l-8 42 46-58H54z" fill="#fff"/>')]
css="".join("@font-face{font-family:G%d;src:url(data:font/woff2;base64,%s)}"%(i,b(F%n)) for i,n in enumerate(["gujarati","latin"]))
def page(n,a,c,t,s):
  if a: bg=f"linear-gradient(160deg,{a},{c})"; mid=f'<svg viewBox="0 0 100 100" style="width:620px;height:620px;margin-top:80px;filter:drop-shadow(0 18px 22px #0006)">{s}</svg>'; col="#fff"
  else: bg="#fff"; mid=f'<img src="{logo}" style="width:1010px;margin-top:150px">'; col="#c1121b"
  return f'<style>{css}*{{margin:0}}body{{width:1080px;height:1080px;background:{bg};text-align:center;font-family:G0,G1;position:relative}}p{{position:absolute;bottom:25px;width:100%;font-size:{215 if len(t)>6 else 250}px;line-height:1.3;color:{col};white-space:nowrap}}</style><div style="position:absolute;inset:0;background:radial-gradient(circle at 50% 30%,#ffffff{'44' if a else '00'},transparent 60%)"></div><div style="position:relative">{mid}</div>{'<p>'+t+'</p>' if a else ''}'
with P() as p:
  br=p.chromium.launch(executable_path="/usr/bin/google-chrome"); g=br.new_page(viewport=dict(width=1080,height=1080))
  for x in I:
    g.set_content(page(*x)); g.evaluate("document.fonts.ready"); g.wait_for_timeout(200); g.screenshot(path=f"out/{x[0]}.png")
