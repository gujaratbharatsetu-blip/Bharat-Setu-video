import * as T from './three.module.js';
import * as B from './bridge.js';
import {overlay,setCaps} from './text.js';setCaps(await(await fetch('caps.json')).json());
const {S,ss,rng}=B;const Q=new URLSearchParams(location.search);const RW=+(Q.get('w')||810),RH=Math.round(RW*16/9),OW=1080,OH=1920;
const R=new T.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});R.setSize(RW,RH,false);R.toneMapping=T.NoToneMapping;R.shadowMap.enabled=true;R.shadowMap.type=T.PCFShadowMap;R.shadowMap.autoUpdate=false;
const load=u=>new Promise(r=>new T.TextureLoader().load(u,r));
const cam=new T.PerspectiveCamera(60,9/16,.4,14000);const V=(x,y,z)=>new T.Vector3(x,y,z);
const sky=await load('sky.jpg');sky.colorSpace=T.SRGBColorSpace;sky.wrapS=T.RepeatWrapping;sky.generateMipmaps=true;sky.minFilter=T.LinearMipmapLinearFilter;sky.anisotropy=4;
const wn=await load('wn.png');wn.wrapS=wn.wrapT=T.RepeatWrapping;wn.anisotropy=8;wn.minFilter=T.LinearMipmapLinearFilter;
const wn2=await load('wn2.png');wn2.wrapS=wn2.wrapT=T.RepeatWrapping;wn2.anisotropy=8;
const U={sky:{value:sky},wn:{value:wn},S:{value:S},night:{value:0},time:{value:0},refl:{value:null},res:{value:new T.Vector2(RW,RH)}};
const SKY=`uniform sampler2D sky;uniform vec3 S;uniform float night;
vec3 skyC(vec3 d,float lod){float el=asin(clamp(d.y,0.,1.))/1.5707963;vec2 u=vec2(atan(d.z,d.x)/6.2831853+.5,max(el,.0015));vec3 c=textureLod(sky,u,lod).rgb*1.6;
 float m=max(dot(d,S),0.);c+=vec3(1.,.75,.45)*(pow(m,900.)*4.+pow(m,40.)*.25)*(1.-night);
 float l=dot(c,vec3(.3,.5,.2));vec3 n=vec3(.010,.017,.045)+l*vec3(.020,.024,.058)+vec3(.20,.075,.045)*pow(1.-clamp(d.y,0.,1.),9.)*.9;return mix(c,n,night);}`;
const main=new T.Scene();main.fog=new T.FogExp2(0xe0b894,.00016);
const dome=new T.Mesh(new T.SphereGeometry(9000,48,24),new T.ShaderMaterial({uniforms:U,side:T.BackSide,depthWrite:false,vertexShader:'varying vec3 d;void main(){d=position;vec4 p=projectionMatrix*mat4(mat3(viewMatrix))*vec4(position,1.);gl_Position=p.xyww;}',fragmentShader:SKY+'varying vec3 d;void main(){vec3 n=normalize(d);vec3 c=skyC(n,0.);if(n.y<0.)c=mix(c,vec3(.10,.16,.20),smoothstep(0.,-.25,n.y));gl_FragColor=vec4(c,1.);}'}));dome.frustumCulled=false;dome.renderOrder=-5;main.add(dome);
const pm=new T.PMREMGenerator(R);const es=new T.Scene();es.add(dome.clone());const env=pm.fromScene(es,0,1,10000).texture;main.environment=env;main.environmentIntensity=.75;
const sun=new T.DirectionalLight(0xffc48a,4.6);main.add(sun,sun.target);sun.castShadow=true;sun.shadow.mapSize.set(4096,4096);sun.shadow.bias=-.0006;sun.shadow.normalBias=.12;
const hemi=new T.HemisphereLight(0x000000,0x3f7f86,1.5);main.add(hemi);const G=B.build();main.add(G);const traf=B.traffic(G);const world=new T.Group();main.add(world);B.land(world);const boats=B.boats(G);
// night lights
const NL=[];for(const s of[-1,1])for(const z of[-1,1]){const l=new T.PointLight(z*s>0?0x7a3cff:0x1fa0ff,0,190,1.2);l.position.set(s*225,32,z*34);NL.push(l);main.add(l)}for(const s of[-1,1]){const l=new T.PointLight(0xff7a30,0,120,1.2);l.position.set(s*285,95,0);NL.push(l);main.add(l)}
// water
const wmat=new T.ShaderMaterial({uniforms:U,vertexShader:'varying vec3 w;void main(){w=(modelMatrix*vec4(position,1.)).xyz;gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}',fragmentShader:SKY+`uniform sampler2D wn,refl;uniform float time;uniform vec2 res;varying vec3 w;
void main(){vec3 v=cameraPosition-w;float D=length(v);v/=D;vec2 p=w.xz;
 vec2 a=(texture2D(wn,p/38.+time*vec2(.016,.022)).xy-.5)*1.0+(texture2D(wn,p.yx/97.-time*vec2(.011,.007)).xy-.5)*1.1+(texture2D(wn,p/11.+time*vec2(-.05,.04)).xy-.5)*.55+(texture2D(wn,p/410.+time*.002).xy-.5)*.8;
 float hh=texture2D(wn,p/97.-time*vec2(.007,.011)).z;
 vec3 n=normalize(vec3(a.x*.33,1.,a.y*.33));float nv=max(dot(n,v),0.);float F=.02+.98*pow(1.-nv,5.);F=min(F,.82);vec3 r=reflect(-v,n);r.y=abs(r.y)+.015;r=normalize(r);
 vec3 rc=skyC(r,2.5);rc=min(rc,vec3(1.5));vec2 su=gl_FragCoord.xy/res;vec4 pr=textureLod(refl,su+n.xz*vec2(.05,.10),0.);rc=mix(rc,pr.rgb/max(pr.a,.001),pr.a*.93);
 float sh=smoothstep(-.1,.9,texture2D(wn,p/1900.).z*1.2-.2+smoothstep(700.,1250.,abs(p.x))*.6);
 vec3 deep=mix(vec3(.005,.040,.062),vec3(.018,.125,.135),sh)*(1.+hh*.5);
 float z=p.y+S.z*24./S.y;float cs=(1.-smoothstep(12.5,16.,abs(z)))*step(abs(p.x),1300.);float lit=1.-.55*cs;
 vec3 day=deep*lit*1.15;vec3 c=mix(mix(day,vec3(.002,.005,.013),night),rc,F);
 float sp=pow(max(dot(r,S),0.),260.)*9.+pow(max(dot(r,S),0.),30.)*.22;c+=vec3(1.,.72,.42)*sp*(1.-cs)*(1.-night);
 float cr=smoothstep(.74,.95,hh+(texture2D(wn,p/7.).z-.5)*.35)*.16*exp(-D/300.);c+=cr*mix(vec3(.75,.66,.56),vec3(.02),night);
 for(int i=0;i<4;i++){vec2 q=vec2(i<2?-250.:250.,(i==0||i==2)?-22.:22.);float d=length(p-q)-13.;float f=smoothstep(3.5,0.,d+(hh-.5)*6.)*.6;c=mix(c,mix(vec3(.85,.8,.74),vec3(.04,.05,.08),night),f);}
 vec3 hz=skyC(normalize(vec3(-v.x,.012,-v.z)),3.);c=mix(c,hz,1.-exp(-pow(D/4200.,1.5)));gl_FragColor=vec4(c,1.);}`});
const water=new T.Mesh(new T.PlaneGeometry(26000,26000).rotateX(-Math.PI/2),wmat);water.frustumCulled=false;main.add(water);
const rrt=new T.WebGLRenderTarget(RW>>1,RH>>1,{type:T.HalfFloatType,generateMipmaps:false});U.refl.value=rrt.texture;
// ---- post
const rt=new T.WebGLRenderTarget(RW,RH,{type:T.HalfFloatType,samples:4});rt.depthTexture=new T.DepthTexture(RW,RH,T.FloatType);
const b1=new T.WebGLRenderTarget(RW>>2,RH>>2,{type:T.HalfFloatType}),b2=b1.clone(),b3=new T.WebGLRenderTarget(RW>>4,RH>>4,{type:T.HalfFloatType}),b4=b3.clone();
const fq=new T.Mesh(new T.PlaneGeometry(2,2)),fs=new T.Scene(),fc=new T.OrthographicCamera(-1,1,1,-1,0,1);fs.add(fq);fq.frustumCulled=false;const vsh='varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}';
const mk=(f,u)=>new T.ShaderMaterial({vertexShader:vsh,fragmentShader:'varying vec2 u;'+f,uniforms:u,depthTest:false,depthWrite:false});
const mB=mk('uniform sampler2D t;uniform vec2 d;uniform float th;void main(){vec3 s=vec3(0.);float W=0.;for(int i=-6;i<=6;i++){float w=exp(-float(i*i)/14.);vec3 c=min(texture2D(t,u+d*float(i)).rgb,vec3(6.));s+=max(c-th,0.)*w;W+=w;}gl_FragColor=vec4(s/W,1.);}',{t:{value:null},d:{value:new T.Vector2()},th:{value:0}});
const mP=mk(`uniform sampler2D t,dt,bA,bB;uniform mat4 iV,pV;uniform float mb,bl,ex,sat,vig,seed,flash;
float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
vec3 aces(vec3 x){x*=.72;return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
void main(){vec3 c;float z=texture2D(dt,u).x;if(mb>0.){vec4 n=vec4(u*2.-1.,z*2.-1.,1.);vec4 w=iV*n;w/=w.w;vec4 p=pV*w;vec2 v=(n.xy-p.xy/p.w)*.5*mb;if(p.w<=0.)v=vec2(0.);float l=length(v);v*=min(1.,.05/max(l,1e-5));c=vec3(0.);float j=h(gl_FragCoord.xy+seed)-.5;for(int i=0;i<9;i++)c+=min(texture2D(t,u+v*((float(i)+j)/8.-.5)).rgb,vec3(8.));c/=9.;}else c=texture2D(t,u).rgb;
 c+=(texture2D(bA,u).rgb*.5+texture2D(bB,u).rgb*.6)*bl;c=aces(c*ex);c=pow(c,vec3(1./2.2));
 float L=dot(c,vec3(.3,.59,.11));c=mix(vec3(L),c,sat);c=mix(c,c*c*(3.-2.*c),.22);vec2 q=u-.5;c*=1.-vig*dot(q,q)*1.15;c+=(h(gl_FragCoord.xy+seed*1.7)-.5)*.018;c=mix(c,vec3(1.),flash);gl_FragColor=vec4(c,1.);}`,
 {t:{value:rt.texture},dt:{value:rt.depthTexture},bA:{value:b1.texture},bB:{value:b3.texture},iV:{value:new T.Matrix4()},pV:{value:new T.Matrix4()},mb:{value:0},bl:{value:.35},ex:{value:1},sat:{value:1.12},vig:{value:.5},seed:{value:0},flash:{value:0}});
const pass=(m,to)=>{fq.material=m;R.setRenderTarget(to);R.render(fs,fc)};const blur=(src,a,b,k,th)=>{mB.uniforms.t.value=src.texture;mB.uniforms.th.value=th;mB.uniforms.d.value.set(k/a.width,0);pass(mB,b);mB.uniforms.t.value=b.texture;mB.uniforms.th.value=0;mB.uniforms.d.value.set(0,k/a.height);pass(mB,a)};

// ================= map scene (km) =================
const coast=await(await fetch('coast.json')).json();const mp=new T.Scene();mp.background=new T.Color('#dfeeee');mp.fog=new T.Fog('#e6f1f0',9,26);mp.environment=env;mp.environmentIntensity=.55;
{const l=new T.DirectionalLight(0xfff2df,3.1);l.position.set(-6,9,4);l.castShadow=true;l.shadow.mapSize.set(4096,4096);const c=l.shadow.camera;c.left=-5;c.right=5;c.top=5;c.bottom=-5;c.near=1;c.far=30;l.shadow.bias=-.0004;l.shadow.normalBias=.004;mp.add(l);mp.add(new T.HemisphereLight(0xffffff,0xb8d0d0,.9));
 const sea=new T.Mesh(new T.PlaneGeometry(90,90).rotateX(-Math.PI/2),new T.MeshStandardMaterial({color:0x2c98a3,roughness:.35,normalMap:wn2,normalScale:new T.Vector2(.5,.5),envMapIntensity:.7}));sea.material.normalMap.repeat.set(30,30);sea.material.normalMap.needsUpdate=true;sea.receiveShadow=true;mp.add(sea);
 const lm=new T.MeshStandardMaterial({color:0xf1ead8,roughness:.95}),sm=new T.MeshStandardMaterial({color:0xcdbb95,roughness:1});for(const p of coast){const sh=new T.Shape(p.map(a=>new T.Vector2(a[0],a[1])));const m=new T.Mesh(new T.ExtrudeGeometry(sh,{depth:.07,bevelEnabled:false}).rotateX(-Math.PI/2),[lm,sm]);m.castShadow=m.receiveShadow=true;mp.add(m);
   const pts=p.concat([p[0]]).map(a=>V(a[0],.012,-a[1]));const f=new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts,false,'catmullrom',.1),Math.min(4000,p.length*3),.035,4),new T.MeshBasicMaterial({color:0x9fdcdc,transparent:true,opacity:.55}));f.scale.y=.05;mp.add(f)}
 const inside=(x,y)=>{let c=false;for(const p of coast){let k=false;for(let i=0,j=p.length-1;i<p.length;j=i++){const a=p[i],b=p[j];if((a[1]>y)!=(b[1]>y)&&x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0])k=!k}c=c||k}return c};
 const r=rng(3),L=[],Tn=[];const cl=[[-1.35,1.5,.75,1500],[1.45,.1,.55,900],[-2.6,.7,.9,500],[3.6,1.75,.8,250],[-4,-.4,1.2,400]];for(const[cx,cy,s,n]of cl)for(let i=0;i<n;i++){const x=cx+(r()+r()+r()-1.5)*s*1.3,y=cy+(r()+r()+r()-1.5)*s;const gx=Math.round(x/.045)*.045+(r()-.5)*.008,gy=Math.round(y/.05)*.05;if(Math.abs(gy)<.05&&gx>-2.2&&gx<1.9)continue;if(inside(gx,gy)&&inside(gx+.04,gy)&&inside(gx-.04,gy))L.push([gx,gy])}
 for(let i=0;i<5000;i++){const x=-7+r()*13,y=-6+r()*9;if(inside(x,y)&&Math.sin(x*3+y)+Math.sin(y*4.1-x)>.5)Tn.push([x,y])}
 const M=new T.Matrix4();const bi=new T.InstancedMesh(new T.BoxGeometry(1,1,1),new T.MeshStandardMaterial({color:0xffffff,roughness:.8}),L.length);L.forEach(([x,y],i)=>{const h=.018+r()*.05;M.makeScale(.026+r()*.012,h,.028+r()*.012);M.setPosition(x,.07+h/2,-y);bi.setMatrixAt(i,M);bi.setColorAt(i,new T.Color().setHSL(.1,.15,.82+r()*.14))});bi.castShadow=bi.receiveShadow=true;mp.add(bi);
 const ti=new T.InstancedMesh(new T.IcosahedronGeometry(1,1),new T.MeshStandardMaterial({color:0x8fae6a,roughness:1}),Tn.length);Tn.forEach(([x,y],i)=>{const h=.014+r()*.018;M.makeScale(h,h,h);M.setPosition(x,.08,-y);ti.setMatrixAt(i,M)});ti.castShadow=true;mp.add(ti)}
const ferry=new T.CatmullRomCurve3([V(-.36,.03,-1.55),V(.05,.03,-1.35),V(.5,.03,-.8),V(.86,.03,-.35)]);const FN=44,fd=new T.InstancedMesh(new T.BoxGeometry(.034,.012,.014),new T.MeshBasicMaterial({color:0xffffff}),FN);mp.add(fd);
const kit=(p,c,s)=>{const g=new T.Group();for(const[k,m]of[['body',new T.MeshStandardMaterial({vertexColors:true,color:c,roughness:.35})],['dark',B.mats.dark]]){const o=new T.Mesh(p[k],m);o.castShadow=true;g.add(o)}g.scale.setScalar(s);return g};
const mBoat=(()=>{const g=new T.Group();const h=B.ext([[-.6,0],[.45,0],[.75,.28],[-.65,.25]],.36,'#d2292f',.03);const m=new T.MeshStandardMaterial({vertexColors:true,roughness:.6});for(const q of[h,B.box(.5,.2,.28,-.2,.36,0,'#fff'),B.box(.62,.04,.36,-.2,.48,0,'#1f6fb5')]){const o=new T.Mesh(q,m);o.castShadow=true;g.add(o)}g.scale.setScalar(.2);mp.add(g);return g})();
const mBr=new T.Group();mp.add(mBr);const brM=new T.MeshStandardMaterial({color:0xe01b24,roughness:.4,emissive:0x7a0508}),whM=new T.MeshStandardMaterial({color:0xffffff,roughness:.4});
const mDeck=new T.Mesh(new T.BoxGeometry(1,.022,.062).translate(.5,0,0),brM);mDeck.castShadow=true;mBr.add(mDeck);const mPy=[];for(const x of[-.25,.25]){const g=new T.Group();for(const s of[-1,1]){const o=new T.Mesh(new T.CylinderGeometry(.009,.014,.36,8),whM);o.position.set(0,.18,s*.022);o.rotation.x=-s*.11;o.castShadow=true;g.add(o)}for(let i=1;i<=7;i++)for(const d of[-1,1]){const a=V(d*i*.033,.0,0),b=V(0,.16+i*.026,0),q=b.clone().sub(a);const o=new T.Mesh(new T.CylinderGeometry(.0022,.0022,q.length(),4),whM);o.position.copy(a.add(b).multiplyScalar(.5));o.quaternion.setFromUnitVectors(V(0,1,0),q.normalize());g.add(o)}g.position.set(x,.09,0);mBr.add(g);mPy.push(g)}
const mBus=kit(B.vehicleParts.bus(),0xffc21a,.022);mp.add(mBus);

// ================= inside-view scene =================
const dg=new T.Scene();{const c=document.createElement('canvas');c.width=270;c.height=480;const x=c.getContext('2d');const g=x.createRadialGradient(135,190,10,135,200,330);g.addColorStop(0,'#1d5570');g.addColorStop(.55,'#0f2f46');g.addColorStop(1,'#071824');x.fillStyle=g;x.fillRect(0,0,270,480);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;dg.background=t}
dg.environment=env;dg.environmentIntensity=.5;const dl=new T.DirectionalLight(0xffffff,3);dl.position.set(-9,20,16);dl.castShadow=true;dl.shadow.mapSize.set(2048,2048);Object.assign(dl.shadow.camera,{left:-16,right:16,top:18,bottom:-14,near:1,far:60});dl.shadow.normalBias=.03;dg.add(dl);const rl=new T.DirectionalLight(0x4fb4ff,2);rl.position.set(10,6,-12);dg.add(rl);
const PH=13.5,tilt=new T.Group();dg.add(tilt);const pMat=new T.MeshStandardMaterial({color:0xe9e4d8,roughness:.5,emissive:0xff9a1a,emissiveIntensity:0});
for(const s of[-1,1]){const P=[];for(let i=0;i<=20;i++){const y=-3.2+(PH+3.2)*i/20;P.push(V(0,y,s*Math.max(.16,2.5*(1-(y+3.2)/(PH+1)))))}const o=new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(P),40,.34,10),pMat);o.castShadow=true;tilt.add(o)}
{const o=new T.Mesh(new T.BoxGeometry(.5,.4,3.7),pMat);o.position.y=-.65;tilt.add(o)}
const cap=new T.Mesh(new T.BoxGeometry(3.6,.9,7),new T.MeshStandardMaterial({color:0xb7b0a2,roughness:.8}));cap.position.y=-3.6;cap.castShadow=true;dg.add(cap);
const pileM=new T.MeshStandardMaterial({color:0xb7b0a2,roughness:.7,emissive:0x28b4ff,emissiveIntensity:0});for(const x of[-1.3,0,1.3])for(const z of[-2.6,0,2.6]){const o=new T.Mesh(new T.CylinderGeometry(.24,.24,6.4,14),pileM);o.position.set(x,-7.2,z);dg.add(o)}
{const w=new T.Mesh(new T.BoxGeometry(26,2.2,9),new T.MeshStandardMaterial({color:0x2aa7bd,transparent:true,opacity:.42,roughness:.1,depthWrite:false}));w.position.y=-4;dg.add(w);
 const g=new T.BoxGeometry(26,9,4.2,60,20,4);const p=g.attributes.position,r=rng(2),c=[];for(let i=0;i<p.count;i++){const y=p.getY(i),x=p.getX(i);if(y>4.4)p.setY(i,y+.25*Math.sin(x*1.3)+.15*Math.sin(x*3.1));const k=.75+r()*.3;const q=new T.Color(y>1.5?'#a37a4b':y>-1.6?'#80563a':'#5d4a42').multiplyScalar(k);c.push(q.r,q.g,q.b)}g.setAttribute('color',new T.Float32BufferAttribute(c,3));g.computeVertexNormals();const m=new T.Mesh(g,new T.MeshStandardMaterial({vertexColors:true,roughness:1,flatShading:true}));m.position.set(0,-9.7,-5.4);dg.add(m)
 const m2=new T.Mesh(new T.BoxGeometry(26,9,6.5),new T.MeshStandardMaterial({color:0x8b6040,transparent:true,opacity:.35,roughness:1,depthWrite:false}));m2.position.set(0,-9.7,0);dg.add(m2)}
const NS=44,HL=9.6,dkM=new T.MeshStandardMaterial({color:0x55585f,roughness:.7}),edM=new T.MeshStandardMaterial({color:0xe6e0d2,roughness:.6});const seg=new T.InstancedMesh(new T.BoxGeometry(HL*2/NS+.03,.12,3.0),dkM,NS),seg2=new T.InstancedMesh(new T.BoxGeometry(HL*2/NS+.03,.34,3.5),edM,NS),sln=new T.InstancedMesh(new T.BoxGeometry(HL/NS,.02,.07),new T.MeshBasicMaterial({color:0xffffff}),NS);for(const o of[seg,seg2]){o.castShadow=o.receiveShadow=true}for(const o of[seg,seg2,sln]){o.frustumCulled=false;dg.add(o)}
const dv=[[kit(B.vehicleParts.truck(),0xe8602a,.26),-5.2,.75],[kit(B.vehicleParts.bus(),0xd22a30,.24),4.6,.75],[kit(B.vehicleParts.car(),0xffffff,.3),7.6,.75],[kit(B.vehicleParts.truck(),0x2f7fd0,.26),1.6,-.75],[kit(B.vehicleParts.car(),0xffd23a,.3),-7.8,.75]];dv.forEach(v=>dg.add(v[0]));
const NC=9,dc=[];for(const s of[-1,1])for(let i=1;i<=NC;i++)for(const z of[-1.7,1.7]){const m=new T.MeshStandardMaterial({color:0xf4f1e6,emissive:0xffb21a,emissiveIntensity:0,transparent:true});const o=new T.Mesh(new T.CylinderGeometry(.045,.045,1,8),m);o.castShadow=true;dg.add(o);dc.push({o,m,s,i,z})}
const PN=260,pls=new T.InstancedMesh(new T.SphereGeometry(.13,10,8),new T.MeshBasicMaterial({color:0xffffff}),PN);pls.frustumCulled=false;pls.setColorAt(0,new T.Color());dg.add(pls);
const arrG=B.merge([B.cyl(.09,.09,.9,0,.75,0,'#fff'),B.paint(new T.ConeGeometry(.24,.42,14).rotateX(Math.PI).translate(0,.2,0),'#fff')]);const arr=new T.InstancedMesh(arrG,new T.MeshBasicMaterial({color:0xff4a3a}),12);arr.frustumCulled=false;dg.add(arr);
const pull=[-1,1].map(s=>{const g=B.merge([B.cyl(.16,.16,2.2,0,1.1,0,'#fff'),B.paint(new T.ConeGeometry(.42,.8,18).translate(0,2.5,0),'#fff')]);const o=new T.Mesh(g,new T.MeshBasicMaterial({color:0x35d0ff}));o.rotation.z=-s*2.0;dg.add(o);return o});
const M=new T.Matrix4(),q0=new T.Quaternion(),e0=new T.Euler(),v1=V(0,0,0),UP=V(0,1,0);
function diagram(t){ // t local 0..16.4
 const con=(i)=>ss(3.6+i*.16,4.1+i*.16,t);let cut=ss(11.0,11.35,t)*(1-ss(13.1,13.5,t));const wob=t>11&&t<13.4?Math.sin(t*22)*.006*cut:0;
 const sagA=1-ss(3.7,5.6,t);const sag=.62*sagA+(t<3.4?.05*Math.sin(t*9)*Math.exp(-t*1.1):0)+ (t>5.4?.05*Math.exp(-(t-5.4)*3)*Math.sin((t-5.4)*16):0);
 const th=-cut*.16+wob;tilt.rotation.z=th;const top=h=>V(0,h,0).applyAxisAngle(V(0,0,1),th);
 const dY=x=>{const k=Math.pow(Math.abs(x)/HL,2);let y=-sag*k*4.6;if(x<0)y-=cut*2.3*k;else y-=cut*.9*k;return y};
 for(let i=0;i<NS;i++){const x=-HL+(i+.5)*HL*2/NS,y=dY(x),sl=(dY(x+.05)-dY(x-.05))/.1;q0.setFromEuler(e0.set(0,0,Math.atan(sl)));M.compose(v1.set(x,y+.2,0),q0,V(1,1,1));seg.setMatrixAt(i,M);M.compose(v1.set(x,y,0),q0,V(1,1,1));seg2.setMatrixAt(i,M);M.compose(v1.set(x,y+.265,0),q0,V(1,1,1));sln.setMatrixAt(i,M)}for(const o of[seg,seg2,sln])o.instanceMatrix.needsUpdate=true;
 const bad=Math.max(sagA*ss(.3,1,t),cut);dkM.color.set('#55585f').lerp(new T.Color('#c8201c'),bad*.8);edM.color.set('#e6e0d2').lerp(new T.Color('#ff5a48'),bad*.75);
 for(const[o,x0,z]of dv){let x=x0+(z>0?1:-1)*.2*(TT-20.5);if(x>8.8)x-=17.6;if(x<-8.8)x+=17.6;const sl=(dY(x+.1)-dY(x-.1))/.2;o.position.set(x,dY(x)+.27,z);o.rotation.set(0,z>0?0:Math.PI,(z>0?1:-1)*Math.atan(sl))}
 const flow=ss(7.0,7.6,t)*(1-ss(10.7,11,t))+ss(13.6,14.1,t);
 for(const c of dc){const g=con(c.i),x=c.s*(1.3+c.i*.86),a=V(x,dY(x)+.15,c.z),b=top(6.2+c.i*.74);b.z=c.z>0?.12:-.12;const e=b.clone().lerp(a,g);const d=e.clone().sub(b),l=d.length();c.o.visible=g>.01;const lost=c.s<0?cut:0;c.m.opacity=1-lost;if(lost>.97)c.o.visible=false;c.o.castShadow=lost<.5;c.o.scale.set(1,Math.max(l,.01),1);c.o.position.copy(b).add(e).multiplyScalar(.5);c.o.quaternion.setFromUnitVectors(UP,d.normalize());c.m.emissiveIntensity=Math.max(.9*flow,1.6*Math.max(0,1-Math.abs(t-4.2-c.i*.16)*3))}
 pMat.emissiveIntensity=.35*flow*(ss(7.6,8.6,t));pileM.emissiveIntensity=1.1*flow*ss(8.6,9.4,t);
 let n=0;const col=new T.Color();if(flow>.05){const ph=(TT-25.7)*.42;for(const c of dc){if(c.z<0)continue;const x=c.s*(1.3+c.i*.86),a=V(x,dY(x)+.2,1.7),b=top(6.2+c.i*.74);for(let k=0;k<4;k++){const u=(ph+k/4+c.i*.07)%1;if(t<8.4&&u>(t-7)*.8)continue;M.makeScale(flow,flow,flow);M.setPosition(v1.copy(a).lerp(b,u).setZ(1.7+(.2-1.7)*u));pls.setMatrixAt(n,M);pls.setColorAt(n++,col.setRGB(3,1.9,.25))}}
  if(t>7.9)for(let k=0;k<22;k++)for(const s of[-1,1]){const u=(ph*.8+k/22)%1,y=12.5-15.5*u;if(t<9&&12.5-y>(t-7.9)*16)continue;const z=s*Math.max(.16,2.5*(1-(y+3.2)/(PH+1)))+.38;const p=top(y);const f=flow*1.35;M.makeScale(f,f,f);M.setPosition(p.x,p.y,z);pls.setMatrixAt(n,M);pls.setColorAt(n++,col.setRGB(3,1.0-.2*u,.15))}
  if(t>8.7)for(const x of[-1.3,0,1.3])for(let k=0;k<9;k++){const u=(ph+k/9+x)%1,uu=u<0?u+1:u;const f=flow*1.3*(1-uu*.3);M.makeScale(f,f,f);M.setPosition(x+x*.5*Math.max(0,uu-.85)*4,-4.1-6.6*uu,2.95);pls.setMatrixAt(n,M);pls.setColorAt(n++,col.setRGB(.2,1.4,3))}}
 pls.count=n;pls.instanceMatrix.needsUpdate=true;pls.instanceColor.needsUpdate=true;
 const av=Math.max(ss(.5,1,t)*(1-ss(3.4,3.8,t)),ss(6.6,7,t)*(1-ss(10.6,11,t)));for(let i=0;i<12;i++){const x=(i-5.5)*1.62,y=dY(x)+1.75+.18*Math.sin(t*6+i*.4);M.makeScale(av,av,av);M.setPosition(x,y,0);arr.setMatrixAt(i,M)}arr.instanceMatrix.needsUpdate=true;arr.visible=av>.01;
 const pv=ss(13.7,14.1,t);pull.forEach((o,i)=>{const s=i?1:-1;o.visible=pv>.01;o.position.set(s*1.0,10.6,1.2);o.scale.setScalar(pv*(1+.08*Math.sin(t*7)))});
 return {top,dY}}

// ================= shots =================
const lerp=(a,b,u)=>a+(b-a)*u,L3=(a,b,u)=>V(lerp(a[0],b[0],u),lerp(a[1],b[1],u),lerp(a[2],b[2],u));
const path=(k,u)=>{const c=new T.CatmullRomCurve3(k.map(a=>V(...a)),false,'centripetal');return c.getPoint(Math.min(1,Math.max(0,u)))};

// [start, shot, local start, local end]: cut to the narration
const SEQ=[[0,0,0,2.7],[2.66,1,0,1.75],[4.63,9,0,1.9],[6.5,1,1.75,3.8],[8.45,2,0,6],[14.68,3,0,5.85],[20.53,4,0,19.9],[40.42,5,0,5.8],[45.5,6,0,5.6],[49.98,7,0,7.2],[59.74,8,0,5.86],[65.6]];
const pl=(K,x)=>{let i=0;while(i<K.length-2&&x>K[i+1][0])i++;const[a,b]=[K[i],K[i+1]];return a[1]+(b[1]-a[1])*(x-a[0])/(b[0]-a[0])};
const MAPT=x=>pl([[0,.5],[2.15,5.2],[2.35,5.4],[3.6,6.6],[5.9,8.6]],x);
const DGT=x=>pl([[0,.2],[2.15,3.45],[2.35,3.6],[5.0,6.9],[5.2,7.0],[6.9,7.95],[8.4,8.9],[9.6,10.6],[10.9,11.05],[11.4,11.7],[12.55,13.1],[13.7,14.0],[14.6,14.3],[19.9,16.2]],x);let TT=0;
const ez=u=>u*u*(3-2*u);
const shots=[
 t=>{const bx=-80+16*t,u=t/2.8;cam.fov=lerp(66,58,u);cam.position.set(bx+lerp(19,7.5,ez(u)),B.deckY(0)+lerp(1.6,3.6,u),-7.9+lerp(3.4,4.6,u)+.9);cam.lookAt(bx-2+lerp(-6,34,ss(.45,1,u)),B.deckY(0)+lerp(2.6,17,ss(.4,1,u)),lerp(-8.5,-5,u));return{f:V(bx+40,20,0),r:130}},
 t=>{const u=t/3.8;cam.fov=70;const p=path([[-205,5,2],[-120,6,0],[-30,7,-3],[50,9,-26],[95,17,-62]],ez(u)*.6+u*.4);cam.position.copy(p);const l=path([[60,24,0],[180,26,0],[250,34,0],[260,60,0],[190,62,0]],u);cam.lookAt(l);return{f:V(p.x+130,20,0),r:230}},
 t=>{const u=t/6;const a=lerp(3.36,3.66,ez(u)),r=lerp(980,730,ez(u));cam.fov=50;cam.position.set(Math.cos(a)*r*1.05,lerp(230,96,ez(u)),Math.sin(a)*r);cam.lookAt(-60,lerp(70,78,u),0);return{f:V(0,20,0),r:470}},
 t=>{const u=ez(Math.min(1,t/2.4)),w=t/5.9;cam.fov=42;const z=lerp(12,6.3,u);cam.position.set(lerp(-3.2,-.1+.4*w,u)+Math.sin(w*2)*.3,z*.80-w*.55,z*.72-.1);cam.lookAt(lerp(-.9,-.12,u),0,lerp(.2,-1.02,u)+w*.15);return{map:MAPT(t)}},
 t0=>{const t=DGT(t0),u=t/16.4;cam.fov=43;let a=-.42+.55*ez(Math.min(1,t/9))+.12*ss(11,16,t)+.16*ss(13,19.9,t0);const d=lerp(42.5,40,ss(0,3,t)),foc=ss(7.4,9.4,t)*(1-ss(10.4,11.4,t));cam.position.set(Math.sin(a)*d,4.6+lerp(3,1.6,u)-foc*1.2,Math.cos(a)*d);cam.lookAt(0,3.7-foc*.9,0);return{dg:t}},
 t=>{const u=t/5.8,e=ez(u);cam.fov=62;const a=lerp(2.5,4.15,e),r=lerp(64,92,e);cam.position.set(-258+Math.cos(a)*r*-1,lerp(27,150,e),Math.sin(a)*r);cam.lookAt(-256,lerp(52,104,e)-ss(.6,1,u)*26,0);return{f:V(-240,40,0),r:200}},
 t=>{const u=t/5.6;cam.fov=68;const x=lerp(-330,-120,u+.0);const p=path([[-228,38,-29],[-175,35,-25],[-115,32.5,-20.5],[-50,33,-17],[10,35,-11]],u);cam.position.copy(p);const l=path([[-130,24,-9],[-80,24,-9],[-20,24,-8],[60,30,-4],[170,44,0]],u);cam.lookAt(l);return{f:V(p.x+60,20,0),r:130}},
 t=>{const u=t/7.2;const a=lerp(3.95,3.42,ez(u)),r=lerp(470,680,ez(u));cam.fov=54;cam.position.set(Math.cos(a)*r+40,lerp(9,26,u),Math.sin(a)*r);cam.lookAt(lerp(-190,-60,u),lerp(66,62,u),0);return{f:V(0,20,0),r:470,night:1}},
 null,
 t=>{const T0=4.63+t,bx=-80+16*T0,u=t/1.9;cam.fov=60;cam.position.set(bx+lerp(20,12.5,u),B.deckY(0)+lerp(1.1,1.9,u),-3.4);cam.lookAt(bx-6,B.deckY(0)+lerp(3.6,4.6,u),-7.6);return{f:V(bx-10,20,0),r:130}},
];
const cableNight=new T.MeshBasicMaterial({color:0xffffff});let wasNight=null;
function setNight(n){if(n===wasNight)return;wasNight=n;U.night.value=n;sun.color.set(n?0x6f8cff:0xffc48a);sun.intensity=n?.22:4.6;main.environmentIntensity=n?.05:.75;main.fog.color.set(n?0x1a1420:0xe0b894);main.fog.density=n?.00012:.00016;hemi.intensity=n?0:1.5;NL.forEach((l,i)=>l.intensity=n?(i<4?2600:900):0);
 B.mats.road.emissive.set(n?0xffffff:0);B.mats.road.emissiveIntensity=.55;B.mats.lamp.color.setScalar(1).multiply(new T.Color(n?0xffe2b0:0xfff2dc)).multiplyScalar(n?9:.8);B.mats.head.color.set(0xfff4dc).multiplyScalar(n?9:1.6);B.mats.tail.color.set(0xff1a10).multiplyScalar(n?5:.7);
 G.cablesI.material=n?cableNight:B.mats.cable;}
const nc=new T.Color();
function lightCables(t,n){B.cables.forEach((c,i)=>{if(n){const w=(c.i/20+t*.35+(c.s>0?.5:0))%1;nc.setHSL((.60+.42*Math.abs(w*2-1))%1,1,.5).multiplyScalar(2.6)}else nc.setRGB(1,1,1);G.cablesI.setColorAt(i,nc)});G.cablesI.instanceColor.needsUpdate=true}
const out=document.createElement('canvas');out.width=OW;out.height=OH;document.body.append(out);const cx=out.getContext('2d',{alpha:false});cx.imageSmoothingQuality='high';
const logo=await createImageBitmap(await(await fetch('logo.png')).blob());await document.fonts.load('800 100px An','ભારત');await document.fonts.load('800 100px An','A1₹');
const pvm=new T.Matrix4(),cvm=new T.Matrix4();
function setCam(i,t){const inf=shots[i](t);cam.updateProjectionMatrix();cam.updateMatrixWorld();return inf}
function draw(t){TT=t;let k=SEQ.length-2;while(k>0&&t<SEQ[k][0]-1e-6)k--;const[t0,i,a0,a1]=SEQ[k],rate=(a1-a0)/(SEQ[k+1][0]-t0),rl=t-t0;
 if(i==8){overlay(cx,t,i,rl,logo,null);return}
 const lt=a0+rl*rate,P=mP.uniforms;setCam(i,Math.max(a0,lt-rate/30));pvm.multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse);const inf=setCam(i,lt);cvm.multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse);P.iV.value.copy(cvm).invert();P.pV.value.copy(pvm);P.seed.value=(t*30%97);U.time.value=t;
 let sc=main,labels=null;const pj=v=>{const p=v.clone().project(cam);return[(p.x+1)/2*OW,(1-p.y)/2*OH]};P.flash.value=0;
 if(inf.map!=null){sc=mp;const m=inf.map;const a=ss(1.6,3.2,m);for(let k=0;k<FN;k++){const u=k/(FN-1),p=ferry.getPoint(u),g=ferry.getTangent(u);const on=ss(u,u+.05,a*1.05);M.makeRotationY(-Math.atan2(g.z,g.x));M.scale(V(on||1e-4,1,on||1e-4));M.setPosition(p);fd.setMatrixAt(k,M)}fd.instanceMatrix.needsUpdate=true;
   const bu=.04+.92*ss(2.2,5.6,m);const bp=ferry.getPoint(bu),bg=ferry.getTangent(bu);mBoat.position.set(bp.x,.02+.006*Math.sin(m*5),bp.z);mBoat.rotation.set(.06*Math.sin(m*4),-Math.atan2(bg.z,bg.x),0);mBoat.scale.setScalar(.2*ss(1.8,2.2,m));
   const g=ss(5.4,6.5,m);mDeck.scale.x=Math.max(.001,2.32*g);mDeck.position.set(-1.16,.09,0);mPy.forEach((o,k)=>{const s=ss(5.9+k*.25,6.4+k*.25,m);o.scale.set(1,Math.max(.001,s*(1+.12*Math.sin(s*3.14))),1);o.visible=s>.01});mBus.visible=m>6.4;mBus.position.set(-1.12+2.2*Math.min(1,(m-6.4)/2.3),.103,.0);mBus.scale.setScalar(.022*ss(6.4,6.7,m));
   labels={kind:'map',m,okha:pj(V(-1.1,.12,-1.75)),beyt:(p=>[Math.min(p[0],900),p[1]])(pj(V(1.25,.12,-.28))),br:pj(V(0,.5,0)),fe:pj(V(.45,.05,-1.0)),guj:0}}
 else if(inf.dg!=null){sc=dg;const d=diagram(inf.dg);labels={kind:'dg',m:inf.dg,cab:pj(V(4.8,5.2,1.7)),pyl:pj(d.top(9.2)),gr:pj(V(1.9,-8.2,3)),dk:pj(V(-5.2,.0,1.8))}}
 else{setNight(inf.night?1:0);lightCables(t,inf.night);traf(t);boats(t);sun.target.position.copy(inf.f);sun.position.copy(inf.f).addScaledVector(S,900);const c=sun.shadow.camera;if(c.right!=inf.r){c.left=c.bottom=-inf.r;c.right=c.top=inf.r;c.near=200;c.far=1700;c.updateProjectionMatrix()}
   // reflection: the bridge drawn upside down below the water line
   water.visible=dome.visible=world.visible=false;G.scale.y=-1;G.updateMatrixWorld(true);const sy=sun.position.y;sun.position.y=-sy;sun.castShadow=false;R.setRenderTarget(rrt);R.setClearColor(0,0);R.clear();R.render(main,cam);sun.castShadow=true;sun.position.y=sy;G.scale.y=1;G.updateMatrixWorld(true);water.visible=dome.visible=world.visible=true;
   if(i==5)labels={kind:'py',m:rl,top:pj(V(B.pyX(-1,130),131,0)),bot:pj(V(-250,2,-24))}}
 P.mb.value=sc==main?.55:.4;P.bl.value=sc==main?(inf.night?.85:.30):sc==dg?.55:.04;P.ex.value=sc==main?(inf.night?1.25:1.12):sc==dg?1.0:.98;P.vig.value=sc==mp?.12:.5;P.sat.value=sc==main?1.18:1.1;
 R.shadowMap.needsUpdate=true;R.setRenderTarget(rt);R.setClearColor(0,1);R.clear();R.render(sc,cam);
 blur(rt,b1,b2,1.2,sc==main&&!inf.night?1.05:.95);mB.uniforms.t.value=b1.texture;blur(b1,b3,b4,1.4,0);pass(mP,null);
 cx.drawImage(R.domElement,0,0,OW,OH);overlay(cx,t,i,rl,logo,labels)}
window.frame=t=>{draw(t);return out.toDataURL('image/jpeg',.93)};window.ready=1;
window.raw=()=>({cv:R.domElement,pts:[-250,250].map(x=>{const p=V(x,24,0).project(cam);return[(p.x+1)*540,(1-p.y)*960]})});
