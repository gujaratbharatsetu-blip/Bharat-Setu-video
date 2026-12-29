import sys,json,shutil,copy;sys.path.insert(0,'/tmp')
v=json.load(open('/tmp/vlive.json'))
from cd import *
def put(n):
    w=copy.deepcopy(v);k=0
    for x in w:
        x.pop('a',None)
        if n==1 and x['id']=='KUES2WOjBEY' or n>1 and k<n:x['a']=1;k+=1
    json.dump(w,open('/tmp/tb/videos.json','w'),ensure_ascii=False)
with sync_playwright() as p:
    b=p.chromium.launch()
    for n in(0,1,7):
        put(n);c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True,service_workers='block')
        def im(r):r.fulfill(path='/tmp/tb/ny_t.jpg')
        c.route('**/i.ytimg.com/**',im)
        h=c.new_page();h.on('pageerror',lambda e:print('ERR',e));h.goto(B);h.wait_for_timeout(2500);h.evaluate("document.getElementById('ns')?.remove()")
        print(n,'tab',h.locator('.tabs [data-go="3d"]').is_visible(),'home',h.locator('.d3').count(),'wide',h.evaluate('document.documentElement.scrollWidth-innerWidth'))
        if n:
            print(h.locator('.d3 a.v').first.get_attribute('href'));h.screenshot(path=f'/tmp/d{n}t.png');h.locator('.d3').scroll_into_view_if_needed();h.locator('.d3').screenshot(path=f'/tmp/d{n}h.png')
            h.click('.tabs [data-go="3d"]');h.wait_for_timeout(700);print(h.evaluate('location.hash'),h.locator('#m a.v').count(),h.locator('.tabs [aria-current]').inner_text());h.screenshot(path=f'/tmp/d{n}p.png')
