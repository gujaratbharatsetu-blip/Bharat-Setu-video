"""Phone notifications for the website/app. Runs in the Website workflow after every check for new videos.
Who gets them: phones whose owner pressed "Allow" (collection "push" in the project's Firestore: only the browser's own delivery address, no name or number).
What is sent: at 8 in the morning the five biggest stories of the last day, to everybody; after that one notification for new long videos since the last one (Shorts are left out), and a phone whose owner chose districts gets only those districts' news and news of no single district; any message in notify.json, once each, and the messages the owner writes in the admin app.
Quiet from 22:00 to 07:00 Indian time: news of the night goes out in the morning as one notification. Only a message the owner marked "now" goes out at night.
The signing key is made on the first run and stays in Firestore (private/vapid); nobody else can read it."""
import json,os,re,sys,hashlib,urllib.request,urllib.error
from datetime import datetime,timedelta,timezone
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from update import token,post,head,url
HERE=os.path.dirname(os.path.abspath(__file__))
DIST=re.findall(r"^\[\"([^\"]+)\"",open(HERE+"/map.js",encoding="utf-8").read(),re.M)
P='projects/bharat-setu-website'; DB=f'https://firestore.googleapis.com/v1/{P}/databases/(default)/documents'
RULES='''rules_version = '2';
service cloud.firestore {
  match /databases/{db}/documents {
    // A phone may add or remove only its own delivery address. Nobody can read or list them from outside.
    match /push/{id} {
      allow create: if id.matches('^[0-9a-f]{64}$')
        && request.resource.data.keys().hasOnly(['e','p','a']) && request.resource.data.keys().hasAll(['e','p','a'])
        && request.resource.data.e is string && request.resource.data.e.size() < 700
        && request.resource.data.e.matches('^https://(fcm[.]googleapis[.]com|[a-z0-9.-]+[.]push[.]services[.]mozilla[.]com|[a-z0-9.-]+[.]notify[.]windows[.]com|web[.]push[.]apple[.]com)/.+$')
        && request.resource.data.p is string && request.resource.data.p.size() < 120
        && request.resource.data.a is string && request.resource.data.a.size() < 60;
      allow delete: if id.matches('^[0-9a-f]{64}$');
    }
    // The vote on the home page: anybody may read the counts, and add exactly one vote to one choice while it is open.
    match /poll/{id} {
      allow get: if true;
      allow update: if resource.data.open == true
        && request.resource.data.diff(resource.data).affectedKeys().hasOnly(['a','b','c','d'])
        && request.resource.data.diff(resource.data).affectedKeys().size() == 1
        && request.resource.data.a + request.resource.data.b + request.resource.data.c + request.resource.data.d
           == resource.data.a + resource.data.b + resource.data.c + resource.data.d + 1;
    }
  }
}
'''
def call(u,t,method='GET',d=None):
    r=urllib.request.Request(u,None if d is None else json.dumps(d).encode(),{'Authorization':'Bearer '+t,'Content-Type':'application/json'},method=method)
    b=urllib.request.urlopen(r,timeout=30).read(); return json.loads(b) if b else {}
def read(t,p):
    try: return {k:v.get('stringValue','') for k,v in call(f'{DB}/{p}',t).get('fields',{}).items()}
    except urllib.error.HTTPError as e:
        if e.code==404: return None
        raise
def write(t,p,o): call(f'{DB}/{p}',t,'PATCH',{'fields':{k:{'stringValue':v} for k,v in o.items()}})
def rules(t):
    n=call(f'https://firebaserules.googleapis.com/v1/{P}/rulesets',t,'POST',{'source':{'files':[{'name':'firestore.rules','content':RULES}]}})['name']
    rel={'name':f'{P}/releases/cloud.firestore','rulesetName':n}
    try: call(f'https://firebaserules.googleapis.com/v1/{P}/releases/cloud.firestore',t,'PATCH',{'release':rel})
    except urllib.error.HTTPError as e:
        if e.code!=404: raise
        call(f'https://firebaserules.googleapis.com/v1/{P}/releases',t,'POST',rel)
def key(t):
    """The signing key pair (public part goes to the site, private part stays in Firestore)."""
    k=read(t,'private/vapid')
    if not k:
        import base64
        from cryptography.hazmat.primitives.asymmetric import ec
        from cryptography.hazmat.primitives import serialization as s
        q=ec.generate_private_key(ec.SECP256R1()); b=lambda x:base64.urlsafe_b64encode(x).rstrip(b'=').decode()
        k={'pub':b(q.public_key().public_bytes(s.Encoding.X962,s.PublicFormat.UncompressedPoint)),'priv':b(q.private_numbers().private_value.to_bytes(32,'big'))}
        write(t,'private/vapid',k)
    return k
def phones(t):
    n=''
    while 1:
        r=call(f'{DB}/push?pageSize=300'+(f'&pageToken={n}' if n else ''),t)
        for d in r.get('documents',[]): yield d['name'],{k:v.get('stringValue','') for k,v in d['fields'].items()}
        n=r.get('nextPageToken')
        if not n: return
def send(t,k,m):
    """m is the message, or a function that gives the message for a phone's districts (None: nothing for this phone). Returns the phones (document ids) that took it."""
    from pywebpush import webpush,WebPushException
    from concurrent.futures import ThreadPoolExecutor
    import requests
    # connections are kept open and 32 phones are served at a time, so that thousands take a minute or less
    ses=requests.Session(); ses.mount('https://',requests.adapters.HTTPAdapter(pool_connections=8,pool_maxsize=32))
    ok=[]
    def one(x):
        name,s=x; o=m(places(s['p'])) if callable(m) else m
        if not o: return 'other district'
        try:
            webpush({'endpoint':s['e'],'keys':{'p256dh':s['p'].partition('.')[0],'auth':s['a']}},json.dumps(o,ensure_ascii=False).encode(),vapid_private_key=k['priv'],vapid_claims={'sub':'https://gujaratbharatsetu-blip.github.io'},ttl=43200,headers={'Urgency':'high'},timeout=20,requests_session=ses); ok.append(name.split('/')[-1]); return 'sent'
        except WebPushException as e:
            c=getattr(e.response,'status_code',0)
            if c in(404,410): call('https://firestore.googleapis.com/v1/'+name,t,'DELETE'); return 'gone'
            return f'failed {c}'
        except Exception as e: return 'failed '+type(e).__name__
    with ThreadPoolExecutor(32) as p: r=list(p.map(one,phones(t)))
    c={x:r.count(x) for x in sorted(set(r))} or 'no phones yet'; h=(m(None) if callable(m) else m)['title']; print('notification:',h[:50],c)
    # the last 20 results can be read in Firestore: private/log
    old=(read(t,'private/log') or {}).get('log',''); write(t,'private/log',{'log':'\n'.join(([datetime.now(timezone.utc).strftime('%m-%dT%H:%MZ ')+h[:40]+' '+str(c)]+old.split('\n'))[:20])})
    return ok
def places(p):
    """The chosen districts of a phone: letters after a dot behind its key (index.html, pcode). None = all of Gujarat."""
    c=p.partition('.')[2]; return {DIST[(ord(x)-97) if x.islower() else ord(x)-39] for x in c if x.isalpha()} or None
def mine(vs,g): return [v for v in vs if not g or not v['d'] or g&set(v['d'])]
def digest(vs,now):
    """The five biggest long videos of the last 24 hours: the most watched of the week first, then the newest."""
    since=(now-timedelta(hours=24)).strftime('%Y-%m-%dT%H:%M'); n=[v for v in vs if not v['s'] and v['p']>since]
    if len(n)<3: return None
    n.sort(key=lambda v:v['p'],reverse=True); n.sort(key=lambda v:v.get('r') or 99); n=n[:5]
    short=lambda t:t if len(t)<=62 else t[:62].rsplit(' ',1)[0]+'...'
    return {'title':f'સુપ્રભાત! આજના {len(n)} મોટા સમાચાર','body':'\n'.join(f'{i}. {short(head(v["t"]))}' for i,v in enumerate(n,1)),'url':'./','tag':'news'}
def news(vs,last,now):
    """One message for the long videos published after "last" (never older than a day)."""
    since=max(last,(now-timedelta(hours=24)).strftime('%Y-%m-%dT%H:%M'))
    n=sorted((v for v in vs if not v['s'] and v['p']>since),key=lambda v:v['p'],reverse=True)
    if not n: return None,last
    v=n[0]; more=f' સાથે બીજા {len(n)-1} નવા સમાચાર.' if len(n)>1 else ''
    return {'title':head(v['t'])[:110],'body':((v.get('x') or 'પૂરો અહેવાલ જુઓ.')+more)[:180],'url':url(v) if len(n)==1 else './','image':f"https://i.ytimg.com/vi/{v['id']}/hqdefault.jpg",'tag':'news'},v['p']
def poll(t,today):
    """Makes the counter for the vote in poll.json, and closes it after its last day."""
    try: p=json.load(open(HERE+'/poll.json',encoding='utf-8'))
    except FileNotFoundError: return
    if not p.get('o'): return
    u=f"{DB}/poll/{p['id']}"; op=today[:10]<=p['until'] if len(p['until'])==10 else today<p['until']
    try: f=call(u,t)['fields']
    except urllib.error.HTTPError as e:
        if e.code!=404: raise
        call(u,t,'PATCH',{'fields':{**{k:{'integerValue':'0'} for k in 'abcd'},'open':{'booleanValue':op}}}); print('vote opened:',p['id']); return
    print('votes:',{k:int(f[k]['integerValue']) for k in 'abcd'})
    if f['open']['booleanValue']!=op: call(u+'?updateMask.fieldPaths=open',t,'PATCH',{'fields':{'open':{'booleanValue':op}}})
QUEUE='https://script.google.com/macros/s/AKfycbwc8KAAGCgcuYmaj3u0Ai0xvsLG1Z3s7RX9_EZUrMTby3VognkKV_6GKRuveEALPJ_gYg/exec?q=msgs'
def queue():
    q=json.loads(urllib.request.urlopen(QUEUE,timeout=40).read()); return q if isinstance(q,list) else []
def mark(t,i,o,new=0): call(f"{DB}/poll/"+(f'm-{i}' if i else 'bhav')+('?currentDocument.exists=false' if new else ''),t,'PATCH',{'fields':{k:{'stringValue':v} if isinstance(v,str) else {'integerValue':str(v)} for k,v in o.items()}})
def awake(): return 7<=(datetime.now(timezone.utc)+timedelta(hours=5,minutes=30)).hour<22
def ready(q): return [m for m in q if m.get('now') or awake()]
def messages(t,k,q=None):
    """The owner's messages from the admin app (tools/login/Code.gs keeps them). poll/m-ID is made first and only one job can make it, so nothing goes out twice; the admin app reads the result there."""
    for m in sorted(ready(queue() if q is None else q),key=lambda m:m['s']):
        try: mark(t,m['id'],{'n':-1},1)
        except urllib.error.HTTPError as e:
            if e.code in(400,409,412): continue
            raise
        ok=send(t,k,{'title':m['h'],'body':m['b'],'url':m['l'],'tag':'m-'+m['id']}); mark(t,m['id'],{'n':len(ok),'g':' '.join(hashlib.sha256((p+m['id']).encode()).hexdigest()[:12] for p in ok[:20000])})
def bhav(t,day):
    """Keeps yesterday's last gold and silver price (rupees per gram x 10000, without duty) for the arrows in the app: poll/bhav."""
    r=urllib.request.Request('https://xaus.com/api/v1/spot?currency=INR&compact=1',headers={'User-Agent':'BharatSetuNews/1.0 (+https://gujaratbharatsetu-blip.github.io/Bharat-Setu-video/)'})
    j=json.loads(urllib.request.urlopen(r,timeout=20).read()); c=[round(j[x]*j['fx_rate']/31.1034768*1e4) for x in('spot_usd_oz','silver_usd_oz')]
    if not(1e6<c[0]*1.0<1e9 and 1e5<c[1]<5e7): raise ValueError(c)
    try: f={k:int(v['integerValue']) for k,v in call(f'{DB}/poll/bhav',t)['fields'].items()}
    except urllib.error.HTTPError as e:
        if e.code!=404: raise
        f={'d':0,'pd':0,'pg':0,'ps':0,'cg':0,'cs':0}
    if f['d'] and f['d']!=day: f.update(pd=f['d'],pg=f['cg'],ps=f['cs'])
    f.update(d=day,cg=c[0],cs=c[1]); mark(t,None,f)
def main(vids):
    t=token('https://www.googleapis.com/auth/cloud-platform'); now=datetime.now(timezone.utc); ist=now+timedelta(hours=5,minutes=30)
    st=read(t,'private/state') or {'last':now.strftime('%Y-%m-%dT%H:%M'),'sent':'','rules':''}
    h=hashlib.sha1(RULES.encode()).hexdigest()
    if st.get('rules')!=h:
        # needs the "Firebase Rules Admin" role, which is given only while the rules change; until then the old rules stay
        try: rules(t); st['rules']=h; write(t,'private/state',st); print('access rules updated')
        except Exception as e: print('access rules not updated yet:',e)
    try: poll(t,ist.strftime('%Y-%m-%dT%H:%M'))
    except Exception as e: print('vote:',type(e).__name__,e)
    try: bhav(t,int(ist.strftime('%Y%m%d')))
    except Exception as e: print('gold price:',type(e).__name__,e)
    k=key(t)
    if '--key' in sys.argv: json.dump({'k':k['pub']},open(sys.argv[-1],'w')); return
    q=[]
    try: q=queue(); mark(t,'check',{'n':len(q),'at':int(now.timestamp())})
    except Exception as e: print('messages:',type(e).__name__,e)
    messages(t,k,q)
    if vids=='--messages': return
    if not awake(): print('quiet hours'); return
    sent=st['sent'].split()
    for m in json.load(open(HERE+'/notify.json',encoding='utf-8')):
        # marked as sent only once a phone has received it
        if m['id'] not in sent and m.get('from','')<=ist.strftime('%Y-%m-%dT%H:%M') and ist.strftime('%Y-%m-%d')<=m['until']:
            if send(t,k,{x:m[x] for x in('title','body','url','image','tag') if m.get(x)}): sent.append(m['id']); st['sent']=' '.join(sent[-40:]); write(t,'private/state',st)
    vs=json.load(open(vids,encoding='utf-8')); day=ist.strftime('%Y-%m-%d')
    if st.get('dg')!=day:
        if ist.hour<8: print('news waits for the 8 o\'clock message'); return
        st['dg']=day; m=digest(vs,now) if ist.hour<10 else None
        if m: st['last']=max([st['last']]+[v['p'] for v in vs if not v['s']]); write(t,'private/state',st); send(t,k,m); return
        write(t,'private/state',st)
    m,last=news(vs,st['last'],now)
    if m:
        old=st['last']; st['last']=last; write(t,'private/state',st); memo={}
        def one(g):
            q=frozenset(g or ())
            if q not in memo: memo[q]=news(mine(vs,g),old,now)[0]
            return memo[q]
        send(t,k,one)
    else: print('no new long video to announce')
if __name__=='__main__': main(sys.argv[1])
