import asyncio,re,json,time
src=open('/home/claude/snap2.py').read()
from playwright.async_api import async_playwright
exec(src[src.index("T='"):src.index("miss=set()")])
V="ahmedabad 25 13 s"
rows={'અમદાવાદ':(25,13,'s'),'અમરેલી':(24,12,'s'),'અરવલ્લી':(25,12,'s'),'આણંદ':(24,12,'s'),'કચ્છ':(22,10,'s'),'ખેડા':(25,12,'s'),'રાજકોટ':(23,13,'s'),'સુરત':(26,16,'p')}
MAPN=[x for x in re.findall(r'"([^"]+)",\s*[\d.]+,\s*[\d.]+,\s*"M',open('/home/claude/pages/map.js').read())]
for k in MAPN: rows.setdefault(k,(25,13,'s'))
print(len(rows))
D={k:{'h':k,'n':18,'k':'s','d':[['2026-12-26',None],['2026-12-27',a,b,0,12,s],['2026-12-28',25,12,0,13,'s'],['2026-12-29',25,14,0,15,'p']],'p':[]} for k,(a,b,s) in rows.items()}
hv=json.dumps({'fields':{'at':{'integerValue':str(int(time.time()))},'j':{'stringValue':json.dumps(D,ensure_ascii=False)}}})
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    c=await b.new_context(viewport={'width':400,'height':840},device_scale_factor=2.5,is_mobile=True,has_touch=True,service_workers='block',locale='gu-IN',timezone_id='Asia/Kolkata',user_agent='Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Mobile Safari/537.36')
    pg=await c.new_page()
    ERR=[]; pg.on('pageerror',lambda e:ERR.append(str(e)[:200])); pg.on('requestfailed',lambda r:ERR.append(r.url[-60:]))
    async def rt(r):
      m=re.search(r'/vi(?:_webp)?/([^/]+)/',r.request.url); i=m and m[1]
      await r.fulfill(path=T+M.get(i,'jafrabad_lokdayro')+'_thumbnail_16x9.jpg')
    await pg.route('**/*ytimg.com/**',rt)
    await pg.route(re.compile('poll/hava'),lambda r:r.fulfill(body=hv,content_type='application/json',headers={'access-control-allow-origin':'*'}))
    U='http://127.0.0.1:8123/Bharat-Setu-video/'
    await pg.goto(U,wait_until='domcontentloaded'); await pg.wait_for_timeout(1500)
    await pg.get_by_text('પછી, સમાચાર જુઓ').click()
    async def s(n,w=1500): await pg.wait_for_timeout(w); await pg.screenshot(path=f's/{n}.jpg',type='jpeg',quality=92)
    await s('home'); await pg.click('#pb'); await s('map1')
    await pg.locator('button:visible',has_text='અમરેલી').last.click(); await s('map2'); await pg.click('#ok'); await s('am0',2500)
    for i in range(1,61):
      e=i/60; e=e*e*(3-2*e); await pg.evaluate(f'scrollTo(0,{round(190*e*2.5)/2.5})'); await pg.wait_for_timeout(30); await pg.screenshot(path=f's/am{i}.jpg',type='jpeg',quality=90)
    await pg.evaluate("location.hash='#seva'"); await s('seva')
    await pg.evaluate("location.hash='#hava'"); await pg.wait_for_timeout(1500); await pg.locator('main select').select_option('અમદાવાદ'); await s('hava',800)
    await pg.evaluate("location.hash='#diary'"); await s('diary',2000)
    await pg.evaluate("location.hash='#send'"); await s('send',2000)
    for t in ['અત્યારે લૉગિન વગર ફોર્મ ભરો']:
      l=pg.get_by_text(t)
      if await l.count() and await l.first.is_visible(): await l.first.click(); await s('send2')
    print(ERR); await b.close()
asyncio.run(main())
