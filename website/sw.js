// Keeps a copy of the site for weak or missing internet. Shows a news notification on the phone, and opens the news when it is touched. Only a short list of what arrived is kept on the phone, for the check page (#test).
const C='bs-site2';
addEventListener('install',e=>{skipWaiting();e.waitUntil(caches.open(C).then(c=>Promise.allSettled(['./','app.html','videos.json','ads.json','map.js','art.js','gyan.json','stats.js','guj.woff2','lat.woff2','logo.webp','icon-192.png','ny/2027.webp'].map(u=>c.add(u)))))});addEventListener('activate',e=>e.waitUntil(Promise.all([clients.claim(),caches.delete('bs-site')])));
// Without internet, or when it is very slow, the last copy kept on the phone is shown. With internet the newest always comes first: pages and scripts are asked for afresh (no-cache), or a new version would show up to 10 minutes late, half old and half new.
// A page that has moved to another address (the site's own domain) is handed on as it is, so that the browser follows it.
addEventListener('fetch',e=>{const q=e.request,u=new URL(q.url);if(q.method!=='GET'||!u.href.startsWith(registration.scope)||/(version|push)\.json$|sw\.js$|\.mp3$/.test(u.pathname))return;
 e.respondWith((async()=>{const c=await caches.open(C),k=u.origin+u.pathname,net=(q.mode==='navigate'?fetch(u.href,{cache:'no-cache',redirect:'manual'}):/(\/|\.js|\.json|app\.html)$/.test(u.pathname)?fetch(u.href,{cache:'no-cache'}):fetch(q)).then(r=>{if(r.ok&&r.status===200)e.waitUntil(c.put(k,r.clone()).catch(()=>{}));return r}),old=await c.match(k);if(!old)return net;
  return Promise.race([net.catch(()=>old),new Promise(z=>setTimeout(z,6e3,old))])})())});
const note=async t=>{const c=await caches.open('bs-push'),o=await(await c.match('log'))?.json()||[];await c.put('log',new Response(JSON.stringify([[Date.now(),t],...o].slice(0,8))))};
addEventListener('push',e=>{let d={};try{d=e.data.json()}catch{}
 e.waitUntil(note(d.title||'?').catch(()=>{}));
 e.waitUntil(registration.showNotification(d.title||'ભારત સેતુ ન્યૂઝ',{body:d.body||'',icon:'icon-192.png',badge:'badge.png',image:d.image,tag:d.tag,renotify:!!d.tag,lang:'gu',data:{url:d.url||'./'}}))});
// The channel's tune: a page that is open plays it. A phone that is asleep rings with its own sound, browsers allow no other.
const tune=c=>c.postMessage('tune');
addEventListener('push',e=>e.waitUntil(clients.matchAll({type:'window'}).then(l=>{const c=l.find(c=>c.visibilityState==='visible'&&c.url.startsWith(registration.scope));if(c)tune(c)})));
addEventListener('notificationclick',e=>{e.notification.close();const U=new URL(e.notification.data.url,registration.scope);if(U.href.startsWith(registration.scope)&&/\/(index\.html)?$/.test(U.pathname))U.pathname=new URL('app.html',registration.scope).pathname;const u=U.href,A=new URL('app.html',registration.scope).href;
 e.waitUntil((async()=>{if(u.startsWith(registration.scope)){const w=(await clients.matchAll({type:'window'})).find(c=>c.url.startsWith(A));if(w){if(u.includes('#'))await w.navigate(u).catch(()=>{});tune(w);return w.focus()}U.searchParams.set('n','1')}return clients.openWindow(U.href)})())});
