import * as T from './three.module.js';import{U,B,INK,nid,rnd,tex}from'./kit.js';import{person}from'./big.js';import{end}from'./text.js';
const Q=new URLSearchParams(location.search);
const W=+new URLSearchParams(location.search).get('w'),H=W*16/9,SS=1.25,RW=Math.round(W*SS),RH=Math.round(H*SS),K=W/1080;
await Promise.all(['800 40px An','700 40px An','800 condensed 40px An','700 condensed 40px An'].map(f=>document.fonts.load(f,'ભારત A1')));const im=async n=>{const i=new Image();i.src=n;await i.decode();return i};const logoE=await im('logo_end.png'),logoB=await im('logo.png');
const R=new T.WebGLRenderer({preserveDrawingBuffer:true,antialias:false});R.setSize(RW,RH,false);R.outputColorSpace=T.LinearSRGBColorSpace;
const S=new T.Scene(),C=new T.PerspectiveCamera(58,9/16,.12,700);U.gap.value=9999;
// targets + ink pass
const rt=new T.WebGLRenderTarget(RW,RH,{count:2,type:T.HalfFloatType,minFilter:T.NearestFilter,magFilter:T.NearestFilter});rt.depthTexture=new T.DepthTexture(RW,RH,T.FloatType);
const pm=new T.ShaderMaterial(PMAT());
function PMAT(){return{glslVersion:T.GLSL3,depthTest:false,depthWrite:false,vertexShader:'out vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',uniforms:{a:{value:rt.textures[0]},b:{value:rt.textures[1]},z:{value:rt.depthTexture},px:{value:new T.Vector2(1/RW,1/RH)},s:{value:RW/1080},iV:{value:new T.Matrix4()},cam:U.cam,night:{value:0},boil:{value:0}},
fragmentShader:`precision highp float;in vec2 u;out vec4 o;uniform sampler2D a,b,z;uniform vec2 px;uniform float s,night,boil;uniform mat4 iV;uniform vec3 cam;
float h(vec2 p){return fract(sin(dot(p,vec2(12.98,78.23)))*43758.54);}float n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
float D(vec2 q){float d=texture(z,q).x;return .12*400./(400.-d*(399.88));}
vec3 un(vec2 e){vec3 n=vec3(e.x,1.-abs(e.x)-abs(e.y),e.y);if(n.y<0.){vec2 t=(1.-abs(n.zx))*vec2(n.x>=0.?1.:-1.,n.z>=0.?1.:-1.);n.xz=t;}return normalize(n);}
float E(vec2 q,float r,float m){vec4 c=texture(b,q);float d=D(q),e=0.;bool sk=texture(z,q).x>=1.;vec3 n=un(c.xy);for(int i=0;i<4;i++){float an=float(i)*.7854;vec2 w=vec2(cos(an),sin(an))*r*px;vec4 p=texture(b,q+w),g=texture(b,q-w);float d1=D(q+w),d2=D(q-w);
 if(m<.5){if(abs(p.z-c.z)>.4||abs(g.z-c.z)>.4)e=1.;if(!sk&&abs(d1+d2-2.*d)>.035*d+.05)e=1.;}
 else if(!sk){if(abs(p.w-c.w)>.4||abs(g.w-c.w)>.4)e=max(e,.85);if(dot(n,un(p.xy))<.72||dot(n,un(g.xy))<.72)e=max(e,.9);}}return e;}
void main(){vec2 j=(vec2(n2(u*vec2(34.,60.)+boil),n2(u*vec2(34.,60.)+40.+boil))-.5)*2.6*s*px;vec2 q=u+j;vec3 c=texture(a,u).rgb;float raw=texture(z,u).x;
 vec4 fw=iV*vec4(u*2.-1.,1.,1.);vec3 r=normalize(fw.xyz/fw.w-cam);if(raw>=1.){float t=clamp(r.y*1.7+.05,0.,1.);c=mix(vec3(.96,.87,.83),vec3(.78,.83,.93),t);vec2 k=vec2(atan(r.x,-r.z)*5.,r.y*13.);float f=n2(k*1.1)*.55+n2(k*2.4)*.3+n2(k*5.)*.15;c=mix(c,vec3(.97,.95,.95),smoothstep(.55,.68,f)*smoothstep(.1,.3,r.y)*.6);}
 float d=D(u);float e=max(E(q,1.9*s,0.),E(q,1.05*s,1.));if(raw>=1.)d=min(d,min(min(D(q+vec2(2.*s,0.)*px),D(q-vec2(2.*s,0.)*px)),min(D(q+vec2(0.,2.*s)*px),D(q-vec2(0.,2.*s)*px))));
 e*=1.-.78*smoothstep(28.,110.,d);float em=clamp(texture(a,u).a-1.,0.,1.);vec3 nc=c*vec3(.13,.18,.36)+vec3(.012,.018,.05);if(raw>=1.){nc=mix(vec3(.17,.19,.36),vec3(.05,.07,.17),clamp(r.y*1.6,0.,1.));vec2 sp=vec2(atan(r.x,-r.z)*40.,r.y*44.);vec2 si=floor(sp);float sv=h(si);if(sv>.955&&length(fract(sp)-.5-.3*(vec2(h(si+3.),h(si+7.))-.5))<.07)nc+=.65;}c=mix(c,nc,night*(1.-em));c=mix(c,vec3(.115,.10,.14),e);
 c*=.985+.03*n2(gl_FragCoord.xy/s*.6);o=vec4(c,1.);}`}}
const fq=new T.Mesh(new T.PlaneGeometry(2,2),pm);fq.frustumCulled=false;const fsn=new T.Scene();fsn.add(fq);const fc=new T.OrthographicCamera(-1,1,1,-1,0,1);
const cv=document.createElement('canvas');cv.width=W;cv.height=H;const X=cv.getContext('2d');X.imageSmoothingQuality='high';
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=(a,b,t)=>{t=cl((t-a)/(b-a));return t*t*(3-2*t)},mix=(a,b,t)=>a+(b-a)*t,mx=(a,b,k)=>a.map((v,i)=>mix(v,b[i],k)),back=t=>{t=cl(t);return 1+2.7*(t-1)**3+1.7*(t-1)**2};
const PJ=(x,y,z)=>{const v=new T.Vector3(x,y,z).project(C);return[(v.x+1)*540,(1-v.y)*960]};
function chip(t,y,a,o={}){if(a<=0)return;let f=o.f||70;X.save();X.translate(o.x||540,y);const s=back(a);X.scale(s,s);X.rotate(o.r||0);X.font=`800 ${f}px An`;while(X.measureText(t).width>900)X.font=`800 ${--f}px An`;const w=X.measureText(t).width+f*1.1,h=f*1.62;X.beginPath();X.roundRect(-w/2+7,-h/2+8,w,h,16);X.fillStyle='rgba(29,26,36,.28)';X.fill();X.beginPath();X.roundRect(-w/2,-h/2,w,h,16);X.fillStyle=o.bg||'#ffe07a';X.fill();X.lineWidth=6;X.strokeStyle=INK;X.stroke();X.fillStyle=o.c||INK;X.textAlign='center';X.textBaseline='middle';X.fillText(t,0,f*.09);X.restore()}
const RC={bg:'#e2483b',c:'#fff'},WC={bg:'#fff8e6'},GC={bg:'#3f9a6b',c:'#fff'};
function arrow(p,q,a,w=26,col='#ffd84f'){if(a<=0)return;const e=[mix(p[0],q[0],a),mix(p[1],q[1],a)],l=Math.hypot(e[0]-p[0],e[1]-p[1]);X.save();X.translate(...p);X.rotate(Math.atan2(q[1]-p[1],q[0]-p[0]));const hh=w*1.9,n=Math.max(0,l-hh);X.beginPath();X.moveTo(0,-w/2);X.lineTo(n,-w/2);X.lineTo(n,-w*1.15);X.lineTo(l,0);X.lineTo(n,w*1.15);X.lineTo(n,w/2);X.lineTo(0,w/2);X.closePath();X.fillStyle=col;X.fill();X.lineJoin='round';X.lineWidth=6;X.strokeStyle=INK;X.stroke();X.restore()}
const ring=(p,r,a)=>{if(a<=0)return;X.beginPath();X.save();X.translate(p[0],p[1]);X.moveTo(r,0);for(let i=1;i<=72;i++){const q=i/72*6.2832*a;X.lineTo(Math.cos(q)*r,Math.sin(q)*r)}X.restore();X.lineJoin='round';X.lineWidth=17;X.strokeStyle=INK;X.stroke();X.lineWidth=9;X.strokeStyle='#ffd84f';X.stroke()};

const stamp=(s,p,a,rot=-.16,col='#d9231c',f=190)=>{if(a<=0)return;const k=1+1.6*(1-cl(a))**2;X.save();X.globalAlpha=cl(a*2);X.translate(...p);X.rotate(rot);X.scale(k,k);X.font=`800 ${f}px An`;const W0=X.measureText(s).width+90;X.fillStyle='rgba(255,248,230,.92)';X.strokeStyle=col;X.lineWidth=16;X.beginPath();X.roundRect(-W0/2,-f*.82,W0,f*1.5,26);X.fill();X.stroke();X.fillStyle=col;X.textAlign='center';X.textBaseline='middle';X.fillText(s,0,f*.02);X.restore()};
const glow=(p,r,c,a)=>{if(a<=0)return;X.save();X.globalCompositeOperation='lighter';const g=X.createRadialGradient(...p,0,...p,r);g.addColorStop(0,c);g.addColorStop(1,'rgba(0,0,0,0)');X.globalAlpha=a;X.fillStyle=g;X.fillRect(p[0]-r,p[1]-r,2*r,2*r);X.restore()};
const add=o=>(S.add(o),o);const G=(x)=>{const g=new T.Group();g.position.x=x;return add(g)};
const lathe=(b,pts,col,g,sub=0,ph=0,len=6.2832,x=0,y=0,z=0)=>b.geo(new T.LatheGeometry(pts.map(p=>new T.Vector2(p[0],p[1])),48,ph,len),new T.Matrix4().setPosition(x,y,z),col,g,sub);
const M=(f)=>{const b=new B();f(b);return b.mesh()};
const ball=(r,col,sub=0)=>M(b=>b.geo(new T.SphereGeometry(r,14,10),null,col,nid(),sub));
const STEEL='#c3cbd8',RIM='#e8edf4',BLK='#35313f',RED='#e2483b',YEL='#f2bf3f';
// ---- kitchen shell
function kitchen(gx){const K0=G(gx);const t=tex(1024,1024,(x,w,h)=>{x.fillStyle='#f3e3cc';x.fillRect(0,0,w,h);for(let i=0;i<8;i++)for(let j=0;j<8;j++){x.fillStyle=(i+j)%2?'#f6ead8':'#efdcc0';x.fillRect(i*128+3,j*128+3,122,122)}});
 const w=new B();w.quad([-14,-6,-3.6],[14,-6,-3.6],[14,16,-3.6],[-14,16,-3.6],'#fff',nid());K0.add(w.mesh(t));
 K0.add(M(b=>{const c=nid();b.box(0,-.6,-.5,22,.5,6,'#8d6a55',c);b.box(0,-.34,-.5,22,.06,6,'#b08a6e',nid(),1);b.box(0,-3.8,-.4,21,6,5.4,'#5f8f86',nid());for(const x of[-6,-2,2,6])b.box(x,-2.2,2.4,.9,.18,.1,YEL,nid(),1);b.box(0,-7,0,30,.4,20,'#8a7d6e',nid());
  b.box(-4.4,5.6,-3.1,4.6,.22,1,'#8d6a55',nid());[[-6,YEL],[-4.9,RED],[-3.8,'#3f9a6b'],[-2.8,'#5b9bd0']].forEach(([x,c],i)=>{b.cyl(x,6.25,-3.1,.42,.42,1.05,c,nid(),0);b.cyl(x,6.85,-3.1,.3,.3,.2,BLK,nid(),1)})}));
 return K0}
const flame=[];
function stove(p){p.add(M(b=>{const s=nid();b.box(0,0,0,4.6,.55,3.4,'#6d667c',s);b.box(0,.3,0,4.3,.06,3.1,'#8d8799',nid(),1);b.cyl(0,.4,0,1.15,1.15,.16,BLK,nid(),0,'y',32);for(const x of[-1.3,0,1.3])b.cyl(x,-.02,1.75,.22,.22,.2,BLK,nid(),0,'z')}));
 const f=new T.Group();for(let i=0;i<22;i++){const a=i/22*6.2832,m=M(b=>{b.geo(new T.ConeGeometry(.13,.42,8),null,'#4f9dff',nid(),50);b.geo(new T.ConeGeometry(.06,.22,8),new T.Matrix4().setPosition(0,-.08,.02),'#c9ecff',nid(),50)});m.position.set(Math.sin(a)*1.25,.62,Math.cos(a)*1.25);f.add(m)}p.add(f);flame.push(f)}
// ---- cooker
function lidParts(cut){const ph=cut?1.5708:0,len=cut?3.1416:6.2832,g=new T.Group();g.add(M(b=>{const l=nid();lathe(b,[[1.78,0],[1.76,.14],[1.35,.34],[.75,.46],[.2,.5]],STEEL,l,0,ph,len);lathe(b,[[1.8,-.02],[1.82,.06],[1.76,.16]],RIM,l,1,ph,len);
  b.box(2.35,.2,0,1.5,.2,.5,BLK,nid(),0);b.box(-1.95,.16,0,.55,.16,.5,BLK,nid(),0)}));
 // vent pipe
 g.add(M(b=>{lathe(b,[[.2,.45],[.2,1.05],[.28,1.05],[.28,.48],[.42,.46]],'#9aa3b5',nid(),0,cut?1.5708:0,cut?3.1416:6.2832)}));
 const wt=M(b=>{const w=nid();b.cyl(0,.2,0,.46,.42,.36,RED,w,0,'y',24);b.cyl(0,.46,0,.3,.34,.18,RED,w,1,'y',24);b.cyl(0,.62,0,.12,.14,.18,BLK,w,2)});wt.position.y=1.0;g.add(wt);
 const valve=new T.Group();valve.position.set(-.95,.4,.15);valve.add(M(b=>{b.cyl(0,.06,0,.26,.26,.14,'#9aa3b5',nid(),0,'y',20)}));const cap_=M(b=>{const v=nid();b.cyl(0,.22,0,.18,.18,.2,YEL,v,0);b.cyl(0,.35,0,.08,.1,.08,BLK,v,1)});valve.add(cap_);g.add(valve);
 g.userData={wt,valve,cap:cap_};return g}
function cooker(cut){const ph=cut?1.5708:0,len=cut?3.1416:6.2832,g=new T.Group();
 g.add(M(b=>{const s=nid();lathe(b,[[0,.02],[1.45,.02],[1.62,.22],[1.62,1.9],[1.72,2.0]],STEEL,s,0,ph,len);if(cut){lathe(b,[[1.5,.14],[1.5,1.95]],'#9aa3b5',nid(),1,ph,len);b.box(0,.08,-.6,2.8,.12,1.3,'#9aa3b5',nid(),1);for(const x of[-1.56,1.56])b.box(x,1.02,0,.12,1.9,.08,RED,nid(),2);b.box(0,.06,0,3.1,.12,.08,RED,nid(),2)}
  lathe(b,[[1.66,.55],[1.64,.75]],'#8d95a8',nid(),3,ph,len);b.box(2.3,1.72,0,1.5,.24,.5,BLK,nid(),0);b.box(-1.9,1.72,0,.55,.2,.5,BLK,nid(),0)}));
 const gk=M(b=>b.geo(new T.TorusGeometry(1.66,.085,10,56,len),new T.Matrix4().makeRotationX(Math.PI/2).premultiply(new T.Matrix4().makeRotationY(cut?0:0)).setPosition(0,2.0,0),BLK,nid()));if(cut)gk.geometry.rotateY(0),gk.geometry.translate(0,-2,0),gk.geometry.scale(1,1,-1),gk.geometry.translate(0,2,0);g.add(gk);
 const lid=lidParts(cut);lid.position.y=2.06;g.add(lid);g.userData={lid,...lid.userData};return g}
// particle pools
const pool=(p,n,r,col,sub)=>{const a=[];for(let i=0;i<n;i++){const m=ball(r,col,sub);m.visible=false;p.add(m);a.push({m,s:rnd(),q:rnd(),w:rnd()})}return a};
function jet(a,o,d,t,on,len=3,sp=1.6){a.forEach((q,i)=>{q.m.visible=on>0;if(!on)return;const p=(t*sp+i/a.length)%1,j=p*.5;q.m.position.set(o[0]+d[0]*p*len+(q.s-.5)*j*2,o[1]+d[1]*p*len+(q.q-.5)*j,o[2]+d[2]*p*len+(q.w-.5)*j*2);q.m.scale.setScalar((.5+p*2.2)*(p>.85?(1-p)/.15:1)*Math.min(1,on))})}
// ==== set 1: closed cooker on stove
const A=kitchen(0);stove(A);const cA=cooker(0);cA.position.y=.72;A.add(cA);const jA=pool(A,46,.14,'#ffffff',50),jV=pool(A,36,.1,'#ffffff',50),jG=pool(A,40,.11,'#ffffff',50);
const bulge=M(b=>b.geo(new T.TorusGeometry(.5,.13,12,32,Math.PI),new T.Matrix4().makeRotationX(Math.PI/2),BLK,nid()));cA.add(bulge);bulge.position.set(0,2.02,1.72);
const slot=M(b=>b.box(0,0,0,1.0,.2,.08,'#241f2c',nid()));slot.position.set(0,2.08,1.79);cA.add(slot);
const nail=M(b=>{const n=nid();b.cyl(0,.5,0,.07,.07,.9,'#7b6f66',n);b.cyl(0,.98,0,.2,.2,.1,'#7b6f66',n,1)});cA.userData.valve.add(nail);
// ==== set 2: cutaway
const Bc=kitchen(100);stove(Bc);const cB=cooker(1);cB.position.y=.72;Bc.add(cB);
const water=M(b=>{const w=nid();lathe(b,[[0,0],[1.49,0],[1.49,1],[0,1]],'#5aa9d6',w,0,1.5708,3.1416);b.quad([-1.49,0,0],[1.49,0,0],[1.49,1,0],[-1.49,1,0],'#6fbbe6',w,1)});water.position.set(0,.18,0);cB.add(water);
const dal=pool(cB,90,.09,'#f2a72f',0),bub=pool(cB,30,.06,'#dff3ff',50),stm=pool(cB,70,.08,'#ffffff',50),jB=pool(cB,36,.1,'#ffffff',50),foam=pool(cB,26,.09,'#fff6d8',0);
const grain=ball(.17,'#ff7a1f');cB.add(grain);
// ==== set 3: open pot
const P=kitchen(200);stove(P);P.add(M(b=>{const s=nid();lathe(b,[[0,.02],[1.4,.02],[1.6,.3],[1.65,1.7],[1.78,1.76]],STEEL,s,0,0,6.2832,0,.72,0);lathe(b,[[1.55,.3],[1.6,1.7]],'#9aa3b5',nid(),1,0,6.2832,0,.72,0);b.cyl(0,1.95,0,1.52,1.55,.2,'#5aa9d6',nid(),0,'y',40);for(const s of[-1,1])b.box(s*1.85,2.2,0,.45,.14,.6,BLK,nid())}));
const pB=pool(P,34,.09,'#dff3ff',50),pS=pool(P,50,.14,'#ffffff',50);
// ==== set 4: checking the lid
const L4=kitchen(300);const lid4=lidParts(0);lid4.scale.setScalar(1.25);lid4.position.set(.55,3.2,0);L4.add(lid4);lid4.userData.wt.visible=false;
const man4=person({shirt:'#5b9bd0',pant:'#35313f',pose:'point'});man4.scale.setScalar(2.4);man4.position.set(-1.75,-1.5,2.0);man4.rotation.y=.5;L4.add(man4);
// ==== set 5: ending
const E5=kitchen(400);stove(E5);const c5=cooker(0);c5.position.y=.72;E5.add(c5);const man5=person({shirt:'#f0694c',pant:'#35313f',pose:'think'});man5.scale.setScalar(3);man5.position.set(-2.1,-1.5,2.0);man5.rotation.y=.3;E5.add(man5);
function gauge(x,y,v,a){if(a<=0)return;X.save();X.translate(x,y);const k=back(a);X.scale(k,k);X.beginPath();X.arc(0,0,150,0,7);X.fillStyle='#fff8e6';X.fill();X.lineWidth=10;X.strokeStyle=INK;X.stroke();[['#3f9a6b',.75,1.25],['#f2bf3f',1.25,1.75],['#e2483b',1.75,2.25]].forEach(([c,p,q])=>{X.beginPath();X.arc(0,0,112,p*Math.PI,q*Math.PI);X.lineWidth=34;X.strokeStyle=c;X.stroke()});
 const an=(.75+1.5*cl(v))*Math.PI+Math.sin(v*40+performance.now()*0)*.0;X.rotate(an);X.beginPath();X.moveTo(-18,-12);X.lineTo(118,0);X.lineTo(-18,12);X.closePath();X.fillStyle=INK;X.fill();X.rotate(-an);X.beginPath();X.arc(0,0,20,0,7);X.fill();X.fillStyle=INK;X.font='800 52px An';X.textAlign='center';X.textBaseline='middle';X.fillText('દબાણ',0,92);X.restore()}
const cross=(p,r,a)=>{if(a<=0)return;X.save();X.translate(...p);const k=back(a);X.scale(k,k);X.lineCap='round';for(const[w,c]of[[62,INK],[42,'#e2202a']]){X.lineWidth=w;X.strokeStyle=c;X.beginPath();X.moveTo(-r,-r);X.lineTo(r,r);X.moveTo(r,-r);X.lineTo(-r,r);X.stroke()}X.restore()};
const tick=(p,a)=>{if(a<=0)return;X.save();X.translate(...p);const k=back(a);X.scale(k,k);X.lineCap='round';X.lineJoin='round';for(const[w,c]of[[56,INK],[36,'#3fbf6b']]){X.lineWidth=w;X.strokeStyle=c;X.beginPath();X.moveTo(-90,0);X.lineTo(-25,65);X.lineTo(100,-75);X.stroke()}X.restore()};
const TE=61.15;let gk_=0;
const c=[0,2.7,4.0,6.2,10.15,11.75,16.8,18.8,20.6,22.5,25.9,27.25,31.75,33.65,37.7,43.55,48.5,51.9,53.9,57.0,TE];
window.frame=t=>{if(t>=TE){X.setTransform(K,0,0,K,0,0);X.globalAlpha=1;end(X,t-TE,logoE,Q.get('yt')?'સબસ્ક્રાઇબ કરો: ભારત સેતુ':'ફોલો કરો: ભારત સેતુ ન્યૂઝ');return cv.toDataURL('image/jpeg',.95)}
 gk_=0;let n=0;while(n<c.length-2&&t>=c[n+1])n++;const u=t-c[n],len=c[n+1]-c[n],e=ss(0,len,u),E=c[n+1];
 let set=A,cam,look=[0,2.4,0],fov=58,shk=0,red=0;const draw=[];
 const tag=(s,a,b,o={})=>{if(t>=a&&t<b)draw.push(()=>chip(s,o.y||1420,ss(a,a+.25,t),o))};
 // defaults
 const W4=cA.userData,WB=cB.userData;let lidY=2.06,wtA=0,vPop=0,nl=0,bg=0,slotOn=0,jetA=0,jetV=0,jetG=0,shake=0,lv=1.05,press=0,jetB=0,wtB=0,nStm=0,gz=0,foamK=0;
 switch(n){
 case 0:cam=mx([3.4,5.2,10.6],[2,4.8,9.4],e);if(window.CVR){cam=[2.4,6,11.2];look=[0,3.6,0]}wtA=1;jetA=(Math.sin(t*3.2)>-.7)?1:0;tag('રોજ સીટી મારતું કૂકર',.15,E,{f:84});break;
 case 1:cam=mx([1.6,4.4,9],[.6,3.8,7.6],ss(0,.5,u));shake=.09;red=.18+.12*Math.sin(t*18);draw.push(()=>stamp('બોમ્બ?',[430,430],ss(0,.3,u),-.14,'#d9231c',200));tag('ક્યારે બની જાય?',c[1],E,{f:100,...RC});break;
 case 2:{const a=-.6+e*1.1;cam=[Math.sin(a)*10,4.8,Math.cos(a)*10]}tag('ચાલો સમજીએ',c[2],E,{f:80,y:1330});tag('3D એનિમેશનથી',c[2]+.25,E,{f:100,...GC,y:1480});break;
 case 3:set=P;cam=mx([201.5,6.4,10],[200.5,6,9.4],e);look=[200,2.9,0];tag('ખુલ્લું તપેલું',c[3],7.4,{f:84});tag('પાણી 100° એ ઊકળે',7.4,E,{f:88});tag('વરાળ ઊડી જાય',8.6,E,{f:80,...GC,y:1570});draw.push(()=>{const a=ss(8.5,9.1,t);for(const x of[330,540,750])arrow([x,640],[x+(x-540)*.45,380],a)});break;
 case 4:cam=[0,4.8,10];lidY=mix(5.4,2.06,ss(0,.75,u));if(u>.75)lidY+=Math.max(0,.12-(u-.75)*.5);tag('કૂકરમાં ઢાંકણું બંધ!',c[4]+.5,E,{f:88,...RC});break;
 case 5:set=Bc;cam=mx([101.2,5,10.6],[100,4.4,9.6],e);look=[100,2.3,0];press=ss(0,4,u);nStm=press;gz=.08+.55*press;tag('વરાળ પુરાય',c[5],13.0,{f:90});tag('દબાણ વધે',13.0,14.4,{f:96,...RC});tag('પાણી આશરે '+Math.round(mix(100,120,ss(14.4,15.9,t)))+'°',14.4,E,{f:94,bg:'#ffe07a'});draw.push(()=>{const a=ss(13,13.5,t);for(const x of[400,680])arrow([x,800+Math.sin(t*6)*12],[x,960+Math.sin(t*6)*12],a,30,'#ff8a5c')});break;
 case 6:set=Bc;cam=mx([99,4,8.2],[100,3.6,7.4],e);look=[100,1.9,0];press=1;nStm=1;gz=.63;tag('દાળ ઝટપટ ચડે!',c[6],E,{f:104,...GC});break;
 case 7:set=Bc;cam=mx([100,4.4,9.6],[100,4.2,8.8],e);look=[100,2.4,0];press=1;nStm=1;gz=mix(.63,.98,ss(0,1.5,u));shake=.04*e;red=.12*e;tag('દબાણ વધતું જ રહે તો?',c[7],E,{f:86,...RC});break;
 case 8:cam=mx([1.6,5.6,8],[.8,5.4,6.4],e);look=[0,3.4,0];wtA=.35;draw.push(()=>ring(PJ(0,.72+2.06+1.35,0),150,ss(.1,.6,u)));tag('પહેલો ચોકીદાર',c[8],E,{f:84,y:1340});tag('સીટી!',c[8]+.9,E,{f:120,...RC,y:1500});break;
 case 9:set=Bc;cam=mx([100,5.4,11],[100,5,10.2],e);look=[100,3,0];press=1;nStm=1-.45*ss(23.9,25.5,t);{const op=ss(23.6,24.1,t);wtB=op*.45;jetB=op}gz=mix(.95,.6,ss(24,25.5,t));tag('દબાણ વધે એટલે',c[9],23.6,{f:84});tag('વજન ઊંચકાય',23.6,24.9,{f:92,...RC});tag('વરાળ બહાર!',24.9,E,{f:104,...GC});break;
 case 10:cam=mx([-1.5,4.4,8.6],[-.6,4,7.4],e);red=.22;shake=.03;draw.push(()=>stamp('ગરબડ!',[450,430],ss(0,.3,u),-.15,'#d9231c',220));tag('હવે ખરી ગરબડ!',c[10],E,{f:96,...RC});break;
 case 11:set=Bc;cam=mx([100.6,5.6,6.6],[100,5,5.4],ss(0,2,u));look=[100,3.7,0];press=1;nStm=.9;gz=.7;foamK=ss(27.4,29.6,t);gk_=ss(28.2,29.9,t);tag('દાણો કે ફીણ…',c[11],29.6,{f:90});tag('નળીમાં ફસાય!',29.6,E,{f:100,...RC});draw.push(()=>ring(PJ(100,.72+2.06+.8,0),130,ss(29.8,30.4,t)));break;
 case 12:set=Bc;cam=mx([100,4.8,9.6],[100,4.6,8.6],e);look=[100,2.7,0];press=1;nStm=1;foamK=1;gk_=1;gz=mix(.7,1,e);shake=.03+.05*e;red=.1+.15*e;tag('સીટી ચૂપ',c[12],32.6,{f:110});tag('અંદર દબાણ ચડે!',32.6,E,{f:96,...RC});break;
 case 13:cam=mx([-3.4,6.4,6],[-2.8,5.8,4.8],ss(0,2,u));look=[-.6,3.3,.1];{const op=ss(36,36.3,t);vPop=op;jetV=op;shake=t<36?.035:0}draw.push(()=>ring(PJ(-.95,.72+2.06+.68,.15),130,ss(34.2,34.8,t)*(t<36?1:0)));tag('બીજો ચોકીદાર',c[13],34.9,{f:90});tag('સેફ્ટી વાલ્વ!',34.9,36.1,{f:104,bg:'#ffe07a'});tag('ખૂલીને વરાળ કાઢે',36.1,E,{f:90,...GC});break;
 case 14:cam=mx([2.8,5,9],[1.6,4.6,7.6],ss(0,3,u));look=[0,2.6,.6];slotOn=1;bg=ss(40.2,40.9,t);jetG=bg;draw.push(()=>ring(PJ(0,.72+2.05,1.9),150,ss(38.8,39.4,t)*(t<40.2?1:0)));tag('ઘણા કૂકરમાં ત્રીજો',c[14],39.4,{f:80});tag('રબરની રિંગ',39.4,41.4,{f:104,bg:'#ffe07a'});tag('બહાર નીકળીને રસ્તો આપે',41.4,E,{f:68,...GC});break;
 case 15:cam=mx([2,4.4,10],[0,4,8.4],e);shake=.05+.05*e;red=.2+.1*Math.sin(t*12);draw.push(()=>gauge(250,430,1,ss(44,44.4,t)));tag('ખતરો ક્યારે?',c[15],44.8,{f:110,...RC});tag('નળી જામ હોય',44.8,E,{f:92,y:1370});tag('+ વાલ્વ ખરાબ કે નકલી',46.4,E,{f:76,...RC,y:1520});break;
 case 16:set=L4;cam=mx([300,4.6,10.6],[300.3,4.4,9.6],e);look=[300,2.6,0];lid4.rotation.set(mix(.2,1.25,ss(0,.9,u)),0,0);draw.push(()=>{const p=PJ(300.55,3.2,.0);ring([p[0],p[1]],110,ss(49.4,50,t));tick([830,620],ss(50.4,50.8,t))});tag('નળી ચેક કરો',c[16],50.2,{f:100});tag('ફૂંક મારો કે જુઓ',50.2,E,{f:84,...GC});break;
 case 17:set=Bc;cam=[100,4.4,9.8];look=[100,2.1,0];lv=mix(1.65,.86,ss(.3,1.1,u));draw.push(()=>{const a=PJ(98.5,.72+1.06,0),b=PJ(101.5,.72+1.06,0);X.save();X.setLineDash([34,22]);X.lineWidth=16;X.strokeStyle=INK;X.beginPath();X.moveTo(a[0],a[1]);X.lineTo(b[0],b[1]);X.stroke();X.lineWidth=8;X.strokeStyle='#ff3b30';X.stroke();X.restore();if(t>53)chip('½',a[1],ss(53,53.3,t),{x:150,f:100,...RC})});tag('દાળ-ભાત',c[17],52.7,{f:96});tag('અડધાથી વધુ નહીં!',52.7,E,{f:96,...RC});break;
 case 18:cam=mx([-2.6,5.8,6.4],[-2,5.4,5.4],e);look=[-.7,3.4,.1];nl=1;draw.push(()=>cross(PJ(-.95,.72+2.06+.9,.15),150,ss(55.4,55.8,t)));tag('વાલ્વની જગ્યાએ…',c[18],55.4,{f:80});tag('જુગાડ બિલકુલ નહીં!',55.4,E,{f:90,...RC});break;
 default:set=E5;cam=mx([401,4.6,12.4],[400.4,4.2,11.2],e);look=[400,2.4,0];tag('તમારો વાલ્વ છેલ્લે',c[19],E,{f:82,y:1360});tag('ક્યારે બદલ્યો?',c[19]+.4,E,{f:108,...RC,y:1510});draw.push(()=>{chip('?',620,ss(59.5,59.8,t),{x:250,f:170,...RC});chip('કોમેન્ટમાં લખો!',1660,ss(59.6,59.9,t),{f:66,...GC})})}
 // gauge in cutaway
 if(set===Bc&&n!=17&&n!=11)draw.push(()=>gauge(230,430,gz,n==5?ss(12.8,13.2,t):1));
 for(const q of[A,Bc,P,L4,E5])q.visible=q===set;
 flame.forEach(f=>f.children.forEach((m,i)=>m.scale.set(1,.85+.3*Math.abs(Math.sin(t*17+i*2.3)),1)));
 // closed cooker
 cA.position.x=shake*Math.sin(t*61);cA.rotation.z=shake*.3*Math.sin(t*47);W4.lid.position.y=lidY;W4.wt.position.y=1.0+(jetA||wtA<1?0:0)+(wtA?Math.abs(Math.sin(t*23))*.16*wtA*(n==0?jetA:1):0);W4.cap.position.y=vPop*.22;nail.visible=!!nl;W4.cap.visible=!nl;bulge.visible=bg>0;bulge.scale.set(1,1,Math.max(.05,bg*1.3));slot.visible=!!slotOn;
 jet(jA,[0,.72+lidY+1.75,0],[0,1,0],t,jetA,3);jet(jV,[-.95,.72+2.06+.85,.15],[-.25,1,.1],t,jetV,2.6,2);jet(jG,[0,.72+1.9,2.25],[.35,-.25,1],t,jetG*.6,2.4,2);
 // cutaway content
 water.scale.y=lv;const top=.18+lv;WB.wt.position.y=1.0+wtB+(wtB?Math.sin(t*40)*.05:0);
 dal.forEach((d,i)=>{d.m.visible=true;const r=d.s*1.3,a=1.5708+d.q*3.1416;d.m.position.set(Math.sin(a)*r,.3+d.w*(lv-.2)+Math.sin(t*3+i)*.07*(1+press),i%3?Math.cos(a)*r*.6:.07+d.q*.05);if(i%3==0)d.m.position.x=(d.s-.5)*2.7;const sc=n==6?mix(1,1.5,e):1;d.m.scale.set(sc,sc*(n==6?mix(1,.75,e):1),sc)});
 bub.forEach((q,i)=>{q.m.visible=true;const p=(t*.9+q.w)%1;q.m.position.set((q.s-.5)*2.6,.25+p*(lv-.1),.1+q.q*.1);q.m.scale.setScalar(.6+p)});
 stm.forEach((q,i)=>{q.m.visible=i<nStm*stm.length;const sp=1+press*2.5,room=2.55-top;q.m.position.set((q.s-.5)*2.6+Math.sin(t*sp*2+i)*.14,top+.12+Math.abs(((q.q+t*sp*.23*(i%2?1:-1))%1+1)%1)*Math.max(.1,room-.2),(q.w-.5)*.5+Math.cos(t*sp*1.7+i*2)*.1)});
 foam.forEach((q,i)=>{q.m.visible=foamK>i/foam.length;const h=top+ (i/foam.length)*(3.0-top)*foamK;const wide=h<2.3?1:.08;q.m.position.set((q.s-.5)*1.4*wide,Math.min(h,2.95)+Math.sin(t*5+i)*.03,(q.q-.5)*.15)});
 grain.visible=gk_>0&&(n==11||n==12);grain.position.set(Math.sin(t*9)*.25*(1-gk_),mix(top,2.06+.8,gk_),.02);
 jet(jB,[0,2.06+1.75,0],[0,1,0],t,jetB,2.6,2);
 // open pot
 pB.forEach(q=>{const p=(t*1.3+q.w)%1,r=Math.sqrt(q.s)*1.35,a=q.q*6.2832;q.m.position.set(Math.sin(a)*r,2.04+p*.14,Math.cos(a)*r);q.m.visible=true;q.m.scale.setScalar(.6+p*1.2)});
 jet(pS,[0,2.25,0],[0,1,0],t,set===P?1:0,4,.55);pS.forEach(q=>{if(q.m.visible)q.m.position.x+=(q.s-.5)*2});
 const cc=cam.map((q,i)=>q+shake*.6*Math.sin(t*[71,83,59][i]));C.position.set(...cc);C.fov=fov;C.lookAt(...look);C.updateProjectionMatrix();C.updateMatrixWorld();U.cam.value.copy(C.position);U.dv.value.forEach(q=>q.set(999,0,0,0));
 S.updateMatrixWorld();R.setRenderTarget(rt);R.setClearColor(0,0);R.clear();R.render(S,C);pm.uniforms.iV.value.multiplyMatrices(C.matrixWorld,C.projectionMatrixInverse);pm.uniforms.boil.value=Math.floor(t*6)*3.7;pm.uniforms.night.value=0;R.setRenderTarget(null);R.render(fsn,fc);
 X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.drawImage(R.domElement,0,0,W,H);X.setTransform(K,0,0,K,0,0);
 if(red){X.fillStyle=`rgba(225,30,20,${red})`;X.fillRect(0,0,1080,1920)}
 if(!window.clean){draw.forEach(f=>f());if(n>0&&u<.1){X.fillStyle=`rgba(255,255,255,${.3*(1-u/.1)})`;X.fillRect(0,0,1080,1920)}X.drawImage(logoB,760,190,270,270*logoB.height/logoB.width)}
 return cv.toDataURL('image/jpeg',.95)};
window.cover=()=>{window.clean=1;window.CVR=1;const p=person({shirt:'#f0694c',pant:'#35313f',pose:'think'});p.scale.setScalar(2.9);p.position.set(-.95,-1.5,3.0);p.rotation.y=.35;A.add(p);man5.visible=false;
 frame(1.15);A.remove(p);window.clean=0;window.CVR=0;X.setTransform(K,0,0,K,0,0);const g=X.createLinearGradient(0,0,0,730);g.addColorStop(0,'rgba(255,248,230,.98)');g.addColorStop(.86,'rgba(255,248,230,.93)');g.addColorStop(1,'rgba(255,248,230,0)');X.fillStyle=g;X.fillRect(0,0,1080,730);X.drawImage(logoB,760,190,270,270*logoB.height/logoB.width);
 const T2=(s,y,f,col,al='left',x=60)=>{X.font=`800 ${f}px An`;X.textAlign=al;X.textBaseline='alphabetic';X.lineJoin='round';X.lineWidth=f*.13;X.strokeStyle='#fff';X.strokeText(s,x,y);X.fillStyle=col;X.fillText(s,x,y)};T2('રોજનું કૂકર',340,110,INK);T2('ક્યારે બને',480,118,INK);T2('બોમ્બ?',680,210,'#e2202a','center',540);chip('સમજો 3D એનિમેશનમાં',1620,1,{f:72,...RC});return cv.toDataURL('image/jpeg',.95)};
window.ready=true;
