import * as T from './three.module.js';
export const INK='#1d1a24';
export const rnd=(s=>()=>{s=(s*16807)%2147483647;return s/2147483647})(4242);
export const U={L:{value:new T.Vector3(.42,1,.62).normalize()},gap:{value:.35},deckY:{value:8.3},fog:{value:new T.Color('#e6d6dc')},cam:{value:new T.Vector3()},heat:{value:0},dvY:{value:0},dv:{value:Array.from({length:12},()=>new T.Vector4(999,0,0,0))}};
const vs=`in vec3 color;in vec2 aid;uniform float gid;out vec3 vC,vP,vN;out vec2 vU;flat out vec2 vI;
void main(){vC=color;vU=uv;vI=vec2(aid.x+gid,aid.y);vec4 w=modelMatrix*vec4(position,1.);vP=w.xyz;vN=mat3(modelMatrix)*normal;gl_Position=projectionMatrix*viewMatrix*w;}`;
const fs=`precision highp float;layout(location=0) out vec4 o0;layout(location=1) out vec4 o1;in vec3 vC,vP,vN;in vec2 vU;flat in vec2 vI;
uniform sampler2D map;uniform float useMap,gap,deckY;uniform vec3 L,fog,cam;uniform vec4 dv[12];uniform float dvY;
float h(vec2 p){return fract(sin(dot(p,vec2(12.98,78.23)))*43758.54);}float n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
vec2 oct(vec3 n){n/=abs(n.x)+abs(n.y)+abs(n.z);return n.y>=0.?n.xz:(1.-abs(n.zx))*vec2(n.x>=0.?1.:-1.,n.z>=0.?1.:-1.);}
void main(){vec3 N=normalize(vN);if(!gl_FrontFacing)N=-N;vec3 b=vC;if(useMap>.5)b*=texture(map,vU).rgb;
float d=dot(N,L);float t=mix(.0,.55,smoothstep(.0,.05,d));t=mix(t,1.,smoothstep(.5,.55,d));
if(vP.y<6.){vec3 q=vP+L*((deckY-vP.y)/L.y);float wob=(n2(vP.xz*1.3)-.5)*.25;float s=smoothstep(.0,.06,5.1+wob-abs(q.z))*smoothstep(-.03,.03,abs(q.x)-gap);t=min(t,1.-s);}
if(N.y>.9&&abs(vP.y-dvY)<.12)for(int i=0;i<12;i++){vec2 e=abs(vP.xz-dv[i].xy+vec2(.25,.3))-dv[i].zw;t=min(t,smoothstep(-.03,.03,max(e.x,e.y)));}vec3 an=abs(N);vec2 q=an.y>.6?vP.xz:an.x>.6?vP.zy:vP.xy;float w=n2(q*.7)*.6+n2(q*vec2(3.,1.2))*.4;b*=.95+.09*w;
vec3 c=b*mix(vec3(.70,.66,.80),vec3(1.),t);
float D=length(vP-cam);c=mix(c,fog,smoothstep(35.,150.,D)*.8);
o0=vec4(vI.y>49.5?b:c,vI.y>49.5?2.:1.);o1=vec4(oct(N),vI);}`;
export const mat=(map,o={})=>new T.ShaderMaterial({glslVersion:T.GLSL3,vertexShader:vs,fragmentShader:fs,side:T.DoubleSide,uniforms:{gid:{value:0},map:{value:map||null},useMap:{value:map?1:0},...U},...o});
let G=1;export const nid=()=>{G=(G+7)%2030+3;return G};
export class B{constructor(){this.p=[];this.n=[];this.c=[];this.i=[];this.u=[]}
 geo(g,m,col,gr,sub=0){g=g.index?g.toNonIndexed():g.clone();if(m)g.applyMatrix4(m);const c=new T.Color().setStyle(col,T.LinearSRGBColorSpace),P=g.attributes.position,Nn=g.attributes.normal,Uu=g.attributes.uv;for(let k=0;k<P.count;k++){this.p.push(P.getX(k),P.getY(k),P.getZ(k));this.n.push(Nn.getX(k),Nn.getY(k),Nn.getZ(k));this.c.push(c.r,c.g,c.b);this.i.push(gr,sub);this.u.push(Uu?Uu.getX(k):0,Uu?Uu.getY(k):0)}return this}
 box(x,y,z,sx,sy,sz,col,gr,sub=0,ry=0){return this.geo(new T.BoxGeometry(sx,sy,sz),new T.Matrix4().makeRotationY(ry).setPosition(x,y,z),col,gr,sub)}
 cyl(x,y,z,r0,r1,h,col,gr,sub=0,ax='y',seg=18){const m=new T.Matrix4();if(ax=='x')m.makeRotationZ(Math.PI/2);if(ax=='z')m.makeRotationX(Math.PI/2);m.setPosition(x,y,z);return this.geo(new T.CylinderGeometry(r1,r0,h,seg),m,col,gr,sub)}
 quad(a,b,c,d,col,gr,sub=0){const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute([a,b,c,a,c,d].flat(),3));g.setAttribute('uv',new T.Float32BufferAttribute([0,0,1,0,1,1,0,0,1,1,0,1],2));g.computeVertexNormals();return this.geo(g,null,col,gr,sub)}
 prismX(pr,x0,x1,col,gr,sub=0){const n=pr.length;for(let i=0;i<n;i++){const a=pr[i],b=pr[(i+1)%n];this.quad([x0,a[1],a[0]],[x1,a[1],a[0]],[x1,b[1],b[0]],[x0,b[1],b[0]],col,gr,sub)}
  const s=new T.Shape(pr.map(q=>new T.Vector2(q[0],q[1])));for(const x of[x0,x1]){const g=new T.ShapeGeometry(s);const m=new T.Matrix4().set(0,0,1,x,0,1,0,0,1,0,0,0,0,0,0,1);this.geo(g,m,col,gr,sub)}return this}
 mesh(map,o){const g=new T.BufferGeometry(),f=(a,n)=>new T.Float32BufferAttribute(a,n);g.setAttribute('position',f(this.p,3));g.setAttribute('normal',f(this.n,3));g.setAttribute('color',f(this.c,3));g.setAttribute('aid',f(this.i,2));g.setAttribute('uv',f(this.u,2));return new T.Mesh(g,mat(map,o))}}
export function tex(w,h,fn,rep){const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d');fn(x,w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.NoColorSpace;t.anisotropy=8;t.wrapS=t.wrapT=rep?T.RepeatWrapping:T.ClampToEdgeWrapping;return t}
export const wl=(x,x0,y0,x1,y1,w=2,col=INK)=>{x.strokeStyle=col;x.lineWidth=w;x.lineCap='round';x.beginPath();x.moveTo(x0,y0);const n=Math.max(2,Math.hypot(x1-x0,y1-y0)/50|0);for(let i=1;i<=n;i++)x.lineTo(x0+(x1-x0)*i/n+(rnd()-.5)*1.6,y0+(y1-y0)*i/n+(rnd()-.5)*1.6);x.stroke()};
export const wr=(x,a,b,w,h,f,lw=2)=>{if(f){x.fillStyle=f;x.fillRect(a,b,w,h)}if(lw){wl(x,a,b,a+w,b,lw);wl(x,a+w,b,a+w,b+h,lw);wl(x,a+w,b+h,a,b+h,lw);wl(x,a,b+h,a,b,lw)}};
