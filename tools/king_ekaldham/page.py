from playwright.sync_api import sync_playwright
css='''@font-face{font-family:G;src:url(../repo/tools/fonts/NotoGuj900.ttf);font-weight:900}@font-face{font-family:G;src:url(../repo/tools/fonts/NotoGuj700.ttf);font-weight:700}
*{box-sizing:border-box;margin:0}body{font-family:G,sans-serif;font-weight:900;color:#1d2230}'''
th=f'''<meta charset=utf8><style>{css}
body{{width:1920px;height:1080px;position:relative;overflow:hidden;background:linear-gradient(#fff,#e3e5ea)}}body>*{{position:absolute}}
.b{{right:-90px;bottom:0;height:930px}}.t{{left:640px;top:440px;width:480px;border:12px solid #fff;box-shadow:0 10px 34px #0007;transform:rotate(-4deg)}}
.l{{right:40px;top:26px;width:270px}}.p{{left:60px;top:52px;background:#d7101e;color:#fff;font-size:58px;line-height:1;padding:24px 34px 18px;border-radius:14px}}
.h{{left:56px;font-size:178px;line-height:1.2;white-space:nowrap;-webkit-text-stroke:22px #fff;paint-order:stroke fill}}
.r{{left:60px;bottom:52px;display:flex;font-size:44px;line-height:1.3;background:#fff;border:3px solid #ccd;border-radius:14px;overflow:hidden}}.r b{{background:#d7101e;color:#fff;padding:20px 26px}}.r span{{padding:20px 28px}}</style>
<img class=t src=trishul.jpg><img class=b src=bapu.png><img class=l src=../repo/assets/brand/bharat_setu_logo.png>
<div class=p>એકલધામ, કચ્છ</div><div class=h style="top:185px">સેન્સર બોર્ડ</div><div class=h style="top:400px;color:#d7101e;font-size:150px">સૂતું હતું?</div>
<div class=h style="top:660px;font-size:74px;-webkit-text-stroke:14px #fff;color:#555c6b"><span style="color:#d7101e">‘કિંગ’</span> સામે<br>મહંતનો મોરચો</div>
<div class=r><b>અહેવાલ</b><span>એન. વિશ્વકર્મા, કચ્છ જિલ્લા પત્રકાર</span></div>'''
cv=f'''<meta charset=utf8><style>{css}
body{{width:1080px;height:1920px;position:relative;overflow:hidden;background:linear-gradient(#fff,#e3e5ea)}}body>*{{position:absolute}}
.b{{left:-120px;top:560px;height:920px}}.t{{left:40px;top:560px;width:430px;border:12px solid #fff;box-shadow:0 10px 34px #0007;transform:rotate(-5deg)}}.l{{right:36px;top:200px;width:290px}}
.f{{left:0;right:0;top:1180px;height:740px;background:linear-gradient(#e6e8ec00,#e6e8ec 22%)}}
.n{{left:44px;top:190px;font-size:140px;line-height:1.25;color:#d7101e}}.m{{left:50px;top:380px;font-size:56px;line-height:1.3}}
.h{{left:0;right:0;text-align:center;white-space:nowrap;line-height:1.2;-webkit-text-stroke:20px #fff;paint-order:stroke fill}}
.r{{left:50%;transform:translateX(-50%);top:1640px;display:flex;white-space:nowrap;font-size:42px;line-height:1.3;background:#fff;border:3px solid #ccd;border-radius:14px;overflow:hidden}}.r b{{background:#d7101e;color:#fff;padding:18px 24px}}.r span{{padding:18px 24px}}</style>
<img class=t src=trishul.jpg><img class=b src=bapu.png><div class=f></div><img class=l src=../repo/assets/brand/bharat_setu_logo.png><div class=n>એકલધામ</div><div class=m>ભરૂડિયા, જિલ્લો કચ્છ</div>
<div class=h style="top:1230px;font-size:168px">સેન્સર બોર્ડ</div><div class=h style="top:1425px;font-size:168px;color:#d7101e">સૂતું હતું?</div>
<div class=r><b>અહેવાલ</b><span>એન. વિશ્વકર્મા, કચ્છ જિલ્લા પત્રકાર</span></div>'''
S=[("src/90113d15-image.jpg","૧. એકલધામ મંદિર","ગામ અને મહંતની ઓળખ"),("trishul.jpg","૨. ત્રિશૂળવાળું દ્રશ્ય","“વાંધો શેનો?” વખતે"),("b101.png","૩. યોગી દેવનાથ બાપુ","આક્ષેપ, માંગ અને બાઈટ"),("src/889d3d52-image.jpg","૪. મંદિરનો અંદરનો ભાગ","‘પઠાણ’ની જૂની વાત વખતે"),("src/6403919a-image.jpg","૫. ‘કિંગ’નું પોસ્ટર","રિલીઝ અને વિરોધ"),("src/02fdc225-image.jpg","૬. શાહરુખ ખાન","સીન કપાયો, કાતરનું ગ્રાફિક્સ")]
sb=f'''<meta charset=utf8><style>{css}body{{width:1080px;height:1500px;background:#eef0f4;padding:36px}}h1{{font-size:50px;line-height:1.4;color:#d7101e;margin-bottom:22px}}.g{{display:grid;grid-template-columns:1fr 1fr;gap:24px}}.c{{background:#fff;border-radius:14px;overflow:hidden;height:426px}}.c img{{width:100%;height:290px;object-fit:contain;background:#1d2230;display:block}}.c p{{font-size:34px;line-height:1.35;padding:14px 18px 0}}.c i{{font-style:normal;font-weight:700;font-size:28px;color:#555c6b;display:block}}</style><h1>‘કિંગ’ વિવાદ: કયો ફોટો ક્યાં આવશે</h1><div class=g>'''+''.join(f'<div class=c><img src="{a}"><p>{b}<i>{c}</i></p></div>' for a,b,c in S)+'</div>'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--allow-file-access-from-files"])
    for n,h,s in(("1_YouTube_Long_King_Ekaldham_Thumbnail",th,(1920,1080)),("2_YouTube_Short_King_Ekaldham_Cover",cv,(1080,1920))):
        open(n+".html","w").write(h);g=b.new_page(viewport={"width":s[0],"height":s[1]});g.goto(f"file:///home/claude/king/{n}.html");g.wait_for_timeout(600);g.screenshot(path=n+".jpg",type="jpeg",quality=92)
