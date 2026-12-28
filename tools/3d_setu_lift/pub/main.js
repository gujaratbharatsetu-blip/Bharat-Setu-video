import * as T from './three.module.js';import{post}from'./post.js';import{V,ss,lerp,rng,FH,TOP,build,env,chars,box,rbox,cyl,merge,ctex,concrete,tor}from'./set.js';import*as X from'./text.js';
const J=async u=>(await fetch(u)).json();X.setCaps(await J('caps.json'));const WD=await J('words.json'),w=i=>WD[i][1];
const RW=+(new URLSearchParams(location.search).get('w')||810),RH=Math.round(RW*16/9);
const R=new T.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});R.setSize(RW,RH,false);R.toneMapping=T.NoToneMapping;R.shadowMap.enabled=true;R.shadowMap.type=T.PCFShadowMap;R.shadowMap.autoUpdate=false;
const{rt,b1,b2,b3,b4,mB,mP,pass,blur}=post(R,RW,RH);
await document.fonts.load('800 100px An','ભારત');await document.fonts.load('800 100px An','A1');
const sc=new T.Scene(),cam=new T.PerspectiveCamera(45,9/16,.05,400);sc.environment=env(R);sc.environmentIntensity=.55;
sc.background=ctex(16,512,(x,a,h)=>{const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#0b1a3a');g.addColorStop(.6,'#2a4a7c');g.addColorStop(1,'#d98a5a');x.fillStyle=g;x.fillRect(0,0,a,h)});
const A=build();sc.add(A.w);const{car,cw}=A;const C=await chars();for(const k of[C.t,C.b])car.add(k.r);
const key=new T.DirectionalLight(0xdfe9ff,2.3);sc.add(key,key.target);key.castShadow=true;key.shadow.mapSize.set(2048,2048);key.shadow.bias=-.0006;key.shadow.normalBias=.02;
const cl=new T.PointLight(0xffd9a0,9,7,1.6),fl=new T.PointLight(0xffe9d0,9,9,1.5),bl=new T.PointLight(0x4f9dff,9,9,1.5),gl=new T.PointLight(0xffc070,30,8,1.6);sc.add(cl,fl,bl,gl);gl.position.set(-.6,TOP+2.3,2.2);
sc.add(new T.HemisphereLight(0x9fb8e8,0x3a2a20,.55));
// ropes: twisted strands near the car, plain above
const NR=6,rx=i=>-.3+i*.12,NS=9,NP=40,NQ=5;const h1=(a,b)=>{const s=Math.sin(a*12.9898+b*78.233)*43758.5453;return s-Math.floor(s)};
const mkS=()=>{const n=NS*NP*NQ,g=new T.BufferGeometry(),I=[];for(let k=0;k<NS;k++)for(let p=0;p<NP-1;p++)for(let q=0;q<NQ;q++){const a=(k*NP+p)*NQ+q,b=(k*NP+p)*NQ+(q+1)%NQ;I.push(a,b,b+NQ,a,b+NQ,a+NQ)}g.setIndex(I);g.setAttribute('position',new T.BufferAttribute(new Float32Array(n*3),3));g.setAttribute('normal',new T.BufferAttribute(new Float32Array(n*3),3));const m=new T.MeshStandardMaterial({color:0xc9ced3,metalness:.9,roughness:.32,side:T.DoubleSide,transparent:true});const o=new T.Mesh(g,m);o.castShadow=true;o.frustumCulled=false;sc.add(o);return o};
const RP=[...Array(NR).keys()].map(i=>{const u=new T.Mesh(new T.CylinderGeometry(.024,.024,1,8),new T.MeshStandardMaterial({color:0x9aa1a8,metalness:.85,roughness:.4,transparent:true}));u.castShadow=true;sc.add(u);return{lo:mkS(),up:mkS(),ln:u}});
function strand(o,i,x,y0,len,s0,tau,end){ // end: 1 breaks at top, -1 breaks at bottom, 0 whole
 const P=o.geometry.attributes.position.array,N=o.geometry.attributes.normal.array;let a=0;const c=[];const br=Math.min(1,tau*16);
 for(let k=0;k<NS;k++){for(let p=0;p<NP;p++){const u=p/(NP-1),s=s0+u*len,d=end>0?(1-u)*len:u*len,f=end&&tau>0?Math.exp(-d/.13)*br:0;const th=k*.6981+s*30+f*(h1(i,k)-.5)*5,r=.0165+f*(.05+.17*h1(k,i+3));const wh=end&&tau>0?Math.pow(Math.max(0,1-d/len),2)*.22*Math.exp(-tau*1.4)*Math.sin(tau*24+i*2):0;
   c.push([x+Math.cos(th)*r+wh,y0+u*len-(end>0?1:-1)*f*.10*h1(i+7,k),Math.sin(th)*r+wh*.5])}
  for(let p=0;p<NP;p++){const m=k*NP,A0=c[m+Math.max(0,p-1)],A1=c[m+Math.min(NP-1,p+1)],q=c[m+p];let dx=A1[0]-A0[0],dy=A1[1]-A0[1],dz=A1[2]-A0[2];const l=Math.hypot(dx,dy,dz)||1;dx/=l;dy/=l;dz/=l;let ax=dy,ay=-dx,az=0;let L=Math.hypot(ax,ay)||1;ax/=L;ay/=L;const bx=dy*az-dz*ay,by=dz*ax-dx*az,bz=dx*ay-dy*ax;
   for(let g=0;g<NQ;g++){const e=g*1.2566,C0=Math.cos(e),S0=Math.sin(e),nx=ax*C0+bx*S0,ny=ay*C0+by*S0,nz=az*C0+bz*S0;P[a]=q[0]+nx*.0085;P[a+1]=q[1]+ny*.0085;P[a+2]=q[2]+nz*.0085;N[a]=nx;N[a+1]=ny;N[a+2]=nz;a+=3}}}
 o.geometry.attributes.position.needsUpdate=o.geometry.attributes.normal.needsUpdate=true}
function ropes(yc,b,op){for(let i=0;i<NR;i++){const r=RP[i],tau=b.tau[i],o=op?op[i]:1,base=yc+3.04;for(const m of[r.lo,r.up,r.ln]){m.visible=o>.02;m.material.opacity=o;m.material.depthWrite=o>.6;const g=op&&op.gold==i;m.material.color.set(g?0xffc02a:m==r.ln?0x9aa1a8:0xc9ced3);m.material.emissive.set(g?0xff8a00:0);m.material.emissiveIntensity=g?.8:0}
  strand(r.lo,i,rx(i),base,.95,0,tau,tau>0?1:0);const yb=(tau>0?b.yb+3.04:base)+.95+(tau>0?.55*(1-Math.exp(-tau*7)):0);strand(r.up,i,rx(i),yb,.95,.95,tau,tau>0?-1:0);const y0=yb+.95,y1=TOP+1;r.ln.visible=r.ln.visible&&y1>y0;r.ln.scale.y=Math.max(.01,y1-y0);r.ln.position.set(rx(i),(y0+y1)/2,0)}}
// governor rope
const gr=[-1,1].map(s=>{const o=new T.Mesh(new T.CylinderGeometry(.016,.016,TOP+2.6,8),new T.MeshStandardMaterial({color:0xd8dde2,metalness:.8,roughness:.4}));o.position.set(-1.72+s*.42,(TOP+2.6)/2-1.85,.55);o.visible=true;sc.add(o);return o});gr[1].position.x=-1.30;gr[1].position.z=.55;
// sparks
const NK=420,sp=new T.InstancedMesh(new T.BoxGeometry(1,1,1),new T.MeshBasicMaterial({color:0xffffff}),NK);sp.frustumCulled=false;sc.add(sp);const m4=new T.Matrix4(),qq=new T.Quaternion(),UP=V(0,1,0);
function sparks(t,on,off,org,v0){let n=0;const c=new T.Color();for(let k=0;k<NK;k++){const life=.28+.5*h1(k,1),ph=h1(k,2)*life;const m=Math.floor((t-ph)/life),tb=m*life+ph,a=t-tb;if(tb<on||tb>off)continue;const o=org[k%org.length],vx=(h1(k,m+3)-.5)*4.2,vz=(h1(k,m+5)-.1)*3.4,vy=v0(tb)*(.25+.5*h1(k,m+9));const vel=V(vx,vy-9.8*a,vz),p=V(o[0]+vx*a,o[1]+vy*a-4.9*a*a,o[2]+vz*a),l=vel.length();qq.setFromUnitVectors(UP,vel.clone().normalize());const f=1-a/life;m4.compose(p,qq,V(.0035+.002*f,Math.min(.32,l*.02)+.01,.0035+.002*f));sp.setMatrixAt(n,m4);sp.setColorAt(n++,c.setRGB(9*f+1,4.2*f+.5,1.1*f))}sp.count=n;sp.visible=n>0;if(n){sp.instanceMatrix.needsUpdate=true;sp.instanceColor.needsUpdate=true}}
sp.setColorAt(0,new T.Color());
// landing with door opening (one shot)
const ld=new T.Group();sc.add(ld);{const y=5*FH,wm=new T.MeshStandardMaterial({map:concrete('#c9a67c',[.4,.4],8),roughness:.85});const a=(g,m)=>{const o=new T.Mesh(g,m);o.castShadow=o.receiveShadow=true;ld.add(o)};for(const s of[-1,1])a(new T.BoxGeometry(3,4,.2).translate(s*2.45,y+2,1.55),wm);a(new T.BoxGeometry(2,2,.2).translate(0,y+3.3,1.55),wm);
 a(merge([rbox(.12,2.36,.3,-.98,y+1.18,1.55,'#c8cfd5'),rbox(.12,2.36,.3,.98,y+1.18,1.55,'#c8cfd5'),rbox(2.08,.12,.3,0,y+2.36,1.55,'#c8cfd5'),box(2.1,.06,.34,0,y-.02,1.53,'#e8b32a')]),A.M.steel);
 for(const s of[-1,1])a(merge([rbox(.5,2.2,.05,s*.95+s*.02,y+1.15,1.42,'#aab3bb')]),A.M.steel);
 const f=ctex(512,512,x=>{for(let i=0;i<4;i++)for(let j=0;j<4;j++){x.fillStyle=(i+j)%2?'#d9d2c4':'#cfc6b4';x.fillRect(i*128,j*128,127,127)}});a(new T.BoxGeometry(8,.3,5).translate(0,y-.2,4.2),new T.MeshStandardMaterial({map:f,roughness:.25}));
 a(rbox(.22,.4,.05,1.45,y+1.25,1.68,'#d5dbe0',.02),A.M.steel);a(cyl(.045,.045,.04,1.45,y+1.3,1.71,'#ff8a1a','z'),A.lampM)}
// alarm panel (far away set)
const PX=60,pn=new T.Group();pn.position.set(PX,0,0);sc.add(pn);const btn=new T.Group();{const a=(p,g,m)=>{const o=new T.Mesh(g,m);o.castShadow=o.receiveShadow=true;p.add(o);return o};a(pn,box(4,4,.1,0,0,-.12,'#b58a55'),A.M.wood);a(pn,rbox(.62,1.2,.05,0,.08,-.03,'#cfd5da',.03),A.M.steel);
 for(let i=0;i<8;i++){const x=(i%2?.13:-.13),y=.50-Math.floor(i/2)*.17;a(pn,cyl(.055,.06,.04,x,y,.01,'#eef1f4','z',40),A.M.steel);const t=ctex(128,128,c=>{c.font='800 condensed 84px An';c.textAlign='center';c.fillStyle='#1b2430';c.fillText(''+(8-i),64,94)});a(pn,new T.PlaneGeometry(.085,.085).translate(x,y,.032),new T.MeshBasicMaterial({map:t,transparent:true}))}
 pn.add(btn);btn.position.set(0,-.30,.02);a(btn,cyl(.095,.105,.07,0,0,0,'#ffb800','z',48),new T.MeshStandardMaterial({vertexColors:true,roughness:.25,emissive:0xff9000,emissiveIntensity:.25}));a(pn,tor(.125,.016,0,-.30,.005,'#c41d17'),A.M.paint);
 const bt=ctex(256,256,c=>{c.fillStyle='#b3140e';c.translate(128,120);c.beginPath();c.arc(0,-20,46,Math.PI,0);c.lineTo(52,42);c.lineTo(70,60);c.lineTo(-70,60);c.lineTo(-52,42);c.closePath();c.fill();c.beginPath();c.arc(0,72,16,0,7);c.fill();c.beginPath();c.arc(0,-70,10,0,7);c.fill()});a(btn,new T.PlaneGeometry(.12,.12).translate(0,0,.0365),new T.MeshBasicMaterial({map:bt,transparent:true}));
 const hp=new T.Group();hp.add(C.hand);C.hand.scale.setScalar(.36);pn.add(hp);pn.userData.h=hp;C.hand.rotation.y=Math.PI;a(hp,cyl(.085,.10,.6,0,0,.02,'#a50d10','z'),A.M.matte);a(hp,cyl(.098,.098,.07,0,0,-.27,'#8d0a0c','z'),A.M.matte)}
// ---------- shots
const Y10=10*FH,E=u=>{u=Math.min(1,Math.max(0,u));return u*u*(3-2*u)};
const T0={snap:w(6)+.16,all:w(52)+.05,fall:w(55)-.10,grip:w(80)-.05,stop:w(82)+.10};
const nb={tau:[0,0,0,0,0,0],yb:Y10};const one=t=>({tau:[0,0,0,t,0,0],yb:Y10}),allb=(yb,t=9)=>({tau:[t,t,t,t,t,t],yb});
const look=(p,q,f)=>{cam.fov=f;cam.position.copy(p);cam.lookAt(q)};
const vF=6.2,yStop=5.5*FH; // falling part ends at yStop
const yF=t=>{if(t>=T0.stop)return yStop;if(t>=T0.grip){const D=T0.stop-T0.grip,u=T0.stop-t;return yStop+vF*u*u/(2*D)}return yStop+vF*(T0.stop-T0.grip)/2+vF*(T0.grip-t)};
const S=[
[0,t=>{const u=t/2.2;look(V(lerp(.35,.05,E(u)),Y10+lerp(1.7,1.52,u),lerp(5.0,3.25,E(u))),V(0,Y10+lerp(1.25,1.34,u),0),42);return{y:Y10,h:['tH0','tB0','bH0','bB0']}}],
[w(5),t=>{const u=(t-w(5))/1.7,s=t>T0.snap?(t-T0.snap)*.8:0;look(V(lerp(.75,.45,u),Y10+4.15,lerp(1.55,1.15,E(u))),V(.05,Y10+4.0+(s>0?.02*Math.sin(t*60)*Math.exp(-s*5):0),0),40);return{y:Y10-.05*ss(0,.15,s),b:one(s),h:['tH0','tB0','bH0','bB0'],flash:s>0&&s<.07?.7:0,rope:1,hide:1}}],
[w(9)-.02,t=>{const l=t-w(9)+.02;const j=.10*Math.exp(-l*6)*Math.sin(l*45);look(V(.0,Y10+1.5+j,lerp(2.75,2.3,l/.6)),V(0,Y10+1.42-j*.5,0),44);return{y:Y10-.12,b:one(5),h:['tH1','tB1','bH1','bB1'],fk:1,tx:-.34,bx:.36}}],
[w(10)-.05,t=>{const l=t-w(10)+.05,y=30-22*l;look(V(.45,y-lerp(9,2.2,E(l/1.9)),1.05),V(0,y+1,0),66);return{y,b:allb(Y10),h:['tH1','tB1','bH1','bB1'],v:-22,camv:1,fk:1}}],
[w(15)-.05,t=>{const l=t-w(15)+.05,y=34-15*l,j=t-w(19);const jy=j>0?Math.max(0,1.9*j-2.1*j*j):-.04*ss(-.35,0,j);look(V(-.5,y+1.5,lerp(3.9,3.3,l/1.7)),V(0,y+1.36,0),42);return{y,b:allb(Y10),h:['tH1','tB1','bH1','bB1'],v:-15,tr:1,ty:jy,fk:1}}],
[w(20)-.05,t=>{const l=t-w(20)+.05,y=lerp(6,Y10,E(l/1.15)),u=l/3.3;look(V(lerp(7,-5,E(u)),lerp(20,25,u),lerp(34,50,E(u))),V(0,lerp(22,20.8,u),0),48);return{y,b:nb,h:['tH0','tB0','bH0','bB0'],v:l<1.15?20:0,wide:1}}],
[w(28)-.05,t=>{const u=(t-w(28))/4.9,a=lerp(.75,-.55,E(u));look(V(Math.sin(a)*2.3,Y10+lerp(3.9,4.5,u),Math.cos(a)*2.3),V(0,Y10+3.75,0),44);return{y:Y10,b:nb,h:['tH0','tB0','bH0','bB0'],rope:1,cnt:t,hide:1}}],
[w(41)-.05,t=>{const u=(t-w(41))/2.8,f=1-ss(w(43)-.1,w(43)+.25,t);const op=[f,f,1,f,f,f];op.gold=t>w(43)-.05?2:-1;look(V(lerp(1.0,1.5,u),Y10+lerp(4.6,3.4,E(u)),lerp(2.4,5.6,E(u))),V(0,Y10+lerp(3.7,2.2,E(u)),0),46);return{y:Y10-.03*Math.sin(t*5)*ss(w(43),w(43)+.3,t),b:nb,op,h:['tH0','tB0','bH0','bB0'],rope:1}}],
[w(49)-.05,t=>{const l=t-w(49),n=[0,.13,.05,.31,.2,.4].map(d=>Math.max(0,t-T0.all-d*1.6));const sh=n.reduce((a,x)=>a+(x>0?Math.exp(-x*9):0),0);look(V(-.9+.02*sh*Math.sin(t*70),Y10+4.7,2.1),V(.02,Y10+3.95+.02*sh*Math.cos(t*63),0),46);return{y:Y10-.03*sh,b:{tau:n,yb:Y10},h:['tH1','tB1','bH1','bB1'],rope:1,flash:n.some(x=>x>0&&x<.04)?.45:0,hide:1}}],
[T0.fall,t=>{const l=t-T0.fall,y=Y10-7*l*l-2*l,v=-(14*l+2);look(V(.55,y+lerp(2.4,1.6,l),lerp(4.4,3.4,l/1.3)),V(0,y+1.45,0),46);return{y,b:allb(Y10,1+l),h:['tH1','tB1','bH1','bB1'],v,tr:1,fk:1}}],
[w(58)-.05,t=>{const l=t-w(58)+.05,u=l/3.65,a=lerp(-.75,-.12,E(u));look(V(-1.72+Math.sin(a)*2.6,TOP+lerp(1.7,1.0,u),.55+Math.cos(a)*2.6),V(-1.68,TOP+.62,.5),42);return{y:14,b:allb(Y10),h:['tH1','tB1','bH1','bB1'],g:[l*l*3.2+l*3,.22*ss(1.5,3.4,l),0],gov:1}}],
[w(67)-.05,t=>{const l=t-w(67)+.05,c=ss(w(71)-.08,w(71)+.10,t),a=32+(t<w(71)?l*26:26*(w(71)-w(67)+.05)+Math.min(.35,t-w(71))*8);look(V(-2.15+.02*c*Math.sin(t*80)*Math.exp(-(t-w(71))*5),TOP+.62,2.35),V(-1.78,TOP+lerp(.62,.38,E((t-w(70))/.7)),.55),lerp(38,32,E(l/2)));return{y:14,b:allb(Y10),h:['tH1','tB1','bH1','bB1'],g:[a,lerp(.35,1,ss(0,.8,l)),c],gov:1,flash:t>w(71)+.06&&t<w(71)+.12?.35:0}}],
[w(73)-.05,t=>{const y=yF(t),v=t<T0.grip?-vF:-vF*Math.max(0,(T0.stop-t)/(T0.stop-T0.grip));const k=ss(w(77),T0.grip,t),u=(t-w(73))/4;const s=t>T0.grip?.012*Math.exp(-Math.max(0,t-T0.stop)*6):0;look(V(lerp(.05,.42,E(u))+s*Math.sin(t*90),y-lerp(.95,.62,E(u)),lerp(1.75,1.12,E(u))),V(1.16,y-.33+s*Math.cos(t*77),0),42);return{y,b:allb(Y10),h:['tH1','tB1','bH1','bB1'],v,tr:1,jaw:k,spk:1,flash:t>T0.stop&&t<T0.stop+.07?.6:0}}],
[w(83)-.05,t=>{const l=t-w(83)+.05;look(V(lerp(-.9,-.3,E(l/1.2)),yStop+lerp(.2,1.2,E(l/1.2)),lerp(5.6,4.2,E(l/1.2))),V(0,yStop+1.1,0),46);return{y:yStop+.02*Math.exp(-l*5)*Math.sin(l*40),b:allb(Y10),h:['tH0','tB1','bH0','bB0'],jaw:1}}],
[w(87)-.05,t=>{const l=t-w(87)+.05,u=l/4.3,p=t>w(94)-.1;look(V(lerp(-.25,.2,u),yStop+1.5,lerp(2.9,p?2.35:2.6,E(u))),V(lerp(0,.08,u),yStop+1.38,0),42);return{y:yStop,b:allb(Y10),h:p?['tH2','tB0','bH1','bB2']:['tH2','tB0','bH0','bB0'],jaw:1,bz:p?.22:0,tx:-.36,bx:p?.30:.36}}],
[w(96)-.05,t=>{const l=t-w(96)+.05,u=l/5.2,Y=5*FH,j=t-w(107)+.05;const d=j>0?.42*E(j/.22)+.02*Math.exp(-j*6)*Math.sin(j*50):0;look(V(lerp(1.5,.7,E(u)),Y+lerp(1.75,1.35,u),lerp(6.6,4.9,E(u))),V(0,Y+lerp(1.05,.8,u),1.2),44);return{y:Y-.95-d,b:nb,h:j>0?['tH1','tB1','bH1','bB1']:['tH2','tB2','bH0','bB0'],land:1,tz:j>0?lerp(.72,.05,E(j/.3)):lerp(.1,.72,E((l-.8)/1.6)),tx:.1,bx:.62,bz:-.45,red:j>0?1:0}}],
[w(111)-.05,t=>{const l=t-w(111)+.05,u=l/2.4;look(V(lerp(.4,-.1,u),Y10+1.5,lerp(3.5,2.9,E(u))),V(0,Y10+1.33,0),42);return{y:Y10-1.4,yl:1.4,b:nb,h:['tH0','tB0','bH0','bB2'],calm:1,off:-1.4,tx:-.36,bx:.36}}],
[w(117)-.05,t=>{const l=t-w(117)+.05,u=l/2.2,p=ss(w(118)-.2,w(118)+.02,t)*(1-ss(w(119)+.1,w(119)+.6,t));look(V(PX+lerp(-.55,-.28,u),-.02,lerp(1.55,1.15,E(u))),V(PX+.02,-.12,0),44);return{y:Y10,b:nb,h:['tH0','tB0','bH0','bB0'],pan:p}}],
[w(122)-.05,t=>{const l=t-w(122)+.05,u=l/3.8,a=lerp(-.7,-.1,E(u));look(V(-1.72+Math.sin(a)*2.7,TOP+lerp(.4,1.3,u),.55+Math.cos(a)*2.7),V(-1.6,TOP+.65,.4),44);return{y:14,b:nb,h:['tH0','tB0','bH0','bB0'],g:[l*2.2,.05,0],gov:1}}],
[w(131)-.05,t=>{const l=t-w(131)+.05,u=l/3.2;look(V(lerp(.3,0,u),Y10+1.5,lerp(3.5,2.65,E(u))),V(0,Y10+1.40,0),42);return{y:Y10,b:nb,h:['tH0','tB0','bH0','bB2'],tx:-.33,bx:.33}}],
[54.62,null],[60.1]];
let bus=0;function setup(i,t){const o=S[i][1](t);let y=o.y;if(o.off){for(const q of[cam.position]){q.y+=o.off}cam.updateMatrixWorld()}
 car.position.y=y;cw.position.y=Math.max(-1.5,TOP-3.2-y);C.t.r.visible=C.b.r.visible=!(o.gov||o.pan!=null||o.spk||o.hide);C.t.set(o.h[0],o.h[1]);C.b.set(o.h[2],o.h[3]);const br=Math.sin(t*2.6),fr=o.fk?1:0;C.t.r.position.set(o.tx??-.44,1.53+(o.ty||0),o.tz??.02);C.b.r.position.set(o.bx??.44,1.53,o.bz??0);C.t.r.rotation.y=o.land?0:.24;C.b.r.rotation.y=o.land?0:-.24;
 C.t.hd.rotation.set(.03*br+fr*.05*Math.sin(t*31),.10*Math.sin(t*1.3)+fr*.07*Math.sin(t*27),.05*Math.sin(t*1.9+1)+fr*.05*Math.sin(t*35));C.b.hd.rotation.set(.03*Math.sin(t*2.2+1)+(o.h[3]=='bB2'?.05*Math.sin(t*7):0),.10*Math.sin(t*1.1+2)+fr*.07*Math.sin(t*25+1),.04*Math.sin(t*1.6)+fr*.05*Math.sin(t*33));
 C.t.bd.rotation.z=.012*br+fr*.03*Math.sin(t*22);C.b.bd.rotation.z=.012*Math.sin(t*2.2)+fr*.03*Math.sin(t*20+2);C.t.bd.scale.y=1+.006*br;
 ropes(y,o.b||nb,o.op);const j=o.jaw||0;for(const q of A.wd){q.position.z=q.userData.z*lerp(.115,.055,j);q.position.y=lerp(-.10,.03,j)}
 const g=o.g||[t*2,.05,0];A.gw.rotation.z=g[0];for(const q of A.fw)q.rotation.z=q.userData.a-1.2+g[1]*1.35;A.jw.forEach((q,k)=>q.position.x=-.42+(k?1:-1)*lerp(.09,.0,g[2]));A.sh.rotation.z=(o.v?-y:0)*1.6;
 if(o.spk)sparks(t,T0.grip-.02,T0.stop+.05,[[1.24,y-.2,.07],[1.24,y-.2,-.07],[1.24,y-.5,.09],[-1.24,y-.2,.07]],tb=>14*Math.max(.25,(T0.stop-tb)/(T0.stop-T0.grip)));else if(o.gov&&o.g[2]>0)sparks(t,w(71),w(71)+.28,[[-2.14,TOP+.15,.62]],()=>5);else{sp.count=0;sp.visible=false}
 ld.visible=!!o.land;pn.visible=o.pan!=null;if(o.pan!=null){btn.position.z=.02-.028*ss(.85,1,o.pan);pn.userData.h.position.set(.0,-.31,lerp(1.15,.80,o.pan))}
 const fk=o.fk?(h1(Math.floor(t*14),3)>.35?1:.25):1;cl.position.set(0,y+2.1,.35);cl.intensity=(o.red?3:3.6)*fk;cl.color.set(o.red?0xff3020:0xffd9a0);car.userData.lamp.color.set(o.red?0xff4030:0xfff0d0).multiplyScalar(1.15*fk);
 fl.position.set(cam.position.x-.5,cam.position.y+.25,cam.position.z*.75+.3);fl.intensity=o.wide?0:o.rope?7:o.pan!=null?3:o.spk?6:5.2;bl.position.set(cam.position.x+2,cam.position.y-.5,1.6);bl.intensity=o.wide?0:o.rope?11:o.spk?4:6;gl.intensity=o.gov?16:9;
 const f=o.wide?V(0,21,0):o.pan!=null?V(PX,0,0):o.gov?V(-1.6,TOP+.6,.4):V(0,cam.position.y,0),r=o.wide?24:o.gov||o.pan!=null?2.2:3.6;key.target.position.copy(f);key.position.copy(f).add(V(-9,14,20));const c=key.shadow.camera;c.left=c.bottom=-r;c.right=c.top=r;c.near=1;c.far=60;c.updateProjectionMatrix();key.intensity=o.wide?2.6:2.0;
 cam.updateProjectionMatrix();cam.updateMatrixWorld();return o}
const cv=document.createElement('canvas');cv.width=1080;cv.height=1920;document.body.append(cv);const cx=cv.getContext('2d',{alpha:false});cx.imageSmoothingQuality='high';const logo=await createImageBitmap(await(await fetch('logo.png')).blob());
const pvm=new T.Matrix4(),cvm=new T.Matrix4();
const{tx,big,chip,rr,pop,tag,lead}=X,YL='#ffd21f',WH='#fff',RD='#ff5a48';
const HD=(t,a,b,k,s,col=YL,s2,z=126)=>big(cx,t,a,b,56,250,c=>{for(const q of[s,s2])if(q)while(c.font=`800 condensed ${z}px An`,c.measureText(q).width>690)z-=2;c.font='700 condensed 46px An';const q=c.measureText(k).width;chip(c,k,q/2+30,0,46,'#e0161f');tx(c,s,0,160,z,col,{sw:.16,al:'left'});if(s2)tx(c,s2,0,160+z*1.08,z,WH,{sw:.16,al:'left'})});
function overlay(t,i,o,l){const c=cx,L=S.length-2;if(i==L){X.end(c,l,logo);return}
 if(o.red){const g=c.createRadialGradient(540,960,500,540,960,1150);g.addColorStop(0,'rgba(220,0,0,0)');g.addColorStop(1,`rgba(220,0,0,${.45+.25*Math.sin(t*16)})`);c.fillStyle=g;c.fillRect(0,0,1080,1920)}
 {const p=[[300,900],[780,1040],[320,1330],[760,820],[540,1650]][Math.floor(t/5)%5];c.globalAlpha=.34;tx(c,'ભારત સેતુ ન્યૂઝ',p[0],p[1],36,WH,{st:null,w:600});c.globalAlpha=1}
 c.save();c.shadowColor='rgba(0,0,0,.45)';c.shadowBlur=18;c.shadowOffsetY=4;c.drawImage(logo,794,176,240,184);c.restore();
 HD(t,.02,w(5)-.05,'10મો માળ','લિફ્ટમાં',WH,'તમે છો!');HD(t,T0.snap,w(9)-.05,'તડાક!','તાર તૂટ્યો!',RD);big(c,t,w(9),w(10)-.06,540,560,c=>tx(c,'હવે?',0,0,300,YL));
 HD(t,w(10),w(15)-.06,'ફિલ્મમાં','લિફ્ટ સીધી',WH,'નીચે!');HD(t,w(15),w(20)-.05,'ફિલ્મમાં','હીરો કૂદે!',WH);
 if(t>w(19)+.12&&t<w(20)-.05){const k=pop((t-w(19)-.12)/.18);c.save();c.translate(540,1230);c.rotate(-.16);c.scale(1.5-.5*k,1.5-.5*k);c.lineWidth=14;c.strokeStyle='#e0161f';c.fillStyle='rgba(255,255,255,.93)';c.beginPath();c.roundRect(-290,-105,580,200,26);c.fill();c.stroke();tx(c,'સાવ ખોટું!',0,38,136,'#e0161f',{st:null,sh:0});c.restore()}
 HD(t,w(20),w(24)-.05,'અસલમાં','સાચું શું થાય?');HD(t,w(24),w(28)-.05,'ચાલો સમજીએ','3D એનિમેશનથી');
 HD(t,w(28),w(37)-.05,'પહેલી વાત','એક તાર પર',WH,'લટકતી જ નથી!',112);if(o.cnt&&t>=w(37)-.05){const n=Math.min(6,1+Math.floor((t-w(37)+.05)/.16));HD(t,w(37)-.05,w(41)-.05,'લિફ્ટમાં','4થી 8 તાર',YL,null,160);for(let k=0;k<n;k++){const p=V(rx(k),o.y+3.35+.12*(k%2),0).project(cam);c.save();c.translate((p.x+1)*540,(1-p.y)*960);const q=pop((t-w(37)+.05-k*.16)/.2);c.scale(q,q);c.beginPath();c.arc(0,0,40,0,7);c.fillStyle='#e0161f';c.fill();c.lineWidth=5;c.strokeStyle='#fff';c.stroke();tx(c,''+(k+1),0,18,54,WH,{st:null,sh:0});c.restore()}}
 HD(t,w(41),w(49)-.05,'ફક્ત 1 તાર','આખી લિફ્ટ',YL,'ઝીલી લે!');HD(t,w(49),w(52)-.05,'હવે','માની લો...',WH);HD(t,w(52)-.03,T0.fall,'જો આમ થાય?','બધા તાર',RD,'તૂટ્યા!');
 if(o.tr&&i==9){const n=Math.max(0,Math.round(o.y/FH));big(c,t,T0.fall,w(58)-.05,60,430,c=>{chip(c,'માળ',70,-190,46,'#e0161f');tx(c,''+n,0,0,250,RD,{al:'left',sw:.12})})}
 HD(t,w(58),w(64)-.05,'ઉપર બેઠો છે','ચોકીદાર!');HD(t,w(64),w(67)-.05,'નામ એનું','ગવર્નર');HD(t,w(67),w(70)-.05,'ઝડપ વધી','વજન બહાર ફેંકાય',WH,null,104);HD(t,w(70)-.02,w(73)-.05,'તરત જ','બ્રેક ખેંચે!');
 HD(t,w(73),T0.stop,'લિફ્ટ નીચે','લોખંડી જડબાં');if(o.spk&&t<T0.stop){const p=V(1.2,o.y-.42,.25).project(cam);lead(c,t<w(78)?'જડબાં':'પાટો પકડ્યો',[(p.x+1)*540,(1-p.y)*960],-330,210,ss(w(76),w(76)+.3,t),YL,50)}
 big(c,t,T0.stop,w(83)-.05,540,620,c=>tx(c,'ખચાક!',0,0,270,YL));HD(t,w(83),w(87)-.05,'લિફ્ટ','ત્યાં જ ઊભી!');
 HD(t,w(87),w(92)-.05,'તો પછી','ખરો ખતરો?',RD);HD(t,w(92),w(94)-.05,'ખતરો','તાર નહીં!',WH);HD(t,w(94)-.02,w(96)-.05,'ખરો ખતરો','તમારી',WH,'ઉતાવળ!',140);
 HD(t,w(96),w(99)-.05,'લિફ્ટ','અધવચ્ચે અટકી',WH,null,112);HD(t,w(99),w(105)-.05,'આ ભૂલ ન કરો','કૂદવા ગયા...',RD);HD(t,w(105),w(111)-.05,'ત્યાં જ','લિફ્ટ ચાલી તો?',RD,null,116);
 HD(t,w(111),w(117)-.05,'અટકો તો','અંદર જ રહો');HD(t,w(117),w(119)-.05,'પહેલું કામ','એલાર્મ દબાવો');HD(t,w(119),w(122)-.05,'પછી','મદદની રાહ જુઓ',YL,null,112);
 HD(t,w(122),w(127)-.05,'પણ ચોકીદાર','જાગે ક્યારે?',WH);HD(t,w(127),w(131)-.05,'સમયસર','ચેકિંગ થાય તો!');HD(t,w(131),w(138)-.05,'તમારી લિફ્ટ','છેલ્લે ક્યારે',WH,'ચેક થઈ હતી?',118);HD(t,w(138),54.6,'જવાબ આપો','કોમેન્ટમાં કહો');
 c.globalAlpha=.75;tx(c,'સાંકેતિક 3D ગ્રાફિક્સ',46,1880,28,WH,{al:'left',st:null,w:500});c.globalAlpha=1;X.caps(c,t)}
function draw(t){let i=S.length-2;while(i>0&&t<S[i][0]-1e-6)i--;const l=t-S[i][0];if(!S[i][1]){overlay(t,i,{},l);return}
 const P=mP.uniforms;const dt=1/30;const o0=setup(i,Math.max(S[i][0],t-dt)),y0=o0.y;pvm.multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse);const o=setup(i,t);cvm.multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse);P.iV.value.copy(cvm).invert();P.pV.value.copy(pvm);P.seed.value=t*30%97;P.flash.value=o.flash||0;
 P.bv.value.set(0,o.y-y0,0);P.bx.value.set(o.v&&!o.wide?(o.spk?1.42:1.13):0,o.y-1.0,o.y+3.1,0);P.mb.value=.6;P.bl.value=.30;P.ex.value=o.wide?1.25:1.0;P.vig.value=.55;P.sat.value=1.14;
 R.shadowMap.needsUpdate=true;R.setRenderTarget(rt);R.setClearColor(0,1);R.clear();R.render(sc,cam);blur(rt,b1,b2,1.2,1.15);mB.uniforms.t.value=b1.texture;blur(b1,b3,b4,1.4,0);pass(mP,null);cx.drawImage(R.domElement,0,0,1080,1920);overlay(t,i,o,l)}
window.frame=t=>{draw(t);return cv.toDataURL('image/jpeg',.93)};window.ready=1;
window.cover=async kind=>{const c=cx,I=S.length-1;draw(4.40);mP.uniforms.mb.value=0;pass(mP,null);const i=S.findIndex((s,k)=>k<I-1&&4.12<S[k+1][0]);const o=S[i][1];S.push(0);S.pop();const H=1920,W=1080;R.setRenderTarget(null);c.drawImage(R.domElement,0,0,W,H);
 let g=c.createLinearGradient(0,0,0,900);g.addColorStop(0,'rgba(10,14,30,.92)');g.addColorStop(.55,'rgba(10,14,30,.55)');g.addColorStop(1,'rgba(10,14,30,0)');c.fillStyle=g;c.fillRect(0,0,W,900);g=c.createLinearGradient(0,1250,0,1920);g.addColorStop(0,'rgba(10,14,30,0)');g.addColorStop(1,'rgba(10,14,30,.85)');c.fillStyle=g;c.fillRect(0,1250,W,670);
 c.drawImage(logo,790,150,250,192);const m=(s,x,y,z,col,al='left')=>{while(c.font=`800 condensed ${z}px An`,c.measureText(s).width>(al=='left'?700:980))z-=2;tx(c,s,x,y,z,col,{al,sw:.17})};
 m('લિફ્ટનો',56,330,170,WH);m('તાર તૂટે તો?',540,610,262,YL,'center');
 c.fillStyle='#e0161f';c.beginPath();c.roundRect(70,1400,940,190,40);c.fill();c.font='800 condensed 128px An';c.textAlign='center';c.fillStyle='#fff';c.fillText('લિફ્ટ પડે કે નહીં?',540,1540);return cv.toDataURL('image/jpeg',.94)};
