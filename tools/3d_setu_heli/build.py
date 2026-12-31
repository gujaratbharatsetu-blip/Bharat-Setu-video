s=open('../3d_setu_train/pub/main.js').read()
head="""import * as T from './three.module.js';import{U,B,INK,nid,rnd,tex,wr}from'./kit.js';import{person}from'./big.js';import{heli,foil,gearbox,bicycle,windmill,office,cockpit}from'./heli.js';import{village}from'./sets.js';import{end}from'./text.js';
"""
a=s[s.index('const W=+new URLSearchParams'):s.index('const ST=brd')]
a=a.replace(",guj=await im('guj.png')","").replace("U.gap.value=9999;const{brd}=world(S);","U.gap.value=9999;")
assert 'world(S)' not in a
b=s[s.index('// targets + ink pass'):s.index('const gmap=')]
b=b[:b.index('const tint=')] if 'const tint=' in b else b
open('pub/main.js','w').write(head+a+b+open('scene.js').read())
