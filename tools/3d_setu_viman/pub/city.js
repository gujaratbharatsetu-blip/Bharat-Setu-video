import * as T from './three.module.js';import{B,tex,wl,wr,rnd,INK,nid}from'./kit.js';
const pick=a=>a[rnd()*a.length|0];
export function city(S,o={}){const Z0=o.z0??-17,med=o.med??1;
 // road
 const road=tex(1024,1024,(x,w,h)=>{x.fillStyle='#a9a3b4';x.fillRect(0,0,w,h);for(let i=0;i<9;i++){x.fillStyle=i%2?'rgba(120,112,140,.10)':'rgba(255,250,255,.10)';x.fillRect(rnd()*w,0,40+rnd()*60,h)}for(let i=0;i<34;i++){x.fillStyle='rgba(90,84,110,'+(.08+rnd()*.16)+')';x.beginPath();x.ellipse(rnd()*w,60+rnd()*(h-120),6+rnd()*20,8+rnd()*28,0,0,7);x.fill()}
  for(const[a,b,c,d]of[[180,150,130,190],[700,560,150,120],[330,740,110,170]])wr(x,a,b,c,d,'#9a93a8',2.5);
  for(let i=0;i<7;i++){let a=rnd()*w,b=60+rnd()*(h-200);for(let k=0;k<5;k++){const c=a+(rnd()-.5)*40,d=b+rnd()*30;wl(x,a,b,c,d,2,'#6d667c');a=c;b=d}}
  for(let i=0;i<160;i++){x.fillStyle='rgba(60,54,78,.35)';x.fillRect(rnd()*w,rnd()*h,3,3)}
  x.fillStyle='#f4f1f2';for(const a of[290,734]){x.fillRect(a-7,40,14,190);x.fillRect(a-7,552,14,190)}x.fillRect(30,0,11,h);x.fillRect(983,0,11,h);x.fillStyle='#f0c23c';if(med){x.fillRect(402,0,11,h);x.fillRect(611,0,11,h)}else{x.fillRect(498,0,10,h);x.fillRect(518,0,10,h)}
  x.fillStyle='#a9a3b4';for(let i=0;i<60;i++)x.fillRect(pick([28,285,400,609,729,981])+rnd()*14,rnd()*h,3+rnd()*7,3+rnd()*9);
  x.fillStyle='#8f889d';x.beginPath();x.ellipse(560,300,30,30,0,0,7);x.fill();x.strokeStyle=INK;x.lineWidth=2.5;x.stroke();x.beginPath();x.arc(560,300,22,0,7);x.stroke()},1);
 const brick=tex(512,512,(x,w,h)=>{x.fillStyle='#d5cbc6';x.fillRect(0,0,w,h);for(let r=0;r<8;r++)for(let c=-1;c<5;c++){const a=c*128+(r%2)*64,b=r*64;x.fillStyle=pick(['#dcd2cb','#cfc5c2','#d9cdc4','#c9bfbe','#e0d6cd']);x.fillRect(a+1,b+1,126,62);x.strokeStyle='rgba(70,60,78,.6)';x.lineWidth=2.4;x.strokeRect(a,b,128,64)}},1);
 const pl=(x0,x1,z0,z1,y,t,rx,rz,g,col='#fff')=>{const b=new B();b.quad([x0,y,z1],[x1,y,z1],[x1,y,z0],[x0,y,z0],col,g);for(let i=0;i<b.u.length;i+=2){b.u[i]*=(x1-x0)/rx;b.u[i+1]*=(z1-z0)/rz}const m=b.mesh(t);S.add(m)};
 pl(-8,8,-160,100,0,road,16,16,1);pl(-15,-8.3,-160,100,.18,brick,3.2,3.2,2);pl(8.3,15,-160,100,.18,brick,3.2,3.2,2);pl(-200,-15,-160,100,.12,null,1,1,3,'#cfd9ae');pl(15,200,-160,100,.12,null,1,1,3,'#cfd9ae');
 const b=new B();for(const s of[-1,1])for(let z=-150;z<96;z+=1)b.box(s*8.15,.12,z+.5,.3,.26,1,(z&1)?'#f2eff0':'#2f2b38',4,z&1);
 // median
 if(med)for(let z=-120;z<40;z+=1)for(const s of[-1,1])b.box(s*1.45,.14,z+.5,.22,.3,1,(z&1)?'#f2c640':'#2f2b38',5,z&1);if(med)b.box(0,.12,-40,2.7,.22,160,'#b9cf95',6,0);
 for(let i=0;i<70;i++){const x=(rnd()<.5?-1:1)*(15.6+rnd()*20),z=-14+rnd()*40;for(let k=-1;k<2;k++)b.geo(new T.ConeGeometry(.04,.5,3),new T.Matrix4().makeRotationZ(-k*.5).setPosition(x+k*.12,.3,z),'#8ea873',7,0)}
 for(let i=0;i<26;i++){const z=-9-i*4.2,g=nid();if(med&&i%2)b.geo(new T.IcosahedronGeometry(.62,2),new T.Matrix4().makeScale(1,.85,1.1).setPosition(0,.6,z),'#86b07b',g,0)}
 // street lights
 for(const s of[-1,1])for(let z=Z0+3;z>-150;z-=13){const g=nid();b.cyl(s*9,3.4,z,.1,.07,6.8,'#4a4556',g,0,'y',10);b.box(s*8.1,6.85,z,1.9,.1,.12,'#4a4556',g,0);b.box(s*7.1,6.8,z,.8,.12,.28,'#f3ecd8',g,1)}
 // trees
 const tree=(x,z,k)=>{const g=nid();b.cyl(x,1.3*k,z,.22*k,.14*k,2.6*k,'#8d6a55',g,0,'y',9);for(const[a,d]of[[-.7,.5],[.7,-.5]])b.geo(new T.CylinderGeometry(.07*k,.1*k,1.5*k,7),new T.Matrix4().makeRotationZ(-a*.9).setPosition(x+a*.6*k,2.9*k,z),'#8d6a55',g,0);const c=pick([['#7fae78','#8dbb82','#6f9f6c'],['#8bb57a','#9bc488','#79a56d']]);let q=1;for(const[u,v,w,r]of[[0,4.3,0,1.35],[-1.15,3.8,.2,1.05],[1.15,3.9,-.1,1.1],[.35,3.6,.95,1],[-.4,4.9,.1,.95]])b.geo(new T.IcosahedronGeometry(r*k,3),new T.Matrix4().makeScale(1,.88,1).setPosition(x+u*k,v*k,z+w*k),c[q%3],g+q++,0)};
 for(const s of[-1,1])for(let z=Z0;z>-150;z-=7.4)tree(s*(11.4+rnd()*.5),z+rnd(),.95+rnd()*.25);if(med){tree(-17.5,-7.5,1.15);tree(18.5,-7,1.2);tree(-23,8,1.1);tree(24,-8,1.1)}
 // chai stall & people-free props
 {const g=nid();b.box(-12.4,.75,-9,2.2,1.1,1.1,'#5b8fb0',g,0);b.box(-12.4,1.36,-9,2.4,.1,1.3,'#e8ddc9',g,1);for(const a of[-1.1,1.1])b.box(-12.4+a,1.7,-9.5,.07,2.3,.07,'#4a4556',g,2);b.quad([-13.8,2.35,-8],[-11,2.35,-8],[-11,2.9,-9.8],[-13.8,2.9,-9.8],'#e8784f',g,3);b.cyl(-12.9,1.6,-9,.17,.2,.32,'#c9c6cf',g,4);b.cyl(-12.1,1.55,-9,.12,.12,.22,'#d9534a',g,5)}
 S.add(b.mesh());
 // buildings
 const pal=[['#f1dfa4','#fbf0c8'],['#a9d3bd','#d8ecdf'],['#c7b9dd','#e6ddf0'],['#f0bfa6','#fbe0d1'],['#b4cde4','#dfebf5'],['#f3e6cf','#fffaf0'],['#e8c987','#f7e6bd']];
 const signs=['ચા નાસ્તો','કરિયાણા','મોબાઇલ','દરજી','ફરસાણ','મેડિકલ','પાન સેન્ટર','સ્ટેશનરી'];
 const fac=pal.map((c,pi)=>[0,1].map(v=>tex(512,512,(x,w,h)=>{x.fillStyle=c[0];x.fillRect(0,0,w,h);for(let i=0;i<10;i++){x.fillStyle='rgba(120,90,110,.05)';x.fillRect(rnd()*w,rnd()*h,60+rnd()*90,10+rnd()*60)}
   for(let r=0;r<2;r++){x.fillStyle=c[1];x.fillRect(0,r*256+240,w,16);wl(x,0,r*256+240,w,r*256+240,3);wl(x,0,r*256+255,w,r*256+255,3);for(let k=0;k<2;k++){const a=k*256+70,q=r*256+62;if((r+k+v)%3==1){wr(x,a+8,q-8,96,176,'#7a5a4c',4);wr(x,a+18,q+4,34,70,'#4a628c',3);wr(x,a+60,q+4,34,70,'#4a628c',3);x.fillStyle='rgba(255,255,255,.5)';wr(x,a-22,q+100,156,66,'rgba(255,255,255,.35)',4);for(let i=1;i<9;i++)wl(x,a-22+i*17,q+100,a-22+i*17,q+166,3)}else{wr(x,a-10,q-10,132,116,c[1],4);wr(x,a,q,112,94,'#4a628c',4);x.fillStyle='#8aa0c6';x.fillRect(a+14,q+4,16,86);wl(x,a+56,q,a+56,q+94,4);for(let i=1;i<4;i++)wl(x,a,q+i*24,a+112,q+i*24,2);if(rnd()<.6){wr(x,a+130,q+66,44,34,'#f3efe8',3);x.beginPath();x.arc(a+152,q+83,11,0,7);x.stroke()}}}}},1)));
 const shop=signs.map((s,i)=>tex(512,256,(x,w,h)=>{x.fillStyle=pal[i%7][1];x.fillRect(0,0,w,h);const c=['#d9534a','#3f7f6b','#4a6ea8','#e29a35'][i%4];wr(x,26,10,460,66,c,5);x.fillStyle='#fffbe9';x.font='800 50px An';x.textAlign='center';x.fillText(s,256,62);if(i%3==0){wr(x,40,96,432,160,'#b9b3c2',5);for(let k=1;k<9;k++)wl(x,40,96+k*18,472,96+k*18,2.5)}else{wr(x,40,96,432,160,'#43394f',5);for(let r=0;r<3;r++){for(let k=0;k<13;k++){x.fillStyle=pick(['#e8784f','#f2c640','#8dbb82','#b4cde4','#f3efe8']);x.fillRect(56+k*32,112+r*48,22,30)}wl(x,44,146+r*48,468,146+r*48,4)}}}));
 const fb=fac.map(p=>p.map(()=>new B())),sb=shop.map(()=>new B()),tb=new B();
 const bld=(x,z,w,d,fl)=>{const g=nid(),p=rnd()*7|0,v=rnd()*2|0,q=fb[p][v],y0=3.4,H=y0+fl*3,cx=x,face=x>0?-1:1;
  const wall=(a,c,len,front)=>{const n0=q.u.length;q.quad([a[0],y0,a[1]],[c[0],y0,c[1]],[c[0],H,c[1]],[a[0],H,a[1]],'#fff',g,0);const nx=Math.max(1,Math.round(len/3));for(let i=n0;i<q.u.length;i+=2){q.u[i]*=nx/2;q.u[i+1]*=fl/2}};
  wall([x-w/2,z+d/2],[x+w/2,z+d/2],w);const fx=x+face*w/2;face>0?wall([fx,z+d/2],[fx,z-d/2],d):wall([fx,z-d/2],[fx,z+d/2],d);
  tb.box(x,H-.02,z,w-.05,.1,d-.05,'#d8cdd2',g,1);const c=pal[p];tb.box(x,y0,z,w+.5,.28,d+.5,c[1],g,2);tb.box(x,H+.35,z+d/2,w+.3,.9,.2,c[1],g,3);tb.box(fx,H+.35,z,.2,.9,d+.3,c[1],g,3);tb.box(x-face*w/2,H+.35,z,.2,.9,d,c[1],g,3);tb.box(x,1.7,z,w-.1,3.4,d-.1,c[0],g,4);
  if(rnd()<.8){const g2=nid();tb.cyl(x+face*1.5,H+1.5,z+rnd()*3-1,.8,.8,1.6,'#35313f',g2,0);tb.cyl(x+face*1.5,H+2.4,z,.01,.01,.01,'#35313f',g2,0)}if(rnd()<.6)tb.box(x-1,H+1.3,z-2,3,2.6,3,c[0],nid(),0);
  for(let i=0;i<fl;i++)if(rnd()<.45){const g3=nid(),zz=z+(rnd()-.5)*(d-4);tb.box(fx+face*.6,y0+i*3+.25,zz,1.2,.18,2.6,c[1],g3,0);tb.box(fx+face*1.15,y0+i*3+.75,zz,.1,.9,2.6,pick(['#e8a08a','#8fb8a6','#c9bfd8']),g3,1);if(rnd()<.6)for(let k=0;k<3;k++)tb.box(fx+face*1.25,y0+i*3+1,zz-.8+k*.75,.05,.8,.55,pick(['#e8784f','#4a6ea8','#f2c640','#fff','#d86f8d']),g3,2+k)}
  const n=Math.max(1,Math.round(d/5));for(let i=0;i<n;i++){const s=pick(sb),za=z+d/2-i*d/n-.15,zb=za-d/n+.3,xx=fx+face*.06;face>0?s.quad([xx,.2,za],[xx,.2,zb],[xx,3.2,zb],[xx,3.2,za],'#fff',g,5):s.quad([xx,.2,zb],[xx,.2,za],[xx,3.2,za],[xx,3.2,zb],'#fff',g,5);
   if(rnd()<.7)for(let k=0;k<6;k++){const l=(zb-za)/6;tb.quad([xx,2.75,za+k*l],[xx,2.75,za+k*l+l],[xx+face*1.2,2.1,za+k*l+l],[xx+face*1.2,2.1,za+k*l],k%2?'#f7f1de':pick(['#e8784f','#e8784f']),g,6)}}
  const s=pick(sb);s.quad([x-3+face*1,.2,z+d/2+.06],[x+2+face*1,.2,z+d/2+.06],[x+2+face*1,3.2,z+d/2+.06],[x-3+face*1,3.2,z+d/2+.06],'#fff',g,5)};
 for(const s of[-1,1])for(let z=Z0-2;z>-155;){const d=8+rnd()*5,w=10+rnd()*3;bld(s*(15.2+w/2),z-d/2,w,d,2+(rnd()*4|0));z-=d+.4}
 if(med)for(const s of[-1,1])for(let k=0;k<7;k++)bld(s*(36+k*13),-24-rnd()*6,11,10,3+(rnd()*4|0));
 fb.forEach((p,i)=>p.forEach((q,j)=>q.p.length&&S.add(q.mesh(fac[i][j]))));sb.forEach((q,i)=>q.p.length&&S.add(q.mesh(shop[i])));S.add(tb.mesh())}
// bridge
const RED='#f0694c',CO='#cfcbd3',CL='#dedae0';
export function deck(side,redLen=6){const b=new B(),g=nid();const L=3,pr=[[-5,8.05],[-5,8.4],[5,8.4],[5,8.05],[2.7,6.5],[-2.7,6.5]];
 for(let i=0;i<20;i++){const x0=i*L*side,x1=(i+1)*L*side,red=i*L<redLen,c=red?RED:CO,c2=red?RED:CL,gg=red?g:g+1,mx=(x0+x1)/2;b.prismX(pr,Math.min(x0,x1),Math.max(x0,x1),c,gg,i%2);
  for(const z of[-5,5]){b.box(mx,8.95,z,L,1.3,.22,c2,gg,2+i%2);b.box(mx,9.64,z,L,.12,.34,c2,gg,4);const f=z+Math.sign(z)*.12;for(const k of[-.75,.75]){b.box(mx+k,9.1,f,.62,.22,.02,'#35313f',gg,5);b.box(mx+k+.16,9.1,f+Math.sign(z)*.005,.3,.22,.02,red?'#c9503a':'#f4f1f4',gg,6)}
   for(const[dx,yy]of[[-1.1,8.62],[1.1,8.62]])b.cyl(mx+dx,yy,f,.045,.045,.03,'#6d667c',gg,7,'z',8)}
  b.quad([x0,8.415,4.85],[x1,8.415,4.85],[x1,8.415,-4.85],[x0,8.415,-4.85],red?'#d98f86':'#aaa4b6',gg,8);
  if(i%2==0)b.box(mx,8.43,0,1.6,.02,.16,'#f4f1f2',gg,8);for(const z of[-4.4,4.4])b.box(mx,8.43,z,L,.02,.1,'#f4f1f2',gg,8);
  for(const z of[2.9,-2.9])b.box(mx,7.25,z*1.3,.05,.05,.05,CO,gg,i%2)
  if(i%4==2){const g2=nid();b.cyl(mx,11.6,-5,.09,.06,4,'#4a4556',g2,0,'y',8);b.box(mx,13.55,-4.2,.1,.09,1.7,'#4a4556',g2,0);b.box(mx,13.48,-3.3,.26,.12,.7,'#f3ecd8',g2,1)}}
 // steel nosing at joint
 b.box(side*.12,8.45,0,.24,.07,9.7,'#4a4556',g,9);return b.mesh()}
export function pier(x){const b=new B(),g=nid();b.box(x,.45,0,2.5,.9,4.2,CO,g,0);for(let i=0;i<4;i++)b.box(x,1.45+i*1.02,0,1.9,1.02,3.2,CL,g,1+i%2);
 const p=[[-3,6.2],[3,6.2],[3,5.75],[1.6,4.95],[-1.6,4.95],[-3,5.75]];b.prismX(p,x-1.25,x+1.25,CL,g,3);for(const s of[-.7,.7])for(const z of[-1.8,1.8])b.box(x+s,6.35,z,.7,.3,.9,'#4a4556',g,4);
 for(const y of[1.45,2.5,3.5,4.4])for(const a of[-.6,.6])b.cyl(x+a,y,1.61,.05,.05,.03,'#6d667c',g,5,'z',8);return b.mesh()}
