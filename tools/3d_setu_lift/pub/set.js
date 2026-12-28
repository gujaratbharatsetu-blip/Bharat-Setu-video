import * as T from './three.module.js';
export const V=(x,y,z)=>new T.Vector3(x,y,z),ss=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)},lerp=(a,b,u)=>a+(b-a)*u,rng=s=>()=>(s=(s*16807)%2147483647)/2147483647;
export const FH=3.2,TOP=12*FH+1.9;
export function merge(gs){const g=new T.BufferGeometry();let n=0,m=0;gs=gs.map(q=>{if(!q.index){const c=q.attributes.position.count;q.setIndex([...Array(c).keys()])}return q});for(const q of gs){n+=q.attributes.position.count;m+=q.index.count}
 const P=new Float32Array(n*3),N=new Float32Array(n*3),C=new Float32Array(n*3),U=new Float32Array(n*2),I=new Uint32Array(m);let a=0,b=0;for(const q of gs){P.set(q.attributes.position.array,a*3);N.set(q.attributes.normal.array,a*3);if(q.attributes.uv)U.set(q.attributes.uv.array,a*2);C.set(q.attributes.color.array,a*3);for(let i=0;i<q.index.count;i++)I[b+i]=q.index.getX(i)+a;a+=q.attributes.position.count;b+=q.index.count}
 g.setAttribute('position',new T.BufferAttribute(P,3));g.setAttribute('normal',new T.BufferAttribute(N,3));g.setAttribute('color',new T.BufferAttribute(C,3));g.setAttribute('uv',new T.BufferAttribute(U,2));g.setIndex(new T.BufferAttribute(I,1));return g}
export const paint=(g,c)=>{const k=new T.Color(c),n=g.attributes.position.count,a=new Float32Array(n*3);for(let i=0;i<n;i++){a[i*3]=k.r;a[i*3+1]=k.g;a[i*3+2]=k.b}g.setAttribute('color',new T.BufferAttribute(a,3));return g};
export const box=(w,h,d,x,y,z,c)=>paint(new T.BoxGeometry(w,h,d).translate(x,y,z),c);
export function rbox(w,h,d,x,y,z,c,r=.02){const s=new T.Shape(),a=w/2-r,b=h/2-r;s.absarc(a,b,r,0,1.5708);s.absarc(-a,b,r,1.5708,3.1416);s.absarc(-a,-b,r,3.1416,4.7124);s.absarc(a,-b,r,4.7124,6.2832);const g=new T.ExtrudeGeometry(s,{depth:d-r*1.2,bevelThickness:r*.6,bevelSize:r*.6,bevelOffset:-r*.6,bevelSegments:2,curveSegments:4});g.translate(x,y,z-d/2+r*.6);return paint(g,c)}
export const cyl=(a,b,h,x,y,z,c,ax='y',n=24)=>{const g=new T.CylinderGeometry(a,b,h,n);if(ax=='x')g.rotateZ(Math.PI/2);if(ax=='z')g.rotateX(Math.PI/2);return paint(g.translate(x,y,z),c)};
export const tor=(R,r,x,y,z,c,n=64)=>paint(new T.TorusGeometry(R,r,12,n).translate(x,y,z),c);
export function ctex(w,h,f,rep){const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;if(rep){t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(...rep)}return t}
const noise=(x,w,h,n,a,r)=>{for(let i=0;i<n;i++){const s=2+r()*r()*60;x.globalAlpha=a*r();x.fillStyle=r()>.5?'#fff':'#000';x.beginPath();x.ellipse(r()*w,r()*h,s,s*(.4+r()*1.5),r()*3,0,7);x.fill()}x.globalAlpha=1};
export const concrete=(col,rep,sd=5)=>ctex(512,512,(x,w,h)=>{const r=rng(sd);x.fillStyle=col;x.fillRect(0,0,w,h);noise(x,w,h,900,.05,r);x.globalAlpha=.20;x.strokeStyle='#000';x.lineWidth=2;for(const y of[2,256])x.strokeRect(-4,y,520,256);x.fillStyle='#000';for(const a of[60,452])for(const b of[60,196,316,452]){x.beginPath();x.arc(a,b,5,0,7);x.fill()}for(let i=0;i<26;i++){x.globalAlpha=.05+.07*r();const a=r()*w;x.fillRect(a,r()*h*.6,1+r()*7,60+r()*300)}},rep);
export function build(){
 const steel=(o={})=>new T.MeshStandardMaterial({vertexColors:true,metalness:.92,roughness:.3,...o}),mat=(o={})=>new T.MeshStandardMaterial({vertexColors:true,roughness:.7,...o});
 const M={steel:steel(),dull:steel({roughness:.5,metalness:.75}),paint:mat({roughness:.35}),matte:mat({roughness:.85}),rope:steel({roughness:.38,metalness:.85}),wood:mat({roughness:.5})};
 const w=new T.Group(),add=(p,g,m,cs=true)=>{const o=new T.Mesh(g,m);o.castShadow=cs;o.receiveShadow=true;p.add(o);return o};
 // shaft
 const H=TOP+3.2+2.2,wallM=new T.MeshStandardMaterial({map:concrete('#7d8590',[1.4,14]),roughness:.9}),sideM=new T.MeshStandardMaterial({map:concrete('#69717d',[1.2,14],9),roughness:.9});
 const bw=add(w,new T.PlaneGeometry(2.7,H).translate(0,H/2-2.2,-1.4),wallM);bw.castShadow=false;for(const s of[-1,1]){const o=add(w,new T.PlaneGeometry(2.6,H).rotateY(-s*Math.PI/2).translate(s*1.35,H/2-2.2,-.1),sideM);o.castShadow=false}
 // building: slabs, side rooms
 const B=[],Wn=[],R=rng(11),cols=['#d9a066','#5f8fa8','#b8705c','#7fa27a','#c9b28a','#8c7aa8'],furn=[];
 for(let n=0;n<12;n++){const y=n*FH;for(const s of[-1,1]){B.push(box(5.2,.26,2.9,s*3.98,y-.13,-.05,'#aab0b8'),box(.16,FH,2.9,s*1.44,y+FH/2-.26,-.05,'#9aa1ab'),box(.2,FH,2.9,s*6.5,y+FH/2-.26,-.05,'#b9bec5'));const c=cols[(R()*6)|0];B.push(box(5,FH-.26,.06,s*3.98,y+FH/2-.13,-1.45,c));
   const x0=s*(3+R()*.6);const k=(R()*4)|0,F=(...a)=>furn.push(rbox(...a));
   if(k==0){F(1.9,.42,.8,x0+s*.8,y+.3,-.7,'#c2453a',.08);F(1.9,.6,.22,x0+s*.8,y+.75,-1.05,'#b03a31',.08);F(.9,.06,.5,x0+s*.7,y+.42,.35,'#6b4a30');furn.push(cyl(.03,.03,1.5,x0-s*.7,y+.75,-1,'#ddd'),cyl(.14,.24,.3,x0-s*.7,y+1.6,-1,'#ffe9b8'))}
   if(k==1){F(2,.5,1.5,x0+s*.9,y+.28,-.5,'#e9e4da',.1);F(2,.9,.1,x0+s*.9,y+.6,-1.32,'#6b4a30');F(.5,.16,.4,x0+s*.4,y+.6,-.9,'#7fb0d8',.06);F(.5,.16,.4,x0+s*1.3,y+.6,-.9,'#7fb0d8',.06)}
   if(k==2){F(1.5,.08,.9,x0+s*.8,y+.78,-.4,'#7a5234');for(const a of[-.6,.6])furn.push(cyl(.04,.04,.75,x0+s*.8+a,y+.38,-.4,'#533520'));F(.45,.9,.45,x0-s*.45,y+.45,-.4,'#d99a3a',.05);F(.45,.9,.45,x0+s*2,y+.45,-.4,'#d99a3a',.05);F(.7,1.8,.6,s*5.9,y+.9,-1,'#cfd6dc',.05)}
   if(k==3){F(1.6,1.9,.35,x0+s*.6,y+.95,-1.2,'#6b4a30');for(let i=0;i<14;i++)F(.07+R()*.05,.3+R()*.12,.2,x0+s*.6-.6+(i%7)*.18,y+.55+(i>6?.62:0),-1,['#c33','#38a','#fa3','#4a7','#eee'][(R()*5)|0],.01);F(.8,.8,.8,x0+s*2.1,y+.4,-.4,'#3f8f84',.12)}
   Wn.push(box(1.1,1.2,.04,s*5.2,y+1.7,-1.40,R()>.4?'#ffe2a8':'#24344f'));Wn.push(box(1.2,.05,.25,x0+s*.8,y+FH-.31,-.2,'#fff2d2'))}
  }
 for(const s of[-1,1])B.push(box(5.3,.4,3,s*3.98,12*FH,-.05,'#9aa1ab'));B.push(box(13.4,.3,3,0,TOP+3.05,-.05,'#aab0b8'));for(const s of[-1,1])B.push(box(.3,3.4,3,s*3.2,TOP+1.2,-.05,'#9aa1ab'));
 add(w,merge(B),M.matte);add(w,merge(furn),M.wood);const winM=new T.MeshBasicMaterial({vertexColors:true});winM.color.setScalar(1.3);add(w,merge(Wn),winM,false);
 // machine room back wall
 {const o=add(w,new T.PlaneGeometry(6.2,3.2).translate(0,TOP+1.4,-1.38),new T.MeshStandardMaterial({map:concrete('#8a7f70',[2,1],3),roughness:.9}));o.castShadow=false}
 // lamps + floor numbers
 const L=[];for(let n=0;n<12;n++){L.push(box(.5,.07,.05,0,n*FH+2.95,-1.37,'#ffd9a0'));const t=ctex(256,256,x=>{x.font='800 condensed 200px An';x.textAlign='center';x.fillStyle='#ffd21f';x.fillText(n||'G',128,200)});const o=add(w,new T.PlaneGeometry(.95,.95).translate(-.72,n*FH+1.75,-1.38),new T.MeshStandardMaterial({map:t,transparent:true,roughness:.8,polygonOffset:true,polygonOffsetFactor:-1}));o.castShadow=false}
 const lampM=new T.MeshBasicMaterial({vertexColors:true});lampM.color.setScalar(3);add(w,merge(L),lampM,false);
 // rails: T section
 const RL=[];for(const s of[-1,1]){RL.push(box(.03,H-1,.13,s*1.31,H/2-2,0,'#aeb6bf'),box(.15,H-1,.034,s*1.235,H/2-2,0,'#dfe5ea'));for(let n=0;n<25;n++)RL.push(box(.05,.12,.3,s*1.325,n*FH/2+.8,0,'#59616b'))}for(const s of[-1,1])RL.push(box(.05,H-1,.05,s*.62,H/2-2,-1.3,'#8f979f'));add(w,merge(RL),M.steel);
 // pit buffers
 {const p=[];for(const s of[-.45,.45]){p.push(cyl(.1,.1,.5,s,-1.9,0,'#444'));for(let i=0;i<9;i++)p.push(paint(new T.TorusGeometry(.14,.025,8,24).rotateX(Math.PI/2).translate(s,-1.6+i*.07,0),'#e0a020'));p.push(cyl(.18,.18,.05,s,-.95,0,'#c22'))}add(w,merge(p),M.paint)}
 // machine: sheave + motor
 const mc=new T.Group();mc.position.set(0,TOP+1,0);w.add(mc);const sh=new T.Group();mc.add(sh);{const p=[tor(.62,.05,0,0,.33,'#d8dde2'),tor(.62,.05,0,0,-.33,'#d8dde2'),cyl(.6,.6,.66,0,0,0,'#9aa2ab','z',64),cyl(.12,.12,1.1,0,0,0,'#e8ecef','z')];for(let i=0;i<6;i++)p.push(box(.09,1.0,.74,0,0,0,'#c8372d').rotateZ(i*Math.PI/6));add(sh,merge(p),M.steel)}
 {const p=[rbox(1.5,.9,.8,1.55,.05,-.55,'#1f5fa8',.1),cyl(.42,.42,1.1,1.6,.08,.05,'#2b76c8','x',40)];for(let i=0;i<9;i++)p.push(paint(new T.TorusGeometry(.43,.02,8,40).rotateY(Math.PI/2).translate(1.15+i*.11,.08,.05),'#1a4f8c'));p.push(rbox(3.6,.22,1.4,.6,-.78,0,'#e8b32a',.03));add(mc,merge(p),M.paint)}
 // governor
 const gv=new T.Group();gv.position.set(-1.72,TOP+.75,.55);w.add(gv);const gw=new T.Group();gv.add(gw);{const p=[tor(.42,.045,0,0,.05,'#e6b030',80),tor(.42,.045,0,0,-.05,'#e6b030',80),cyl(.06,.06,.4,0,0,0,'#eef','z')];for(let i=0;i<5;i++){const g=box(.07,.4,.06,0,.2,0,'#d9a020');g.rotateZ(i*1.2566);p.push(g)}add(gw,merge(p),M.steel)}
 const fw=[0,1].map(i=>{const g=new T.Group(),a=i*Math.PI;g.position.set(Math.cos(a)*.17,Math.sin(a)*.17,.13);g.userData.a=a;gw.add(g);add(g,merge([rbox(.13,.36,.09,.03,.14,0,'#e0241c',.05),cyl(.035,.035,.13,0,0,0,'#fff','z')]),M.paint);return g});
 {const p=[rbox(.12,1.2,.1,-.5,-.35,-.22,'#2a6f52',.02),rbox(.12,1.2,.1,.5,-.35,-.22,'#2a6f52',.02),rbox(1.3,.12,.7,0,-.95,-.1,'#2a6f52',.02),rbox(1.12,.1,.1,0,0,-.22,'#2a6f52',.02)];add(gv,merge(p),M.paint)}
 const jw=[-1,1].map(s=>{const g=new T.Group();gv.add(g);add(g,merge([rbox(.2,.2,.2,s*.13,0,0,'#e0241c',.03),box(.03,.18,.16,s*.02,0,0,'#eee'),rbox(.4,.07,.08,s*.38,0,0,'#444',.02)]),M.paint);g.position.set(-.42,-.6,0);return g});
 // car
 const car=new T.Group();w.add(car);{const p=[],q=[],st='#c9d0d6';
  for(const s of[-1,1]){p.push(rbox(.09,2.95,.2,s*1.07,1.22,-.1,'#b9c0c8',.015));p.push(box(.03,2.3,1.7,s*.98,1.2,-.08,st))}
  p.push(rbox(2.24,.2,.24,0,2.78,0,'#e8b32a',.02),rbox(2.24,.16,1.5,0,-.13,-.08,'#6d757e',.02));car.userData.frame=add(car,merge(p),M.dull);
  q.push(box(1.96,2.3,.03,0,1.2,-.92,'#e9dcc4'));for(let i=0;i<5;i++)q.push(box(.03,2.2,.02,-.78+i*.39,1.2,-.90,'#b58a55'));for(const y of[.95])for(const s of[-1,1])q.push(cyl(.022,.022,1.5,s*.93,y,-.1,'#fff','z'));q.push(cyl(.022,.022,1.8,0,.95,-.87,'#fff','x'));q.push(box(1.96,.05,1.7,0,2.36,-.08,'#dfe3e6'));add(car,merge(q),new T.MeshStandardMaterial({vertexColors:true,roughness:.35,metalness:.25}));
  add(car,new T.PlaneGeometry(1.94,1.7).rotateX(-Math.PI/2).translate(0,-.04,-.08),new T.MeshStandardMaterial({map:ctex(256,256,x=>{for(let i=0;i<8;i++)for(let j=0;j<8;j++){x.fillStyle=(i+j)%2?'#efe7d6':'#8a3b2f';x.fillRect(i*32,j*32,32,32)}}),roughness:.25}));}
 const clM=new T.MeshBasicMaterial({color:0xfff0d0});car.userData.lamp=clM;for(const x of[-.5,.5])add(car,new T.BoxGeometry(.5,.03,.9).translate(x,2.32,-.1),clM,false);
 // display + rope sockets
 {const p=[];for(let i=0;i<6;i++)p.push(cyl(.035,.05,.2,-.3+i*.12,2.96,0,'#d8dde2'),cyl(.05,.05,.05,-.3+i*.12,2.9,0,'#555'));add(car,merge(p),M.steel)}
 // safety gear under the car
 const wd=[];for(const s of[-1,1]){const g=new T.Group();g.position.set(s*1.2,-.42,0);car.add(g);add(g,merge([rbox(.36,.50,.07,-s*.02,0,-.23,'#3d6fb0',.02),rbox(.36,.06,.50,-s*.02,.25,-.02,'#4a80c8',.015),rbox(.36,.05,.50,-s*.02,-.25,-.02,'#35619a',.015)]),M.paint);for(const z of[-1,1]){const o=add(g,merge([rbox(.17,.32,.07,s*.05,0,0,'#e0241c',.012),box(.15,.30,.012,s*.05,0,-z*.04,'#f2f2f2')]),M.paint);o.userData.z=z;wd.push(o)}}
 // counterweight
 const cw=new T.Group();w.add(cw);{const p=[box(1.15,.1,.2,0,1.6,-1.16,'#333'),box(1.15,.1,.2,0,-.05,-1.16,'#333')];for(const s of[-1,1])p.push(box(.07,1.7,.2,s*.56,.78,-1.16,'#333'));for(let i=0;i<9;i++)p.push(rbox(1.04,.155,.2,0,.1+i*.165,-1.16,i%2?'#5d646c':'#6a727b',.01));add(cw,merge(p),M.paint)}
 return{w,car,cw,sh,gw,gv,fw,jw,wd,M,lampM,winM}}
export function env(R){const s=new T.Scene();s.background=new T.Color(0x141a24);const b=(w,h,d,x,y,z,c,k)=>{const m=new T.Mesh(new T.BoxGeometry(w,h,d),new T.MeshBasicMaterial());m.material.color.set(c).multiplyScalar(k);m.position.set(x,y,z);s.add(m)};b(6,3,.1,-6,5,6,'#ffe2ba',7);b(3,8,.1,8,2,5,'#a9ccff',4);b(10,.1,10,0,9,0,'#cfe0ff',2);b(.1,6,3,-9,1,-3,'#ff9a4a',4);b(20,.1,20,0,-6,0,'#5a4a3a',1);b(1,10,.1,3,2,9,'#ffffff',6);return new T.PMREMGenerator(R).fromScene(s,.02).texture}
// characters
export async function chars(){const man=await(await fetch('ch.json')).json(),bin=await(await fetch('ch.bin')).arrayBuffer(),mats={},G={};for(const k in man){const g=new T.Group();for(const m of man[k]){const q=new T.BufferGeometry();q.setAttribute('position',new T.BufferAttribute(new Float32Array(bin,m.v,m.n*3),3));q.setAttribute('normal',new T.BufferAttribute(new Float32Array(bin,m.nn,m.n*3),3));const c8=new Uint8Array(bin,m.c,m.n*3),c=new Float32Array(m.n*3);for(let i=0;i<c.length;i++)c[i]=(c8[i]/255)**2;q.setAttribute('color',new T.BufferAttribute(c,3));q.setIndex(new T.BufferAttribute(new Uint32Array(bin,m.i,m.t*3),1));
  const skin=/^sk/.test(m.m),hair=/hair/.test(m.m);const mt=mats[m.m]??=new T.MeshPhysicalMaterial({vertexColors:true,roughness:m.m=='eye'?.05:skin?.5:m.r,clearcoat:m.co,clearcoatRoughness:.15,side:hair||m.m=='shoe'?T.DoubleSide:T.FrontSide,envMapIntensity:hair?.35:.7});if(skin){mt.sheen=.5;mt.sheenColor=new T.Color(.9,.3,.15);mt.sheenRoughness=.5}
  const o=new T.Mesh(q,mt);o.castShadow=!hair;o.receiveShadow=true;o.frustumCulled=false;g.add(o)}G[k]=g}
 const man_=(h,b)=>{const r=new T.Group();r.scale.setScalar(.205);const H={},B={},hd=new T.Group();r.add(hd);const bd=new T.Group();r.add(bd);bd.position.y=.30;for(const k of h){H[k]=G[k];hd.add(G[k])}for(const k of b){B[k]=G[k];bd.add(G[k])}
  return{r,hd,bd,set(hk,bk){for(const k of h)H[k].visible=k==hk;for(const k of b)B[k].visible=k==bk}}};
 return{t:man_(['tH0','tH1','tH2'],['tB0','tB1','tB2']),b:man_(['bH0','bH1'],['bB0','bB1','bB2']),hand:G.hand}}
