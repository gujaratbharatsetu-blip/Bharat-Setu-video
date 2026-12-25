// Shows a news notification on the phone, and opens the news when it is touched. Only a short list of what arrived is kept on the phone, for the check page (#test).
addEventListener('install',()=>skipWaiting());addEventListener('activate',e=>e.waitUntil(clients.claim()));
const note=async t=>{const c=await caches.open('bs-push'),o=await(await c.match('log'))?.json()||[];await c.put('log',new Response(JSON.stringify([[Date.now(),t],...o].slice(0,8))))};
addEventListener('push',e=>{let d={};try{d=e.data.json()}catch{}
 e.waitUntil(note(d.title||'?').catch(()=>{}));
 e.waitUntil(registration.showNotification(d.title||'ભારત સેતુ ન્યૂઝ',{body:d.body||'',icon:'icon-192.png',badge:'badge.png',image:d.image,tag:d.tag,renotify:!!d.tag,lang:'gu',data:{url:d.url||'./'}}))});
addEventListener('notificationclick',e=>{e.notification.close();const u=new URL(e.notification.data.url,registration.scope).href;
 e.waitUntil((async()=>{if(u.startsWith(registration.scope)){const w=(await clients.matchAll({type:'window'})).find(c=>c.url.startsWith(registration.scope));if(w)return w.focus()}return clients.openWindow(u)})())});
