import * as T from './three.module.js';import{B,tex,wl,wr,INK,nid,rnd}from'./kit.js';
const RED='#f0694c',Yl='#f2bf3f',BL='#3f78b8',STEEL='#8d8799',DK='#35313f';
const G=(...m)=>{const g=new T.Group();g.add(...m);return g};
export const cap=(b,p,q,r0,r1,c,g,s=0)=>{const A=new T.Vector3(...p),D=new T.Vector3(...q).sub(A),l=D.length(),P=[];const a0=Math.asin((r0-r1)/l);for(let i=0;i<=8;i++){const a=-Math.PI/2+(a0+Math.PI/2)*i/8;P.push(new T.Vector2(Math.max(1e-4,Math.cos(a)*r0),Math.sin(a)*r0))}for(let i=0;i<=8;i++){const a=a0+(Math.PI/2-a0)*i/8;P.push(new T.Vector2(Math.max(1e-4,Math.cos(a)*r1),l+Math.sin(a)*r1))}const m=new T.Matrix4().makeRotationFromQuaternion(new T.Quaternion().setFromUnitVectors(new T.Vector3(0,1,0),D.clone().normalize()));m.setPosition(A);b.geo(new T.LatheGeometry(P,20),m,c,g,s)};
export const ell=(b,p,s,c,g,sub=0,ry=0,rz=0)=>b.geo(new T.SphereGeometry(1,24,18),new T.Matrix4().compose(new T.Vector3(...p),new T.Quaternion().setFromEuler(new T.Euler(0,ry,rz)),new T.Vector3(...s)),c,g,sub);
export function wheelG(red){const b=new B(),g=nid(),t=red?RED:'#2e2a36',r=red?'#ffd6c6':'#cfcbd6';b.cyl(0,0,0,.5,.5,.27,t,g,0,'x',36);for(const s of[-1,1]){b.cyl(s*.125,0,0,.31,.31,.05,r,g,1,'x',28);b.cyl(s*.145,0,0,.13,.13,.07,red?'#e05a3e':'#8d8799',g,2,'x',18);for(let i=0;i<8;i++){const a=i*Math.PI/4;b.cyl(s*.15,Math.sin(a)*.22,Math.cos(a)*.22,.04,.04,.03,INK,g,3,'x',10)}b.cyl(s*.137,0,0,.41,.41,.01,red?'#d9563b':'#3d3848',g,4,'x',30)}
 for(let i=0;i<22;i++){const a=i*Math.PI/11;b.geo(new T.BoxGeometry(.275,.035,.05),new T.Matrix4().makeRotationX(a).multiply(new T.Matrix4().makeTranslation(0,.5,0)),red?'#d9563b':'#46404f',g,5)}return b.mesh()}
const dual=(z,red)=>{const o=new T.Group();for(const x of[-1.02,-.71,.71,1.02]){const w=wheelG(red);w.position.set(x,0,0);o.add(w)}o.position.set(0,.5,z);return o};
export function bigTruck(){const root=new T.Group();
 // chassis
 const c=new B(),g=nid();for(const x of[-.42,.42])c.box(x,1.0,-.4,.12,.24,9.4,DK,g,0);for(let z=-4.8;z<4;z+=1.15)c.box(0,1.0,z,.8,.16,.14,'#4b4657',g,1);c.box(-.95,.82,1.45,.55,.55,1.1,'#b9b3c2',nid(),0);c.cyl(.92,.84,1.5,.3,.3,1.2,'#d8d3dc',nid(),0,'z',24);
 for(const x of[-1.15,1.15])for(const y of[.62,.86])c.box(x,y,.15,.06,.07,1.4,Yl,nid(),0);for(const x of[-.6,.6])c.box(x,.98,-4.95,.5,.18,.08,'#e2524a',nid(),0);c.box(0,.62,-5.0,2.3,.16,.12,Yl,nid(),0);
 c.cyl(0,.5,-2.95,.1,.1,1.9,STEEL,nid(),0,'x');ell(c,[0,.5,-2.95],[.28,.28,.26],STEEL,nid());c.cyl(0,.62,.2,.07,.07,6,STEEL,nid(),0,'z');c.cyl(0,.5,3.3,.09,.09,1.9,STEEL,nid(),0,'x');
 for(const x of[-.56,.56]){c.box(x,.72,-2.95,.1,.14,1.5,'#5d5769',nid(),0);// hanging bracket for lift bag
  c.box(x*.62,.68,-.72,.1,.62,.1,DK,nid(),0);c.box(x*.62,.38,-.86,.4,.06,.42,DK,nid(),0)}
 root.add(c.mesh());
 // cab
 const b=new B(),h=nid();const pr=[[2.35,.8],[2.35,2.95],[2.5,3.05],[4.1,3.05],[4.35,2.75],[4.62,1.85],[4.66,.8]];b.prismX(pr,-1.18,1.18,BL,h,0);
 b.quad([-1.02,1.92,4.62],[1.02,1.92,4.62],[.98,2.72,4.385],[-.98,2.72,4.385],'#34466e',h,3);b.quad([-.8,2.0,4.63],[-.55,2.0,4.63],[-.35,2.66,4.43],[-.55,2.66,4.43],'#6d83ab',h,3);b.box(0,2.3,4.5,.05,.85,.09,BL,h,0);
 b.box(0,3.2,3.75,2.42,.36,1.2,Yl,h,4);for(let i=0;i<9;i++)b.geo(new T.ConeGeometry(.13,.28,4),new T.Matrix4().makeRotationX(Math.PI).setPosition(-1.08+i*.27,2.95,4.4),i%2?'#d9493f':'#3f9a6b',h,5+i%2);
 for(const x of[-1.19,1.19]){b.box(x,2.32,3.55,.02,.72,1.0,'#34466e',h,3);b.box(x,1.55,3.55,.02,.04,1.1,INK,h,0);b.box(x,1.6,2.98,.02,1.5,.03,INK,h,0);b.box(x,1.6,4.12,.02,1.5,.03,INK,h,0);b.box(x,1.62,3.2,.05,.06,.24,'#f3ecd8',h,6);b.box(x,1.25,3.55,.03,.28,1.1,Yl,h,7);b.box(x*1.13,2.3,4.45,.2,.5,.1,DK,nid(),0);b.box(x*.98,.74,3.95,.4,.14,.6,DK,h,8)}
 b.box(0,1.35,4.68,1.5,.62,.05,'#e8e3da',h,9);for(let i=0;i<5;i++)b.box(0,1.12+i*.115,4.72,1.4,.035,.03,INK,h,9);for(const x of[-.95,.95]){b.cyl(x,1.3,4.68,.19,.19,.1,'#fbf3d2',h,10,'z',22);b.cyl(x,1.3,4.7,.24,.24,.06,STEEL,h,11,'z',22);b.box(x,1.68,4.67,.3,.13,.06,'#f0953c',h,12)}
 b.box(0,.82,4.74,2.4,.32,.2,Yl,h,13);b.box(0,.82,4.86,.75,.2,.03,'#f6f4ee',h,14);b.box(0,3.2,4.36,1.5,.2,.03,'#d9493f',h,15);root.add(b.mesh());
 // wheel arches
 const a=new B();for(const[x,z]of[[1.1,3.3],[-1.1,3.3]])for(let i=0;i<9;i++){const t0=i*Math.PI/9,t1=(i+1)*Math.PI/9,P=t=>[.5+Math.sin(t)*.66,z+Math.cos(t)*.66];const[p,q]=[P(t0),P(t1)];a.quad([x-.18,p[0],p[1]],[x+.18,p[0],p[1]],[x+.18,q[0],q[1]],[x-.18,q[0],q[1]],DK,h+1,0)}root.add(a.mesh());
 // cargo body
 const body=new T.Group(),d=new B(),k=nid();d.box(0,1.2,-1.45,2.4,.14,7.1,'#8d6a55',k,0);const wall=(x,y,z,sx,sy,sz)=>d.box(x,y,z,sx,sy,sz,'#e9c98f',k,1);wall(-1.17,1.98,-1.45,.06,1.45,7.1);wall(1.17,1.98,-1.45,.06,1.45,7.1);wall(0,1.98,2.07,2.36,1.45,.06);wall(0,1.98,-4.97,2.36,1.45,.06);for(const x of[-1.22,1.22])for(let i=0;i<8;i++)d.box(x,1.98,1.95-i*.98,.07,1.55,.1,Yl,k,2);for(const x of[-1.17,1.17])d.box(x,2.74,-1.45,.14,.1,7.2,'#d9493f',k,3);for(const z of[2.07,-4.97])d.box(0,2.74,z,2.4,.1,.14,'#d9493f',k,3);body.add(d.mesh());
 const sideT=tex(1792,384,(x,w,H)=>{for(let i=0;i<7;i++){x.fillStyle=['#4f9a86','#e8a15f'][i%2];x.fillRect(i*256,0,256,H);x.fillStyle=['#f7ecd0','#fdf6e0'][i%2];wr(x,i*256+26,28,204,H-56,x.fillStyle,5)}
  const fl=(X,Y,r)=>{for(let i=0;i<8;i++){x.fillStyle=i%2?'#d9493f':'#f0953c';x.beginPath();x.ellipse(X+Math.cos(i*.785)*r,Y+Math.sin(i*.785)*r,r*.62,r*.36,i*.785,0,7);x.fill();x.lineWidth=3;x.strokeStyle=INK;x.stroke()}x.fillStyle='#f2bf3f';x.beginPath();x.arc(X,Y,r*.5,0,7);x.fill();x.stroke()};
  for(const i of[0,6])fl(i*256+128,H/2,58);x.fillStyle='#fdf6e0';wr(x,282,60,1228,H-120,'#fdf6e0',6);x.fillStyle='#d9493f';x.font='800 150px An';x.textAlign='center';x.textBaseline='middle';x.fillText('ભારત સેતુ રોડલાઇન્સ',896,H/2+14)});
 const s=new B();s.quad([1.205,1.27,1.98],[1.205,1.27,-4.9],[1.205,2.68,-4.9],[1.205,2.68,1.98],'#fff',k,4);s.quad([-1.205,1.27,-4.9],[-1.205,1.27,1.98],[-1.205,2.68,1.98],[-1.205,2.68,-4.9],'#fff',k,4);body.add(s.mesh(sideT));
 const backT=tex(768,480,(x,w,H)=>{x.fillStyle='#3f78b8';x.fillRect(0,0,w,H);wr(x,24,24,w-48,H-48,'#f7ecd0',7);x.textAlign='center';x.fillStyle='#d9493f';x.font='800 92px An';x.fillText('HORN OK PLEASE',w/2,150);x.fillStyle='#2f6f5c';x.font='800 84px An';x.fillText('ભાર જોઈને પગ તાણો',w/2,276);x.fillStyle='#d9493f';x.font='800 66px An';x.fillText('ફરી મળીશું',w/2,392)});
 const r=new B();r.quad([1.12,1.27,-5.01],[-1.12,1.27,-5.01],[-1.12,2.68,-5.01],[1.12,2.68,-5.01],'#fff',k,5);body.add(r.mesh(backT));root.add(body);
 // sacks
 const sg=['#e9d9b4','#dfcba0','#efe2c4'].map(c=>{const b=new B(),g=nid();ell(b,[0,0,0],[.56,.22,.42],c,g);b.box(.5,.02,0,.16,.1,.1,'#c9b083',g,1);b.box(0,.215,0,.5,.02,.22,'#c97a5a',g,2);return b});
 const sacks=[];for(let l=0;l<9;l++)for(let i=0;i<8;i++)for(let j=0;j<2;j++){const b=sg[(i+j+l)%3],m=b.mesh();m.material.uniforms.gid={value:((l*16+i*2+j)*7+40)%1900};const over=l-3;m.userData={p:[(j-.5)*(1.13-(over>3?.1*(over-3):0)),1.46+l*.36,1.55-i*.85*(1-(over>2?.03*(over-2):0))-(over>2?.2:0)],r:(rnd()-.5)*.25,l};m.rotation.y=m.userData.r+(j?0:Math.PI);sacks.push(m);body.add(m)}
 // wheels
 const F=new T.Group();for(const x of[-1.02,1.02]){const w=wheelG();w.position.x=x;F.add(w)}F.position.set(0,.5,3.3);const D=dual(-2.95),L=new T.Group(),LW=dual(-1.6,1);LW.position.y=0;LW.position.z=0;const ax=new B(),ag=nid();ax.cyl(0,0,0,.09,.09,2.0,RED,ag,0,'x');for(const x of[-.35,.35]){ax.box(x,.13,.42,.12,.1,.95,'#d9563b',ag,1)}const lax=ax.mesh();L.add(LW,lax);L.position.set(0,.5,-1.6);root.add(F,D,L);
 // air bags
 const bag=(col)=>{const b=new B(),g=nid();for(let i=0;i<3;i++)b.geo(new T.TorusGeometry(.13,.075,12,28),new T.Matrix4().makeRotationX(Math.PI/2).setPosition(0,.17+i*.33,0),col,g,i);b.cyl(0,.5,0,.15,.15,.98,col,g,3);b.cyl(0,.0,0,.17,.17,.05,STEEL,g,4);b.cyl(0,1,0,.17,.17,.05,STEEL,g,4);return b.mesh()};
 const lb=[-.35,.35].map(x=>{const m=bag('#ffd84f');m.position.set(x,.42,-.86);root.add(m);return m}),rb=[-.35,.35].map(x=>{const m=bag('#5d5769');m.position.set(x,.6,-1.62);root.add(m);return m});
 // driver
 const dr=person({hair:1});dr.scale.setScalar(.82);dr.position.set(-.55,1.28,3.4);
 root.add(dr);dr.visible=false;
 const set=(lift,roll,n,sag=0)=>{const y=.5+lift*.22;L.position.y=y;F.rotation.x=roll;D.rotation.x=roll;LW.rotation.x=lift>.25?0:roll;
  const arm=y+.08;lb.forEach(m=>{m.scale.set(.9+lift*.35,Math.max(.12,arm-.42+.02),.9+lift*.35)});rb.forEach(m=>{m.position.y=y+.09;m.scale.set(1.15-lift*.3,Math.max(.08,.9-y),1.15-lift*.3)});sacks.forEach((m,i)=>{const u=m.userData,k=Math.min(1,Math.max(0,n-i));m.visible=k>0;m.position.set(u.p[0],u.p[1]+(1-k)*(1-k)*5,u.p[2])});body.position.y=-sag;};
 return{root,body,set,L,D,F,lb,rb}}
export function person({shirt='#5b9bd0',pant='#4a4556',pose='think',scarf=0,cap:hat=0,tie=0,lady=0,skin='#c98d64',mus=1,flag=0,sit=0}={}){const g=new T.Group(),b=new B(),i=nid(),sk=skin,H='#2b2430';
 if(lady){b.geo(new T.CylinderGeometry(.17,.36,.86,24),new T.Matrix4().setPosition(0,.52,0),pant,i+1);for(const s of[-1,1])ell(b,[s*.13,.06,.09],[.08,.06,.15],'#7a4a3c',i+2)}
 else if(sit)for(const s of[-1,1]){cap(b,[s*.13,.86,0],[s*.17,.8,.46],.125,.105,pant,i+1);cap(b,[s*.17,.8,.46],[s*.18,.34,.5],.1,.085,pant,i+1);ell(b,[s*.18,.29,.57],[.1,.07,.18],'#7a4a3c',i+2)}
 else for(const s of[-1,1]){cap(b,[s*.13,.86,0],[s*.16,.1,0],.125,.095,pant,i+1);ell(b,[s*.17,.06,.07],[.1,.07,.18],hat?'#2b2430':'#7a4a3c',i+2)}
 ell(b,[0,1.16,0],[.27,.36,.19],shirt,i+3);if(!lady)ell(b,[0,.92,0],[.24,.16,.18],pant,i+1);cap(b,[-.2,1.37,0],[.2,1.37,0],.105,.105,shirt,i+3);cap(b,[0,1.42,0],[0,1.52,0],.075,.075,sk,i+4);
 if(scarf){b.geo(new T.TorusGeometry(.135,.05,10,24),new T.Matrix4().makeRotationX(Math.PI/2-.25).setPosition(0,1.45,.02),scarf,i+5);b.box(.1,1.25,.19,.1,.36,.03,scarf,i+5,0)}
 if(lady){cap(b,[-.2,1.45,.1],[-.02,1.2,.235],.05,.05,'#f2bf3f',i+5);cap(b,[-.02,1.2,.235],[.16,.9,.24],.05,.05,'#f2bf3f',i+5)}
 if(tie){b.box(0,1.22,.188,.075,.34,.02,'#2b2833',i+5,0);b.box(0,1.41,.15,.09,.07,.06,'#2b2833',i+5,1);b.box(-.13,1.28,.17,.12,.05,.02,'#d9b23f',i+5,2);for(const s of[-1,1])b.box(s*.24,1.475,0,.13,.025,.12,'#2b2833',i+5,3)}
 const S=[-.27,1.38,0],R=[.27,1.38,0],arm=(a,e,h,q)=>{cap(b,a,e,.08,.07,shirt,i+3,1+q);cap(b,e,h,.055,.05,sk,i+6,q);ell(b,h,[.07,.07,.07],sk,i+6,q)};
 const fl=(h,col,up)=>{const k=i+12;cap(b,[h[0],h[1]-.12*up,h[2]],[h[0],h[1]+.62*up,h[2]],.018,.018,'#8d6a55',k);const y=h[1]+.36*up,w=.5*Math.sign(h[0]||1);for(let n=0;n<6;n++){const x0=h[0]+w*n/6,x1=h[0]+w*(n+1)/6,z0=h[2]+Math.sin(n*1.2)*.05,z1=h[2]+Math.sin((n+1)*1.2)*.05;b.quad([x0,y-.17,z0],[x1,y-.17,z1],[x1,y+.22,z1],[x0,y+.22,z0],col,k+1,0)}};
 if(pose=='think'){arm(S,[-.42,1.12,.1],[-.17,1.64,.13],0);arm(R,[.44,1.12,.02],[.2,.95,.17],1)}
 else if(pose=='point'){arm(S,[-.44,1.12,.06],[-.2,.95,.17],0);arm(R,[.56,1.34,.12],[.9,1.4,.2],1);cap(b,[.93,1.41,.22],[1.1,1.44,.25],.026,.022,sk,i+6)}
 else if(pose=='flag'){arm(R,[.5,1.36,.12],[.62,1.72,.2],1);fl([.62,1.74,.2],flag,1);arm(S,[-.4,1.1,.04],[-.36,.84,.12],0)}
 else if(pose=='alarm'){arm(R,[.48,1.52,.08],[.6,1.9,.12],1);fl([.6,1.92,.12],flag,1);arm(S,[-.48,1.52,.08],[-.6,1.9,.12],0);fl([-.6,1.92,.12],flag,1)}
 else if(pose=='wave'){arm(R,[.5,1.42,.06],[.58,1.8,.12],1);arm(S,[-.38,1.1,.04],[-.36,.84,.1],0)}
 else{arm(S,[-.38,1.1,.03],[-.36,.82,.1],0);arm(R,[.38,1.1,.03],[.36,.82,.1],1)}
 const y=1.72;ell(b,[0,y,0],[.205,.235,.2],sk,i+7);for(const s of[-1,1]){ell(b,[s*.205,y-.01,0],[.035,.055,.04],sk,i+8);ell(b,[s*.078,y+.03,.172],[.05,.058,.03],'#ffffff',i+9);ell(b,[s*.072,y+.028,.199],[.024,.03,.012],H,i+9,1);cap(b,[s*.035,y+.115,.187],[s*.125,y+.125,.16],.013,.011,H,i+9,2);if(mus&&!lady)cap(b,[0,y-.075,.205],[s*.1,y-.092,.175],.024,.012,H,i+9,3)}
 ell(b,[0,y-.02,.205],[.036,.045,.035],sk,i+7,1);b.quad([-.05,y-.135,.196],[.05,y-.135,.196],[.035,y-.118,.2],[-.035,y-.118,.2],lady?'#c9453f':'#8d4a3a',i+9,4);
 if(lady){b.geo(new T.SphereGeometry(.226,28,16,0,7,0,1.45),new T.Matrix4().makeRotationX(-.5).setPosition(0,y+.03,-.02),H,i+10);ell(b,[0,y-.02,-.23],[.11,.11,.1],H,i+10,1);ell(b,[0,y+.13,.185],[.013,.013,.01],'#d9493f',i+9,5)}
 else if(hat){b.cyl(0,y+.15,0,.212,.212,.1,'#2b2833',i+10,0,'y',28);b.cyl(0,y+.235,0,.215,.265,.09,'#ffffff',i+10,1,'y',28);b.cyl(0,y+.285,0,.265,.2,.03,'#ffffff',i+10,1,'y',28);b.geo(new T.CylinderGeometry(.24,.24,.02,24,1,false,-1.1,2.2),new T.Matrix4().makeRotationX(.22).setPosition(0,y+.1,.05),'#2b2833',i+10,2);b.box(0,y+.165,.215,.06,.06,.02,'#e9b63a',i+10,3);b.geo(new T.SphereGeometry(.215,24,10,0,7,1.25,.35),new T.Matrix4().setPosition(0,y+.06,-.02),H,i+11)}
 else b.geo(new T.SphereGeometry(.222,28,16,0,7,0,1.35),new T.Matrix4().makeRotationX(-.42).setPosition(0,y+.035,-.02),H,i+10);g.add(b.mesh());return g}
export function cot(){const g=new T.Group(),b=new B(),i=nid();for(const x of[-1.15,1.15])for(const z of[-.5,.5])b.cyl(x,.35,z,.06,.05,.7,'#8d6a55',i,0);for(const z of[-.5,.5])b.cyl(0,.55,z,.05,.05,2.4,'#a87d62',i,1,'x');for(const x of[-1.15,1.15])b.cyl(x,.55,0,.05,.05,1.0,'#a87d62',i,1,'z');b.box(0,.55,0,2.25,.05,.95,'#efe2c4',i,2);for(let k=0;k<11;k++)b.box(-1+k*.2,.585,0,.02,.01,.95,'#c9b083',i,3);ell(b,[-.92,.68,0],[.2,.1,.32],'#fff',i+1);g.add(b.mesh());
 const h=new B(),j=nid(),sk='#c98d64',H='#2b2430';ell(h,[-.82,.84,0],[.21,.19,.18],sk,j);h.geo(new T.SphereGeometry(.2,24,14,0,7,0,1.4),new T.Matrix4().makeRotationZ(1.35).setPosition(-.86,.85,0),H,j+1);for(const s of[-1,1]){ell(h,[-.77,1.0,s*.07],[.05,.02,.016],H,j+2);ell(h,[-.62,1.0,s*.05],[.02,.02,.06],H,j+2,1)}ell(h,[-.7,1.02,0],[.04,.04,.03],sk,j,1);g.add(h.mesh());
 const bl=new B(),k=nid();ell(bl,[-.1,.76,0],[.62,.24,.42],RED,k);const blk=bl.mesh();g.add(blk);
 const kn=new B(),q=nid();ell(kn,[0,0,0],[.36,.42,.4],RED,k,0);const knee=kn.mesh();g.add(knee);
 const ft=new B(),f=nid();for(const s of[-1,1]){cap(ft,[-.35,.7,s*.13],[.2,.7,s*.13],.07,.06,sk,f);ell(ft,[.24,.78,s*.13],[.06,.15,.075],sk,f+1);for(let u=0;u<4;u++)ell(ft,[.26,.92,s*.13+(u-1.5)*.036],[.03,.03,.02],sk,f+1,u)}const feet=ft.mesh();g.add(feet);
 return{g,set:a=>{feet.position.x=.95-a*.62;knee.position.set(.45-.08*a,.66+a*.16,0);knee.scale.set(1.25-.3*a,.55+.6*a,1)}}}
export function dash(){const g=new T.Group(),b=new B(),i=nid();b.box(0,0,0,3.4,1.5,.3,'#5b5668',i,0);b.box(0,.82,.12,3.5,.22,.7,'#47424f',i,1);
 const t=tex(1024,512,(x,w,h)=>{x.fillStyle='#6a6478';x.fillRect(0,0,w,h);for(const[X,l]of[[190,'km/h'],[834,'ડીઝલ']]){x.beginPath();x.arc(X,170,130,0,7);x.fillStyle='#2b2833';x.fill();x.lineWidth=9;x.strokeStyle='#e8e3da';x.stroke();for(let a=0;a<11;a++){const q=2.4+a*.45;x.beginPath();x.moveTo(X+Math.cos(q)*92,170+Math.sin(q)*92);x.lineTo(X+Math.cos(q)*114,170+Math.sin(q)*114);x.lineWidth=6;x.stroke()}x.strokeStyle='#f0694c';x.lineWidth=9;x.beginPath();x.moveTo(X,170);x.lineTo(X+(X<500?-70:60),170-(X<500?50:62));x.stroke();x.fillStyle='#fff';x.font='700 36px An';x.textAlign='center';x.fillText(l,X,250)}wr(x,352,40,320,420,'#3a3546',7);x.fillStyle='#ffe07a';x.font='800 56px An';x.fillText('લિફ્ટ એક્સલ',512,112);for(const X of[110,250,774,914])wr(x,X-46,360,92,84,'#8d8799',6)});
 b.quad;const p=new B();p.quad([-1.6,-.72,.156],[1.6,-.72,.156],[1.6,.7,.156],[-1.6,.7,.156],'#fff',i,2);g.add(b.mesh(),p.mesh(t));
 const s=new B(),j=nid();s.box(0,0,0,.5,.62,.2,RED,j,0);s.box(0,.17,.105,.05,.16,.01,'#fff',j,1);s.cyl(0,-.17,.105,.07,.07,.01,'#fff',j,1,'z');const sw=s.mesh();sw.position.set(0,-.18,.2);g.add(sw);
 const f=new B(),k=nid(),sk='#c98d64';cap(f,[0,0,.12],[.12,-.35,.55],.085,.1,sk,k);cap(f,[.12,-.35,.55],[.35,-.75,.95],.1,.13,sk,k);ell(f,[.42,-.85,1.0],[.26,.24,.24],sk,k+1);for(let q=0;q<3;q++)cap(f,[.3+q*.12,-.62-q*.06,.98],[.22+q*.13,-.82-q*.06,1.2],.085,.075,sk,k+2+q);cap(f,[.5,-1.0,1.05],[1.3,-2.2,1.6],.2,.25,'#5b9bd0',k+6);const hand=f.mesh();g.add(hand);
 return{g,set:a=>{sw.rotation.x=.22-a*.44;hand.position.set(0,.02-.0,.55-a*.27)}}}
