exec(open('m2.py').read().split('with P()')[0])
j=lambda f:'data:image/jpeg;base64,'+b(f); pn=lambda f:'data:image/png;base64,'+b(f)
def base(g1,g2,g3,dc,word,fs,body,badge,bs=''):
  return f'''<style>{css}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1080px;overflow:hidden;position:relative;background:radial-gradient(circle at 68% 35%,{g1},{g2} 45%,{g3});font-family:G0,G1;color:#fff}}
.d{{position:absolute;width:520px;height:1700px;background:{dc};transform:rotate(24deg);left:-150px;top:-330px;border-right:16px solid #fff}}
.t{{position:absolute;border:12px solid #fff;border-radius:34px;box-shadow:0 26px 50px #000a}}
.l{{position:absolute;left:34px;top:34px;width:380px;height:300px;background:#fff;border-radius:46px;display:flex;align-items:center;justify-content:center;box-shadow:0 16px 34px #0007}}.l img{{width:350px}}
.w{{position:absolute;left:430px;width:640px;height:300px;top:34px;font-size:{fs}px;line-height:300px;text-align:center;white-space:nowrap;text-shadow:0 8px 14px #0006}}
.b{{position:absolute;overflow:hidden;left:705px;top:785px;width:350px;height:270px;background:#fff;border-radius:44px;box-shadow:0 14px 34px #000b;display:flex;align-items:center;justify-content:center;{bs}}}</style>
<div class=d></div>{body}<div class=l><img src="{logo}"></div><div class=w>{word}</div><div class=b>{badge}</div>'''
def stack(a,c,f): return f'''<img class=t src="{j(a)}" style="width:820px;left:-90px;top:425px;transform:rotate(-11deg)"><img class=t src="{j(c)}" style="width:820px;left:350px;top:405px;transform:rotate(10deg)"><img class=t src="{j(f)}" style="width:990px;left:45px;top:470px">'''
globe='<svg width="215" height="215" viewBox="0 0 100 100" fill="none" stroke="#12348a" stroke-width="7"><circle cx="50" cy="50" r="44"/><ellipse cx="50" cy="50" rx="19" ry="44"/><path d="M6 50h88M13 28h74M13 72h74"/></svg>'
meg=I[1][4].replace('#fff','#d96f00')
web=f'''<div style="position:absolute;left:45px;top:425px;width:990px;height:585px;background:#15171c;border-radius:36px;padding:20px;box-shadow:0 26px 50px #000a"><img src="{pn('web.png')}" style="width:950px;border-radius:18px;display:block"></div><div style="position:absolute;left:0;top:1004px;width:1080px;height:40px;background:linear-gradient(#e6e8ee,#9aa0ad);border-radius:6px 6px 30px 30px"></div>'''
tip='''<div class=t style="left:45px;top:400px;width:990px;height:620px;background:#fff;color:#c1121b;padding:34px 44px"><div style="font-size:128px;line-height:1.25">તમારા ગામનું</div><div style="font-size:190px;line-height:1.2;color:#12348a">સત્ય!</div><div style="display:inline-block;background:#c1121b;color:#fff;font-size:62px;line-height:1.3;border-radius:20px;padding:10px 26px;margin-top:12px">નામ ગુપ્ત રહેશે</div></div>'''
ppl=I[3][4].replace('#fff','#0a7a3c')
grp=f'''<div class=t style="left:45px;top:400px;width:990px;height:620px;background:#fff;color:#c1121b;padding:34px 44px"><div style="font-size:128px;line-height:1.25">ગુજરાતના</div><div style="font-size:172px;line-height:1.25;color:#0a7a3c">સમાચાર</div><div style="display:inline-block;background:#c1121b;color:#fff;font-size:62px;line-height:1.3;border-radius:20px;padding:10px 26px;margin-top:22px">સીધા WhatsApp પર</div><svg style="position:absolute;right:50px;top:20px" width="270" height="270" viewBox="0 0 100 100">{ppl}</svg></div>'''
O=[("4_WhatsApp_Group",base('#3ccf78','#12984a','#06502a','#b10f17','ગ્રુપ',250,grp,f'<img src="{pn("wa.png")}" style="height:225px">'))]
with P() as p:
  g=p.chromium.launch(executable_path="/usr/bin/google-chrome").new_page(viewport=dict(width=1080,height=1080))
  for n,h in O: g.set_content(h); g.wait_for_timeout(400); g.screenshot(path=f'out/{n}.png')
