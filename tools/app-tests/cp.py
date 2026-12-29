import sys,json;sys.path.insert(0,'/tmp')
from cd import *
with sync_playwright() as p:
    b=p.chromium.launch()
    for alone in (1,0):
        c=b.new_context(service_workers='block',viewport={'width':390,'height':844},is_mobile=True,has_touch=True);log=[]
        def rt(r):log.append(json.loads(r.request.post_data or '{}'));r.fulfill(body='{"ok":1}',headers={'access-control-allow-origin':'*'},content_type='application/json')
        c.route('**/script.google.com/**',rt);h=c.new_page();h.on('pageerror',lambda e:print('ERR',e))
        h.goto(B);k='bsu2';h.evaluate("k=>{localStorage[k]=JSON.stringify({t:'tok.x',n:'નમૂનો'})}",k)
        if alone:h.add_init_script("const mm=window.matchMedia.bind(window);window.matchMedia=q=>/standalone/.test(q)?{matches:true,addListener(){},addEventListener(){}}:mm(q);try{localStorage.bsz3=Date.now()+9e8;sessionStorage.bso=1}catch{}")
        log.clear();h.reload();h.wait_for_timeout(6000);print('installed' if alone else 'browser',[q['a'] for q in log if q['a'] in('act','out')]);h.reload();h.wait_for_timeout(5500);print('again',[q['a'] for q in log if q['a'] in('act','out')])
        h.evaluate("document.getElementById('lb').click()");h.wait_for_timeout(300);h.click('#ld .b');h.wait_for_timeout(500);print('after logout',[q['a'] for q in log if q['a'] in('act','out')],h.evaluate("[!!localStorage['bsu2'],document.getElementById('lb').textContent]"))
