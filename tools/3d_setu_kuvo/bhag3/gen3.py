s=open('pub/main.js').read()
a=s.index('// phrase start times');b=s.index('function topbar()')
new=r'''// part 3: the reveal
const fall=M(S1,(()=>{const g=new T.Group(),b=new B(),i=nid();b.box(0,1.02,-1.13,.5,.14,.04,'#2b2028',i,0);for(const x of[-.12,.04,.15])b.box(x,.6,-1.1,.09,.82,.04,'#8fd0ff',nid(),50);g.add(g3(b));return g})());
const drip=(t,a)=>{if(a<=0)return;for(let i=0;i<16;i++){const q=(t*1.3+i*.137)%1,p=PJ(((i*7)%10-5)*.04,1.0-q*.85,-1.06);X.fillStyle='#bfe6ff';X.beginPath();X.arc(p[0],p[1],8,0,7);X.fill();X.lineWidth=3;X.strokeStyle=INK;X.stroke()}};
const poly=(pts,f,lw=8)=>{X.beginPath();pts.forEach((p,i)=>i?X.lineTo(...p):X.moveTo(...p));X.closePath();X.fillStyle=f;X.fill();if(lw){X.lineWidth=lw;X.lineJoin='round';X.strokeStyle=INK;X.stroke()}};
const bx=(x,y,w,h,f,r=10,lw=8)=>{X.beginPath();X.roundRect(x,y,w,h,r);X.fillStyle=f;X.fill();if(lw){X.lineWidth=lw;X.strokeStyle=INK;X.stroke()}};
const word=(s,x,y,f,col=INK,al='center')=>{X.font=`800 ${f}px An`;X.textAlign=al;X.textBaseline='middle';X.fillStyle=col;X.fillText(s,x,y)};
// cross-section: tank -> buried broken pipe -> well / village tap
function cross3(t){const g=X.createLinearGradient(0,0,0,900);g.addColorStop(0,'#1b2550');g.addColorStop(1,'#46518a');X.fillStyle=g;X.fillRect(0,0,1080,1920);
 const day=ss(16.5,17.6,t);X.fillStyle=`rgba(255,200,140,${.75*day})`;X.fillRect(0,0,1080,900);if(day<.5)moon(180,470);else{glow([180,470],260,'rgba(255,220,120,.9)',day);X.fillStyle='#ffd84f';X.beginPath();X.arc(180,470,66,0,7);X.fill();X.lineWidth=6;X.strokeStyle=INK;X.stroke()}
 X.fillStyle='#a9774f';X.fillRect(0,880,1080,1040);X.fillStyle='#8c5f40';X.fillRect(0,1230,1080,690);X.fillStyle='#7fae78';X.fillRect(0,866,1080,28);X.fillStyle=INK;X.fillRect(0,862,1080,7);
 for(let i=0;i<60;i++){X.fillStyle='rgba(60,35,22,.35)';X.beginPath();X.arc((i*211)%1080,930+(i*137)%640,6+(i%4)*3,0,7);X.fill()}
 // tank
 for(const x of[80,210])bx(x,690,22,180,'#8d8f99',4,6);bx(55,590,205,130,'#cfd6e4',22);word('પાણીની',157,632,40);word('ટાંકી',157,680,40);
 // tap
 bx(930,720,34,150,'#9aa2b2',8);bx(880,720,70,30,'#9aa2b2',8);bx(880,745,26,34,'#9aa2b2',6,6);word('ગામનો નળ',935,670,42,'#fff');
 // well
 const lvl=t<14.3?0:ss(14.3,16.2,t)*(1-ss(16.7,18.2,t));bx(520,790,250,520,'#3a2c26',6);if(lvl>0)bx(528,1302-300*lvl,234,300*lvl,'#4aa3e0',0,0);
 for(const x of[500,766])for(let k=0;k<12;k++)bx(x,790+k*44,28,42,k%2?'#c4b7a2':'#a89a87',4,4);bx(500,1302,294,34,'#968978',6,5);word('કૂવો',645,745,54,'#ffd84f');
 // pipe
 const pipe=(x,y,w,h)=>{bx(x,y,w,h,'#d9dde6',12);X.fillStyle='rgba(255,255,255,.6)';X.fillRect(x+8,y+7,w-16,9)};
 bx(128,720,56,430,'#d9dde6',12);pipe(128,1096,270,58);pipe(452,1096,48,58);pipe(794,1096,190,58);bx(928,868,56,286,'#d9dde6',12);
 poly([[398,1096],[414,1118],[402,1128],[418,1154],[398,1154]],'#5d5769',5);poly([[452,1096],[436,1112],[450,1130],[434,1154],[452,1154]],'#5d5769',5);
 if(t>=12.84){X.save();X.setLineDash([34,26]);X.lineDashOffset=-t*170;X.lineWidth=20;X.lineCap='round';X.strokeStyle='#2f86d6';X.beginPath();X.moveTo(156,730);X.lineTo(156,1125);X.lineTo(400,1125);X.stroke();X.restore();
  for(let i=0;i<22;i++){const q=(t*1.6+i*.131)%1,x=404+q*140,y=1125+Math.sin(q*3.14)*-46+q*q*170*ss(14.3,14.8,t);X.fillStyle='#8fd0ff';X.beginPath();X.arc(x,y+(i%5)*5,11,0,7);X.fill();X.lineWidth=4;X.strokeStyle=INK;X.stroke()}}
 if(t>=16.7)for(let i=0;i<14;i++){const q=(t*.8+i*.173)%1;arrow([560+(i%5)*44,1340+q*40],[560+(i%5)*44,1340+q*150+40],1-q*.4,14,'#4aa3e0')}
 if(t>=12.05){ring([425,1125],92,ss(12.05,12.4,t))}
 if(t>=14.3){cross([930,790],36,(t-14.5)/.3)}}
function paper(t){X.fillStyle='#d9c79c';X.fillRect(0,0,1080,1920);X.save();X.translate(540,860);X.rotate(-.04);bx(-380,-430,760,860,'#fffdf4',18,10);bx(-380,-430,760,120,'#24487f',18,10);word('સરકારી ફાઈલ',0,-368,66,'#fff');word('ગામ પાણી પુરવઠા રિપોર્ટ',0,-235,52);
 ['સોમવાર','મંગળવાર','બુધવાર','ગુરુવાર','શુક્રવાર'].forEach((d,i)=>{const y=-130+i*100,k=(t-18.7-i*.3)/.22;word(d,-310,y,52,INK,'left');word('પાણી આપ્યું',60,y,46,'#5d5769');if(k>0)big('✔',[290,y],80,k,'#3f9a6b');X.fillStyle='rgba(29,26,36,.2)';X.fillRect(-320,y+48,640,4)});X.restore();X.textAlign='center'}
function wellFace(t){const l=PJ(-.45,.82,1.55),r=PJ(.45,.82,1.55),m=PJ(0,.4,1.55);for(const p of[l,r]){X.fillStyle='#fff';X.beginPath();X.arc(p[0],p[1],44,0,7);X.fill();X.lineWidth=8;X.strokeStyle=INK;X.stroke();X.fillStyle=INK;X.beginPath();X.arc(p[0]+Math.sin(t*5)*9,p[1]+8,20,0,7);X.fill()}
 X.beginPath();X.arc(m[0],m[1]-20,62,.15,Math.PI-.15);X.closePath();X.fillStyle='#7a1f2b';X.fill();X.lineWidth=8;X.stroke();X.lineCap='round';X.lineWidth=26;X.strokeStyle=INK;X.beginPath();X.moveTo(m[0]+10,m[1]+4);X.lineTo(m[0]+190,m[1]-290);X.stroke();X.lineWidth=14;X.strokeStyle='#e2483b';X.stroke()}
// phrase start times (from the voice pauses)
const c=[0,4.45,9.3,18.45,22.75,28.65,32.7,TE];
function scene(t){let n=0;while(n<c.length-2&&t>=c[n+1])n++;const u=t-c[n],E=c[n+1],d=E-c[n],e=ss(0,1,u/d);
 const dr=[],io=(a,b)=>Math.min(cl((t-a)/.28),cl((b-t)/.12));const tag=(s,a,b,o)=>dr.push(()=>chip(s,o?.y||1420,io(a,b),o));
 let cam,look,fov=50,night=0;[...Object.values(Bp),...Object.values(Tk),...vill,fr,lamp,chap,water,floor,cracks,st1,st2,gh,box,tap,fall].forEach(g=>g.visible=false);
 const wet=y=>{floor.visible=true;water.visible=y>0;if(y>0)water.position.y=y+Math.sin(t*5)*.012;else cracks.visible=true};
 const crowd=()=>{const P=[[-3.1,.2,1.2],[3.0,.1,-1.1],[-1.9,-2.2,.5],[1.9,-2.3,-.5],[0,-3.0,0]];vill.forEach((v,i)=>{const[x,z,r]=P[i];put(v,x,z,r,Math.abs(Math.sin(t*4+i*2))*.07)})};
 switch(n){
 case 0:{wet(.8);crowd();const g=t<2.05;if(g)put(gh,0,0,0,1.0+Math.sin(t*4)*.15);cam=mx([0,4.4,11.0],[0,3.6,9.0],e);look=[0,1.5,0];dr.push(()=>{if(!g){glow(PJ(0,1.2,0),340,'rgba(140,200,255,.7)',.6);big('ચોરાયેલી',[540,560],170,(t-2.5)/.3,'#fff');big('તરસ! 😱',[540,760],200,(t-3.2)/.3)}});tag('ચમત્કાર? 🙏',-.3,2.05,{f:110,...CRM});tag('પર્દાફાશ! 🔦',2.2,4.45,{f:104,...RED});break}
 case 1:{night=.6;wet(.8);fall.visible=t>=7.2;put(Tk.p,-2.0,.9,1.3);put(Bp.t,2.1,.7,-1.3);put(lamp,-1.7,1.6);const z=ss(7.0,7.9,t);cam=mx(mx([.4,3.8,9.4],[.2,3.6,8.4],e),[0,4.4,3.6],z);look=mx([0,1.0,0],[0,.75,-.55],z);dr.push(()=>{glow(PJ(-1.7,.2,1.6),230,'rgba(255,190,80,.8)',.8*(1-z*.6));if(t>=7.2){drip(t,1);ring(PJ(0,1.04,-1.1),150,ss(7.3,7.8,t))}});tag('ટીકુ ને બાપાએ તપાસી',4.55,6.0,{f:86,...CRM});tag('કૂવાની દીવાલ 🔦',5.3,7.1,{f:96,y:1560});tag('તિરાડમાંથી ધોધ! 💦',7.5,9.3,{f:96,...RED});break}
 case 2:{cam=[0,4,9];look=[0,1,0];dr.push(()=>cross3(t));tag('પાછળ દટાયેલી…',9.4,10.4,{f:92,y:1660,...CRM});tag('સરકારી પાઈપલાઈન!',10.45,12.0,{f:92,y:1660,...BLU});tag('તૂટેલી! 💥',12.05,12.8,{f:130,y:1660,...RED});tag('રાતે પાણી છૂટે…',12.85,14.2,{f:92,y:1660,...CRM});tag('નળ પહેલાં કૂવામાં!',14.3,16.6,{f:92,y:1660,...RED});tag('સવાર સુધીમાં જમીનમાં ⬇',16.7,18.45,{f:80,y:1660,...BLU});break}
 case 3:{const w=t>=21.05;if(!w){cam=[0,4,9];look=[0,1,0];dr.push(()=>paper(t));tag('કાગળ પર રોજ પાણી! 📄',18.55,21.05,{f:84,y:1500,...GRN})}else{wet(.8);cam=mx([0,3.4,8.6],[0,3.0,7.6],e);look=[0,1.2,0];dr.push(()=>{wellFace(t);big('પીનારો',[540,540],180,(t-21.55)/.3,'#fff');big('કૂવો છે!',[540,750],190,(t-21.9)/.3)});tag('બસ…',21.05,21.6,{f:110,y:1450,...CRM});tag('ગટ… ગટ… ગટ… 🥤',21.65,22.75,{f:88,y:1500,...BLU})}break}
 case 4:{const rev=t>=25.9;wet(rev?.8:.05);put(tap,0,3.2,0);put(Bp.p,-1.7,2.6,1.0);cam=mx([0,3.6,10.4],[0,3.2,9.2],e);look=[0,1.1,1.6];dr.push(()=>{const a=PJ(0,1.4,.2),b=PJ(0,1.5,3.4);if(!rev){arrow([a[0]+260,a[1]],[b[0]+260,b[1]],ss(24.0,25.0,t),30,'#ffd84f')}else{arrow([b[0]+260,b[1]],[a[0]+260,a[1]],ss(26.3,27.2,t),34,'#e2483b');big('ઊલટું! 🙃',[540,520],150,(t-27.0)/.3)}});tag('કહેવત છે…',22.85,23.8,{f:96,...CRM});tag('“કૂવામાં હોય તો',23.85,25.85,{f:92,y:1390,...CRM});tag('હવાડામાં આવે”',24.6,25.85,{f:92,y:1540,...CRM});tag('અહીં હવાડાનું હોય',25.95,28.65,{f:90,y:1390,...RED});tag('એ કૂવામાં જાય!',27.0,28.65,{f:100,y:1540,...RED});break}
 case 5:{night=0;wet(.8);put(tap,.9,3.0,-.2);put(Tk.t,-1.6,3.0,.9);cam=mx([.3,3.0,9.6],[.6,2.7,8.6],e);look=[0,1.4,2.2];dr.push(()=>{if(t<31.2){const k=back((t-29.4)/.3);if(t>=29.4){X.save();X.translate(540,620);X.scale(k,k);bx(-230,-170,460,340,'#f2d27a',20,10);bx(-230,-200,180,50,'#f2d27a',12,8);word('ફાઈલમાં પાણી',0,-60,62);big('✔',[0,70],170,1,'#3f9a6b');X.restore()}}else{big('નળમાં?',[540,520],180,(t-31.2)/.3,'#fff');cross(PJ(.9,1.0,3.4),60,(t-31.6)/.3)}});tag('સાહેબો… 🙏',28.7,29.5,{f:110,...CRM});tag('ફાઈલમાં પહોંચાડ્યું',29.55,31.2,{f:92,...BLU});tag('નળમાં ક્યારે? 🚰',31.25,32.7,{f:104,...RED});break}
 default:{wet(.8);crowd();put(Tk.s,-1.2,2.4,.25);put(Bp.w,1.2,2.4,-.25);cam=mx([0,3.8,10.6],[0,3.4,9.6],e);look=[0,1.3,0];dr.push(()=>{big('?',[540,520],260,(t-32.9)/.3)});tag('તમારા ગામમાં પણ',32.85,TE+1,{f:92,y:1370,...CRM});tag('આવો “ચમત્કાર”? 🤔',33.6,TE+1,{f:92,y:1520,...RED});tag('કોમેન્ટમાં લખો 👇',35.25,TE+1,{f:88,y:1665,...GRN})}}
 return{n,u,cam,look,fov,night,dr}}
'''
s=s[:a]+new+s[b:]
s=s.replace('const TE=30.6','const TE=36.5')
a=s.index('window.cover=');b=s.index('window.ready=true')
cov="""window.cover=()=>{scene(33);[...vill].forEach(v=>v.visible=false);put(Tk.p,-1.25,2.2,.55);put(Bp.t,1.3,2.0,-.5);fall.visible=false;draw3([0,3.7,9.8],[0,2.3,0],52,0,.55);glow(PJ(0,1.3,0),320,'rgba(140,200,255,.7)',.7);
 X.drawImage(logoB,640,190,400,400*logoB.height/logoB.width);
 const T2=(s,y,f,col)=>{X.font=`800 ${f}px An`;X.textAlign='center';X.textBaseline='alphabetic';X.lineJoin='round';X.lineWidth=f*.16;X.strokeStyle=INK;X.strokeText(s,540,y);X.fillStyle=col;X.fillText(s,540,y)};
 T2('કૂવાનું રહસ્ય',690,150,'#fff');T2('ખૂલ્યું!',880,200,'#ffd84f');chip('ભાગ 3: પાણી કોનું?',1560,1,{f:80,...RED});chip('કાલ્પનિક વાર્તા',1700,1,{f:46,...CRM});return cv.toDataURL('image/jpeg',.95)};
"""
s=s[:a]+cov+s[b:]
open('pub/main.js','w').write(s)
