// Dwarka museum, symbolic 3D (not the real design): shots ext, fall, load
import * as T from './three.module.js';
const W=1920,H=1080,R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(W,H,false);R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.05;R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;
const V=(x,y,z)=>new T.Vector3(x,y,z),cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),es=x=>{x=cl(x);return x*x*(3-2*x)};let sd=5;const rn=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};
const sc=new T.Scene(),cam=new T.PerspectiveCamera(42,W/H,.1,400);sc.fog=new T.Fog(0xcfe3f5,60,190);
function cv(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'));const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t}
sc.background=cv(16,512,c=>{const g=c.createLinearGradient(0,0,0,512);g.addColorStop(0,'#3f86cf');g.addColorStop(.6,'#a9d0f0');g.addColorStop(1,'#eef3f5');c.fillStyle=g;c.fillRect(0,0,16,512)});
const stoneT=(rx,ry,a,b)=>{const t=cv(512,512,c=>{c.fillStyle=a;c.fillRect(0,0,512,512);for(let i=0;i<8;i++)for(let j=0;j<4;j++){c.fillStyle=`rgba(${rn()>.5?'255,240,210':'110,70,30'},${.04+.09*rn()})`;const o=i%2?64:0;c.fillRect(j*128+o,i*64,126,62)}c.strokeStyle=b;c.lineWidth=2.5;for(let i=0;i<8;i++){c.beginPath();c.moveTo(0,i*64);c.lineTo(512,i*64);c.stroke();for(let j=0;j<5;j++){const x=j*128+(i%2?64:0);c.beginPath();c.moveTo(x,i*64);c.lineTo(x,i*64+64);c.stroke()}}for(let i=0;i<2500;i++){c.fillStyle=`rgba(80,50,20,${rn()*.09})`;c.fillRect(rn()*512,rn()*512,2,2)}});t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(rx,ry);return t};
const M=(o)=>new T.MeshStandardMaterial({roughness:.8,...o});
const stone=M({map:stoneT(3,2,'#e6c692','rgba(120,80,40,.35)')}),stone2=M({color:0xf1dcb4}),dark=M({color:0xb98a52}),floorM=M({map:stoneT(4,4,'#e9e4da','rgba(120,110,100,.4)'),roughness:.35}),steel=M({color:0xd9dee4,metalness:.55,roughness:.38}),red=M({color:0xc4101e,roughness:.5}),sheet=M({color:0x5d86a8,metalness:.35,roughness:.45,side:2}),glass=M({color:0x27455c,roughness:.12,metalness:.5}),gold=M({color:0xe0a52c,metalness:.7,roughness:.3}),conc=M({color:0xa9a59d});
const add=(p,g,m,x,y,z,o={})=>{const q=new T.Mesh(g,m);q.position.set(x,y,z);q.castShadow=q.receiveShadow=true;if(o.r)q.rotation.set(...o.r);p.add(q);return q},B=(w,h,d)=>new T.BoxGeometry(w,h,d);
// ground
add(sc,new T.PlaneGeometry(400,400),M({color:0xcdbb95}),0,-.02,0,{r:[-Math.PI/2,0,0]});add(sc,B(22,.06,60),M({map:stoneT(6,14,'#d8cfc0','rgba(90,80,70,.4)')}),0,0,38);
const lawn=M({color:0x6f9a48});for(const s of[-1,1])add(sc,B(24,.08,34),lawn,s*24,0,27);
for(const s of[-1,1])for(let i=0;i<4;i++){const x=s*(19+(i%2)*11),z=17+i*7;add(sc,new T.CylinderGeometry(.16,.24,4.4,8),M({color:0x7d5f3e}),x,2.2,z);for(let k=0;k<9;k++){const a=k*.7;const l=add(sc,new T.ConeGeometry(.34,2.6,5),M({color:0x3f7a35}),x+Math.cos(a)*1.05,4.4,z+Math.sin(a)*1.05);l.rotation.set(Math.sin(a)*1.75,0,-Math.cos(a)*1.75)}}
// atrium 16 x 12, wall 8
const AW=16,AD=12,AH=8;add(sc,B(AW+.6,.2,AD+.6),floorM,0,.02,0);
add(sc,B(.5,AH,AD),stone,-AW/2,AH/2,0);add(sc,B(.5,AH,AD),stone,AW/2,AH/2,0);add(sc,B(AW,AH,.5),stone,0,AH/2,-AD/2);
const front=new T.Group();sc.add(front);{add(front,B(5.5,AH,.5),stone,-5.25,AH/2,AD/2);add(front,B(5.5,AH,.5),stone,5.25,AH/2,AD/2);add(front,B(5,3,.5),stone,0,6.5,AD/2);add(front,B(AW+1.2,.6,1.4),stone2,0,AH+.1,AD/2);
 for(const x of[-7.2,-4.8,-2.7,2.7,4.8,7.2]){add(front,new T.CylinderGeometry(.34,.4,6.6,20),stone2,x,3.7,AD/2+1.7);add(front,B(1,.45,1),stone2,x,.35,AD/2+1.7);add(front,B(1.05,.5,1.05),stone2,x,7.1,AD/2+1.7)}
 add(front,B(AW+.6,.8,2.6),stone2,0,7.7,AD/2+1.2);add(front,B(AW+1.4,.25,3),dark,0,8.2,AD/2+1.2);for(let i=0;i<4;i++)add(front,B(12-i*.6,.16,3.4-i*.7),stone2,0,.08+i*.14,AD/2+2.4-i*.2);
 const sign=add(front,new T.PlaneGeometry(7.4,.72),new T.MeshStandardMaterial({roughness:.6,map:cv(1024,100,c=>{c.fillStyle='#f1dcb4';c.fillRect(0,0,1024,100);c.fillStyle='#8c1a12';c.font='900 74px G';c.textAlign='center';c.textBaseline='middle';window.sg=c;c.fillText('શ્રીકૃષ્ણ મ્યુઝિયમ',512,54)})}),0,7.7,AD/2+2.52);
 add(front,B(4.6,4.9,.1),glass,0,2.6,AD/2-.1);for(const x of[-2.3,0,2.3])add(front,B(.12,4.9,.16),gold,x,2.6,AD/2)}
for(const s of[-1,1]){const x=s*14;add(sc,B(11.4,6,11),stone,x,3,-.4);add(sc,B(12,.35,11.6),dark,x,6.15,-.4);for(let i=0;i<3;i++){add(sc,B(1.9,3,.1),glass,x-3.6+i*3.6,2.9,5.13);add(sc,B(2.3,.22,.4),stone2,x-3.6+i*3.6,4.55,5.2);add(sc,B(2.3,.22,.4),stone2,x-3.6+i*3.6,1.3,5.2)}
 for(let k=0;k<5;k++)add(sc,B(3.4-k*.62,.5,3.4-k*.62),k%2?dark:stone2,x,6.55+k*.5,1);add(sc,new T.SphereGeometry(.3,16,12),gold,x,9.25,1);add(sc,new T.ConeGeometry(.12,.8,10),gold,x,9.8,1)}
// ribbon
const rib=new T.Group();sc.add(rib);for(const s of[-1,1])add(rib,new T.CylinderGeometry(.07,.09,1.5,12),gold,s*2.4,1.3,AD/2+3);add(rib,B(4.8,.26,.04),red,0,1.65,AD/2+3);for(const s of[-1,1]){add(rib,new T.TorusGeometry(.26,.09,8,18),red,s*.3,1.72,AD/2+3.06,{r:[0,0,0]});add(rib,B(.17,.8,.04),red,s*.16,1.25,AD/2+3.06,{r:[0,0,s*.25]})}
// trusses
const bar=(g,a,b,r=.07)=>{const m=add(g,new T.CylinderGeometry(r,r,a.distanceTo(b),8),steel,0,0,0);m.position.copy(a).add(b).multiplyScalar(.5);m.quaternion.setFromUnitVectors(V(0,1,0),b.clone().sub(a).normalize())};
const TR=[];const N=8,ht=x=>1.5-Math.abs(x)*.11;
for(let i=0;i<7;i++){const g=new T.Group(),L=AW-.3;for(let k=0;k<N;k++){const x0=-L/2+k*L/N,x1=x0+L/N,xm=(x0+x1)/2;bar(g,V(x0,0,0),V(x1,0,0),.09);bar(g,V(x0,ht(x0),0),V(x1,ht(x1),0),.09);bar(g,V(x0,0,0),V(x0,ht(x0),0));bar(g,V(x0,k<N/2?ht(x0):0,0),V(x1,k<N/2?0:ht(x1),0),.055)}bar(g,V(L/2,0,0),V(L/2,ht(L/2),0));
 for(const s of[-1,1]){const p=add(g,B(8.05,.07,1.72),sheet,s*3.95,1.16,0);p.rotation.z=-s*.11;for(let k=0;k<6;k++)add(p,B(.05,.12,1.72),steel,-3.4+k*1.36,.05,0)}
 g.position.set(0,AH,-5.1+i*1.7);sc.add(g);TR.push({g,z:-5.1+i*1.7,f:i>=2&&i<=4,d:[0,0,.22,0,.12,0,0][i],rz:[0,0,.16,-.07,-.13,0,0][i],rx:[0,0,.5,-.35,.7,0,0][i],ry:[0,0,.2,-.12,.1,0,0][i]})}
// interior props
for(const[x,z]of[[-6,-4],[6,-4],[-6.3,3.6],[6.3,3.6]]){add(sc,B(1.3,1,1.3),stone2,x,.6,z);add(sc,new T.SphereGeometry(.42,20,14),gold,x,1.5,z)}
// weights
const kg=cv(256,256,c=>{c.fillStyle='#26282e';c.fillRect(0,0,256,256);c.strokeStyle='#e8b53a';c.lineWidth=14;c.strokeRect(14,14,228,228);c.fillStyle='#fff';c.font='900 92px G';c.textAlign='center';c.textBaseline='middle';window.kc=c;c.fillText('ભાર',128,136)});const wm=M({map:kg,roughness:.45,metalness:.3}),WT=[];for(let i=0;i<5;i++){const m=add(sc,B(1.35,1.35,1.35),wm,-3.6+i*1.8,20,0);WT.push({m,x:-3.6+i*1.8,t:.5+i*.5})}
// debris, dust
const DB=[];for(let i=0;i<150;i++){const s=.06+rn()*.26,m=add(sc,B(s,s*(.5+rn()),s*(.6+rn())),i%3?conc:stone2,0,-5,0);DB.push({m,x:(rn()-.5)*14,z:-2.2+rn()*5,t:.1+rn()*.8,vx:(rn()-.5)*2.4,vz:(rn()-.5)*2.4,a:rn()*9,y:AH+rn()*1.2})}
const pf=cv(128,128,c=>{const g=c.createRadialGradient(64,64,4,64,64,64);g.addColorStop(0,'rgba(222,208,184,.75)');g.addColorStop(.5,'rgba(214,198,172,.32)');g.addColorStop(1,'rgba(210,194,168,0)');c.fillStyle=g;c.fillRect(0,0,128,128)});const DU=[];for(let i=0;i<110;i++){const s=new T.Sprite(new T.SpriteMaterial({map:pf,transparent:true,depthWrite:false,opacity:0,rotation:rn()*6}));sc.add(s);DU.push({s,x:(rn()-.5)*13,z:-2.5+rn()*6,t:rn()*.5,vx:(rn()-.5)*3,vz:(rn()-.5)*3,vy:.5+rn()*1.7,k:1.4+rn()*2.4})}
const sun=new T.DirectionalLight(0xfff0d6,3.4);sun.position.set(-20,34,24);sun.castShadow=true;sun.shadow.mapSize.set(3072,3072);Object.assign(sun.shadow.camera,{left:-26,right:26,top:26,bottom:-26,near:1,far:110});sun.shadow.normalBias=.04;sc.add(sun);sc.add(new T.HemisphereLight(0xcfe4ff,0xb59a72,1.35));const inn=new T.PointLight(0xffe6c0,60,30,1.6);inn.position.set(0,5,2);sc.add(inn);
function collapse(u){const G=9.8,hit=Math.sqrt(2*(AH-.5)/G);
 for(const t of TR){t.g.position.set(0,AH,t.z);t.g.rotation.set(0,0,0);t.g.scale.set(1,1,1);if(!t.f)continue;let q=u-t.d;if(q<=0){if(u>-.9){const j=cl((u+.9)/.9);t.g.position.y=AH-.16*j+.03*Math.sin(u*70)*j}continue}const e=cl(q/hit);let y=AH-.16-.5*G*Math.min(q,hit)**2;if(q>hit){const b=q-hit;y+=.5*Math.abs(Math.sin(b*9))*Math.exp(-b*6)}t.g.position.y=Math.max(y,.55);t.g.rotation.set(t.rx*es(q/hit),t.ry*e,t.rz*e*1.0)}
 for(const d of DB){const q=u-d.t;if(q<=0){d.m.position.y=-5;continue}const h=Math.sqrt(2*d.y/G),r=Math.min(q,h+.25);d.m.position.set(d.x+d.vx*r,Math.max(.16,d.y-.5*G*q*q),d.z+d.vz*r);d.m.rotation.set(d.a*r*2,d.a*r,d.a)}
 for(const d of DU){const q=u-hit-.05-d.t;const m=d.s.material;if(q<=0){m.opacity=0;continue}const r=1-Math.exp(-q*1.5);d.s.position.set(d.x+d.vx*r*1.4,.5+d.vy*r*2,d.z+d.vz*r*1.4);const k=d.k*(.6+r*2.1);d.s.scale.set(k,k,1);m.opacity=Math.min(1,q*7)*.46*Math.exp(-q*.55)}
 return Math.max(0,1-Math.abs(u-hit-.25)/.55)}
function frame(sh,t){let k=0;rib.visible=sh=='ext';front.visible=true;for(const w of WT)w.m.visible=sh=='load';
 if(sh=='ext'){collapse(-9);const p=es(t/8);cam.fov=40;cam.position.set(-13+11*p,5.2-1.6*p,34-9*p);cam.lookAt(0,4.6-.6*p,0)}
 else if(sh=='fall'){k=collapse(t-.9);front.visible=true;const p=es(t/6);cam.fov=62;cam.position.set(-5.6+1.6*p,2.6+.5*p,5.2);cam.lookAt(1.2,5.2-2.8*es((t-1.1)/1.0),-3)}
 else if(sh=='top'){k=collapse(t-.7);const p=t/6;cam.fov=42;cam.position.set(15-3*p,21-1.5*p,23-3*p);cam.lookAt(0,5.2,.2)}
 else{const c=3.6;k=collapse(t-c);const p=t/6;cam.fov=46;cam.position.set(-9+5*p,15.5-1.2*p,20-2.5*p);cam.lookAt(0,7.6,0);
  let n=0;for(const w of WT){const q=t-w.t;const y0=AH+2.12-Math.abs(w.x)*.11;let y=q<0?30:Math.max(y0,y0+9-.5*30*q*q);if(q>=0)n+=cl((q-.75)*4);if(t>c){const u=Math.max(0,t-c-.0);y=Math.max(1.4,y0-.2-4.9*u*u)}w.m.position.set(w.x,y-(t<=c?.034*n*cl(1-Math.abs(w.x)/9)*1.3:0),0);w.m.rotation.z=t>c?(w.x*.12)*cl((t-c)*1.2):0}
  if(t<=c)for(const g of TR)if(g.f){g.g.position.y=AH-.05*n;g.g.scale.y=1-.012*n}}
 cam.position.x+=k*.16*Math.sin(t*61);cam.position.y+=k*.13*Math.sin(t*73+1);cam.updateProjectionMatrix();R.render(sc,cam);return R.domElement.toDataURL('image/jpeg',.94)}
window.frame=frame;const f=new FontFace('G','url(NotoGuj900.ttf)');await f.load();document.fonts.add(f);
sg.fillStyle='#f1dcb4';sg.fillRect(0,0,1024,100);sg.fillStyle='#8c1a12';sg.font='900 70px G';sg.fillText('શ્રીકૃષ્ણ મ્યુઝિયમ',512,54);kc.fillStyle='#26282e';kc.fillRect(28,28,200,200);kc.fillStyle='#fff';kc.font='900 88px G';kc.fillText('ભાર',128,136);sc.traverse(o=>{if(o.material&&o.material.map)o.material.map.needsUpdate=true});window.ready=1;
