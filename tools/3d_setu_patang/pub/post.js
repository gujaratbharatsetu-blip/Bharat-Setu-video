import * as T from './three.module.js';
export function post(R,RW,RH){
// ---- post
const rt=new T.WebGLRenderTarget(RW,RH,{type:T.HalfFloatType,samples:4});rt.depthTexture=new T.DepthTexture(RW,RH,T.FloatType);
const b1=new T.WebGLRenderTarget(RW>>2,RH>>2,{type:T.HalfFloatType}),b2=b1.clone(),b3=new T.WebGLRenderTarget(RW>>4,RH>>4,{type:T.HalfFloatType}),b4=b3.clone();
const fq=new T.Mesh(new T.PlaneGeometry(2,2)),fs=new T.Scene(),fc=new T.OrthographicCamera(-1,1,1,-1,0,1);fs.add(fq);fq.frustumCulled=false;const vsh='varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}';
const mk=(f,u)=>new T.ShaderMaterial({vertexShader:vsh,fragmentShader:'varying vec2 u;'+f,uniforms:u,depthTest:false,depthWrite:false});
const mB=mk('uniform sampler2D t;uniform vec2 d;uniform float th;void main(){vec3 s=vec3(0.);float W=0.;for(int i=-6;i<=6;i++){float w=exp(-float(i*i)/14.);vec3 c=min(texture2D(t,u+d*float(i)).rgb,vec3(6.));s+=max(c-th,0.)*w;W+=w;}gl_FragColor=vec4(s/W,1.);}',{t:{value:null},d:{value:new T.Vector2()},th:{value:0}});
const mP=mk(`uniform sampler2D t,dt,bA,bB;uniform mat4 iV,pV;uniform float mb,bl,ex,sat,vig,seed,flash;uniform vec4 bx;uniform vec3 bv;
float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
vec3 aces(vec3 x){x*=.72;return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
void main(){vec3 c;float z=texture2D(dt,u).x;if(mb>0.){vec4 n=vec4(u*2.-1.,z*2.-1.,1.);vec4 w=iV*n;w/=w.w;if(!(abs(w.x)<bx.x&&abs(w.z)<bx.w&&w.y>bx.y&&w.y<bx.z))w.xyz-=bv;vec4 p=pV*w;vec2 v=(n.xy-p.xy/p.w)*.5*mb;if(p.w<=0.)v=vec2(0.);float l=length(v);v*=min(1.,.05/max(l,1e-5));c=vec3(0.);float j=h(gl_FragCoord.xy+seed)-.5;for(int i=0;i<9;i++)c+=min(texture2D(t,u+v*((float(i)+j)/8.-.5)).rgb,vec3(8.));c/=9.;}else c=texture2D(t,u).rgb;
 c+=(texture2D(bA,u).rgb*.5+texture2D(bB,u).rgb*.6)*bl;c=aces(c*ex);c=pow(c,vec3(1./2.2));
 float L=dot(c,vec3(.3,.59,.11));c=mix(vec3(L),c,sat);c=mix(c,c*c*(3.-2.*c),.22);vec2 q=u-.5;c*=1.-vig*dot(q,q)*1.15;c+=(h(gl_FragCoord.xy+seed*1.7)-.5)*.018;c=mix(c,vec3(1.),flash);gl_FragColor=vec4(c,1.);}`,
 {t:{value:rt.texture},dt:{value:rt.depthTexture},bA:{value:b1.texture},bB:{value:b3.texture},iV:{value:new T.Matrix4()},pV:{value:new T.Matrix4()},mb:{value:0},bl:{value:.35},ex:{value:1},sat:{value:1.12},vig:{value:.5},seed:{value:0},flash:{value:0},bx:{value:new T.Vector4(0,0,0,0)},bv:{value:new T.Vector3()}});
const pass=(m,to)=>{fq.material=m;R.setRenderTarget(to);R.render(fs,fc)};const blur=(src,a,b,k,th)=>{mB.uniforms.t.value=src.texture;mB.uniforms.th.value=th;mB.uniforms.d.value.set(k/a.width,0);pass(mB,b);mB.uniforms.t.value=b.texture;mB.uniforms.th.value=0;mB.uniforms.d.value.set(0,k/a.height);pass(mB,a)};


return{rt,b1,b2,b3,b4,mB,mP,pass,blur}}
