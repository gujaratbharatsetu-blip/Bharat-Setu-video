s=open('../sanjeli_daru/k.py').read()
top=s[s.index('import sys,os,math,json'):s.index('def bgr(p')]
top=top.replace('"સંજેલી, જિ. દાહોદ"','"કુકમા, જિ. કચ્છ"').replace('AL,IN,V0,VE=9.9,4.3,10.13,128.98;B=lambda v:v-V0;END=B(VE);TOT=AL+IN+END+5.3',
'''AL,IN,V0,VE=10.1,4.3,13.42,100.0;P1,P2=62.35,62.85;BT=(42.12,53.95);BL=BT[1]-BT[0];BS_=P1-V0+.12;BE_=BS_+BL+.1
B=lambda v:v-V0 if v<62.6 else v-P2+BE_
END=B(VE);TOT=AL+IN+END+5.3''')
tail=s[s.index('def head():\n'):].replace('"સંજેલી","તા. સંજેલી, જિ. દાહોદ"','"કુકમા","તા. ભુજ, જિ. કચ્છ"').replace('Sanjeli_Daru','Kukma_Hatya')
tail=tail.replace('put(vs(0,9.8),0)','put(vs(0,10.05),0)').replace('put(vs(V0,VE),O);','put(vs(V0,P1),O);put(vs(P2,VE),O+BE_);bt=load("o.mp4",*BT,af=BITE_AF);put(fade(bt,.03,.06),O+BS_);')
tail=tail.replace(";[put(S[\"ding\"],O+B(23.2)+i*.35,.5) for i in range(7)]","").replace('if n in("t","STN","BXP")','if n=="t"')
i=tail.index('    elif n=="s":');j=tail.index('    else: q=fn[n]');tail=tail[:i]+tail[j:]
mid=open('scenes.py').read()
open('k.py','w').write('# Kukma (Bhuj, Kutch) murder case: 16:9 long video. python3 k.py [preview seconds]\n# Made by gen.py from sanjeli_daru/k.py + scenes.py. Needs voice.wav (../voice_clean.sh voice.mp3 voice.wav) and clips a,b,e,g,o.mp4 (30 fps)\n'+top+mid+'\n'+tail)
