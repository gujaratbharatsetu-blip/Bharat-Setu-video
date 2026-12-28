import * as T from './three.module.js';
import {mergeGeometries} from './bgu.js';
export const S=new T.Vector3(-.55,.30,.78).normalize();
export function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
export const ss=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)};
const C=new T.Color();
export function paint(g,c){C.set(c);const n=g.attributes.position.count,a=new Float32Array(n*3);for(let i=0;i<n;i++)a.set([C.r,C.g,C.b],i*3);g.setAttribute('color',new T.BufferAttribute(a,3));if(g.index)g=g.toNonIndexed();if(!g.attributes.uv)g.setAttribute('uv',new T.BufferAttribute(new Float32Array(g.attributes.position.count*2),2));return g}
export const box=(w,h,d,x,y,z,c)=>paint(new T.BoxGeometry(w,h,d).translate(x,y,z),c);
export const cyl=(a,b,h,x,y,z,c,n=12)=>paint(new T.CylinderGeometry(a,b,h,n).translate(x,y,z),c);
export const merge=a=>mergeGeometries(a);
// side profile (x,y) extruded across z
export function ext(p,w,c,b=.08){const s=new T.Shape(p.map(q=>new T.Vector2(...q)));const g=new T.ExtrudeGeometry(s,{depth:w-2*b,bevelEnabled:b>0,bevelSize:b,bevelThickness:b,bevelSegments:2,curveSegments:4});g.translate(0,0,-w/2+b);return paint(g,c)}
export const deckY=x=>24-15*Math.pow(ss(430,1180,Math.abs(x)),1.0);
export const pyX=(s,y)=>s*(250+22*Math.pow(Math.max(0,y)/130,2));
export const pyZ=y=>Math.max(1.5,22*(1-y/112));
export const cables=[];
for(const s of[-1,1])for(const side of[-1,1])for(const dir of[-1,1])for(let i=1;i<=20;i++){
 const x=s*250+(dir<0?-s*i*11.8:s*i*9.9),h=70+i/20*56;cables.push({a:new T.Vector3(x,deckY(x)+.4,side*14.1),b:new T.Vector3(pyX(s,h),h,side*1.2),s,i,dir})}
function sweep(poly,x0,x1,dx,c,uvs){ // poly: open polyline [z,y] rel deck
 const P=[],U=[],I=[];const n=poly.length,nx=Math.ceil((x1-x0)/dx);
 for(let k=0;k<n-1;k++){const b=P.length/3;for(let i=0;i<=nx;i++){const x=x0+(x1-x0)*i/nx,y=deckY(x);for(const j of[k,k+1]){P.push(x,y+poly[j][1],poly[j][0]);U.push(x/24,j==k?0:1)}if(i<nx){const q=b+i*2;I.push(q,q+1,q+2,q+1,q+3,q+2)}}}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('uv',new T.Float32BufferAttribute(U,2));g.setIndex(I);g.computeVertexNormals();return paint(g,c)}
function roadTex(){const c=document.createElement('canvas');c.width=1024;c.height=1024;const x=c.getContext('2d');const r=rng(4);x.fillStyle='#4b4c50';x.fillRect(0,0,1024,1024);
 for(let i=0;i<60000;i++){const v=55+r()*60;x.fillStyle=`rgba(${v},${v},${v+3},.5)`;x.fillRect(r()*1024,r()*1024,2+r()*3,1.5)}
 const Z=z=>(z+10.4)/20.8*1024;for(const z of[-7.9,-4.2,4.2,7.9]){x.fillStyle='rgba(25,25,28,.13)';x.fillRect(0,Z(z-.95),1024,14);x.fillRect(0,Z(z+.6),1024,14)}
 x.fillStyle='#eee';for(const z of[-6,6]){x.fillRect(0,Z(z)-5,150,9);x.fillRect(512,Z(z)-5,150,9)}x.fillRect(0,Z(-9.8),1024,8);x.fillRect(0,Z(9.7),1024,8);x.fillStyle='#e9b51c';x.fillRect(0,Z(-1.6),1024,8);x.fillRect(0,Z(1.5),1024,8);
 const t=new T.CanvasTexture(c);t.wrapS=T.RepeatWrapping;t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t}
function poolTex(){const c=document.createElement('canvas');c.width=256;c.height=128;const x=c.getContext('2d');x.fillStyle='#0a0a0c';x.fillRect(0,0,256,128);const g=x.createRadialGradient(128,64,2,128,64,110);g.addColorStop(0,'#ffcf8a');g.addColorStop(.5,'#8a5a28');g.addColorStop(1,'rgba(10,10,12,0)');x.fillStyle=g;x.fillRect(0,0,256,128);const t=new T.CanvasTexture(c);t.wrapS=T.RepeatWrapping;t.colorSpace=T.SRGBColorSpace;return t}
const std=(o)=>new T.MeshStandardMaterial(o);
export const mats={conc:std({vertexColors:true,roughness:.75}),white:std({vertexColors:true,roughness:.42}),road:std({map:roadTex(),roughness:.7,emissiveMap:poolTex(),emissive:0}),paint:std({vertexColors:true,roughness:.28,metalness:.15,envMapIntensity:1.2}),dark:std({color:0x0b0e13,roughness:.1,metalness:.3,envMapIntensity:1.4}),solar:std({color:0x10264f,roughness:.13,metalness:.55,envMapIntensity:1.6}),cable:std({color:0xf2efe8,roughness:.4}),lamp:new T.MeshBasicMaterial({color:0xfff2dc}),head:new T.MeshBasicMaterial({color:0xfff6e0}),tail:new T.MeshBasicMaterial({color:0xc01010})};
export function pylonGeo(s,c='#e9e6de'){ const parts=[];
 for(const side of[-1,1]){const P=[],I=[];const N=60;for(let i=0;i<=N;i++){const y=-3+133*i/N,k=1-.38*i/N,hx=3.6*k,hz=2.3*k,ch=.55;const X=pyX(s,y),Z=side*pyZ(y);for(const[a,b]of[[1,ch],[ch,1],[-ch,1],[-1,ch],[-1,-ch],[-ch,-1],[ch,-1],[1,-ch]])P.push(X+a*hx,y,Z+b*hz)}
  for(let i=0;i<N;i++)for(let j=0;j<8;j++){const a=i*8+j,b=i*8+(j+1)%8;I.push(a,a+8,b,b,a+8,b+8)}for(let j=1;j<7;j++)I.push(N*8,N*8+j+1,N*8+j);
  let g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setIndex(I);g=paint(g,c);g.computeVertexNormals();parts.push(g);
  parts.push(cyl(13,13,5,s*250,.4,side*22,'#b9b2a4',28))}
 parts.push(box(5,3.4,34,pyX(s,18),18.2,0,c));parts.push(box(4.6,3,14,pyX(s,78),78,0,c));parts.push(box(4,2.4,5,pyX(s,100),100,0,c));
 return merge(parts)}
export function build(){const G=new T.Group();const add=(g,m,cast=true)=>{const o=new T.Mesh(g,m);o.castShadow=cast;o.receiveShadow=true;o.frustumCulled=false;G.add(o);return o};
 const X0=-1500,X1=1500;
 add(sweep([[-10.4,0],[10.4,0]],X0,X1,12,'#fff'),mats.road,false).material.side=T.DoubleSide;
 mats.conc.side=T.DoubleSide;
 add(merge([sweep([[-14.4,.25],[-14.4,-.9],[-10,-2.9],[10,-2.9],[14.4,-.9],[14.4,.25]],X0,X1,20,'#d8d3c7'),
  ...[-1,1].flatMap(s=>[sweep([[s*10.4,0],[s*10.4,1],[s*10.8,1],[s*10.8,.25],[s*14.4,.25]],X0,X1,20,'#cfc9bc'),sweep([[s*14.4,1.45],[s*14.3,1.5],[s*14.4,1.3]],X0,X1,20,'#f4f1ea'),sweep([[s*14.4,.95],[s*14.3,1],[s*14.4,.85]],X0,X1,20,'#f4f1ea')]),
  sweep([[-.45,0],[-.25,.95],[.25,.95],[.45,0]],X0,X1,20,'#e4dfd3')]),mats.conc);
 // piers of the approach spans
 const pp=[];for(const s of[-1,1])for(let i=0;i<15;i++){const x=s*(450+i*50),y=deckY(x);pp.push(box(3,2.6,24,x,y-4.2,0,'#cfc9bc'));for(const z of[-7,7])pp.push(cyl(1.7,1.7,y,x,y/2-4,z,'#cfc9bc',14));if(i<14)pp.push(box(6,2.2,24,x,.2,0,'#b9b2a4'))}
 add(merge(pp),mats.conc);
 add(merge([pylonGeo(-1),pylonGeo(1)]),mats.white);
 const cg=new T.CylinderGeometry(.17,.17,1,6,1,true),ci=new T.InstancedMesh(cg,mats.cable,cables.length),M=new T.Matrix4(),q=new T.Quaternion(),up=new T.Vector3(0,1,0);
 cables.forEach((c,i)=>{const d=c.b.clone().sub(c.a),l=d.length();q.setFromUnitVectors(up,d.normalize());M.compose(c.a.clone().add(c.b).multiplyScalar(.5),q,new T.Vector3(1,l,1));ci.setMatrixAt(i,M);ci.setColorAt(i,new T.Color(1,1,1))});ci.castShadow=true;ci.frustumCulled=false;G.add(ci);
 const rb=[];for(let x=-1190;x<=1190;x+=5)rb.push([x,deckY(x)-2.55,0]);
 // solar canopy over footpaths, lamps
 const inst=(g,m,list,cast=true)=>{const o=new T.InstancedMesh(g,m,list.length);list.forEach((p,i)=>{M.makeRotationY(p[3]||0);M.setPosition(p[0],p[1],p[2]);o.setMatrixAt(i,M)});o.castShadow=cast;o.receiveShadow=true;o.frustumCulled=false;G.add(o);return o};
 inst(merge([box(.5,1.1,27.4,0,.1,0,'#b9c0bf'),box(5,.7,.6,0,-.35,6.5,'#a9b2b2'),box(5,.7,.6,0,-.35,-6.5,'#a9b2b2'),box(5,1.5,.9,0,.5,13.2,'#c9ccc6'),box(5,1.5,.9,0,.5,-13.2,'#c9ccc6')]),mats.conc,rb);
 const post=[],pan=[],lp=[];for(let x=-1100;x<=1100;x+=6)for(const s of[-1,1]){if(Math.abs(Math.abs(x)-252)<9)continue;pan.push([x,deckY(x),s*12.6,s<0?0:Math.PI]);}
 for(let x=-1188;x<=1188;x+=36)lp.push([x,deckY(x),0]);
 const pg=[];for(const k of[-1,1]){}pg.push(new T.BoxGeometry(5.5,.12,3.7).rotateX(-.16).translate(0,3.55,0));
 inst(merge(pg.map(g=>paint(g,'#fff'))),mats.solar,pan);
 inst(merge([box(5.6,.08,.08,0,3.25,1.7,'#f2efe8'),box(5.6,.08,.08,0,3.75,-1.7,'#f2efe8'),...[-1.83,0,1.83].map(x=>box(.09,.05,3.72,x,3.64,0,'#cfd6e2').rotateX(0)),box(.16,3.4,.16,-2.6,1.9,-1.1,'#f2efe8'),box(.16,3.2,.16,-2.6,1.8,1.2,'#f2efe8')]),mats.white,pan);
 inst(merge([cyl(.1,.17,10,0,5.5,0,'#e8e8ea',8),box(.14,.14,5.6,0,10.4,0,'#e8e8ea')]),mats.white,lp);
 inst(merge([box(.55,.14,1.1,0,10.3,-2.5,'#fff'),box(.55,.14,1.1,0,10.3,2.5,'#fff')]),mats.lamp,lp,false);
 G.cablesI=ci;return G}
// ---------- vehicles (front = +x) ----------
const wh=(x,z,r=.36,w=.26)=>paint(new T.CylinderGeometry(r,r,w,16).rotateX(Math.PI/2).translate(x,r,z),'#000');
function car(){return{body:merge([ext([[-2.1,.38],[2.05,.38],[2.12,.72],[1.95,.88],[1.0,1.0],[-1.75,1.05],[-2.1,.95]],1.74,'#fff',.1),ext([[.25,1.36],[-1.15,1.4],[-1.3,1.42],[.2,1.43]],1.3,'#fff',.05)]),
 dark:merge([ext([[.98,.98],[.25,1.4],[-1.2,1.42],[-1.78,1.02]],1.48,'#000',.06),wh(1.3,.8),wh(1.3,-.8),wh(-1.3,.8),wh(-1.3,-.8),box(.1,.18,1,2.12,.55,0,'#000')]),head:merge([box(.12,.14,.34,2.08,.76,.6,'#fff'),box(.12,.14,.34,2.08,.76,-.6,'#fff')]),tail:merge([box(.1,.14,.3,-2.1,.84,.62,'#fff'),box(.1,.14,.3,-2.1,.84,-.62,'#fff')])}}
function bus(col='#fff'){const w=[];for(let i=0;i<7;i++)w.push(box(1.25,.95,2.6,-4.3+i*1.42,2.15,0,'#000'));
 return{body:merge([ext([[-5.6,.5],[5.5,.5],[5.7,1.2],[5.55,3.0],[5.3,3.2],[-5.5,3.2],[-5.65,3]],2.5,col,.12),box(11.0,.16,2.53,-.05,1.25,0,'#f7f3e8'),box(3,.24,1.7,-2,3.34,0,'#e9e6df'),box(2.4,.2,1.6,2.4,3.32,0,'#e9e6df')]),
 dark:merge([...w,box(.12,1.35,2.2,5.6,2.1,0,'#000').rotateZ(0),wh(3.6,1.15,.5,.34),wh(3.6,-1.15,.5,.34),wh(-3.3,1.15,.5,.34),wh(-3.3,-1.15,.5,.34)]),head:merge([box(.12,.2,.4,5.72,.85,.85,'#fff'),box(.12,.2,.4,5.72,.85,-.85,'#fff')]),tail:merge([box(.1,.3,.25,-5.72,1,.95,'#fff'),box(.1,.3,.25,-5.72,1,-.95,'#fff')])}}
function truck(){return{body:merge([ext([[2.3,.7],[4.2,.7],[4.25,1.6],[4.0,2.75],[2.3,2.8]],2.3,'#fff',.1),box(6.6,.2,2.4,-1.2,1.1,0,'#7a5a34'),box(6.6,1.5,.1,-1.2,1.9,1.18,'#d98a1c'),box(6.6,1.5,.1,-1.2,1.9,-1.18,'#d98a1c'),box(.1,1.7,2.4,-4.5,2,0,'#d98a1c'),box(.1,2.1,2.4,2.05,2.2,0,'#d98a1c'),paint(new T.SphereGeometry(1,14,8).scale(3.1,.9,1.1).translate(-1.2,2.4,0),'#c8b283')]),
 dark:merge([box(.1,.85,2.0,4.13,2.15,0,'#000').rotateZ(.0),box(.9,.7,2.36,3.3,2.1,0,'#000'),...[3.2,-2.4,-3.6].flatMap(x=>[wh(x,1,.52,.34),wh(x,-1,.52,.34)])]),head:merge([box(.1,.2,.35,4.3,1,.8,'#fff'),box(.1,.2,.35,4.3,1,-.8,'#fff')]),tail:merge([box(.1,.2,.3,-4.6,1,.9,'#fff'),box(.1,.2,.3,-4.6,1,-.9,'#fff')])}}
export function traffic(G){const r=rng(11),V=[];const kinds={car:{g:car(),l:[]},bus:{g:bus(),l:[]},truck:{g:truck(),l:[]}};
 const cc=['#f4f4f2','#d9dbde','#8d9299','#b3202a','#1d4f91','#f1efe9','#33363c','#c8ccd0','#7b1f22'];
 for(const dir of[1,-1])for(const ln of[0,1]){let x=-1200+r()*20;while(x<1200){const k=r()<.68?'car':r()<.55?'truck':'bus';const v={x0:x,dir,z:-dir*(ln?4.1:7.9),sp:ln?21:16,k,c:k=='bus'?(r()<.6?'#c8242b':'#f2efe6'):k=='truck'?(r()<.5?'#d0601a':'#3a6ea8'):cc[r()*cc.length|0]};kinds[k].l.push(v);V.push(v);x+=20+r()*46}}
 // hero bus next to which the film opens
 const hero={x0:-80,dir:1,z:-7.9,sp:16,k:'bus',c:'#c8242b',hero:1};kinds.bus.l=kinds.bus.l.filter(v=>!(v.dir>0&&v.z<-6&&Math.abs(v.x0+80)<40));kinds.car.l=kinds.car.l.filter(v=>!(v.dir>0&&v.z<-6&&Math.abs(v.x0+80)<26));kinds.truck.l=kinds.truck.l.filter(v=>!(v.dir>0&&v.z<-6&&Math.abs(v.x0+80)<30));kinds.bus.l.push(hero);
 const ms=[];for(const k in kinds){const K=kinds[k];for(const[p,m]of[['body',mats.paint],['dark',mats.dark],['head',mats.head],['tail',mats.tail]]){const o=new T.InstancedMesh(K.g[p],m,K.l.length);o.castShadow=p=='body'||p=='dark';o.frustumCulled=false;if(p=='body')K.l.forEach((v,i)=>o.setColorAt(i,C.set(v.c)));G.add(o);ms.push([o,K.l])}}
 const M=new T.Matrix4();return t=>{for(const[o,l]of ms){l.forEach((v,i)=>{let x=v.x0+v.dir*v.sp*t;x=((x+1300)%2600+2600)%2600-1300;const y=deckY(x);M.makeRotationY(v.dir>0?0:Math.PI);M.setPosition(x,y+.03,v.z);o.setMatrixAt(i,M)});o.instanceMatrix.needsUpdate=true}}}
export const vehicleParts={car,bus,truck};
// ---------- shore, trees, houses, boats ----------
function n2(x,y){const f=(i,j)=>{let h=Math.sin(i*127.1+j*311.7)*43758.5453;return h-Math.floor(h)};const X=Math.floor(x),Y=Math.floor(y);let a=x-X,b=y-Y;a=a*a*(3-2*a);b=b*b*(3-2*b);return(f(X,Y)*(1-a)+f(X+1,Y)*a)*(1-b)+(f(X,Y+1)*(1-a)+f(X+1,Y+1)*a)*b}
const fb=(x,y)=>n2(x,y)*.55+n2(x*2.1+3,y*2.1)*.28+n2(x*4.3,y*4.3+7)*.17;
export const landH=(x,z)=>{const s=Math.sign(x),coast=1060+260*fb(z/420+s*5,s*3)-60;const d=Math.abs(x)-coast;let h=d>0?1.2+Math.min(d*.03,5)+fb(x/160,z/160)*5*Math.min(1,d/120):d*.06;const road=1-ss(16,60,Math.abs(z));return h*(1-road)+Math.min(h,6.5)*road};
export function land(G){const r=rng(5);const cs=['#c9b083','#8f9a55','#6d8444','#a89664','#7c8f4a'].map(c=>new T.Color(c));
 for(const s of[-1,1]){const g=new T.PlaneGeometry(3400,6400,170,320).rotateX(-Math.PI/2).translate(s*2650,0,0);const p=g.attributes.position,col=new Float32Array(p.count*3);for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i),h=landH(x,z);p.setY(i,Math.max(-6,h));const f=Math.floor(x/95)+Math.floor(z/70)*7;const u=Math.abs(Math.sin(f*12.9))*43758%1;const c=cs[1+(u*4|0)].clone().lerp(cs[0],1-ss(1.6,5,h)).multiplyScalar(.8+.35*fb(x/30,z/30));col.set([c.r,c.g,c.b],i*3)}
  g.setAttribute('color',new T.BufferAttribute(col,3));g.computeVertexNormals();const m=new T.Mesh(g,std({vertexColors:true,roughness:1}));m.receiveShadow=true;G.add(m)}
 const M=new T.Matrix4(),q=new T.Quaternion(),e=new T.Euler();const tr=[],ho=[];
 for(let i=0;i<9000&&tr.length<2600;i++){const s=r()<.5?-1:1,x=s*(1080+r()*r()*1900),z=(r()-.5)*4200;const h=landH(x,z);if(h<2.6||Math.abs(z)<34)continue;if(fb(x/200+9,z/200)>.42)tr.push([x,h,z,1.6+r()*3.2])}
 for(let i=0;i<9000&&ho.length<900;i++){const s=r()<.5?-1:1,x=s*(1150+r()*1100),z=(r()-.5)*2600;const h=landH(x,z);if(h<3||Math.abs(z)<45||fb(x/260+2,z/260+4)<.5)continue;ho.push([x,h,z])}
 const blobs=[];for(let k=0;k<5;k++){const b=new T.IcosahedronGeometry(.75,1);b.scale(1,.8,1).translate((r()-.5)*1.1,1.25+r()*.7,(r()-.5)*1.1);const p=b.attributes.position;blobs.push(paint(b,['#4d6b2c','#5d7c35','#3f5a26'][k%3]))}blobs.push(cyl(.08,.13,1.2,0,.5,0,'#5a4630',6));
 const ti=new T.InstancedMesh(merge(blobs),std({vertexColors:true,roughness:.95,flatShading:false}),tr.length);tr.forEach((t,i)=>{q.setFromEuler(e.set(0,r()*6,0));M.compose(new T.Vector3(t[0],t[1]-.2,t[2]),q,new T.Vector3(t[3],t[3]*(.8+r()*.5),t[3]));ti.setMatrixAt(i,M);ti.setColorAt(i,C.setScalar(.75+r()*.5))});ti.frustumCulled=false;G.add(ti);
 const hg=merge([box(1,1,1,0,.5,0,'#fff'),box(1.06,.08,1.06,0,1.02,0,'#d8cfc0'),...[-.3,0,.3].flatMap(a=>[box(.14,.2,1.01,a,.68,0,'#4a5360'),box(.14,.2,1.01,a,.28,0,'#4a5360'),box(1.01,.2,.14,0,.68,a,'#4a5360')])]);
 const hi=new T.InstancedMesh(hg,std({vertexColors:true,roughness:.9}),ho.length);const hc=['#f3ead9','#e9d9b8','#f6f3ec','#e3c7a6','#d8e2e4','#f0d7c0'];ho.forEach((t,i)=>{q.setFromEuler(e.set(0,Math.round(r()*3)*.12,0));const w=8+r()*7;M.compose(new T.Vector3(t[0],t[1]-.4,t[2]),q,new T.Vector3(w,4+(r()*3|0)*3.1,w*(.7+r()*.6)));hi.setMatrixAt(i,M);hi.setColorAt(i,C.set(hc[r()*hc.length|0]))});hi.frustumCulled=false;G.add(hi);
 G.hi=hi;}
export function boats(G){const r=rng(8),L=[];const hull=(c)=>{const P=[],I=[];const N=14;for(let i=0;i<=N;i++){const u=i/N,x=-6+12.5*u,w=1.9*Math.pow(Math.sin(Math.PI*Math.min(1,.28+u*.72)),.7)+.02,k=1.5+1.4*Math.pow(u,3)+.4*(1-u);for(const[a,b]of[[-1,k],[-.75,.2],[0,-.6],[.75,.2],[1,k]])P.push(x+(b>1?u*u*.9:0),b,a*w)}
  for(let i=0;i<N;i++)for(let j=0;j<4;j++){const a=i*5+j;I.push(a,a+1,a+5,a+1,a+6,a+5)}for(let j=1;j<4;j++)I.push(0,j,j+1);for(let i=0;i<N;i++){const a=i*5;I.push(a,a+5,a+4,a+4,a+5,a+9)}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setIndex(I);const h=paint(g,c);h.computeVertexNormals();
  return merge([h,box(3,2,2.2,-3,2.6,0,'#f3efe4'),box(3.4,.2,2.6,-3,3.7,0,c),box(3.05,.6,2.25,-3,2.9,0,'#2a3340'),cyl(.08,.1,6,1,4.6,0,'#6b4a2a',6),box(1.2,.7,.05,1.6,7.2,0,'#ff8a1e'),cyl(.05,.05,5,-1.2,4.6,0,'#6b4a2a',6)])};
 const gs=['#1f6fb5','#c9352b','#1c8b78','#e0a11f'].map(c=>new T.Mesh(hull(c),mats.conc));
 for(let i=0;i<26;i++){const b=gs[i%4].clone();b.castShadow=true;const o={b,x:(r()-.5)*1500,z:(r()<.5?-1:1)*(50+r()*420),a:r()*6.28,p:r()*9,s:1.2+r()*3};if(i<3){o.x=[-40,120,40][i];o.z=[70,-90,150][i]}b.scale.setScalar(1.25);G.add(b);L.push(o)}
 return t=>{for(const o of L){o.b.position.set(o.x+Math.cos(o.a)*o.s*t,.1+.25*Math.sin(t*1.3+o.p),o.z-Math.sin(o.a)*o.s*t);o.b.rotation.set(.05*Math.sin(t+o.p),o.a,.04*Math.sin(t*1.2+o.p))}}}
