import mandi,json
j,out,un=mandi.fetch({}); g=j['y'].get('ગોંડલ'); print('yards',len(j['y']),'out',len(out)); print(json.dumps(g,ensure_ascii=False)); print('again',mandi.gondal(j,mandi.ist().strftime('%Y-%m-%d')).get('ગોંડલ',{}).get('d'))
