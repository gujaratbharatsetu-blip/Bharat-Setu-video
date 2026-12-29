import sys;sys.path.insert(0,'/tmp')
from cd import *
UC='Mozilla/5.0 (Linux; Android 14; SM-A155F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Mobile Safari/537.36'
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':360,'height':780},device_scale_factor=2,is_mobile=True,has_touch=True,user_agent=UC)
    g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.add_init_script("const mm=window.matchMedia.bind(window);window.matchMedia=q=>/standalone/.test(q)?{matches:true,addListener(){},addEventListener(){}}:mm(q);try{localStorage.bsz3=Date.now()+9e8;sessionStorage.bso=1;localStorage.bsn2=Date.now()}catch{}")
    g.goto(B);g.wait_for_timeout(4000);g.reload();g.wait_for_timeout(2500);c.set_offline(True);g.reload();g.wait_for_timeout(6000);print('offline videos',g.locator('#m a.v').count(),'msg',g.locator('#off').is_visible())
    for h in('mandi','hava','bhav','diary','team'):
        g.evaluate(f"location.hash='{h}'");g.wait_for_timeout(1200);print(h,g.evaluate("document.getElementById('m').innerText")[:80].replace('\n',' '))
    c.set_offline(False);g.reload();g.wait_for_timeout(2500);g.evaluate("location.hash='home'");g.wait_for_timeout(500);g.screenshot(path='/tmp/q1.png');g.evaluate("location.hash='seva'");g.wait_for_timeout(500);g.screenshot(path='/tmp/q2.png');g.evaluate("location.hash='jillo'");g.wait_for_timeout(500);g.screenshot(path='/tmp/q3.png');g.evaluate("location.hash='podcast'");g.wait_for_timeout(500);g.screenshot(path='/tmp/q4.png');g.evaluate("location.hash='me'");g.wait_for_timeout(500);g.screenshot(path='/tmp/q5.png');print('ERR',er)
