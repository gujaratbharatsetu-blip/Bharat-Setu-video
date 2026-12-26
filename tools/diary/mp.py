"""Assets and cases of the MPs (diary.json, key b). Run by profile.py.
Lok Sabha: ADR's two 2024 reports (winning candidates; Gujarat candidates). Rajya Sabha: ADR, November 2026. All from the MPs' own affidavits."""
from profile_words import E
# Lok Sabha, seat order: age|assets (affidavit of 2024)
LS="""45|70980147
48|8533965
69|68430049
62|39863356
50|31828842
59|656712498
63|86470298
54|141769586
61|5808789
69|174316673
51|79504705
49|1477002341
42|33452812
54|8378748
57|26115193
59|110448824
59|34976572
43|22046500
57|48404861
33|10388939
54|16589045
66|25499808
54|47003506
62|178013262
69|394930044
37|67850853"""
# Rajya Sabha: age|assets|debts|education|year of the affidavit
RS="""63|93603781|0|G+|2024
68|200928804|||2023
40|315434094|9668161|12|2023
65|3475980096|302255135|10|2023
76|2790019250|126052695|5|2024
52|114540837|5205918|12|2024
48|149812833|20641144|PG|2024
62|924804723|||2026
40|3808854|||2026
45|51942583|16913449|G+|2026
39|38912987|0|G|2026"""
C={'l2':(1,['આપઘાતની દુષ્પ્રેરણા અને ધમકી (306, 506). ભાભર, FIR 67/2016. હાઈકોર્ટમાં અરજી થયેલી છે. ચાલુ.']),
'l6':(3,['કલમો 500, 503, 504, 506, 427, 436, 153A. કેસ 34/2019, પશ્ચિમ બંગાળ. કલકત્તા હાઈકોર્ટનો મનાઈહુકમ છે.','બદનક્ષી (499, 500). 2018નો કેસ, કોલકાતા. ચાલુ.','કલમ 188 અને ચૂંટણી કાયદો. કેસ 6547/2015, બેગુસરાય, બિહાર. ચાલુ.']),
'l10':(3,['બદનક્ષી (499, 500). કેસ 12/2024 અને 04/2024. ચાલુ.','ખાનગી ફરિયાદ, કેસ 84/2024. ચાલુ.']),
'l13':(1,['આપઘાતની દુષ્પ્રેરણા અને ધમકી (306, 506). 2023નો કેસ, વેરાવળની કોર્ટ. ચાલુ.']),
'l21':(1,['ધમકી અને અશ્લીલ ભાષા (507, 294). અમદાવાદની કોર્ટ. ચાલુ.']),
'r4':(1,['મારામારી અને ધમકી (323, 325, 504, 506). કેસ 1909/2001, અમદાવાદ. ચાલુ.'])}
def rows():
    o={}; l=[x.split('|') for x in LS.split('\n')]; r=[x.split('|') for x in RS.split('\n')]; assert len(l)==26 and len(r)==11
    for k,(g,a) in enumerate(l,1): o[f'l{k}']={'g':int(g),'a':int(a),'w':2024,'k':0,'s':'ADR, 2024'}
    for k,(g,a,d,e,w) in enumerate(r,1): o[f'r{k}']={'g':int(g),'a':int(a),'w':int(w),'k':0,'s':'ADR, નવેમ્બર 2026',**({'d':int(d)} if d else {}),**({'e':E[e]} if e else {})}
    # the totals ADR gives: 23 of the 26 above one crore, 5 with cases; the 11 together Rs 8,15,97,88,842, 1 with a case
    for i,(n,c) in C.items(): o[i].update(k=n,c=c)
    assert sum(x['a']>=1e7 for i,x in o.items() if i[0]=='l')==23 and sum(x['k']>0 for i,x in o.items() if i[0]=='l')==5
    assert sum(x['a'] for i,x in o.items() if i[0]=='r')==8159788842,sum(x['a'] for i,x in o.items() if i[0]=='r')
    print('MPs: totals agree with ADR'); return o
