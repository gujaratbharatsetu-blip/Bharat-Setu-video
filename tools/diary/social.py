"""The leaders' own Instagram and X accounts (diary.json, key s). Run by profile.py.
Each one was read on 27 Dec 2026: the profile's own text names the post or the seat, or Wikidata records it. Fan pages, office pages and unclear ones are left out.
id Instagram X ('-' = not found or not certain)"""
S="""m1 pmjadejaofficial -
m2 aniruddhdavebjp -
m11 jigneshmevani jigneshmevani80
m19 balwantsinh99 -
m22 rushikeshmla irushikeshpatel
m31 bhikhusinhjibjp -
m33 gajendrasinhbjp -
m35 alpeshthakor_ -
m36 iritapatel -
m38 bakajithakor_bjp -
m39 hardikpatel.official HardikPatel_
m40 mlakanupatel -
m41 bhupendrapbjp Bhupendrapbjp
m42 amitthakerbjp -
m46 - iJagdishBJP
m52 imrankhedawala.official -
m62 jagdish_makwana_bjp -
m70 ramesh.tilara -
m72 kunvarjibavalia -
m74 ijayeshradadiya1 -
m78 rivabajadeja -
m81 mulubhai_bera -
m82 pabubhavmanek -
m83 arjunmodhwadia arjunmodhwadia
m95 ikaushikvekariya ikaushikvekaria
m97 mkaswalabjp -
m105 jitu.vaghani jitu_vaghani
m110 amitchavdainc AmitChavdaINC
m135 ketaninamdarmlasavli -
m136 dharmendrasihvaghela -
m141 mlamanisha -
m144 balushuklabjp -
m149 chaitarvasava.aap Chaitar_Vasava
m155 mukeshpatelmla mukeshpatelmla
m163 sangita_patil_mla_ -
m165 iharshsanghavi sanghaviharsh
m168 mla_sandip.desai_ -
m178 mla_arvind_patel -
m179 - bharatpatelmla
l1 - VinodChavdaBJP
l2 genibenthakor_ GenibenThakor
l4 haripatelbjp -
l6 amitshahofficial AmitShah
l10 - PRupala
l11 - mansukhmandviya
l12 poonambenmaadam PoonambenMaadam
l13 - rajeshchudasma
l15 nimuben_bambhaniya Nimu_Bambhaniya
l19 jasvantsinhbhabhor -
l20 drhemangjoshimp drhemangjoshimp
l24 - imukeshdalal
l25 crpaatil CRPaatil
l26 - dhaval241086
r2 - DrSJaishankar"""
def rows(ids):
    o={}
    for l in S.split('\n'):
        i,a,x=l.split(); assert i in ids and i not in o,i; o[i]=[a.strip() if a!='-' else '',x if x!='-' else '']
    print('accounts: leaders',len(o),'Instagram',sum(bool(v[0]) for v in o.values()),'X',sum(bool(v[1]) for v in o.values())); return o
