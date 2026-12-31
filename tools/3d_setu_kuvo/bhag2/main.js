import * as T from './three.module.js';import{U,B,INK,nid,rnd,tex,wr}from'./kit.js';import{person,cap,ell}from'./big.js';import{bus}from'./veh.js';import{end}from'./text.js';
const W=+new URLSearchParams(location.search).get('w'),H=W*16/9,SS=1.5,RW=Math.round(W*SS),RH=Math.round(H*SS),K=W/1080;
await Promise.all(['800 40px An','700 40px An','800 condensed 40px An','700 condensed 40px An'].map(f=>document.fonts.load(f,'ભારત A1')));const im=async n=>{const i=new Image();i.src=n;await i.decode();return i};const logoB=await im('logo_orig.png');const logoE=logoB;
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
const g3=b=>b.mesh();const M=(sc,o)=>(sc.add(o),o);
const TE=30.6;window.TE=TE;
const S1=new T.Scene();
{const b=new B();b.quad([-90,0,70],[90,0,70],[90,0,-140],[-90,0,-140],'#d9c79c',2,0);
 function tree(x,z,k=1){const id=nid();b.cyl(x,1.3*k,z,.24*k,.15*k,2.6*k,'#8d6a55',id,0,'y',8);for(const[u,v,w,r]of[[0,3.6,0,1.35],[-1,3.1,.2,1],[1,3.2,-.1,1.05]])b.geo(new T.IcosahedronGeometry(r*k,2),new T.Matrix4().makeTranslation(x+u*k,v*k,z+w*k),['#7fae78','#8dbb82','#6f9f6c'][rnd()*3|0],nid(),0)}
 function house(x,z,col,ry=0){const id=nid(),P=(u,y,v)=>[x+u*Math.cos(ry)+v*Math.sin(ry),y,z-u*Math.sin(ry)+v*Math.cos(ry)];b.box(x,1.4,z,3.6,2.8,3,col,id,0,ry);for(const s of[-1,1])b.quad(P(-2.1,2.7,s*1.8),P(2.1,2.7,s*1.8),P(2.1,4.1,0),P(-2.1,4.1,0),'#c9685a',id+1,0);let p=P(-.6,.9,1.52);b.box(p[0],p[1],p[2],.9,1.8,.06,'#6d5468',id+2,0,ry);p=P(.95,1.6,1.52);b.box(p[0],p[1],p[2],.8,.8,.06,'#5d7fa8',id+3,0,ry)}
 for(const[x,z,c,r]of[[-9,-11,'#e8d9b0',.4],[-4,-15,'#b9d3d6',0],[3.5,-16,'#efc7a8',-.1],[9,-10,'#d9cbe0',-.5]])house(x,z,c,r);
 for(let i=0;i<46;i++)tree((rnd()-.5)*60,-21-rnd()*30,.8+rnd()*.7);tree(-5.6,-3.4,1.1);tree(6.4,-5,1);
 for(let i=0;i<140;i++){const x=(rnd()-.5)*24,z=-9+rnd()*14;if(x*x+z*z<9)continue;for(let k=-1;k<2;k++)b.geo(new T.ConeGeometry(.05,.45,3),new T.Matrix4().makeRotationZ(-k*.5).setPosition(x+k*.1,.22,z),'#8ea873',7,0)}
 S1.add(g3(b))}
// ---- the well: open stone ring you can look into
const ringMesh=(r0,y0,r1,y1,col,gr)=>{const b=new B();for(let i=0;i<40;i++){const a=i/40*6.2832,c=(i+1)/40*6.2832,P=(r,q,y)=>[Math.cos(q)*r,y,Math.sin(q)*r];b.quad(P(r0,a,y0),P(r0,c,y0),P(r1,c,y1),P(r1,a,y1),col,gr,0)}return g3(b)};
{const id=nid();
 S1.add(ringMesh(1.5,.02,1.5,1.25,'#b9ab98',id),ringMesh(1.18,.02,1.18,1.25,'#6e6258',id+1),ringMesh(1.18,1.25,1.5,1.25,'#d8cbb5',id+2));
 const b=new B();for(let r=0;r<4;r++)for(let i=0;i<18;i++){const a=(i+(r%2)*.5)/18*6.2832;b.box(Math.cos(a)*1.52,.2+r*.3,Math.sin(a)*1.52,.05,.27,.46,['#a89a87','#c4b7a2','#968978'][(i+r)%3],nid(),0,-a)}
 for(const x of[-1.34,1.34])b.cyl(x,2.0,0,.09,.09,1.6,'#8d6a55',nid(),0);b.cyl(0,2.75,0,.07,.07,2.9,'#8d6a55',nid(),0,'x');b.geo(new T.TorusGeometry(.2,.05,8,24),new T.Matrix4().setPosition(0,2.55,0),'#5d5769',nid(),0);S1.add(g3(b))}
const disc=(r,col,gr)=>{const b=new B();b.geo(new T.CircleGeometry(r,40),new T.Matrix4().makeRotationX(-Math.PI/2),col,gr,0);return g3(b)};
const floor=M(S1,disc(1.18,'#8f7456',nid()));floor.position.y=.04;
const water=M(S1,disc(1.17,'#3f86c4',nid()));
const cracks=M(S1,(()=>{const b=new B();for(let i=0;i<14;i++){const a=rnd()*6.28,r=rnd()*.9;b.box(Math.cos(a)*r,.06,Math.sin(a)*r,.55,.01,.025,'#4a3a2c',nid(),0,rnd()*3)}return g3(b)})());
function frog(){const g=new T.Group(),b=new B(),i=nid(),c='#6fae4f';ell(b,[0,.14,0],[.19,.13,.22],c,i);for(const s of[-1,1]){ell(b,[s*.1,.27,.14],[.07,.07,.07],c,i+1);ell(b,[s*.1,.29,.2],[.03,.03,.02],INK,i+2,1);ell(b,[s*.19,.07,-.06],[.09,.06,.14],c,i+3)}g.add(g3(b));return g}
const fr=M(S1,frog());
function lantern(){const g=new T.Group(),b=new B(),i=nid();b.cyl(0,0,0,.13,.13,.06,'#35313f',i,0);b.cyl(0,.16,0,.1,.08,.24,'#ffd36b',i+1,50);b.cyl(0,.32,0,.12,.05,.08,'#35313f',i,0);b.geo(new T.TorusGeometry(.11,.015,6,20),new T.Matrix4().setPosition(0,.42,0),'#35313f',i,0);g.add(g3(b));return g}
const lamp=M(S1,lantern());
const chap=M(S1,(()=>{const g=new T.Group(),b=new B();for(const[x,r]of[[-.22,.15],[.22,-.1]]){const i=nid();ell(b,[x,.07,0],[.17,.07,.38],'#8d5a41',i,0,r);ell(b,[x,.14,.1],[.14,.05,.07],'#4a2f24',i+1,0,r)}g.add(g3(b));return g})());
function bapa(o={}){const g=person({shirt:'#f4f1f2',pant:'#e6d8b8',pose:'stand',mus:0,...o}),b=new B(),i=nid();
 ell(b,[0,1.9,-.02],[.25,.15,.24],'#e2483b',i);b.geo(new T.TorusGeometry(.2,.07,10,30),new T.Matrix4().makeRotationX(Math.PI/2+.08).setPosition(0,1.87,0),'#f0694c',i+1);
 for(const s of[-1,1]){cap(b,[0,1.645,.21],[s*.15,1.61,.175],.042,.016,'#f4f1f2',i+2);cap(b,[s*.035,1.835,.19],[s*.125,1.845,.165],.02,.015,'#f4f1f2',i+3)}g.add(g3(b));return g}
const tiku=(o={})=>{const g=person({shirt:'#f2bf3f',pant:'#3f78b8',mus:0,pose:'stand',...o});g.scale.setScalar(.74);return g};
const Bp={s:M(S1,bapa()),t:M(S1,bapa({pose:'think'})),p:M(S1,bapa({pose:'point'})),w:M(S1,bapa({pose:'wave'}))};
const Tk={s:M(S1,tiku()),t:M(S1,tiku({pose:'think'})),p:M(S1,tiku({pose:'point'}))};
const vill=[['#8fa8c8','#35313f',0,'point'],['#c9685a','#c9685a',1,'wave'],['#7fae78','#4a4556',0,'think'],['#d9a0b8','#8d5a7a',1,'stand'],['#f4f1f2','#4a4556',0,'wave']].map(([s,p,l,q])=>M(S1,person({shirt:s,pant:p,lady:l,pose:q})));
function draw3(cam,look,fov,t,night){C.position.set(...cam);C.fov=fov;C.lookAt(...look);C.updateProjectionMatrix();C.updateMatrixWorld();U.cam.value.copy(C.position);U.dv.value.forEach(q=>q.set(999,0,0,0));U.deckY.value=-99;U.gap.value=9999;
 S1.updateMatrixWorld();R.setRenderTarget(rt);R.setClearColor(0,0);R.clear();R.render(S1,C);pm.uniforms.iV.value.multiplyMatrices(C.matrixWorld,C.projectionMatrixInverse);pm.uniforms.boil.value=Math.floor(t*6)*3.7;pm.uniforms.night.value=night;R.setRenderTarget(null);R.render(fsn,fc);
 X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.drawImage(R.domElement,0,0,W,H);X.setTransform(K,0,0,K,0,0)}
const RED={bg:'#e2483b',c:'#fff'},GRN={bg:'#3f9a6b',c:'#fff'},CRM={bg:'#fff8e6'},BLU={bg:'#24487f',c:'#fff'};
const put=(g,x,z,ry=0,y=0)=>{g.visible=true;g.position.set(x,y,z);g.rotation.y=ry};
const moon=(x,y,a=1)=>{glow([x,y],240,'rgba(200,215,255,.55)',a);X.fillStyle='#fff6d8';X.beginPath();X.arc(x,y,62,0,7);X.fill();X.lineWidth=6;X.strokeStyle=INK;X.stroke()};
function clock(p,r,h,a){if(a<=0)return;X.save();X.translate(...p);const k=back(a);X.scale(k,k);X.fillStyle='#fff8e6';X.strokeStyle=INK;X.lineWidth=12;X.beginPath();X.arc(0,0,r,0,7);X.fill();X.stroke();for(let i=0;i<12;i++){const q=i*.5236;X.lineWidth=7;X.beginPath();X.moveTo(Math.cos(q)*r*.8,Math.sin(q)*r*.8);X.lineTo(Math.cos(q)*r*.9,Math.sin(q)*r*.9);X.stroke()}X.lineCap='round';for(const[l,q,wd]of[[.75,h*6.2832,10],[.5,h*.5236,15]]){X.lineWidth=wd;X.beginPath();X.moveTo(0,0);X.lineTo(Math.sin(q)*r*l,-Math.cos(q)*r*l);X.stroke()}X.restore()}
// props for part 2
function stall(){const g=new T.Group(),b=new B(),i=nid();b.box(0,.7,0,1.5,.12,.7,'#8d6a55',i,0);for(const x of[-.65,.65])b.box(x,.33,0,.1,.66,.6,'#6d4f40',i+1,0);b.box(0,.82,0,1.2,.12,.45,'#e8c25a',i+2,0);for(let k=0;k<11;k++){const x=-.55+k*.11;b.cyl(x,1.15,(k%3)*.07-.07,.012,.012,.55,'#5a3b2e',i+3,0);b.box(x,1.44,(k%3)*.07-.07,.04,.05,.04,'#ff7a3a',i+4,50)}g.add(g3(b));return g}
const st1=M(S1,stall()),st2=M(S1,stall());
function ghost(){const g=new T.Group(),b=new B(),i=nid(),c='#eef3ff';ell(b,[0,1.55,0],[.5,.62,.4],c,i,50);b.geo(new T.ConeGeometry(.5,1.1,20),new T.Matrix4().makeRotationX(Math.PI).setPosition(0,.75,0),c,i,50);for(const s of[-1,1]){ell(b,[s*.17,1.68,.37],[.08,.13,.06],INK,i+1,1);ell(b,[s*.55,1.3,.12],[.26,.09,.1],c,i+2,50,0,s*.4)}ell(b,[0,1.36,.39],[.1,.13,.05],INK,i+3,1);b.box(.72,1.38,.2,.16,.2,.1,'#e2483b',i+4,50);b.box(.72,1.38,.26,.1,.12,.02,'#ffffff',i+5,50);g.add(g3(b));return g}
const gh=M(S1,ghost());
const box=M(S1,(()=>{const g=new T.Group(),b=new B(),i=nid();b.box(0,.45,0,1.0,.9,.7,'#d9463b',i,0);b.box(0,.93,0,1.1,.08,.8,'#f2bf3f',i+1,0);b.box(0,.98,0,.45,.02,.08,INK,i+2,0);g.add(g3(b));return g})());
const tap=M(S1,(()=>{const g=new T.Group(),b=new B(),i=nid();b.box(0,.04,0,1.3,.08,1.0,'#b9ab98',i,0);b.cyl(0,.8,-.2,.09,.09,1.6,'#6f7686',i+1,0);b.cyl(0,1.5,.08,.08,.08,.6,'#9aa2b2',i+2,0,'z');b.cyl(0,1.37,.36,.075,.075,.24,'#9aa2b2',i+3,0);b.cyl(0,1.66,.1,.04,.04,.2,'#9aa2b2',i+4,0);b.cyl(0,1.77,.1,.035,.035,.36,'#e2483b',i+5,0,'x');g.add(g3(b));return g})());
const smoke=(x,y,z,t)=>{for(let k=0;k<3;k++){X.beginPath();for(let i=0;i<=20;i++){const q=i/20,p=PJ(x-.35+k*.35+Math.sin(q*7+t*3+k*2)*.12*q,y+q*1.3,z);i?X.lineTo(...p):X.moveTo(...p)}X.lineCap='round';X.lineWidth=9;X.strokeStyle='rgba(255,255,255,.65)';X.stroke()}};
const stink=(p,t,a)=>{if(a<=0)return;X.save();X.globalAlpha=a;for(let k=-1;k<2;k++){X.beginPath();for(let i=0;i<=20;i++){const x=p[0]+k*120+Math.sin(i*.8+t*6+k)*26,y=p[1]-i*13;i?X.lineTo(x,y):X.moveTo(x,y)}X.lineCap='round';X.lineWidth=24;X.strokeStyle=INK;X.stroke();X.lineWidth=15;X.strokeStyle='#8fe05a';X.stroke()}X.restore()};
// phrase start times (from the voice pauses)
const c=[0,4.26,6.84,9.05,12.08,15.38,18.58,21.59,27.16,29.2,TE];
function scene(t){let n=0;while(n<c.length-2&&t>=c[n+1])n++;const u=t-c[n],E=c[n+1],d=E-c[n],e=ss(0,1,u/d);
 const dr=[],io=(a,b)=>Math.min(cl((t-a)/.28),cl((b-t)/.12));const tag=(s,a,b,o)=>dr.push(()=>chip(s,o?.y||1420,io(a,b),o));
 let cam,look,fov=50,night=0;[...Object.values(Bp),...Object.values(Tk),...vill,fr,lamp,chap,water,floor,cracks,st1,st2,gh,box,tap].forEach(g=>g.visible=false);
 const wet=y=>{floor.visible=true;water.visible=y>0;if(y>0)water.position.y=y+Math.sin(t*5)*.012;else cracks.visible=true};
 const ripple=(y,a)=>dr.push(()=>{for(let i=0;i<3;i++){const q=(t*.7+i/3)%1;X.save();X.globalAlpha=a*(1-q);X.strokeStyle='#d8f0ff';X.lineWidth=5;X.beginPath();for(let k=0;k<=48;k++){const s=k/48*6.2832,p=PJ(Math.cos(s)*q*1.1,y+.02,Math.sin(s)*q*1.1);k?X.lineTo(...p):X.moveTo(...p)}X.stroke();X.restore()}});
 const crowd=()=>{const P=[[-3.1,.2,1.2],[3.0,.1,-1.1],[-1.9,-2.2,.5],[1.9,-2.3,-.5],[0,-3.0,0]];vill.forEach((v,i)=>{const[x,z,r]=P[i];put(v,x,z,r,Math.abs(Math.sin(t*4+i*2))*.07)})};
 switch(n){
 case 0:{wet(.8);crowd();put(st1,-1.9,2.3,.25);put(st2,1.9,2.3,-.25);cam=mx([0,4.6,11.4],[0,3.8,9.2],e);look=[0,1.2,0];dr.push(()=>{smoke(-1.9,1.4,2.3,t);smoke(1.9,1.4,2.3,t+1)});tag('કૂવામાં પાણી આવ્યું!',-.3,1.5,{f:92,...BLU});tag('અને ગામમાં…',1.5,2.3,{f:96,...CRM});tag('અગરબત્તીનો ધંધો',2.3,4.26,{f:96,y:1380});tag('ખૂલી ગયો! 💰',2.9,4.26,{f:110,y:1530,...RED});break}
 case 1:{wet(.8);crowd();const g=t>=5.45;if(g)put(gh,0,0,0,1.0+Math.sin(t*4)*.15);cam=mx([0,3.8,10.4],[0,3.4,9.0],e);look=[0,1.9,0];tag('કોઈ કહે…',4.3,5.55,{f:96,...CRM});dr.push(()=>{if(!g)big('ચમત્કાર! 🙏',[540,620],150,(t-4.6)/.3)});tag('કોઈ કહે ભૂત! 👻',5.6,6.84,{f:104,...BLU});break}
 case 2:{wet(.8);put(box,1.9,2.0,-.3);put(Bp.p,-.1,2.1,1.2);put(vill[0],3.4,1.4,-1);cam=mx([1.2,3.6,9.4],[1.6,3.0,7.0],e);look=[1.4,1.1,1];dr.push(()=>{const p=PJ(1.9,.55,2.4);big('દાન પેટી',p,58,(t-6.9)/.25,'#fff8e6');for(let i=0;i<4;i++){const q=(t*1.4+i*.25)%1,a=PJ(1.9+(i%2?.12:-.12),2.3-q*1.2,2);X.fillStyle='#ffd84f';X.strokeStyle=INK;X.lineWidth=5;X.beginPath();X.arc(...a,22,0,7);X.fill();X.stroke()}});tag('એક ભાઈએ તો…',6.9,7.8,{f:96,...CRM});tag('દાનપેટી પણ મૂકી દીધી!',7.8,9.05,{f:86,...RED});break}
 case 3:{night=.74;wet(.05);put(Tk.t,-2.5,.6,1.1);put(lamp,-1.9,1.0);cam=mx([-1.6,3.4,9.4],[-1.7,3.0,7.4],e);look=[-1.2,1.0,0];dr.push(()=>{glow(PJ(-1.9,.2,1.0),230,'rgba(255,190,80,.8)',.8);for(let i=0;i<3;i++){const k=(t-10.66-i*.32)/.25;if(k>0){moon(330+i*210,560,back(k));big(String(i+1),[330+i*210,560],70,k,'#fff')}}});tag('પણ ટીકુને શંકા ગઈ! 🤨',9.1,10.66,{f:84});tag('ત્રણ રાત જાગ્યો',10.7,12.08,{f:100,...BLU});break}
 case 4:{night=.74;const off=t>=14.2;const y=off?.8:mix(.08,.8,ss(12.5,13.9,t));wet(y);if(!off)ripple(y,ss(12.6,13,t));cam=mx([0,7.0,6.0],[0,5.6,4.8],e);look=[0,.7,-.2];dr.push(()=>{moon(170,560);clock([870,640],125,off?4:2,off?1:(t-12.1)/.3)});tag('રોજ બરાબર',12.1,14.2,{f:90,y:1350,...CRM});tag('2 વાગ્યે પાણી ચાલુ!',12.9,14.2,{f:92,y:1500,...GRN});tag('4 વાગ્યે બંધ! 🚫',14.23,15.38,{f:104,...RED});break}
 case 5:{night=.74;wet(.8);put(Tk.p,-1.5,2.2,.9);put(Bp.t,-2.7,1.3,1.0);put(lamp,-2.0,2.7);const g=t>=16.8;if(g)put(gh,.9,.4,-.3,.4+Math.sin(t*4)*.12);cam=mx([-.8,3.4,11.4],[-.5,3.2,10.4],e);look=[-.5,1.4,.4];dr.push(()=>{glow(PJ(-2.0,.2,2.7),220,'rgba(255,190,80,.8)',.8);if(g){const p=PJ(1.62,1.8+Math.sin(t*4)*.12,.45);ring(p,75,ss(16.9,17.4,t))}});tag('ટીકુ કહે, “બાપા…',15.4,16.8,{f:90,...CRM});tag('ભૂત ઘડિયાળ',16.85,18.58,{f:104,y:1360});tag('પહેરતું થયું? ⌚',17.4,18.58,{f:104,y:1520,...RED});break}
 case 6:{night=.5;wet(1.0);put(Tk.s,-1.9,.3,1.35);const smell=t>=20.3;cam=mx([1.4,3.4,6.6],[.9,3.0,5.2],e);look=[-.6,1.1,0];dr.push(()=>{stink(PJ(.1,1.3,0),t,ss(19.0,19.5,t));if(smell)big('છી! 🤢',[760,640],120,(t-20.4)/.3,'#8fe05a')});tag('પછી પાણી સૂંઘ્યું…',18.6,20.36,{f:92,...CRM});tag('દવા જેવી વાસ! 💊',20.38,21.59,{f:104,...RED});break}
 case 7:{const dry=t>=23.85;night=dry?0:.5;put(tap,0,3.2,0);put(Tk.t,-1.5,2.8,1.1);if(dry)put(Bp.t,1.6,2.6,-.9);cam=dry?mx([0,2.8,9.6],[0,2.4,8.2],ss(23.85,27,t)):mx([.6,2.8,8.6],[.2,2.6,7.8],ss(21.6,23.8,t));look=[0,1.2,2.6];if(dry)dr.push(()=>{const p=PJ(0,1.05,3.55);cross(p,55,(t-25.6)/.3);big('6 મહિના!',[540,560],170,(t-24.9)/.3)});else dr.push(()=>stink([540,760],t,.8));tag('આવી વાસ તો…',21.65,22.5,{f:96,...CRM});tag('નળના પાણીમાં આવે! 🚰',22.5,23.85,{f:88,...BLU});tag('પણ ગામના નળમાં તો…',23.9,25.3,{f:84,...CRM});tag('ટીપુંય નથી આવ્યું!',25.5,27.16,{f:100,...RED});break}
 case 8:{night=.74;wet(.8);ripple(.8,.9);cam=mx([0,6.6,3.8],[0,5.0,2.8],e);look=[0,.7,0];dr.push(()=>{ring(PJ(0,.8,0),330,ss(27.3,27.8,t));big('?',[540,560],300,(t-27.5)/.3)});tag('તો આ પાણી કોનું?',27.2,29.2,{f:100,...RED});break}
 default:{night=.74;wet(.8);put(Tk.t,-3.3,-1.0,.8);put(lamp,-2.7,-.6);cam=mx([-2,3.4,9.4],[-2.4,3.0,7.4],e);look=[-1.9,1.0,-.7];dr.push(()=>{moon(880,520);glow(PJ(-2.7,.2,-.6),200,'rgba(255,190,80,.8)',.7);big('ભાગ 3',[540,700],170,(t-29.2)/.3)});tag('જવાબ ભાગ ત્રણમાં!',29.25,TE+1,{f:94,y:1360,...BLU});tag('ફોલો કરો 👆',29.9,TE+1,{f:96,y:1510,...GRN})}}
 return{n,u,cam,look,fov,night,dr}}
function topbar(){X.drawImage(logoB,712,190,330,330*logoB.height/logoB.width);X.font='700 34px An';X.textAlign='left';X.textBaseline='middle';X.fillStyle='rgba(29,26,36,.65)';X.beginPath();X.roundRect(34,200,250,60,12);X.fill();X.fillStyle='#fff';X.fillText('કાલ્પનિક વાર્તા',54,232)}
window.frame=t=>{if(t>=TE){X.setTransform(K,0,0,K,0,0);X.globalAlpha=1;end(X,t-TE,logoE);X.globalAlpha=1;return cv.toDataURL('image/jpeg',.95)}
 const s=scene(t);draw3(s.cam,s.look,s.fov,t,s.night);s.dr.forEach(f=>f());topbar();
 if(s.n>0&&s.u<.1){X.fillStyle=`rgba(255,255,255,${.34*(1-s.u/.1)})`;X.fillRect(0,0,1080,1920)}
 return cv.toDataURL('image/jpeg',.95)};
window.cover=()=>{scene(5.9);put(gh,0,0,0,.45);draw3([0,4.6,10.6],[0,3.0,0],52,0,.62);glow(PJ(0,1.8,0),300,'rgba(200,215,255,.7)',.6);
 X.drawImage(logoB,640,190,400,400*logoB.height/logoB.width);
 const T2=(s,y,f,col)=>{X.font=`800 ${f}px An`;X.textAlign='center';X.textBaseline='alphabetic';X.lineJoin='round';X.lineWidth=f*.16;X.strokeStyle=INK;X.strokeText(s,540,y);X.fillStyle=col;X.fillText(s,540,y)};
 T2('કૂવાનો',700,170,'#fff');T2('ચમત્કાર?',890,180,'#ffd84f');chip('ભાગ 2: ચમત્કાર કે ભૂત?',1560,1,{f:80,...RED});chip('કાલ્પનિક વાર્તા',1700,1,{f:46,...CRM});return cv.toDataURL('image/jpeg',.95)};
window.ready=true;
