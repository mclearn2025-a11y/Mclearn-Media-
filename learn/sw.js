"use strict";
// McLearn Learning HQ: scoped offline learning and safe release migration.
const VERSION = "mclearn-hq-v7140-2027-01-01-prek-12";
const CORE = ["./", "./index.html", "./welcome.html", "./tour.html", "./trades-tour.html", "./ged-prep.html", "./academy.html", "./grade5.html", "./prek.html", "./credits.html", "./electives.html", "./licensing-prep.html", "./wellness.html", "./access.js", "./brand/teacher.svg", "./campus.css", "./brand/open-book-gate.webp", "./brand/open-book-gate-phone.webp", "./app-598cfc561e95.js", "./manifest.json", "./icon-192.png", "./icon-512.png", "./icon-maskable-512.png", "./apple-touch-icon.png", "./icon.svg", "./fonts/inter-latin-wght-normal.woff2", "./fonts/fraunces-latin-wght-normal.woff2", "./media.json", "./k12lessons.json"];
const PREFIX = "mclearn-hq-";
const SCOPE = new URL(self.registration.scope);
const local = url => url.origin === SCOPE.origin && url.pathname.startsWith(SCOPE.pathname);
const relative = url => url.pathname.slice(SCOPE.pathname.length);
const courseData = url => local(url) && /^(courses|languages|steps)\/[^/]+\.json$/.test(relative(url));
const eligible = req => {
  const u = new URL(req.url);
  return req.method === "GET" && local(u) && !req.headers.has("authorization") &&
    !u.searchParams.has("token") && !u.searchParams.has("access_token") &&
    !relative(u).startsWith("api/") && !relative(u).startsWith("functions/");
};
const safeResponse = (r, req) => r && r.ok && r.status === 200 &&
  !r.redirected && !/private|no-store/i.test(r.headers.get("Cache-Control") || "") &&
  (r.type === "basic" || r.type === "default") &&
  (!r.url || new URL(r.url).origin === SCOPE.origin);
async function saveResponse(cache,key,r,req){
  if(safeResponse(r,req)) try { await cache.put(key,r.clone()); } catch (_) { /* a full cache never blocks online study */ }
}
self.addEventListener("install",event=>{
  event.waitUntil((async()=>{
    const cache=await caches.open(VERSION);
    // All shell files must be present before activation. Never touch another app's caches.
    await cache.addAll(CORE);
    await self.skipWaiting();
  })());
});
self.addEventListener("activate",event=>{
  event.waitUntil((async()=>{
    const names=(await caches.keys()).filter(k=>k.startsWith(PREFIX)&&k!==VERSION);
    const fresh=await caches.open(VERSION);
    for(const key of names){
      const old=await caches.open(key);
      let safe=true, hasForeign=false;
      try{
        for(const req of await old.keys()){
          const u=new URL(req.url);
          // Prefix is shared by versions; never delete a cache containing another scope's resources.
          if(!local(u)){hasForeign=true;continue;}
          if((!courseData(u)&&!relative(u).startsWith("pics/"))||req.method!=="GET"||req.headers.has("authorization"))continue;
          if(await fresh.match(req)) continue;
          const response=await old.match(req);
          if(!response){safe=false;continue;}
          try{await fresh.put(req,response.clone());}catch(_){safe=false;}
        }
      }catch(_){safe=false;}
      if(safe&&!hasForeign)await caches.delete(key);
    }
    await self.clients.claim();
  })());
});
const offlineError=()=>new Response("This resource is not saved for offline use. Connect to the internet and open or download it first.",{status:503,headers:{"Content-Type":"text/plain; charset=utf-8","Cache-Control":"no-store"}});
async function networkFirst(req,key){
  const cache=await caches.open(VERSION);
  try{
    const r=await fetch(req,{cache:"no-cache"});
    if(r.status>=500){const hit=await cache.match(key);if(hit)return hit;}
    await saveResponse(cache,key,r,req);
    return r;
  }catch(_){return (await cache.match(key))||offlineError();}
}
async function cacheFirst(req){
  const cache=await caches.open(VERSION);
  const hit=await cache.match(req); if(hit)return hit;
  try{const r=await fetch(req);await saveResponse(cache,req,r,req);return r;}
  catch(_){return offlineError();}
}
self.addEventListener("fetch",event=>{
  const req=event.request;
  if(!eligible(req))return;
  const u=new URL(req.url), part=relative(u);
  if(req.mode==="navigate"){
    // Only known app routes get HTML fallback. Unknown paths must not become a misleading dashboard.
    const key=/^welcome(?:\.html)?\/?$/.test(part)?"./welcome.html":/^tour(?:\.html)?\/?$/.test(part)?"./tour.html":/^trades-tour(?:\.html)?\/?$/.test(part)?"./trades-tour.html":/^grade5(?:\.html)?\/?$/.test(part)?"./grade5.html":/^(?:prek|credits|grade-(?:k|[1-9]|1[0-2]))(?:\.html)?\/?$/.test(part)?"./"+part.replace(/(?:\.html)?\/?$/,"")+".html":/^electives(?:\.html)?\/?$/.test(part)?"./electives.html":/^academy(?:\.html)?\/?$/.test(part)?"./academy.html":/^ged-prep(?:\.html)?\/?$/.test(part)?"./ged-prep.html":/^licensing-prep(?:\.html)?\/?$/.test(part)?"./licensing-prep.html":/^wellness(?:\.html)?\/?$/.test(part)?"./wellness.html":
      (/^(?:index(?:\.html)?\/?)?$/.test(part)?"./index.html":null);
    if(key)event.respondWith(networkFirst(req,key));
    return;
  }
  // Mutable course data and language files refresh when connected; a migrated cached copy works offline.
  if(courseData(u)||part==="media.json"||part==="manifest.json"||part==="access.js"||part==="campus.css"){
    event.respondWith(networkFirst(req,req)); return;
  }
  // Only known public static file types are cached; no origin-wide cache match, no API responses.
  if(/^(?:app-[0-9a-f]+\.js|(?:apple-touch-icon|icon-[\w-]+)\.png|icon\.svg|(?:fonts|books\/covers|brand|pics|tour)\/[\w./-]+\.(?:woff2|png|jpg|jpeg|svg|webp|mp3))$/.test(part)) event.respondWith(cacheFirst(req));
});
