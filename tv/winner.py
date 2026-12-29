"""Finds who gave the first right answer in the live chat and puts the name, shown and spoken, into the answer slot of the quiz.
Runs through the whole live. Times (Indian): question at HH:10, chat read until HH:18:40, answer slot plays from HH:25."""
import json,os,re,subprocess,sys,time,urllib.parse,urllib.request
os.environ.setdefault('PUB','.');os.environ['NAMES']='1'
CH='UCQ9gFRVoJu6JfyGdiws_lug';API='https://www.googleapis.com/youtube/v3/';VOICE='lqUar8eoQmBGnHALVUBD'
DG=str.maketrans('૦૧૨૩૪૫૬૭૮૯०१२३४५६७८९','0123456789'*2)
BAD=re.compile(r'gand|gaand|chod|chut|bhosd|lund|loda|lavd|madar|behen|randi|harami|kutt|kamin|fuck|shit|bitch|sex|porn|chor\b|gando|ગાંડ|ચોદ|ચૂત|ચુત|ભોસ|લંડ|લોડ|લવડ|માદર|બેનચ|રંડ|હરામ|કુત્ત|કમીન|ચોર\b|ગાંડો|નાલાયક|સેક્સ|मादर|चोद|भोस|लंड|गांड|रंड|हराम|http|www|\.com|t\.me',re.I)
STOP=set('જવાબ જવાબનો નંબર નામ પૂરું મારું ગામનું ગામ સાચો છે નો ઓપ્શન વિકલ્પ તાલુકો તાલુકા જિલ્લો જીલ્લો તા જિ જી થી હું મારૂ મારુ પૂરુ પુરુ ans answer number no name village gam gaam full my mr is option from the javab jawab naam maru taluka taluko jillo jilla district dist ta ji rit sacho right correct and ane અને live hello hi'.split())
def ask(p,**q):
    q['key']=os.environ['YT_KEY']
    try:return json.load(urllib.request.urlopen(API+p+'?'+urllib.parse.urlencode(q),timeout=25))
    except urllib.error.HTTPError as e:raise RuntimeError(f'{p} {e.code} '+e.read().decode()[:300].replace(q['key'],'***'))
def chat_id():
    c=[]
    try:c.append(open(os.environ['PUB']+'/live_id.txt').read().strip())
    except OSError:pass
    for look in(lambda:c,lambda:[x['id']['videoId'] for x in ask('search',part='id',channelId=CH,eventType='live',type='video').get('items',[])]):
        v=[x for x in look() if x]
        if v:
            for x in ask('videos',part='liveStreamingDetails',id=','.join(v)).get('items',[]):
                i=x.get('liveStreamingDetails',{}).get('activeLiveChatId')
                if i:return i
    raise RuntimeError('no live chat')
GJ=dict(zip('કખગઘચછજઝટઠડઢણતથદધનપફબભમયરલવશષસહળ','k kh g gh ch chh j z t th d dh n t th d dh n p f b bh m y r l v sh sh s h l'.split()))
def sk(w):return re.sub(r'(.)\1+',r'\1',re.sub('h','',re.sub('[aeiou]','',w.lower().replace('w','v').replace('ph','f').replace('x','ks'))))
def gsk(w):return sk(''.join(GJ.get(c,'') for c in w))
def handle(d):
    """a person's name out of the handle YouTube shows: @HANSABENVaghasiya-n9o5p -> HANSABEN Vaghasiya"""
    d=re.sub(r'-[a-z0-9]{3,6}$','',d.strip().lstrip('@'));return re.sub(r'(?<=[a-z])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])|[_.]+',' ',d).strip()
def choice(t,o):
    """number of the option meant, or None"""
    t=t.translate(DG);n=re.findall(r'(?<![\d.])\d+(?!\d)',t)
    num=[re.match(r'\d+',x).group() if re.match(r'\d',x) else None for x in o]
    for x in n:
        if x in num:return num.index(x)
        if x in '1234' and len(x)==1:return int(x)-1
    h=[i for i,x in enumerate(o) if x in t]
    if not h:   # misspelt, or written in English letters: compared by consonants
        W={k(w) for w in re.findall(r'[A-Za-z]{4,}|[\u0A80-\u0AFF]{3,}',t) for k in((sk if w.isascii() else gsk),)}
        h=[i for i,x in enumerate(o) if len(gsk(x))>=3 and gsk(x) in W]
    return h[0] if len(h)==1 else None
def who(texts,o):
    """(name, village) as written in the messages of one person; either may be None"""
    t=' , '.join(texts).translate(DG)
    if BAD.search(t):return None
    t=re.sub(r'(?i)(ગામનું નામ|ગામ|village|gaam|gam)\s*[:\-]?\s+',' @ ',t);t=re.sub('|'.join(map(re.escape,sorted(o,key=len,reverse=True))),' ',t);t=re.sub(r'\d+',' , ',t);t=re.sub(r'[^\w\s,@.\u0A80-\u0AFF\u0900-\u097F]',' , ',t).replace('.',' ').replace('_',' ')
    def words(z):return [w for w in z.split() if w.lower() not in STOP and w!='@' and re.fullmatch(r'[A-Za-z\u0A80-\u0AFF\u0900-\u097F\u200c\u200d]+',w)]
    gam=None
    if '@' in t:
        a,b=t.split('@',1);w=words(re.split(',',b)[0] if words(re.split(',',b)[0]) else b)
        if w:gam=' '.join(w[:2]);t=a+' , '+b[b.find(w[min(1,len(w)-1)])+len(w[min(1,len(w)-1)]):]
    P=[p for p in(words(z) for z in re.split(r'[,@]',t)) if p]
    if not P:return None,gam
    if gam is None and len(P)>=2:gam=' '.join(P[-1][:2]);P=P[:-1]
    n=[w for p in P for w in p]
    if gam is None and len(n)>=3:gam=n[-1];n=n[:-1]
    return ' '.join(n[:3]),gam
nice=lambda s:' '.join(w.capitalize() if w.isascii() else w for w in s.split()) if s else s
def winner(M,o,ans,done=()):
    """M: (second, person's id, shown name, text) in order. Returns (id, name, village), or None"""
    by={}
    for t,i,d,x in sorted(M):by.setdefault(i,[]).append((t,d,x))
    first=[]
    for i,l in by.items():
        a=next(((t,choice(x,o)) for t,d,x in l if choice(x,o) is not None),None)   # the first number counts, later ones do not
        if a and a[1]==ans and i not in done:first.append((a[0],i))
    for t,i in sorted(first):
        w=who([x for _,_,x in by[i]],o)
        if w is None:continue
        n,gm=w
        if not n or len(n)<3:   # no name written: the name the person carries on YouTube, unless it is a made-up handle
            n=handle(by[i][0][1]);n=n if re.fullmatch(r'[A-Za-z\u0A80-\u0AFF\u0900-\u097F .]{3,28}',n) and not BAD.search(n) else None
        if n and len(n)<=34 and not(gm and len(gm)>24):return i,nice(n),nice(gm)
def say(text,out):
    for m in('eleven_v4','eleven_v3'):
        try:
            q=urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{VOICE}?output_format=mp3_44100_128',json.dumps(dict(text=text,model_id=m)).encode(),{'xi-api-key':os.environ['ELEVEN_KEY'],'Content-Type':'application/json'})
            d=urllib.request.urlopen(q,timeout=60).read();open(out,'wb').write(d);return len(d)>8000
        except urllib.error.HTTPError as e:print('voice',m,e.code,e.read().decode()[:200],flush=True)
    return False
def line(n,gm):return f"[excited, loud, clear pronunciation] પહેલો સાચો જવાબ આપ્યો {gm+'થી ' if gm else ''}{n}! વાહ, શું મગજ દોડે છે!"
def fixed(q,i):
    """a winner read from the chat by eye: tv/quiz/fixed.json {"2026-12-29-1":["name","village"]}"""
    try:x=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/quiz/fixed.json')).get(q['day']+'-'+str(i))
    except OSError:x=None
    return ('fixed',x[0],x[1]) if x else None
def slot(i,q,M,pick,done,speak=say,n=6):
    import googly as g
    v=dict(q['v'],f=g.Q+q['id']+'.mp3');w=fixed(q,i) or winner(M,q['o'],q['ans'],done);os.makedirs('q',exist_ok=True);f=f'q/a{i}.ts';last=i==n
    if w:
        ok=speak(line(*w[1:]),'q/name.mp3');g.answer(q['o'],q['ans'],v,pick(2),f,w[1],w[2],'q/name.mp3' if ok else None,last=last);done.add(w[0])
    elif any(choice(x[3],q['o']) is not None for x in M):g.answer(q['o'],q['ans'],v,pick(2),f,none=True,last=last)
    else:g.answer(q['o'],q['ans'],v,pick(2),f,last=last,silent=2-i%2)   # nobody wrote: two lines in turn
    return f,w
def main():
    import quizday as z
    T0=time.time();day=(int(T0)+19800)//86400*86400-19800;b=z.today()
    if len(b)<3 and not os.environ.get('CHECK'):print('no quiz today');return
    pick=z.picker(8);done=set();C=None
    if os.environ.get('CHECK'):
        print('YouTube key:',ask('channels',part='statistics',id=CH)['items'][0]['statistics'].get('subscriberCount'),'subscribers');assert say(line('Ramesh Patel','Rajula'),'t.mp3');print('voice key: works',os.path.getsize('t.mp3'))
        v=[x['id']['videoId'] for x in ask('search',part='id',eventType='live',type='video',q='aaj tak live',order='viewCount',maxResults=10)['items']]   # any public live: can its chat be read with the key?
        c=[x['liveStreamingDetails'].get('activeLiveChatId') for x in ask('videos',part='liveStreamingDetails',id=','.join(v))['items']];c=[x for x in c if x]
        for x in c[:5]:
            try:r=ask('liveChat/messages',part='snippet,authorDetails',liveChatId=x,maxResults=2000);n=len(r['items']);time.sleep(12);r=ask('liveChat/messages',part='snippet,authorDetails',liveChatId=x,pageToken=r['nextPageToken']);print('chat works:',n,'messages, then',len(r['items']),'types',{i['snippet']['type'] for i in r['items']})
            except Exception as e:print('chat error',e)
        return
    for i in range(1,len(b)+1):
        a=day+b[i-1].get('h',15+i)*3600+600;e=a+520
        if time.time()>e+1500:continue   # a late start still finds the winner; the answer can then be played again
        if a-T0>5.5*3600:return
        while time.time()<a+40:time.sleep(10)
        M={};tok=None;bad=0
        while True:
            try:
                C=C or chat_id();r=ask('liveChat/messages',part='snippet,authorDetails',liveChatId=C,maxResults=2000,**(dict(pageToken=tok) if tok else {}));tok=None;bad=0;print('fetched',len(r.get('items',[])),{x['snippet'].get('type') for x in r.get('items',[])},flush=True)
                for x in r.get('items',[]):
                    s=x['snippet'];t=time.mktime(time.strptime(s['publishedAt'][:19],'%Y-%m-%dT%H:%M:%S'))-time.timezone
                    if t>=a and s.get('type')=='textMessageEvent' and not x['authorDetails'].get('isChatOwner'):M[x['id']]=(t,x['authorDetails']['channelId'],x['authorDetails']['displayName'],s.get('displayMessage',''))
            except Exception as ex:print('chat:',repr(ex)[:300],flush=True);bad+=1;C=tok=None
            if time.time()>=e:break
            time.sleep(min(60,max(1,e-time.time())))
        print('question',i,len(M),'messages',flush=True)
        if bad:continue        # the chat could not be read: the slot without a name stays
        try:
            f,w=slot(i,b[i-1],list(M.values()),pick,done,n=len(b));print('winner' if w else 'nobody',flush=True)
            for t in range(4):
                if subprocess.run(['gh','release','upload','live',f,'--clobber']).returncode==0:break
                time.sleep(4)
        except Exception as ex:print('slot:',repr(ex)[:300],flush=True)
if __name__=='__main__':main()
