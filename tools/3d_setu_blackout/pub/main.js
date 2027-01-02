import * as T from './three.module.js';import{U,B,INK,nid,rnd}from'./kit.js';import{person}from'./big.js';import{end}from'./text.js';
const Q=new URLSearchParams(location.search);
const W=+new URLSearchParams(location.search).get('w'),H=W*16/9,SS=1.5,RW=Math.round(W*SS),RH=Math.round(H*SS),K=W/1080;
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
const dark='#2b2b44',lit='#ffe58a';
// ---- city: 5 zones, each with its own lights
const CITY=G(0),zones=[];{const b=new B(),i=nid();b.box(0,-.25,0,70,.5,60,'#8a8494',i);for(const z of[-6,6])b.box(0,.02,z,70,.03,2.4,'#5f5a6a',nid(),1);for(const x of[-9,-3,3,9])b.box(x,.03,0,1.3,.03,60,'#5f5a6a',nid(),1);CITY.add(b.mesh());
 const cols=['#e9c98f','#8fb8a8','#d9a27c','#e9dcc0','#c9b0c0','#9fb4d8'];let k=0;
 for(let zi=0;zi<5;zi++){const sh=new B(),on=new B(),off=new B(),oi=nid(),fi=nid(),cx=(zi-2)*6;
  for(const z of[-16,-11,-2,2,10,15])for(const dx of[-1.3,1.3]){const h=2.2+((k*7)%5)*.9,c=cols[k%6],id=nid();k++;const x=cx+dx;sh.box(x,h/2,z,2,h,2.6,c,id);sh.box(x,h+.08,z,2.15,.16,2.75,'#6d667c',id,1);
   for(let y=.8;y<h-.3;y+=.9)for(const q of[-.5,.5]){on.box(x+q,y,z+1.32,.5,.5,.05,lit,oi,50);off.box(x+q,y,z+1.32,.5,.5,.05,dark,fi);for(const s of[-1,1]){on.box(x+s*1.02,y,z+q,.05,.5,.5,lit,oi,50);off.box(x+s*1.02,y,z+q,.05,.5,.5,dark,fi)}}}
  const L=on.mesh(),D=off.mesh();CITY.add(sh.mesh(),L,D);zones.push([L,D])}}
const setZ=(n)=>zones.forEach(([L,D],i)=>{const on=n[i];L.visible=!!on;D.visible=!on});
// ---- switch board
const SW=G(200),lever=new T.Group();{const b=new B(),i=nid();b.box(0,-.25,0,30,.5,30,'#8a8494',i);b.box(0,3,-.5,4.6,6,.8,'#c9d2e0',nid());b.box(0,5.3,-.05,3.6,.8,.1,'#f2bf3f',nid(),1);for(const x of[-1.4,1.4]){b.cyl(x,4.2,-.05,.35,.35,.15,'#fff8e6',nid(),0,'z');b.box(x,4.3,.05,.06,.35,.04,'#e2483b',nid(),1)}SW.add(b.mesh());
 const l=new B();l.box(0,.9,0,.35,1.8,.3,'#5a5566',nid());l.cyl(0,1.95,0,.42,.42,1.5,'#e2483b',nid(),0,'x');lever.add(l.mesh());lever.position.set(0,2.4,.15);SW.add(lever)}
// ---- coal station
const fan=()=>{const g=new T.Group(),b=new B(),i=nid();b.cyl(0,0,0,.28,.28,.4,'#e2483b',i,0,'z');for(let k=0;k<5;k++){const a=k*1.2566;const m=new T.Matrix4().makeRotationZ(a).multiply(new T.Matrix4().makeTranslation(0,.85,0)).multiply(new T.Matrix4().makeRotationY(.5));b.geo(new T.BoxGeometry(.55,1.25,.08),m,'#cfcbd6',i,1)}g.add(b.mesh());return g};
const COAL=G(400),fans=[];{const b=new B(),i=nid();b.box(0,-.25,0,60,.5,50,'#8a8494',i);const h=nid();b.box(0,2.6,-5,11,5.2,5,'#d9a27c',h);b.box(0,5.4,-5,11.4,.4,5.4,'#b9604a',nid());
 for(const[x,z]of[[-4,-9],[0,-10],[4,-9]]){const c=nid();b.cyl(x,6,z,.9,.6,12,'#e9dcc0',c);for(const y of[9,10.6])b.cyl(x,y,z,.7,.7,.7,'#e2483b',nid())}
 for(const x of[-3.4,0,3.4]){const f=nid();b.box(x,1.7,-2.3,2.9,3.2,.5,'#6d667c',f)}
 for(const x of[-3.4,3.4]){b.cyl(x,.7,2,.7,.7,2,'#3f78b8',nid(),0,'x');b.box(x,.2,2,2.4,.4,1.6,'#35313f',nid());b.cyl(x,1.7,2,.18,.18,1.2,'#8d8799',nid())}
 COAL.add(b.mesh());for(const x of[-3.4,0,3.4]){const f=fan();f.position.set(x,1.7,-1.9);COAL.add(f);fans.push(f)}}
// ---- dam + turbine
const DAM=G(600),gate=new T.Group(),turb=new T.Group(),water=new T.Group();{const b=new B(),i=nid();b.box(0,-.25,6,50,.5,30,'#8fae7c',i);
 for(const s of[-1,1]){const w=nid();b.box(s*6.3,4,-3,9,8,3,'#cfc8bd',w);b.box(s*6.3,8.2,-3,9.2,.4,3.2,'#b9604a',nid())}b.box(0,7.4,-3,3.6,1.2,3,'#cfc8bd',nid());b.box(0,3.2,-9,24,6.4,9,'#5aa9d6',nid(),1);
 for(const s of[-1,1])b.box(s*1.8,3.4,-1.4,.35,7,.4,'#6d667c',nid());
 b.box(-6.4,1.1,3,2.6,2.2,2.4,'#f2bf3f',nid());b.box(-6.4,2.35,3,2.8,.3,2.6,'#35313f',nid());for(let y=.6;y<1.9;y+=.4)b.box(-6.4,y,4.25,1.8,.16,.08,'#35313f',nid(),1);
 DAM.add(b.mesh());
 const g=new B(),j=nid();g.box(0,0,0,3.2,3.4,.35,'#e2483b',j);for(let y=-1.2;y<1.5;y+=.8)g.box(0,y,.22,3.2,.14,.1,'#a8322a',j,1);gate.add(g.mesh());gate.position.set(0,1.75,-1.45);DAM.add(gate);
 const wb=new B(),k=nid();wb.box(0,.12,2.4,3.1,.3,7.6,'#5aa9d6',k);for(let z=-1;z<6;z+=1)wb.box((z*13%5-2)*.4,.3,z,.9,.06,.18,'#ffffff',k,1);water.add(wb.mesh());DAM.add(water);
 const t=new B(),m=nid();t.cyl(0,0,0,.6,.6,.7,'#f2bf3f',m,0,'z');for(let q=0;q<8;q++){const mm=new T.Matrix4().makeRotationZ(q*.7854).multiply(new T.Matrix4().makeTranslation(0,1.15,0)).multiply(new T.Matrix4().makeRotationY(.45));t.geo(new T.BoxGeometry(.6,1.35,.1),mm,'#3f78b8',m,1)}t.geo(new T.TorusGeometry(1.95,.16,10,40),null,'#8d8799',nid());turb.add(t.mesh());turb.position.set(5,2.6,3);DAM.add(turb);
 const s=new B();s.box(5,.4,3,1.4,.8,1,'#6d667c',nid());DAM.add(s.mesh())}
const man=person({shirt:'#5b9bd0',pant:'#35313f',pose:'point',cap:1});man.position.set(-3.6,0,5.4);man.rotation.y=.35;man.scale.setScalar(1.3);DAM.add(man);
// ---- towers
const LINE=G(800),TW=[-15,-5,5,15];{const b=new B(),i=nid();b.box(0,-.25,0,70,.5,40,'#8fae7c',i);for(const x of TW){const p=nid();for(const s of[-1,1])for(const z of[-1,1])b.geo(new T.BoxGeometry(.16,8.3,.16),new T.Matrix4().makeRotationFromEuler(new T.Euler(-z*.11,0,s*.11)).setPosition(x+s*.55,4,z*.55),'#8d8799',p);for(const y of[2,4,6])b.box(x,y,0,1.6-y*.12,.1,1.6-y*.12,'#6d667c',p,1);b.box(x,8,0,.2,.2,3.4,'#6d667c',p)}
 for(const z of[-1.6,1.6])for(let k=0;k<3;k++)b.box(TW[k]+5,7.9,z,10,.05,.05,INK,1999);b.box(-19,1.6,0,3,3.2,4,'#d9a27c',nid());b.box(19,1.6,0,3,3.2,4,'#d9a27c',nid());b.cyl(20,4.6,-1,.5,.35,3.4,'#e9dcc0',nid());LINE.add(b.mesh())}
// ---- people at home
const HOME=G(1000);{const b=new B(),i=nid();b.box(0,-.25,0,40,.5,30,'#8a7d6e',i);b.box(0,3,-4,9,6,.4,'#e9c98f',nid());b.box(-2,2.6,-3.75,2,2.2,.1,'#2b2b44',nid(),1);b.cyl(0,6.2,-1,.05,.05,1,'#35313f',nid());HOME.add(b.mesh())}
const hfan=fan();hfan.rotation.x=Math.PI/2;hfan.scale.setScalar(1.1);hfan.position.set(0,4.3,-1);HOME.add(hfan);
const folk=[person({shirt:'#f0694c',pose:'point'}),person({shirt:'#5b9bd0',pose:'think',skin:'#b97a54'})];folk.forEach((p,i)=>{p.position.set(i?1.5:-1.3,0,-.5);p.rotation.y=i?-.3:.3;HOME.add(p)});
// ---- overlays
function elec(pts,a,t){if(a<=0)return;const L=pts.length-1,n=Math.max(1,Math.ceil(a*L*24));const P=[];for(let i=0;i<=n;i++){const u=Math.min(a*L,i/24),j=Math.min(L-1,u|0),f=u-j;const v=pts[j].map((q,k)=>mix(q,pts[j+1][k],f));const s=PJ(...v);const jit=Math.sin(i*12.9+Math.floor(t*18)*7.7)*11;P.push([s[0]+jit*.5,s[1]+jit])}
 X.save();X.lineJoin='round';X.lineCap='round';for(const[lw,col]of[[26,'rgba(90,170,255,.7)'],[15,INK],[9,'#ffe94a'],[3,'#fff']]){X.beginPath();P.forEach((v,i)=>i?X.lineTo(...v):X.moveTo(...v));X.lineWidth=lw;X.strokeStyle=col;X.stroke()}X.restore();glow(P[P.length-1],90,'rgba(255,245,170,1)',.95)}
const label=(s,p,a)=>chip(s,p[1],a,{x:p[0],f:48,bg:'#fff8e6'});
const calB=(a,top,mid,big,bot)=>{if(a<=0)return;X.save();X.translate(540,760);const k=back(a);X.scale(k,k);X.rotate(-.04);X.fillStyle='rgba(29,26,36,.3)';X.beginPath();X.roundRect(-292,-312,620,680,40);X.fill();X.fillStyle='#fff8e6';X.strokeStyle=INK;X.lineWidth=10;X.beginPath();X.roundRect(-310,-330,620,680,40);X.fill();X.stroke();X.save();X.clip();X.fillStyle='#e2382b';X.fillRect(-310,-330,620,190);X.restore();X.beginPath();X.moveTo(-310,-140);X.lineTo(310,-140);X.stroke();X.fillStyle='#fff';X.textAlign='center';X.textBaseline='middle';X.font='800 100px An';X.fillText(top,0,-228);X.fillStyle=INK;X.font='800 80px An';X.fillText(mid,0,-60);X.font='800 230px An';X.fillText(big,0,110);X.fillStyle='#e2382b';X.font='800 76px An';X.fillText(bot,0,285);X.restore()};
function wave1(y,amp,ph,col){X.beginPath();for(let x=90;x<=990;x+=6){const v=y+amp*Math.sin((x/150+ph)*6.283);x>90?X.lineTo(x,v):X.moveTo(x,v)}X.lineWidth=18;X.strokeStyle=INK;X.stroke();X.lineWidth=10;X.strokeStyle=col;X.stroke()}
const TE=73.35;
const c=[0,4.15,8.05,10.55,14.55,17.2,19.9,22,27.6,30.75,32.45,37.35,40,44.4,46.55,48.9,55.25,59.9,61.9,65.15,68.65,TE];
window.frame=t=>{if(t>=TE){X.setTransform(K,0,0,K,0,0);X.globalAlpha=1;end(X,t-TE,logoE,Q.get('yt')?'સબસ્ક્રાઇબ કરો: ભારત સેતુ':'ફોલો કરો: ભારત સેતુ ન્યૂઝ');X.globalAlpha=1;return cv.toDataURL('image/jpeg',.95)}
 let n=0;while(n<c.length-2&&t>=c[n+1])n++;const u=t-c[n],E=c[n+1],d=E-c[n],k=u/d,e=ss(0,1,k);
 let cam,look,fov=58,night=0,flash=0,shk=0,set=CITY,man_=false;const draw=[],io=(a,b)=>Math.min(cl((t-a)/.28),cl((b-t)/.12));const tag=(s,a,b,o={})=>draw.push(()=>chip(s,o.y||1240,io(a,b),o));
 let z=[1,1,1,1,1];
 switch(n){
 case 0:set=COAL;cam=mx([408,8,19],[404,5,14],e);look=[400,3.5,-4];night=.5;tag('પાવર સ્ટેશનને પણ',.05,E,{f:80,y:1090});tag('વીજળી જોઈએ!',1.9,E,{f:112,...RC});break;
 case 1:cam=mx([7,17,33],[3,13,27],e);look=[0,1,-2];{const off=t>c[1]+.9;z=off?[0,0,0,0,0]:[1,1,1,1,1];night=off?.9:.5;flash=off&&t<c[1]+1.15?.4:0}tag('આખું અંધારું!',c[1]+.9,c[1]+2.3,{f:100,...RC});tag('પહેલી સ્વિચ પાડે કોણ?',c[1]+2.3,E,{f:78});break;
 case 2:set=SW;cam=mx([204,3.8,9],[201.5,3.6,7.2],e);look=[200,3.5,0];night=.45;lever.rotation.x=0;lever.rotation.z=2.5;tag('સમજીએ 3D એનિમેશનથી',c[2],E,{f:76});break;
 case 3:set=COAL;cam=mx([393,3.6,12],[397,3.2,10.5],e);look=[400,1.7,-1];night=.3;draw.push(()=>{label('મોટા પંખા',PJ(400,3.6,-1.9),cl((u-1.6)/.3));label('તોતિંગ પંપ',PJ(396.6,.6,3),cl((u-2.5)/.3))});tag('કોલસાવાળું પાવર સ્ટેશન',c[3],E,{f:70,y:1300});break;
 case 4:set=COAL;cam=mx([402,2.6,8.5],[400.6,2.4,7.2],e);look=[400,1.7,-2];night=.65;tag('પંખા બંધ = સ્ટેશન બંધ',c[4],E,{f:76,...RC});break;
 case 5:set=COAL;cam=mx([411,6,14],[409,5,13],e);look=[400,2.5,-3];night=.65;tag('બહારથી વીજળી જોઈએ!',c[5],E,{f:78});draw.push(()=>{elec([[416,6,2],[409,4,1],[404,2,2]],cl(u/1.6)*.82,t);const p=PJ(404,2.4,2);stamp('✕',p,(u-1.5)/.3,0,'#d9231c',150)});break;
 case 6:set=DAM;cam=mx([613,11,22],[609,8,18],e);look=[600,3,-2];tag('પહેલો વારો પાણીનો!',c[6],E,{f:88,...GC});break;
 case 7:set=DAM;cam=mx([591,4.5,13],[593,4,11.5],e);look=[596,1.6,2];tag('ઉકાઈ જેવું જળવિદ્યુત મથક',c[7],c[7]+2.6,{f:66});tag('નાનું ડીઝલ જનરેટર કે બેટરી',c[7]+2.6,E,{f:64,...GC,y:1360});draw.push(()=>{ring(PJ(593.6,1.3,3),150,cl((u-2.6)/.4))});break;
 case 8:set=DAM;cam=mx([606,7,17],[603,5.5,14],e);look=[601,2.6,0];tag('દરવાજો ખૂલે',c[8],28.75,{f:96});tag('પાણી ધસે!',28.75,29.75,{f:104,...RC});tag('ટર્બાઇન ફરે!',29.75,E,{f:104});break;
 case 9:set=DAM;cam=mx([607,3.6,11],[605.6,3,9.4],e);look=[605,2.6,3];tag('વીજળી હાજર!',c[9],E,{f:116,...GC});draw.push(()=>{elec([[605,2.6,3.4],[606,5,2],[608,8,0]],cl(u/.5),t);glow(PJ(605,2.6,3.4),260,'rgba(255,240,150,1)',.8)});break;
 case 10:set=LINE;cam=mx([782,12,30],[806,12,30],ss(0,1,k));look=[cam[0]+3,4,0];night=.4;{const a=cl(u/3.6);draw.push(()=>{for(const q of[-1.6,1.6])elec([[781,3.2,0],[785,7.9,q],[795,7.9,q],[805,7.9,q],[815,7.9,q],[819,3.2,0]],a,t)})}tag('તારમાંથી સીધી',c[10],35.9,{f:88});tag('બીજા સ્ટેશનને જગાડે!',35.9,E,{f:80,...GC});break;
 case 11:cam=mx([16,20,30],[12,18,27],e);look=[0,0,-2];z=[0,0,0,0,0];night=.9;tag('બધું એકસાથે? ના!',c[11],E,{f:100,...RC});break;
 case 12:cam=mx([6,13,26],[5,12,24],e);look=[0,1,-2];{const on=t<42.75;z=on?[1,1,1,1,1]:[0,0,0,0,0];night=on?.55:.92;shk=on?0:Math.max(0,.3-(t-42.75)*.25);flash=t>=42.75&&t<42.95?.5:0}tag('બધા પંખા-મોટર ભેગાં!',c[12],42.75,{f:76});tag('સિસ્ટમ ફરી ઠપ!',42.75,E,{f:96,...RC});break;
 case 13:cam=mx([0,19,29],[0,17,26],e);look=[0,0,-2];night=.75;{const q=Math.floor(u/.36);z=[0,1,2,3,4].map(i=>i<=q?1:0)}tag('એક પછી એક વિસ્તાર',c[13],E,{f:82,...GC});break;
 case 14:cam=mx([0,34,26],[0,31,23],e);look=[0,0,0];night=.75;z=[1,0,1,0,1];if(u>1.2)z=[1,1,1,1,1];tag('નાના ટાપુ',c[14],c[14]+1.2,{f:96});tag('હવે જોડાય!',c[14]+1.2,E,{f:96,...GC});break;
 case 15:cam=[14,18,30];look=[0,0,-2];night=.85;{const m=ss(50.1,53,t);draw.push(()=>{X.fillStyle='rgba(20,18,40,.55)';X.fillRect(0,0,1080,1920);wave1(640,110,t*1.1,'#ffd84f');wave1(900,110,t*1.1+(1-m)*.45,'#5fd0ff')});}tag('શરત એક જ!',c[15],50.1,{f:104,...RC});tag('બધાની ઝડપ સરખી',50.1,53,{f:88});tag('સેકન્ડના આશરે 50',53,E,{f:96,...GC});break;
 case 16:cam=mx([10,22,34],[8,20,30],e);look=[0,0,-2];z=[0,0,0,0,0];night=.92;draw.push(()=>{calB(u/.35,'જુલાઈ','2012','30','અંધારપટ')});tag('40 કરોડથી વધુ લોકો!',57.05,E,{f:82,...RC,y:1300});break;
 case 17:set=SW;cam=mx([196.5,3.8,8.4],[198.5,3.5,6.8],e);look=[200,3.5,0];night=.2;lever.rotation.z=mix(2.5,0,ss(0,.6,u));tag('BLACK START',c[17],E,{f:120,...RC});tag('બ્લેક સ્ટાર્ટ',c[17]+.2,E,{f:80,y:1380});break;
 case 18:set=HOME;cam=mx([1000,3.6,10.5],[1000,3.4,9.5],e);look=[1000,1.5,-1];{const on=t>63.4;night=on?.1:.85;flash=on&&t<63.6?.5:0;if(on)folk.forEach((p,i)=>p.position.y=Math.abs(Math.sin((t-63.4)*7+i))*.35*Math.exp(-(t-63.4)))}tag('આવી ગઈ...!',63.4,E,{f:118,...GC,y:520});break;
 case 19:set=COAL;cam=mx([412,9,20],[408,7,17],e);look=[400,3,-4];night=.3;tag('પાછળ કેટલી મહેનત!',c[19],E,{f:82});break;
 default:cam=mx([8,12,25],[5,9,20],e);look=[0,2,-2];z=[0,0,1,0,0];night=.85;tag('તમારે ત્યાં લાઈટ જાય તો',c[20],71.7,{f:72});tag('કેટલા કલાકે આવે?',71.7,TE+.2,{f:94,...RC});tag('કોમેન્ટમાં લખો!',72.3,TE+.2,{f:70,y:1380,...GC})}
 if(window.CVR){set=CITY;cam=[9,15,30];look=[0,3,-2];z=[0,0,1,0,0];night=.3;flash=0;shk=0}
 for(const q of[CITY,SW,COAL,DAM,LINE,HOME])q.visible=q===set;setZ(z);
 const spin=n<3||n==19; fans.forEach(f=>f.rotation.z=(n==3)?t*7:n==4?c[4]*7+Math.sin(Math.min(1,u)*1.57)*3:n==19?t*7:0);
 const op=ss(27.75,28.7,t);gate.position.y=1.75+op*3.6;const fl=ss(28.6,29.7,t);water.visible=fl>0.01;water.scale.z=Math.max(.05,fl);water.position.z=(1-fl)*-1.4;turb.rotation.z=t>29.7?-(t-29.7)*9:0;
 hfan.rotation.y=t>63.4?(t-63.4)**2*3:0;
 const cc=cam.map((q,i)=>q+shk*Math.sin(t*[71,83,59][i]));C.position.set(...cc);C.fov=fov;C.lookAt(...look);C.updateProjectionMatrix();C.updateMatrixWorld();U.cam.value.copy(C.position);U.dv.value.forEach(q=>q.set(999,0,0,0));
 S.updateMatrixWorld();R.setRenderTarget(rt);R.setClearColor(0,0);R.clear();R.render(S,C);pm.uniforms.iV.value.multiplyMatrices(C.matrixWorld,C.projectionMatrixInverse);pm.uniforms.boil.value=Math.floor(t*6)*3.7;pm.uniforms.night.value=night;R.setRenderTarget(null);R.render(fsn,fc);
 X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.drawImage(R.domElement,0,0,W,H);X.setTransform(K,0,0,K,0,0);
 if(flash){X.fillStyle=`rgba(225,240,255,${flash})`;X.fillRect(0,0,1080,1920)}
 if(!window.clean){draw.forEach(f=>f());if(n>0&&u<.1){X.fillStyle=`rgba(255,255,255,${(night?.15:.3)*(1-u/.1)})`;X.fillRect(0,0,1080,1920)}X.drawImage(logoB,760,190,270,270*logoB.height/logoB.width)}
 return cv.toDataURL('image/jpeg',.95)};
window.cover=()=>{window.clean=1;window.CVR=1;const hm=person({shirt:'#f0694c',pant:'#35313f',pose:'think'});const bx=new T.Box3().setFromObject(hm),sc=5.6/(bx.max.y-bx.min.y);hm.scale.setScalar(sc);const cp=new T.Vector3(9,15,30),dir=new T.Vector3(0,3,-2).sub(cp).normalize(),rt_=new T.Vector3().crossVectors(dir,new T.Vector3(0,1,0)).normalize(),up=new T.Vector3().crossVectors(rt_,dir);hm.position.copy(cp).addScaledVector(dir,8).addScaledVector(up,-5.5);hm.rotation.y=.27;S.add(hm);frame(70);S.remove(hm);window.CVR=0;window.clean=0;X.setTransform(K,0,0,K,0,0);const g=X.createLinearGradient(0,0,0,800);g.addColorStop(0,'rgba(255,248,230,.98)');g.addColorStop(.75,'rgba(255,248,230,.94)');g.addColorStop(1,'rgba(255,248,230,0)');X.fillStyle=g;X.fillRect(0,0,1080,800);X.drawImage(logoB,760,190,270,270*logoB.height/logoB.width);
 const T2=(s,y,f,col,al='left',x=60)=>{X.font=`800 ${f}px An`;X.textAlign=al;X.textBaseline='alphabetic';X.lineJoin='round';X.lineWidth=f*.13;X.strokeStyle='#fff';X.strokeText(s,x,y);X.fillStyle=col;X.fillText(s,x,y)};T2('આખા શહેરની',340,104,INK);T2('લાઈટ જાય તો?',480,118,INK);T2('પાછી કોણ કરે?',660,140,'#e2202a','center',540);chip('સમજો 3D એનિમેશનમાં',1620,1,{f:72,...RC});return cv.toDataURL('image/jpeg',.95)};
window.ready=true;
