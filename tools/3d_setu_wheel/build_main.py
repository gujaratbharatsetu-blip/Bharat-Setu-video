s=open('../3d_setu_train/pub/main.js').read()
head="""import * as T from './three.module.js';import{U,B,INK,nid,rnd,tex,wr}from'./kit.js';import{person}from'./big.js';import{coach,loco,world}from'./rail.js';import{car}from'./veh.js';import{end}from'./text.js';
"""
a=s[s.index('const W=+new URLSearchParams'):s.index('const ST=brd')]
a=a.replace("const guj=await im('guj.png');","").replace(",guj=await im('guj.png')","")
a=a.replace("const{brd}=world(S);","world(S);")
b=s[s.index('// targets + ink pass'):s.index('const cl=(x,')]
open('pub/main.js','w').write(head+a+b+open('scene.js').read())
