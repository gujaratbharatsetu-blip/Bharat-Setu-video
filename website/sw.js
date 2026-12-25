// Keeps a copy of the site for weak or missing internet. Shows a news notification on the phone, and opens the news when it is touched. Only a short list of what arrived is kept on the phone, for the check page (#test).
const C='bs-site';
addEventListener('install',e=>{skipWaiting();e.waitUntil(caches.open(C).then(c=>Promise.allSettled(['./','videos.json','ads.json','map.js','stats.js','guj.woff2','lat.woff2','logo.webp','icon-192.png'].map(u=>c.add(u)))))});addEventListener('activate',e=>e.waitUntil(clients.claim()));
// Without internet, or when it is very slow, the last copy kept on the phone is shown. With internet the newest always comes first.
addEventListener('fetch',e=>{const q=e.request,u=new URL(q.url);if(q.method!=='GET'||!u.href.startsWith(registration.scope)||/(version|push)\.json$|sw\.js$/.test(u.pathname))return;
 e.respondWith((async()=>{const c=await caches.open(C),k=u.origin+u.pathname,net=fetch(q).then(r=>{if(r.ok&&r.status===200)e.waitUntil(c.put(k,r.clone()).catch(()=>{}));return r}),old=await c.match(k);if(!old)return net;
  return Promise.race([net.catch(()=>old),new Promise(z=>setTimeout(z,6e3,old))])})())});
const note=async t=>{const c=await caches.open('bs-push'),o=await(await c.match('log'))?.json()||[];await c.put('log',new Response(JSON.stringify([[Date.now(),t],...o].slice(0,8))))};
addEventListener('push',e=>{let d={};try{d=e.data.json()}catch{}
 e.waitUntil(note(d.title||'?').catch(()=>{}));
 e.waitUntil(registration.showNotification(d.title||'ભારત સેતુ ન્યૂઝ',{body:d.body||'',icon:'icon-192.png',badge:'badge.png',image:d.image,tag:d.tag,renotify:!!d.tag,lang:'gu',data:{url:d.url||'./'}}))});
addEventListener('notificationclick',e=>{e.notification.close();const u=new URL(e.notification.data.url,registration.scope).href;
 e.waitUntil((async()=>{if(u.startsWith(registration.scope)){const w=(await clients.matchAll({type:'window'})).find(c=>c.url.startsWith(registration.scope));if(w){if(u.includes('#'))await w.navigate(u).catch(()=>{});return w.focus()}}return clients.openWindow(u)})())});
