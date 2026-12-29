import sys,os,json,threading,queue,shutil
sys.path.insert(0,'/home/claude/pub/tv');sys.path.insert(0,'/home/claude/live')
from tv3 import *
import run2
from run2 import X,i0i1,GROUPS,dur
base()
P='/home/claude/pub/'
REP=dict(kachro='nayan',atul='chirag',putlu='indrajit',settlement='nayan',bagdana='abbas',battery='rasid',velakot='rajak',bhayavadar='nayan',dipdo='indrajit',navagam='indrajit',choki='nayan',patang='chirag',ladi='chirag',jafpani='rasid',manthan='indrajit',hadka='indrajit',khada='indrajit',panchvati='nayan',vyo='nayan')
X['vyo']=('vyo',RP+'Rajkot_VYO_Katha_16x9.mp4',26,'રાજકોટ','ખુરશી વિશે હર્ષ સંઘવીએ શું કહ્યું?','રાજકોટ VYO કથા',0);i0i1['vyo']=(12.3,16.6)
G2=[['vyo']]+GROUPS;order=[k for g in G2 for k in g]
os.makedirs(P+'tv/pip',exist_ok=True)
L=[]   # (final name, fallback)
for g in G2:
    if g==['vyo']:L+=[('b_vyo',None),('n_d2CmIiXNZ3M_h',None),('t_vyo','n_d2CmIiXNZ3M_s')];continue
    if g[0]=='kachro':L.append(('b_kachro',None))
    L+=[('h_'+k,None) for k in g if k not in('jafpani','manthan','bhayavadar')]+[('t_'+k,'s_'+k) for k in g]
def git(*a):return subprocess.run(['git','-C',P]+list(a),capture_output=True,text=True)
def lst():
    o=[]
    for a,b in L:
        if os.path.exists(P+a+'.ts'):o.append(a)
        elif b and os.path.exists(P+b+'.ts'):o.append(b)
    return '\n'.join(x+'.ts' for x in o)+'\n'
q=queue.Queue()
def pusher():
    while True:
        n=q.get()
        if n is None:return
        shutil.copy(S+n+'.ts',P);git('add',n+'.ts');git('commit','-qm','slot '+n)
        for i in range(4):
            r=git('push','-q','origin','live-bulletin')
            if r.returncode==0:break
            time.sleep(4)
        open(P+'list2.txt','w').write(lst());git('add','list2.txt');git('commit','-qm','list2');r=git('push','-q','origin','live-bulletin')
        print(time.strftime('%T'),'pushed',n,r.returncode,flush=True)
import time
th=threading.Thread(target=pusher);th.start()
meta={}
for k in order:
    x=X[k];pf=P+f'tv/pip/{k}.mp4';meta['t_'+k]=[x[3],x[4],x[5],f'pip/{k}.mp4']
    if not os.path.exists(pf):pip(x[1],i0i1[k][1]+3,pf)
for k in order:meta['t_'+k]+=[REP.get(k)]
json.dump(meta,open(P+'tv/meta.json','w'),ensure_ascii=False)
if 0:splash('b_vyo','રાજકોટ','','ખુરશી વિશે હર્ષ સંઘવીએ શું કહ્યું?');q.put('b_vyo')
if 0:splash('b_kachro','ધોરાજી','રાજકોટ','કચરાના નામે ₹32 લાખ?');q.put('b_kachro')
run2.setup.__globals__['order'][:]=order;ticker([(X[k][3],X[k][4],X[k][5]) for k in order])
T0=0;j=0
SL=[]   # (slot, seconds, story or None)
for a,b in L:
    if a[:2]=='b_':SL.append((a,7,None))
    elif a[:2]in('h_','n_'):SL.append((a,i0i1['vyo' if a[0]=='n' else a[2:]][0],None))
    else:SL.append((a,dur(X[a[2:]][1])-5.35-i0i1[a[2:]][1],a[2:]))
def coming(k):
    i=[z[2] for z in SL].index(k);t=0;o=[]
    while len(o)<3:
        i=(i+1)%len(SL)
        if SL[i][2]:o.append((t,SL[i][2]))
        t+=SL[i][1]
    return o
json.dump({a:t for a,t,_ in SL},open(P+'tv/secs.json','w'))
for z in list(os.listdir(S)):
    if z.startswith('t_'):os.remove(S+z)
for i,k in enumerate(order):
    x=X[k];y=X[order[(i+1)%len(order)]];h='h_'+k
    if any(a==h for a,_ in L) and not os.path.exists(S+h+'.ts'):
        render(h,x[1],0,i0i1[k][0]-.05,'હેડલાઇન્સ',[(x[4],RED),(x[5],GR)],[f'p{j%7}.png',f'p{(j+1)%7}.png'],T0);q.put(h);j+=1
    e=dur(x[1])-5.35
    if not os.path.exists(S+'t_'+k+'.ts'):story('t_'+k,x[1],i0i1[k][1],e,'બ્રેકિંગ ન્યૂઝ' if x[2]==26 else 'મોટા સમાચાર',x[4],x[5],[(X[c][3],X[c][4],X[c][5],REP.get(c)) for _,c in coming(k)],REP.get(k),P+f'tv/pip/{y[0]}.mp4',T0,gaps=[t for t,_ in coming(k)])
    q.put('t_'+k);T0+=e-i0i1[k][1]
q.put(None);th.join();print('ALLDONE',flush=True)
