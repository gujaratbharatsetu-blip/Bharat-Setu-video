import sys,json,os;sys.path.insert(0,'.')
from slot import *;from items import NEW,OLD
X={x[0]:x for x in NEW+OLD}
X['kachro']=('kachro',RP+'videos/2026-12-26-dhoraji-kachro/dhoraji_kachro_bhag2_16x9.mp4',26,'ધોરાજી, રાજકોટ','કચરાના નામે ₹32 લાખ?','AAP નેતાનો આક્ષેપ',0)
C={}
i0i1={'atul':(8.3,12.6),'putlu':(10.9,15.2),'settlement':(7.9,12.2),'jaliya':(8.6,12.9),'bagdana':(9.9,14.2),'battery':(9.1,13.4),'velakot':(8.1,12.4),'bhayavadar':(6.7,11),'dipdo':(8.9,13.2),'navagam':(8.7,13),'choki':(9.2,13.5),'akhilesh':(7.7,12),'patang':(10.6,14.9),'ladi':(9.7,14),'babra':(8.9,13.2),'jafpani':(26.9,31.3),'ig':(9,13.3),'manthan':(19.3,23.6),'hadka':(8.7,13),'khada':(8.4,12.7),'netra':(6.6,10.9),'dungar':(10.5,14.8),'shiyalbet':(9.7,14),'panchvati':(7,11.3),'ajidem':(9.2,13.5),'kachro':(10.9,15.2)}
import subprocess
dur=lambda p:float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]))
GROUPS=[['kachro','ig','dipdo'],['velakot','shiyalbet','settlement'],['dungar','patang','ladi'],['battery','putlu','hadka'],['akhilesh','navagam','jaliya'],['bagdana','ajidem','khada'],['atul','panchvati','netra'],['manthan','choki','babra'],['jafpani','bhayavadar']]
order=[k for g in GROUPS for k in g]
CTA=('તમારા ગામનું નામ ચેટમાં લખો',NAVY)
def setup():
    bg();tk_label();ticker([(X[k][3],X[k][4],X[k][5]) for k in order])
    pl=[(X[k][3],X[k][4]+(' '+X[k][5] if X[k][4].endswith(',') else '')) for k in order]
    for n in range(0,len(pl),4): panel((pl+pl)[n:n+4],f'p{n//4}.png')
NP=(len(order)+3)//4
if __name__=='__main__':
    setup();t=int(sys.argv[1]) if len(sys.argv)>1 else None;T0=0;j=0;lst=[]
    only=sys.argv[2].split(',') if len(sys.argv)>2 else None
    for gi,g in enumerate(GROUPS):
        hooks=[k for k in g if k not in('jafpani','manthan','bhayavadar')]
        for hi,k in enumerate(hooks):
            x=X[k];nm=f'h_{k}';lst.append(nm)
            if (not only or nm in only) and not os.path.exists(S+nm+'.ts'): render(nm,x[1],0,i0i1[k][0]-0.05,'હેડલાઇન્સ',[(x[4],RED),(x[5],GR)],[f'p{j%NP}.png',f'p{(j+1)%NP}.png'],T0,t)
            T0+=i0i1[k][0];j+=1
        for k in g:
            x=X[k];nm=f's_{k}';lst.append(nm);e=dur(x[1])-5.35
            if (not only or nm in only) and not os.path.exists(S+nm+'.ts'): render(nm,x[1],i0i1[k][1],e,'બ્રેકિંગ ન્યૂઝ' if x[2]==26 else 'મોટા સમાચાર',[(x[4],RED),(x[5],GR),CTA],[f'p{j%NP}.png',f'p{(j+1)%NP}.png'],T0,t)
            T0+=e-i0i1[k][1];j+=1
            print(nm,flush=True)
    open('v2/order.txt','w').write('\n'.join(n+'.ts' for n in lst)+'\n');print('ALLDONE',round(T0/60,1),flush=True)
