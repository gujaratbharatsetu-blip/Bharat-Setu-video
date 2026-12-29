import sys;sys.path.insert(0,'/tmp')
from cd import *
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':360,'height':760},is_mobile=True,has_touch=True,user_agent='Mozilla/5.0 (Linux; Android 14) Chrome/140.0.0.0 Mobile')
    g=c.new_page();g.on('pageerror',lambda e:print('ERR',e));g.add_init_script("const mm=window.matchMedia.bind(window);window.matchMedia=q=>/standalone/.test(q)?{matches:true,addListener(){},addEventListener(){}}:mm(q)")
    g.goto(B);g.wait_for_timeout(3000);print('installed app: hash',repr(g.evaluate('location.hash')),'card',g.locator('#ic').count(),'false text',g.evaluate("[...document.getElementById('m').childNodes].filter(n=>n.nodeType===3).map(n=>n.data)"))
