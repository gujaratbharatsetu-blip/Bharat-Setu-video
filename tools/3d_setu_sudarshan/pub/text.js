const ss=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)};
const pop=x=>x<=0?0:x>=1?1:1+2.4*Math.pow(x-1,3)+1.4*Math.pow(x-1,2);
const F=(s,w=800)=>`${w} condensed ${s}px An`;const Y='#ffd21f',W='#fff',K='#101722',RD='#e0161f',BL='#14306e';
let CP=[];export const setCaps=c=>{CP=c};
function tx(c,s,x,y,z,col,{al='center',st=K,sw=.2,sh=1,w=800}={}){c.font=F(z,w);c.textAlign=al;c.textBaseline='alphabetic';c.lineJoin='round';if(sh){c.shadowColor='rgba(0,0,0,.55)';c.shadowBlur=z*.16;c.shadowOffsetY=z*.05}if(st){c.strokeStyle=st;c.lineWidth=z*sw;c.strokeText(s,x,y)}c.shadowColor='transparent';c.shadowBlur=c.shadowOffsetY=0;c.fillStyle=col;c.fillText(s,x,y)}
function rr(c,x,y,w,h,r,f){c.beginPath();c.roundRect(x,y,w,h,r);c.fillStyle=f;c.fill()}
function big(c,t,a,b,x,y,draw){if(t<a||t>b)return;const s=pop((t-a)/.32),o=1-ss(b-.18,b,t);c.save();c.globalAlpha=Math.min(1,(t-a)/.12)*o;c.translate(x,y);const k=.6+.4*s;c.scale(k,k);draw(c);c.restore()}
function chip(c,s,x,y,z=40,bg='rgba(12,20,34,.82)',fg=W){c.font=F(z,700);c.textAlign='center';const w=c.measureText(s).width+z*1.3;rr(c,x-w/2,y-z*1.02,w,z*1.6,z*.8,bg);c.fillStyle=fg;c.fillText(s,x,y+z*.12)}
// captions: the spoken-style line, word by word in yellow
function caps(c,t){for(const[a,b,ws]of CP){if(t<a||t>=b||t>59.7)continue;const s=ws.map(w=>w[0]).join(' ');let z=82;c.font=F(z);while(c.measureText(s).width>960)c.font=F(--z);const W0=c.measureText(s).width,sp=c.measureText(' ').width;let x=540-W0/2;const y=t>20.5&&t<40.4?1590:1330;c.globalAlpha=Math.min(1,(t-a+.03)/.08);
  ws.forEach((w,i)=>{const w0=c.measureText(w[0]).width,on=t>=w[1]&&(i==ws.length-1||t<ws[i+1][1]);tx(c,w[0],x,y,z,on?Y:W,{al:'left',sw:.2});c.font=F(z);x+=w0+sp});c.globalAlpha=1}}
function tag(c,s,x,y,col,k,z=46){if(k<=0)return;c.save();c.translate(x,y);const p=pop(k);c.scale(p,p);c.font=F(z,800);const w=c.measureText(s).width+z*1.1;c.shadowColor='rgba(0,0,0,.35)';c.shadowBlur=16;c.shadowOffsetY=5;c.beginPath();c.roundRect(-w/2,-z*2.0,w,z*1.55,14);c.moveTo(-12,-z*.47);c.lineTo(0,0);c.lineTo(12,-z*.47);c.fillStyle='#fff';c.fill();c.shadowColor='transparent';c.lineWidth=5;c.strokeStyle=col;c.beginPath();c.roundRect(-w/2,-z*2.0,w,z*1.55,14);c.stroke();c.fillStyle=col;c.textAlign='center';c.fillText(s,0,-z*.88);c.restore()}
function lead(c,s,p,dx,dy,k,col,z=48){if(k<=0)return;c.save();c.globalAlpha=k;const x=p[0]+dx,y=p[1]+dy;c.strokeStyle=col;c.lineWidth=4;c.beginPath();c.moveTo(p[0],p[1]);c.lineTo(p[0]+dx*k,p[1]+dy*k);c.stroke();c.beginPath();c.arc(p[0],p[1],9,0,7);c.fillStyle=col;c.fill();chip(c,s,x,y,z,'rgba(6,18,30,.92)',col);c.restore()}
export function overlay(c,t,i,l,logo,L){
 if(i==8){end(c,l,logo);return}
 const light=i==3;if(light){const g=c.createLinearGradient(0,0,0,760);g.addColorStop(0,'rgba(240,248,248,.96)');g.addColorStop(.7,'rgba(240,248,248,.55)');g.addColorStop(1,'rgba(240,248,248,0)');c.fillStyle=g;c.fillRect(0,0,1080,760)}
 // soft wipe on cuts
 // moving watermark
 {const p=[[300,900],[780,1040],[320,1500],[760,820],[540,1560]][Math.floor(t/5)%5];c.globalAlpha=.42;tx(c,'ભારત સેતુ ન્યૂઝ',p[0],p[1],36,light?'#23405a':'#fff',{st:null,sh:light?0:1,w:600});c.globalAlpha=1}
 c.save();c.shadowColor=light?'transparent':'rgba(0,0,0,.45)';c.shadowBlur=18;c.shadowOffsetY=4;c.drawImage(logo,794,176,240,184);c.restore();
 if(i<2||i==9){big(c,t,0,8.42,540,540,c=>{tx(c,'500 મીટર',0,0,196,Y);tx(c,'થાંભલા વગર?',0,150,122,W)});}
 if(i==2){big(c,l,.15,6.2,540,560,c=>{tx(c,'સુદર્શન સેતુ',0,0,170,Y);chip(c,'ઓખા  ↔  બેટ દ્વારકા',0,104,50)})}
 if(i==3){const m=L.m;if(m<5.2)big(c,m,.2,5.2,60,450,c=>{tx(c,'પહેલાં',0,0,86,'#16243a',{al:'left',st:null,sh:0});tx(c,'ફક્ત હોડી',0,132,140,BL,{al:'left',st:'#fff',sw:.12,sh:0})});
  else big(c,m,5.3,8.6,60,450,c=>{tx(c,'હવે',0,0,86,'#16243a',{al:'left',st:null,sh:0});tx(c,(2.32*ss(5.4,6.6,m)).toFixed(2)+' કિમી પુલ',0,136,150,RD,{al:'left',st:'#fff',sw:.12,sh:0})});
  tag(c,'ઓખા',...L.okha,BL,(m-.9)/.35);tag(c,'બેટ દ્વારકા',...L.beyt,'#0a7a5c',(m-1.2)/.35);tag(c,'સુદર્શન સેતુ',...L.br,RD,(m-6.6)/.35,50);if(m>2.4&&m<5.3)tag(c,'હોડીનો રસ્તો',L.fe[0]-190,L.fe[1]+60,'#22607e',(m-2.4)/.35,38)}
 if(i==4){const m=L.m;const H=(a,b,k,s,col=W)=>big(c,m,a,b,60,235,c=>{c.font=F(44,700);chip(c,k,c.measureText(k).width/2+29,0,44,'#0fa3a0');tx(c,s,0,150,118,col,{sw:.14,al:'left'})});
  H(.2,3.5,'અંદરથી જુઓ','તાર વગર?','#ff6a57');H(3.6,6.9,'રહસ્ય 1','તારની પકડ',Y);H(7,10.9,'રહસ્ય 2','વજનનો રસ્તો',Y);H(11,13.4,'જો આમ થાય?','એક બાજુ ખાલી!','#ff6a57');H(13.4,14.35,'રહસ્ય 3','સરખું ખેંચાણ',Y);if(t>35.4)big(c,t,35.45,40.4,60,235,c=>{chip(c,'કહેવત',86,0,44,'#0fa3a0');tx(c,t<38?'ઝાઝા હાથ...':'ઝાઝા તાર',0,150,118,t<38?W:Y,{sw:.14,al:'left'});if(t>=39.3)tx(c,'રળિયામણા!',0,280,118,Y,{sw:.14,al:'left'})});
  const f=(a,b)=>ss(a,a+.3,m)*(1-ss(b-.2,b,m));lead(c,'રોડ',L.dk,60,170,f(4.6,6.9),'#fff');lead(c,'તાર',L.cab,90,-170,f(4.9,10.9),Y);lead(c,'થાંભલો',L.pyl,-250,-110,f(8.2,10.9),'#ffae5c');lead(c,'જમીન',L.gr,250,-10,f(9.1,10.9),'#4cc8ff')}
 if(i==5){const h=Math.round(130*ss(.3,2.2,l));big(c,l,.15,5.05,60,470,c=>{tx(c,h+'',0,0,230,Y,{al:'left',sw:.14});c.font=F(230);const w=c.measureText(h+'').width;tx(c,'મીટર',w+24,0,104,W,{al:'left'})})}
 if(i==6)big(c,l,.15,4.45,540,500,c=>{tx(c,'1 મેગાવોટ',0,0,180,Y);chip(c,'સોલાર વીજળી',0,104,52)});
 if(i==7){if(l<5.2){const v=Math.round(979*ss(.6,2.3,l));big(c,l,.1,5.2,540,500,c=>{tx(c,'₹'+v+' કરોડ',0,0,180,Y);chip(c,'પુલનો ખર્ચ',0,104,52)})}else if(l<7.6)big(c,l,5.25,7.6,540,480,c=>{tx(c,'ગામના નાળા પર',0,0,112,W);tx(c,'પુલ ક્યારે?',0,150,160,Y)});else big(c,l,7.65,9.76,540,480,c=>{tx(c,'તમારા ગામનું નામ',0,0,104,W);tx(c,'કોમેન્ટમાં લખો',0,136,132,Y)})}
 if(i!=3&&i!=4||1){c.globalAlpha=.75;tx(c,'સાંકેતિક 3D ગ્રાફિક્સ',46,1880,28,light?'#4b6272':'#fff',{al:'left',st:null,sh:light?0:1,w:500});c.globalAlpha=1}
 caps(c,t,light)}
function end(c,l,logo){const g=c.createLinearGradient(0,0,0,1920);g.addColorStop(0,'#ffffff');g.addColorStop(.56,'#f3f4f6');g.addColorStop(.565,'#dfe2e7');g.addColorStop(1,'#ffffff');c.fillStyle=g;c.fillRect(0,0,1080,1920);
 const p=pop(l/.45),w=820*(.75+.25*p),h=w*.766,b=1075;c.globalAlpha=Math.min(1,l/.15);c.save();c.translate(540,b);c.save();c.scale(1,-1);c.globalAlpha*=.20;c.beginPath();c.rect(-w/2,-200,w,200);c.clip();c.drawImage(logo,-w/2,-h*1.0-6,w,h);c.restore();c.drawImage(logo,-w/2,-h,w,h);c.restore();
 const v=c.createLinearGradient(0,b+30,0,b+420);v.addColorStop(0,'rgba(236,238,241,.1)');v.addColorStop(.45,'rgba(243,244,247,1)');v.addColorStop(1,'rgba(247,248,250,1)');c.fillStyle=v;c.fillRect(0,b+4,1080,390);c.globalAlpha=1;
 const x=-300+l*900;c.save();c.globalCompositeOperation='soft-light';const q=c.createLinearGradient(x,400,x+220,500);q.addColorStop(0,'rgba(255,255,255,0)');q.addColorStop(.5,'rgba(255,255,255,.9)');q.addColorStop(1,'rgba(255,255,255,0)');c.fillStyle=q;c.fillRect(0,420,1080,660);c.restore();
 c.globalAlpha=ss(.3,.6,l);tx(c,'તમારા વિસ્તારના સ્થાનિક સમાચાર માટે',540,1300,62,'#20304a',{st:null,sh:0,w:700});c.globalAlpha=1;
 c.save();c.translate(540,1420);const k=pop((l-2.6)/.35)*(1+.025*Math.sin(l*7));c.scale(k,k);c.shadowColor='rgba(200,0,10,.4)';c.shadowBlur=36;c.shadowOffsetY=10;rr(c,-400,-68,800,136,68,RD);c.shadowColor='transparent';tx(c,'ફોલો કરો: ભારત સેતુ ન્યૂઝ',0,24,72,'#fff',{st:null,sh:0});c.restore();
 if(l<.25){c.fillStyle=`rgba(255,255,255,${1-l/.25})`;c.fillRect(0,0,1080,1920)}}
