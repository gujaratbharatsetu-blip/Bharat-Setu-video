import * as T from './three.module.js';import{U,B,INK,nid,rnd,tex,wr}from'./kit.js';import{person,cap,ell}from'./big.js';import{bus}from'./veh.js';import{end}from'./text.js';
const W=+new URLSearchParams(location.search).get('w'),H=W*16/9,SS=1.5,RW=Math.round(W*SS),RH=Math.round(H*SS),K=W/1080;
await Promise.all(['800 40px An','700 40px An','800 condensed 40px An','700 condensed 40px An'].map(f=>document.fonts.load(f,'ભારત A1')));const im=async n=>{const i=new Image();i.src=n;await i.decode();return i};const logoE=await im('logo_end.png'),logoB=await im('logo_toli.png');
const WD=await(await fetch('words.json')).json(),w=i=>WD[i][1];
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
const RD={bg:'#e2483b',c:'#fff'},WC={bg:'#fff8e6'},GC={bg:'#3f9a6b',c:'#fff'};
function arrow(p,q,a,w=26,col='#ffd84f'){if(a<=0)return;const e=[mix(p[0],q[0],a),mix(p[1],q[1],a)],l=Math.hypot(e[0]-p[0],e[1]-p[1]);X.save();X.translate(...p);X.rotate(Math.atan2(q[1]-p[1],q[0]-p[0]));const hh=w*1.9,n=Math.max(0,l-hh);X.beginPath();X.moveTo(0,-w/2);X.lineTo(n,-w/2);X.lineTo(n,-w*1.15);X.lineTo(l,0);X.lineTo(n,w*1.15);X.lineTo(n,w/2);X.lineTo(0,w/2);X.closePath();X.fillStyle=col;X.fill();X.lineJoin='round';X.lineWidth=6;X.strokeStyle=INK;X.stroke();X.restore()}
const ring=(p,r,a)=>{if(a<=0)return;X.beginPath();X.save();X.translate(p[0],p[1]);X.moveTo(r,0);for(let i=1;i<=72;i++){const q=i/72*6.2832*a;X.lineTo(Math.cos(q)*r,Math.sin(q)*r)}X.restore();X.lineJoin='round';X.lineWidth=17;X.strokeStyle=INK;X.stroke();X.lineWidth=9;X.strokeStyle='#ffd84f';X.stroke()};

const stamp=(s,p,a,rot=-.16,col='#d9231c',f=190)=>{if(a<=0)return;const k=1+1.6*(1-cl(a))**2;X.save();X.globalAlpha=cl(a*2);X.translate(...p);X.rotate(rot);X.scale(k,k);X.font=`800 ${f}px An`;const W0=X.measureText(s).width+90;X.fillStyle='rgba(255,248,230,.92)';X.strokeStyle=col;X.lineWidth=16;X.beginPath();X.roundRect(-W0/2,-f*.82,W0,f*1.5,26);X.fill();X.stroke();X.fillStyle=col;X.textAlign='center';X.textBaseline='middle';X.fillText(s,0,f*.02);X.restore()};
const glow=(p,r,c,a)=>{if(a<=0)return;X.save();X.globalCompositeOperation='lighter';const g=X.createRadialGradient(...p,0,...p,r);g.addColorStop(0,c);g.addColorStop(1,'rgba(0,0,0,0)');X.globalAlpha=a;X.fillStyle=g;X.fillRect(p[0]-r,p[1]-r,2*r,2*r);X.restore()};

const big=(s,p,f,a,col='#ffd84f')=>{if(a<=0)return;X.save();X.translate(...p);const k=back(a);X.scale(k,k);X.font=`800 ${f}px An`;X.textAlign='center';X.textBaseline='middle';X.lineJoin='round';X.lineWidth=f*.13;X.strokeStyle=INK;X.strokeText(s,0,0);X.fillStyle=col;X.fillText(s,0,0);X.restore()};
const cross=(p,r,a)=>{if(a<=0)return;X.save();X.translate(...p);X.scale(back(a),back(a));X.lineCap='round';for(const[w,c]of[[58,INK],[40,'#e2382b']]){X.lineWidth=w;X.strokeStyle=c;X.beginPath();X.moveTo(-r,-r);X.lineTo(r,r);X.moveTo(r,-r);X.lineTo(-r,r);X.stroke()}X.restore()};
const g3=b=>b.mesh();
const M=(sc,o)=>(sc.add(o),o);
const ground=(sc,col='#d9c79c')=>{const b=new B();b.quad([-90,0,70],[90,0,70],[90,0,-140],[-90,0,-140],col,2,0);sc.add(g3(b))};
function tree(b,x,z,k=1){const id=nid();b.cyl(x,1.3*k,z,.24*k,.15*k,2.6*k,'#8d6a55',id,0,'y',8);for(const[u,v,w,r]of[[0,3.6,0,1.35],[-1,3.1,.2,1],[1,3.2,-.1,1.05]])b.geo(new T.IcosahedronGeometry(r*k,2),new T.Matrix4().makeTranslation(x+u*k,v*k,z+w*k),['#7fae78','#8dbb82','#6f9f6c'][rnd()*3|0],nid(),0)}
function house(b,x,z,col,ry=0){const id=nid(),P=(u,y,v)=>[x+u*Math.cos(ry)+v*Math.sin(ry),y,z-u*Math.sin(ry)+v*Math.cos(ry)];b.box(x,1.4,z,3.6,2.8,3,col,id,0,ry);for(const s of[-1,1])b.quad(P(-2.1,2.7,s*1.8),P(2.1,2.7,s*1.8),P(2.1,4.1,0),P(-2.1,4.1,0),'#c9685a',id+1,0);let p=P(-.6,.9,1.52);b.box(p[0],p[1],p[2],.9,1.8,.06,'#6d5468',id+2,0,ry);p=P(.95,1.6,1.52);b.box(p[0],p[1],p[2],.8,.8,.06,'#5d7fa8',id+3,0,ry)}
// ---- village
const S1=new T.Scene();ground(S1);{const b=new B();
 b.quad([-60,.02,9],[60,.02,9],[60,.02,4.6],[-60,.02,4.6],'#a79e9a',3,0);
 b.quad([-4.6,.03,1.6],[4.6,.03,1.6],[4.6,.03,-5.4],[-4.6,.03,-5.4],'#c7ad7c',4,0);
 for(const[x,z,c,r]of[[-9,-9,'#e8d9b0',.4],[-4,-13,'#b9d3d6',0],[3,-14,'#efc7a8',-.1],[9,-9,'#d9cbe0',-.5],[13,-2,'#e8d9b0',-.9],[-13,-1,'#efc7a8',.9]])house(b,x,z,c,r);
 for(let i=0;i<46;i++){const x=(rnd()-.5)*60,z=-19-rnd()*30;tree(b,x,z,.8+rnd()*.7)}
 tree(b,-6.6,-3,1.1);tree(b,7,-4.4,.95);
 for(let i=0;i<120;i++){const x=(rnd()-.5)*24,z=-8+rnd()*11;if(Math.abs(x)<4.8&&z>-5.6&&z<1.8)continue;for(let k=-1;k<2;k++)b.geo(new T.ConeGeometry(.05,.45,3),new T.Matrix4().makeRotationZ(-k*.5).setPosition(x+k*.1,.22,z),'#8ea873',7,0)}
 // plot posts and rope
 for(const x of[-4.6,-1.55,1.55,4.6])for(const z of[1.6,-5.4])b.cyl(x,.35,z,.07,.07,.7,'#8d6a55',nid(),0);for(const z of[1.6,-5.4])b.box(0,.56,z,9.2,.035,.035,'#f4f1f2',nid(),0);
 S1.add(g3(b))}
const txt=(w,h,fn)=>{const t=tex(w,h,fn);return t};
function panel(sc,w,h,t){const b=new B();b.quad([-w/2,-h/2,0],[w/2,-h/2,0],[w/2,h/2,0],[-w/2,h/2,0],'#fff',nid(),0);const m=b.mesh(t);sc.add(m);return m}
const sign=panel(S1,3.3,1.05,txt(660,210,(x,w,h)=>{wr(x,0,0,w,h,'#fff8e6',8);x.fillStyle=INK;x.textAlign='center';x.textBaseline='middle';x.font='800 64px An';x.fillText('નવું બસ સ્ટેન્ડ',w/2,72);x.font='700 44px An';x.fillStyle='#c23b31';x.fillText('(અહીં બન્યું છે)',w/2,155)}));sign.position.set(2.9,1.55,-3.6);
{const b=new B(),i=nid();for(const x of[1.6,4.2])b.cyl(x,.7,-3.66,.07,.07,1.4,'#8d6a55',i,0);S1.add(g3(b))}
function buffalo(){const g=new T.Group(),b=new B(),i=nid(),c='#4d4755',d='#38333f';ell(b,[0,1.05,0],[.95,.6,.55],c,i);ell(b,[-.55,1.2,0],[.5,.52,.5],c,i);
 for(const x of[-.6,.55])for(const z of[-.28,.28]){cap(b,[x,.9,z],[x,.12,z],.15,.1,c,i+1);ell(b,[x+.02,.08,z],[.13,.09,.13],d,i+2)}
 cap(b,[.75,1.3,0],[1.2,1.35,.14],.3,.2,c,i);ell(b,[1.35,1.3,.22],[.3,.27,.25],c,i+3);ell(b,[1.58,1.17,.28],[.19,.15,.18],'#6d667c',i+4);
 for(const s of[-1,1]){cap(b,[1.28,1.52,.2+s*.16],[1.15,1.62,.2+s*.5],.07,.05,'#e9dcc0',i+5);cap(b,[1.15,1.62,.2+s*.5],[1.32,1.82,.2+s*.55],.05,.015,'#e9dcc0',i+5);ell(b,[1.23,1.38,.2+s*.32],[.07,.06,.16],d,i+6);ell(b,[1.55,1.4,.24+s*.14],[.045,.055,.035],'#ffffff',i+7);ell(b,[1.585,1.4,.245+s*.14],[.022,.028,.02],INK,i+7,1)}
 cap(b,[-.95,1.35,0],[-1.2,.55,0],.05,.04,d,i+8);ell(b,[-1.22,.45,0],[.09,.17,.09],d,i+8);g.add(g3(b));return g}
const buf=M(S1,buffalo());
function bapa(o={}){const g=person({shirt:'#f4f1f2',pant:'#e6d8b8',pose:'stand',mus:0,...o}),b=new B(),i=nid();
 ell(b,[0,1.9,-.02],[.25,.15,.24],'#e2483b',i);b.geo(new T.TorusGeometry(.2,.07,10,30),new T.Matrix4().makeRotationX(Math.PI/2+.08).setPosition(0,1.87,0),'#f0694c',i+1);
 for(const s of[-1,1]){cap(b,[0,1.645,.21],[s*.15,1.61,.175],.042,.016,'#f4f1f2',i+2);cap(b,[s*.035,1.835,.19],[s*.125,1.845,.165],.02,.015,'#f4f1f2',i+3)}
 g.add(g3(b));return g}
const tiku=(o={})=>{const g=person({shirt:'#f2bf3f',pant:'#3f78b8',mus:0,pose:'stand',...o});g.scale.setScalar(.74);return g};
const Bp={s:M(S1,bapa()),t:M(S1,bapa({pose:'think'})),p:M(S1,bapa({pose:'point'})),w:M(S1,bapa({pose:'wave'})),sit:M(S1,bapa({sit:1}))};
const Tk={s:M(S1,tiku()),p:M(S1,tiku({pose:'point'})),t:M(S1,tiku({pose:'think'}))};
const seat=M(S1,(()=>{const b=new B(),i=nid();b.box(0,.36,0,.9,.72,.6,'#a88a73',i,0);return g3(b)})());
const paper=panel(S1,.82,.56,txt(512,350,(x,w,h)=>{wr(x,0,0,w,h,'#f6f1e2',8);x.fillStyle=INK;x.textAlign='center';x.font='800 62px An';x.fillText('ગામ સમાચાર',w/2,78);x.fillRect(30,100,w-60,7);x.font='800 46px An';x.fillStyle='#c23b31';x.fillText('નવું બસ સ્ટેન્ડ!',w/2,165);x.fillStyle='#8d879f';for(let y=200;y<320;y+=28){x.fillRect(34,y,200,9);x.fillRect(278,y,200,9)}}));
// ---- office
const S2=new T.Scene();{const b=new B();b.quad([-20,0,14],[20,0,14],[20,0,-6],[-20,0,-6],'#c9b9a4',2,0);b.quad([-20,0,-3.4],[20,0,-3.4],[20,12,-3.4],[-20,12,-3.4],'#cfe0d2',3,0);
 for(const x of[-3.1,3.1]){const i=nid();b.box(x,1.6,-3,1.7,3.2,.6,'#8d6a55',i,0);for(let r=0;r<4;r++){b.box(x,.55+r*.75,-2.66,1.55,.06,.08,'#6d5448',i+1,0);for(let k=0;k<9;k++)b.box(x-.66+k*.165,.83+r*.75,-2.68,.12,.46+rnd()*.12,.1,['#e2483b','#f2bf3f','#3f78b8','#3f9a6b','#f4f1f2'][rnd()*5|0],nid(),0)}}
 const d=nid();b.box(.55,.95,.2,2.5,.12,1.1,'#a87d62',d,0);b.box(.55,.45,.66,2.35,.9,.08,'#8d6a55',d+1,0);for(let k=0;k<5;k++)b.box(1.45,1.05+k*.075,.05,.55,.065,.7,['#e9dcc0','#f4f1f2','#e8c9a0'][k%3],nid(),0);b.box(.55,1.03,.45,.75,.03,.45,'#e2483b',nid(),0);
 b.cyl(-1.2,3.0,-3.35,.45,.45,.06,'#fff8e6',nid(),0,'z',30);b.box(-1.2,3.14,-3.3,.035,.3,.02,INK,nid(),0);b.box(-1.09,3.0,-3.3,.22,.035,.02,INK,nid(),0);S2.add(g3(b))}
const brdO=panel(S2,2.6,.62,txt(780,186,(x,w,h)=>{wr(x,0,0,w,h,'#3f78b8',8);x.fillStyle='#fff';x.textAlign='center';x.textBaseline='middle';x.font='800 92px An';x.fillText('સરકારી ઑફિસ',w/2,h/2+8)}));brdO.position.set(.55,3.0,-3.33);
const Sb={s:M(S2,person({shirt:'#8fa8c8',pant:'#35313f',tie:1,pose:'stand'})),p:M(S2,person({shirt:'#8fa8c8',pant:'#35313f',tie:1,pose:'point'})),w:M(S2,person({shirt:'#8fa8c8',pant:'#35313f',tie:1,pose:'wave'}))};
Object.values(Sb).forEach(g=>{g.position.set(.55,0,-.75);g.scale.setScalar(1.06)});
const To={s:M(S2,tiku()),p:M(S2,tiku({pose:'point'}))};
// ---- the other taluka's bus stand (used for the photo)
const S3=new T.Scene();ground(S3);{const b=new B(),i=nid();b.box(0,3.3,-1,7.6,.3,3.2,'#e2483b',i,0);for(const x of[-3.5,0,3.5])for(const z of[-2.3,.3])b.cyl(x,1.6,z,.12,.12,3.2,'#f4f1f2',nid(),0);b.box(0,1.5,-2.4,7.4,3,.15,'#efc7a8',i+2,0);
 b.box(0,.85,-1.5,4.6,.16,.7,'#3f78b8',i+3,0);for(const x of[-2.1,0,2.1])b.box(x,.4,-1.5,.18,.8,.5,'#2e2a36',i+4,0);for(let k=0;k<20;k++)tree(b,-22+k*2.3+rnd(),-9-rnd()*5,.9);S3.add(g3(b))}
const bs3=panel(S3,5.4,.95,txt(1080,190,(x,w,h)=>{wr(x,0,0,w,h,'#fff8e6',8);x.fillStyle=INK;x.textAlign='center';x.textBaseline='middle';x.font='800 92px An';x.fillText('બાજુના તાલુકાનું બસ સ્ટેન્ડ',w/2,h/2+8)}));bs3.position.set(0,4.05,.6);
// ---- render
function draw3(sc,cam,look,fov,t){C.position.set(...cam);C.fov=fov;C.lookAt(...look);C.updateProjectionMatrix();C.updateMatrixWorld();U.cam.value.copy(C.position);U.dv.value.forEach(q=>q.set(999,0,0,0));U.deckY.value=-99;U.gap.value=9999;
 sc.updateMatrixWorld();R.setRenderTarget(rt);R.setClearColor(0,0);R.clear();R.render(sc,C);pm.uniforms.iV.value.multiplyMatrices(C.matrixWorld,C.projectionMatrixInverse);pm.uniforms.boil.value=Math.floor(t*6)*3.7;pm.uniforms.night.value=0;R.setRenderTarget(null);R.render(fsn,fc);
 X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.drawImage(R.domElement,0,0,W,H);X.setTransform(K,0,0,K,0,0)}
let PHOTO;{draw3(S3,[0,2.6,15],[0,2.2,0],42,0);PHOTO=document.createElement('canvas');PHOTO.width=900;PHOTO.height=640;PHOTO.getContext('2d').drawImage(cv,0,540*K,1080*K,768*K,0,0,900,640)}
const RED={bg:'#e2483b',c:'#fff'},GRN={bg:'#3f9a6b',c:'#fff'},CRM={bg:'#fff8e6'};
const TE=Math.round((WD[WD.length-1][2]+.6)*10)/10;window.TE=TE;
const IX=[10,15,23,29,39,47,55,66,75,85,95,110,121,130];const c=[0,...IX.map(i=>w(i)-.08),TE];
const put=(g,x,z,ry=0,y=0)=>{g.visible=true;g.position.set(x,y,z);g.rotation.y=ry};
function photo(a,zoom,yy=760){if(a<=0)return;X.save();X.translate(540,yy);const k=back(a)*zoom;X.scale(k,k);X.rotate(-.035);X.fillStyle='rgba(29,26,36,.3)';X.fillRect(-452,-318,930,720);X.fillStyle='#fff';X.strokeStyle=INK;X.lineWidth=7;X.beginPath();X.rect(-470,-340,940,730);X.fill();X.stroke();X.drawImage(PHOTO,-450,-320,900,640);X.lineWidth=5;X.strokeRect(-450,-320,900,640);X.fillStyle=INK;X.font='700 40px An';X.textAlign='center';X.fillText('સરકારી ફાઇલનો ફોટો',0,368);X.restore()}
function clock(p,r,h,a){if(a<=0)return;X.save();X.translate(...p);const k=back(a);X.scale(k,k);X.fillStyle='#fff8e6';X.strokeStyle=INK;X.lineWidth=12;X.beginPath();X.arc(0,0,r,0,7);X.fill();X.stroke();for(let i=0;i<12;i++){const q=i*.5236;X.lineWidth=7;X.beginPath();X.moveTo(Math.cos(q)*r*.8,Math.sin(q)*r*.8);X.lineTo(Math.cos(q)*r*.9,Math.sin(q)*r*.9);X.stroke()}X.lineCap='round';for(const[l,q,wd]of[[.75,h*6.2832,10],[.5,h*.5236,15]]){X.lineWidth=wd;X.beginPath();X.moveTo(0,0);X.lineTo(Math.sin(q)*r*l,-Math.cos(q)*r*l);X.stroke()}X.restore()}
function bill(p,a,rot){if(a<=0)return;X.save();X.translate(...p);X.rotate(rot);X.scale(a,a);X.fillStyle='#fff8e6';X.strokeStyle=INK;X.lineWidth=7;X.beginPath();X.rect(-105,-140,210,280);X.fill();X.stroke();X.fillStyle=INK;X.textAlign='center';X.font='800 60px An';X.fillText('બિલ',0,-60);X.fillStyle='#8d879f';for(let y=-25;y<70;y+=28)X.fillRect(-75,y,150,10);X.fillStyle='#3f9a6b';X.font='800 52px An';X.fillText('પાસ ✓',0,118);X.restore()}
function scene(t){let n=0;while(n<c.length-2&&t>=c[n+1])n++;const u=t-c[n],E=c[n+1],d=E-c[n],e=ss(0,1,u/d);
 let sc=S1,cam,look,fov=50;const dr=[],io=(a,b)=>Math.min(cl((t-a)/.28),cl((b-t)/.12));const tag=(s,a,b,o)=>dr.push(()=>chip(s,o?.y||1420,io(a,b),o));
 [...Object.values(Bp),...Object.values(Tk),seat,paper,buf].forEach(g=>g.visible=false);[...Object.values(Sb),...Object.values(To)].forEach(g=>g.visible=false);
 const bob=(v=1)=>Math.abs(Math.sin(t*8))*.05*v;
 switch(n){
 case 0:cam=mx([-5.5,6.5,15],[-3,4.6,12.5],e);look=[.4,1.2,-2.5];tag('બસ સ્ટેન્ડ બની ગયું!',-.3,w(5)-.05,{f:96,...GRN});tag('બિલ પણ પાસ!',w(5)-.05,E,{f:110,...RED});dr.push(()=>stamp('પાસ',[350,830],(t-w(7))/.22,-.2,'#d9231c',200));break;
 case 1:cam=mx([2,3.6,11],[1,3.0,9.5],e);look=[.3,1.2,-2.6];tag('તો પછી એ છે ક્યાં?',c[1],E+.1,{f:100,...RED});dr.push(()=>{big('?',[540,760],380,(t-w(12))/.3)});break;
 case 2:put(Bp.s,-.6,3.0,.15);put(paper,-.53,3.42,.15,1.06);cam=mx([.4,2.0,7.6],[-.3,1.75,6.0],e);look=[-.6,1.3,3];tag('છાપામાં સમાચાર!',c[2],w(18)-.1,{f:90});tag('“ગામને મળ્યું નવું',w(18)-.1,E,{f:84,y:1360,...CRM});tag('બસ સ્ટેન્ડ!”',w(20),E,{f:100,y:1500,...RED});break;
 case 3:{const x=mix(-6,.2,u/d);put(Bp.w,x,6.2,1.35,bob());cam=[x+2.2,2.3,12.4];look=[x+.4,1.5,6];tag('ધોયેલો ઝભ્ભો!',w(25),w(28)-.05,{f:96});tag('બાપા ઊપડ્યા!',w(28)-.05,E,{f:104,...GRN});break}
 case 4:{put(Tk.p,-2.3,.4,.85);put(buf,.7,-1.9,-.35);buf.rotation.y=-.3+Math.sin(t*2)*.03;cam=mx([-3.4,2.9,9.4],[-1.2,2.5,7.8],e);look=[-.2,1.15,-1.4];tag('સરનામે પહોંચ્યો ટીકુ',c[4],w(33)-.05,{f:86});tag('ત્યાં તો…',w(33)-.05,w(36)-.1,{f:100,...CRM});tag('ભેંસ ઊભી!',w(36)-.1,E,{f:130,...RED});dr.push(()=>ring(PJ(.9,1.2,-1.9),300,ss(w(36),w(36)+.4,t)));break}
 case 5:{put(Bp.p,-1.7,1.0,.35);put(Tk.t,.1,1.5,-.5);put(buf,1.9,-2.2,-.4);cam=mx([-.6,2.4,8.6],[-1,2.2,7.4],e);look=[-.5,1.3,0];tag('“બેટા, સરકારી કાગળ',c[5]+.2,E,{f:84,y:1360,...CRM});tag('ખોટો ન હોય!”',w(44),E,{f:100,y:1500,...GRN});break}
 case 6:{put(seat,-1,-.62,.2);put(Bp.sit,-1,-.55,.2);put(buf,1.7,-2.4,-.35);cam=mx([1.2,2.6,8.4],[.2,2.2,7],e);look=[-.4,1.2,-1];tag('બાપા ત્યાં જ બેસી ગયા',c[6],w(53)-.1,{f:86});tag('બસની રાહમાં…',w(53)-.1,E,{f:110,...RED});break}
 case 7:{put(seat,-1,-.62,.2);put(Bp.sit,-1,-.55,.2);const go=ss(w(63),E,t);put(buf,1.7+go*6.5,-2.4+go*1.2,-.35+Math.min(1,go*4)*.35,go>0&&go<1?bob(.7):0);cam=mx([0,3.0,10],[.6,3.0,10.4],e);look=[.6,1.3,-1.4];dr.push(()=>clock([300,620],150,mix(0,2,ss(c[7],w(60)+.3,t)),(t-c[7])/.3));tag('1 કલાક…',w(55)-.05,w(58)-.05,{f:110});tag('2 કલાક…',w(58)-.05,w(61)-.1,{f:120});tag('ભેંસ પણ કંટાળી ગઈ!',w(61)-.1,E,{f:96,...RED});break}
 case 8:{sc=S2;const x=mix(-3,-1.15,ss(c[8],w(69),t));put(To.s,x,.8,.9,t<w(69)?bob(.7):0);if(t<w(71))put(Sb.s,.55,-.75,-.2);else put(Sb.p,.55,-.75,-.5);cam=mx([0,2.5,9.4],[.1,2.3,8],e);look=[0,1.55,-.6];tag('ટીકુ ઑફિસે પૂછવા ગયો',c[8],w(70)-.05,{f:84});tag('સાહેબે ફાઇલ ખોલી',w(70)-.05,E,{f:94,...CRM});break}
 case 9:{sc=S2;put(To.s,-1.15,.8,.9);put(Sb.p,.55,-.75,-.5);cam=[.1,2.3,8];look=[0,1.55,-.6];dr.push(()=>{photo((t-c[9])/.3,1);const roof=[540,635],bench=[540,835];ring(roof,150,io(w(79),w(82)-.05)>0?ss(w(79),w(79)+.3,t):0);if(t>=w(82))ring(bench,190,ss(w(82),w(82)+.3,t))});tag('“જુઓ, આ રહ્યો ફોટો!”',w(75)-.1,w(79)-.05,{f:84,...CRM});tag('છત પણ છે!',w(79)-.05,w(82)-.05,{f:110,...GRN});tag('બાંકડો પણ છે!',w(82)-.05,E,{f:110,...GRN});break}
 case 10:{sc=S2;put(To.p,-1.15,.8,.9);put(Sb.s,.55,-.75,-.2);cam=[.1,2.3,8];look=[0,1.55,-.6];const z=ss(w(89)-.2,w(91),t);dr.push(()=>{photo(1,1+z*.14);ring([540,760-285*(1+z*.14)],330,ss(w(91),w(91)+.4,t))});tag('ટીકુએ ધ્યાનથી જોયું…',c[10],w(91)-.1,{f:90});tag('બાજુના તાલુકાનું!',w(91)-.1,E,{f:104,...RED});break}
 case 11:{sc=S2;put(To.s,-1.15,.8,.9);if(t<w(101))put(Sb.w,.55,-.75,-.25);else put(Sb.p,.55,-.75,-.3);cam=mx([.3,2.3,7.4],[.55,2.1,6.2],e);look=[.3,1.65,-.6];tag('“ચિંતા ન કરો!”',w(98)-.15,w(101)-.05,{f:110,...CRM});tag('આવતા વર્ષે એનું',w(101)-.05,E,{f:82,y:1360});tag('રિપેરિંગ પણ મંજૂર!',w(104),E,{f:92,y:1500,...RED});dr.push(()=>stamp('મંજૂર',[540,640],(t-w(106))/.22,-.18,'#2f7d55',190));break}
 case 12:{put(Bp.t,-6.6+1.9,-.9,.35);put(Tk.s,-6.6+3.1,-.5,-.2);cam=mx([-3.6,2.2,10.5],[-4.4,2.6,9.2],e);look=[-5.4,2.3,-3];tag('ધીરજનાં ફળ મીઠાં…',c[12],w(113)-.1,{f:92,...CRM});tag('પણ સરકારી ઝાડ પર',w(113),E,{f:84,y:1360});tag('ફળ આવે તો ને!',w(117),E,{f:100,y:1500,...RED});dr.push(()=>{big('સરકારી ઝાડ ↓',[430,420],82,(t-w(114))/.3,'#fff8e6')});break}
 case 13:{put(Bp.t,-1.6,1.2,.3);put(Tk.t,.3,1.7,-.35);cam=mx([-.6,2.6,9.6],[-.8,2.4,8.4],e);look=[-.5,1.8,0];const q=cl((t-c[13])/(w(127)-c[13]+.3));dr.push(()=>{bill([mix(300,790,q),mix(520,760,q)-Math.sin(q*3.14)*180],1-.45*ss(.75,1,q),q*5);big('?',[810,930],300,(t-w(127))/.3)});tag('જે બન્યું જ નથી,',c[13],w(127)-.05,{f:96});tag('એનું બિલ કોના',w(125),E,{f:86,y:1360,...CRM});tag('ખિસ્સામાં ગયું?',w(128)-.1,E,{f:104,y:1500,...RED});break}
 default:{put(Bp.w,-1.5,1.3,.15);put(Tk.p,.3,1.8,-.2);put(buf,2.0,-2.6,-.6);cam=mx([0,3.4,11],[-.6,4.0,13],e);look=[-.2,1.5,-1];tag('તમારા ગામમાં પણ કંઈ',c[14],E,{f:80,y:1340,...CRM});tag('ગાયબ છે?',w(135),E,{f:120,y:1470,...RED});tag('કૉમેન્ટમાં લખો 👇',w(137),E,{f:80,y:1610,...GRN})}}
 return{n,u,sc,cam,look,fov,dr}}
window.frame=t=>{if(t>=TE){X.setTransform(K,0,0,K,0,0);X.globalAlpha=1;end(X,t-TE,logoE);X.globalAlpha=1;return cv.toDataURL('image/jpeg',.95)}
 const s=scene(t);draw3(s.sc,s.cam,s.look,s.fov,t);s.dr.forEach(f=>f());
 X.font='700 34px An';X.textAlign='left';X.textBaseline='middle';X.fillStyle='rgba(29,26,36,.55)';X.beginPath();X.roundRect(34,126,250,60,12);X.fill();X.fillStyle='#fff';X.fillText('કાલ્પનિક વાર્તા',54,158);
 if(s.n>0&&s.u<.1){X.fillStyle=`rgba(255,255,255,${.34*(1-s.u/.1)})`;X.fillRect(0,0,1080,1920)}
 return cv.toDataURL('image/jpeg',.95)};
window.cover=()=>{const s=scene(w(53));put(Bp.sit,-.9,-.55,.2);put(seat,-.9,-.62,.2);put(Tk.p,-2.6,.4,.5);put(buf,1.2,-1.6,-.35);draw3(S1,[-.9,3.6,8.4],[-.6,2.3,-1.2],54,0);
 const g=X.createLinearGradient(0,0,0,760);g.addColorStop(0,'rgba(255,248,230,.98)');g.addColorStop(.7,'rgba(255,248,230,.92)');g.addColorStop(1,'rgba(255,248,230,0)');X.fillStyle=g;X.fillRect(0,0,1080,760);X.drawImage(logoB,572,112,480,480*logoB.height/logoB.width);
 const T2=(s,y,f,col,al='left',x=50)=>{X.font=`800 ${f}px An`;X.textAlign=al;X.textBaseline='alphabetic';X.lineJoin='round';X.lineWidth=f*.13;X.strokeStyle='#fff';X.strokeText(s,x,y);X.fillStyle=col;X.fillText(s,x,y)};T2('બિલ પાસ,',270,115,INK);T2('બસ સ્ટેન્ડ',410,105,INK);T2('ગાયબ!',670,230,'#e2202a','center',540);big('?',[880,860],260,1);chip('ત્યાં તો ભેંસ ઊભી!',1600,1,{f:72,...RED});return cv.toDataURL('image/jpeg',.95)};
window.ready=true;
