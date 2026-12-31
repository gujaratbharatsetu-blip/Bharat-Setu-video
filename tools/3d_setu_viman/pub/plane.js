import * as T from './three.module.js';import{B,tex,wr,INK,nid,rnd}from'./kit.js';import{cap,ell}from'./big.js';
const WH='#f4f2ee',RED='#e2483b',BL='#3f78b8',DK='#35313f',ST='#8d8799',YE='#ffd84f';
const M=()=>new T.Matrix4();
function slab(b,pts,y,th,c,g,s=0){const sh=new T.Shape(pts.map(p=>new T.Vector2(...p)));const gm=new T.ExtrudeGeometry(sh,{depth:th,bevelEnabled:false});b.geo(gm,M().makeRotationX(Math.PI/2).setPosition(0,y+th/2,0),c,g,s)}
function patch(r,z0,z1,a0,a1,left){const P=[],U=[],n=10,m=4;const V=(i,j)=>{const z=z0+(z1-z0)*i/n,a=a0+(a1-a0)*j/m,aa=left?Math.PI-a:a;P.push(r*Math.cos(aa),r*Math.sin(aa),z);U.push(left?i/n:1-i/n,j/m)};
 for(let i=0;i<n;i++)for(let j=0;j<m;j++){for(const[p,q]of[[0,0],[1,0],[1,1],[0,0],[1,1],[0,1]])V(i+p,j+q)}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('uv',new T.Float32BufferAttribute(U,2));g.computeVertexNormals();return g}
const fus=[[.04,-9.6],[.34,-8.9],[.78,-7.2],[1.18,-5.2],[1.4,-3],[1.4,5.8],[1.32,7],[1.05,8.2],[.62,9],[.02,9.45]];
export function plane(){const g=new T.Group(),b=new B(),i=nid();
 b.geo(new T.LatheGeometry(fus.map(p=>new T.Vector2(...p)),36),M().makeRotationX(Math.PI/2),WH,i,0);
 for(const s of[-1,1]){const w=[[s*1.0,2.4],[s*10.6,-2.5],[s*10.6,-3.8],[s*4,-2.1],[s*1.0,-1.9]];slab(b,w,-.5,.24,'#cfd4de',nid());
  slab(b,[[s*.6,-6.4],[s*4.3,-8.7],[s*4.3,-9.5],[s*.6,-8.6]],.15,.16,'#cfd4de',nid());
  b.box(s*10.65,-.1,-3.15,.12,.8,1.0,RED,nid());
  const e=nid();b.cyl(s*4.1,-1.2,.5,.56,.68,2.3,BL,e,0,'z',28);b.cyl(s*4.1,-1.2,1.68,.55,.55,.1,DK,e,1,'z',28);b.cyl(s*4.1,-1.2,1.76,.16,.04,.3,'#cfd4de',e,2,'z',18);b.cyl(s*4.1,-1.2,1.45,.71,.71,.22,RED,e,3,'z',28);b.cyl(s*4.1,-1.2,-.9,.3,.44,.6,ST,e,4,'z',20);b.box(s*4.1,-.7,.2,.14,.5,1.4,'#cfd4de',nid())
  for(let z=-4.4;z<5.9;z+=.78)ell(b,[s*1.385,.3,z],[.045,.23,.17],'#34466e',nid());
  ell(b,[s*.5,.72,8.02],[.44,.2,.46],'#34466e',nid(),0,s*.5);
  for(const z of[6.4,-5.0])b.box(s*1.33,0,z,.06,1.05,.5,'#d8d8de',nid())}
 b.prismX([[-5.6,1.0],[-8.3,4.7],[-9.55,4.7],[-9.15,.6]],-.11,.11,RED,nid(),0);
 g.add(b.mesh());
 const nameT=tex(1024,128,(x,w,h)=>{x.fillStyle='#f4f2ee';x.fillRect(0,0,w,h);x.fillStyle='#d9231c';x.font='800 88px An';x.textAlign='center';x.textBaseline='middle';x.fillText('ભારત સેતુ એરલાઇન્સ',w/2,h/2+6)});
 const n=new B(),j=nid();for(const left of[0,1])n.geo(patch(1.418,-3.2,5.4,.34,.82,left),null,'#fff',j,left);g.add(n.mesh(nameT));
 const st=new B(),k=nid();for(const left of[0,1]){st.geo(patch(1.415,-5,7,-.2,-.06,left),null,RED,k,left);st.geo(patch(1.415,-5,7,-.34,-.25,left),null,YE,k,2+left)}g.add(st.mesh());
 return g}
export function tanks(col){const b=new B(),i=nid();for(const s of[-1,1])slab(b,[[s*1.7,1.3],[s*7.4,-1.6],[s*7.4,-2.4],[s*1.7,-1.2]],-.34,.08,col,i);slab(b,[[-1,1.6],[1,1.6],[1,-1.4],[-1,-1.4]],1.42,.05,col,i,1);return b.mesh()}
export function cloud(seed,col='#f6f2f4'){const b=new B(),i=nid();for(let k=0;k<9;k++){const x=(rnd()-.5)*7,r=1.1+rnd()*1.4;ell(b,[x,(rnd()-.5)*.8+(2-Math.abs(x)*.4),(rnd()-.5)*3],[r*1.3,r*.8,r],col,i)}return b.mesh()}
