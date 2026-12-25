"""Looks at the YouTube channel every two minutes and starts the "Website" workflow as soon as a new video is out.
Run by .github/workflows/watch.yml: python watch.py LIVE_VIDEOS_JSON"""
import json,subprocess,sys,time
from datetime import datetime,timedelta,timezone
from update import api,token
MIN=50
def main():
    seen={v['id'] for v in json.load(open(sys.argv[1],encoding='utf-8'))}; tok=token(); end=time.time()+MIN*60; bad=0; n=0
    while time.time()<end:
        if not 7<=(datetime.now(timezone.utc)+timedelta(hours=5,minutes=30)).hour<23: print('night, stopping'); return
        try:
            new=[(i,t) for s in api(tok).values() for i,t,_ in s if i not in seen]; bad=0; n+=1
            if new:
                print(datetime.now(timezone.utc).strftime('%H:%MZ'),'new:',new,flush=True)
                subprocess.run(['gh','workflow','run','website.yml','--ref','main'],check=True); seen|={i for i,_ in new}
        except Exception as e:
            bad+=1; print('check failed',e,flush=True)
            if bad>4: return
        time.sleep(120)
    print('checks:',n)
if __name__=='__main__': main()
