import * as T from './three.module.js';import{U,B,INK,nid,rnd}from'./kit.js';import{city,deck,pier}from'./city.js';import{car,auto,truck,bus,busT}from'./veh.js';
const W=+new URLSearchParams(location.search).get('w'),H=W*16/9,SS=1.5,RW=Math.round(W*SS),RH=Math.round(H*SS),K=W/1080;
await Promise.all(['800 40px An','600 40px An'].map(f=>document.fonts.load(f,'ભારત A1')));const logo=new Image();logo.src='logo.png';await logo.decode();
const R=new T.WebGLRenderer({preserveDrawingBuffer:true,antialias:false});R.setSize(RW,RH,false);R.outputColorSpace=T.LinearSRGBColorSpace;
const S=new T.Scene(),C=new T.PerspectiveCamera(58,9/16,.3,400);city(S);
const DL=deck(-1),DR=deck(1);S.add(DL,DR);for(const x of[0,-24,24,-48,48])S.add(pier(x));
// vehicles
const cols=['#8fb9dd','#f1dcae','#9fcab0','#f7f4f2','#e9a08c','#f7f4f2'].map(c=>car(c).mesh());const tax=car('#2d2a38','#f2bf3f').mesh(),au=auto().mesh(),tr=truck().mesh(),[bb,bs]=bus(),bm=bb.mesh(),bsm=bs.mesh(busT());
const inst=(k)=>{const g=new T.Group(),id=nid()+500,add=m=>{const q=new T.Mesh(m.geometry,m.material.clone());for(const n in U)q.material.uniforms[n]=U[n];q.material.uniforms.gid.value=id;q.material.uniforms.map.value=m.material.uniforms.map.value;g.add(q)};if(k<6)add(cols[k]);else if(k==6)add(tax);else if(k==7)add(au);else if(k==8)add(tr);else{add(bm);add(bsm)}S.add(g);return g};
const sb=new B();sb.quad([-1,0,2.3],[1,0,2.3],[1,0,-2.3],[-1,0,-2.3],'#7d7690',1,0);const shG=sb.mesh();
const V=[];const lane=(x,dir,list,v,gap)=>{list.forEach((k,i)=>{const g=inst(k),s=new T.Mesh(shG.geometry,shG.material);s.scale.set(k>7?1.15:k==7?.72:.95,1,k>7?1.5:k==7?.62:.97);s.position.y=.02;g.add(s);V.push({g,x:x+(rnd()-.5)*.35,dir,z0:i*gap+rnd()*1.5,v,len:list.length*gap})})};
lane(-3.3,-1,[0,7,3,1,2,7,5,4,0,3,7,2],5,8.6);lane(-6.1,-1,[7,1,9,2,7,3,0,7,4,1,5],4.2,9.6);lane(3.3,1,[3,1,7,2,0,5,7,4,3,1,7],5,9);lane(6.1,1,[7,2,5,7,0,3,1,7,4,2,8],4.2,9.6);
const DV=[];const dl=(z,dir,list,v,gap)=>list.forEach((k,i)=>{DV.push({k,g:inst(k),z,dir,x0:i*gap,v,len:list.length*gap})});dl(-2.3,1,[1,9,7,0,4,3],7,15);dl(2.3,-1,[3,7,2,8,5,1],7,15);
// rubble
const rub=[...Array(16)].map((_,i)=>{const b=new B(),s=.1+rnd()*.24;b.box(0,0,0,s,s*.8,s*1.1,'#f0694c',nid()+900);const m=b.mesh();S.add(m);return{m,v:[(rnd()-.5)*2.6,1+rnd()*2.6,1.2+rnd()*2],p:[(rnd()-.5)*.8,7.2+rnd()*1.9,5],t:rnd()*.5}});
// targets
const rt=new T.WebGLRenderTarget(RW,RH,{count:2,type:T.HalfFloatType,minFilter:T.NearestFilter,magFilter:T.NearestFilter});rt.depthTexture=new T.DepthTexture(RW,RH,T.FloatType);
const pm=new T.ShaderMaterial({glslVersion:T.GLSL3,depthTest:false,depthWrite:false,vertexShader:'out vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',uniforms:{a:{value:rt.textures[0]},b:{value:rt.textures[1]},z:{value:rt.depthTexture},px:{value:new T.Vector2(1/RW,1/RH)},s:{value:RW/1080},iV:{value:new T.Matrix4()},cam:U.cam,heat:U.heat,boil:{value:0}},
fragmentShader:`precision highp float;in vec2 u;out vec4 o;uniform sampler2D a,b,z;uniform vec2 px;uniform float s,heat,boil;uniform mat4 iV;uniform vec3 cam;
float h(vec2 p){return fract(sin(dot(p,vec2(12.98,78.23)))*43758.54);}float n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
float D(vec2 q){float d=texture(z,q).x;return .3*400./(400.-d*(399.7));}
vec3 un(vec2 e){vec3 n=vec3(e.x,1.-abs(e.x)-abs(e.y),e.y);if(n.y<0.){vec2 t=(1.-abs(n.zx))*vec2(n.x>=0.?1.:-1.,n.z>=0.?1.:-1.);n.xz=t;}return normalize(n);}
float E(vec2 q,float r,float m){vec4 c=texture(b,q);float d=D(q),e=0.;bool sk=texture(z,q).x>=1.;vec3 n=un(c.xy);for(int i=0;i<4;i++){float an=float(i)*.7854;vec2 w=vec2(cos(an),sin(an))*r*px;vec4 p=texture(b,q+w),g=texture(b,q-w);float d1=D(q+w),d2=D(q-w);
 if(m<.5){if(abs(p.z-c.z)>.4||abs(g.z-c.z)>.4)e=1.;if(!sk&&abs(d1+d2-2.*d)>.035*d+.05)e=1.;}
 else if(!sk){if(abs(p.w-c.w)>.4||abs(g.w-c.w)>.4)e=max(e,.85);if(dot(n,un(p.xy))<.72||dot(n,un(g.xy))<.72)e=max(e,.9);}}return e;}
void main(){vec2 j=(vec2(n2(u*vec2(34.,60.)+boil),n2(u*vec2(34.,60.)+40.+boil))-.5)*2.6*s*px;vec2 q=u+j;vec3 c=texture(a,u).rgb;float raw=texture(z,u).x;
 vec4 fw=iV*vec4(u*2.-1.,1.,1.);vec3 r=normalize(fw.xyz/fw.w-cam);if(raw>=1.){float t=clamp(r.y*1.7+.05,0.,1.);c=mix(vec3(.945,.86,.84),vec3(.83,.81,.90),t);c=mix(c,mix(vec3(.995,.80,.55),vec3(.99,.88,.66),t),heat);vec2 k=vec2(atan(r.x,-r.z)*5.,r.y*13.);float f=n2(k*1.1)*.55+n2(k*2.4)*.3+n2(k*5.)*.15;float cl=smoothstep(.58,.70,f)*smoothstep(.12,.3,r.y)*(1.-heat);c=mix(c,vec3(.93,.90,.93),cl*.45);}
 float d=D(u);float e=max(E(q,1.9*s,0.),E(q,1.05*s,1.));if(raw>=1.)d=min(d,min(min(D(q+vec2(2.*s,0.)*px),D(q-vec2(2.*s,0.)*px)),min(D(q+vec2(0.,2.*s)*px),D(q-vec2(0.,2.*s)*px))));
 e*=1.-.78*smoothstep(28.,110.,d);c=mix(c,c*vec3(1.08,.97,.80),heat);c=mix(c,vec3(.115,.10,.14),e);
 c*=.985+.03*n2(gl_FragCoord.xy/s*.6);o=vec4(c,1.);}`});
const fq=new T.Mesh(new T.PlaneGeometry(2,2),pm);fq.frustumCulled=false;const fsn=new T.Scene();fsn.add(fq);const fc=new T.OrthographicCamera(-1,1,1,-1,0,1);
const cv=document.createElement('canvas');cv.width=W;cv.height=H;const X=cv.getContext('2d');X.imageSmoothingQuality='high';
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=(a,b,t)=>{t=cl((t-a)/(b-a));return t*t*(3-2*t)},mix=(a,b,t)=>a+(b-a)*t,back=t=>{t=cl(t);return 1+2.7*(t-1)**3+1.7*(t-1)**2};
const PJ=(x,y,z)=>{const v=new T.Vector3(x,y,z).project(C);return[(v.x+1)*540,(1-v.y)*960]};
function chip(t,y,a,o={}){if(a<=0)return;const f=o.f||66;X.save();X.translate(o.x||540,y);const s=back(a);X.scale(s,s);X.font=`800 ${f}px An`;const w=X.measureText(t).width+f*1.1,h=f*1.62;X.beginPath();X.roundRect(-w/2+7,-h/2+8,w,h,16);X.fillStyle='rgba(29,26,36,.28)';X.fill();X.beginPath();X.roundRect(-w/2,-h/2,w,h,16);X.fillStyle=o.bg||'#ffe07a';X.fill();X.lineWidth=6;X.strokeStyle=INK;X.stroke();X.fillStyle=o.c||INK;X.textAlign='center';X.textBaseline='middle';X.fillText(t,0,f*.09);X.restore()}
function arrow(p,q,a,w=26){if(a<=0)return;const e=[mix(p[0],q[0],a),mix(p[1],q[1],a)],l=Math.hypot(e[0]-p[0],e[1]-p[1]);X.save();X.translate(...p);X.rotate(Math.atan2(q[1]-p[1],q[0]-p[0]));const hh=w*1.9,n=Math.max(0,l-hh);X.beginPath();X.moveTo(0,-w/2);X.lineTo(n,-w/2);X.lineTo(n,-w*1.15);X.lineTo(l,0);X.lineTo(n,w*1.15);X.lineTo(n,w/2);X.lineTo(0,w/2);X.closePath();X.fillStyle='#ffd84f';X.fill();X.lineJoin='round';X.lineWidth=6;X.strokeStyle=INK;X.stroke();X.restore()}
const crk=[[[0,9.6],[-.25,9.2],[.1,8.9],[-.2,8.5],[.15,8.1]],[[-.2,9.2],[-.8,9.0],[-1.2,9.25],[-1.9,9.05],[-2.4,9.3]],[[.1,8.9],[.7,8.75],[1.1,8.95],[1.7,8.7],[2.3,8.85]],[[-.2,8.5],[-.7,8.35],[-1.1,8.45],[-1.5,8.2]],[[.7,8.75],[.9,8.4],[1.3,8.2]],[[-1.2,9.25],[-1.3,9.55]],[[1.7,8.7],[1.9,9.2],[1.8,9.6]]];
function cracks(p,rise){crk.forEach((l,k)=>{const a=cl(p*2.2-k*.17);if(a<=0)return;const n=a*(l.length-1);const P=l.map(([x,y])=>PJ(x,y+rise*Math.max(0,1-Math.abs(x)/14),5.13));for(let i=0;i<n;i++){const f=Math.min(1,n-i),e=[mix(P[i][0],P[i+1][0],f),mix(P[i][1],P[i+1][1],f)];X.strokeStyle=INK;X.lineCap='round';X.lineWidth=Math.max(3,(k?11:17)*(1-i/l.length));X.beginPath();X.moveTo(...P[i]);X.lineTo(...e);X.stroke()}})}
function sun(a,t){if(a<=0)return;X.save();X.translate(300,330);X.scale(back(a),back(a));X.rotate(t*.25);X.lineJoin='round';for(let i=0;i<12;i++){X.rotate(Math.PI/6);const r=205+(i%2)*26+Math.sin(t*7+i)*7;X.beginPath();X.moveTo(-24,140);X.lineTo(0,r);X.lineTo(24,140);X.closePath();X.fillStyle='#f7a03c';X.fill();X.lineWidth=6;X.strokeStyle=INK;X.stroke()}X.beginPath();X.arc(0,0,122,0,7);X.fillStyle='#ffd84f';X.fill();X.lineWidth=7;X.stroke();X.beginPath();X.arc(-18,-18,84,3.3,4.5);X.strokeStyle='#fff3bd';X.lineWidth=13;X.lineCap='round';X.stroke();X.restore()}
const G0=.42;
window.frame=t=>{
 let g=G0,heat=0,rise=0,shk=0,cam,look,fov=58,push=0;
 if(t<3.4){const k=ss(0,3.4,t);cam=[mix(6.2,2.6,k),mix(2.9,5.2,k),mix(22,14.5,k)];look=[mix(.6,0,k),mix(6.2,7.6,k),0];}
 else if(t<6.4){const k=ss(3.4,6.4,t);cam=[mix(-8.5,-4,k),mix(15.5,13.2,k),mix(13,11,k)];look=[.3,8.1,mix(-.5,0,k)];}
 else if(t<10){const k=ss(6.4,10,t);cam=[mix(1.6,0,k),mix(8.0,8.6,k),mix(18.5,14.5,k)];look=[0,mix(9.4,9.0,k),0];heat=ss(6.4,7.3,t);push=ss(7.5,9.3,t);g=mix(G0,.05,push);}
 else if(t<13.2){const u=t-10,k=ss(0,3.2,u);cam=[mix(-1.2,.8,k),8.4,mix(14.5,12.5,k)];look=[0,8.7,0];heat=1;g=.0;push=ss(.35,1.2,u);rise=.5*back(cl((u-1.25)/.35))*(u>1.25);shk=u>1.2?Math.exp(-(u-1.2)*3.2)*.16:0;}
 else{const k=ss(13.2,16,t);cam=[mix(-3,-7,k),mix(9.5,5.6,k),mix(16,23,k)];look=[0,mix(8,6.4,k),0];}
 cam=cam.map((v,i)=>v+shk*Math.sin(t*[71,83,59][i]));C.position.set(...cam);C.fov=fov;C.lookAt(...look);C.updateProjectionMatrix();C.updateMatrixWorld();U.cam.value.copy(C.position);U.heat.value=heat;U.gap.value=Math.max(g,.0);
 // decks stretch towards joint, far pier fixed
 for(const[m,s]of[[DL,-1],[DR,1]]){const f=(24-g)/24;m.scale.x=f;m.position.set(s*g,0,0);m.rotation.z=0;if(rise){const an=Math.atan(rise/24);m.rotation.z=-s*an;m.position.y=rise+8.4*(1-Math.cos(an));m.position.x-=s*9.4*Math.sin(an);}}
 const stop=t>=10&&t<13.2;
 for(const v of V){const L=v.len;let z=((v.z0+v.v*t)%L+L)%L;v.g.position.set(v.x,0,v.dir>0?z-L+34:34-z);v.g.rotation.y=v.dir>0?0:Math.PI}
 DV.forEach((v,i)=>{let x=((v.x0+v.v*t)%v.len+v.len)%v.len-v.len/2;v.g.visible=!stop&&!(t>=6.4&&t<10&&v.g.children[0].geometry==bm.geometry);v.g.position.set(v.dir*x,8.42,v.z);v.g.rotation.y=v.dir*Math.PI/2;U.dv.value[i].set(v.g.visible?v.dir*x:999,v.z,v.k==9?4.6:v.k==8?3.3:v.k==7?1.35:2.1,v.k>7?1.2:v.k==7?.7:.92)})
 rub.forEach(r=>{const u=t-11.25-r.t;r.m.visible=stop&&u>0;if(u>0){r.m.position.set(r.p[0]+r.v[0]*u,Math.max(.1,r.p[1]+r.v[1]*u-4.9*u*u),r.p[2]+.2+r.v[2]*u);r.m.rotation.set(u*5,u*4,u*3)}});
 S.updateMatrixWorld();R.setRenderTarget(rt);R.setClearColor(0,0);R.clear();R.render(S,C);pm.uniforms.iV.value.multiplyMatrices(C.matrixWorld,C.projectionMatrixInverse);pm.uniforms.boil.value=Math.floor(t*6)*3.7;R.setRenderTarget(null);R.render(fsn,fc);
 X.setTransform(1,0,0,1,0,0);X.drawImage(R.domElement,0,0,W,H);X.setTransform(K,0,0,K,0,0);
 const CY=1490,io=(a,b)=>Math.min(cl((t-a)/.32),cl((b-t)/.14));
 if(t<3.4){chip('બ્રિજ વચ્ચે આ જગ્યા કેમ?',CY,io(.15,3.4));const p=PJ(0,9.75,5.1),b=Math.sin(t*8)*14;arrow([p[0],p[1]-270+b],[p[0],p[1]-22+b],ss(1.1,1.5,t),34)}
 else if(t<6.4){chip('બાંધકામની ભૂલ? ના!',CY,io(3.6,6.4));const p=PJ(0,8.45,.6);const a=ss(4.0,4.4,t);if(a>0)arrow([p[0]-190,p[1]+300],[p[0]-16,p[1]+26],a,26),chip('જગ્યા',p[1]+330,a,{x:p[0]-200,f:56,bg:'#fff8e6'})}
 else if(t<10){sun(cl((t-6.5)/.4),t);chip('તાપમાં કોંક્રિટ ફૂલે',CY,io(6.8,8.75));chip('જગ્યા હોય, તો ફૂલવાની છૂટ',CY,io(8.9,10),{f:60});const a=ss(7.5,8.1,t),y=7.85,o=Math.sin(t*9)*8;const l=PJ(-3.4,y,4.2),l2=PJ(-.75,y,4.2),r=PJ(3.4,y,4.2),r2=PJ(.75,y,4.2);arrow([l[0]+o,l[1]],[l2[0]+o,l2[1]],a,44);arrow([r[0]-o,r[1]],[r2[0]-o,r2[1]],a,44)}
 else if(t<13.2){const u=t-10;if(u>1.25)cracks((u-1.25)/.9,rise);sun(1,t);chip('જગ્યા ન હોત તો?',CY,io(10.08,11.3));chip('તો બ્રિજમાં તિરાડ પડે!',CY,io(11.45,13.2),{bg:'#e2483b',c:'#fff'});const a=ss(.3,.75,u),y=7.5+rise*.7,o=Math.sin(t*16)*7;const l=PJ(-3.1,y,4),l2=PJ(-.5,y,4),r=PJ(3.1,y,4),r2=PJ(.5,y,4);arrow([l[0]+o,l[1]],[l2[0]+o,l2[1]],a,44);arrow([r[0]-o,r[1]],[r2[0]-o,r2[1]],a,44)}
 else chip('જગ્યા છે, એટલે બ્રિજ સલામત',CY,io(13.4,17),{f:60});
 const lw=200,lh=lw*766/1000;X.drawImage(logo,1080-lw-34,44,lw,lh);
 return cv.toDataURL('image/jpeg',.95)};
window.ready=true;
