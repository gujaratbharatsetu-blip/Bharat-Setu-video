s=open('../3d_setu_train/pub/main.js').read()
head="""import * as T from './three.module.js';import{U,B,INK,nid,rnd,tex,wr}from'./kit.js';import{person,cap,ell}from'./big.js';import{bus}from'./veh.js';import{end}from'./text.js';
"""
a=s[s.index('const W=+new URLSearchParams'):s.index('const ST=brd')]
a=a.replace(",guj=await im('guj.png')","").replace("const{brd}=world(S);","")
b=s[s.index('// targets + ink pass'):s.index('const cl=(x,')]
open('pub/main.js','w').write(head+a+b+open('helpers.js').read()+open('scene.js').read())
