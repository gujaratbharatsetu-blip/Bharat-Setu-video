import sys;sys.path.insert(0,'/tmp')
from cd import *
R=['home','3d','district','videos','shorts','top','send','join','team','ads','about','app','vote','bhav','seva','me','liked','daya','diary','neta','jillo','gyan','hava','mandi','card','podcast','test','r-rasid','n-m41','n-r3','nonsense']
UC='Mozilla/5.0 (Linux; Android 14; SM-A155F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Mobile Safari/537.36'
J="({w:document.documentElement.scrollWidth-innerWidth,t:(document.getElementById('m').innerText+document.getElementById('acc').innerText).trim().length,u:/undefined|NaN|\\[object|\\bnull\\b|\\bfalse\\b/.test(document.body.innerText),n:[...document.querySelectorAll('button,a')].filter(x=>x.offsetWidth&&!(x.innerText.trim()||x.getAttribute('aria-label')||x.querySelector('img[alt]:not([alt=\"\"])'))).length,s:[...document.querySelectorAll('#m button,#m a.b,#bar button')].filter(x=>x.offsetWidth&&x.offsetHeight<28).map(x=>x.innerText.slice(0,20)).slice(0,4)})"
with sync_playwright() as p:
    b=p.chromium.launch()
    for alone in(1,0):
      for w in(320,360,412):
        c=b.new_context(viewport={'width':w,'height':760},is_mobile=True,has_touch=True,user_agent=UC,service_workers='block');g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)))
        g.add_init_script(("const mm=window.matchMedia.bind(window);window.matchMedia=q=>/standalone/.test(q)?{matches:true,addListener(){},addEventListener(){}}:mm(q);" if alone else "")+"try{localStorage.bsz3=Date.now()+9e8;sessionStorage.bso=1;localStorage.bsn2=Date.now()}catch{}")
        g.goto(B+'?a=1#home');g.wait_for_timeout(1500);bad=0
        for h in R:
            g.evaluate(f"location.hash='{h}'");g.wait_for_timeout(260);o=g.evaluate(J)
            if o['w']>0 or o['t']<60 or o['u'] or o['n'] or er:print('app' if alone else 'web',w,h,o,er[:2]);bad+=1;er.clear()
            if w==360 and alone and o['s']:print('small',h,o['s'])
        print('app' if alone else 'web',w,'bad',bad)
