"""Makes the day's quiz slots (six questions, their answers, four short talks) over fresh pictures of the day's stories and puts them in the release 'live'."""
import re,sys,os,time,json,subprocess
os.environ.setdefault('PUB','.');import auto,googly as g
DAY0=(1798396200+19800)//86400   # 28 Dec 2026
SAD=re.compile('akasmat|accident|mot[-_]|maut|death|hatya|murder|aapghat|suicide|dushkarm|rape|sushasan|shraddhanjali|અકસ્માત|મોત|મૃત|હત્યા|આપઘાત|દુષ્કર્મ|ખૂન|શ્રદ્ધાંજલિ|નિધન|ઢળી|ભોગ',re.I)
def today():
    B=json.load(open(g.Q+'bank.json'));d=max(0,(int(time.time())+19800)//86400-DAY0);return [B[(d*6+i)%len(B)] for i in range(6)]
def picker(most=12):
    """gives (file, second) pairs from the newest stories, a different one each time"""
    st=sorted(auto.load(),key=lambda s:s['p'],reverse=True);cl=[]
    for s in st:
        if len(cl)>=most:break
        if SAD.search(s['src']+' '+s['a']+' '+s['b']):continue   # no picture of a death, a crash or a crime against a person under a game
        p=auto.take(s['src'])
        if os.path.exists(p) and s['to']-s['ss']>30:cl.append((p,s['ss'],s['to']))
    print(len(cl),'stories',flush=True);c=[0]
    def pick(k):
        o=[]
        for _ in range(k):p,a,z=cl[c[0]%len(cl)];o.append((p,a+(z-a)*(.2+.17*(c[0]//len(cl)%4))));c[0]+=1
        return o
    return pick
def main():
    b=today();n=6;pick=picker()
    os.makedirs('q',exist_ok=True);F=[]
    def done(f):
        x=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout);assert x>4;F.append(f);print(f,round(x,1),flush=True)
    for k in g.P:g.talk(k,pick(3),f'q/{k}.ts');done(f'q/{k}.ts')
    for i,q in enumerate(b,1):
        v=dict(q['v'],f=g.Q+q['id']+'.mp3');g.question(q['q'],q['o'],v,pick(5),f'q/q{i}.ts');done(f'q/q{i}.ts');g.answer(q['o'],q['ans'],v,pick(2),f'q/a{i}.ts',last=i==n);done(f'q/a{i}.ts')
    if os.environ.get('GH_TOKEN'):
        for t in range(4):
            if subprocess.run(['gh','release','upload','live',*F,'--clobber']).returncode==0:break
            time.sleep(10)
        else:raise SystemExit('upload')
if __name__=='__main__':main()
