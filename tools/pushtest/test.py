import sys,json,time,os,traceback
sys.path.insert(0,'website')
import push
from update import token
from playwright.sync_api import sync_playwright
from pywebpush import webpush
U='https://gujaratbharatsetu-blip.github.io/Bharat-Setu-video/'
t=token('https://www.googleapis.com/auth/cloud-platform');k=push.read(t,'private/vapid');o=[]
def log(*a):o.append(' '.join(map(str,a)));print(*a);push.write(t,'private/test',{'log':'\n'.join(o)})
try:
    with sync_playwright() as p:
        c=p.chromium.launch_persistent_context('/tmp/prof',channel='chrome',headless=False,viewport={'width':400,'height':800});c.grant_permissions(['notifications'],origin='https://gujaratbharatsetu-blip.github.io')
        g=c.new_page();g.on('console',lambda m:m.type=='error' and log('console',m.text[:150]));g.goto(U);g.wait_for_timeout(6000)
        log('chrome',c.browser.version if c.browser else '','permission',g.evaluate('Notification.permission'),'PON',g.evaluate('typeof PON'),'ask',g.locator('#ns').count())
        s=g.evaluate("(async()=>{const r=await navigator.serviceWorker.getRegistration();const s=r&&await r.pushManager.getSubscription();return s&&s.toJSON()})()")
        log('subscription by itself',bool(s))
        for n in range(4):
            if s:break
            r=g.evaluate("(async()=>{try{const k=(await(await fetch('push.json')).json()).k;const r=await navigator.serviceWorker.register('sw.js');await navigator.serviceWorker.ready;const a=Uint8Array.from(atob(k.replace(/-/g,'+').replace(/_/g,'/')),c=>c.charCodeAt(0));return (await r.pushManager.subscribe({userVisibleOnly:true,applicationServerKey:a})).toJSON()}catch(e){return e.name+': '+e.message}})()")
            if isinstance(r,dict):s=r
            else:log('try',n+1,r);g.wait_for_timeout(10000)
        log('subscription',bool(s))
        shown=lambda:g.evaluate("(async()=>(await (await navigator.serviceWorker.getRegistration()).getNotifications()).map(n=>n.title+' | '+n.tag+' | '+n.image))()")
        log('shown before',shown())
        for name,m in(('news',{'title':'TEST news','body':'x','url':'https://www.youtube.com/','image':'https://i.ytimg.com/vi/EPlKN3TZi6o/hqdefault.jpg','tag':'news'}),('wish',{'title':'મેરી ક્રિસમસ! 🎄','body':'x','url':'./','image':'xmas/wish-n.webp','tag':'wish2'})):
            r=webpush({'endpoint':s['endpoint'],'keys':s['keys']},json.dumps(m,ensure_ascii=False).encode(),vapid_private_key=k['priv'],vapid_claims={'sub':'https://gujaratbharatsetu-blip.github.io'},ttl=43200,headers={'Urgency':'high'},timeout=20)
            log(name,'server said',r.status_code)
            for i in range(20):
                g.wait_for_timeout(1000)
                if any(m['title'] in x for x in shown()):log(name,'arrived after',i+1,'s');break
            else:log(name,'DID NOT ARRIVE',shown())
        g.goto(U+'#test');g.wait_for_timeout(500);g.reload();g.wait_for_timeout(4000);log('check page:',g.locator('main').inner_text().replace('\n',' / '))
        c.close()
except Exception as e:log('ERROR',type(e).__name__,str(e)[:600])
log('done, phones in the list:',len(list(push.phones(t))))
# the test browser must not stay in the list (this one and any earlier one)
mine={s['endpoint'] if 's' in dir() and s else ''}
for n,d in list(push.phones(t)):
    if d['e'] in mine or '/fcm/send/doeL' in d['e']:push.call('https://firestore.googleapis.com/v1/'+n,t,'DELETE')
log('after cleaning, phones:',[(n.split('/')[-1][:6]) for n,d in push.phones(t)])
