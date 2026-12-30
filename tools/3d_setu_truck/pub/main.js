import * as T from './three.module.js';import{U,B,INK,nid,rnd}from'./kit.js';import{city}from'./city.js';import{car,auto,bus,busT}from'./veh.js';import{bigTruck,person,cot,dash,cap,ell}from'./big.js';import{end}from'./text.js';
const W=+new URLSearchParams(location.search).get('w'),H=W*16/9,SS=1.5,RW=Math.round(W*SS),RH=Math.round(H*SS),K=W/1080;
await Promise.all(['800 40px An','700 40px An','800 condensed 40px An','700 condensed 40px An'].map(f=>document.fonts.load(f,'ભારત A1')));const logo=new Image();logo.src='logo.png';await logo.decode();const im=async n=>{const i=new Image();i.src=n;await i.decode();return i};const logoE=await im('logo_end.png'),logoB=await im('logo_toli.png');
const WD=await(await fetch('words.json')).json(),w=i=>WD[i][1];
const R=new T.WebGLRenderer({preserveDrawingBuffer:true,antialias:false});R.setSize(RW,RH,false);R.outputColorSpace=T.LinearSRGBColorSpace;
const S=new T.Scene(),C=new T.PerspectiveCamera(58,9/16,.12,400);city(S,{z0:78,med:0});U.gap.value=9999;
const TK=bigTruck();TK.root.rotation.y=Math.PI;S.add(TK.root);
const cols=['#8fb9dd','#f1dcae','#9fcab0','#f7f4f2','#e9c08c','#c9b9e0'].map(c=>car(c).mesh()),au=auto().mesh(),[bb,bs]=bus(),bm=bb.mesh(),bsm=bs.mesh(busT());
const inst=k=>{const g=new T.Group(),id=nid()+90,add=m=>{const q=new T.Mesh(m.geometry,m.material.clone());for(const n in U)q.material.uniforms[n]=U[n];q.material.uniforms.gid={value:id};q.material.uniforms.map.value=m.material.uniforms.map.value;g.add(q)};if(k<6)add(cols[k]);else if(k==7)add(au);else{add(bm);add(bsm)}S.add(g);return g};
const sb=new B();sb.quad([-1,0,2.3],[1,0,2.3],[1,0,-2.3],[-1,0,-2.3],'#7d7690',1,0);const shG=sb.mesh();const shad=(g,k)=>{const s=new T.Mesh(shG.geometry,shG.material);s.scale.set(k==9?1.15:k==7?.72:.95,1,k==9?1.9:k==7?.62:.92);s.position.y=.02;g.add(s)};
const parked=[];for(let z=70,i=0;z>-140;z-=7.5+rnd()*5,i++){const k=[7,0,3,7,1,2,7,4,5][i%9],g=inst(k);shad(g,k);g.position.set(-7.05,0,z);g.rotation.y=Math.PI;parked.push(g)}
const mov=[3,7,0,9,2,1,7,4].map((k,i)=>{const g=inst(k);shad(g,k);return{g,i}});
const DR=person({pose:'think'}),DP=person({pose:'point'});S.add(DR,DP);const CT=cot();CT.g.position.set(-11,.18,20);CT.g.rotation.y=.35;S.add(CT.g);const DS=dash();DS.g.position.set(0,200,0);S.add(DS.g);
// puffs
const puffs=[...Array(26)].map((_,i)=>{const b=new B();b.geo(new T.IcosahedronGeometry(1,3),null,'#e4dfe8',nid());const m=b.mesh();S.add(m);return m});
// cracks & potholes on road (local to an anchor)
const RO=new T.Group();S.add(RO);const crackM=[];{const add=(pts,wd,k)=>{const b=new B();for(let i=0;i<pts.length-1;i++){const[p,q]=[pts[i],pts[i+1]],l=Math.hypot(q[0]-p[0],q[1]-p[1]),n=[-(q[1]-p[1])/l,(q[0]-p[0])/l],a=wd*(1-i/pts.length)+.015,c=wd*(1-(i+1)/pts.length)+.01;b.quad([p[0]-n[0]*a,.022,p[1]-n[1]*a],[p[0]+n[0]*a,.022,p[1]+n[1]*a],[q[0]+n[0]*c,.022,q[1]+n[1]*c],[q[0]-n[0]*c,.022,q[1]-n[1]*c],'#241f2b',1,0)}const m=b.mesh();m.userData.k=k;RO.add(m);crackM.push(m)};
 for(let i=0;i<22;i++){let x=(i%2?1.0:-.4)+(rnd()-.5)*.9,z=(rnd()-.5)*2.2,a=i*.95+rnd()*.5;const p=[[x,z]];for(let j=0;j<5;j++){a+=(rnd()-.5)*1.1;x+=Math.cos(a)*(.28+rnd()*.3);z+=Math.sin(a)*(.28+rnd()*.3);p.push([x,z])}add(p,.014,i/22)}}
const blob=(r,col,y,gr,sub,seed)=>{const b=new B(),s=new T.Shape();for(let i=0;i<22;i++){const a=i/22*Math.PI*2,q=r*(1+.16*Math.sin(a*3+seed)+.09*Math.sin(a*7+seed*2));i?s.lineTo(Math.cos(a)*q,Math.sin(a)*q*.8):s.moveTo(Math.cos(a)*q,Math.sin(a)*q*.8)}b.geo(new T.ShapeGeometry(s),new T.Matrix4().makeRotationX(-Math.PI/2).setPosition(0,y,0),col,gr,sub);return b.mesh()};
const PO=new T.Group();S.add(PO);[[1.1,0,1],[-1.6,-2.6,1.25],[2.4,-4.4,1.1],[-.6,-7.4,1.5],[1.9,2.8,.7],[-2.8,1.9,.9],[2.7,-9.5,1.4],[-2.4,-11,1.2]].forEach(([x,z,r],i)=>{const g=nid(),a=blob(r,'#7c7088',.024,g,0,i),b=blob(r*.8,'#5d4b4a',.028,g,1,i),c=blob(r*.62,'#8fb4d6',.032,g,2,i+.4),d=blob(r*.2,'#dcecf7',.036,g,3,i);d.position.set(-r*.2,0,-r*.12);const q=new T.Group();q.add(a,b,c,d);q.position.set(x,0,z);q.scale.z=1.1;PO.add(q)});
// targets + ink pass
const rt=new T.WebGLRenderTarget(RW,RH,{count:2,type:T.HalfFloatType,minFilter:T.NearestFilter,magFilter:T.NearestFilter});rt.depthTexture=new T.DepthTexture(RW,RH,T.FloatType);
const pm=new T.ShaderMaterial(PMAT());
function PMAT(){return{glslVersion:T.GLSL3,depthTest:false,depthWrite:false,vertexShader:'out vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',uniforms:{a:{value:rt.textures[0]},b:{value:rt.textures[1]},z:{value:rt.depthTexture},px:{value:new T.Vector2(1/RW,1/RH)},s:{value:RW/1080},iV:{value:new T.Matrix4()},cam:U.cam,rain:{value:0},boil:{value:0}},
fragmentShader:`precision highp float;in vec2 u;out vec4 o;uniform sampler2D a,b,z;uniform vec2 px;uniform float s,rain,boil;uniform mat4 iV;uniform vec3 cam;
float h(vec2 p){return fract(sin(dot(p,vec2(12.98,78.23)))*43758.54);}float n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
float D(vec2 q){float d=texture(z,q).x;return .12*400./(400.-d*(399.88));}
vec3 un(vec2 e){vec3 n=vec3(e.x,1.-abs(e.x)-abs(e.y),e.y);if(n.y<0.){vec2 t=(1.-abs(n.zx))*vec2(n.x>=0.?1.:-1.,n.z>=0.?1.:-1.);n.xz=t;}return normalize(n);}
float E(vec2 q,float r,float m){vec4 c=texture(b,q);float d=D(q),e=0.;bool sk=texture(z,q).x>=1.;vec3 n=un(c.xy);for(int i=0;i<4;i++){float an=float(i)*.7854;vec2 w=vec2(cos(an),sin(an))*r*px;vec4 p=texture(b,q+w),g=texture(b,q-w);float d1=D(q+w),d2=D(q-w);
 if(m<.5){if(abs(p.z-c.z)>.4||abs(g.z-c.z)>.4)e=1.;if(!sk&&abs(d1+d2-2.*d)>.035*d+.05)e=1.;}
 else if(!sk){if(abs(p.w-c.w)>.4||abs(g.w-c.w)>.4)e=max(e,.85);if(dot(n,un(p.xy))<.72||dot(n,un(g.xy))<.72)e=max(e,.9);}}return e;}
void main(){vec2 j=(vec2(n2(u*vec2(34.,60.)+boil),n2(u*vec2(34.,60.)+40.+boil))-.5)*2.6*s*px;vec2 q=u+j;vec3 c=texture(a,u).rgb;float raw=texture(z,u).x;
 vec4 fw=iV*vec4(u*2.-1.,1.,1.);vec3 r=normalize(fw.xyz/fw.w-cam);if(raw>=1.){float t=clamp(r.y*1.7+.05,0.,1.);c=mix(vec3(.96,.87,.83),vec3(.78,.83,.93),t);vec2 k=vec2(atan(r.x,-r.z)*5.,r.y*13.);float f=n2(k*1.1)*.55+n2(k*2.4)*.3+n2(k*5.)*.15;c=mix(c,vec3(.97,.95,.95),smoothstep(.55,.68,f)*smoothstep(.1,.3,r.y)*.6);}
 float d=D(u);float e=max(E(q,1.9*s,0.),E(q,1.05*s,1.));if(raw>=1.)d=min(d,min(min(D(q+vec2(2.*s,0.)*px),D(q-vec2(2.*s,0.)*px)),min(D(q+vec2(0.,2.*s)*px),D(q-vec2(0.,2.*s)*px))));
 e*=1.-.78*smoothstep(28.,110.,d);c=mix(c,c*vec3(.62,.68,.82)+vec3(.02,.03,.06),rain);c=mix(c,vec3(.115,.10,.14),e);
 c*=.985+.03*n2(gl_FragCoord.xy/s*.6);o=vec4(c,1.);}`}}
const fq=new T.Mesh(new T.PlaneGeometry(2,2),pm);fq.frustumCulled=false;const fsn=new T.Scene();fsn.add(fq);const fc=new T.OrthographicCamera(-1,1,1,-1,0,1);
const cv=document.createElement('canvas');cv.width=W;cv.height=H;const X=cv.getContext('2d');X.imageSmoothingQuality='high';
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=(a,b,t)=>{t=cl((t-a)/(b-a));return t*t*(3-2*t)},mix=(a,b,t)=>a+(b-a)*t,mx=(a,b,k)=>a.map((v,i)=>mix(v,b[i],k)),back=t=>{t=cl(t);return 1+2.7*(t-1)**3+1.7*(t-1)**2};
const PJ=(x,y,z)=>{const v=new T.Vector3(x,y,z).project(C);return[(v.x+1)*540,(1-v.y)*960]};
function chip(t,y,a,o={}){if(a<=0)return;let f=o.f||70;X.save();X.translate(o.x||540,y);const s=back(a);X.scale(s,s);X.rotate(o.r||0);X.font=`800 ${f}px An`;while(X.measureText(t).width>900)X.font=`800 ${--f}px An`;const w=X.measureText(t).width+f*1.1,h=f*1.62;X.beginPath();X.roundRect(-w/2+7,-h/2+8,w,h,16);X.fillStyle='rgba(29,26,36,.28)';X.fill();X.beginPath();X.roundRect(-w/2,-h/2,w,h,16);X.fillStyle=o.bg||'#ffe07a';X.fill();X.lineWidth=6;X.strokeStyle=INK;X.stroke();X.fillStyle=o.c||INK;X.textAlign='center';X.textBaseline='middle';X.fillText(t,0,f*.09);X.restore()}
const RC={bg:'#e2483b',c:'#fff'},WC={bg:'#fff8e6'},GC={bg:'#3f9a6b',c:'#fff'};
function arrow(p,q,a,w=26,col='#ffd84f'){if(a<=0)return;const e=[mix(p[0],q[0],a),mix(p[1],q[1],a)],l=Math.hypot(e[0]-p[0],e[1]-p[1]);X.save();X.translate(...p);X.rotate(Math.atan2(q[1]-p[1],q[0]-p[0]));const hh=w*1.9,n=Math.max(0,l-hh);X.beginPath();X.moveTo(0,-w/2);X.lineTo(n,-w/2);X.lineTo(n,-w*1.15);X.lineTo(l,0);X.lineTo(n,w*1.15);X.lineTo(n,w/2);X.lineTo(0,w/2);X.closePath();X.fillStyle=col;X.fill();X.lineJoin='round';X.lineWidth=6;X.strokeStyle=INK;X.stroke();X.restore()}
const ring=(p,r,a)=>{if(a<=0)return;X.beginPath();X.save();X.translate(p[0],p[1]);X.moveTo(r,0);for(let i=1;i<=72;i++){const q=i/72*6.2832*a;X.lineTo(Math.cos(q)*r,Math.sin(q)*r)}X.restore();X.lineJoin='round';X.lineWidth=17;X.strokeStyle=INK;X.stroke();X.lineWidth=9;X.strokeStyle='#ffd84f';X.stroke()};
function rainFx(t,a){X.save();X.globalAlpha=a;X.strokeStyle='#dcecf7';X.lineWidth=4;X.lineCap='round';for(let i=0;i<90;i++){const h=Math.sin(i*91.7)*43758.5,q=h-Math.floor(h),x=((i*137)%1180)-50,y=((q*1920+t*(2300+q*900))%2100)-120;X.beginPath();X.moveTo(x,y);X.lineTo(x-16,y+80+q*40);X.stroke()}X.restore()}
const TX=-4;
// cuts from the voice
const c=[0,w(7),w(9),w(12),w(16),w(20),w(24),w(32),w(36),w(46),w(52),w(56),w(61),w(68),w(72),w(77),w(83),w(87),w(90),w(99),w(101),w(113),w(120),w(123),w(133),w(138),w(143),w(152),w(158)].map(v=>v-.06);c[0]=0;c.push(67.45);window.cuts=c;
const DUR=73.0;window.DUR=DUR;
let OV=null,PZ=0;
window.frame=t=>{OV=null;if(t>=67.45&&!window.force){X.setTransform(K,0,0,K,0,0);X.globalAlpha=1;end(X,t-67.45,logoE);X.globalAlpha=1;return cv.toDataURL('image/jpeg',.95)}
 let n=0;while(n<c.length-2&&t>=c[n+1])n++;const u=t-c[n],d=c[n+1]-c[n],k=u/d,e=ss(0,1,k);
 let Z=20,v=6.5,lift=1,sacks=0,sag=0,cam,look,fov=58,shk=0,rain=0,traf=0,bodyY=0,cot=0,dsh=-1,dr=0,dp=0,cr=0,po=0,park=1,puff=0,bob=1,cabOnly=0,ex=0;const lz=1.6;// lift axle world offset from Z
 const draw=[];const io=(a,b)=>Math.min(cl((t-a)/.28),cl((b-t)/.12)),CY=1400;const tag=(s,a,b,o)=>draw.push(()=>chip(s,o?.y||CY,io(a,b),o));const P=(x,y,z)=>PJ(TX+x,y,Z+z);
 const E=c[n+1];
 switch(n){
 case 0:cam=mx([2.6,.75,lz+1.2],[4.6,1.35,lz+.1],e);look=mx([.95,.5,lz+.05],[-1.2,.72,lz-.1],e);tag('પૈડું હવામાં!?',-.2,E,{f:92});draw.unshift(()=>{const p=P(1.2,.8,lz);ring(p,mix(330,245,e),ss(.15,.5,t));const b=Math.sin(t*9)*12;arrow([p[0]-40,p[1]-620+b],[p[0]-10,p[1]-mix(330,245,e)-18+b],ss(.45,.8,t),40)});break;
 case 1:cam=[3.1,.55,lz+1.9];look=[.6,.62,lz-.1];tag('પંચર?',c[1],E,{f:100,r:-.05});break;
 case 2:v=0;Z=8;dr=1;cam=mx([4.6,1.5,.3],[4.1,1.45,.5],e);look=[1.6,1.25,1.3];tag('ડ્રાઇવર ભૂલી ગયો?',c[2],E,{f:82});draw.push(()=>{X.save();X.translate(...P(2.35,2.15,1.0));X.rotate(Math.sin(t*6)*.12);X.scale(back(u/.25),back(u/.25));X.font='800 210px An';X.textAlign='center';X.lineWidth=26;X.lineJoin='round';X.strokeStyle=INK;X.strokeText('?',0,0);X.fillStyle='#ffd84f';X.fillText('?',0,0);X.restore()});break;
 case 3:cam=mx([3.0,.5,lz-2.6],[3.4,.7,lz-2.2],e);look=[.9,.75,lz+.2];tag('ટાયર બચાવવાનો જુગાડ?',c[3],E,{f:82,r:.02});break;
 case 4:traf=1;cam=mx([7,9.5,-15],[5.2,4.6,-11],e);look=[0,1.4,0];tag('સમજીએ 3D એનિમેશનથી',c[4],E,{f:78});break;
 case 5:cam=mx([5.2,1.5,lz-.9],[4.6,1.3,lz-.4],e);look=[-1,.75,lz-.2];tag('બગડેલું નથી!',w(22)-.1,E,{f:92,...GC});break;
 case 6:{v=0;Z=8;const a=w(27);lift=t<a?ss(a-.05,c[6]+.25,t)*0+1-ss(c[6]+.1,c[6]+.45,t):back((t-a)/.45);if(t>w(28)+.35)lift=1-ss(w(28)+.4,w(28)+.75,t)+ss(w(30),w(30)+.35,t);cam=mx([3.9,.95,lz+.7],[3.5,.9,lz+.35],e);look=[-1,.5,lz];tag('કંપનીએ જ આવું બનાવ્યું',c[6]+.15,E,{f:78});draw.push(()=>{const q=P(1.25,.8,lz);arrow([q[0],q[1]+190],[q[0],q[1]-190],ss(a-.1,a+.25,t),44)});break}
 case 7:v=0;Z=8;ex=ss(c[7],c[7]+.6,t);cam=mx([4.4,2.9,lz+3.6],[3.6,2.3,lz+2.7],e);look=[0,.8,lz-.1];tag('લિફ્ટ એક્સલ',w(34)-.05,E,{f:124,...RC});break;
 case 8:cam=mx([4.6,6.2,7.6],[3.2,5.6,6.4],e);look=[0,1.4,.6];tag('ટ્રક ખાલી',c[8],w(39)-.05,{f:92});tag('આટલાં પૈડાંની જરૂર જ નથી',w(39),E,{f:74});break;
 case 9:lift=1-ss(c[9],c[9]+.3,t);puff=1;cam=mx([3.2,.6,lz+1.8],[2.7,.55,lz+1.5],e);look=[.7,.42,lz];tag('ટાયર ઘસાય!',w(48),E,{f:92,...RC});break;
 case 10:lift=0;puff=2;cam=mx([4.6,1.7,10.6],[5.0,1.9,11.4],e);look=[.7,1.25,4.2];tag('ડીઝલ વધુ બળે!',c[10],E,{f:92,...RC});break;
 case 11:dsh=ss(w(59)-.05,w(59)+.2,t);cam=mx([.5,200.25,4.2],[.25,200.05,3.2],e);look=[.05,199.82,0];tag('એક સ્વિચ, બસ!',w(58),E,{f:92});break;
 case 12:{v=0;Z=8;ex=1;lift=back((t-w(64)+.05)/.75)*(t>w(64)-.05);cam=mx([3.0,1.75,lz-3.3],[2.7,1.45,lz-2.7],e);look=[.35,.72,lz-.35];tag('હવાના ફુગ્ગા ફૂલે',c[12],w(65)-.05,{f:84});tag('પૈડું ઊંચું!',w(65),E,{f:110,...GC});draw.push(()=>{const p=P(.35,.62,lz-.75);arrow([p[0]+210,p[1]-330],[p[0]+36,p[1]-60],ss(c[12]+.2,c[12]+.5,t),30);const q=P(1.25,.8,lz);arrow([q[0],q[1]+170],[q[0],q[1]-210],ss(w(66),w(66)+.35,t),48)});break}
 case 13:cam=mx([6.0,1.7,2.6],[6.4,1.9,.6],e);look=[-1,1.55,.2];tag('ટાયર બચ્યું',c[13],E,{y:1290,f:86,...GC});tag('ડીઝલ બચ્યું',w(70),E,{y:1450,f:86,...GC});break;
 case 14:{cot=1;Z=-60;const f=ss(w(75)-.1,w(76)+.2,t);cot=1+f;cam=null;tag('પછેડી જોઈને સોડ',c[14],E,{f:86});break}
 case 15:{Z=14;v=3.2;lift=back((t-w(81))/.4)*(t>w(81));cam=mx([4.6,1.0,lz+.4],[4.1,1.05,lz+.1],e);look=[-1,.6,lz];tag('ટ્રક ભાર જોઈને પગ તાણે!',c[15],E,{f:80});break}
 case 16:v=0;Z=8;sacks=ss(0,1,cl(u/(d+.1)))*64;bob=0;cam=mx([5.8,5.6,6.4],[5.2,4.6,6.8],e);look=[0,1.7,1];tag('માલ ભરાયો',c[16],E,{f:96});break;
 case 17:v=0;Z=8;sacks=64;lift=1-ss(w(88),w(88)+.28,t);shk=t>w(88)+.28?Math.exp(-(t-w(88)-.28)*9)*.07:0;cam=mx([3.8,.95,lz+.9],[3.5,.9,lz+.6],e);look=[-1,.5,lz];tag('પૈડું પાછું નીચે!',c[17],E,{f:92});draw.push(()=>{const q=P(1.25,.6,lz);arrow([q[0],q[1]-210],[q[0],q[1]+170],ss(w(88)-.1,w(88)+.25,t),44)});break;
 case 18:{v=0;Z=8;sacks=64;lift=0;cam=mx([11,1.8,.3],[10.6,1.7,.1],e);look=[-1,1.75,-.1];fov=68;tag('વજન વહેંચાયું',c[18],w(94)-.05,{f:92});tag('રોડ પર દબાણ ઘટ્યું',w(94),E,{f:84,...GC});draw.push(()=>{const a=ss(w(91),w(92)+.1,t),b=Math.sin(t*7)*7;for(const z of[-3.3,1.6,2.95]){const p=P(1.25,3.3,z),q=P(1.25,1.15,z);arrow([p[0],p[1]+b],[q[0],q[1]+b],a,34)}});break}
 case 19:v=0;Z=8;sacks=64;lift=0;cam=mx([10.4,1.9,-2.6],[9.6,1.8,-2.0],e);look=[-1,1.75,-.1];fov=66;tag('ફરક કેટલો?',c[19],E,{f:110});break;
 case 20:case 21:{v=0;Z=8;const dn=n==20;sacks=dn?64:mix(64,26,ss(0,.7,u));lift=dn?0:ss(.1,.5,u);cam=mx(dn?[7.4,1.7,.9]:[7.0,1.6,1.1],dn?[7.0,1.7,.9]:[6.4,1.5,1.2],e);look=[-1,1.15,.7];fov=62;tag(dn?'પૈડું નીચે':'પૈડું ઊંચું',c[n],E,{f:92,...(dn?GC:RC)});draw.push(()=>{const val=dn?Math.round(mix(0,31,ss(w(107),w(110),t))):mix(31,18.5,ss(w(114),w(119),t)),s=(dn?val:(t>w(119)?'18.5':val.toFixed(1)))+' ટન';chip(s,556,io(dn?w(105):c[21],E),{f:170,...WC});chip('કુલ વજન, ટ્રક સાથે',728,io(dn?w(107):c[21],E),{f:46})});break}
 case 22:sacks=96;cam=mx([1.6,1.0,-11.5],[.7,1.1,-8.2],e);look=[0,1.9,-3];tag('હવે અસલી સવાલ!',c[22],E,{f:96,...RC});break;
 case 23:sacks=144;sag=.12;v=4.2;cam=mx([9.6,1.9,1.6],[6.2,1.35,1.4],e);look=mx([-1,2.5,.6],[-1,1.0,1.2],e);fov=62;tag('ઠસોઠસ માલ!',c[23],w(127)-.05,{f:100});tag('પૈડું તોય હવામાં?',w(127),E,{f:92,...RC});draw.unshift(()=>{const p=P(1.25,.8,lz);ring(p,175,ss(w(129),w(130),t))});break;
 case 24:case 25:{sacks=144;sag=.12;v=0;Z=8;cr=ss(w(134),w(141),t);shk=t>w(136)?Math.exp(-((t-w(136))%.8)*5)*.05:0;cam=mx([4.4,1.1,4.9],n==25?[3.6,1.35,4.8]:[4.0,1.1,4.7],e);if(n==25)cam=mx([4.0,1.2,4.8],[3.4,1.6,5.2],e);look=[.6,.55,2.7];if(n==24)tag('બધો ભાર આ પૈડાં પર!',c[24],E,{f:84});else tag('માર ખાય આપણો રોડ!',c[25],E,{f:92,...RC});draw.push(()=>{const p=P(1.2,1.15,2.95),b=Math.sin(t*11)*10;arrow([p[0],p[1]-560+b],[p[0],p[1]-10+b],ss(w(134)-.1,w(134)+.25,t),70)});break}
 case 26:{Z=2;v=1.6;sacks=144;sag=.12;po=1;rain=ss(c[26]+.2,c[26]+.9,t);cam=mx([5.4,2.6,-15],[4.4,2.1,-12.5],e);look=[.6,.9,-3];traf=0;tag('રોડ તૂટે, વાંક વરસાદનો?',w(145),E,{f:78});break}
 case 27:{v=0;Z=8;sacks=144;sag=.12;dp=1;cam=mx([5.9,1.35,lz-.7],[5.2,1.25,lz-.55],e);look=[-.6,1.12,lz-.5];tag('આ કોણ તપાસે છે?',w(155)-.1,E,{f:100,...RC});draw.push(()=>{const p=P(1.25,.8,lz);ring(p,215,ss(c[27]+.1,c[27]+.5,t))});break}
 default:{sacks=144;sag=.12;traf=1;v=5;cam=mx([3.4,1.7,10.5],[4.6,2.2,14],e);look=[0,1.7,2];tag('તમે જોયું છે?',c[28],w(165)-.05,{f:104});tag('કોમેન્ટમાં લખો!',w(165),67.6,{f:104,...GC})}}
 if(window.over)({cam,look,Z,v,lift,sacks,sag,dp,fov,draw:draw.length}=0||window.over);
 const roll=v?-(t*v)/.5:0;const zt=Z;Z=Z-v*(v?u:0);const ZZ=Z;PZ=Z;TK.set(lift,-roll,sacks,sag);TK.root.position.set(TX,v&&bob?Math.sin(t*23)*.008:0,Z);TK.root.rotation.z=n==23?Math.sin(t*3.4)*.018:0;TK.body.position.y=.1+ex*1.55-sag;TK.body.visible=!(ex>.02&&n==12);if(n==7)TK.body.position.y=ex*2.6;
 DR.visible=!!dr;DP.visible=!!dp;if(dr){DR.position.set(TX+2.35,0,Z+1.05);DR.rotation.y=1.25+Math.sin(t*2)*.05}if(dp){DP.position.set(TX+1.9,0,Z+.42);DP.scale.x=-1;DP.rotation.y=1.45+Math.sin(t*2.4)*.05}
 CT.g.visible=n==14;DS.g.visible=dsh>=0;if(dsh>=0)DS.set(dsh);if(n==14){CT.set(cl(cot-1));cam=mx([-7.4,2.5,23.6],[-8.3,2.1,22.6],e);look=[-10.8,.7,20.1]}else if(n!=11){cam=[cam[0]+TX,cam[1],cam[2]+Z];look=[look[0]+TX,look[1],look[2]+Z]}
 cam=cam.map((q,i)=>q+shk*Math.sin(t*[71,83,59][i]));C.position.set(...cam);C.fov=fov;C.lookAt(...look);C.updateProjectionMatrix();C.updateMatrixWorld();U.cam.value.copy(C.position);
 parked.forEach(g=>g.visible=Math.abs(g.position.z-cam[2])<70);
 mov.forEach(({g,i})=>{g.visible=!!traf;if(traf){const L=8*17;let z=((i*17+t*9)%L+L)%L-70+Z;g.position.set(i%2?3.1:5.9,0,z);g.rotation.y=0}});
 U.dv.value.forEach((q,i)=>q.set(999,0,0,0));U.dv.value[0].set(TX-.5,Z+.1-.3,1.35,4.9);
 RO.visible=cr>0;RO.position.set(TX+.9,0,Z+2.95);crackM.forEach(m=>{const q=cl(cr*1.6-m.userData.k*.8);m.visible=q>0;m.scale.set(.3+.7*q,1,.3+.7*q)});PO.visible=!!po;PO.position.set(TX+1.2,0,-5);
 puffs.forEach((m,i)=>{m.visible=puff>0;if(!puff)return;const life=puff==1?.55:1.3,q=((t+i/26*life)%life)/life;if(puff==1){const s=i%2?1.12:.72;m.position.set(TX+s,.1+q*.55,Z+lz+.45+q*1.9);m.scale.setScalar(.05+.17*Math.sin(q*Math.PI)*(1+.4*Math.sin(i*5)))}else{m.position.set(TX+1.0+Math.sin(i*3.7)*(.1+.75*q),.55+q*(1.1+.9*Math.sin(i*2.3)),Z+4.7+q*(2.4+1.1*Math.cos(i*4.1)));m.scale.setScalar(Math.max(.01,(.08+q*.42)*(1-q**4)*(1+.35*Math.sin(i*5))))}});
 S.updateMatrixWorld();R.setRenderTarget(rt);R.setClearColor(0,0);R.clear();R.render(S,C);pm.uniforms.iV.value.multiplyMatrices(C.matrixWorld,C.projectionMatrixInverse);pm.uniforms.boil.value=Math.floor(t*6)*3.7;pm.uniforms.rain.value=rain;R.setRenderTarget(null);R.render(fsn,fc);
 X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.drawImage(R.domElement,0,0,W,H);X.setTransform(K,0,0,K,0,0);if(rain)rainFx(t,rain*.75);if(!window.clean)draw.forEach(f=>f());
 if(dsh<0&&(n==11)){}
 // quick white flash at cuts
 if(n>0&&u<.1){X.fillStyle=`rgba(255,255,255,${.38*(1-u/.1)})`;X.fillRect(0,0,1080,1920)}
 return cv.toDataURL('image/jpeg',.95)};
window.cover=()=>{window.clean=1;const OC=[5.35,1.75,1.05],t=62.6;window.CV=1;const u=frame(t);window.CV=0;window.clean=0;const g=X.createLinearGradient(0,0,0,720);g.addColorStop(0,'rgba(255,248,230,.98)');g.addColorStop(.74,'rgba(255,248,230,.93)');g.addColorStop(1,'rgba(255,248,230,0)');X.setTransform(K,0,0,K,0,0);X.fillStyle=g;X.fillRect(0,0,1080,720);X.drawImage(logoB,572,112,480,480*logoB.height/logoB.width);
 const T2=(s,y,f,c,al='center',x=540)=>{X.font=`800 ${f}px An`;X.textAlign=al;X.textBaseline='alphabetic';X.lineJoin='round';X.lineWidth=f*.13;X.strokeStyle='#fff';X.strokeText(s,x,y);X.fillStyle=c;X.fillText(s,x,y)};T2('ટ્રકનું પૈડું',300,150,INK,'left',50);T2('હવામાં કેમ?',596,192,'#e2202a');const p=PJ(TX+1.25,.8,PZ+1.6);ring(p,250,1);arrow([p[0]-200,p[1]-470],[p[0]-125,p[1]-245],1,50);chip('સમજો 3D એનિમેશનમાં',1430,1,{f:72,...RC});return cv.toDataURL('image/jpeg',.95)};
window.ready=true;
