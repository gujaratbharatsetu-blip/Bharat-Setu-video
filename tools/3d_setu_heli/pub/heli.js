import * as T from './three.module.js';import{B,tex,INK,nid,rnd}from'./kit.js';import{person,cap,ell}from'./big.js';
const RED='#e2483b',WH='#f4f2ee',DK='#35313f',ST='#8d8799',YE='#ffd84f',GL='#4f6fa8';
const V=(...a)=>new T.Vector3(...a),M=()=>new T.Matrix4();
export function heli(){const g=new T.Group(),b=new B(),i=nid();
 ell(b,[0,1.75,0],[1.3,1.25,2.15],RED,i);ell(b,[0,1.95,.95],[1.14,.9,1.36],GL,nid());
 b.box(0,1.95,2.28,.07,1.2,.05,WH,nid());
 for(const s of[-1,1]){ell(b,[s*1.24,1.85,-.45],[.09,.46,.55],GL,nid());b.box(s*1.3,1.2,-.1,.05,.14,2.6,WH,nid())}
 cap(b,[0,2.05,-1.5],[0,2.3,-6.4],.52,.17,RED,i);
 b.prismX([[-6.0,2.3],[-6.9,3.9],[-7.3,3.9],[-6.8,2.1]],-.07,.07,WH,nid());
 b.prismX([[-6.2,2.2],[-6.8,1.4],[-7.1,1.4],[-6.8,2.2]],-.05,.05,WH,nid());
 b.box(0,2.3,-5.2,2.0,.08,.42,WH,nid());
 ell(b,[0,2.95,-.25],[.66,.34,1.05],WH,nid());b.cyl(0,3.33,-.2,.13,.13,.7,ST,nid());
 for(const s of[-1,1]){cap(b,[s*1.2,.12,2.2],[s*1.2,.12,-1.7],.11,.11,DK,i+3);cap(b,[s*1.2,.12,2.2],[s*1.2,.4,2.62],.11,.09,DK,i+3);for(const z of[1.1,-.8])cap(b,[s*.7,.9,z],[s*1.2,.14,z],.08,.08,ST,i+4)}
 g.add(b.mesh());
 const nt=tex(1024,192,(x,w,h)=>{x.fillStyle='#f4f2ee';x.fillRect(0,0,w,h);x.fillStyle='#d9231c';x.font='800 130px An';x.textAlign='center';x.textBaseline='middle';x.fillText('ભારત સેતુ',w/2,h/2+8)});
 for(const s of[-1,1]){const p=new T.PlaneGeometry(2.1,.42);const n=new B();n.geo(p,M().makeRotationY(s*Math.PI/2).setPosition(s*1.34,1.42,-.25),'#fff',nid());g.add(n.mesh(nt))}
 // main rotor
 const rot=new T.Group();rot.position.set(0,3.72,-.2);const h=new B(),hi=nid();h.cyl(0,0,0,.3,.3,.2,DK,hi);h.cyl(0,.16,0,.14,.14,.14,YE,nid());rot.add(h.mesh());const blades=[];
 for(let k=0;k<4;k++){const a=new T.Group();a.rotation.y=k*Math.PI/2;const bl=new T.Group(),bb=new B(),j=nid();bb.box(2.85,0,0,4.9,.07,.46,'#45404f',j);bb.box(5.0,0,0,.6,.09,.48,YE,j,1);bl.add(bb.mesh());a.add(bl);rot.add(a);blades.push(bl)}
 g.add(rot);
 const tr=new T.Group();tr.position.set(.27,2.3,-6.75);const t=new B(),ti=nid();t.cyl(0,0,0,.11,.11,.2,DK,ti,0,'x');for(let k=0;k<3;k++){const m=M().makeRotationX(k*2.094).multiply(M().makeTranslation(0,.55,0));t.geo(new T.BoxGeometry(.05,1.05,.17),m,'#45404f',ti,1)}tr.add(t.mesh());g.add(tr);
 return{g,rot,tr,blades}}
export function foil(){const g=new T.Group(),b=new B(),i=nid();const pr=[];for(let k=0;k<=20;k++){const u=k/20,a=u*Math.PI*2;pr.push([Math.cos(a)*3,Math.sin(a)*(Math.sin(a)>0?.55:.22)*(.55+.45*(Math.cos(a)+1)/2)])}
 b.prismX(pr,-.6,.6,RED,i);const m=b.mesh();g.add(m);const h=new B();h.cyl(0,0,0,.14,.14,1.5,YE,nid(),0,'x');g.add(h.mesh());return{g,blade:m}}
export function gearbox(){const g=new T.Group(),b=new B(),i=nid();b.box(0,-.15,0,11,.3,5,'#6d667c',i);b.box(-3,1.1,0,2.4,2.0,2.2,ST,nid());for(let k=0;k<4;k++)b.cyl(-3.75+k*.5,2.3,0,.2,.2,.45,DK,nid());g.add(b.mesh());
 const disc=(col)=>{const d=new T.Group(),m=new B(),j=nid();m.cyl(0,0,0,1.0,1.0,.34,col,j,0,'x',40);for(let k=0;k<6;k++){const a=k*Math.PI/3;m.box(0,Math.cos(a)*.6,Math.sin(a)*.6,.4,.26,.26,WH,j,1)}d.add(m.mesh());return d};
 const sh=(x0,x1)=>{const m=new B();m.cyl((x0+x1)/2,1.2,0,.16,.16,x1-x0,DK,nid(),0,'x');g.add(m.mesh())};sh(-1.8,-.75);
 const eng=disc('#3f78b8');eng.position.set(-.55,1.2,0);g.add(eng);const rd=disc(RED);rd.position.set(-.18,1.2,0);g.add(rd);sh(.1,1.9);
 const c=new B();c.box(2.3,1.2,0,.9,1.1,1.1,ST,nid());c.cyl(2.3,2.7,0,.15,.15,2.0,DK,nid());g.add(c.mesh());
 const top=new T.Group();top.position.set(2.3,3.75,0);const t=new B(),ti=nid();t.cyl(0,0,0,.28,.28,.2,DK,ti);for(let k=0;k<4;k++){const m=M().makeRotationY(k*Math.PI/2).multiply(M().makeTranslation(1.4,0,0));t.geo(new T.BoxGeometry(2.6,.07,.34),m,'#45404f',nid())}top.add(t.mesh());g.add(top);
 return{g,eng,rd,top}}
export function bicycle(){const g=new T.Group(),b=new B(),i=nid();b.box(0,-.2,0,30,.4,10,'#8a7d6e',i);const R=1.0;
 const P={r:[-1.6,1.05,0],f:[1.6,1.05,0],c:[-.15,1.0,0],s:[-.55,2.2,0],h:[1.05,2.25,0]};
 for(const[a,c]of[['r','c'],['r','s'],['c','s'],['c','h'],['s','h'],['h','f']])cap(b,P[a],P[c],.075,.075,RED,i+3);
 cap(b,P.s,[-.62,2.42,0],.05,.05,DK,i+4);ell(b,[-.66,2.48,0],[.36,.09,.16],DK,i+5);cap(b,P.h,[1.0,2.7,0],.05,.05,DK,i+4);cap(b,[1.0,2.7,-.45],[1.0,2.7,.45],.05,.05,DK,i+4);g.add(b.mesh());
 const wheel=x=>{const w=new T.Group(),m=new B(),j=nid();m.geo(new T.TorusGeometry(R,.09,10,48),null,DK,j);for(let k=0;k<8;k++){const a=k*Math.PI/4;cap(m,[0,0,0],[Math.cos(a)*R,Math.sin(a)*R,0],.02,.02,k?ST:YE,j+1)}ell(m,[0,0,0],[.14,.14,.14],YE,j+2);w.add(m.mesh());w.position.set(x,1.05,0);g.add(w);return w};
 const rw=wheel(-1.6),fw=wheel(1.6);const pd=new T.Group(),m=new B(),j=nid();m.geo(new T.TorusGeometry(.32,.05,8,28),null,ST,j);cap(m,[-.55,0,.18],[.55,0,.18],.05,.05,DK,j+1);for(const s of[-1,1])m.box(s*.62,0,.28,.3,.1,.24,YE,j+2);pd.add(m.mesh());pd.position.set(...P.c);g.add(pd);
 return{g,rw,fw,pd}}
export function windmill(){const g=new T.Group(),b=new B(),i=nid();b.box(0,-.3,0,60,.6,60,'#9aa06a',i);b.cyl(0,4,0,.55,.25,8,WH,nid());ell(b,[0,8.2,.2],[.42,.42,.8],WH,nid());g.add(b.mesh());
 const r=new T.Group();r.position.set(0,8.2,1.0);const m=new B(),j=nid();ell(m,[0,0,0],[.3,.3,.35],RED,j);for(let k=0;k<3;k++){const q=M().makeRotationZ(k*2.094);m.geo(new T.BoxGeometry(.42,3.9,.1),q.multiply(M().makeTranslation(0,2.1,0)),WH,nid())}r.add(m.mesh());g.add(r);return{g,r}}
export function office(){const g=new T.Group(),b=new B(),i=nid();b.box(0,-.2,0,14,.4,9,'#b9a58a',i);b.box(0,2.8,-3,14,6,.3,'#cfe0cf',nid());
 b.box(0,1.0,.6,4.6,.16,1.8,'#8d6a55',nid());for(const x of[-2.1,2.1])for(const z of[-.1,1.3])b.cyl(x,.5,z,.09,.09,1,'#8d6a55',nid());
 for(const[x,n]of[[-1.6,9],[1.5,13],[3.3,7],[-3.4,11]]){const base=Math.abs(x)<2.2?1.1:0;for(let k=0;k<n;k++)b.box(x+(rnd()-.5)*.16,base+.05+k*.12,.55+(rnd()-.5)*.16,.95,.1,.72,['#f4e7c5','#e8a15f','#f4f2ee','#d86f8d'][k%4],nid())}
 b.box(0,2.0,-.9,1.1,1.4,.18,'#6d667c',nid());g.add(b.mesh());
 const man=person({shirt:'#f4f1f2',pant:'#35313f',tie:1,pose:'stand'});man.scale.setScalar(1.35);man.position.set(0,.2,-.35);g.add(man);return{g,man}}
export function cockpit(){const g=new T.Group(),b=new B(),i=nid();b.box(0,-.1,0,7,.2,5,'#6d667c',i);b.box(0,2.6,-1.6,7,5.4,.2,GL,nid());for(const x of[-1.7,1.7])b.box(x,2.6,-1.45,.18,5.4,.12,RED,nid());b.box(0,.55,.0,1.0,.3,.9,'#345f96',nid());b.box(0,1.25,-.5,1.0,1.7,.24,'#3f78b8',nid());b.box(0,.6,1.35,3.6,1.2,.3,DK,nid());
 for(const x of[-1.2,-.6,.6,1.2]){b.cyl(x,.9,1.52,.2,.2,.05,WH,nid(),0,'z')}g.add(b.mesh());
 const p=person({shirt:'#f2bf3f',pant:'#35313f',pose:'point',cap:1});p.scale.setScalar(1.35);p.position.set(0,-.05,0);g.add(p);
 const l=new B();cap(l,[.95,.2,.5],[1.1,1.75,.55],.07,.07,DK,nid());ell(l,[1.1,1.82,.55],[.13,.13,.13],RED,nid());g.add(l.mesh());return{g,p}}
