import * as T from './three.module.js';import{B,tex,wr,INK,nid,rnd}from'./kit.js';import{person,cap,ell}from'./big.js';
const G=(...m)=>{const g=new T.Group();g.add(...m);return g};
export function cabin(){const g=new T.Group(),b=new B(),i=nid();b.box(0,-.1,0,9,.2,6,'#6d667c',i);b.box(0,2.5,-1.55,9,5,.2,'#e9e4da',nid());b.box(0,4.35,-1.1,9,.75,.9,'#cfd4de',nid());
 for(const x of[-2.9,-.97,.97,2.9]){const k=nid();ell(b,[x,2.55,-1.44],[.52,.72,.06],'#b9b3c2',k);ell(b,[x,2.55,-1.39],[.4,.6,.05],'#34466e',k,1)}
 for(const x of[-1.5,0,1.5]){const k=nid();b.box(x,1.15,-.42,1.15,2.1,.24,'#3f78b8',k);b.box(x,2.34,-.4,.85,.4,.28,'#e2483b',k,1);b.box(x,.42,.34,1.2,.84,.5,'#345f96',k,2);for(const s of[-.66,.66])b.box(x+s,.92,.15,.14,.14,.9,'#8d8799',nid())}
 g.add(b.mesh());
 const mk=(o,x)=>{const p=person(o);p.position.set(x,-.1,-.05);g.add(p);return p};
 const uncle=mk({shirt:'#e9dcc0',pant:'#e9dcc0',pose:'stand',skin:'#b97a54'},0),scared=mk({shirt:'#5b9bd0',pose:'think',scarf:'#f0694c'},-1.5),lady=mk({lady:1,shirt:'#d86f8d',pant:'#d86f8d',pose:'stand',skin:'#d9a27c'},1.5);
 const s=new B(),j=nid();s.cyl(0,0,0,.34,.3,.06,'#f4f2ee',j);for(let k=0;k<14;k++)ell(s,[(rnd()-.5)*.44,.07+rnd()*.06,(rnd()-.5)*.3],[.09,.05,.07],['#f2bf3f','#e8a15f'][k%2],j,1);const plate=s.mesh();plate.position.set(0,.98,.66);g.add(plate);
 return{g,uncle,scared,lady,plate}}
export function cage(){const g=new T.Group(),b=new B(),i=nid();b.cyl(0,-.12,0,2.4,2.4,.24,'#6d667c',i,0,'y',40);
 const ring=(y,r)=>b.geo(new T.TorusGeometry(r,.055,10,56),new T.Matrix4().makeRotationX(Math.PI/2).setPosition(0,y,0),'#8d8799',i,1);ring(.08,1.5);ring(1.25,1.5);ring(2.45,1.5);ring(3.15,1.05);
 for(let k=0;k<16;k++){const a=k*Math.PI/8,p=[[1.5,0],[1.5,2.45],[1.05,3.15],[.02,3.5]];for(let q=0;q<3;q++)cap(b,[Math.cos(a)*p[q][0],p[q][1],Math.sin(a)*p[q][0]],[Math.cos(a)*p[q+1][0],p[q+1][1],Math.sin(a)*p[q+1][0]],.04,.04,'#aaa4b6',i)}
 g.add(b.mesh());const man=person({shirt:'#f2bf3f',pose:'wave'});g.add(man);return{g,man}}
export function panel(){const g=new T.Group(),b=new B(),i=nid();b.box(0,0,0,4.6,6,.3,'#47424f',i);for(let k=0;k<22;k++)b.box(-2.2+k*.21,0,.16,.07,6,.01,'#55505f',i,1);g.add(b.mesh());
 const m=new B(),j=nid();for(let x=-2.1;x<=2.11;x+=.42)m.box(x,0,.22,.05,5.9,.05,'#ffcf33',j);for(let y=-2.8;y<=2.81;y+=.42)m.box(0,y,.23,4.5,.05,.05,'#ffcf33',j);const mesh=m.mesh();g.add(mesh);return{g,mesh}}
export function village(){const g=new T.Group(),b=new B(),i=nid();b.box(0,-.25,-6,60,.5,50,'#8a7d6e',i);b.box(0,.01,2.5,60,.03,4,'#6d6670',i,1);
 const on=new B(),off=new B(),oi=nid(),fi=nid();
 [[-6.2,-4,'#e9c98f'],[-1.4,-6,'#8fb8a8'],[3.6,-4.5,'#d9a27c'],[8.6,-7,'#e9dcc0'],[-10,-9,'#c9b0c0'],[1.5,-13,'#e9c98f'],[-5,-14,'#8fb8a8'],[7,-15,'#d9a27c']].forEach(([x,z,c],k)=>{const h=nid();b.box(x,1.4,z,3.6,2.8,3,c,h);b.prismX([[z-1.8,2.8],[z,4.1],[z+1.8,2.8]],x-2,x+2,'#b9604a',nid());b.box(x-.6,.95,z+1.52,.8,1.9,.06,'#7a4a3c',h,1);
  on.box(x+.9,1.6,z+1.54,.9,.9,.05,'#ffe58a',oi,50);off.box(x+.9,1.6,z+1.54,.9,.9,.05,'#2b2b44',fi,0)});
 for(const x of[-8.4,6.2]){const p=nid();b.cyl(x,3,-.4,.16,.12,6,'#8d8799',p);b.box(x,5.7,-.4,1.6,.12,.14,'#6d667c',p,1)}
 for(const dx of[-.7,.7])for(let k=0;k<14;k++){const a=-15+k*2;cap(b,[a,5.75-.4*Math.abs(Math.sin((a+8.4)*Math.PI/14.6)),-.4+dx*.2],[a+2,5.75-.4*Math.abs(Math.sin((a+10.4)*Math.PI/14.6)),-.4+dx*.2],.02,.02,INK,1999)}
 const lit=on.mesh(),dark=off.mesh();g.add(b.mesh(),lit,dark);return{g,lit,dark}}
export function ground(){const b=new B(),i=nid();b.box(0,-.25,0,120,.5,120,'#8d8a94',i);for(let z=-30;z<30;z+=5)b.box(-6,.01,z,.3,.02,2.4,'#ffd84f',i,1);b.box(-22,4,-28,18,8,8,'#c9d2e0',nid());b.box(22,3,-30,14,6,8,'#e9c98f',nid());return b.mesh()}
export function gear(){const b=new B(),i=nid();const w=(x,z)=>{cap(b,[x,-.9,z],[x,-2.3,z],.11,.11,'#8d8799',i);for(const s of[-.24,.24]){b.cyl(x+s,-2.35,z,.45,.45,.24,'#2e2a36',nid(),0,'x',26);b.cyl(x+s*1.55,-2.35,z,.18,.18,.05,'#cfcbd6',nid(),0,'x',18)}};w(-1.8,-.6);w(1.8,-.6);w(0,7);return b.mesh()}
