import * as T from './three.module.js';import{B,tex,wl,wr,rnd,INK}from'./kit.js';
const lp=(a,b,t)=>a.map((v,i)=>v+(b[i]-v)*t);
let OF=0;
function onFace(b,q,u0,v0,u1,v1,col,gr,sub){const P=(u,v)=>lp(lp(q[0],q[1],u),lp(q[3],q[2],u),v);const A=new T.Vector3(...q[0]),n=new T.Vector3(...q[1]).sub(A).cross(new T.Vector3(...q[3]).sub(A)).normalize().multiplyScalar(.015+.005*(OF++%24%12));const o=p=>[p[0]+n.x,p[1]+n.y,p[2]+n.z];b.quad(o(P(u0,v0)),o(P(u1,v0)),o(P(u1,v1)),o(P(u0,v1)),col,gr,sub)}
const frus=(z0,z1,w,y0,Z0,Z1,W,y1)=>{const a=[[-w,y0,z0],[w,y0,z0],[w,y0,z1],[-w,y0,z1]],c=[[-W,y1,Z0],[W,y1,Z0],[W,y1,Z1],[-W,y1,Z1]];return{F:[a[3],a[2],c[2],c[3]],Bk:[a[1],a[0],c[0],c[1]],R:[a[2],a[1],c[1],c[2]],L:[a[0],a[3],c[3],c[0]],T:[c[3],c[2],c[1],c[0]]}};
const wheel=(b,x,y,z,r,w=.24)=>{b.cyl(x,y,z,r,r,w,'#2b2833',1,1,'x',22);b.cyl(x+Math.sign(x)*.01,y,z,r*.55,r*.55,w,'#c9c6cf',1,2,'x',16)};
const sh=(b,w,l)=>{};
export function car(col,taxi){OF=0;const b=new B();const s=new T.Shape();s.moveTo(-1.95,.34);s.lineTo(-2.03,.62);s.quadraticCurveTo(-2.05,.93,-1.85,.95);s.lineTo(-1.2,.99);s.lineTo(.85,.97);s.quadraticCurveTo(1.7,.9,1.95,.74);s.quadraticCurveTo(2.08,.55,2.0,.34);s.lineTo(-1.95,.34);
 const g=new T.ExtrudeGeometry(s,{depth:1.5,bevelEnabled:true,bevelSize:.07,bevelThickness:.1,bevelSegments:2,curveSegments:5});g.applyMatrix4(new T.Matrix4().set(0,0,1,-.75,0,1,0,0,1,0,0,0,0,0,0,1));b.geo(g,null,col,0,0);
 const f=frus(-1.6,.98,.79,.95,-1.05,.25,.6,1.46);for(const k of Object.values(f))b.quad(...k,k==f.T?(taxi||col):(taxi?'#2d2a38':col),0,0);const W='#2f3f63';
 onFace(b,f.F,.08,.12,.92,.9,W,0,3);onFace(b,f.Bk,.1,.18,.9,.88,W,0,3);for(const k of[f.L,f.R]){const r=k==f.R;onFace(b,k,r?.13:.08,.14,.47,.86,W,0,3);onFace(b,k,.53,.14,r?.92:.87,.86,W,0,4)}
 onFace(b,f.F,.16,.2,.26,.85,'#6d83ab',0,3);
 for(const x of[-.6,.6]){b.box(x,.7,2.0,.34,.15,.14,'#fbf3d2',0,5);b.box(x,.74,-2.0,.36,.17,.12,'#e2524a',0,5);wheel(b,x*1.3,.32,1.22,.32);wheel(b,x*1.3,.32,-1.22,.32)}
 b.box(0,.47,2.06,.62,.14,.05,'#f6f4ee',0,6);b.box(0,.5,-2.04,.6,.14,.05,'#f6f4ee',0,6);b.box(0,.62,2.05,.7,.09,.05,'#3a3644',0,7);b.box(0,.38,2.02,1.6,.13,.14,'#55505f',0,8);b.box(0,.38,-1.98,1.6,.13,.14,'#55505f',0,8);
 for(const x of[-.93,.93]){b.box(x,1.05,.72,.16,.13,.1,col,0,9);for(const z of[-.35,.62])b.box(x*.925,.68,z,.02,.5,.02,INK,0,0);b.box(x*.925,.82,-.22,.03,.04,.2,INK,0,0)}return b}
export function auto(){OF=0;const b=new B(),Y='#f2bf3f',Gn='#4f9a67';
 b.prismX([[-1.25,.35],[-1.3,1.0],[.35,1.0],[.45,.62],[.95,.62],[1.15,1.0],[1.3,.85],[1.32,.45],[1.2,.33]],-.66,.66,Gn,0,0);
 const f=frus(-1.28,.98,.66,1.0,-1.15,.62,.6,1.78);b.quad(...f.Bk,Y,0,1);b.quad(...f.F,Gn,0,1);b.prismX([[-1.2,1.74],[-1.1,1.86],[.5,1.88],[.72,1.76]],-.64,.64,Y,0,2);onFace(b,f.F,.1,.22,.9,.93,'#3a4c74',0,3);onFace(b,f.F,.17,.3,.27,.88,'#7d92b8',0,3);onFace(b,f.Bk,.25,.42,.75,.8,'#3a4c74',0,3);
 for(const k of[f.L,f.R]){const r=k==f.R;onFace(b,k,0,0,1,1,'#2b2738',0,4);onFace(b,k,r?.0:.92,0,r?.08:1,1,Gn,0,5);onFace(b,k,r?.62:0,0,r?1:.38,1,Y,0,5)}
 b.box(0,.9,-.55,1.1,.5,.2,'#7a4a3c',0,6);b.box(0,.72,1.33,.24,.22,.08,'#fbf3d2',0,7);b.box(0,.62,-1.3,.5,.14,.05,'#f6f4ee',0,7);for(const x of[-.5,.5])b.box(x,.72,-1.3,.14,.14,.06,'#e2524a',0,8);
 wheel(b,.6,.27,-.8,.27,.18);wheel(b,-.6,.27,-.8,.27,.18);b.cyl(0,.27,1.0,.27,.27,.16,'#2b2833',1,1,'x');b.box(0,.5,1.02,.26,.1,.6,Y,1,2);return b}
export function truck(){const b=new B(),C='#4f7fb5',O='#e9a23b';
 b.box(0,1.45,2.55,2.2,1.7,1.5,C,0,0);b.box(0,2.42,2.5,2.3,.3,1.7,O,0,1);for(let i=0;i<8;i++)b.box(-1+i*.286,2.42,3.36,.14,.16,.03,i%2?'#d9493f':'#f7f1de',0,2);
 b.quad([-.98,1.6,3.32],[-.05,1.6,3.32],[-.05,2.2,3.32],[-.98,2.2,3.32],'#2f3f63',0,3);b.quad([.05,1.6,3.32],[.98,1.6,3.32],[.98,2.2,3.32],[.05,2.2,3.32],'#2f3f63',0,3);b.box(0,1.12,3.33,1.2,.46,.06,'#e8e3da',0,4);for(let i=0;i<4;i++)b.box(0,.98+i*.1,3.37,1.1,.03,.03,INK,0,4);
 for(const x of[-.85,.85]){b.cyl(x,1.05,3.34,.16,.16,.08,'#fbf3d2',0,5,'z');b.box(x*1.3,1.85,2.7,.03,.6,.8,'#2f3f63',0,3)}b.box(0,.7,3.36,2.3,.24,.2,O,0,6);b.box(0,.48,3.4,.7,.16,.05,'#f6f4ee',0,7);
 b.box(0,.82,-.6,1.9,.2,5,'#3a3644',0,8);b.box(0,2.0,-.75,2.35,2.2,4.9,'#efe6d6',2,0);for(let i=0;i<9;i++)for(const x of[-1.19,1.19])b.box(x,2,-2.9+i*.54,.05,2.2,.05,'#d8ccba',2,1);
 for(const[x,z]of[[-1,2.4],[1,2.4],[-1,-1.6],[1,-1.6],[-1,-2.6],[1,-2.6]])wheel(b,x,.48,z,.48,.32);return b}
export function busT(){return tex(1024,384,(x,w,h)=>{x.fillStyle='#f3ead6';x.fillRect(0,0,w,h);x.fillStyle='#d9534a';x.fillRect(0,235,w,60);x.fillStyle='#e9a23b';x.fillRect(0,295,w,16);for(let i=0;i<8;i++){wr(x,24+i*124,70,104,130,'#33456b',5);x.fillStyle='#7d92b8';x.beginPath();x.moveTo(44+i*124,190);x.lineTo(74+i*124,80);x.lineTo(92+i*124,80);x.lineTo(62+i*124,190);x.fill();wl(x,24+i*124,134,128+i*124,134,4)}wl(x,0,235,w,235,4);wl(x,0,311,w,311,4);x.fillStyle='#fff';x.font='800 46px An';x.textAlign='center';x.fillText('ભારત સેતુ એક્સપ્રેસ',w/2,281)})}
export function bus(){const b=new B(),C='#f3ead6';b.box(0,1.75,0,2.4,2.5,9,C,0,0);b.box(0,3.05,0,2.2,.14,8.6,'#fff7e6',0,1);b.box(0,1.95,4.52,2.1,1.2,.04,'#33456b',0,2);b.box(0,2.78,4.52,1.6,.3,.05,'#2b2833',0,3);b.box(0,.95,4.52,2.4,.4,.05,'#d9534a',0,4);b.box(0,2.0,-4.52,1.9,.9,.04,'#33456b',0,2);b.box(0,1.1,-4.52,2.4,.5,.04,'#d9534a',0,4);for(const x of[-.95,.95]){b.box(x,.95,4.56,.3,.2,.05,'#fbf3d2',0,5);for(const z of[-2.7,2.8])wheel(b,x*1.1,.5,z,.5,.3)}
 const s=new B();s.quad([1.215,.5,4.5],[1.215,.5,-4.5],[1.215,3,-4.5],[1.215,3,4.5],'#ffffff',0,0);s.quad([-1.215,.5,-4.5],[-1.215,.5,4.5],[-1.215,3,4.5],[-1.215,3,-4.5],'#ffffff',0,0);return[b,s]}
