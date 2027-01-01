import * as T from './three.module.js';import{B,INK,nid,rnd}from'./kit.js';import{ell,cap,person}from'./big.js';
export const R0=3.1,D=13,WY=-9.6;
const G=(b)=>b.mesh();
export function ground(){const b=new B(),i=nid(),W=34;const soil=['#b98a5e','#a9774f','#99694a','#8a5d45'];
 for(const s of[-1,1]){let y=0;[-.5,-3.5,-4,-5,-9].forEach((h,k)=>{const y1=y+h;b.quad([s*R0,y1,0],[s*W,y1,0],[s*W,y,0],[s*R0,y,0],k?soil[k-1]:'#7fa35a',i+k);y=y1})}
 b.quad([-R0,-22,0],[R0,-22,0],[R0,-D,0],[-R0,-D,0],'#7b5340',i+7);
 const sh=new T.Shape();sh.moveTo(-W,0);sh.lineTo(-R0,0);sh.absarc(0,0,R0,Math.PI,0,true);sh.lineTo(W,0);sh.lineTo(W,60);sh.lineTo(-W,60);sh.closePath();
 b.geo(new T.ShapeGeometry(sh,48),new T.Matrix4().makeRotationX(-Math.PI/2),'#a9b873',i+8);
 for(let k=0;k<70;k++){const s=rnd()<.5?-1:1,x=s*(R0+.6+rnd()*11),y=-.8-rnd()*15;ell(b,[x,y,0],[.12+rnd()*.3,.08+rnd()*.18,.06],'#c9a87c',nid())}
 // shaft: stone courses, back half
 const N=18,M=16;for(let j=0;j<N;j++){const y1=-j*D/N,y0=-(j+1)*D/N;for(let k=0;k<M;k++){const o=(j%2)*.5,a0=Math.PI+Math.max(0,(k-o)/M)*Math.PI,a1=Math.PI+Math.min(1,(k+1-o)/M)*Math.PI;const P=(a,y)=>[Math.cos(a)*R0,y,Math.sin(a)*R0];b.quad(P(a0,y0),P(a1,y0),P(a1,y1),P(a0,y1),['#9a8f86','#877d77','#a79b8f'][(j*7+k*3)%3],nid())}}
 b.geo(new T.CircleGeometry(R0,40,0,Math.PI),new T.Matrix4().makeRotationX(-Math.PI/2).setPosition(0,-D,0),'#55463f',nid());
 // farm
 for(let k=0;k<40;k++){const x=-22+rnd()*44,z=-6-rnd()*22;if(Math.abs(x)<5&&z>-9)continue;const q=nid();b.cyl(x,.8,z,.16,.12,1.6,'#8d6a55',q);ell(b,[x,2.1,z],[1.0+rnd()*.6,.9+rnd()*.5,1.0],['#5f9a5c','#79ad5f','#4f8a58'][k%3],nid())}
 for(let r=0;r<7;r++)for(let k=0;k<20;k++){const x=5+k*.75,z=-1.2-r*1.1;for(const s of[-1,1]){if(x<5)continue;b.geo(new T.ConeGeometry(.16,.5,6),new T.Matrix4().setPosition(s*x,.25,z),'#6f9e4c',i+9)}}
 return G(b)}
export function water(){const b=new B(),i=nid();b.geo(new T.CircleGeometry(R0-.03,40,0,Math.PI),new T.Matrix4().makeRotationX(-Math.PI/2),'#3f86a8',i);const dp=D+WY;b.quad([-R0,-dp,-.01],[R0,-dp,-.01],[R0,0,-.01],[-R0,0,-.01],'#2f6c8c',i+1);const g=new T.Group();g.add(G(b));g.position.y=WY;
 const rings=[0,1,2].map(k=>{const r=new B();r.geo(new T.TorusGeometry(1,.025,6,48),new T.Matrix4().makeRotationX(Math.PI/2),'#bfe3ee',nid());const m=r.mesh();g.add(m);m.position.set(0,.03,-1.35);return m});
 return{g,set:t=>rings.forEach((m,k)=>{const q=(t*.6+k/3)%1;m.scale.set(.5+q*1.2,1,.5+q*.8)})}}
export function parapet(){const b=new B();const N=28;for(let j=0;j<3;j++)for(let k=0;k<N;k++){const a=(k+(j%2)*.5)/N*Math.PI*2;const x=Math.cos(a)*(R0+.28),z=Math.sin(a)*(R0+.28);b.box(x,.2+j*.38,z,.7,.36,.46,['#d8cfc0','#c9bfae','#e4dccd'][(j+k)%3],nid(),0,-a+Math.PI/2)}return G(b)}
// lion facing +z
export function lion(){const g=new T.Group(),b=new B(),i=nid(),F='#d9a251',M='#7a4a2a',M2='#95602f',L='#f0d9a8';
 ell(b,[0,.95,-.35],[.52,.5,.95],F,i);ell(b,[0,1.0,.25],[.55,.58,.55],F,i);
 for(const x of[-.34,.34]){cap(b,[x,.85,.35],[x,.14,.55],.19,.13,F,i);ell(b,[x,.1,.65],[.17,.11,.22],F,i+1);cap(b,[x,.9,-.9],[x*1.1,.14,-.95],.23,.12,F,i);ell(b,[x*1.1,.1,-.84],[.16,.11,.21],F,i+1);for(let u=-1;u<2;u++)ell(b,[x+u*.08,.07,.84],[.03,.04,.04],INK,i+1)}
 cap(b,[0,1.1,-1.25],[.25,.7,-1.85],.075,.06,F,i+2);cap(b,[.25,.7,-1.85],[.5,.95,-2.15],.06,.05,F,i+2);ell(b,[.54,1.0,-2.2],[.15,.15,.18],M,i+3);
 const h=new B(),j=nid();ell(h,[0,0,-.12],[.72,.76,.46],M,j);for(let k=0;k<22;k++){const a=k/22*Math.PI*2;ell(h,[Math.cos(a)*.62,Math.sin(a)*.66,-.08],[.22,.22,.2],k%2?M:M2,j)}
 ell(h,[0,.02,.14],[.46,.47,.4],F,j+1);for(const s of[-1,1]){ell(h,[s*.36,.46,.14],[.15,.16,.09],F,j+2);ell(h,[s*.36,.46,.22],[.08,.09,.03],'#a5654a',j+3);ell(h,[s*.17,.13,.51],[.09,.07,.04],'#fff3c4',j+4);ell(h,[s*.17,.13,.548],[.04,.052,.018],INK,j+4,1);cap(h,[s*.07,.24,.52],[s*.27,.22,.48],.028,.022,M,j+5);ell(h,[s*.13,-.16,.52],[.17,.13,.13],L,j+6)
  for(let w=0;w<3;w++)cap(h,[s*.2,-.15-w*.05,.62],[s*.55,-.1-w*.1,.55],.006,.004,'#fff7e0',j+7)}
 cap(h,[0,.1,.5],[0,-.04,.6],.07,.09,F,j+1);ell(h,[0,-.04,.64],[.1,.07,.06],'#5a3528',j+8);ell(h,[0,-.3,.46],[.18,.09,.12],L,j+9);
 const mouth=new B();ell(mouth,[0,0,0],[.15,.11,.08],'#6d2622',nid());for(const s of[-1,1])mouth.geo(new T.ConeGeometry(.025,.08,8),new T.Matrix4().makeRotationX(Math.PI).setPosition(s*.08,.05,.08),'#fff',nid());
 const head=new T.Group();head.add(h.mesh());const mo=mouth.mesh();mo.position.set(0,-.25,.55);mo.scale.setScalar(.01);head.add(mo);head.position.set(0,1.55,.8);
 g.add(b.mesh(),head);return{g,head,roar:a=>{mo.scale.set(1,.1+a,1)}}}
export function cage(w=2.2,h=2.6,d=1.8){const b=new B(),i=nid(),c='#596273';b.box(0,0,0,w+.2,.14,d+.2,c,i);b.box(0,h,0,w+.2,.14,d+.2,c,nid());const q=nid();
 for(let k=0;k<=7;k++){const x=-w/2+k*w/7;for(const z of[-d/2,d/2])b.cyl(x,h/2,z,.035,.035,h,'#8a94a6',q)}for(let k=1;k<4;k++){const z=-d/2+k*d/4;for(const x of[-w/2,w/2])b.cyl(x,h/2,z,.035,.035,h,'#8a94a6',q)}
 for(const y of[h*.5])for(const z of[-d/2,d/2])b.box(0,y,z,w,.06,.06,c,q);b.geo(new T.TorusGeometry(.2,.05,8,20),new T.Matrix4().setPosition(0,h+.25,0),c,nid());return G(b)}
export function rope(th=.06,col='#e8c372'){const b=new B();b.cyl(0,.5,0,1,1,1,col,nid(),0,'y',10);const m=b.mesh();const u=new T.Vector3(0,1,0);return{m,set:(p,q)=>{const A=new T.Vector3(...p),V=new T.Vector3(...q).sub(A),l=V.length();m.visible=l>.01;m.position.copy(A);m.quaternion.setFromUnitVectors(u,V.normalize());m.scale.set(th,l,th)}}}
export function noose(){const b=new B();b.geo(new T.TorusGeometry(.66,.07,10,40),null,'#f2bf3f',nid());return G(b)}
export function syringe(){const g=new T.Group(),b=new B();b.cyl(0,0,0,.16,.16,1.0,'#eaf4f8',nid(),0,'x');b.cyl(-.15,0,0,.165,.165,.5,'#7fd0a0',nid(),0,'x');b.cyl(.72,0,0,.025,.025,.45,'#8d8799',nid(),0,'x');b.cyl(-.68,0,0,.04,.04,.4,'#596273',nid(),0,'x');b.box(-.9,0,0,.07,.4,.14,'#e2483b',nid());g.add(G(b));return g}
export{person};
