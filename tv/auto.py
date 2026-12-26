"""Puts each new long video of the YouTube channel into the running live bulletin, until stop_at.txt."""
import json,os,re,subprocess,sys,time,urllib.request
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from slot import *
from tv3 import *
RAW='https://raw.githubusercontent.com/gujaratbharatsetu-blip/Bharat-Setu-video/'
PUB=os.environ.get('PUB','.')            # checkout of live-bulletin
SINCE=max(os.environ.get('SINCE',''),time.strftime('%Y-%m-%dT%H:%M',time.gmtime(time.time()-12*3600)))
sh=lambda *a,**k:subprocess.run(a,capture_output=True,text=True,**k)
def get(u):return urllib.request.urlopen(u+f'?x={int(time.time())}',timeout=40).read().decode()
def dur(p):return float(sh('ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p).stdout or 0)
def fr(p,t=40):
    o=subprocess.run(['ffmpeg','-v','error','-t',str(t),'-i',p,'-vf','fps=10,scale=64:36','-pix_fmt','rgb24','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(o,np.uint8).reshape(-1,36,64,3).astype(np.float32)
def intro(p):
    r=fr(RP+'assets/brand/BharatSetu_RedIntro_16x9.mp4');v=fr(p);n=len(r)
    s=[np.abs(v[i:i+n]-r).mean() for i in range(max(1,len(v)-n))];i=int(np.argmin(s))
    return (i/10,i/10+n/10) if s[i]<8 else None
def find(v):
    """the video file in the repository: same length, and a word of its title in its path"""
    sh('git','-C',RP,'fetch','-q','--depth','1','origin','main')
    fs=[x for x in sh('git','-C',RP,'ls-tree','-r','--name-only','FETCH_HEAD').stdout.split('\n') if re.search(r'(16x9|long)[^/]*\.mp4$',x,re.I) and re.match(r'(videos/20\d\d-|[^/]+$)',x)]
    w={z for z in re.findall('[a-z]{4,}',v['t'].lower()) if z not in('news','viral','video','gujarat','shorts','bharat','setu')}
    days=sorted({x.split('/')[1][:10] for x in fs if x.startswith('videos/')})[-3:]
    c=[(len([z for z in w if z in x.lower()]),x) for x in fs if '/' not in x or x.split('/')[1][:10] in days]
    for n,x in sorted(c,reverse=True):
        if not n:break
        if '/' not in x and n<2:continue
        sh('git','-C',RP,'checkout','FETCH_HEAD','--',x)
        if os.path.exists(RP+x) and abs(dur(RP+x)-v['l'])<=1.6:return RP+x
def heads(v):
    g=v['t'].split('|')[0].strip();m=re.match(r'(.+?[!?])\s*(.*)',g)
    a,b=(m.group(1),m.group(2)) if m else (g,'')
    return a.strip(),(b.strip(' ,|') or ', '.join(v.get('d') or []) or 'ભારત સેતુ ન્યૂઝ')
TOWNS={'રાજકોટ':'ધોરાજી જેતપુર ઉપલેટા ગોંડલ જસદણ જામકંડોરણા લોધિકા પડધરી વીંછિયા જેતલસર વીરપુર','અમરેલી':'રાજુલા જાફરાબાદ સાવરકુંડલા ધારી બાબરા લાઠી લીલીયા બગસરા ખાંભા કુંકાવાવ શિયાળબેટ ટીંબી વીજપડી','ગીર સોમનાથ':'વેરાવળ સોમનાથ કોડીનાર ઉના તાલાલા સૂત્રાપાડા જસાધાર વેળાકોટ','જૂનાગઢ':'વિસાવદર કેશોદ માંગરોળ માણાવદર મેંદરડા ભેંસાણ વંથલી','ભાવનગર':'મહુવા પાલીતાણા તળાજા ગારિયાધાર બગદાણા','જામનગર':'ધ્રોલ જામજોધપુર','મોરબી':'વાંકાનેર ટંકારા હળવદ','સુરત':'બારડોલી ઓલપાડ કામરેજ','અમદાવાદ':'ધોળકા સાણંદ વિરમગામ'}
def place(v):
    """town named in the title (or the district), and the district"""
    d=(v.get('d') or [''])[0];g=v['t'].split('#')[0]
    for w in TOWNS.get(d,'').split():
        if w in g:return w,d
    return (d or 'ગુજરાત'),''
def make(v,p):
    k=re.sub(r'\W','_',v['id']);a,b=heads(v);D=dur(p);c=intro(p);pl,di=place(v);o=[]
    meta=json.load(open(PUB+'/tv/meta.json'));secs=json.load(open(PUB+'/tv/secs.json'))
    a=re.sub('^'+pl+r'\s*[:,]\s*','',a);b=re.sub(r'^[\s,|]*'+pl+r'[\s,|]*$','',b) or (pl+(', જિ. '+di if di else ''))
    vo=[HERE+f'voice/{x}.mp3' for x in (pl,di,'all') if x and os.path.exists(HERE+f'voice/{x}.mp3')]
    splash('b_'+k,pl,di,a,vo[0] if vo else None);o.append(f'b_{k}.ts')
    if c and 3<c[0]<14:render(f'n_{k}_h',p,0,c[0]-.05,'હમણાં જ',[(a,RED),(b,GR)],['p0.png','p1.png'],0);o.append(f'n_{k}_h.ts')
    ss=c[1] if c and c[0]>3 else 0
    l=[x[:-3] for x in open(PUB+'/list2.txt').read().split()];nx=[];g=[];t=0
    for x in l+l:
        if x in meta and len(nx)<3:nx.append(meta[x][:3]+meta[x][4:5]);g.append(t);pf=pf if len(nx)>1 else PUB+'/tv/'+meta[x][3]
        t+=secs.get(x,8)
    story('t_'+k,p,ss,D-5.35,'બ્રેકિંગ ન્યૂઝ',a,b,nx,v.get('b'),pf,0,gaps=g);o.append(f't_{k}.ts')
    pip(p,ss+3,OUT+k+'.mp4');NEWMETA['t_'+k]=[pl+(', '+di if di else ''),a,b,f'pip/{k}.mp4',v.get('b')]
    NEWSECS.update({'t_'+k:D-5.35-ss,'b_'+k:7});return o
NEWMETA={};NEWSECS={}
def git(*a):return sh('git','-C',PUB,*a)
def publish(names,vid):
    for t in range(6):
        git('fetch','-q','origin','live-bulletin');git('reset','-q','--hard','origin/live-bulletin')
        for n in names:sh('cp',S+n,PUB+'/'+n)
        for n in os.listdir(OUT):
            if n.endswith('.mp4'):sh('cp',OUT+n,PUB+'/tv/pip/'+n)
        for fn,ad in(('meta',NEWMETA),('secs',NEWSECS)):
            q=json.load(open(PUB+f'/tv/{fn}.json'));q.update(ad);json.dump(q,open(PUB+f'/tv/{fn}.json','w'),ensure_ascii=False)
        l=[x for x in open(PUB+'/list2.txt').read().split() if x not in names]
        # the splash and the short highlight come back once more later in the round
        again=[]
        for n in names[:-1]:
            m=n[:-3]+'_2.ts';sh('cp',S+n,PUB+'/'+m);again.append(m)
        while sum(x[:2]=='t_' for x in l)>34:   # keep the bulletin fresh: the oldest story leaves
            l=l[:max(i for i,x in enumerate(l) if x[:2]=='t_')]
        open(PUB+'/list2.txt','w').write('\n'.join(names+l[:14]+again+l[14:])+'\n')
        open(PUB+'/tv/done.txt','a').write(vid+'\n')
        git('add','--sparse','-A');git('commit','-qm','New story in the live: '+vid)
        if git('push','-q','origin','HEAD:live-bulletin').returncode==0:return True
        time.sleep(5)
def main():
    sh('git','-C',PUB,'pull','-q');G_=OUT+'g';os.makedirs(G_,exist_ok=True);os.makedirs(OUT+'s',exist_ok=True)
    sh('sh','-c',f'cp {PUB}/tv/g/* {G_}/')
    T_END=time.time()+5.4*3600
    while time.time()<T_END and time.time()<int(re.sub(r'\D','',get(RAW+'live-bulletin/stop_at.txt')) or 0)-240:
        try:
            done=open(PUB+'/tv/done.txt').read().split()
            for v in json.loads(get(RAW+'gh-pages/videos.json')):
                if v.get('s') or v['id'] in done or v['p']<SINCE:continue
                p=find(v);print(v['id'],v['t'],p,flush=True)
                if p and publish(make(v,p),v['id']):print('IN LIVE',flush=True)
        except Exception as e:print('again later:',repr(e)[:300],flush=True)
        time.sleep(90)
if __name__=='__main__':main()
