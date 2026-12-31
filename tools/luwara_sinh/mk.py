s=open('../sanjeli_board/k.py').read()
def cut(a,b): return s[s.index(a):s.index(b)]
head=cut("# Sanjeli (Dahod)","PH={k:cv2")
helpers=cut("def tag(t):","MapScene.PIN=(1262")
rest=s[s.index("def draw(fr,part,t,n):")-0:]
rep=cut("def rep():","def raw(sc,t):")
raw=cut("def raw(sc,t):","HDH=box")
tail=s[s.index("def play(S,part,sink):"):]
head=head.replace('"સંજેલી, દાહોદ"','"લુવારા, સાવરકુંડલા"').replace('NAME="Sanjeli_Board"','NAME="Luwara_Sinh"').replace("AL,IN,V0,VE=5.75,4.3,5.9,90.2","AL,IN,V0,VE=7.5,4.3,7.8,95.0").replace("# Sanjeli (Dahod) wrong signboard story","# Luwara (Savarkundla) lion family")
rep=rep.replace('t="ભારત સેતુ ન્યૂઝ ડેસ્ક"','t="પત્રકાર રસીદ સુમરા, જાફરાબાદ"').replace("RT=B(87.0)","RT=B(91.0)")
body=open('sc.py').read()
tail=tail.replace("for v in(12.7,14.0,16.0,17.7,29.0,31.4,34.1,37.3,41.0,44.6,47.9,54.0,58.3,61.0,63.1,66.6,70.0,78.6,79.8,81.9,82.6,84.0,87.0,87.6)","for v in SFX_T")
open('k.py','w').write(head+helpers+body+rep+raw+open('end.py').read()+tail)
