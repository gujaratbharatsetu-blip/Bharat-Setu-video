s=open('/tmp/t6.py').read();i=s.index("    g=pg(1);print('app start'");s=s[:i]+"""    bad=0
    R=['','#home','#district','#videos','#shorts','#send','#join','#team','#reporters','#ads','#ad','#about','#app','#vote','#bhav','#seva','#me','#daya','#liked','#top','#diary','#neta','#jillo','#gyan','#hava','#mandi','#card','#apps','#n-m41','#n-m165','#n-m999','#n-r3','#search','#privacy','#test','#nonsense','#%E0%A4%A']
    for size in((320,640),(360,760),(768,1024),(1366,768)):
        for app in(0,1):
            if app and size[0]>400:continue
            g=pg(app,"'granted'",size=size);g.evaluate("localStorage.bsu2='{\\"t\\":\\"a.b\\",\\"n\\":\\"રમેશ\\"}';sessionStorage.bso=1");errs=[];g.on('pageerror',lambda e:errs.append(str(e)))
            for h in R:
                g.goto(U+'?a=1'+h);g.wait_for_timeout(250)
                o=g.evaluate("({w:document.documentElement.scrollWidth-innerWidth,t:(document.querySelector('main:not([hidden])')||document.getElementById('acc')).innerText.trim().length,u:/undefined|NaN|\\\\[object|null/.test(document.body.innerText),i:[...document.images].filter(x=>x.complete&&!x.naturalWidth&&x.src.includes('127.0.0.1')).map(x=>x.src),e:[...document.querySelectorAll('a:not([href]),a[href=\\"\\"]')].length,n:[...document.querySelectorAll('button,a')].filter(x=>x.offsetWidth&&!(x.innerText.trim()||x.getAttribute('aria-label')||x.querySelector('img[alt]:not([alt=\\"\\"])'))).length})")
                if o['w']>0 or o['t']<40 or o['u'] or o['i'] or o['e'] or o['n'] or errs:print(size,'app' if app else 'web',h,o,errs);bad+=1;errs.clear()
    print('problems',bad)
    g=pg(0,"'granted'");
    for pth in('privacy/','vote/','malik/'):
        r=g.goto(U+pth);g.wait_for_timeout(300);print(pth,r.status,g.evaluate("document.documentElement.scrollWidth-innerWidth"))
"""
exec(s)
