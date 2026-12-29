import sys,json,urllib.parse;sys.path.insert(0,'/tmp')
from cd import *
UC='Mozilla/5.0 (Linux; Android 14; SM-A155F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Mobile Safari/537.36'
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,user_agent=UC,service_workers='block')
    log=[];nav=[]
    def rt(r):
        q=json.loads(r.request.post_data or '{}');log.append(q);a=q.get('a');J={'ok':1}
        if a=='otp':J['r']='R1'
        if a=='ok':J=({'ok':0,'e':'code'} if q['c']=='1111' else {'ok':1,'t':'tok.x','n':q['n'],'likes':[]})
        r.fulfill(body=json.dumps(J),headers={'access-control-allow-origin':'*'},content_type='application/json')
    c.route('**/script.google.com/**',rt);c.route('**/wa.me/**',lambda r:(nav.append(r.request.url),r.fulfill(body='x')));c.route('**/www.youtube.com/**',lambda r:(nav.append(r.request.url),r.fulfill(body='x')))
    g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)))
    g.add_init_script("const mm=window.matchMedia.bind(window);window.matchMedia=q=>/standalone/.test(q)?{matches:true,addListener(){},addEventListener(){}}:mm(q);try{localStorage.bsz3=Date.now()+9e8;sessionStorage.bso=1;localStorage.bsn2=Date.now()}catch{};window.YT=[];document.addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('a[href*=\"youtube.com/\"]');if(a){YT.push([a.href,e.defaultPrevented])}})")
    g.goto(B);g.wait_for_timeout(2500);g.evaluate("document.getElementById('ns')?.remove()")
    g.click('#sb');g.fill('#q','અમરેલી');g.wait_for_timeout(400);print('search',g.locator('#m h2').first.inner_text());g.fill('#q','zzzz');g.wait_for_timeout(300);print('none',g.evaluate("document.getElementById('m').innerText")[:70].replace('\n',' '));g.click('#sb')
    g.evaluate("location.hash='seva'");g.wait_for_timeout(400);t=g.evaluate("[...document.querySelectorAll('#m button b,#m .tl b')].map(x=>x.innerText)");print('services',t)
    n=g.locator('#m button').count();miss=[]
    for i in range(n):
        g.evaluate("location.hash='seva'");g.wait_for_timeout(150);x=g.locator('#m button').nth(i);nm=x.inner_text().replace('\n',' ');x.evaluate('e=>e.click()');g.wait_for_timeout(200);h=g.evaluate("location.hash")
        if h=='#seva':miss.append(nm)
        g.evaluate("document.querySelectorAll('dialog[open]').forEach(d=>d.close?.())")
    print('dead buttons',miss)
    g.evaluate("localStorage.removeItem('bsf');location.hash='home'");g.wait_for_timeout(500)
    k=g.locator('#m a.v');u=[]
    for i in range(4):
        k.nth(i).evaluate('e=>e.click()');g.wait_for_timeout(400);u.append(g.locator('#ld').count())
        if 'youtube' in g.url or 'intent' in g.url:g.goto(B);g.wait_for_timeout(1500)
    print('login shown after video',u)
    if not g.locator('#ld').count():g.evaluate("document.getElementById('lb').click()")
    g.wait_for_timeout(300);g.fill('#ld input[name=name]','નમૂનો');g.fill('#ld input >> nth=1','12345');g.click('#ld .b');g.wait_for_timeout(300);print('bad number:',g.inner_text('#ld .lm'))
    g.fill('#ld input >> nth=1','9100000001');g.click('#ld .b');g.wait_for_timeout(500);print('sent',[q['a'] for q in log]);print(g.inner_text('#ld')[:160].replace('\n',' '))
    v=[i for i in range(g.locator('#ld input').count()) if g.locator('#ld input').nth(i).is_visible()];print('visible inputs',v)
    g.locator('#ld input').nth(v[-1]).fill('1111');g.locator('#ld button.b >> visible=true').first.click();g.wait_for_timeout(400);print('wrong code:',g.inner_text('#ld .lm') if g.locator('#ld').count() else 'closed')
    if g.locator('#ld').count():g.locator('#ld input').nth(v[-1]).fill('2222');g.locator('#ld button.b >> visible=true').first.click();g.wait_for_timeout(700)
    print('in',g.evaluate("Object.keys(localStorage).filter(k=>/^bsu/.test(k))"),g.url[:60]);print('ERR',er)
