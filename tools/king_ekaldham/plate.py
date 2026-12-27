from playwright.sync_api import sync_playwright
css=open("page.py").read().split("css='''")[1].split("'''")[0]
h=f'''<meta charset=utf8><style>{css}
body{{width:1080px;height:1920px;position:relative;overflow:hidden;background:#fff}}body>*{{position:absolute}}
.top{{left:0;right:0;top:0;height:16px;background:#d7101e}}.l{{left:50%;transform:translateX(-50%);top:46px;width:360px}}
.im{{border-radius:24px;object-fit:cover}}.p{{left:60px;top:1026px;background:#d7101e;color:#fff;font-size:44px;line-height:1;padding:20px 28px 14px;border-radius:12px}}
.h{{left:0;right:0;text-align:center;line-height:1.2;white-space:nowrap}}ul{{left:70px;right:50px;top:1440px;list-style:none;padding:0}}li{{font-weight:700;font-size:43px;line-height:1.35;color:#4b5160;margin-bottom:12px;padding-left:46px;position:relative}}li:before{{content:"";position:absolute;left:0;top:18px;width:22px;height:22px;border-radius:50%;background:#d7101e}}
.r{{left:50%;transform:translateX(-50%);top:1672px;display:flex;white-space:nowrap;font-size:41px;line-height:1.3;border:3px solid #ccd;border-radius:14px;overflow:hidden}}.r b{{background:#d7101e;color:#fff;padding:16px 24px}}.r span{{padding:16px 24px}}
.f{{left:0;right:0;bottom:0;height:120px;background:#d7101e;color:#fff;font-size:44px;line-height:126px;text-align:center}}</style>
<div class=top></div><img class=l src=../repo/assets/brand/bharat_setu_logo.png>
<img class=im style="left:40px;top:390px;width:400px;height:350px" src=trishul.jpg><img class=im style="left:40px;top:764px;width:400px;height:356px;object-position:50% 20%" src=mandir.jpg>
<img class=im style="left:464px;top:390px;width:576px;height:730px;object-position:49% 0" src=b101.png><div class=p>એકલધામ, કચ્છ</div>
<div class=h style="top:1140px;font-size:112px">સેન્સર બોર્ડ</div><div class=h style="top:1268px;font-size:134px;color:#d7101e">સૂતું હતું?</div>
<ul><li>‘કિંગ’ ફિલ્મ સામે યોગી દેવનાથ બાપુનો મોરચો</li><li>દુર્ગા પૂજાના ફાઈટ સીન સામે વાંધો</li><li>વિરોધ પછી ફિલ્મમાંથી સીન હટાવાયો</li></ul>
<div class=r><b>અહેવાલ</b><span>એન. વિશ્વકર્મા, કચ્છ જિલ્લા પત્રકાર</span></div><div class=f>પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ</div>'''
open("plate.html","w").write(h)
with sync_playwright() as p:
    g=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--allow-file-access-from-files"]).new_page(viewport={"width":1080,"height":1920});g.goto("file:///home/claude/king/plate.html");g.wait_for_timeout(600);g.screenshot(path="4_WhatsApp_Plate_King_Ekaldham.jpg",type="jpeg",quality=93)
