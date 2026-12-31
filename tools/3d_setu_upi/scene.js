const IX=[6,11,26,31,35,48,59,65,74,83,98,109,116,127,138,148,166,178];const TE=+(WD[WD.length-1][2]+.35).toFixed(2);const c=[0,...IX.map(i=>w(i)-.06),TE];
const add=o=>(S.add(o),o);
add(road());
const at=(o,x,z=0,y=0)=>{o.position.set(x,y,z);return add(o)};
at(stall(),0);const vend=at(person({shirt:'#e9dcc0',pant:'#e9dcc0',pose:'wave',skin:'#b97a54'}),.25,-1.0,.45);vend.scale.setScalar(1.15);
const me=at(person({shirt:'#5b9bd0',pose:'point'}),-2.3,1.5);me.rotation.y=1.0;
at(bank('એપની સાથીદાર બેંક','#8fb8a8'),40,-1);at(bank('NPCI','#c9b0c0'),80,-1);at(bank('તમારી બેંક','#e9c98f'),120,-1);at(bank('ચાવાળાની બેંક','#d9a27c'),160,-1);at(bank('RBI','#e9dcc0'),220,-1);at(office(),260,-.5);
const cop=at(person({shirt:'#d9b98a',pant:'#8d6a55',pose:'wave',cap:1}),83.2,3);cop.scale.setScalar(1.4);
const clk=at(person({shirt:'#f4f1f2',pant:'#35313f',pose:'think',tie:1}),258.2,1.6);clk.scale.setScalar(1.3);
for(const[nm,col,dx]of[['તમારી બેંક','#e9c98f',-4.6],['ચાવાળાની બેંક','#d9a27c',4.6]]){const q=at(bank(nm,col),190+dx,-1);q.scale.setScalar(.68)}
const PK=add(packet());
const coins=[...Array(14)].map(()=>{const b=new B(),i=nid();b.cyl(0,0,0,.34,.34,.1,'#f2bf3f',i,0,'z',28);b.cyl(0,0,.06,.2,.2,.02,'#ffe07a',i,1,'z',24);return add(b.mesh())});
const rr=(x,y,wd,h,r,f,lw=8)=>{X.beginPath();X.roundRect(x,y,wd,h,r);X.fillStyle=f;X.fill();if(lw){X.lineWidth=lw;X.strokeStyle=INK;X.stroke()}};
const T_=(s,x,y,f,col=INK,al='center')=>{X.font=`800 ${f}px An`;X.textAlign=al;X.textBaseline='middle';X.fillStyle=col;X.fillText(s,x,y)};
function qr(x,y,s){rr(x-14,y-14,s+28,s+28,14,'#fff',6);let q=7;const n=21,u=s/n;X.fillStyle=INK;for(let j=0;j<n;j++)for(let i=0;i<n;i++){q=(q*137+59)%251;const f=(i<7&&j<7)||(i>13&&j<7)||(i<7&&j>13);let on=q>118;if(f){const a=i%14>6?i-14:i,b=j%14>6?j-14:j;on=a==0||a==6||b==0||b==6||(a>1&&a<5&&b>1&&b<5)}else if((i<8&&j<8)||(i>12&&j<8)||(i<8&&j>12))on=false;if(on)X.fillRect(x+i*u,y+j*u,u+.5,u+.5)}}
function phone(a,mode,p,t){if(a<=0)return;X.save();X.translate(540,830);const k=back(a);X.scale(k,k);X.rotate(mode=='pin'?0:-.04);rr(-300,-440,600,900,66,'#2e2a36',10);rr(-270,-400,540,820,34,'#fff8e6',0);
 if(mode=='qr'){T_('સ્કેન કરો',0,-320,66);qr(-190,-220,380);const yy=-220+380*((t*.9)%1);X.fillStyle='rgba(63,154,107,.85)';X.fillRect(-215,yy,430,14);if(p>0){rr(-240,210,480,150,28,'#3f9a6b');T_('ચાવાળા ✓',0,262,62,'#fff');T_('₹10',0,325,58,'#fff')}}
 if(mode=='pin'){T_('UPI પિન નાખો',0,-320,58);const n=Math.min(4,Math.floor(p*5));for(let i=0;i<4;i++){rr(-190+i*100,-260,80,90,16,'#fff',6);if(i<n)T_('●',-150+i*100,-213,56)}const K_=['1','2','3','4','5','6','7','8','9','✕','0','✓'];K_.forEach((s,i)=>{const x=-240+(i%3)*165,y=-110+(i/3|0)*125;rr(x,y,150,108,22,i==11?'#3f9a6b':(n>0&&i==[4,1,7,3][n-1]&&(p*5)%1<.4?'#ffe07a':'#fff'),5);T_(s,x+75,y+57,56,i==11?'#fff':INK)})}
 if(mode=='paid'){X.beginPath();X.arc(0,-150,150,0,7);X.fillStyle='#3f9a6b';X.fill();X.lineWidth=10;X.strokeStyle=INK;X.stroke();X.beginPath();X.moveTo(-70,-148);X.lineTo(-18,-96);X.lineTo(78,-200);X.lineWidth=36;X.lineCap='round';X.lineJoin='round';X.strokeStyle='#fff';X.stroke();T_('₹10',0,100,170);T_('ચાવાળાને પહોંચ્યા',0,250,60)}X.restore()}
const bubble=(s,y,a,f=56)=>chip(s,y,a,{f,bg:'#fff8e6'});
function calc(a,t){if(a<=0)return;X.save();X.translate(540,780);const k=back(a);X.scale(k,k);X.rotate(-.03);rr(-360,-360,720,720,30,'#fff8e6',10);rr(-360,-360,720,130,30,'#e2483b',10);T_('NPCI નો હિસાબ-ચોપડો',0,-292,58,'#fff');
 [['તમારી બેંક → ચાવાળાની બેંક','₹10'],['બેંક B → બેંક A','₹500'],['બેંક C → બેંક D','₹1,200'],['બેંક D → બેંક B','₹75']].forEach(([l,v],i)=>{if(t*2.2>i){const y=-160+i*130;T_(l,-320,y,44,INK,'left');T_(v,320,y,52,'#3f9a6b','right');X.fillStyle='rgba(29,26,36,.18)';X.fillRect(-320,y+55,640,4)}});X.restore()}
function hand(a,t){if(a<=0)return;stamp('⚠ સાવધાન',[540,500],a,-.08,'#d9231c',130);rr(90,720,900,190,34,'#3f9a6b');T_('પૈસા મોકલવા: PIN ✓',540,818,76,'#fff');if(t>0){rr(90,960,900,190,34,'#e2483b');T_('પૈસા લેવા: PIN ✕',540,1058,76,'#fff')}}
window.frame=t=>{if(t>=TE){X.setTransform(K,0,0,K,0,0);X.globalAlpha=1;end(X,t-TE,logoE);X.globalAlpha=1;return cv.toDataURL('image/jpeg',.95)}
 let n=0;while(n<c.length-2&&t>=c[n+1])n++;const u=t-c[n],E=c[n+1],k=u/(E-c[n]),e=ss(0,1,k);
 let cam,look,night=0;const draw=[],io=(a,b)=>Math.min(cl((t-a)/.28),cl((b-t)/.12)),CY=1420;const tag=(s,a,b,o)=>draw.push(()=>chip(s,o?.y||CY,io(a,b),o));const A=i=>cl((t-w(i)+.1)/.35);
 let pk=null;coins.forEach(m=>m.visible=false);
 const stn=(x,d=15)=>{cam=mx([x-5,4.6,d+2],[x+2,4,d],e);look=[x,2.6,0]};
 const hop=(x0,x1,a)=>{const q=ss(0,1,cl(a));pk=[mix(x0,x1,q),1.2+Math.sin(q*Math.PI)*1.5,4]};
 switch(n){
 case 0:cam=mx([-5.5,3.6,9.5],[-2.2,2.6,7],e);look=[-.4,1.7,0];tag('ચાની લારી પર...',.05,E,{f:90});draw.push(()=>phone(A(4),'qr',0,t));break;
 case 1:cam=[-1,2.8,7.6];look=[0,1.8,0];draw.push(()=>{phone(cl(u/.25),'paid',0,t);stamp('ટિંગ!',[470,440],cl(u/.3),-.12,'#3f9a6b',150)});break;
 case 2:cam=mx([190,6,28],[190,5,25],e);look=[190,2.6,0];night=.25;tag('પણ એક વાત કહું?',c[n],w(15)-.05,{f:90});tag('બેંકે બેંકને હજી...',w(15),w(21)-.05,{f:78});tag('એક રૂપિયો પણ નથી મોકલ્યો!',w(21),E,{f:64,...RC});draw.push(()=>{arrow([300,720],[780,720],ss(w(18),w(21),t));stamp('₹0',[540,720],A(21),-.15,'#d9231c',220)});break;
 case 3:cam=mx([2,2.8,6.4],[1,2.5,4.8],e);look=[.2,2,-.6];night=.2;tag('ચાવાળાને પૈસા',c[n],w(29)-.05,{f:90});tag('આપ્યા કોણે?',w(29),E,{f:130,...RC});draw.push(()=>stamp('?',[860,620],cl(u/.4),.2,'#d9231c',240));break;
 case 4:cam=mx([28,7,21],[44,5,15],e);look=[41,2.6,0];tag('ચાલો સમજીએ',c[n],w(33)-.05,{f:110});tag('3D એનિમેશનથી!',w(33),E,{f:104,...GC});break;
 case 5:cam=[-4,3,8.5];look=[0,1.6,0];draw.push(()=>phone(cl(u/.3),'qr',A(43),t));tag('QR સ્કેન',c[n],w(43)-.05,{f:96});tag('પૈસા કોને? ખબર પડી!',w(43),E,{f:78,...GC});break;
 case 6:cam=[-4,3,8.5];look=[0,1.6,0];night=.3;draw.push(()=>{if(t<w(52))phone(cl(u/.3),'pin',(t-c[n])/(w(52)-c[n]),t);else{const q=A(53);X.save();X.translate(540,820);X.scale(back(q),back(q));rr(-210,-60,420,330,40,'#f2bf3f',10);X.beginPath();X.arc(0,-60,140,Math.PI,0);X.lineWidth=52;X.strokeStyle=INK;X.stroke();X.lineWidth=30;X.strokeStyle='#b9b3c2';X.stroke();T_('****',0,110,150);X.restore()}});tag('પછી PIN',c[n],w(52)-.05,{f:96});tag('PIN તાળાબંધ થઈ સફરે!',w(52),E,{f:74,...GC});break;
 case 7:stn(40,14);hop(10,40,u/1.6);tag('પહેલું સ્ટેશન',c[n],w(61)-.05,{f:100,...RC});tag('એપની સાથીદાર બેંક',w(61),E,{f:80});break;
 case 8:stn(80,14);hop(40,80,u/1.5);tag('બીજું સ્ટેશન: NPCI',c[n],w(68)-.05,{f:84,...RC});tag('UPI નો ટ્રાફિક પોલીસ',w(68),E,{f:78});break;
 case 9:cam=mx([85.5,3.4,11],[84,3,9.5],e);look=[81.8,2,2];pk=[80,1.3+Math.sin(t*4)*.15,4];cop.rotation.y=Math.sin(t*3)*.25;tag('આ પોલીસ દંડ નથી ઉઘરાવતો',c[n],w(80)-.05,{f:66});tag('રસ્તો બતાવે છે!',w(80),E,{f:100,...GC});draw.push(()=>arrow([300,1180],[800,1180],A(80),34));break;
 case 10:stn(120,14);hop(80,120,u/1.3);tag('ત્રીજું: તમારી બેંક',c[n],w(88)-.05,{f:80,...RC});tag('PIN સાચો? ✓',w(88),w(90)-.05,{f:96,...GC});tag('બેલેન્સ છે? ✓',w(90),w(95)-.05,{f:96,...GC});tag('ખાતામાંથી ₹10 કપાયા',w(95),E,{f:76});draw.push(()=>stamp('- ₹10',[540,520],A(95),-.1,'#d9231c',150));break;
 case 11:stn(160,14);hop(120,160,u/1.3);tag('ચોથું: ચાવાળાની બેંક',c[n],w(105)-.05,{f:76,...RC});tag('ખાતામાં ₹10 જમા',w(105),E,{f:84,...GC});draw.push(()=>stamp('+ ₹10',[540,520],A(105),.08,'#3f9a6b',150));break;
 case 12:cam=[-1,2.8,7.6];look=[0,1.8,0];draw.push(()=>{phone(cl(u/.25),'paid',0,t);stamp('ટિંગ!',[470,440],cl(u/.3),-.12,'#3f9a6b',150)});tag('થોડી જ સેકન્ડમાં!',w(111),E,{f:96});break;
 case 13:cam=mx([258,3.4,11],[260,3,9.4],e);look=[259.4,2,0];clk.position.x=257.8+u*.12;tag('સરકારી કચેરીમાં તો...',c[n],w(121)-.05,{f:80});tag('સાહેબ ખુરશી સુધીય ન પહોંચે!',w(121),E,{f:64,...RC});break;
 case 14:stn(160,13);night=.5;tag('હવે અસલી રહસ્ય!',c[n],w(130)-.05,{f:100,...RC});tag('ચાવાળાની બેંકે પોતાના તરફથી',w(130),w(135)-.05,{f:62});tag('પૈસા જમા કર્યા છે!',w(135),E,{f:92,...GC});draw.push(()=>stamp('₹10 ઉધાર',[540,560],A(133),-.12,'#d9231c',120));break;
 case 15:stn(80,13);night=.45;draw.push(()=>calc(cl(u/.35),Math.max(0,t-w(138))));tag('NPCI લખતું રહે છે',c[n],w(144)-.05,{f:84});tag('કોણે કોને, કેટલા આપવાના',w(144),E,{f:66,...GC});break;
 case 16:cam=mx([212,7,19],[223,4.4,14],e);look=[220,2.8,0];coins.forEach((m,i)=>{const q=((t*.45+i/14)%1),d=i%2?1:-1;m.visible=t>w(152);m.position.set(220+d*(7-14*q),1.4+Math.sin(q*Math.PI)*(3.4+d*.6),4);m.rotation.y=t*3+i});tag('પછી દિવસમાં અમુક વખત',c[n],w(152)-.05,{f:76});tag('લાખો લેવડદેવડનો સરવાળો',w(152),w(157)-.05,{f:68});tag('RBI ના ખાતાથી',w(157),w(161)-.05,{f:90,...RC});tag('એકસાથે હિસાબ ચૂકતે!',w(161),E,{f:80,...GC});break;
 case 17:cam=[-3,3,8];look=[0,1.7,0];night=.65;draw.push(()=>hand(cl(u/.35),t-w(174)+.1));tag('યાદ રાખજો!',c[n],w(169)-.05,{f:100,...RC});break;
 default:cam=mx([-3.6,2.8,7.4],[-1.6,2.6,8.6],e);look=[-.2,1.8,0];tag('UPI થી સૌથી નાની',c[n],w(186)-.05,{f:84});tag('રકમ કેટલી ચૂકવી?',w(184),TE+.1,{f:84,y:1530,...RC});tag('કોમેન્ટમાં લખો!',w(187),TE+.1,{f:80,y:1280,...GC})}
 if(window.CVR){cam=[-3.4,2.9,8.6];look=[-.2,2.3,0];night=0}
 PK.visible=!!pk;if(pk){PK.position.set(...pk);PK.rotation.y=Math.sin(t*2)*.4;PK.scale.setScalar(1.3)}
 C.position.set(...cam);C.fov=58;C.lookAt(...look);C.updateProjectionMatrix();C.updateMatrixWorld();U.cam.value.copy(C.position);U.dv.value.forEach(q=>q.set(999,0,0,0));
 S.updateMatrixWorld();R.setRenderTarget(rt);R.setClearColor(0,0);R.clear();R.render(S,C);pm.uniforms.iV.value.multiplyMatrices(C.matrixWorld,C.projectionMatrixInverse);pm.uniforms.boil.value=Math.floor(t*6)*3.7;pm.uniforms.night.value=night;R.setRenderTarget(null);R.render(fsn,fc);
 X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.drawImage(R.domElement,0,0,W,H);X.setTransform(K,0,0,K,0,0);
 if(!window.clean){if(pk&&n>=7&&n<=11){const p=PJ(pk[0],pk[1],pk[2]);glow(p,160,'rgba(255,230,120,1)',.6)}draw.forEach(f=>f());if(n>0&&u<.1){X.fillStyle=`rgba(255,255,255,${(night?.15:.36)*(1-u/.1)})`;X.fillRect(0,0,1080,1920)}}
 return cv.toDataURL('image/jpeg',.95)};
window.ready=1;

window.cover=()=>{window.clean=1;window.CVR=1;frame(.5);window.CVR=0;window.clean=0;X.setTransform(K,0,0,K,0,0);const g=X.createLinearGradient(0,0,0,760);g.addColorStop(0,'rgba(255,248,230,.98)');g.addColorStop(.76,'rgba(255,248,230,.94)');g.addColorStop(1,'rgba(255,248,230,0)');X.fillStyle=g;X.fillRect(0,0,1080,760);X.drawImage(logoB,572,112,480,480*logoB.height/logoB.width);
 const T2=(s,y,f,c,x=50)=>{X.font=`800 ${f}px An`;X.textAlign='left';X.textBaseline='alphabetic';X.lineJoin='round';X.lineWidth=f*.13;X.strokeStyle='#fff';X.strokeText(s,x,y);X.fillStyle=c;X.fillText(s,x,y)};T2('પૈસા',250,130,INK);T2('મોકલ્યા,',390,112,INK);T2('પણ ગયા જ',545,120,'#d9231c');T2('નથી?!',700,140,'#d9231c');
 stamp('UPI ₹10',[822,590],1,.08,'#3f9a6b',110);chip('થોડી જ સેકન્ડમાં અંદર શું થાય છે?',1600,1,{f:62});return cv.toDataURL('image/jpeg',.95)};
