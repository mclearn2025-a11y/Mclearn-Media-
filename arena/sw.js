// McLearn Arena-only service worker. Do not delete caches used by other McLearn apps.
const C = 'mcl-arena-v9-cup-rc1';
// Large artwork (arena-v8-art*.webp) is not precached: it is cached on first use by the fetch handler below,
// so installing the app offline shell stays light on phone connections.
const CORE = ['/arena/', '/arena/icon-192.png','/arena/icon-512.png','/arena/manifest.webmanifest','/arena/arena-v8.css','/arena/arena-southern.css','/arena/arena-v8.js','/arena/arena-v8-ui.js'];
self.addEventListener('install', e => e.waitUntil(caches.open(C).then(c => c.addAll(CORE)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith('mcl-arena-')&&k!==C).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{
 const r=e.request;if(r.method!=='GET')return;
 const u=new URL(r.url), same=u.origin===location.origin&&(u.pathname==='/arena'||u.pathname.startsWith('/arena/')), cdn=/^(fonts\.(googleapis|gstatic)\.com|cdnjs\.cloudflare\.com)$/.test(u.host);
 if(!same&&!cdn)return;
 const key=same&&r.mode==='navigate'?'/arena/':r;
 const store=async res=>{if(same&&r.mode==="navigate"&&res.status===503){const c=await caches.open(C);return (await c.match(key))||res} if(res.ok||res.type==='opaque'){const c=await caches.open(C);await c.put(key,res.clone())}return res};
 if(same)e.respondWith(fetch(r).then(store).catch(async()=>{const c=await caches.open(C);return await c.match(key)||new Response('Unavailable offline',{status:503,headers:{'content-type':'text/plain'}})}));
 else e.respondWith(caches.open(C).then(c=>c.match(key)).then(x=>x||fetch(r).then(store)).catch(()=>new Response('',{status:503})));
});

