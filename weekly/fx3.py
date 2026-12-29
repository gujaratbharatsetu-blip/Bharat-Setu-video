import os,sys,json
os.environ.update(SLOT_OUT='/home/claude/week/lv/',SFX='/home/claude/pub/tv/sfx.wav',PUB='/home/claude/pub',REPO='/home/claude/repo/');sys.path.insert(0,'/home/claude/pub/tv')
import auto;auto.NEW=False
auto.git('fetch','-q','origin','live-bulletin');auto.git('reset','-q','--hard','origin/live-bulletin')
v=[v for v in json.loads(auto.get(auto.RAW+'gh-pages/videos.json')) if v['id']=='JeZoyXUVRjQ'][0]
s=auto.make(v,auto.RP+'videos/2026-12-27-vankiya-reti-chori/1_YouTube_Long_Vankiya_Reti_Chori_16x9.mp4');print({k:s[k] for k in('a','b','pl','rep','ss','to','nx','pre')},flush=True)
st=sorted([s]+auto.load(),key=lambda x:x['p'],reverse=True);ks=[x['k'] for x in st];U={}
for k in [s['k'],'t_A3_hDTPgY8U']:
    i=ks.index(k);n,tk=auto.draw(st,i);U[k]=dict(nx=n,tk=tk,top=st[i]['top'],no=st[i]['no']);print(k,n,st[i]['no'],flush=True)
def ch(z):
    open(auto.PUB+'/tv/done.txt','a').write(v['id']+'\n')
    z=sorted([s]+[q for q in z if q['k']!=s['k']],key=lambda x:x['p'],reverse=True)
    for q in z:q.update(U.get(q['k'],{}))
    return z
print(auto.save(ch,s['pre']+list(U),'New story in the live: '+v['id']))
