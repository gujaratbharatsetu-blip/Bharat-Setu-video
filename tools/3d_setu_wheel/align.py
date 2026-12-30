import torch,json,re,subprocess,numpy as np
from transformers import Wav2Vec2ForCTC
T="""ટ્રેનમાં સ્ટિયરિંગ જ નથી! તો હજારો ટનની ગાડીને વળાંક પર વાળે છે કોણ? ડ્રાઇવર? ના રે ના! ચાલો સમજીએ થ્રીડી એનિમેશનથી. ટ્રેનનાં બંને પૈડાં એક જ ધરી સાથે જડાયેલાં છે. એક ફરે એટલે બીજું પણ એટલું જ ફરે. હવે મુશ્કેલી જુઓ. વળાંકમાં બહારનો પાટો લાંબો, અને અંદરનો ટૂંકો. સરખા આંટા, પણ અંતર જુદું. મેળ કેમ પડે? જવાબ પૈડાના આકારમાં છે. પૈડું સીધું ગોળ નથી, થોડું ત્રાંસું છે. અંદરની બાજુ જાડું, બહારની બાજુ પાતળું. વળાંક આવતાં ગાડી સહેજ બહાર સરકે છે. બહારનું પૈડું જાડા ભાગ પર ચડે, એટલે એક આંટામાં વધુ અંતર કાપે. અંદરનું પૈડું પાતળા ભાગ પર રહે, એટલે ઓછું. બસ, ગાડી આપોઆપ વળી ગઈ! તો પૈડાંની અંદર પેલી ઊંચી કિનારી શેની? એ તો ચોકીદાર છે. ખૂબ તીખા વળાંકમાં જ પાટાને અડે છે, અને ત્યારે પેલી ચીંઈઈ સંભળાય છે. રસ્તા પર સ્ટિયરિંગ હાથમાં હોય તોય ગાડી ખાડામાં જાય, ને અહીં સ્ટિયરિંગ વગર ગાડી સીધી ચાલે! હવે સવાલ: આવી અક્કલ રસ્તા બનાવવામાં ક્યારે વપરાશે? કોમેન્ટમાં કહો.""".split()
V=json.load(open('/home/claude/al/m/vocab.json'));I={v:k for k,v in V.items()}
a=np.frombuffer(subprocess.run('ffmpeg -v error -i voice/raw.mp3 -ac 1 -ar 16000 -f f32le -'.split(),capture_output=True).stdout,'f4').copy();dur=len(a)/16000
m=Wav2Vec2ForCTC.from_pretrained('/home/claude/al/m').eval()
C=15*16000;P=2*16000;out=[]
with torch.no_grad():
    for s in range(0,len(a),C):
        l=max(0,s-P);x=a[l:min(len(a),s+C+P)];x=(x-x.mean())/(x.std()+1e-6);lg=m(torch.tensor(x)[None]).logits[0].log_softmax(-1).numpy();f=len(x)/len(lg);b=round((s-l)/f);e=b+round(min(C,len(a)-s)/f);out.append(lg[b:e])
L=np.concatenate(out);fr=dur/len(L);print(dur,L.shape,fr)
g=L.argmax(-1);s='';p=-1
for q in g:
    if q!=p and q>4:s+=I[q]
    if q==4 and p!=4:s+=' '
    p=q
print(s)
tk=[];ow=[]
for i,w in enumerate(T):
    for c in re.sub(r'[^\u0a80-\u0aff]','',w):
        if c in V:tk.append(V[c]);ow.append(i)
    tk.append(4);ow.append(-1)
bl=1 if L[:,1].mean()>L[:,0].mean() else 0;print('blank',I[bl])
S=[bl]
for t in tk:S+=[t,bl]
n,k=len(L),len(S);D=np.full((k,),-1e9);D[0]=L[0,bl];D[1]=L[0,S[1]];B=np.zeros((n,k),'i1');E=L[:,S]
for t in range(1,n):
    c0=D;c1=np.r_[-1e9,D[:-1]];c2=np.r_[-1e9,-1e9,D[:-2]];ok=np.array([i>=2 and i%2==1 and S[i]!=S[i-2] for i in range(k)]);c2=np.where(ok,c2,-1e9)
    # word separator optional
    st=np.stack([c0,c1,c2]);B[t]=st.argmax(0);D=st.max(0)+E[t]
i=k-1 if D[-1]>D[-2] else k-2;path=[]
for t in range(n-1,-1,-1):path.append(i);i-=int(B[t,i])
path=path[::-1];R={}
for t,i in enumerate(path):
    if i%2:
        w=ow[i//2]
        if w>=0:R.setdefault(w,[t,t]);R[w][1]=t
W=[dict(text=T[i],start=max(0,R[i][0]*fr-.03),end=(R[i][1]+1)*fr+.04) for i in range(len(T))]
json.dump(W,open('voice/words.json','w'),ensure_ascii=False);print(np.mean([L[t,S[i]] for t,i in enumerate(path)]))
