// 3D characters: every body part is a real 3D shape, moved by pose() each frame
import * as T from './three.js';
const V=(x,y,z)=>new T.Vector3(x,y,z), C=Math.cos, S=Math.sin, PI=Math.PI;
export const cl=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)), mix=(a,b,k)=>a+(b-a)*k, ease=p=>{p=cl(p);return p*p*(3-2*p)};
const mats={};
export function mat(c,o={}){const k=c+JSON.stringify(o);return mats[k]||(mats[k]=new T.MeshStandardMaterial({color:c,roughness:.78,metalness:0,...o}))}
export function mesh(g,m,x=0,y=0,z=0){const o=new T.Mesh(g,typeof m=='string'?mat(m):m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;return o}
export const ball=(r,m,x,y,z,sx=1,sy=1,sz=1)=>{const o=mesh(new T.SphereGeometry(r,28,20),m,x,y,z);o.scale.set(sx,sy,sz);return o};
export const box=(w,h,d,m,x=0,y=0,z=0)=>mesh(new T.BoxGeometry(w,h,d),m,x,y,z);
export const cyl=(a,b,h,m,x=0,y=0,z=0,n=24)=>mesh(new T.CylinderGeometry(a,b,h,n),m,x,y,z);
export const lathe=(p,m,n=36)=>mesh(new T.LatheGeometry(p.map(a=>new T.Vector2(a[0],a[1])),n),m);
// tube with changing thickness: hair locks, moustache, cloth edges
export function sweep(pts,rad,m,seg=26,rs=10,flat=1){
  const c=new T.CatmullRomCurve3(pts.map(p=>V(...p))),f=c.computeFrenetFrames(seg,false),pos=[],idx=[];
  const R=u=>{if(typeof rad=='number')return rad;const k=u*(rad.length-1),i=Math.min(rad.length-2,k|0);return mix(rad[i],rad[i+1],k-i)};
  for(let i=0;i<=seg;i++){const u=i/seg,p=c.getPointAt(u),r=Math.max(.0005,R(u));for(let j=0;j<rs;j++){const a=j/rs*PI*2,n=f.normals[i],b=f.binormals[i];
    pos.push(p.x+(n.x*C(a)+b.x*S(a)*flat)*r,p.y+(n.y*C(a)+b.y*S(a)*flat)*r,p.z+(n.z*C(a)+b.z*S(a)*flat)*r)}}
  for(let i=0;i<seg;i++)for(let j=0;j<rs;j++){const a=i*rs+j,b=i*rs+(j+1)%rs;idx.push(a,b,a+rs,b,b+rs,a+rs)}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.setIndex(idx);g.computeVertexNormals();
  const mm=(typeof m=='string'?mat(m):m).clone();mm.side=T.DoubleSide;return mesh(g,mm)}
export function tex(w,h,draw,rx=1,ry=1){const c=document.createElement('canvas');c.width=w;c.height=h;draw(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(rx,ry);t.anisotropy=4;return t}
const cloth={};
function fab(kind,c,c2){const k=kind+c+c2;if(cloth[k])return cloth[k];let t;
  if(kind=='dots')t=tex(128,128,(g,w,h)=>{g.fillStyle=c;g.fillRect(0,0,w,h);g.fillStyle=c2;for(const[x,y]of[[32,32],[96,96]]){g.beginPath();g.arc(x,y,9,0,7);g.fill();g.fillStyle=c;g.beginPath();g.arc(x,y,4,0,7);g.fill();g.fillStyle=c2}},14,9);
  if(kind=='weave')t=tex(64,64,(g,w,h)=>{g.fillStyle=c;g.fillRect(0,0,w,h);g.globalAlpha=.07;g.fillStyle='#000';for(let i=0;i<64;i+=4)g.fillRect(i,0,2,64);g.fillStyle='#fff';for(let i=0;i<64;i+=4)g.fillRect(0,i,64,2)},16,12);
  return cloth[k]=new T.MeshStandardMaterial({map:t,roughness:.86,side:T.DoubleSide})}

export const CAST={
 bapa:{n:'જીવાબાપા',age:'70',h:1,skin:'#b97a4e',head:[.262,.292,.262],belly:1.3,turban:'#c8202f',hair:'side',hc:'#e9e7e2',brow:'#e4e1da',must:['#f3f1ec',1.5],top:'#f3efe4',kind:'kediyu',shawl:['#c8202f','#1f49b6'],prop:'stick',nose:1.25,old:1},
 tiku:{n:'ટીકુ',age:'28',h:.99,skin:'#c78a5c',head:[.24,.29,.25],belly:.82,hair:'messy',hc:'#1d1714',brow:'#1d1714',stub:.5,glass:'#15151a',top:'#b3202c',inner:'#f2eee4',kind:'jeans',scarf:['#c8202f','#1f49b6'],prop:'mic',nose:1},
 chako:{n:'ચકો',age:'8',h:.64,kid:1,skin:'#cf9262',head:[.275,.285,.27],belly:.95,hair:'boy',hc:'#17120f',brow:'#17120f',top:'#2f7fd0',kind:'shorts',bottom:'#b08a55',scarf:['#c8202f','#1f49b6'],nose:.7,gap:1},
 ramesh:{n:'રમેશ',age:'32',h:.99,skin:'#bd7f52',head:[.262,.28,.255],belly:1.08,hair:'part',hc:'#16110e',brow:'#16110e',must:['#17120f',1],top:'#e0a32a',kind:'pants',bottom:'#3b3d47',prop:'phone',nose:1.15},
 savita:{n:'સવિતા',age:'28',h:.94,f:1,skin:'#c98a5b',head:[.24,.28,.245],belly:.82,hair:'plait',hc:'#15100e',brow:'#1a1310',top:'#2a7a52',kind:'sari',sari:['#d7478a','#2a7a52'],bindi:1,nose:.72,lash:1,baby:1,bangle:'#2f9a5e'},
 manju:{n:'મંજુબેન',age:'45',h:.95,f:1,skin:'#bf8053',head:[.262,.28,.255],belly:1.22,hair:'bun',hc:'#1c1512',brow:'#1c1512',top:'#1f49b6',kind:'sari',sari:['#c4202e','#1f49b6'],dots:1,bindi:1,nose:.9,lash:1,prop:'pin',bangle:'#1f49b6'},
 file:{n:'ફાઈલસાહેબ',age:'52',h:.92,skin:'#c08355',head:[.285,.275,.27],belly:1.42,hair:'bald',hc:'#6d655e',brow:'#4b433d',must:['#4b433d',.55],glass:'#7c6a4a',low:1,top:'#c9b48a',kind:'pants',bottom:'#c0aa80',prop:'files',nose:1.2},
 lalo:{n:'લાલો વચેટિયો',age:'35',h:1.03,skin:'#b67a4e',head:[.232,.29,.245],belly:.86,hair:'slick',hc:'#0f0c0b',brow:'#0f0c0b',must:['#14100e',.45],dark:1,top:'#7a35b8',kind:'pants',bottom:'#2a2a30',chain:'#e2b03a',prop:'phone',nose:1.05},
 jamadar:{n:'જમાદાર',age:'45',h:1.04,skin:'#b07549',head:[.272,.285,.26],belly:1.36,hair:'side',hc:'#17120f',brow:'#17120f',must:['#17120f',1.35],cap:'#a98d57',top:'#b79a63',kind:'pants',bottom:'#ad9059',belt:'#5b3520',prop:'danda',nose:1.2},
 camera:{n:'કેમેરામેન',age:'24',h:1,skin:'#cb9063',head:[.24,.285,.25],belly:.84,hair:'wavy',hc:'#14100e',brow:'#14100e',must:['#2a211c',.28],top:'#f3eee3',sleeve:'#c4202e',kind:'pants',bottom:'#c7ab84',chain:'#c9ccd2',prop:'cam',nose:.95}
};
export const MOODS={
 sado:{n:'સાદો',by:0,bt:0,lid:.0,sm:.2,op:0},khush:{n:'ખુશ',by:.012,bt:-.05,lid:.16,sm:.85,op:.12,ck:1},hase:{n:'ખડખડાટ હસે',by:.02,bt:-.05,lid:.75,sm:1,op:.62,ck:1},
 gusso:{n:'ગુસ્સો',by:-.026,bt:.42,lid:.22,sm:-.55,op:.05,red:1},chonk:{n:'ચોંકે',by:.045,bt:-.08,lid:-.35,sm:-.1,op:.55},udas:{n:'ઉદાસ',by:.008,bt:-.42,lid:.26,sm:-.6,op:0,down:.18},
 rade:{n:'રડે',by:.014,bt:-.5,lid:.34,sm:-.8,op:.1,down:.2,tear:1},sharam:{n:'શરમાય',by:.012,bt:-.16,lid:.42,sm:.5,op:0,down:.24,ck:1},vichar:{n:'વિચારે',by:.02,bt:.12,lid:.12,sm:-.12,op:0,side:1}};
export const ACTS={ubha:'ઊભા રહે',vaat:'હાથ હલાવી બોલે',aave:'ચાલીને આવે',dode:'દોડીને આવે',jaay:'ચાલીને જાય',bese:'બેસે',chindhe:'આંગળી ચીંધે',mathu:'માથું પકડે',namaste:'હાથ જોડે',na:'ના પાડે',ha:'હા પાડે',phone:'ફોન જુએ',phonemuke:'ફોન નીચે મૂકે',luchhe:'આંસુ લૂછે',kude:'ખુશીથી કૂદે',unghe:'ઊંઘે',dhakko:'ધક્કો મારે'};

export function build(id){
  const c=CAST[id],R=c.head,g=new T.Group(),skin=new T.MeshStandardMaterial({color:c.skin,roughness:.58}),o={id,c,g,skin,t0:0};
  const hip=c.kid?.62:.8;o.hip=hip;
  // ---- torso
  const tor=new T.Group();tor.position.y=hip;g.add(tor);o.tor=tor;const b=c.belly,topM=c.dots||c.kind=='sari'?mat(c.top):fab('weave',c.top,'');
  const prof=[[0,-.1],[.17*Math.max(1,b*.92),-.1],[.185*b,.0],[.205*b,.1],[.2*mix(1,b,.75),.22],[.195*mix(1,b,.35),.34],[.185,.42],[.13,.485],[.075,.52],[.07,.56]];
  const body=lathe(prof,topM);body.scale.z=.82;tor.add(body);
  if(b>1.15){body.position.z=.02}
  tor.add(cyl(.068,.075,.12,skin,0,.56,0));
  if(c.f){for(const s of[-1,1])tor.add(ball(.085,topM,s*.075,.33,.115,1,1,.8))}
  if(c.kind=='kediyu'){const sk=lathe([[.305*b,-.26],[.3*b,-.24],[.27*b,-.1],[.235*b,.04],[.2*b,.16]],topM);sk.scale.z=.86;tor.add(sk);tor.add(Object.assign(mesh(new T.TorusGeometry(.212*b,.028,10,40),mat('#c8202f'),0,.1,0),{}));const l=tor.children.at(-1);l.rotation.x=PI/2;l.scale.set(1,.86,1.3)}
  if(c.kind=='jeans'){for(const s of[-1,1]){const p=lathe([[.198,-.12],[.215,.05],[.21,.25],[.2,.38],[.15,.47],[.1,.53]],topM);p.geometry.dispose();p.geometry=new T.LatheGeometry([[.196,-.13],[.205,.0],[.208,.2],[.202,.34],[.19,.42],[.135,.49],[.098,.545]].map(a=>new T.Vector2(...a)),20,s>0?.28:PI*2-.28-2.6,2.6);p.scale.z=.9;tor.add(p)}
    body.material=fab('weave',c.inner,'');for(let i=0;i<4;i++)tor.add(ball(.008,mat('#cfc8b8'),0,.02+i*.1,.17))}
  if(c.kind=='pants'||c.kind=='shorts'){const cu=c.kind=='shorts'?0:1;if(cu&&!c.sleeve){for(let i=0;i<4;i++)tor.add(ball(.009,mat('#efe6d2'),0,.02+i*.1,.163*Math.max(1,b*[1,1.03,.98,.9][i])+.012));for(const s of[-1,1]){const k=box(.07,.055,.012,topM,s*.045,.505,.085);k.rotation.set(-.6,s*.35,s*.5);tor.add(k)}}
    if(c.belt||cu){const e=mesh(new T.TorusGeometry(.187*b,.02,8,36),mat(c.belt||'#33261d'),0,-.015,b>1.15?.015:0);e.rotation.x=PI/2;e.scale.set(1,.84,1.6);tor.add(e);tor.add(box(.05,.045,.015,mat('#d8b25a',{metalness:.6,roughness:.35}),0,-.015,.157*b+(b>1.15?.02:0)))}}
  if(c.id=='file'||c.top=='#c9b48a'||c.top=='#b79a63')for(const s of[-1,1]){const p=box(.085,.085,.014,topM,s*.1,.3,.15*mix(1,b,.5));p.rotation.set(-.12,s*.42,0);tor.add(p)}
  // ---- lower body
  o.legs=[];const lm=c.kind=='kediyu'?mat('#efe9da'):c.kind=='jeans'?fab('weave','#33609f',''):mat(c.bottom||'#444'),bare=c.kind=='shorts';
  if(c.kind=='sari'){const sm=c.dots?fab('dots',c.sari[0],'#fff'):fab('weave',c.sari[0],''),k=lathe([[.235*b,-.755],[.23*b,-.72],[.215*b,-.48],[.225*b,-.26],[.2*b,-.1],[.17*b,.03]],sm);k.scale.z=.86;tor.add(k);o.skirt=k;const e=mesh(new T.TorusGeometry(.232*b,.018,8,44),mat(c.sari[1]),0,-.73,0);e.rotation.x=PI/2;e.scale.set(1,.86,2.6);tor.add(e);o.hem=e;
    for(let i=0;i<5;i++){const q=sweep([[-.05+i*.022,.02,.155*b],[-.06+i*.028,-.35,.19*b],[-.07+i*.032,-.72,.2*b]],[.008,.014,.018],sm,12,6);tor.add(q);(o.pl=o.pl||[]).push(q)}
    // pallu: from the right hip over the left shoulder and down the back
    const zb=.155*Math.max(1,b*.96),pp=[[-.19*b,.03,.05],[-.12*b,.1,zb+.015],[.0,.24,zb+.045],[.1,.38,.15],[.165,.5,.03],[.17,.43,-.12],[.15,.2,-.2],[.14,-.2,-.24]];
    tor.add(sweep(pp,[.055,.075,.085,.07,.055,.08,.1,.11],sm,44,14,.24));tor.add(sweep(pp.map((p,i)=>[p[0]+(i<4?.035:.02),p[1]-(i<4?.062:0),p[2]+(i<4?.018:-.012)]),.012,c.sari[1],44,8))}
  for(const s of[-1,1]){const a=mesh(new T.CapsuleGeometry(1,1,6,16),bare?mat(c.bottom):lm),f=mesh(new T.CapsuleGeometry(1,1,6,16),bare?skin:lm),sh=new T.Group(),sc=c.kind=='jeans'||c.sleeve?'#ecebe6':c.kind=='kediyu'||c.f||bare?'#5d3b24':'#201d1f';
    const so=ball(.075,c.kind=='kediyu'||c.f||bare?skin:mat(c.kind=='jeans'?'#4a4e57':sc),0,.04,.05,.72,.6,1.45);sh.add(so);const sol=box(.115,.025,.235,mat(sc),0,.0,.05);sh.add(sol);if(c.kind=='kediyu'||bare||c.f){const st=mesh(new T.TorusGeometry(.055,.014,8,20,PI),mat(sc),0,.045,.09);st.rotation.y=0;sh.add(st)}
    g.add(a,f,sh);const w=c.kind=='kediyu'?[.115,.082]:c.kind=='jeans'?[.082,.066]:bare?[.1,.052]:c.f?[.07,.06]:[.09*mix(1,b,.45),.072];
    o.legs.push({s,a,f,sh,w});if(c.f){a.visible=f.visible=false}}
  // ---- arms
  o.arms=[];const sl=c.sleeve?mat(c.sleeve):topM,half=c.f||bare||c.sleeve||c.kind=='pants'&&(id=='file'||id=='jamadar');
  for(const s of[-1,1]){const a=mesh(new T.CapsuleGeometry(1,1,6,16),sl),f=mesh(new T.CapsuleGeometry(1,1,6,16),half?skin:sl),h=new T.Group();
    h.add(ball(.05,skin,0,-.03,0,.82,1.05,.55));for(let i=0;i<4;i++){const q=mesh(new T.CapsuleGeometry(.0125,.045,4,8),skin,(i-1.5)*.023,-.093+Math.abs(i-1.4)*.006,.004);q.name='f'+i;h.add(q)}const th=mesh(new T.CapsuleGeometry(.014,.035,4,8),skin,s*-.05,-.045,.014);th.rotation.z=s*-.7;h.add(th);
    if(!half){const cu=cyl(.047,.047,.035,sl,0,.02,0);h.add(cu)}if(c.bangle)for(let i=0;i<3;i++){const e=mesh(new T.TorusGeometry(.043,.007,8,22),mat(i==1?'#e2b03a':c.bangle),0,.03+i*.018,0);e.rotation.x=PI/2;h.add(e)}
    tor.add(a,f,h);tor.add(ball(.067,sl,s*.172,.445,0,1,.95,.95));o.arms.push({s,a,f,h,w:[.058,.043],cur:V(s*.27,.0,.05)})}
  // ---- cloth extras
  if(c.shawl){for(const s of[-1,1]){const k=[[0,.53,-.09],[s*.09,.54,-.03],[s*.145,.47,.1],[s*.135,.26,.17*b*.9],[s*.15,.02,.185*b],[s*.155,-.14,.2*b]];tor.add(sweep(k,[.05,.055,.06,.062,.065,.068],c.shawl[0],34,12,.3));tor.add(mesh(new T.BoxGeometry(.125,.035,.035),mat(c.shawl[1]),s*.155,-.135,.205*b))}}
  if(c.scarf){const e=mesh(new T.TorusGeometry(.085,.032,12,30),mat(c.scarf[0]),0,.52,.01);e.rotation.x=PI/2+.15;e.scale.set(1,.95,1.1);tor.add(e);tor.add(sweep([[.03,.5,.1],[.045,.4,.18],[.05,.24,.195]],[.022,.034,.04],c.scarf[0],16,10,.35));tor.add(box(.07,.028,.02,mat(c.scarf[1]),.05,.235,.195))}
  if(c.chain){const e=sweep([[-.07,.52,.05],[-.055,.42,.15],[0,.34,.175],[.055,.42,.15],[.07,.52,.05]],.006,mat(c.chain,{metalness:.8,roughness:.3}),30,6);tor.add(e);if(c.sleeve)tor.add(box(.012,.045,.01,mat('#111'),0,.315,.18))}
  // ---- head
  const H=new T.Group();H.position.set(0,.56+R[1]*.86,.012);H.scale.setScalar(c.kid?1.2:1.04);tor.add(H);o.H=H;const hd=new T.Group();H.add(hd);o.hd=hd;
  const z=(x,y,k=1)=>R[2]*Math.sqrt(Math.max(.02,1-(x/R[0])**2-(y/R[1])**2))*k;o.z=z;
  hd.add(ball(1,skin,0,0,0,R[0],R[1],R[2]));hd.add(ball(.115,skin,0,-R[1]*.62,R[2]*.42,1.25*(c.f?.82:1),.8,.95));
  o.ck=[];for(const s of[-1,1]){const cm=skin.clone();cm.userData.c=skin.color.clone();o.ck.push(cm);hd.add(ball(.085,cm,s*R[0]*.47,-.08,R[2]*.52,1.05,.9,.8));
    const e=ball(.06,skin,s*R[0]*.985,-.005,-.01,.42,1.1,.8);hd.add(e);hd.add(ball(.034,mat('#9a5f3c'),s*R[0]*1.05,-.008,.008,.3,.95,.6));if(c.f)hd.add(ball(.014,mat('#e2b03a',{metalness:.7,roughness:.3}),s*R[0]*1.03,-.075,.012))}
  hd.add(ball(.04*c.nose,skin,0,-.045,z(0,-.045)+.022*c.nose,1.05,.92,1.05));hd.add(ball(.026*c.nose,skin,0,.0,z(0,0)+.008,.7,1.7,.8));for(const s of[-1,1])hd.add(ball(.023*c.nose,skin,s*.03*c.nose,-.052,z(.03,-.05)+.008,1,.85,1));
  if(c.old)for(const s of[-1,1]){hd.add(sweep([[s*.06,-.05,z(.06,-.05)+.004],[s*.1,-.09,z(.1,-.09)+.006],[s*.115,-.14,z(.115,-.14)+.004]],[.002,.005,.002],'#8f5a37',12,6));}
  // eyes
  o.eyes=[];const er=c.kid?.068:c.f?.064:.058,ex=R[0]*.385;for(const s of[-1,1]){const e=new T.Group();e.position.set(s*ex,.035,z(ex,.035)-er*.42);e.rotation.y=s*.16;hd.add(e);
    e.add(ball(er,mat('#fdfcf8',{roughness:.18}),0,0,0,1,1.08,.92));const p=new T.Group();e.add(p);const ir=mesh(new T.SphereGeometry(er*1.012,28,20,0,PI*2,0,.55),mat('#4a2a17',{roughness:.12}));ir.rotation.x=PI/2;p.add(ir);const pu=mesh(new T.SphereGeometry(er*1.024,24,16,0,PI*2,0,.3),mat('#060505',{roughness:.06}));pu.rotation.x=PI/2;p.add(pu);
    const hl=ball(er*.15,new T.MeshBasicMaterial({color:'#fff'}),er*.27,er*.33,er*.93);hl.castShadow=false;e.add(hl);const h2=ball(er*.07,new T.MeshBasicMaterial({color:'#fff'}),-er*.2,-er*.2,er*1.0);h2.castShadow=false;e.add(h2);
    const lg=new T.SphereGeometry(er*1.085,28,14,0,PI*2,0,PI/2),up=mesh(lg,skin),lo=mesh(lg,skin);e.add(up,lo);if(c.lash||c.f){const la=mesh(new T.TorusGeometry(er*1.09,.0042,8,28,2.3).rotateZ(PI/2-1.15),mat('#0d0908'));la.rotation.x=PI/2;up.add(la)}else{const la=mesh(new T.TorusGeometry(er*1.088,.0026,6,24,2.3).rotateZ(PI/2-1.15),mat('#2a1a12'));la.rotation.x=PI/2;up.add(la)}
    const wet=ball(er*1.04,new T.MeshStandardMaterial({color:'#bfe6ff',transparent:true,opacity:0,roughness:.02}),0,-er*.1,er*.05,1,.95,.95);wet.castShadow=false;e.add(wet);
    const br=sweep([[-.058,-.004,.004],[-.02,.012,.012],[.03,.008,.008],[.066,-.014,-.006]].map(q=>[q[0]*s,q[1],q[2]]),(c.f?[.004,.0085,.008,.002]:c.old?[.012,.02,.019,.007]:[.009,.015,.013,.004]),c.brow,18,8);const bg=new T.Group();bg.add(br);hd.add(bg);
    const te=[];for(let i=0;i<2;i++){const d=ball(.013,new T.MeshStandardMaterial({color:'#a9dcf7',transparent:true,opacity:.7,roughness:.02}),0,0,0,.85,1.35,.7);d.castShadow=false;d.visible=false;hd.add(d);te.push(d)}
    o.eyes.push({s,e,p,hl,h2,up,lo,wet,bg,by:.035+er*(c.f?1.62:1.62),ex,te})}
  // mouth, redrawn every frame
  const N=22,mk=(col,ro=.5)=>{const q=new T.BufferGeometry();q.setAttribute('position',new T.BufferAttribute(new Float32Array((N+1)*2*3),3));const ix=[];for(let i=0;i<N;i++)ix.push(2*i,2*i+1,2*i+2,2*i+1,2*i+3,2*i+2);q.setIndex(ix);const m=mesh(q,new T.MeshStandardMaterial({color:col,roughness:ro,side:T.DoubleSide}));m.frustumCulled=false;m.castShadow=false;hd.add(m);return m};
  o.mo={N,in:mk('#4d0f12'),te:mk('#fffdf6',.25),to:mk('#c94b4f'),ul:mk(c.f?'#b8434c':'#95523c',.45),ll:mk(c.f?'#c24e56':'#a2593f',.45)};o.my=-R[1]*.5;
  // hair and headgear
  const hm=mat(c.hc,{roughness:.55}),cap=(r=1.045,th=1.5,rx=-.42)=>{const q=mesh(new T.SphereGeometry(1,40,24,0,PI*2,0,th).rotateX(rx-.2),hm.clone());q.material.side=T.DoubleSide;q.scale.set(R[0]*r,R[1]*r,R[2]*r);hd.add(q);return q},lock=(p,r)=>hd.add(sweep(p,r,hm,14,8,.8));
  if(c.hair=='messy'){cap(1.05,1.42,-.45);for(let i=0;i<26;i++){const a=i*2.4,q=.25+.75*((i*7)%10)/10,x=C(a)*R[0]*.85*q,zz=S(a)*R[2]*.8*q-.03,y=R[1]*Math.sqrt(Math.max(.05,1-q*q*.72)),L=.07+.05*((i*13)%7)/7;lock([[x,y*.93,zz],[x*1.22,y+L*.7,zz*1.15+.01],[x*1.5+S(i)*.03,y+L*1.15,zz*1.3+C(i*2)*.03]],[.034,.026,.002])}for(const x of[-.12,-.05,.03,.1])lock([[x,.235,.13],[x*1.1,.2,.225],[x*1.25+.02,.135,.25]],[.03,.024,.002])}
  if(c.hair=='boy'){cap(1.055,1.5,-.4);for(const x of[-.17,-.11,-.05,.01,.07,.13,.18])lock([[x*.5,.27,.06],[x*.9,.22,.2],[x*1.05+.02,.115+Math.abs(x)*.1,z(cl(x*1.05,-.2,.2),.12)+.022]],[.045,.04,.006]);lock([[0,.27,-.04],[.02,.34,-.05],[.05,.37,-.02]],[.03,.018,.002])}
  if(c.hair=='part'){cap(1.055,1.5,-.42);for(let i=0;i<7;i++){const k=i/6;lock([[-.1+k*.03,.26,.12-k*.1],[.03+k*.03,.305-k*.01,.17-k*.12],[.2+k*.02,.17-k*.02,.14-k*.12]],[.03,.05,.02])}for(const s of[-1,1])hd.add(ball(.05,hm,s*R[0]*.97,.05,.03,.4,1.3,.8))}
  if(c.hair=='wavy'){cap(1.07,1.5,-.42);for(let i=0;i<11;i++){const x=-.19+i*.038;lock([[x*.55,.27,.03],[x*.8,.36-Math.abs(x)*.35,.13],[x*1.1,.29-Math.abs(x)*.3,.235-Math.abs(x)*.25],[x*1.22+.02,.17-Math.abs(x)*.2+(i%2)*.03,.25-Math.abs(x)*.42]],[.045,.05,.036,.004])}for(const s of[-1,1])hd.add(ball(.06,hm,s*R[0]*.97,.06,-.01,.5,1.4,1))}
  if(c.hair=='slick'){cap(1.045,1.48,-.5);for(let i=0;i<9;i++){const x=-.16+i*.04;lock([[x,.19-Math.abs(x)*.25,z(cl(x,-.2,.2),.17)+.006],[x*.95,.3-Math.abs(x)*.3,.1],[x*.8,.27-Math.abs(x)*.3,-.12]],[.012,.03,.03])}}
  if(c.hair=='side'||c.hair=='bald')for(const s of[-1,1])for(let i=0;i<6;i++)hd.add(ball(.05,hm,s*R[0]*(.98-.035*i),-.01+(i%2)*.045,-.03-i*.045,.45,1.15,.9));
  if(c.hair=='bald')hd.add(ball(.05,mat('#fff',{transparent:true,opacity:.16}),-.07,.22,.11,1.2,.4,.8));
  if(c.f){cap(1.06,1.62,-.55);for(const s of[-1,1])lock([[0,.262,.12],[s*.1,.215,.19],[s*R[0]*.88,.08,.13],[s*R[0]*1.0,-.05,.0]],[.012,.045,.045,.03]);const sd=ball(.008,mat('#c4202e'),0,.262,.135,.8,.6,2.6);hd.add(sd)}
  if(c.hair=='bun')hd.add(ball(.11,hm,0,.02,-R[2]*1.2,1,1,.85));
  if(c.hair=='plait'){const n=8;for(let i=0;i<n;i++){const k=i/(n-1);hd.add(ball(.046-.016*k,hm,.135+.12*S(k*1.9)+.008*(i%2?1:-1),-.08-.085*i*.62,-.13+.32*ease(k*1.15),1.15,1,.9))}hd.add(ball(.026,mat('#8a1c2a'),.262,-.485,.185))}
  if(c.bindi)hd.add(ball(.0125,mat('#c4102a'),0,.105,z(0,.105)+.004,1,1,.4));
  if(c.stub){const gt=(p,q)=>tex(4,128,(g,w,h)=>{const l=g.createLinearGradient(0,0,0,h);l.addColorStop(0,'rgba(38,26,20,0)');l.addColorStop(p,'rgba(38,26,20,0)');l.addColorStop(q,'rgba(38,26,20,.42)');l.addColorStop(1,'rgba(38,26,20,.42)');g.fillStyle=l;g.fillRect(0,0,w,h)}),sm=t=>new T.MeshStandardMaterial({map:t,transparent:true,roughness:1,depthWrite:false});const q=mesh(new T.SphereGeometry(1,30,24),sm(gt(.52,.7)));q.scale.set(R[0]*1.01,R[1]*1.01,R[2]*1.01);q.castShadow=false;hd.add(q);const q2=ball(.1163,sm(gt(.15,.5)),0,-R[1]*.62,R[2]*.42,1.25,.8,.95);q2.castShadow=false;hd.add(q2)}
  if(c.must){const w=c.must[1],mg=new T.Group();for(const s of[-1,1]){const p=w>1.2?[[s*.004,-.088,z(0,-.09)+.022],[s*.05,-.103,z(.05,-.1)+.03],[s*.115,-.108,z(.115,-.1)+.03],[s*.165,-.075,z(.165,-.07)+.045],[s*.175,-.03,z(.17,-.03)+.06]]:[[s*.004,-.092,z(0,-.09)+.02],[s*.045,-.102,z(.045,-.1)+.022],[s*(.075+.035*w),-.125,z(.1,-.12)+.018]];mg.add(sweep(p,w>1.2?[.017*w,.024*w,.02*w,.011*w,.003]:[.013*w+.002,.021*w+.002,.002],c.must[0],24,10,.85))}hd.add(mg);o.must=mg}
  if(c.glass||c.dark){const gm=mat(c.glass||'#0d0d10',{roughness:.3,metalness:c.low?.6:.1}),gg=new T.Group();for(const s of[-1,1]){const r=c.dark?.082:c.low?.062:.085,q=mesh(c.dark?new T.SphereGeometry(r,24,16):new T.TorusGeometry(r,.0075,10,36),c.dark?mat('#0b0b0e',{roughness:.12,metalness:.3}):gm,s*ex*1.04,0,0);if(c.dark)q.scale.set(1.08,.78,.22);q.rotation.y=s*.16;gg.add(q);if(!c.dark){const L=mesh(new T.CircleGeometry(r,28),new T.MeshStandardMaterial({color:'#fff',transparent:true,opacity:.1,roughness:.02}),s*ex*1.04,0,.001);L.castShadow=false;L.rotation.y=s*.16;gg.add(L)}gg.add(sweep([[s*(ex*1.04+r*.95),.005,-.01],[s*R[0]*1.02,.01,-.09],[s*R[0]*1.03,.0,-R[2]*.95]],.006,gm,10,6))}gg.add(sweep([[-ex+.07,.012,.012],[0,.022,.024],[ex-.07,.012,.012]],.0065,gm,8,6));gg.position.set(0,c.low?-.022:.033,R[2]*.93+.055);hd.add(gg)}
  if(c.turban){const tm=fab('weave',c.turban,''),tg=new T.Group();const dm=ball(1,tm,0,.13,-.02,R[0]*1.12,R[1]*.86,R[2]*1.14);tg.add(dm);for(let i=0;i<7;i++){const k=i/6,a=.42-k*.84,r=1.12+.1*S(k*PI),q=mesh(new T.TorusGeometry(1,.17,12,48),tm,0,.115+k*.15,-.02);q.scale.set(R[0]*r*(1-.42*k*k),R[2]*r*(1-.42*k*k),R[2]*.92);q.rotation.set(PI/2-.1,a*.75,0);tg.add(q)}const gd=mesh(new T.TorusGeometry(1.185,.014,8,64),mat('#e4b53c',{metalness:.35,roughness:.4}),0,.115+.25*.15,-.02);{const k=.25,r=1.12+.1*S(k*PI),f=r*(1-.42*k*k);gd.scale.set(R[0]*f,R[2]*f,R[2]*.92);gd.rotation.set(PI/2-.1,(.42-k*.84)*.75,0)}tg.add(gd);hd.add(tg)}
  if(c.cap){const cm=mat(c.cap);hd.add(cyl(R[0]*1.04,R[0]*1.05,.085,cm,0,.17,-.01,36));const t=cyl(R[0]*1.32,R[0]*1.08,.075,cm,0,.245,-.015,36);t.rotation.x=.08;hd.add(t);hd.add(cyl(R[0]*1.055,R[0]*1.06,.03,mat('#4a2c1c'),0,.143,-.01,36));const pk=mesh(new T.CylinderGeometry(R[0]*1.1,R[0]*1.25,.014,36,1,false,-1.15,2.3),mat('#2a1a12',{roughness:.3}),0,.118,.035);pk.rotation.x=.24;hd.add(pk)}
  // ---- things in the hand, on hand 0 (screen left) or 1
  const P=new T.Group();o.prop=P;const wood=mat('#6e4526');
  if(c.prop=='stick'){P.add(cyl(.015,.013,1.02,wood,0,-.33,.02));const k=mesh(new T.TorusGeometry(.055,.016,10,24,PI),wood,.055,.18,.02);P.add(k)}
  if(c.prop=='danda')P.add(cyl(.017,.017,.72,mat('#b98a4c'),0,-.22,.03));
  if(c.prop=='mic'){P.add(cyl(.016,.013,.16,mat('#1b1b20'),0,.02,.03));P.add(ball(.036,mat('#3a3a42',{roughness:.5}),0,.2,.03,1,1.1,1));const q=mesh(new T.BoxGeometry(.105,.08,.105),[0,1,2,3,4,5].map(i=>i==2||i==3?mat('#c8202f'):new T.MeshStandardMaterial({color:'#fff',roughness:.5})),0,.125,.03);P.add(q);o.cube=q}
  if(c.prop=='phone'){const q=box(.058,.115,.01,mat('#101014',{roughness:.25}),0,-.06,.045);q.rotation.x=-.35;P.add(q);const l=mesh(new T.PlaneGeometry(.05,.1),new T.MeshBasicMaterial({color:'#9fd0ff'}),0,.0,-.0056);l.rotation.y=PI;q.add(l)}
  if(c.prop=='pin'){const q=cyl(.026,.026,.24,mat('#b9824a'),0,.05,.03);P.add(q);for(const s of[-1,1])P.add(cyl(.011,.011,.07,mat('#8a5a30'),0,.05+s*.15,.03))}
  if(c.prop=='files'){for(let i=0;i<9;i++){const q=box(.24,.02,.19,mat(['#d9c79c','#c9b07a','#e6dcc0','#b9545a','#8aa3b5'][i%5]),(i*37%5-2)*.004,-.02+i*.022,.09);q.rotation.y=((i*53)%7-3)*.03;P.add(q)}}
  if(c.prop=='cam'){const k=mat('#17181c',{roughness:.4});P.add(box(.13,.15,.32,k,0,.0,.02));const l=cyl(.055,.062,.16,k,0,.01,.25);l.rotation.x=PI/2;P.add(l);const gl=cyl(.045,.045,.01,mat('#28406a',{roughness:.08}),0,.01,.332);gl.rotation.x=PI/2;P.add(gl);P.add(box(.03,.03,.2,k,0,.1,.03));o.camera=1}
  if(c.baby){const q=new T.Group(),bl=mat('#f0cf5a');q.add(ball(.115,bl,0,0,0,1.75,.92,.92));q.add(ball(.078,skin,.185,.045,.035));q.add(ball(.08,mat('#1b1411'),.192,.062,.018,1,.95,.95));for(const s of[-1,1])q.add(sweep([[.165+s*.027-.012,.052,.112],[.165+s*.027,.046,.116],[.165+s*.027+.012,.052,.112]],.003,'#3a2115',6,5));q.add(ball(.009,mat('#c98a5b'),.172,.032,.117));o.babyG=q;q.rotation.z=.2;q.position.set(0,.2,.235*b+.02);tor.add(q);const bh=ball(.022,skin,.08,.095,.1);q.add(bh)}
  o.stool=cyl(.25,.21,1,mat('#a5683a'),0,0,0);o.stool.add(cyl(.27,.27,.06,mat('#c8202f'),0,.5,0));g.scale.setScalar(c.h);g.traverse(m=>{if(m.isMesh)m.frustumCulled=false});return o}

const A=V(),B=V(),Q=new T.Quaternion(),UP=V(0,1,0),D=V();
function bone(m,a,b,w){D.subVectors(b,a);const L=D.length()||.001;m.position.copy(a).addScaledVector(D,.5);m.quaternion.setFromUnitVectors(UP,D.divideScalar(L));m.scale.set(w,L/3*1.12+w*.18,w)}
function ik(s,t,l1,l2,pole,out){D.subVectors(t,s);let d=D.length();const M=(l1+l2)*.995;if(d>M){t.copy(s).addScaledVector(D,M/d);d=M;D.subVectors(t,s)}const n=D.clone().divideScalar(d||1),a=(l1*l1-l2*l2+d*d)/(2*d),h=Math.sqrt(Math.max(0,l1*l1-a*a)),p=pole.clone().addScaledVector(n,-pole.dot(n)).normalize();return out.copy(s).addScaledVector(n,a).addScaledVector(p,h)}
function mouth(o,op,sm,wd){const m=o.mo,N=m.N,w=(.052+.03*Math.max(0,sm)+.012*wd-.016*op*(1-Math.max(0,sm)))*(o.c.kid?1.05:1),y0=o.my,up=[],lo=[];
  for(let i=0;i<=N;i++){const u=i/N*2-1,x=u*w,cr=sm*.034*(u*u-.35),e=Math.sqrt(Math.max(0,1-u*u));up.push([x,y0+cr+e*op*.018]);lo.push([x,y0+cr-e*(op*.075+.0015)])}
  const zz=(x,y)=>Math.max(o.z(x,y),.115*.95*Math.sqrt(Math.max(0,1-(x/.14)**2-((y+o.c.head[1]*.62)/.092)**2))+o.c.head[2]*.42)+.0035,set=(q,f)=>{const p=q.geometry.attributes.position;for(let i=0;i<=N;i++){const[a,b,k]=f(i);p.setXYZ(2*i,a[0],a[1],zz(a[0],a[1])+k);p.setXYZ(2*i+1,b[0],b[1],zz(b[0],b[1])+k)}p.needsUpdate=true;q.geometry.computeVertexNormals()};
  const T1=.007;set(m.in,i=>[up[i],lo[i],.002]);const gap=o.c.gap;set(m.te,i=>{const u=Math.abs(i/N*2-1),k=u<.8&&op>.1&&!(gap&&i==12)?Math.min(.02,(up[i][1]-lo[i][1])*.5):0;return[up[i],[up[i][0],up[i][1]-k],.0035]});
  set(m.to,i=>{const u=i/N*2-1,k=Math.abs(u)<.62?Math.min(.024,(up[i][1]-lo[i][1])*.42)*Math.sqrt(1-(u/.62)**2):0;return[[lo[i][0],lo[i][1]+k],lo[i],.003]});
  set(m.ul,i=>{const u=i/N*2-1,k=T1*(1-u*u*.75)*(1-.25*Math.exp(-u*u*40));return[[up[i][0],up[i][1]+k],[up[i][0],up[i][1]-.0015],.006]});set(m.ll,i=>{const u=i/N*2-1;return[[lo[i][0],lo[i][1]+.0015],[lo[i][0],lo[i][1]-T1*1.35*(1-u*u*.8)],.0065]})}
const BL=new T.Color('#e8584a');
const noise=(t,k)=>S(t*1.7+k)*.5+S(t*2.9+k*2.3)*.3+S(t*4.3+k*.7)*.2;

// st: {t, act, mood, mood2, mk(blend), talk 0..1, wide, seat(height or 0), look(world Vector3), from(x), home{x,z}, len}
export function pose(o,st){
  const{c,g,tor,H,hd}=o,t=st.t,k0=o.id.length*1.7+o.id.charCodeAt(0),act=st.act||'ubha',Ma=MOODS[st.mood]||MOODS.sado,talk=st.talk||0;
  let x=st.home.x,zz=st.home.z,wk=0,run=0,dir=0,yaw=0,lift=0,lean=0,seat=st.seat||0;const sc=c.h;
  if(act=='aave'||act=='dode'||act=='jaay'){run=act=='dode'?1:0;const sp=run?2.3:1.05,far=2.6,d=far/sp,s=st.home.x<=0?-1:1,p=act=='jaay'?cl((t-.25)/d):cl(t/d),e=p>=1?1:p;x=act=='jaay'?st.home.x+s*far*e:st.home.x+s*far*(1-e);wk=(act=='jaay'?t>.25&&p<1:p<1)?1:0;dir=act=='jaay'?s:-s;st.moving=wk}
  if(act=='dhakko'){wk=1;dir=1;x+=st.go||0}
  if(act=='kude')lift=Math.abs(S(t*6))*.16;
  const sleep=act=='unghe',sit=seat>0||act=='bese'||sleep;if(sit&&!seat)seat=.46;
  const ph=t*(run?11.5:7.2);if(wk){lift=Math.abs(S(ph))*(run?.05:.022);yaw=dir*1.15;lean=act=='dhakko'?.42:run?.24:.06}
  else if(st.look){yaw=cl(Math.atan2(st.look.x-x,Math.max(.35,st.look.z-zz))*.36,-.5,.5)}
  o.sit=sit&&!st.cot;o.yaw=o.fresh?yaw:mix(o.yaw??yaw,yaw,st.snap?1:.14);o.fresh=0;
  g.position.set(x,lift*sc,zz);g.rotation.y=o.yaw;const br=S(t*1.9+k0)*.006,hip=o.hip,by=sit?seat/sc+.1:hip-(wk?.012:0);
  const laugh=st.mood=='hase'?1:0,sob=st.mood=='rade'?1:0,shake=laugh*S(t*17)*.012+sob*Math.max(0,S(t*1.3))*S(t*15)*.006;
  tor.position.set(0,by+br+shake,sit?-.04:0);tor.rotation.set(lean+(Ma.down||0)*.35+laugh*-.08+(talk?.025*S(t*3+k0):0)+(sleep?-.1:0),(wk?S(ph)*.1:0)+(talk?.04*noise(t,k0):0),S(t*.9+k0)*.01+(wk?C(ph)*.03:0));
  // legs
  for(const l of o.legs){const s=l.s,hp=V(s*.095,by-.05,sit?0:0),L=hip-.05,l1=L*.507,l2=L*.507;let f;
    if(sit)f=V(s*(c.f?.07:.12),.035,.36+(c.kid?0:.02));else if(wk){const a=ph+(s>0?PI:0),stp=run?.3:.2;f=V(s*.085,.035+Math.max(0,S(a))*(run?.2:.09),C(a)*stp)}else f=V(s*(c.f?.07:.115),.035,.0+(s>0?.02:0));if(act=='kude')f.y+=.0;
    const kn=ik(hp,f.clone().add(V(0,.03,0)),l1,l2,V(s*.12,0,1),B.clone());bone(l.a,hp,kn,l.w[0]);bone(l.f,kn,f.clone().add(V(0,.04,0)),l.w[1]);l.sh.position.copy(f).add(V(0,-.02,.0));l.sh.rotation.set(wk?-Math.max(0,S(ph+(s>0?PI:0)))*.5:0,s*.12,0)}
  if(o.skirt){const q=sit?1:0;o.skirt.scale.set(1+.04*Math.abs(wk*S(ph)),sit?.62:1,.86+q*.55);o.skirt.position.z=q*.16;o.hem.position.set(0,sit?-.45:-.73,q*.16);o.hem.scale.y=.86+q*.55;for(const p of o.pl){p.visible=!sit}for(const l of o.legs)if(sit)l.sh.position.z=.3}
  // hands: target points in chest space
  const ar=o.arms,hands=[V(-.265*mix(1,c.belly,.35),.0,.06),V(.265*mix(1,c.belly,.35),.0,.06)],w=(i,x,y,z)=>hands[i].set(x,y,z);let pro=0,fing=[0,0],wrist=[0,0],prop=1;
  if(sit&&!sleep){w(0,-.17,-.02,.3);w(1,.17,-.02,.3)}
  if(wk){for(const i of[0,1]){const a=ph+(i?0:PI);w(i,(i?1:-1)*.25,run?.2:.04,C(a)*(run?.24:.16)+(run?.1:.04))}}
  if(c.prop=='mic'){w(0,-.09,.27,.25)}if(c.prop=='stick'&&!sleep){w(0,-.36,sit?.1:.1,.17)}if(c.prop=='danda')w(0,-.3,.02,.1);if(c.prop=='files'){w(0,-.13,.1,.21*c.belly);w(1,.13,.1,.21*c.belly)}if(c.prop=='pin')w(0,-.27,.36,.18);if(c.prop=='cam')w(0,-.25,.4,.17);if(c.baby){w(0,-.13,.12,.27);w(1,.16,.15,.27)}
  const free=c.prop&&c.prop!='phone'?1:1;
  if(talk>0||act=='vaat'){const a=act=='vaat'?1:.55,q=talk?1:.35;const n=noise(t*1.25,k0),n2=noise(t*1.1,k0+4);if(!c.baby&&c.prop!='files'){hands[1].lerp(V(.22+.07*n,.2+.12*n2,.27),a*q);if(!c.prop||c.prop=='phone')hands[0].lerp(V(-.22+.06*n2,.16+.1*n,.26),a*q*.8)}else if(act=='vaat'&&c.prop=='files')w(1,.27+.05*n,.24+.1*n2,.26)}
  const e1=ease((t-.1)/.45);
  if(act=='chindhe'){const lx=st.look?cl((st.look.x-x)*.5,-.4,.4):.2;hands[1].lerp(V(.2+lx*.35,.42+S(t*7)*.012,.46),e1);fing[1]=1}
  if(act=='dhakko'){w(0,-.15,.36,.46);w(1,.15,.36,.46)}
  if(act=='mathu'){hands[1].lerp(V(.2,.93,.1),e1);if(!c.prop||c.prop=='phone')hands[0].lerp(V(-.2,.93,.1),e1)}
  if(act=='namaste'){hands[1].lerp(V(.028,.34,.25),e1);hands[0].lerp(V(-.028,.34,.25),e1);prop=c.prop=='phone'?0:prop}
  if(act=='luchhe'){const q=S(t*5)*.018;hands[1].lerp(V(.085+q,.8,.27),e1)}
  if(act=='kude'){w(1,.42,.74+S(t*12)*.03,.1);if(!c.prop||c.prop=='phone')w(0,-.42,.74,.1)}
  if(c.prop=='phone'){if(act=='phone'){w(0,-.055,.22,.3);w(1,.06+S(t*3)*.012,.2,.3)}else if(act=='phonemuke'){const p=ease((t-.6)/1.1);hands[0].set(-.06,.22,.3).lerp(V(-.27,-.06,.24),p);prop=t<1.7?1:0}else prop=st.phone?1:0}
  if(sob&&act=='ubha'&&!c.baby)hands[1].lerp(V(.05,.22,.24),.8);
  if(act=='na'&&!c.baby&&c.prop!='files')hands[1].lerp(V(.2+S(t*8)*.05,.36,.32),e1);
  for(let i=0;i<2;i++){const a=ar[i],s=a.s,h=a.cur;st.snap?h.copy(hands[i]):h.lerp(hands[i],wk?.6:.22);const sp=V(s*.178,.44,0),e=ik(sp,h,.245,.24,V(s*.85,-.55,-.35),B.clone());bone(a.a,sp,e,a.w[0]);bone(a.f,e,h,a.w[1]);D.subVectors(h,e).normalize();a.h.position.copy(h);a.h.quaternion.setFromUnitVectors(V(0,-1,0),D);if(act=='namaste')a.h.quaternion.setFromEuler(new T.Euler(PI*.93,s*PI/2,0));for(const f of a.h.children)if(f.name&&fing[i])f.visible=f.name=='f1'||f.name=='f2'&&0;else f.visible=true;a.e=e}
  if(o.prop.children.length){const h=ar[0].h;o.prop.visible=!!prop&&!(sleep&&c.prop!='stick');if(o.prop.parent!=tor)tor.add(o.prop);o.prop.position.copy(ar[0].cur);o.prop.rotation.set(0,0,0);if(c.prop=='mic')o.prop.rotation.set(.12,.1,.05);if(c.prop=='danda')o.prop.rotation.set(-.35,0,.05);if(c.prop=='pin')o.prop.rotation.set(.1,0,.2+(talk?S(t*8)*.16:0));if(c.prop=='files'){o.prop.position.set(0,.1,.13*c.belly)}if(c.prop=='cam')o.prop.position.set(-.2,.6,.06);if(c.prop=='stick')o.prop.rotation.set(-tor.rotation.x,0,-tor.rotation.z)}
  if(o.babyG){o.babyG.position.y=.17+S(t*1.6)*.008;o.babyG.rotation.y=S(t*.8)*.05}
  // head
  let hy=0,hx=(Ma.down||0)*1.0,hz=S(t*.7+k0)*.02;if(st.look&&!wk){const r=Math.atan2(st.look.x-x,Math.max(.3,st.look.z-zz))-o.yaw;hy=cl(r*.55,-.48,.48);const dy=(st.look.y-(by+.8)*sc);hx+=cl(-dy*.35,-.3,.35)}
  if(talk){hx+=S(t*5.1+k0)*.035*talk+.02*noise(t*2,k0);hz+=S(t*2.3+k0)*.04}if(Ma.side){hz+=.12;hx-=.08}if(laugh){hx-=.16;hx+=S(t*16)*.03}if(act=='na')hy+=S(t*7)*.32*(1-.0);if(act=='ha')hx+=Math.max(0,S(t*6.5))*.24;if(act=='phone'||act=='phonemuke'&&t<.9)hx+=.34,hy*=.2;if(c.baby&&st.babylook)hx+=.3,hy=.12;if(sleep){hx=.32+S(t*1.5)*.03;hz=.2}if(st.mood=='chonk')hx-=.06;
  const f=st.snap?1:.16;o.hy=mix(o.hy??hy,hy,f);o.hx=mix(o.hx??hx,hx,f);H.rotation.set(o.hx-tor.rotation.x*.5,o.hy,hz);
  // face
  const bl=(t*.31+k0*.137)%1,bk=bl>.965?S((bl-.965)/.035*PI):0,m=o.m=o.m||{by:0,bt:0,lid:0,sm:0,op:0,ck:0,wet:0,red:0},r=st.snap?1:.15,to=(k,v)=>m[k]=mix(m[k],v,r);
  to('by',Ma.by);to('bt',Ma.bt);to('lid',Ma.lid);to('sm',Ma.sm);to('op',Ma.op);to('ck',Ma.ck?.42:Ma.red?.5:.1);to('wet',Ma.tear?.3:st.mood=='udas'?.18:0);
  let lid=cl(m.lid+(1-Math.max(0,m.lid))*bk,-.4,1);if(sleep)lid=1;if(act=='phone')lid=Math.max(lid,.35);
  const gx=st.look?cl(o.hy*.7+S(t*.37+k0)*.12,-.45,.45):S(t*.5+k0)*.15,gy=(Ma.side?-.35:0)+(act=='phone'?.35:0)+(Ma.down||0)*.6;
  for(const e of o.eyes){e.up.rotation.x=mix(-.62,1.18,cl(lid,-.3,1));e.lo.rotation.x=PI+mix(.82,.2,cl(lid*.9+Math.max(0,m.sm)*.32,0,1));e.up.rotation.z=e.s*m.bt*.55;e.p.rotation.set(gy,gx-e.s*.03,0);e.wet.material.opacity=m.wet;e.hl.visible=lid<.2;e.h2.visible=lid<.45;
    const tl=talk*.007*S(t*6);e.bg.position.set(e.s*(e.ex-(m.bt>0?.012*m.bt*2:0)),e.by+m.by+tl,o.z(e.ex,Math.min(o.c.head[1]*.7,e.by+m.by))+.014);e.bg.rotation.z=e.s*m.bt;
    e.te.forEach((d,i)=>{const on=Ma.tear&&t>.35;d.visible=!!on;if(on){const p=((t-.35)*.42+i*.5+(e.s>0?.22:0))%1,y=-.03-p*.2,xx=e.s*(e.ex+.012+S(p*3)*.008);d.position.set(xx,y,Math.max(o.z(xx,y),0)+.03);d.scale.set(.85*cl(p*8),1.35*cl(p*6)+p*.3,.7);d.material.opacity=.72*(1-ease((p-.8)/.2))}})}
  o.ck.forEach(b=>b.color.copy(b.userData.c).lerp(BL,m.ck));
  const op=sleep?.12+.1*S(t*1.5):Math.max(m.op*(talk?.4:1),talk*.95);mouth(o,cl(op+(laugh&&!talk?.12*S(t*14):0),0,1.05),m.sm*(1-talk*.35)+.3,st.wide||0);if(o.must)o.must.position.y=op*.006+Math.max(0,m.sm)*.006;
}
export const headY=o=>(o.tor.position.y+.56+o.c.head[1]*.9)*o.c.h;
