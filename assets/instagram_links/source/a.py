import re
src=open('m2.py').read().split('with P()')[0]; exec(src)
sh='data:image/png;base64,'+b('shot.png')
h=f'''<style>{css}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1080px;overflow:hidden;position:relative;background:radial-gradient(circle at 68% 35%,#e2323a,#b10f17 45%,#5e060b);font-family:G0,G1;color:#fff}}
.d{{position:absolute;width:520px;height:1700px;background:#12348a;transform:rotate(24deg);left:-150px;top:-330px;border-right:16px solid #fff}}
.ph{{position:absolute;left:498px;top:58px;width:540px;height:1190px;background:#111;border-radius:72px;padding:22px;box-shadow:0 0 0 5px #777,-30px 40px 70px #000a;transform:rotate(5deg)}}
.ph img{{width:100%;border-radius:52px;display:block}}
.l{{position:absolute;left:34px;top:60px;width:400px;height:320px;background:#fff;border-radius:46px;display:flex;align-items:center;justify-content:center;box-shadow:0 16px 34px #0007}}
.l img{{width:365px}}
p{{position:absolute;left:40px;line-height:1.15;text-shadow:0 8px 14px #0006}}</style>
<div class=d></div><div class=ph><img src="{sh}"></div><div class=l><img src="{logo}"></div>
<p style="top:470px;font-size:272px">એપ</p>
<svg style="position:absolute;left:118px;top:830px;filter:drop-shadow(0 8px 12px #0006)" width="190" height="190" viewBox="0 0 100 100"><circle cx="50" cy="50" r="48" fill="#fff"/><path d="M50 20v38M32 42l18 18 18-18M30 76h40" fill="none" stroke="#c1121b" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/></svg>'''
with P() as p:
  g=p.chromium.launch(executable_path="/usr/bin/google-chrome").new_page(viewport=dict(width=1080,height=1080)); g.set_content(h); g.wait_for_timeout(400); g.screenshot(path='out/3_App.png')
