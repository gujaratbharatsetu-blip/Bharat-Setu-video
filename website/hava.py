"""Weather for the 34 districts (at the district headquarters), from MET Norway (api.met.no, free, CC BY 4.0).
Called from watch.py once an hour; the result is one small document in Firestore (poll/hava) that the app reads."""
import json,time,urllib.request
from datetime import datetime,timedelta,timezone
P={'અમરેલી':('અમરેલી',21.60,71.22),'રાજકોટ':('રાજકોટ',22.30,70.80),'ગીર સોમનાથ':('વેરાવળ',20.91,70.36),'જૂનાગઢ':('જૂનાગઢ',21.52,70.46),'સુરત':('સુરત',21.17,72.83),'અમદાવાદ':('અમદાવાદ',23.03,72.58),'ભાવનગર':('ભાવનગર',21.76,72.15),'જામનગર':('જામનગર',22.47,70.06),'દેવભૂમિ દ્વારકા':('ખંભાળિયા',22.20,69.65),'પોરબંદર':('પોરબંદર',21.64,69.61),'મોરબી':('મોરબી',22.82,70.84),'સુરેન્દ્રનગર':('સુરેન્દ્રનગર',22.73,71.65),'બોટાદ':('બોટાદ',22.17,71.67),'કચ્છ':('ભુજ',23.24,69.67),'ગાંધીનગર':('ગાંધીનગર',23.22,72.65),'વડોદરા':('વડોદરા',22.31,73.18),'આણંદ':('આણંદ',22.56,72.95),'ખેડા':('નડિયાદ',22.69,72.86),'ભરૂચ':('ભરૂચ',21.70,72.98),'મહેસાણા':('મહેસાણા',23.59,72.37),'પાટણ':('પાટણ',23.85,72.13),'બનાસકાંઠા':('પાલનપુર',24.17,72.43),'વાવ-થરાદ':('થરાદ',24.40,71.63),'સાબરકાંઠા':('હિંમતનગર',23.60,72.97),'અરવલ્લી':('મોડાસા',23.46,73.30),'પંચમહાલ':('ગોધરા',22.78,73.61),'દાહોદ':('દાહોદ',22.83,74.26),'મહીસાગર':('લુણાવાડા',23.13,73.61),'છોટા ઉદેપુર':('છોટા ઉદેપુર',22.30,74.01),'નર્મદા':('રાજપીપળા',21.87,73.50),'તાપી':('વ્યારા',21.11,73.39),'નવસારી':('નવસારી',20.95,72.93),'વલસાડ':('વલસાડ',20.60,72.93),'ડાંગ':('આહવા',20.76,73.69)}
IST=timedelta(hours=5,minutes=30)
UA={'User-Agent':'BharatSetuNews/1.0 https://gujaratbharatsetu-blip.github.io/Bharat-Setu-video/'}
def sky(c):
    """The picture for a MET Norway symbol: s sun, p some cloud, c cloud, f fog, r rain, t thunder."""
    c=c.split('_')[0]
    return 't' if 'thunder' in c else 'r' if 'rain' in c or 'sleet' in c or 'snow' in c else 'f' if c=='fog' else 's' if c=='clearsky' else 'p' if c in('fair','partlycloudy') else 'c'
def days(series,seen,now):
    """[date, max, min, rain mm, wind km/h, sky] for today and the next three days (Indian dates), after the temperature and sky now.
    seen = [date, max, min, first hour]: what today's past hours had, because a forecast only looks ahead."""
    d={}; cur=None; sign='c'; t0=(now+IST).strftime('%Y-%m-%d')
    for e in series:
        u=datetime.strptime(e['time'],'%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=timezone.utc); i=u+IST; k=i.strftime('%Y-%m-%d'); x=e['data']; a=x['instant']['details']
        if cur is None or u<=now: 
            cur=a['air_temperature']; sign=sky(x['next_1_hours']['summary']['symbol_code']) if 'next_1_hours' in x else sign
        r=d.setdefault(k,{'t':[],'w':[],'r':0.0,'s':[],'h':[]}); n=x.get('next_1_hours') or x.get('next_6_hours')
        r['t'].append(a['air_temperature']); r['w'].append(a['wind_speed']*3.6); r['h'].append(i.hour)
        if n:
            r['r']+=n['details'].get('precipitation_amount',0); r['s'].append((abs(i.hour+(0.5 if 'next_1_hours' in x else 3)-13),sky(n['summary']['symbol_code'])))
    if not seen or seen[0]!=t0: seen=[t0,cur,cur,(now+IST).hour]
    seen=[t0,max(seen[1],cur),min(seen[2],cur),seen[3]]
    o=[]
    for k in sorted(d)[:4]:
        r=d[k]; t=r['t']+(seen[1:3] if k==t0 else [])
        if k==t0 and seen[3]>7 or k!=t0 and not(min(r['h'])<=6 and max(r['h'])>=17): o.append([k,None]); continue   # not enough hours for an honest highest and lowest
        s=min(r['s'])[1] if r['s'] else 'c'; mm=round(r['r'],1)
        if mm>=1 and s not in 'rt': s='r'
        o.append([k,round(max(t)),round(min(t)),mm,round(max(r['w'])),s])
    return round(cur),sign,o,seen
def fetch(old=None,now=None):
    now=now or datetime.now(timezone.utc); old=old or {}; o={}
    for n,(h,a,b) in P.items():
        q=urllib.request.Request(f'https://api.met.no/weatherapi/locationforecast/2.0/compact?lat={a}&lon={b}',headers=UA)
        c,k,ds,seen=days(json.loads(urllib.request.urlopen(q,timeout=25).read())['properties']['timeseries'],(old.get(n) or {}).get('p'),now)
        o[n]={'h':h,'n':c,'k':k,'d':ds,'p':seen}; time.sleep(.15)
    return o
if __name__=='__main__': print(json.dumps(fetch(),ensure_ascii=False)[:1500])
