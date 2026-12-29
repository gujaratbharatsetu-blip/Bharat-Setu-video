import * as T from './three.module.js';import{post}from'./post.js';import{V,ss,lerp,rng,env,chars,box,rbox,cyl,merge,ctex}from'./set.js';import*as X from'./text.js';import{world,bike,melon,thread,saw,shop,firki,kite,MT}from'./world.js';
const J=async u=>(await fetch(u)).json();X.setCaps(await J('caps.json'));const WD=await J('words.json'),w=i=>WD[i][1];
const RW=+(new URLSearchParams(location.search).get('w')||810),RH=Math.round(RW*16/9);
const R=new T.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});R.setSize(RW,RH,false);R.toneMapping=T.NoToneMapping;R.shadowMap.enabled=true;R.shadowMap.type=T.PCFShadowMap;R.shadowMap.autoUpdate=false;
const{rt,b1,b2,b3,b4,mB,mP,pass,blur}=post(R,RW,RH);
await document.fonts.load('800 100px An','ભારત');await document.fonts.load('800 100px An','A1');await document.fonts.load('800 100px Al','A1');
const sc=new T.Scene(),cam=new T.PerspectiveCamera(45,9/16,.03,420);sc.environment=env(R);sc.environmentIntensity=.6;
const sky=await new T.TextureLoader().loadAsync('sky.jpg');sky.colorSpace=T.SRGBColorSpace;
const A=world(sky);sc.add(A.w);const fog=new T.Fog(0xdfe9ef,45,190);
const BK=bike();sc.add(BK.g);const C=await chars();for(const k of[C.t,C.b,C.k])sc.add(k.r);
const dark=ctex(16,512,(x,a,h)=>{const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#0a1424');g.addColorStop(.55,'#1d3557');g.addColorStop(1,'#0b1524');x.fillStyle=g;x.fillRect(0,0,a,h)});
const key=new T.DirectionalLight(0xffecd0,3.1);sc.add(key,key.target);key.castShadow=true;key.shadow.mapSize.set(2560,2560);key.shadow.bias=-.0005;key.shadow.normalBias=.025;
const fill=new T.PointLight(0xfff0dc,3,9,1.5),rim=new T.PointLight(0x5aa8ff,0,30,1.4);sc.add(fill,rim);const hemi=new T.HemisphereLight(0xbcd8ff,0x8a6a48,1.0);sc.add(hemi);
// kite string: one thin polyline tube
const NP=64,NQ=6,sg=new T.BufferGeometry();{const I=[];for(let p=0;p<NP-1;p++)for(let q=0;q<NQ;q++){const a=p*NQ+q,b=p*NQ+(q+1)%NQ;I.push(a,b,b+NQ,a,b+NQ,a+NQ)}sg.setIndex(I);sg.setAttribute('position',new T.BufferAttribute(new Float32Array(NP*NQ*3),3));sg.setAttribute('normal',new T.BufferAttribute(new Float32Array(NP*NQ*3),3))}
const sm=new T.MeshStandardMaterial({color:0xff2f86,roughness:.35,emissive:0xff2f86,emissiveIntensity:.35}),str=new T.Mesh(sg,sm);str.frustumCulled=false;str.castShadow=true;sc.add(str);
function setStr(P,r,o9){const cu=new T.CatmullRomCurve3(P,false,'catmullrom',.08),p=sg.attributes.position.array,n=sg.attributes.normal.array;let a=0;const pts=o9?cu.getPoints(NP-1):cu.getSpacedPoints(NP-1);for(let i=0;i<NP;i++){const d=pts[Math.min(NP-1,i+1)].clone().sub(pts[Math.max(0,i-1)]).normalize(),u=new T.Vector3(0,1,0).cross(d).normalize(),v=d.clone().cross(u);for(let q=0;q<NQ;q++){const e=q*Math.PI*2/NQ,x=u.clone().multiplyScalar(Math.cos(e)).addScaledVector(v,Math.sin(e));p[a]=pts[i].x+x.x*r;p[a+1]=pts[i].y+x.y*r;p[a+2]=pts[i].z+x.z*r;n[a]=x.x;n[a+1]=x.y;n[a+2]=x.z;a+=3}}sg.attributes.position.needsUpdate=sg.attributes.normal.needsUpdate=true}
// studio sets
const st=new T.Group();sc.add(st);const TH=thread();st.add(TH);const SW=saw();st.add(SW);const ML=melon();for(const m of ML)st.add(m);const FK=[firki('#ffe9c4'),firki('#39ff6a')];for(const f of FK)st.add(f);const SH=shop();sc.add(SH);
const fl=new T.Mesh(new T.CircleGeometry(14,64).rotateX(-Math.PI/2),new T.MeshStandardMaterial({color:0x24405f,roughness:.35,metalness:.2}));fl.receiveShadow=true;st.add(fl);
const HK=kite('#e2231a','#ffd21f',.9);sc.add(HK);
const E=u=>{u=Math.min(1,Math.max(0,u));return u*u*(3-2*u)},h1=(a,b)=>{const s=Math.sin(a*12.9898+b*78.233)*43758.5453;return s-Math.floor(s)};
const look=(p,q,f)=>{cam.fov=f;cam.position.copy(p);cam.lookAt(q)};
const V0=13,NY=1.35; // string height at the neck
const sL=(z,mid,k=1)=>{const m=mid||[V(-.4,NY,z),V(0,NY,z),V(.4,NY,z)];return[V(-9,2.6,z+.5*k),V(-4,1.72,z+.15*k),...m,V(4,1.22,z-.1*k),V(9,1.5,z+.2*k)]};
const hit=w(13)+.12;
const S=[
[0,t=>{const u=t/3.48;look(V(lerp(1.9,.95,E(u)),lerp(1.15,1.5,E(u)),lerp(4.4,2.75,E(u))),V(lerp(.1,0,u),lerp(1.25,1.38,u),0),42);return{v:V0,h:'tK0',off:V0*t}}],
[w(9)-.05,t=>{const l=t-w(9)+.05,T1=hit-w(9)+.05,z=.015+Math.max(0,(T1-l))*5.2;const f=ss(T1-.5,T1,l);look(V(lerp(-.9,-1.25,l/1.9),lerp(1.80,1.36,E(l/1.4)),lerp(-1.6,1.05,E(l/T1))),V(lerp(.1,0,l),1.40,lerp(3,.0,E(l/T1))),lerp(50,36,E(l/T1)));return{v:l<T1?V0*.4:0,h:l<T1?'tK0':'tK1',off:45+V0*.4*Math.min(l,T1),s:z,r:l<T1?.008:.0045,flash:l>T1&&l<T1+.10?.8:0,hot:l>T1?1:0}}],
[w(14)-.05,t=>{const l=t-w(14)+.05;look(V(.12+.02*Math.sin(l*40)*Math.exp(-l*5),1.55,lerp(1.75,1.35,l/.85)),V(0,1.52,0),38);return{v:0,h:'tK1',off:51,s:.015,r:.0035,hot:1}}],
[w(16)-.05,t=>{const l=t-w(16)+.05;look(V(lerp(-.75,-.45,l/1.1),1.27,1.25),V(0,1.39,.03),lerp(33,26,l/1.1));return{v:0,h:'tK1',off:51,s:.015,r:.0035,hot:1}}],
[w(18)-.05,t=>{const l=t-w(18)+.05,a=lerp(1.35,.35,E(l/3.1));look(V(Math.sin(a)*3.1,1.6,Math.cos(a)*3.1),V(0,1.22,.05),42);return{v:0,h:'tK2',off:51,s:.015,r:.006,hot:1}}],
[w(26)-.05,t=>{const l=t-w(26)+.05,u=l/2.15;look(V(lerp(2.6,.6,E(u)),lerp(3.2,8.5,E(u)),lerp(-5.5,-11,E(u))),V(0,lerp(2.2,9.2,E(u)),lerp(4,16,u)),56);return{v:V0*.7,h:'tK0',off:51+9*l,s:null,wide:1}}],
[w(30)-.05,t=>{const l=t-w(30)+.05,u=E(l/4.6);look(V(lerp(2.6,.35,u),lerp(.9,.35,u),lerp(5.2,3.3,u)),V(lerp(.4,0,u),0,0),40);const sw=E((t-w(36)+.1)/.35)*(1-E((t-w(38)+.05)/.3));return{set:'thread',sw}}],
[w(38)-.05,t=>{const l=t-w(38)+.05,u=l/2.4;look(V(lerp(-.7,.7,u),.55,lerp(2.5,2.0,u)),V(lerp(-.45,.45,u),.1,.1),38);return{set:'thread',sw:0,rot:l*.5}}],
[w(43)-.05,t=>{const l=t-w(43)+.05,u=l/4.2;look(V(lerp(-3.9,-3.3,u),lerp(.75,1.25,E(u)),lerp(1.5,-.6,E(u))),V(0,1.05,lerp(.1,.5,u)),44);const v=lerp(4,20,E(l/1.4));return{v,h:'tK0',off:120+ (l<1.4?4*l+ (v-4)*l*.45:12+20*(l-1.4)),s:Math.max(2.4,26-l*5.6),r:.012,spd:lerp(10,60,E(l/1.5))}}],
[w(54)-.05,t=>{const l=t-w(54)+.05,u=l/2.45;look(V(lerp(3.4,1.6,E(u)),lerp(2.8,2.1,E(u)),lerp(4.6,3.7,E(u))),V(0,1.05,0),42);return{set:'melon',cut:0,press:E(l/1.2),line:1}}],
[w(60)-.05,t=>{const l=t-w(60)+.05,p=t>w(64)?.02*Math.sin(t*45)*Math.exp(-(t-w(64))*1.5):0;look(V(lerp(-.6,.2,l/2.8),lerp(.6,.35,l/2.8),lerp(3.6,2.5,E(l/2.8))),V(0,p,0),42);return{set:'thread',sw:0,ny:1,rot:p*3,py:p}}],
[w(67)-.05,t=>{const l=t-w(67)+.05,k=E((t-w(68))/.55);look(V(lerp(.9,.2,l/1.3),1.9,5.0),V(0,1.05,0),42);return{set:'melon',cut:k,press:1,line:1,flash:t>w(68)+.02&&t<w(68)+.09?.45:0}}],
[w(70)-.05,t=>{const l=t-w(70)+.05,u=l/5.25;look(V(lerp(1.0,-.5,E(u)),lerp(1.7,1.35,u),lerp(5.4,4.6,E(u))),V(0,.95,0),42);return{set:'firki'}}],
[w(83)-.05,t=>{const l=t-w(83)+.05;look(V(.25,1.55,lerp(3.0,2.6,l/1.4)),V(.20,1.42,0),46);return{v:0,h:'tK2',off:51,bapa:1,s:null}}],
[w(87)-.05,t=>{const l=t-w(87)+.05,u=l/2.3,d=E((t-w(89))/.45);look(V(lerp(1.5,.9,E(u)),lerp(1.7,1.65,u),lerp(3.0,2.55,E(u))),V(0,1.45,.15),42);return{v:0,h:'tK0',off:51,rod:lerp(1.6,0,d)+.05*Math.exp(-Math.max(0,t-w(89)-.45)*9)*Math.sin((t-w(89))*40),flash:0,s:null}}],
[w(93)-.05,t=>{const l=t-w(93)+.05,T1=w(96)-w(93)+.10,z=.545+Math.max(0,T1-l)*7;const c=l>=T1;look(V(lerp(-2.3,-2.0,E(l/T1)),1.55,lerp(1.7,1.15,E(l/2.8))),V(0,1.40,lerp(.5,.28,l/2.8)),36);const y=NY+.03;return{v:c?V0*.35:V0*.55,h:'tK0',off:60+V0*.55*Math.min(l,T1)+V0*.35*Math.max(0,l-T1),rod:0,sp:c?[V(-5,1.45,9),V(-1.15,1.40,2.1),V(-.43,y,.555),V(-.36,y,.545),V(0,y,.545),V(.36,y,.545),V(.43,y,.555),V(1.6,1.36,2.1),V(6,1.4,9)]:null,s:c?null:z,r:.005,ok:c?1:0,flash:c&&l<T1+.06?.3:0}}],
[w(99)-.05,t=>{const l=t-w(99)+.05;look(V(lerp(.75,.35,l/1.75),1.5,lerp(1.75,1.35,E(l/1.7))),V(0,1.45,0),38);return{v:V0*.3,h:'tK0',off:20+V0*.3*l,rod:0,scf:E((t-w(100))/.35)}}],
[w(103)-.05,t=>{const l=t-w(103)+.05;look(V(lerp(-2.9,-2.4,l/1.5),1.25,lerp(2.2,1.9,l/1.5)),V(0,1.12,.1),42);const v=lerp(17,8,E(l/1.1));return{v,h:'tK0',off:80+v*l,rod:0,scf:1,spd:lerp(60,30,E(l/1.1))}}],
[w(106)-.05,t=>{const l=t-w(106)+.05;look(V(lerp(.9,.55,l/2.1),1.5,lerp(2.9,2.35,E(l/2))),V(0,1.33,.1),42);return{v:0,h:'tK2',off:51,rod:0,scf:1,kid:1}}],
[w(111)-.05,t=>{const l=t-w(111)+.05,u=l/4;look(V(lerp(-1.4,.7,E(u)),lerp(1.7,1.95,u),lerp(8.2,6.9,E(u))),V(0,2.75,0),46);return{shop:1,off:51}}],
[w(120)-.05,t=>{const l=t-w(120)+.05,u=l/3.6;look(V(lerp(.9,.2,E(u)),1.75,lerp(4.6,3.7,E(u))),V(lerp(.2,0,u),1.66,0),42);return{shop:1,off:51,ask:1}}],
[w(129)-.05,t=>{const l=t-w(129)+.05,u=l/3.5;look(V(lerp(-.4,.1,u),1.6,lerp(3.3,2.6,E(u))),V(0,1.52,0),44);return{duo:1,off:33}}],
[57.25,null],[62.7]];
let CB=null;
function setup(i,t){const o=S[i][1](t);const stu=!!o.set;A.w.visible=!stu;st.visible=stu;sc.background=stu?dark:null;sc.fog=stu?null:fog;const ride=!stu&&!o.shop&&!o.duo;
 BK.g.visible=ride;BK.rod.visible=o.rod!=null;BK.rod.position.y=o.rod||0;const off=o.off||0;if(!stu)A.upd(t,off);for(const k of BK.wheels)k.rotation.x=off/.318;
 const bob=o.v?.008*Math.sin(t*17)+.005*Math.sin(t*29):0;BK.g.position.y=bob;BK.g.rotation.z=o.v?.012*Math.sin(t*2.1):0;
 C.t.r.visible=ride||!!o.duo;C.t.sf.visible=!!o.scf||false;C.b.r.visible=!!(o.bapa||o.ask||o.duo);C.k.r.visible=!!o.kid;SH.visible=!!o.shop;HK.visible=!!o.duo;
 const br=Math.sin(t*2.6);if(ride){C.t.set(o.h,'tS');C.t.r.position.set(0,1.60+bob*1.3,-.05);C.t.r.rotation.set(0,0,o.v?.012*Math.sin(t*2.1):0);C.t.hd.rotation.set((o.hot?-.10:0)+.03*br+(o.v?.012*Math.sin(t*13):0),.09*Math.sin(t*1.3),.03*Math.sin(t*1.9))}
 if(o.scf!=null)C.t.sf.scale.setScalar(lerp(1.5,1,o.scf));C.t.sf.position.y=o.scf!=null?lerp(-1.2,0,o.scf):0;
 if(o.duo){C.t.set('tH0','tB0');C.t.r.position.set(-.40,1.53,0);C.t.r.rotation.set(0,.2,0);C.t.hd.rotation.set(.03*br,.10*Math.sin(t*1.3),.05*Math.sin(t*1.9));HK.position.set(-.03,1.42,.36);HK.rotation.set(-.1,-.15,.12*Math.sin(t*2)+.1);HK.scale.setScalar(.55)}
 if(C.b.r.visible){const talk=Math.sin(t*15)>.1&&o.ask;C.b.set(o.bapa||talk?'bH1':'bH0','bB2');C.b.r.position.set(o.bapa?.56:o.duo?.42:.0,1.53,o.bapa?.55:o.ask?1.35:0);C.b.r.rotation.set(0,o.bapa?-.35:o.duo?-.22:.05,0);C.b.hd.rotation.set(.04*Math.sin(t*6),.08*Math.sin(t*1.4),.05*Math.sin(t*2.2))}
 if(o.kid){C.k.set('kH0','tS');C.k.r.scale.setScalar(.205*.62);C.k.r.position.set(0,1.43+bob,.20);C.k.hd.rotation.set(.04*br,.15*Math.sin(t*1.7),.06*Math.sin(t*2.2))}
 SH.position.set(0,0,-1.2);SH.rotation.y=0;
 str.visible=(o.s!=null||!!o.sp)&&ride;if(str.visible){const vb=o.hot?.0025*Math.sin(t*90):0;setStr(o.sp||sL(o.s),o.r||.005,!!o.sp);str.position.y=vb}sm.emissiveIntensity=o.hot?1.6+.8*Math.sin(t*22):.45;sm.color.set(o.hot?0xff1a2a:0xff2f86);sm.emissive.set(o.hot?0xff1010:0xff2f86);
 if(stu){TH.visible=o.set=='thread';SW.visible=o.sw>.01;FK.forEach(f=>f.visible=o.set=='firki');ML.forEach(m=>m.visible=o.set=='melon');fl.visible=o.set!='thread';
  if(TH.visible){TH.rotation.x=(o.rot||0)+t*.12;TH.position.y=(o.py||0)+(o.sw||0)*.52;TH.children.forEach((m,k)=>{if(k<4)m.material.color.set(o.ny?0x2bff6a:0xe4386f)});SW.position.set(0,lerp(-3,-.52,o.sw||0),.0)}
  if(o.set=='firki'){FK[0].position.set(-.62,.45,0);FK[1].position.set(.62,.45,0);FK[0].rotation.set(0,.75,0);FK[1].rotation.set(0,-.75,0);FK.forEach(f=>f.children.forEach(c=>c.rotation.x=t*.9));FK.forEach(f=>f.scale.setScalar(.78))}
  if(o.set=='melon'){const k=o.cut;ML.forEach((m,j)=>{const s=j?-1:1;m.scale.setScalar(.72);m.position.set(s*.0,.74+s*0,0);m.rotation.set(0,0,-Math.PI/2);m.rotation.order='YXZ';m.position.x=s*(k*.72);m.rotation.y=s*k*1.0;m.rotation.z=-Math.PI/2+(s>0?-1:1)*k*.32*-1;m.position.y=.74-.03*k});
   const y=lerp(2.3,1.462,o.press)-k*1.35;str.visible=true;const P=[V(0,y+.5,-5),V(0,y+.12,-1.2),V(0,y,-.35),V(0,y,0),V(0,y,.35),V(0,y+.12,1.2),V(0,y+.5,5)];setStr(P,.011);str.position.y=0;sm.color.set(0xff1a2a);sm.emissive.set(0xff1010);sm.emissiveIntensity=1.5}}
 const f=stu?V(0,.4,0):V(0,o.wide?2:1,o.wide?-6:.2),r=stu?(o.set=='thread'?3.4:2.6):o.wide?26:o.shop?5.2:3.4;key.target.position.copy(f);key.position.copy(f).add(stu?V(-4,7,6):V(-13,17,15));const c=key.shadow.camera;c.left=c.bottom=-r;c.right=c.top=r;c.near=1;c.far=70;c.updateProjectionMatrix();key.intensity=stu?2.6:3.0;hemi.intensity=stu?.5:.95;
 fill.position.copy(cam.position).add(V(-.3,.25,0));fill.intensity=stu?2:o.wide?0:2.0;rim.position.set(3,2.5,-3);rim.intensity=stu?26:0;sc.environmentIntensity=stu?.8:.55;
 cam.updateProjectionMatrix();cam.updateMatrixWorld();return o}
const cv=document.createElement('canvas');cv.width=1080;cv.height=1920;document.body.append(cv);const cx=cv.getContext('2d',{alpha:false});cx.imageSmoothingQuality='high';const logo=await createImageBitmap(await(await fetch('logo.png')).blob());
const pvm=new T.Matrix4(),cvm=new T.Matrix4();const{tx,big,chip,rr,pop,lead}=X,YL='#ffd21f',WH='#fff',RD='#ff5a48',GN='#5dff8a';
const HD=(t,a,b,k,s,col=YL,s2,z=126)=>big(cx,t,a,b,56,250,c=>{for(const q of[s,s2])if(q)while(c.font=`800 condensed ${z}px An`,c.measureText(q).width>690)z-=2;c.font='700 condensed 46px An';const q=c.measureText(k).width;chip(c,k,q/2+30,0,46,'#e0161f');tx(c,s,0,160,z,col,{sw:.16,al:'left'});if(s2)tx(c,s2,0,160+z*1.08,z,WH,{sw:.16,al:'left'})});
const scr=v=>{const p=v.clone().project(cam);return[(p.x+1)*540,(1-p.y)*960]};
const mark=(c,ok,x,y,s,k)=>{if(k<=0)return;const q=pop(k);c.save();c.translate(x,y);c.scale(q*s,q*s);c.shadowColor='rgba(0,0,0,.5)';c.shadowBlur=18;c.beginPath();c.arc(0,0,78,0,7);c.fillStyle=ok?'#16a34a':'#e0161f';c.fill();c.shadowColor='transparent';c.lineWidth=9;c.strokeStyle='#fff';c.stroke();c.lineWidth=20;c.lineCap='round';c.lineJoin='round';c.beginPath();if(ok){c.moveTo(-34,4);c.lineTo(-8,32);c.lineTo(38,-28)}else{c.moveTo(-30,-30);c.lineTo(30,30);c.moveTo(30,-30);c.lineTo(-30,30)}c.stroke();c.restore()};
const speed=(c,v,t)=>{c.save();c.translate(850,1180);rr(c,-170,-150,340,250,40,'rgba(12,20,34,.80)');const a0=Math.PI*1.0;c.lineWidth=22;c.lineCap='round';c.strokeStyle='rgba(255,255,255,.22)';c.beginPath();c.arc(0,20,112,a0,Math.PI*2);c.stroke();c.strokeStyle=v>45?'#ff4a3a':'#5dff8a';c.beginPath();c.arc(0,20,112,a0,a0+Math.PI*Math.min(1,v/80));c.stroke();tx(c,''+Math.round(v),0,30,104,WH,{st:null});tx(c,'કિમી/કલાક',0,82,38,YL,{st:null,w:700});c.restore()};
function overlay(t,i,o,l){const c=cx,L=S.length-2;if(i==L){X.end(c,l,logo);return}
 if(o.hot){const g=c.createRadialGradient(540,960,480,540,960,1150);g.addColorStop(0,'rgba(220,0,0,0)');g.addColorStop(1,`rgba(220,0,0,${.32+.18*Math.sin(t*14)})`);c.fillStyle=g;c.fillRect(0,0,1080,1920)}
 {const p=[[300,900],[780,1040],[320,1300],[760,820]][Math.floor(t/5)%4];c.globalAlpha=.32;tx(c,'ભારત સેતુ ન્યૂઝ',p[0],p[1],36,WH,{st:null,w:600});c.globalAlpha=1}
 c.save();c.shadowColor='rgba(0,0,0,.45)';c.shadowBlur=18;c.shadowOffsetY=4;c.drawImage(logo,794,176,240,184);c.restore();
 HD(t,.02,w(5)-.05,'તમે બાઇક પર','ખુલ્લો રસ્તો',WH);HD(t,w(5),w(9)-.05,'સામે તો','કશું જ નથી!');HD(t,w(9),hit,'ને અચાનક...','???',RD,null,150);HD(t,hit,w(14)-.05,'ગળા પર','કાપો!',RD,null,170);HD(t,w(14),w(16)-.05,'કાપો','કોણે માર્યો?',WH);HD(t,w(16),w(18)-.05,'કાપનાર','એક દોરી!',RD,null,150);
 HD(t,w(18),w(26)-.05,'આટલી પાતળી દોરી','ગળું કાપે',WH,'કેવી રીતે?');HD(t,w(26),w(30)-.05,'ચાલો સમજીએ','3D એનિમેશનથી');
 HD(t,w(30),w(33)-.05,'નજીકથી જુઓ','આ છે દોરી',WH);HD(t,w(33),w(38)-.05,'આ દોરી નથી','કરવત છે!',RD,null,150);HD(t,w(38),w(43)-.05,'ઉપર ચોંટ્યો છે','કાચનો ભૂકો');
 HD(t,w(43),w(47)-.05,'હવે ઉમેરો','બાઇકની ઝડપ',WH);HD(t,w(47),w(50)-.05,'દોરી તો','ઊભી છે...',WH);HD(t,w(50),w(54)-.05,'પણ','તમે દોડો છો!',RD);if(o.spd!=null)speed(c,o.spd,t);
 HD(t,w(54),w(60)-.05,'આખું જોર','એક પાતળી',WH,'લીટી પર!');
 HD(t,w(60),w(67)-.05,'નાયલોનની ચાઇનીઝ દોરી','જલદી તૂટે નહીં',GN);HD(t,w(67),w(70)-.05,'એટલે','ગળું કપાય!',RD);if(i==11){c.globalAlpha=.9;chip(c,'સમજવા માટે તરબૂચ',540,1370,42);c.globalAlpha=1}
 HD(t,w(70),w(73)-.05,'તો શું','સાદી દોરી',WH,'સલામત?');HD(t,w(73),w(74)-.05,'જવાબ','ના!',RD,null,190);HD(t,w(74),w(83)-.05,'પોલીસ કહે છે','સુતરાઉ પણ',WH,'જીવલેણ!');
 if(o.set=='firki'){const a=scr(V(-.62,1.0,0)),b=scr(V(.62,1.0,0)),a2=scr(V(-.62,-.05,.5)),b2=scr(V(.62,-.05,.5));chip(c,'સુતરાઉ',a2[0],a2[1]+10,46);chip(c,'ચાઇનીઝ',b2[0],b2[1]+10,46);mark(c,0,b[0],b[1]-20,1,(t-w(70)-.2)/.3);mark(c,0,a[0],a[1]-20,1,(t-w(73))/.3)}
 HD(t,w(83),w(87)-.05,'તો','બચવું કેવી રીતે?',WH);HD(t,w(87),w(93)-.05,'ઉપાય 1','વાળેલો સળિયો',GN);HD(t,w(93),w(97)-.05,'દોરી પહેલાં','સળિયાને અડે',GN);HD(t,w(97),w(99)-.05,'ગળાને','નહીં!',GN,null,160);if(o.ok)mark(c,1,860,1180,1.25,(t-w(96)-.1)/.3);
 HD(t,w(99),w(103)-.05,'ઉપાય 2','જાડો રૂમાલ',GN);HD(t,w(103),w(106)-.05,'ઉપાય 3','ઝડપ ધીમી',GN);HD(t,w(106),w(111)-.05,'બાળકને','આગળ ન બેસાડો!',RD);if(o.kid)mark(c,0,850,1160,1.5,(t-w(109))/.3);
 HD(t,w(111),w(117)-.05,'ચાઇનીઝ દોરી પર','પ્રતિબંધ છે',WH);HD(t,w(117),w(120)-.05,'પ્રતિબંધ ક્યારથી?','2009થી!',RD,null,170);
 if(o.shop&&t>w(115)&&t<w(120)-.05){const k=pop((t-w(115))/.2);c.save();c.translate(540,1120);c.rotate(-.15);c.scale(1.6-.6*k,1.6-.6*k);c.lineWidth=14;c.strokeStyle='#e0161f';c.fillStyle='rgba(255,255,255,.93)';c.beginPath();c.roundRect(-300,-110,600,205,26);c.fill();c.stroke();tx(c,'પ્રતિબંધિત',0,40,140,'#e0161f',{st:null,sh:0});c.restore()}
 HD(t,w(120),w(122)-.05,'જવાબ આપો','તો સાહેબ...',WH);HD(t,w(122),w(127)-.05,'આ દોરી','હજી વેચાય છે',WH);HD(t,w(127),w(129)-.05,'વેચાય છે','કોના',WH,'આશીર્વાદથી?',130);HD(t,w(129),w(133)-.05,'ચાઇનીઝ દોરી','તમારા ગામમાં',WH,'મળે છે?');HD(t,w(133),57.2,'કોમેન્ટમાં લખો','ગામનું નામ');
 c.globalAlpha=.75;tx(c,'સાંકેતિક 3D ગ્રાફિક્સ',46,1880,28,WH,{al:'left',st:null,w:500});c.globalAlpha=1;X.caps(c,t)}
function scene(i,t,mb){const P=mP.uniforms,o=setup(i,Math.max(S[i][0],t-1/30));pvm.multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse);const q=setup(i,t);cvm.multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse);P.iV.value.copy(cvm).invert();P.pV.value.copy(pvm);P.seed.value=t*30%97;P.flash.value=q.flash||0;P.bv.value.set(0,0,q.v?-(q.off-o.off):0);P.bx.value.set(.8,-.1,2.4,1.35);P.mb.value=mb;P.bl.value=q.set?.4:.22;P.ex.value=q.set?1.05:1.10;P.vig.value=.5;P.sat.value=1.2;
 R.shadowMap.needsUpdate=true;R.setRenderTarget(rt);R.setClearColor(0,1);R.clear();R.render(sc,cam);blur(rt,b1,b2,1.2,1.15);mB.uniforms.t.value=b1.texture;blur(b1,b3,b4,1.4,0);pass(mP,null);cx.drawImage(R.domElement,0,0,1080,1920);return q}
function draw(t){let i=S.length-2;while(i>0&&t<S[i][0]-1e-6)i--;const l=t-S[i][0];if(!S[i][1]){overlay(t,i,{},l);return}overlay(t,i,scene(i,t,.65),l)}
window.frame=t=>{draw(t);return cv.toDataURL('image/jpeg',.93)};
window.cover=()=>{const c=cx;let i=2;scene(i,S[2][0]+.6,0);let g=c.createLinearGradient(0,0,0,820);g.addColorStop(0,'rgba(10,14,30,.85)');g.addColorStop(1,'rgba(10,14,30,0)');c.fillStyle=g;c.fillRect(0,0,1080,820);c.drawImage(logo,790,150,250,192);const m=(s,x,y,z,col,al='left')=>{while(c.font=`800 condensed ${z}px An`,c.measureText(s).width>(al=='left'?700:980))z-=2;tx(c,s,x,y,z,col,{al,sw:.17})};m('પતંગની દોરી',56,330,160,WH);m('ગળું કેમ કાપે?',540,600,250,YL,'center');c.fillStyle='#e0161f';c.beginPath();c.roundRect(70,1480,940,190,40);c.fill();m('બાઇકવાળા ખાસ જુએ!',540,1618,120,WH,'center');return cv.toDataURL('image/jpeg',.94)};
window.raw=(t)=>{let i=S.length-2;while(i>0&&t<S[i][0])i--;scene(i,t,0);return cv.toDataURL('image/jpeg',.95)};window.ready=1;
