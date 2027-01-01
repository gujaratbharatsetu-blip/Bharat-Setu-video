const IX=[4,7,10,16,24,28,33,37,43,50,57,64,72,77,84,87,94,107,112,122];const TE=+(WD[WD.length-1][2]+.35).toFixed(2);const c=[0,...IX.map(i=>w(i)-.06),TE];
const OL=await im('orig_logo.png');
const add=o=>(S.add(o),o);const {WY,R0,D,person}=Q;
add(Q.ground());const wat=Q.water();add(wat.g);
const para=add(Q.parapet());
const L=Q.lion();add(L.g);const cg=add(Q.cage());const cg2=add(Q.cage(2.4,2.4,3.4));
const ro=Q.rope();add(ro.m);const ro2=Q.rope(.045,'#f2bf3f');add(ro2.m);const no=add(Q.noose());
const pole=[Q.rope(.14,'#8d6a55'),Q.rope(.14,'#8d6a55'),Q.rope(.14,'#8d6a55')];pole.forEach(p=>add(p.m));
const guard=add(person({shirt:'#b9a36a',pant:'#6f6a45',pose:'point',cap:1}));
const pull=[0,1,2,3].map(k=>{const p=add(person({shirt:['#b9a36a','#5b9bd0','#b9a36a','#e9dcc0'][k],pant:k%2?'#4a4556':'#6f6a45',pose:'point',cap:k%2?0:1}));p.scale.setScalar(1.25);return p});
const syr=add(Q.syringe());
const rr=(x,y,wd,h,r,f,lw=8)=>{X.beginPath();X.roundRect(x,y,wd,h,r);X.fillStyle=f;X.fill();if(lw){X.lineWidth=lw;X.strokeStyle=INK;X.stroke()}};
const T_=(s,x,y,f,col=INK,al='center')=>{X.font=`800 ${f}px An`;X.textAlign=al;X.textBaseline='middle';X.fillStyle=col;X.fillText(s,x,y)};
const logo=()=>{X.drawImage(OL,700,40,350,350*OL.height/OL.width)};
function dim(a,b,s,al){if(al<=0)return;const p=PJ(...a),q=PJ(...b);X.save();X.globalAlpha=al;arrow([p[0],(p[1]+q[1])/2],p,1,14);arrow([p[0],(p[1]+q[1])/2],q,1,14);X.restore();chip(s,(p[1]+q[1])/2,al,{x:p[0]+110,f:64,bg:'#fff8e6'})}
function court(a,t){if(a<=0)return;X.save();X.translate(540,830);const k=back(a);X.scale(k,k);X.rotate(-.025);rr(-440,-430,880,800,30,'#fff8e6',10);rr(-440,-430,880,150,30,'#3f78b8',10);T_('ગુજરાત હાઈકોર્ટમાં સરકાર',0,-354,62,'#fff');T_('ઑક્ટોબર 2018',0,-210,58);T_('કુલ ઉઘાડા કૂવા (ગીર)',0,-110,50);T_('50,517',0,-20,110);X.fillStyle='rgba(29,26,36,.2)';X.fillRect(-340,55,680,6);T_('પાળ બાંધવાની બાકી',0,130,56,'#d9231c');T_('17,008',0,260,170,'#d9231c');X.restore()}
window.frame=t=>{if(t>=TE){X.setTransform(K,0,0,K,0,0);X.globalAlpha=1;end(X,t-TE,logoE);X.globalAlpha=1;return cv.toDataURL('image/jpeg',.95)}
 let n=0;while(n<c.length-2&&t>=c[n+1])n++;const u=t-c[n],E=c[n+1],k=u/(E-c[n]),e=ss(0,1,k);
 let cam,look,night=0;const draw=[],io=(a,b)=>Math.min(cl((t-a)/.28),cl((b-t)/.12)),CY=1440;const tag=(s,a,b,o)=>draw.push(()=>chip(s,o?.y||CY,io(a,b),o));const A=i=>cl((t-w(i)+.1)/.35);
 // defaults: lion swimming at the bottom, no gear
 let ly=WY-1.15+Math.sin(t*3)*.08,lx=0,lz=-1.75,lr=Math.sin(t*.8)*.25,sc=1.1;
 L.head.rotation.set(-.15,Math.sin(t*1.7)*.18,0);L.roar(0);L.g.rotation.set(0,0,0);
 para.visible=false;cg.visible=cg2.visible=guard.visible=no.visible=syr.visible=false;ro.m.visible=ro2.m.visible=false;pole.forEach(p=>p.m.visible=false);pull.forEach(p=>p.visible=false);
 let cageY=null,ropeTo=null,rig=0;
 const top=()=>{rig=1};
 const W0=[0,WY+4.6,21],W1=[0,WY+4.8,0];
 switch(n){
 case 0:night=.35;cam=mx([0,8,14],[0,3,19],e);look=mx([0,-3,-1],[0,-5.5,0],e);tag('સાઠ ફૂટ ઊંડો કૂવો...',.05,E,{f:92});draw.push(()=>dim([-R0+.5,0,0],[-R0+.5,WY,0],'60 ફૂટ',cl(u/.4)));break;
 case 1:night=.35;cam=mx([0,WY+5,16],[0,WY+3.5,13],e);look=[0,WY+.6,-.6];ly=-60;tag('નીચે પાણી...',c[n],E,{f:104,bg:'#3f78b8',c:'#fff'});break;
 case 2:night=.25;cam=mx([0,WY+3,11],[0,WY+1.8,6.6],e);look=[0,WY+.8,-1];ly=WY-2.6+1.45*cl(u/.7);L.roar(cl((t-w(9)+.1)/.2));tag('ને પાણીમાં...',c[n],w(8)-.05,{f:90});tag('ડાલામથ્થો સાવજ!',w(8),E,{f:106,...RC});break;
 case 3:night=.3;cam=mx([1,3.5,15],[0,2,16],e);look=[0,-4,0];top();guard.visible=true;guard.position.set(-4.4,0,.3);guard.scale.setScalar(1.35);guard.rotation.y=.7;tag('એને કાઢવા',c[n],w(13)-.05,{f:92});tag('નીચે ઊતરે કોણ?',w(13),E,{f:108,...RC});draw.push(()=>stamp('?',[560,760],A(15),.15,'#d9231c',230));break;
 case 4:night=.3;cam=mx([0,WY+5,13],[0,WY+3,11],e);look=[0,WY+1,-1];L.roar(.8+Math.sin(t*9)*.2);tag('ઊતરે તો...',c[n],w(19)-.05,{f:96});tag('જીવતો પાછો કેવી રીતે આવે?',w(19),E,{f:68,...RC});break;
 case 5:cam=mx([6,6,20],[0,3,20],e);look=[0,-5,0];tag('ચાલો સમજીએ',c[n],w(26)-.05,{f:110});tag('3D એનિમેશનથી!',w(26),E,{f:104,...GC});break;
 case 6:{night=.55;cam=mx([3,3.4,17],[2,3,16],e);look=[-1.5,0,0];lx=mix(-11,-6.2,k);ly=Math.abs(Math.sin(u*7))*.12;lz=-.4;lr=Math.PI/2;tag('રાત... શિકારની શોધ',c[n],E,{f:86});break}
 case 7:{night=.55;cam=mx([-1,4,15],[0,3.2,15],e);look=[-1,-1.5,0];lx=mix(-6.2,-3.9,ss(0,.6,k));ly=Math.abs(Math.sin(u*7))*.1;lz=-.4;lr=Math.PI/2;tag('સામે પાળ વગરનો કૂવો!',c[n],E,{f:82,...RC});draw.push(()=>{const p=PJ(0,0,0);arrow([p[0],p[1]-420],[p[0],p[1]-90],cl(u/.4),34,'#e2483b')});break}
 case 8:{night=.5;const q=cl((t-w(41)+.15)/1.0);cam=mx([0,3,18],[0,0,21],ss(0,1,q));look=mx([-1,-1,0],[0,-5,0],ss(0,1,q));lz=-.9;lr=Math.PI/2;lx=mix(-3.9,0,cl(q*2));ly=q<=0?0:mix(0,WY-1.15,q*q)+Math.sin(cl(q*3)*Math.PI)*.8;L.g.rotation.z=-q*(1-q)*3;L.roar(q>0&&q<1?1:0);tag('અંધારામાં દેખાય નહીં',c[n],w(41)-.05,{f:80});tag('ને સીધો ધુબાકો!',w(41),E,{f:104,...RC});if(q>=1)draw.push(()=>stamp('છપાક!',[540,720],cl((t-w(41)-.85)/.25),-.12,'#3f78b8',190));break}
 case 9:night=.15;cam=mx([0,WY+4,12],[0,WY+3,10.5],e);look=[0,WY+1.2,-1];syr.visible=true;syr.position.set(mix(5,1.9,ss(0,1,(t-w(45))/.9)),WY+1.5,-.6);syr.rotation.z=.25;syr.scale.setScalar(1.3);tag('તમે કહેશો...',c[n],w(45)-.05,{f:90});tag('ઇન્જેક્શન મારી બેભાન કરો?',w(45),E,{f:68});break;
 case 10:{night=.3;const q=ss(0,1,cl((t-w(54))/1.2));cam=mx([0,WY+3,11],[0,WY+2.4,10],e);look=[0,WY+.4,-1];ly-=q*1.9;L.head.rotation.x=q*.5;tag('ના ભાઈ!',c[n],w(52)-.05,{f:130,...RC});tag('પાણીમાં બેભાન થયો...',w(52),w(55)-.05,{f:76});tag('તો ડૂબ્યો!',w(55),E,{f:124,...RC});draw.push(()=>stamp('✕',[820,640],cl(u/.3),-.1,'#d9231c',260));break}
 case 11:top();cageY=mix(.4,WY+.6,ss(0,1,cl((t-w(59))/(E-w(59)))));cam=mx([5,3,19],[2,-1,19],e);look=[0,-4.5,0];lx=1.2;tag('એટલે વનકર્મી',c[n],w(59)-.05,{f:96,...GC});tag('લોખંડના પાંજરામાં',w(59),w(61)-.05,{f:84});tag('બેસીને નીચે ઊતરે',w(61),E,{f:84});break;
 case 12:{top();cageY=WY+.9;const q=ss(0,1,cl((t-w(66))/(w(70)-w(66))));lx=1.25;lr=-.5;cam=mx([1.5,WY+4.5,14],[1,WY+3,11],e);look=[0,WY+1.6,-1];no.visible=true;no.position.set(mix(-1.4,lx-.3,q),mix(WY+2.6,WY+.55,ss(.5,1,q)),mix(-1.2,lz+.25,q));no.rotation.set(mix(0,1.35,q),lr*.3,0);ro2.set([-1.1,cageY+1.5,-1.3],[no.position.x,no.position.y+.2,no.position.z]);tag('અંદરથી જ',c[n],w(66)-.05,{f:96});tag('દોરડાનો ગાળિયો',w(66),w(68)-.05,{f:92,...GC});tag('સાવજના ખભા ફરતે!',w(68),E,{f:82});break}
 case 13:{top();const q=ss(0,1,k*1.05);ly=mix(WY-1.0,-3.0,q);lx=0;lr=.3;L.g.rotation.x=-.25;cam=mx([0,WY+7,20],[0,1.5,19],e);look=[0,mix(WY+3,-2.5,e),0];no.visible=true;no.position.set(0,ly+1.0*sc,lz+.4);no.rotation.set(1.35,0,0);ropeTo=[0,ly+1.9,lz+.4];pull.forEach((p,i)=>{p.visible=true;p.position.set(-4.4-i*1.15+Math.sin(t*5+i)*.08-k*.5,0,-1.2);p.rotation.y=Math.PI/2;p.rotation.z=.18});ro2.set([0,4.6,lz+.4],[-4,1.6,-1.2]);tag('ઉપરથી બધા',c[n],w(74)-.05,{f:96});tag('ધીમે... ધીમે... ખેંચે!',w(74),E,{f:86,...GC});break}
 case 14:{cg2.visible=true;cg2.position.set(6.2,0,-1.2);cg2.rotation.y=-.9;const q=ss(0,1,cl((t-w(80)+.1)/1.1));lx=mix(.5,6.2,q);ly=mix(1.6,.15,ss(0,1,k*1.6))+Math.sin(q*Math.PI)*.8;lz=-1.2;lr=Math.PI/2-.9*q;cam=mx([1,4,16],[5,3,11],e);look=[mix(1,5,e),1,-1];tag('બહાર આવતાં જ...',c[n],w(80)-.05,{f:90});tag('સીધો બીજા પાંજરામાં!',w(80),E,{f:80,...GC});break}
 case 15:cg2.visible=true;cg2.position.set(6,0,-1.2);cg2.rotation.y=-.35;lx=6;ly=.12;lz=-1.2;lr=-.35;L.head.rotation.set(.12,0,.08);cam=mx([5,2.4,8],[5.6,2,6],e);look=[6,1.2,-1];draw.push(()=>stamp('રિમાન્ડ!',[500,560],A(86),-.14,'#d9231c',170));tag('રાજાને પણ રિમાન્ડ!',c[n],E,{f:92,...RC});break;
 case 16:{para.visible=t>w(92)-.1;const q=back(cl((t-w(92)+.1)/.5));para.scale.set(1,Math.max(.01,q),1);lx=-6.5;ly=0;lz=.6;lr=Math.PI/2;L.g.position.x=0;cam=mx([7,6,19],[0,4,17],e);look=[-1,-1,0];tag('સાચો ઉપાય દોરડું નહીં...',c[n],w(92)-.05,{f:74});tag('પાળ છે!',w(92),E,{f:150,...GC});break}
 case 17:night=.35;cam=mx([0,6,18],[0,5,22],e);look=[0,-2,0];draw.push(()=>court(cl(u/.35),t));tag('17 હજાર કૂવા ઉઘાડા!',w(101),E,{f:80,...RC});break;
 case 18:night=.15;cam=mx([-2,3,14],[0,4,16],e);look=[0,-1,0];tag('સરકાર સાહેબ...',c[n],w(109)-.05,{f:100});tag('આજે કેટલા બાકી?',w(109),E,{f:112,...RC});draw.push(()=>stamp('?',[540,620],A(110),.12,'#d9231c',330));break;
 case 19:{night=.3;cam=mx([0,4,17],[0,3,15],e);look=[0,-2,0];const q=cl((t-w(119))/.5);para.visible=q>0;para.scale.set(1,Math.max(.01,back(q)),1);lx=-4.4;ly=0;lr=1.1;lz=.2;tag('"પાણી પહેલાં પાળ" ને બદલે',c[n],w(118)-.05,{f:72});tag('"સાવજ પડે પછી પાળ"?',w(118),E,{f:84,...RC});break}
 default:{para.visible=true;para.scale.set(1,1,1);guard.visible=true;guard.position.set(4.4,0,.8);guard.scale.setScalar(1.35);guard.rotation.y=-.7;lx=-5;ly=0;lr=.6;lz=0;const a=t*.08;cam=mx([3,5,17],[-1,4.4,16],e);look=[0,0,0];tag('તમારી વાડીના કૂવે',c[n],w(125)-.05,{f:90});tag('પાળ છે?',w(125),TE+.1,{f:140,y:1370,...RC});tag('કોમેન્ટમાં લખો!',w(127),TE+.1,{f:86,y:1570,...GC})}}
 if(window.CVR){cam=[0,WY+5.5,17];look=[0,WY+3.6,-.5];night=.1;ly=WY-1.15;L.roar(1);cg.visible=guard.visible=false;top();cageY=WY+3.3;lx=-.4;lz=-1.2;lr=.15}
 L.g.position.set(lx,ly,lz);L.g.rotation.y=lr;L.g.scale.setScalar(sc);wat.set(t);
 if(rig){pole[0].set([-4.2,0,-3.6],[0,4.8,lz]);pole[1].set([4.2,0,-3.6],[0,4.8,lz]);pole[2].set([0,0,-6],[0,4.8,lz]);pole.forEach(p=>p.m.visible=true)}
 if(cageY!==null){cg.visible=true;const cx=window.CVR?1.3:-1.3;cg.position.set(cx,cageY,-1.3);cg.scale.setScalar(.92);guard.visible=true;guard.position.set(cx,cageY+.08,-1.3);guard.scale.setScalar(1.05);guard.rotation.y=cx<0?.9:-.9;ro.set([cx,cageY+2.6,-1.3],[0,4.8,lz])}
 else if(ropeTo){ro.set(ropeTo,[0,4.8,lz+.4])}
 C.position.set(...cam);C.fov=58;C.lookAt(...look);C.updateProjectionMatrix();C.updateMatrixWorld();U.cam.value.copy(C.position);U.dv.value.forEach(q=>q.set(999,0,0,0));
 S.updateMatrixWorld();R.setRenderTarget(rt);R.setClearColor(0,0);R.clear();R.render(S,C);pm.uniforms.iV.value.multiplyMatrices(C.matrixWorld,C.projectionMatrixInverse);pm.uniforms.boil.value=Math.floor(t*6)*3.7;pm.uniforms.night.value=night;R.setRenderTarget(null);R.render(fsn,fc);
 X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.drawImage(R.domElement,0,0,W,H);X.setTransform(K,0,0,K,0,0);
 if(!window.clean){draw.forEach(f=>f());logo();if(n>0&&u<.1){X.fillStyle=`rgba(255,255,255,${(night?.15:.36)*(1-u/.1)})`;X.fillRect(0,0,1080,1920)}}
 return cv.toDataURL('image/jpeg',.95)};
window.ready=1;
window.cover=()=>{window.clean=1;window.CVR=1;frame(w(1));window.CVR=0;window.clean=0;X.setTransform(K,0,0,K,0,0);const g=X.createLinearGradient(0,0,0,860);g.addColorStop(0,'rgba(255,248,230,.98)');g.addColorStop(.74,'rgba(255,248,230,.93)');g.addColorStop(1,'rgba(255,248,230,0)');X.fillStyle=g;X.fillRect(0,0,1080,860);X.drawImage(OL,690,50,360,360*OL.height/OL.width);
 const T2=(s,y,f,c,x=50)=>{X.font=`800 ${f}px An`;X.textAlign='left';X.textBaseline='alphabetic';X.lineJoin='round';X.lineWidth=f*.13;X.strokeStyle='#fff';X.strokeText(s,x,y);X.fillStyle=c;X.fillText(s,x,y)};T2('કૂવામાં',230,150,INK);T2('સાવજ!',420,180,'#d9231c');T2('કાઢે કોણ?',620,170,INK);
 chip('60 ફૂટ ઊંડે',690,1,{x:820,f:66,bg:'#3f78b8',c:'#fff'});chip('ઊતરે તો જીવતો પાછો કેવી રીતે આવે?',1650,1,{f:60});return cv.toDataURL('image/jpeg',.95)};
