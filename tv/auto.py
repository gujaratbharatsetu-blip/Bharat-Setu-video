"""Puts each new long video of the YouTube channel into the running live bulletin, until stop_at.txt."""
import calendar,json,os,re,subprocess,sys,time,urllib.request
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from slot import *
from tv3 import *
from brk import splash
import tv4
NEW=time.time()>1798388400      # from 28 Dec 2026: four looks a day, and the slots lie in the release 'live' instead of the branch
RAW='https://raw.githubusercontent.com/gujaratbharatsetu-blip/Bharat-Setu-video/'
PUB=os.environ.get('PUB','.')            # checkout of live-bulletin
SINCE=max(os.environ.get('SINCE',''),time.strftime('%Y-%m-%dT%H:%M',time.gmtime(time.time()-12*3600)))
sh=lambda *a,**k:subprocess.run(a,capture_output=True,text=True,**k)
def get(u):
    for t in range(8):   # GitHub sometimes answers 503 for a moment
        try:return urllib.request.urlopen(u+f'?x={int(time.time())}',timeout=40).read().decode()
        except Exception:
            if t==7:raise
            time.sleep(5+5*t)
def dur(p):return float(sh('ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p).stdout or 0)
def fr(p,t=40):
    o=subprocess.run(['ffmpeg','-v','error','-t',str(t),'-i',p,'-vf','fps=10,scale=64:36','-pix_fmt','rgb24','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(o,np.uint8).reshape(-1,36,64,3).astype(np.float32)
def intro(p):
    r=fr(RP+'assets/brand/BharatSetu_RedIntro_16x9.mp4');v=fr(p);n=len(r)
    s=[np.abs(v[i:i+n]-r).mean() for i in range(max(1,len(v)-n))];i=int(np.argmin(s))
    return (i/10,i/10+n/10) if s[i]<8 else None
GJ=dict(zip('કખગઘચછજઝટઠડઢણતથદધનપફબભમયરલવશષસહળ','k kh g gh ch chh j z t th d dh n t th d dh n p f b bh m y r l v sh sh s h l'.split()))
def sk(w):return re.sub(r'(.)\1+',r'\1',re.sub('h','',re.sub('[aeiou]','',w.lower().replace('w','v').replace('ph','f').replace('x','ks'))))
def gsk(w):return sk(''.join(GJ.get(c,'') for c in w))
def take(x):
    """the file itself, also when it lies outside the sparse checkout"""
    if not os.path.exists(RP+x) or os.path.getsize(RP+x)<1000:
        os.makedirs(os.path.dirname(RP+x) or '.',exist_ok=True)
        for ref in('FETCH_HEAD','HEAD'):
            with open(RP+x+'.part','wb') as o:r=subprocess.run(['git','-C',RP,'cat-file','blob',ref+':'+x],stdout=o)
            if r.returncode==0:os.replace(RP+x+'.part',RP+x);break
    return RP+x
def find(v):
    """the video file in the repository: same length, and a word of its title in its path"""
    sh('git','-C',RP,'fetch','-q','--depth','1','origin','main')
    fs=[x for x in sh('git','-C',RP,'ls-tree','-r','--name-only','FETCH_HEAD').stdout.split('\n') if re.search(r'(16x9|long)[^/]*\.mp4$',x,re.I) and re.match(r'(videos/20\d\d-|[^/]+$)',x)]
    w={z for z in re.findall('[a-z]{4,}',v['t'].lower()) if z not in('news','viral','video','gujarat','shorts','bharat','setu')}
    ws=re.findall('[\u0A80-\u0AFF]+',v['t']);ws+=[re.sub('(માં|ના|ની|નો|ને|નું|થી)$','',z) for z in ws]   # also without its case ending
    gw={z for z in map(gsk,ws) if len(z)>=3}
    score=lambda x:len([z for z in w if z in x.lower()])+2*len(gw&{sk(q) for q in re.findall('[a-z]{4,}',x.lower())})
    days=sorted({x.split('/')[1][:10] for x in fs if x.startswith('videos/')})[-3:]
    used={z['src'] for z in load()}   # a file that already runs as another story is never this one
    c=[(score(x),x) for x in fs if x not in used and ('/' not in x or x.split('/')[1][:10] in days)]
    for n,x in sorted(c,reverse=True):
        if not n:break
        if '/' not in x and n<2:continue
        take(x)
        if os.path.exists(RP+x) and abs(dur(RP+x)-v['l'])<=1.6:return RP+x
    m=[]   # no word in common: the only unused file of the last two days with this very length
    for x in [x for n,x in c if '/' in x and x.split('/')[1][:10] in days[-2:]]:
        take(x)
        if os.path.exists(RP+x) and -.3<=v['l']-dur(RP+x)<=1.05:m.append(x)   # YouTube rounds the length up
    if len(m)==1:return RP+m[0]
def heads(v):
    g=v['t'].split('|')[0].strip();m=re.match(r'(.+?[!?])\s*(.*)',g)
    a,b=(m.group(1),m.group(2)) if m else (g,'')
    return a.strip(),(b.strip(' ,|') or ', '.join(v.get('d') or []) or 'ભારત સેતુ ન્યૂઝ')
TOWNS={'રાજકોટ':'ધોરાજી જેતપુર ઉપલેટા ગોંડલ જસદણ જામકંડોરણા લોધિકા પડધરી વીંછિયા જેતલસર વીરપુર','અમરેલી':'રાજુલા જાફરાબાદ સાવરકુંડલા ધારી બાબરા લાઠી લીલીયા બગસરા ખાંભા કુંકાવાવ શિયાળબેટ ટીંબી વીજપડી','ગીર સોમનાથ':'વેરાવળ સોમનાથ કોડીનાર ઉના તાલાલા સૂત્રાપાડા જસાધાર વેળાકોટ','જૂનાગઢ':'વિસાવદર કેશોદ માંગરોળ માણાવદર મેંદરડા ભેંસાણ વંથલી','ભાવનગર':'મહુવા પાલીતાણા તળાજા ગારિયાધાર બગદાણા','જામનગર':'ધ્રોલ જામજોધપુર','મોરબી':'વાંકાનેર ટંકારા હળવદ','સુરત':'બારડોલી ઓલપાડ કામરેજ','અમદાવાદ':'ધોળકા સાણંદ વિરમગામ'}
EN=dict(Dhoraji='ધોરાજી',Jetpur='જેતપુર',Upleta='ઉપલેટા',Gondal='ગોંડલ',Jasdan='જસદણ',Rajula='રાજુલા',Jafrabad='જાફરાબાદ',Savarkundla='સાવરકુંડલા',Dhari='ધારી',Babra='બાબરા',Lathi='લાઠી',Liliya='લીલીયા',Bagasara='બગસરા',Khambha='ખાંભા',Veraval='વેરાવળ',Kodinar='કોડીનાર',Una='ઉના',Talala='તાલાલા',Mahuva='મહુવા',Palitana='પાલીતાણા',Talaja='તળાજા',Gariadhar='ગારિયાધાર',Keshod='કેશોદ',Mangrol='માંગરોળ')
def place(v):
    """town named in the title (or the district), and the district"""
    d=(v.get('d') or [''])[0];g=v['t'].split('#')[0]
    for w in TOWNS.get(d,'').split():
        if w in g:return w,d
    for e,w in EN.items():
        if re.search(r'\b'+e+r'\b',g):return w,d
    return (d or 'ગુજરાત'),''
def cut_ok():
    """today and the two days before it, by the Indian calendar"""
    m=(int(time.time())+19800)//86400*86400-19800-2*86400;return time.strftime('%Y-%m-%dT%H:%M',time.gmtime(m))
def load():return json.load(open(PUB+'/tv/stories.json'))
YES,BEF=6,3      # stories of yesterday and of the day before after each round of today's
def groups(st):
    """today's stories, newest first; then yesterday's and the day before's in blocks"""
    day=lambda n:time.strftime('%Y-%m-%dT%H:%M',time.gmtime((int(time.time())+19800)//86400*86400-19800-n*86400));q=sorted(st,key=lambda s:s['p'],reverse=True)
    a=[s for s in q if s['p']>=day(0)];a=a if len(a)>=6 else q[:8];ka={s['k'] for s in a};b=[s for s in st if s['k'] not in ka]
    cut=lambda l,n:[l[i:i+n] for i in range(0,len(l),n)]
    return a,cut([s for s in b if s['p']>=day(1)],YES),cut([s for s in b if s['p']<day(1)],BEF)
def round_(st):
    """what plays in the present round"""
    a,y,d=groups(st);i=rot()['i'];return a+(y[i%len(y)] if y else [])+(d[i%len(d)] if d else [])
def rot():
    try:return json.load(open(PUB+'/tv/rot.json'))
    except Exception:return dict(i=0,t=time.time())
def slots(st):return [x for s in round_(st) if not NEW or s.get('look') for x in s['pre']+[s['k']]]
def length(st):return sum(s['to']-s['ss']+8.6*len(s['pre']) for s in round_(st))
def turn():
    """once per round the next block of older stories takes its place after today's"""
    r=rot();st=load()
    if time.time()-r['t']<length(st):return
    def ch(z):
        json.dump(dict(i=r['i']+1,t=time.time()),open(PUB+'/tv/rot.json','w'));return z
    save(ch,[],'Next older stories')
def src(p):
    return take(p)
def want(st,i):
    """the three stories that follow for certain, or None at the end of a block"""
    a,y,d=groups(st)
    for g in [a]+y+d:
        k=[s['k'] for s in g]
        if st[i]['k'] in k:
            n=k[k.index(st[i]['k'])+1:][:3];return n if len(n)==3 else None
def others(st,i):return [s['k'] for s in groups(st)[0] if s['k']!=st[i]['k']][:3]
MON='જાન્યુઆરી ફેબ્રુઆરી માર્ચ એપ્રિલ મે જૂન જુલાઈ ઓગસ્ટ સપ્ટેમ્બર ઓક્ટોબર નવેમ્બર ડિસેમ્બર'.split()
def ist(p):return time.gmtime(calendar.timegm(time.strptime(p,'%Y-%m-%dT%H:%M'))+19800)
def number(st,s):
    """place of a story among those of its own day, the first of the day being 1; only for today's"""
    d=ist(s['p'])[:3]
    return sum(1 for x in st if ist(x['p'])[:3]==d and x['p']<=s['p']) if d==time.gmtime(time.time()+19800)[:3] else None
def draw(st,i):
    """renders story i with the right coming stories"""
    s=st[i];n=want(st,i);by={x['k']:x for x in st};g=[];t=0
    for k in n or []:t+=8.6*len(by[k]['pre']);g.append(t);t+=by[k]['to']-by[k]['ss']
    s['top']=not n;n=n or others(st,i)
    tk=[(x['pl'],x['a'],x['b']) for x in sorted(st,key=lambda x:x['p'],reverse=True)[:20]];nx=[(by[k]['pl'],by[k]['a'],by[k]['b'],by[k]['rep']) for k in n];pi=PUB+'/tv/'+by[n[0]]['pip'];day=f"{ist(s['p'])[2]} {MON[ist(s['p'])[1]-1]}"
    if NEW:
        k=tv4.look();tv4.ticker4(tk,k);tv4.story(s['k'],src(s['src']),s['ss'],s['to'],s['lab'],s['a'],s['b'],nx[:2],s['rep'],pi,0,gaps=g[:2] or None,no=number(st,s),day=day,pl=s['pl'],k=k);s['look']=k+10*tv4.REV
    else:
        ticker(tk);story(s['k'],src(s['src']),s['ss'],s['to'],s['lab'],s['a'],s['b'],nx,s['rep'],pi,0,gaps=g or None,no=number(st,s),day=day)
    s['no']=number(st,s)
    return n,[x['k'] for x in st]
def make(v,p):
    k=re.sub(r'\W','_',v['id']);a,b=heads(v);D=dur(p);c=intro(p);pl,di=place(v)
    a=re.sub('^'+pl+r'\s*[:,]\s*','',a);b=re.sub(r'^[\s,|]*'+pl+r'[\s,|]*$','',b) or (pl+(', જિ. '+di if di else ''))
    vo=[HERE+f'voice/{x}.mp3' for x in (di,pl,'all') if x and os.path.exists(HERE+f'voice/{x}.mp3')]
    ss=round(c[1],2) if c and c[0]>3 else 0
    splash('b_'+k,pl,di,a,vo[0])   # no pictures of the story here: viewers took them for a Short
    pip(p,ss+3,OUT+k+'.mp4');sh('cp',OUT+k+'.mp4',PUB+f'/tv/pip/{k}.mp4')
    s=dict(k='t_'+k,pre=['b_'+k],src=p.replace(RP,''),h=0,ss=ss,to=round(D-5.35,2),a=a,b=b,pl=pl+(', '+di if di else ''),rep=v.get('b'),p=v['p'],pip=f'pip/{k}.mp4',lab='બ્રેકિંગ ન્યૂઝ')
    st=[s]+load();s['nx'],s['tk']=draw(st,0);return s
def save(change,files,msg):
    """applies change(stories) to the newest state and pushes it with the files"""
    for n in files if NEW else []:
        for t in range(4):
            q=sh('gh','release','upload','live',S+n+'.ts','--clobber')
            if q.returncode==0:break
            sh('gh','release','create','live','--notes','Slots of the live bulletin','--latest=false');time.sleep(4)
        else:raise RuntimeError('upload '+n+' '+q.stderr[-200:])
        os.remove(S+n+'.ts')
    keep={f:open(PUB+'/tv/pip/'+f,'rb').read() for f in os.listdir(PUB+'/tv/pip')}
    for t in range(6):
        git('fetch','-q','origin','live-bulletin');git('reset','-q','--hard','origin/live-bulletin')
        for f,d in keep.items():
            if not os.path.exists(PUB+'/tv/pip/'+f):open(PUB+'/tv/pip/'+f,'wb').write(d)
        for n in files if not NEW else []:sh('cp',S+n+'.ts',PUB+'/'+n+'.ts')
        st=change(load());json.dump(st,open(PUB+'/tv/stories.json','w'),ensure_ascii=False,indent=0)
        open(PUB+'/list2.txt','w').write('\n'.join(x+'.ts' for x in slots(st))+'\n')
        git('add','--sparse','-A');git('commit','-qm',msg)
        if git('push','-q','origin','HEAD:live-bulletin').returncode==0:return True
        time.sleep(5)
def tidy(st):
    c=cut_ok();h=time.strftime('%Y-%m-%dT%H:%M',time.gmtime(time.time()-2*3600));o=[dict(s) for s in st if s['p']>=c]
    if len(o)<8:o=[dict(s) for s in sorted(st,key=lambda s:s['p'],reverse=True)[:8]]   # never an empty bulletin
    for s in o:
        if s['p']<h:s['pre']=[]          # the full-screen splash is only for fresh news
    return o
def refresh():
    """one story whose side panel, label or ticker is out of date is drawn again"""
    st=load();ks={s['k'] for s in st};h=time.strftime('%Y-%m-%dT%H:%M',time.gmtime(time.time()-24*3600))
    od=[x['k'] for x in round_(st)+st]
    for i,s in sorted(enumerate(st),key=lambda z:od.index(z[1]['k'])):   # what plays next is put right first
        lab='બ્રેકિંગ ન્યૂઝ' if s['p']>=h and (s['pre'] or (s['lab'][0]=='બ' and not NEW)) else 'મોટા સમાચાર'
        w=want(st,i);bad=(s.get('top') or s['nx']!=w) if w else (not s.get('top') or not set(s['nx'])<=ks)
        no=number(st,s);bad=bad or (no is not None and s.get('no')!=no)
        if (NEW and s.get('look')!=tv4.look()+10*tv4.REV) or bad or s['lab']!=lab or len(set(s['tk'])-ks)>12:
            s['lab']=lab;n,tk=draw(st,i)
            def ch(z):
                for q in z:
                    if q['k']==s['k']:q.update(nx=n,lab=lab,tk=tk,top=s['top'],no=s['no'],look=s.get('look'))
                return z
            save(ch,[s['k']],'Redrawn '+s['k']);print('redrawn',s['k'],flush=True);return True
def git(*a):return sh('git','-C',PUB,*a)
def main():
    sh('git','-C',PUB,'pull','-q');sh('git','-C',RP,'fetch','-q','--depth','1','origin','main');G_=OUT+'g';os.makedirs(G_,exist_ok=True);os.makedirs(OUT+'s',exist_ok=True)
    sh('sh','-c',f'cp {PUB}/tv/g/* {G_}/')
    T_END=time.time()+5.4*3600
    while time.time()<T_END and time.time()<int(re.sub(r'\D','',get(RAW+'live-bulletin/stop_at.txt')) or 0)-240:
        try:
            git('pull','-q')
            if [s['k'] for s in tidy(load())]!=[s['k'] for s in load()] or slots(tidy(load()))!=slots(load()):save(tidy,[],'Old stories leave the live')
            done=open(PUB+'/tv/done.txt').read().split();new=[v for v in json.loads(get(RAW+'gh-pages/videos.json')) if not v.get('s') and v['id'] not in done and v['p']>=SINCE]
            for v in sorted(new,key=lambda v:v['p']):
                p=find(v);print(v['id'],v['t'],p,flush=True)
                if not p:continue
                s=make(v,p)
                def add(z):
                    open(PUB+'/tv/done.txt','a').write(v['id']+'\n');return [s]+[q for q in z if q['k']!=s['k']]
                if save(add,s['pre']+[s['k']],'New story in the live: '+v['id']):print('IN LIVE',flush=True)
            turn()
            if refresh():continue
        except Exception as e:print('again later:',repr(e)[:300],flush=True)
        time.sleep(60)
if __name__=='__main__':main()
