# ભૂત રોડ scene for 16:9 and 9:16, returns BGR. G=make(V); G.road(t,rise,spread,zoom,shake)
import re,types
def make(V):
    s=open('ghost.py').read();a=s[:s.index('# ---------- layers')].split('RED=(208')[0];b=s[s.index('# ---------- layers'):s.index('# ---------- footage')]
    a=a.replace("import sys,","import sys,")
    if not V:
        a=a.replace("W,H,F=1080,1920,30","W,H,F=1920,1080,30");b=b.replace("HX,HY=560,1090","HX,HY=960,690")
        b=b.replace("[[485,797],[610,797],[1420,H+40],[-330,H+40]]","[[895,432],[1025,432],[2150,H+60],[-230,H+60]]").replace("[797,1000,1500,1920],[.45,.95,.85,.5]","[432,600,850,1080],[.45,.95,.85,.55]")
        b=b.replace("(250,560,60,250,560,330)","(700,210,60,700,210,330)").replace("c.arc(250,560,78,0,7)","c.arc(700,210,74,0,7)").replace("((228,540,16),(275,585,11),(262,525,8))","((680,192,15),(724,234,11),(712,178,8))")
        b=b.replace("800-h","435-h").replace("745-h","385-h").replace("(140,120,1),(190,175,0),(130,110,1),(200,140,0)","(170,130,1),(210,180,0),(160,120,1),(260,150,0),(180,110,1)").replace("((170,120,0),(120,165,1),(150,105,0),(0,0,0)","((230,120,0),(150,165,1),(190,105,0),(170,140,1),(0,0,0)").replace("x=600; continue","x=1130; continue")
        b=b.replace("((60,722),(190,690),(790,680),(980,710))","((110,350),(290,320),(660,350),(1230,350),(1420,300),(1790,330))").replace("br(940,870,-math.pi/2-.08,130,30)","br(1690,520,-math.pi/2-.08,125,28)").replace("c.rectangle(0,795,W,H)","c.rectangle(0,430,W,H)")
        b=b.replace("((38,560,.34),(-60,800,.42))","((38,240,.30),(-60,430,.40))").replace("f=(FOG[:,o:o+W]*fy*k); d=fr[y0:y0+900]","d=fr[y0:y0+900]; f=(FOG[:,o:o+W]*fy*k)[:len(d)]").replace("950*(1-zoom)","560*(1-zoom)")
        b=b.replace("c.save(); c.rectangle(0,0,W,HY);","c.save(); c.translate(HX,HY);c.scale(.78,.78);c.translate(-HX,-HY); c.rectangle(-3000,-3000,9000,HY+3000);")
        b=b.replace("138*hs","112*hs").replace("46*hs","37*hs").replace("addglow(fr,a,(.35,.85,.75),70,.75)","addglow(fr,a,(.35,.85,.75),60,.7)")
    ns={'__name__':'g','sys':types.SimpleNamespace(argv=[])};exec(a+b,ns);r=ns['road'];vg=ns['VIG8'];cv2=ns['cv2']
    def road(*k): return cv2.cvtColor(cv2.multiply(r(*k),vg,scale=1/255.),cv2.COLOR_RGB2BGR)
    return types.SimpleNamespace(road=road)
