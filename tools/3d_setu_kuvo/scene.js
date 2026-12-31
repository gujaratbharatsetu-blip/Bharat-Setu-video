const g3=b=>b.mesh();const M=(sc,o)=>(sc.add(o),o);
const TE=38.2;window.TE=TE;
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
// phrase start times (from the voice pauses)
const c=[0,4.55,10.45,13.05,16.1,20.55,22.15,26.45,29.55,32.45,TE];
function scene(t){let n=0;while(n<c.length-2&&t>=c[n+1])n++;const u=t-c[n],E=c[n+1],d=E-c[n],e=ss(0,1,u/d);
 const dr=[],io=(a,b)=>Math.min(cl((t-a)/.28),cl((b-t)/.12));const tag=(s,a,b,o)=>dr.push(()=>chip(s,o?.y||1420,io(a,b),o));
 let cam,look,fov=50,night=0;[...Object.values(Bp),...Object.values(Tk),...vill,fr,lamp,chap,water,floor,cracks].forEach(g=>g.visible=false);
 const wet=y=>{floor.visible=true;water.visible=y>0;if(y>0)water.position.y=y+Math.sin(t*5)*.012;else cracks.visible=true};
 const ripple=(y,a)=>dr.push(()=>{for(let i=0;i<3;i++){const q=(t*.7+i/3)%1;X.save();X.globalAlpha=a*(1-q);X.strokeStyle='#d8f0ff';X.lineWidth=5;X.beginPath();for(let k=0;k<=48;k++){const s=k/48*6.2832,p=PJ(Math.cos(s)*q*1.1,y+.02,Math.sin(s)*q*1.1);k?X.lineTo(...p):X.moveTo(...p)}X.stroke();X.restore()}});
 switch(n){
 case 0:{night=1;const y=mix(.1,.8,ss(1.6,4.2,t));wet(y);cam=mx([0,7.2,6.2],[0,5.4,4.6],e);look=[0,.7,-.2];ripple(y,ss(2,2.6,t));
  dr.push(()=>{moon(170,560);clock([890,640],105,2,(t-2.4)/.3);big('?',[540,620],300,(t-3.55)/.3)});tag('20 વરસથી સૂકો કૂવો…',-.3,2.3,{f:84,...CRM});tag('રાતે 2 વાગ્યે',2.35,4.55,{f:96,y:1350,...BLU});tag('કોણ ભરે છે?',3.55,4.55,{f:124,y:1510,...RED});break}
 case 1:{wet(0);put(fr,2.3+ss(8.7,10.4,t)*1.6,1.6,1.1,Math.abs(Math.sin(t*7))*.25*ss(8.7,9,t));cam=mx([-3.6,4.8,11],[-1.2,4.2,7.6],e);look=[.3,1.0,-.6];tag('એક ગામ…',4.55,5.55,{f:104});tag('ગામને છેડે જૂનો કૂવો',5.55,7.35,{f:86,...CRM});tag('પાણી તો શું…',7.35,8.65,{f:100});tag('દેડકો પણ ના રહે!',8.7,10.45,{f:100,...RED});break}
 case 2:{night=1;wet(.8);put(Bp.t,-4.2,1.2,.9);put(lamp,-3.5,1.5);cam=mx([-5.6,3.0,8.2],[-5.0,2.6,6.6],e);look=[-3.6,1.5,1];dr.push(()=>{moon(900,520);glow(PJ(-3.5,.18,1.5),260,'rgba(255,190,80,.8)',.8)});tag('એક રાતે…',10.45,11.45,{f:100,...BLU});tag('જીવાબાપાની ઊંઘ ઊડી!',11.45,13.05,{f:88});break}
 case 3:{night=1;wet(.8);ripple(.8,1);cam=mx([.6,5.6,5.6],[.3,4.4,4.2],e);look=[0,.8,0];tag('અવાજ આવ્યો…',13.1,14.05,{f:100,...BLU});dr.push(()=>{big('છળ…',[300,620],130,(t-14.05)/.25,'#8fd3ff');big('છળ…',[730,780],150,(t-14.75)/.25,'#8fd3ff');big('છળ!',[470,1350],210,(t-15.45)/.25,'#ffd84f')});break}
 case 4:{night=1;wet(.8);const x=mix(-4.6,-2.15,ss(16.1,18.2,t));put(t<17.4?Bp.s:Bp.p,x,.7,1.5,t<17.4?Math.abs(Math.sin(t*8))*.05:0);const drop=ss(19.2,19.7,t);put(lamp,x+.75,.7,0,mix(.75,.55,drop)+Math.sin(t*30)*.04*io(18.4,20.4));lamp.rotation.z=Math.sin(t*14)*.35*io(18.4,20.4);cam=mx([-1.2,3.4,9],[-1.0,3.8,6.6],e);look=[-.9,1.4,0];dr.push(()=>{glow(PJ(x+.75,.85,.7),240,'rgba(255,190,80,.8)',.8)});tag('ફાનસ લઈને ગયા…',16.15,17.35,{f:90});tag('ડોકિયું કર્યું…',17.4,18.3,{f:96,...CRM});tag('હાથમાંથી ફાનસ',18.35,20.55,{f:88,y:1360});tag('છૂટતાં રહી ગયું!',19.1,20.55,{f:96,y:1500,...RED});break}
 case 5:{night=1;wet(.8);ripple(.8,.8);cam=mx([0,6.6,3.6],[0,5.2,2.8],e);look=[0,.7,0];tag('કૂવો અડધો ભરેલો!',20.65,22.15,{f:104,...RED});dr.push(()=>ring(PJ(0,.8,0),330,ss(20.7,21.2,t)));break}
 case 6:{const dry=t>=24.1;wet(0);const run=ss(22.15,23.7,t);const P=[[-2.6,-.5,1.0],[2.5,-.4,-1.0],[-1.3,-2.3,.4],[1.5,-2.4,-.4],[3.4,1.2,-1.4]];vill.forEach((v,i)=>{const[x,z,r]=P[i];const k=x<0?-1:1;put(v,x+k*(1-run)*6,z,r,run<1?Math.abs(Math.sin(t*9+i))*.08:0)});put(Bp.s,-2.4,1.7,.9);
  cam=dry&&t>=24.9?mx([0,6.4,4.2],[0,5.4,3.4],ss(24.9,26.4,t)):mx([0,4.6,11.4],[0,4.2,9.8],e);look=dry&&t>=24.9?[0,.4,0]:[0,1.3,-.5];tag('સવારે આખું ગામ દોડ્યું!',22.2,24.1,{f:84});tag('પણ કૂવો?',24.15,24.95,{f:110,...CRM});tag('સાવ કોરોધાકોડ!',24.95,26.45,{f:112,...RED});break}
 case 7:{wet(0);put(vill[0],1.3,2.0,-.9);put(vill[2],2.6,1.4,-.8);put(Bp.t,-1.9,1.9,.7);cam=mx([0,3.0,9.4],[-.2,2.8,8.2],e);look=[0,1.6,0];tag('ગામ કહે…',26.5,27.5,{f:96});tag('“બાપા, સપનું આવ્યું હશે!”',27.5,29.55,{f:82,...CRM});dr.push(()=>{big('હા… હા…',[760,640],90,(t-28.1)/.3,'#fff8e6')});break}
 case 8:{wet(0);put(chap,.2,2.9,.3);const k=ss(29.9,31.6,t);cam=mx([1.2,4.2,8.4],[.45,2.2,5.3],k);look=mx([0,1,1],[.2,.1,2.9],k);dr.push(()=>{if(t>30.6){ring(PJ(.2,.1,2.9),230,ss(30.6,31,t));for(let i=0;i<7;i++){const q=(t*1.3+i*.37)%1,p=PJ(-.1+((i*.53)%.7),.25,2.75+((i*.29)%.35));X.fillStyle='#5bb5ec';X.strokeStyle=INK;X.lineWidth=3;X.beginPath();X.ellipse(p[0],p[1]+q*55,9,15,0,0,7);X.fill();X.stroke()}}});tag('પણ બાપાની ચંપલ…',29.6,31.0,{f:92});tag('હજી ભીની હતી!',31.0,32.45,{f:112,...RED});break}
 default:{night=1;wet(0);put(Tk.t,-4.7,-1.4,.9);const peek=ss(32.6,34,t);put(Tk.t,mix(-4.9,-3.5,peek),-1.2,.8);put(lamp,-2.9,-.8);cam=mx([-1,3.4,11.4],[-1.5,3.0,9.2],e);look=[-1,1.5,-.8];dr.push(()=>{moon(880,520);glow(PJ(-2.9,.2,-.8),200,'rgba(255,190,80,.8)',.7);big('ભાગ 2',[540,700],170,(t-32.6)/.3)});tag('ટીકુ રાતે કૂવે સંતાશે',32.55,35.25,{f:84,...BLU});tag('ફોલો કરો 👆',35.3,TE+1,{f:100,y:1360,...GRN});tag('નહીં તો રહસ્ય ચૂકી જશો!',36.05,TE+1,{f:80,y:1510,...RED})}}
 return{n,u,cam,look,fov,night,dr}}
function topbar(){X.drawImage(logoB,712,190,330,330*logoB.height/logoB.width);X.font='700 34px An';X.textAlign='left';X.textBaseline='middle';X.fillStyle='rgba(29,26,36,.65)';X.beginPath();X.roundRect(34,200,250,60,12);X.fill();X.fillStyle='#fff';X.fillText('કાલ્પનિક વાર્તા',54,232)}
window.frame=t=>{if(t>=TE){X.setTransform(K,0,0,K,0,0);X.globalAlpha=1;end(X,t-TE,logoE);X.globalAlpha=1;return cv.toDataURL('image/jpeg',.95)}
 const s=scene(t);draw3(s.cam,s.look,s.fov,t,s.night);s.dr.forEach(f=>f());topbar();
 if(s.n>0&&s.u<.1){X.fillStyle=`rgba(255,255,255,${.34*(1-s.u/.1)})`;X.fillRect(0,0,1080,1920)}
 return cv.toDataURL('image/jpeg',.95)};
window.cover=()=>{const s=scene(21.6);put(Bp.p,-2.15,.7,1.5);put(lamp,-1.4,.7,0,.6);draw3([-.6,6.0,7.4],[-.5,1.6,0],52,0,1);glow(PJ(-1.4,.85,.7),260,'rgba(255,190,80,.8)',.8);
 X.drawImage(logoB,640,190,400,400*logoB.height/logoB.width);
 const T2=(s,y,f,col)=>{X.font=`800 ${f}px An`;X.textAlign='center';X.textBaseline='alphabetic';X.lineJoin='round';X.lineWidth=f*.16;X.strokeStyle=INK;X.strokeText(s,540,y);X.fillStyle=col;X.fillText(s,540,y)};
 T2('સૂકો કૂવો',700,170,'#fff');T2('રાતે ભરાય?',890,180,'#ffd84f');chip('ભાગ 1: અવાજ',1560,1,{f:80,...RED});chip('કાલ્પનિક વાર્તા',1700,1,{f:46,...CRM});return cv.toDataURL('image/jpeg',.95)};
window.ready=true;
