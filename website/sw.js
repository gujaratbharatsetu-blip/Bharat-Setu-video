// Shows a news notification on the phone, and opens the news when it is touched. Nothing is stored or cached here.
addEventListener('install',()=>skipWaiting());addEventListener('activate',e=>e.waitUntil(clients.claim()));
addEventListener('push',e=>{let d={};try{d=e.data.json()}catch{}
 e.waitUntil(registration.showNotification(d.title||'ભારત સેતુ ન્યૂઝ',{body:d.body||'',icon:'icon-192.png',badge:'badge.png',image:d.image,tag:d.tag,renotify:!!d.tag,lang:'gu',data:{url:d.url||'./'}}))});
addEventListener('notificationclick',e=>{e.notification.close();const u=new URL(e.notification.data.url,registration.scope).href;
 e.waitUntil((async()=>{if(u.startsWith(registration.scope)){const w=(await clients.matchAll({type:'window'})).find(c=>c.url.startsWith(registration.scope));if(w)return w.focus()}return clients.openWindow(u)})())});
