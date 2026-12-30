import * as T from './three.module.js';import{U,B,INK,nid,rnd,tex,wr}from'./kit.js';import{person}from'./big.js';import{coach,loco,world}from'./rail.js';import{car}from'./veh.js';import{end}from'./text.js';
const W=+new URLSearchParams(location.search).get('w'),H=W*16/9,SS=1.5,RW=Math.round(W*SS),RH=Math.round(H*SS),K=W/1080;
await Promise.all(['800 40px An','700 40px An','800 condensed 40px An','700 condensed 40px An'].map(f=>document.fonts.load(f,'ભારત A1')));const im=async n=>{const i=new Image();i.src=n;await i.decode();return i};const logoE=await im('logo_end.png'),logoB=await im('logo_toli.png');
const WD=await(await fetch('words.json')).json(),w=i=>WD[i][1];
const R=new T.WebGLRenderer({preserveDrawingBuffer:true,antialias:false});R.setSize(RW,RH,false);R.outputColorSpace=T.LinearSRGBColorSpace;
const S=new T.Scene(),C=new T.PerspectiveCamera(58,9/16,.12,700);U.gap.value=9999;world(S);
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
const add=o=>(S.add(o),o);
// station world: straight train
const MT=[add(coach('r',{x:1,rear:1})),add(coach('b')),add(coach('b')),add(coach('b'))],LO=add(loco('#f0953c'));
const drv=add(person({shirt:'#f4f1f2',pant:'#35313f',cap:1,tie:1,pose:'wave'}));
// ---- curve stage
const S2=new T.Scene(),RC=38,TG=.82;
const P2=(a,off=0)=>[RC-(RC+off)*Math.cos(a),0,-(RC+off)*Math.sin(a)];// off>0 = outer (left)
{const g=new B();g.quad([-200,0,160],[200,0,160],[200,0,-200],[-200,0,-200],'#bcd493',2,0);S2.add(g.mesh());const b=new B();
 const strip=(o0,o1,y,col,id,a0=-1.6,a1=2.4,n=200)=>{for(let i=0;i<n;i++){const p=a0+(a1-a0)*i/n,q=a0+(a1-a0)*(i+1)/n,v=(a,o)=>{const r=P2(a,o);return[r[0],y,r[2]]};b.quad(v(p,o0),v(p,o1),v(q,o1),v(q,o0),col,id,0)}};
 strip(2.2,-2.2,.06,'#b3acb8',5);for(let a=-1.6;a<2.4;a+=.75/RC){const p=P2(a);b.box(p[0],.13,p[2],2.5,.14,.28,'#d3cdd6',7,0,-a)}
 strip(TG+.07,TG-.07,.34,'#7d7690',11);strip(-TG+.07,-TG-.07,.34,'#7d7690',13);
 const tree=(x,z,k)=>{const id=nid();b.cyl(x,1.3*k,z,.22*k,.14*k,2.6*k,'#8d6a55',id,0,'y',8);for(const[u,v,w,r]of[[0,3.7,0,1.35],[-1,3.2,.2,1],[1,3.3,-.1,1.05]])b.geo(new T.IcosahedronGeometry(r*k,2),new T.Matrix4().makeTranslation(x+u*k,v*k,z+w*k),['#7fae78','#8dbb82','#6f9f6c'][rnd()*3|0],nid(),0)};
 for(let i=0;i<150;i++){const a=-1.3+rnd()*3.4,o=(rnd()<.5?1:-1)*(6+rnd()*26);const p=P2(a,o);tree(p[0],p[2],.7+rnd()*.6)}
 S2.add(b.mesh())}
const CT=[coach('r',{x:1,rear:1}),coach('b'),coach('b')],CL2=loco('#f0953c');[...CT,CL2].forEach(g=>S2.add(g));
const onCurve=(g,s,t,v)=>{const a=s/RC,p=P2(a);g.position.set(p[0],.02,p[2]);g.rotation.y=-a;g.userData.ws?.forEach(q=>q.rotation.x=-v*t/.44)};
const trainC=(s,t,v=12)=>{CT.forEach((g,i)=>onCurve(g,s+i*17,t,v));onCurve(CL2,s+3*17-4+4,t,v)};
// ---- studio wheelset (cone, flange)
const S3=new T.Scene(),WR=x=>.78-(x-.72)*.55;// radius along wheel, x = distance from centre
{const b=new B();b.quad([-30,-.9,12],[30,-.9,12],[30,-.9,-60],[-30,-.9,-60],'#c9c2d4',2,0);for(const s of[-1,1]){b.box(s*1.02,-.14,-20,.16,.24,70,'#8d879f',nid(),0);b.box(s*1.02,-.01,-20,.24,.04,70,'#e8e4ee',nid(),0);b.box(s*1.02,-.3,-20,.34,.08,70,'#6d667c',nid(),0)}
 S3.add(b.mesh())}
const ties=new T.Group();{const b=new B();for(let z=-48;z<10;z+=.9)b.box(0,-.6,z,3.4,.5,.36,'#a88a73',nid(),0);ties.add(b.mesh())}S3.add(ties);
const WS=new T.Group(),spin=new T.Group();WS.add(spin);S3.add(WS);
{const b=new B();const lathe=(pts,col,id,sx)=>{const g=new T.LatheGeometry(pts.map(p=>new T.Vector2(p[0],p[1])),56);const m=new T.Matrix4().makeRotationZ(-sx*Math.PI/2);b.geo(g,m,col,id,0)};
 for(const s of[-1,1]){const id=nid();// y of lathe = distance outwards from centre
  lathe([[WR(.72),.72],[WR(1.32),1.32]],'#e2483b',id,s);lathe([[0,1.32],[WR(1.32),1.32]],'#c23b31',nid(),s);
  lathe([[0,.6],[.95,.6]],'#a8332c',nid(),s);lathe([[.95,.6],[.95,.72]],'#a8332c',nid(),s);lathe([[.95,.72],[WR(.72),.72]],'#c23b31',nid(),s);
  b.cyl(s*1.36,0,0,.17,.17,.1,'#ffd84f',nid(),0,'x',20);for(let i=0;i<3;i++){const q=i*2.0944;b.cyl(s*1.34,Math.sin(q)*.3,Math.cos(q)*.3,.07,.07,.05,i?'#f4f1f2':'#ffd84f',nid(),0,'x',12)}}
 b.cyl(0,0,0,.14,.14,1.3,'#aaa4b6',nid(),0,'x',24);spin.add(b.mesh())}
const tor=(col,x,r)=>{const b=new B();b.geo(new T.TorusGeometry(r,.035,10,64),new T.Matrix4().makeRotationY(Math.PI/2),col,nid(),50);const m=b.mesh();m.position.x=x;WS.add(m);return m};
const rL=tor('#ffd84f',-1,WR(1)),rR=tor('#ffd84f',1,WR(1)),rF=tor('#ffd84f',-.66,.97),rF2=tor('#ffd84f',.66,.97);
const setW=(d,ang)=>{const a=WR(1-d),c=WR(1+d);WS.position.set(-d,(a+c)/2,0);WS.rotation.z=Math.atan2(c-a,2);spin.rotation.x=-ang;rL.position.x=-1+d;rL.scale.set(1,a/WR(1),a/WR(1));rR.position.x=1+d;rR.scale.set(1,c/WR(1),c/WR(1))};
// ---- road stage
const S4=new T.Scene();{const b=new B();b.quad([-60,0,60],[60,0,60],[60,0,-120],[-60,0,-120],'#d8cfae',2,0);b.quad([-3.6,.02,60],[3.6,.02,60],[3.6,.02,-120],[-3.6,.02,-120],'#77717f',3,0);for(let z=-100;z<50;z+=4)b.box(0,.035,z,.14,.01,2,'#f4f1f2',5,0);
 for(const[x,z,r]of[[1.55,0,1.25],[-1.9,-11,.9],[1.1,-24,1],[-1,9,.6]]){const id=nid();b.cyl(x,.05,z,r,r,.02,'#8d7a66',id,0,'y',14);b.cyl(x,.065,z,r*.72,r*.72,.02,'#4a3f3a',id+1,1,'y',11)}
 for(let z=-90;z<30;z+=9)for(const x of[-9,10]){const id=nid();b.cyl(x,1.2,z,.2,.14,2.4,'#8d6a55',id,0,'y',8);b.geo(new T.IcosahedronGeometry(1.4,2),new T.Matrix4().makeTranslation(x,3.2,z),'#7fae78',nid(),0)}S4.add(b.mesh())}
const CARq=car('#3f78b8'),CAR=CARq.isObject3D?CARq:CARq.mesh();S4.add(CAR);const man=person({shirt:'#f2bf3f',pant:'#5d4b4a',pose:'point'});S4.add(man);
const CM=person({shirt:'#f2bf3f',pant:'#5d4b4a',pose:'think'});S3.add(CM);CM.visible=false;CM.position.set(.22,-.75,2.9);CM.rotation.y=-.25;CM.scale.setScalar(.9);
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
const steer=(p,r,rot,a)=>{if(a<=0)return;X.save();X.translate(...p);const k=back(a);X.scale(k,k);X.rotate(rot);const go=(w,c)=>{X.lineWidth=w;X.strokeStyle=c;X.lineCap='round';X.beginPath();X.arc(0,0,r,0,7);X.stroke();X.beginPath();for(const q of[0,Math.PI,Math.PI/2]){X.moveTo(0,0);X.lineTo(Math.cos(q)*r,Math.sin(q)*r)}X.stroke()};go(52,INK);go(34,'#fff8e6');X.fillStyle='#ffd84f';X.strokeStyle=INK;X.lineWidth=9;X.beginPath();X.arc(0,0,r*.24,0,7);X.fill();X.stroke();X.restore()};
const trace=(off,col,a,a0,a1)=>{if(a<=0)return;const pts=[];for(let i=0;i<=60*cl(a);i++){const p=P2(mix(a0,a1,i/60),off);pts.push(PJ(p[0],.4,p[2]))}if(pts.length<2)return;for(const[w,c]of[[30,INK],[18,col]]){X.lineWidth=w;X.strokeStyle=c;X.lineCap=X.lineJoin='round';X.beginPath();pts.forEach((p,i)=>i?X.lineTo(...p):X.moveTo(...p));X.stroke()}};
const spinMark=(p,r,t,a)=>{if(a<=0)return;X.save();X.translate(...p);X.rotate(t*3);for(let k=0;k<2;k++){X.rotate(Math.PI);for(const[w,c]of[[28,INK],[16,'#ffd84f']]){X.lineWidth=w;X.strokeStyle=c;X.lineCap='round';X.beginPath();X.arc(0,0,r,0,2.3);X.stroke()}const x=Math.cos(2.3)*r,y=Math.sin(2.3)*r;X.save();X.translate(x,y);X.rotate(2.3+Math.PI/2);X.beginPath();X.moveTo(34,0);X.lineTo(-8,-30);X.lineTo(-8,30);X.closePath();X.fillStyle='#ffd84f';X.fill();X.lineWidth=6;X.strokeStyle=INK;X.stroke();X.restore()}X.restore()};
const RED={bg:'#e2483b',c:'#fff'},GRN={bg:'#3f9a6b',c:'#fff'},CRM={bg:'#fff8e6'};
const IX=[4,13,17,21,30,38,41,48,56,60,67,73,80,92,100,105,112,116,123,129,138,145,153];const TE=65.5;const c=[0,...IX.map(i=>w(i)-.08),TE];
window.frame=t=>{if(t>=TE){X.setTransform(K,0,0,K,0,0);X.globalAlpha=1;end(X,t-TE,logoE);X.globalAlpha=1;return cv.toDataURL('image/jpeg',.95)}
 let n=0;while(n<c.length-2&&t>=c[n+1])n++;const u=t-c[n],E=c[n+1],d=E-c[n],k=u/d,e=ss(0,1,k);
 let sc=S,cam,look,fov=58,shk=0;const draw=[],io=(a,b)=>Math.min(cl((t-a)/.28),cl((b-t)/.12)),CY=1400;const tag=(s,a,b,o)=>draw.push(()=>chip(s,o?.y||CY,io(a,b),o));
 CT.forEach(g=>g.visible=true);CL2.visible=true;MT.forEach(g=>g.visible=false);CM.visible=!!window.CVR;LO.visible=false;drv.visible=false;man.visible=false;[rL,rR,rF,rF2].forEach(q=>q.visible=false);ties.position.z=0;
 const train=(v,z0)=>{const z=z0-v*u;MT.forEach((g,i)=>{g.visible=true;g.position.set(0,Math.abs(Math.sin(t*9+i))*.006,z-8-i*17);g.userData.ws.forEach(q=>q.rotation.x=-v*t/.44)});LO.visible=true;LO.position.set(0,0,z-4*17-9);return z};
 let delta=0,ang=t*4;const studio=()=>{sc=S3;fov=50;ties.position.z=(t*3)%.9};
 switch(n){
 case 0:{sc=S2;const s=4+14*u;trainC(s,t,14);const p=P2((s+24)/RC,9),q=P2((s+6)/RC,0);cam=[p[0],5.2,p[2]];look=[q[0],2.0,q[2]];tag('ટ્રેનમાં સ્ટિયરિંગ જ નથી!',-.2,E,{f:84,...RED});draw.push(()=>{steer([300,900],170,Math.sin(t*5)*.5,ss(-.2,.15,t));cross([300,900],150,(t-w(3)+.05)/.25)});break}
 case 1:{sc=S2;const s=14+10*u;trainC(s,t,10);const p=P2((s+2)/RC,0);cam=mx([p[0]-14,26,p[2]+22],[p[0]-10,30,p[2]+18],e);look=[p[0]+1,0,p[2]-9];fov=50;tag('હજારો ટન!',w(5),w(8),{f:110});tag('વાળે છે કોણ?',w(8),E,{f:100,...RED});draw.push(()=>big('?',[790,760],330,(t-w(12))/.3));break}
 case 2:{train(0,-2);drv.visible=true;drv.position.set(-3.1,1.12,4.6);drv.rotation.y=.25;cam=mx([-4.1,2.9,9.6],[-3.9,2.85,8.8],e);look=[-2.5,2.4,0];tag('ડ્રાઇવર?',c[2],w(14)-.05,{f:110});tag('ના રે ના!',w(14),E,{f:130,...RED});draw.push(()=>cross([540,900],230,(t-w(14))/.22));break}
 case 3:{studio();setW(0,ang);const q=mix(.75,.25,e);cam=[Math.sin(q)*7.6,mix(3.4,2.4,e),Math.cos(q)*7.6];look=[0,.5,0];tag('સમજીએ 3D એનિમેશનથી',c[3],E,{f:80,...GRN});break}
 case 4:{studio();setW(0,ang);cam=mx([0,1.7,8.4],[0,1.5,7.6],e);look=[0,.55,0];tag('એક જ ધરી!',w(26)-.3,E,{f:110});draw.push(()=>{const p=PJ(0,.62,0);arrow([p[0],p[1]-420],[p[0],p[1]-60],ss(w(26)-.4,w(26),t),40);ring(PJ(-1,.62,0),185,ss(w(22),w(23),t));ring(PJ(1,.62,0),185,ss(w(22),w(23),t))});break}
 case 5:{studio();setW(0,t*5);cam=mx([4.2,2.2,6.6],[3.4,2.0,6.2],e);look=[0,.5,0];fov=54;tag('એક ફરે, બીજું પણ!',c[5],E,{f:90});draw.push(()=>{const a=ss(c[5],c[5]+.3,t);spinMark(PJ(-1.3,.7,0),150,t,a);spinMark(PJ(1.3,.7,0),150,t,ss(w(33),w(33)+.3,t))});break}
 case 6:case 7:case 8:{sc=S2;const s=n==6?0:n==7?2:4;CT.forEach(g=>g.visible=false);CL2.visible=false;const a0=.05,a1=1.05,m=P2(.55,0);cam=mx([m[0]-4,66,m[2]+26],[m[0]-3,62,m[2]+22],ss(c[6],c[9],t));look=[m[0]+1,0,m[2]+1];fov=48;
  if(n==6)tag('હવે મુશ્કેલી જુઓ!',c[6],E,{f:96,...RED});
  draw.push(()=>{trace(TG+.3,'#e2483b',(t-w(42))/1.1,a0,a1);trace(-TG-.3,'#ffd84f',(t-w(46))/.6,a0,a1)});
  if(n==7){tag('બહારનો પાટો: લાંબો',w(42),E,{f:80,...RED,y:1350});tag('અંદરનો પાટો: ટૂંકો',w(46),E,{f:80,y:1490})}
  if(n==8){tag('આંટા: સરખા',w(48),E,{f:84,y:1340,...GRN});tag('અંતર: જુદું!',w(51),E,{f:84,y:1490,...RED});draw.push(()=>big('?',[810,720],340,(t-w(53))/.3))}break}
 case 9:{studio();setW(0,t*2.5);cam=mx([.6,2.2,8],[-1.9,1.3,4.6],e);look=mx([0,.5,0],[-1,.55,0],e);tag('જવાબ: પૈડાનો આકાર!',c[9],E,{f:88,...GRN});break}
 case 10:{studio();setW(0,t*2);cam=mx([-1.05,1.15,4.9],[-1.02,1.05,4.4],e);look=[-1.02,.62,0];tag('સીધું ગોળ નથી',w(62)-.35,w(64)-.05,{f:96});tag('થોડું ત્રાંસું!',w(65)-.1,E,{f:110,...RED});draw.push(()=>{const A=PJ(-.72,WR(.72)*2,0),B2=PJ(-1.32,WR(.72)+WR(1.32),0),H=PJ(-1.32,WR(.72)*2,0);const a=ss(w(62),w(63),t);if(a>0){X.setLineDash([22,18]);X.lineWidth=9;X.strokeStyle=INK;X.beginPath();X.moveTo(...A);X.lineTo(mix(A[0],H[0],a),H[1]);X.stroke();X.setLineDash([])}const b2=ss(w(65)-.1,w(66),t);if(b2>0){for(const[wd,cc]of[[30,INK],[18,'#ffd84f']]){X.lineWidth=wd;X.strokeStyle=cc;X.lineCap='round';X.beginPath();X.moveTo(...A);X.lineTo(mix(A[0],B2[0],b2),mix(A[1],B2[1],b2));X.stroke()}}});break}
 case 11:{studio();setW(0,t*2);cam=mx([0,1.5,8.2],[0,1.4,7.8],e);look=[0,.55,0];tag('અંદર: જાડું',w(69)-.1,E,{f:84,y:1360,...RED});tag('બહાર: પાતળું',w(72)-.15,E,{f:84,y:1500,...CRM});draw.push(()=>{for(const s of[-1,1]){const p=PJ(s*.78,1.45,0);arrow([p[0]-s*40,p[1]-330],[p[0],p[1]-25],ss(w(69)-.1,w(69)+.2,t),32,'#ffd84f');const q=PJ(s*1.3,1.05,0);arrow([q[0]+s*110,q[1]-250],[q[0]+s*8,q[1]-25],ss(w(72)-.15,w(72)+.15,t),22,'#fff8e6')}});break}
 case 12:{studio();delta=.2*ss(w(76),w(78)+.2,t);setW(delta,t*4);cam=[0,1.5,7.8];look=[0,.55,0];tag('વળાંક આવ્યો →',c[12],w(76),{f:96,y:1400});tag('← ગાડી બહાર સરકી',w(76),E,{f:88,...RED});draw.push(()=>{arrow([700,620],[960,620],ss(c[12],c[12]+.3,t),46);const a=ss(w(76),w(78),t);arrow([520,1220],[220,1220],a,54,'#e2483b')});break}
 case 13:{studio();delta=.2;setW(delta,t*4);rL.visible=t>w(81);cam=mx([-.5,1.55,7.6],[-.9,1.5,6.6],e);look=mx([-.2,.55,0],[-.55,.6,0],e);tag('જાડા ભાગ પર ચડ્યું',w(82)-.2,w(88),{f:88});tag('એક આંટામાં વધુ અંતર!',w(88),E,{f:82,...GRN});draw.push(()=>{const p=PJ(-1.2,1.55,0);big('મોટો ઘેરો',[p[0]+60,p[1]-190],88,(t-w(84))/.3)});break}
 case 14:{studio();delta=.2;setW(delta,t*4);rR.visible=true;cam=mx([.5,1.55,7.6],[.9,1.5,6.6],e);look=mx([.2,.5,0],[.55,.45,0],e);tag('પાતળા ભાગ પર',w(94)-.2,w(99)-.1,{f:92,...CRM});tag('ઓછું અંતર!',w(99)-.05,E,{f:100,...RED});draw.push(()=>{const p=PJ(1.2,1.15,0);big('નાનો ઘેરો',[p[0]-50,p[1]-190],88,(t-w(95))/.3,'#fff8e6')});break}
 case 15:{sc=S2;const s=2+16*u+16*ss(c[15],c[16],t);trainC(s,t,16);const p=P2((s+25)/RC,0);cam=mx([p[0]-12,24,p[2]+30],[p[0]-9,27,p[2]+26],e);look=[p[0]+2,0,p[2]-5];fov=52;tag('આપોઆપ વળી ગઈ!',w(102)-.1,E,{f:96,...GRN});draw.push(()=>steer([230,620],110,0,ss(c[15],c[15]+.3,t)));draw.push(()=>cross([230,620],100,(t-w(102))/.25));break}
 case 16:case 17:{studio();setW(0,t*(n==16?2:1.5));rF.visible=true;rF2.visible=n==17;cam=n==16?mx([1.2,2.0,6.4],[-.1,1.3,3.9],e):mx([0,1.3,7.4],[0,1.45,8],e);look=n==16?mx([0,.5,0],[-.72,.5,0],e):[0,.5,0];
  if(n==16)tag('આ ઊંચી કિનારી શેની?',w(109)-.2,E,{f:84,...RED});else{tag('એ છે ચોકીદાર!',w(114)-.2,E,{f:110,...GRN});draw.push(()=>{for(const s of[-1,1]){const p=PJ(s*.66,1.6,0);arrow([p[0]+s*60,p[1]-300],[p[0],p[1]-40],ss(c[17],c[17]+.3,t),30)}})}break}
 case 18:case 19:{studio();delta=n==18?.31*ss(w(118),w(121),t):.31+Math.sin(t*40)*.006;setW(delta,t*4);rR.visible=rL.visible=false;cam=n==18?mx([0,1.3,7],[-.05,.95,3.7],e):mx([.25,.8,3.3],[0,.72,3.0],e);look=n==18?mx([0,.55,0],[-.75,.25,0],e):[-.8,.25,0];
  if(n==18){tag('તીખો વળાંક!',w(117)-.1,w(120),{f:100,...RED});tag('ત્યારે જ પાટાને અડે',w(120),E,{f:88});draw.push(()=>ring(PJ(-.98,.02,.45),90,ss(w(121),w(121)+.3,t)))}
  else{shk=.015;draw.push(()=>{const p=PJ(-.98,.02,.5);X.save();X.translate(...p);for(let i=0;i<14;i++){const q=(t*3.1+i*.137)%1,an=-2.9+i*.19+Math.sin(i*7)*.2,r0=40+q*300;X.lineCap='round';X.lineWidth=14*(1-q);X.strokeStyle=i%2?'#ffd84f':'#ff8a3c';X.beginPath();X.moveTo(Math.cos(an)*r0,Math.sin(an)*r0);X.lineTo(Math.cos(an)*(r0+70),Math.sin(an)*(r0+70));X.stroke()}X.restore();big('ચીંઈઈઈ!',[540+Math.sin(t*55)*14,560+Math.cos(t*47)*12],190,(t-w(126)+.15)/.25)})}break}
 case 20:{sc=S4;const q=cl((t-w(130))/(w(136)-w(130))),z=mix(7,0,q),in_=ss(w(136)-.1,w(136)+.1,t);CAR.position.set(1.0,-.28*in_,z);CAR.rotation.set(.07*in_,Math.PI,-.13*in_);cam=mx([-6.2,4.2,12],[-5.0,3.3,8],e);look=[.6,.8,1.0];shk=Math.exp(-Math.max(0,t-w(136))*6)*(t>w(136)?.12:0);tag('સ્ટિયરિંગ હાથમાં, તોય…',w(131),w(136),{f:82});tag('ગાડી ખાડામાં!',w(136),E,{f:110,...RED});break}
 case 21:{train(14,6);cam=mx([-5.6,3.3,13],[-5.0,3.1,11.5],e);const z=6-14*u;cam[2]+=-14*u;look=[0,2.2,z-6];tag('સ્ટિયરિંગ વગર,',w(139),w(143)-.05,{f:92});tag('ગાડી સીધી ચાલે!',w(143),E,{f:100,...GRN});break}
 case 22:{sc=S4;CAR.position.set(1.0,-.28,0);CAR.rotation.set(.07,Math.PI,-.13);man.visible=true;man.position.set(-1.7,.02,2.2);man.rotation.y=.5;cam=mx([-4.0,2.9,9.4],[-3.5,2.6,7.8],e);look=[-.3,1.25,0];tag('આવી અક્કલ રસ્તામાં',w(147),w(151)-.05,{f:88});tag('ક્યારે વપરાશે?',w(151),E,{f:110,...RED});draw.push(()=>big('?',[820,640],300,(t-w(152))/.3));break}
 default:{train(9,8);const z=8-9*u;cam=[-2.6,3.0,z+9.5];look=[-.6,2.4,z-5];tag('કોમેન્ટમાં કહો!',c[23],TE+.1,{f:104,...GRN})}}
 const cc=cam.map((q,i)=>q+shk*Math.sin(t*[71,83,59][i]));C.position.set(...cc);C.fov=fov;C.lookAt(...look);C.updateProjectionMatrix();C.updateMatrixWorld();U.cam.value.copy(C.position);U.dv.value.forEach(q=>q.set(999,0,0,0));
 const gp=U.deckY.value;U.deckY.value=sc===S?8.3:-99;
 sc.updateMatrixWorld();R.setRenderTarget(rt);R.setClearColor(0,0);R.clear();R.render(sc,C);pm.uniforms.iV.value.multiplyMatrices(C.matrixWorld,C.projectionMatrixInverse);pm.uniforms.boil.value=Math.floor(t*6)*3.7;pm.uniforms.night.value=0;R.setRenderTarget(null);R.render(fsn,fc);U.deckY.value=gp;
 X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.drawImage(R.domElement,0,0,W,H);X.setTransform(K,0,0,K,0,0);
 if(!window.clean){draw.forEach(f=>f());if(n==10||n==11){chip('સમજવા માટે ત્રાંસ વધારીને બતાવ્યો છે',1600,1,{f:38,...CRM})}if(n>0&&u<.1){X.fillStyle=`rgba(255,255,255,${.34*(1-u/.1)})`;X.fillRect(0,0,1080,1920)}}
 return cv.toDataURL('image/jpeg',.95)};
window.cover=()=>{window.clean=1;window.CVR=1;frame(w(84));window.CVR=0;window.clean=0;const g=X.createLinearGradient(0,0,0,760);g.addColorStop(0,'rgba(255,248,230,.98)');g.addColorStop(.74,'rgba(255,248,230,.94)');g.addColorStop(1,'rgba(255,248,230,0)');X.setTransform(K,0,0,K,0,0);X.fillStyle=g;X.fillRect(0,0,1080,760);X.drawImage(logoB,572,112,480,480*logoB.height/logoB.width);
 const T2=(s,y,f,c,al='left',x=50)=>{X.font=`800 ${f}px An`;X.textAlign=al;X.textBaseline='alphabetic';X.lineJoin='round';X.lineWidth=f*.13;X.strokeStyle='#fff';X.strokeText(s,x,y);X.fillStyle=c;X.fillText(s,x,y)};T2('ટ્રેનમાં',250,110,INK);T2('સ્ટિયરિંગ',385,115,INK);T2('નથી!',520,120,INK);T2('તો વળે કેમ?',710,160,'#e2202a','center',540);steer([215,1080],140,-.4,1);cross([215,1080],115,1);chip('સમજો 3D એનિમેશનમાં',1600,1,{f:66,...GRN});return cv.toDataURL('image/jpeg',.95)};
window.ready=true;
