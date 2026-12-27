exec(open('m2.py').read().split('with P()')[0])
import os
ICON=f'<img src="data:image/png;base64,{b("fb.png")}" style="height:230px">' if os.path.exists('fb.png') else '<svg width="210" height="210" viewBox="0 0 100 100"><path d="M50 90C18 66 6 52 6 33 6 18 17 9 29 9q14 0 21 13Q57 9 71 9c12 0 23 9 23 24 0 19-12 33-44 57z" fill="#1f5fd0"/></svg>'
j=lambda f:'data:image/jpeg;base64,'+b(f)
h=f'''<style>{css}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1080px;overflow:hidden;position:relative;background:radial-gradient(circle at 68% 35%,#4f8df5,#1f5fd0 45%,#0b2a6b);font-family:G0,G1;color:#fff}}
.d{{position:absolute;width:520px;height:1700px;background:#b10f17;transform:rotate(24deg);left:-150px;top:-330px;border-right:16px solid #fff}}
.t{{position:absolute;border:12px solid #fff;border-radius:34px;box-shadow:0 26px 50px #000a}}
.l{{position:absolute;left:34px;top:34px;width:380px;height:300px;background:#fff;border-radius:46px;display:flex;align-items:center;justify-content:center;box-shadow:0 16px 34px #0007}}.l img{{width:350px}}
p{{position:absolute;left:440px;width:620px;text-align:center;top:52px;font-size:250px;line-height:1.2;text-shadow:0 8px 14px #0006}}</style>
<div class=d></div>
<img class=t src="{j('t2.jpg')}" style="width:820px;left:-90px;top:425px;transform:rotate(-11deg)"><img class=t src="{j('t3.jpg')}" style="width:820px;left:350px;top:405px;transform:rotate(10deg)">
<img class=t src="{j('t1.jpg')}" style="width:990px;left:45px;top:470px">
<div class=l><img src="{logo}"></div><p>ફોલો</p>
<div style="position:absolute;overflow:hidden;left:705px;top:785px;width:350px;height:270px;background:#fff;border-radius:44px;box-shadow:0 14px 34px #000b;display:flex;align-items:center;justify-content:center">{ICON}</div>'''
with P() as p:
  g=p.chromium.launch(executable_path="/usr/bin/google-chrome").new_page(viewport=dict(width=1080,height=1080)); g.set_content(h); g.wait_for_timeout(400); g.screenshot(path='out/6_Facebook.png')
