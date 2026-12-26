import urllib.request,urllib.parse,http.cookiejar,re,html
U='https://apmcgondal.scmsolution.in/'
op=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar())); op.addheaders=[('User-Agent','BharatSetuNews/1.0 (https://gujaratbharatsetu-blip.github.io/Bharat-Setu-video/)')]
def get(p,d=None):
    try: r=op.open(U+p,data=d,timeout=40); return r.status,r.read().decode('utf-8','replace')
    except Exception as e: return type(e).__name__+str(getattr(e,'code','')),''
s,b=get('robots.txt'); print('robots',s,b[:300].replace('\n',' / '))
s,b=get('Daily_Rate.aspx'); print('page',s,len(b))
F=dict((m[0],html.unescape(m[1])) for m in re.findall(r'<input type="hidden" name="([^"]+)"[^>]*value="([^"]*)"',b)); print('hidden',list(F))
for m in re.findall(r'<(?:input|select|button)[^>]*>',b): 
    if 'hidden' not in m: print(m[:220])
dn=re.search(r'<input[^>]*type="date"[^>]*>',b); bt=[x for x in re.findall(r'<input[^>]*type="submit"[^>]*>',b)]
n=lambda t:re.search(r'name="([^"]+)"',t).group(1); v=lambda t:html.unescape((re.search(r'value="([^"]*)"',t) or [0,''])[1])
if dn and bt:
    for day in('2026-12-26','2026-12-25','2026-12-27'):
        d=dict(F); d[n(dn.group())]=day; d[n(bt[0])]=v(bt[0]); s,c=get('Daily_Rate.aspx',urllib.parse.urlencode(d).encode())
        rows=[[html.unescape(re.sub('<[^>]+>','',x)).strip() for x in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>',r,re.S)] for r in re.findall(r'<tr[^>]*>(.*?)</tr>',c,re.S)]
        print('POST',day,s,len(c),len(rows)); 
        for r in rows[:60]: print('  ','|'.join(r))
        print('dates',set(re.findall(r'\d{1,2}[/-]\d{1,2}[/-]\d{4}|\d{4}-\d\d-\d\d',c)))
