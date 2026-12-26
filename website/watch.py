"""Looks at the YouTube channel every two minutes and starts the "Website" workflow as soon as a new video is out.
It also notes the live that is running (Firestore poll/live), day and night: the app shows it at the top.
Every half hour it fetches the market yards' prices (mandi.py, Firestore poll/mandi).
Once an hour it fetches the weather of the 34 districts (hava.py, Firestore poll/hava), and at 8 in the morning it starts the "Website" workflow for the day's first notification.
Between two looks it also asks for messages written in the admin app and sends them (push.py --messages).
Run by .github/workflows/watch.yml: python watch.py LIVE_VIDEOS_JSON"""
import json,subprocess,sys,time,urllib.error
from datetime import datetime,timedelta,timezone
import hava,mandi
from update import api,live,token
from push import DB,call,queue,ready
MIN=50
def weather(fire):
    """At most once an hour, whichever run does it."""
    try: f=call(f'{DB}/poll/hava',fire)['fields']; at=int(f['at']['integerValue']); old=json.loads(f['j']['stringValue'])
    except urllib.error.HTTPError as e:
        if e.code!=404: raise
        at,old=0,{}
    if time.time()-at<3500: return
    j=json.dumps(hava.fetch(old),ensure_ascii=False,separators=(',',':'))
    call(f'{DB}/poll/hava',fire,'PATCH',{'fields':{'at':{'integerValue':str(int(time.time()))},'j':{'stringValue':j}}}); print(ist().strftime('%H:%M'),'weather',len(j),flush=True)
def yards(fire):
    """The market yards' prices, at most every half hour. When the data cannot be read, the last prices stay, each with its own date."""
    global tried
    if time.time()-tried<600 or not __import__('os').environ.get('MANDI_KEY'): return
    try: f=call(f'{DB}/poll/mandi',fire)['fields']; at=int(f['at']['integerValue']); old=json.loads(f['j']['stringValue'])
    except urllib.error.HTTPError as e:
        if e.code!=404: raise
        at,old=0,{}
    if time.time()-at<1700: return
    tried=time.time(); new,out,un=mandi.fetch(old); j=json.dumps(new,ensure_ascii=False,separators=(',',':'))
    call(f'{DB}/poll/mandi',fire,'PATCH',{'fields':{'at':{'integerValue':str(int(time.time()))},'j':{'stringValue':j}}})
    d=[v['d'] for v in new['y'].values()]; print(ist().strftime('%H:%M'),'market yards',{k:d.count(k) for k in sorted(set(d))},'left out',len(out),'unknown',sorted(un),flush=True)
tried=0; told=set(); WISH=[m for m in json.load(open(sys.path[0]+'/notify.json',encoding='utf-8')) if m.get('from')]
def ist(): return datetime.now(timezone.utc)+timedelta(hours=5,minutes=30)
def main():
    seen={v['id'] for v in json.load(open(sys.argv[1],encoding='utf-8'))}; tok=token(); fire=token('https://www.googleapis.com/auth/cloud-platform'); on=''; was=None; end=time.time()+MIN*60; bad=0; n=0; done=set(); morning=0
    while time.time()<end:
        if ist().hour==8 and ist().minute<20 and not morning:
            try: subprocess.run(['gh','workflow','run','website.yml','--ref','main'],check=True); morning=1
            except Exception as e: print('morning',e,flush=True)
        for m in WISH: # a message of notify.json with a time of its own: push.py sends it, once
            if m['id'] not in told and 0<=(ist().replace(tzinfo=None)-datetime.strptime(m['from'],'%Y-%m-%dT%H:%M')).total_seconds()<1500:
                try: subprocess.run(['gh','workflow','run','website.yml','--ref','main'],check=True); told.add(m['id']); print('message due:',m['id'],flush=True)
                except Exception as e: print('message',e,flush=True)
        try: weather(fire)
        except Exception as e: print('weather',type(e).__name__,e,flush=True)
        try: yards(fire)
        except Exception as e: print('market yards',type(e).__name__,e,flush=True)
        if 7<=(datetime.now(timezone.utc)+timedelta(hours=5,minutes=30)).hour<23: # YouTube is not looked at during the night
            try:
                new=[(i,t) for s in api(tok).values() for i,t,_ in s if i not in seen]; bad=0; n+=1
                if new:
                    print(datetime.now(timezone.utc).strftime('%H:%MZ'),'new:',new,flush=True)
                    subprocess.run(['gh','workflow','run','website.yml','--ref','main'],check=True); seen|={i for i,_ in new}
            except Exception as e:
                bad+=1; print('check failed',e,flush=True)
                if bad>4: return
        try:
            on,t=live(tok,on); call(f'{DB}/poll/live',fire,'PATCH',{'fields':{'id':{'stringValue':on},'t':{'stringValue':t},'at':{'integerValue':str(int(time.time()))}}})
            if on!=was: print('live now:',on or 'none',t,flush=True); was=on
        except Exception as e: print('live',type(e).__name__,e,flush=True)
        for _ in range(8):
            time.sleep(15)
            try:
                w={m['id'] for m in ready(queue())}-done
                if w: subprocess.run([sys.executable,sys.path[0]+'/push.py','--messages'],check=True,timeout=300); done|=w
            except Exception as e: print('messages',e,flush=True)
    print('checks:',n)
if __name__=='__main__': main()
