"use strict";
// Offline support for McLearn Media Learning HQ. Bump VERSION on every release.
const VERSION = "mclearn-hq-v307-2026-12-14-trades-keep-separate";
const CORE = ["./", "./index.html", "./welcome.html", "./app-54de5c9039ed.js", "./manifest.json", "./icon-192.png", "./icon-512.png", "./icon-maskable-512.png", "./apple-touch-icon.png", "./icon.svg", "./fonts/inter-latin-wght-normal.woff2", "./fonts/fraunces-latin-wght-normal.woff2", "./media.json"];
// Course files (courses/ and languages/) are not downloaded at install. Each one is cached the first time a learner opens it, and courses
// already cached are carried into the new cache on every update, so offline study keeps working.

self.addEventListener("install", e => {
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(CORE)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => {
  e.waitUntil((async () => {
    const keys = (await caches.keys()).filter(k => k !== VERSION), fresh = await caches.open(VERSION);
    for (const k of keys) {
      if (!k.startsWith("mclearn-hq-")) continue;
      const old = await caches.open(k);
      for (const req of await old.keys()) {
        if (!/\/(courses|languages)\/[^/]+\.json$/.test(new URL(req.url).pathname) || await fresh.match(req)) continue;
        try { const r = await fetch(req, {cache: "no-store"}); if (r && r.ok) await fresh.put(req, r); else { const o = await old.match(req); if (o) await fresh.put(req, o); } }
        catch (err) { const o = await old.match(req); if (o) await fresh.put(req, o); }
      }
    }
    await Promise.all(keys.map(k => caches.delete(k)));
    await self.clients.claim();
  })());
});
// Network first for the page so updates arrive; cache first for everything else.
self.addEventListener("fetch", e => {
  const req = e.request;
  const url = new URL(req.url);
  if (req.method !== "GET" || url.origin !== self.location.origin || url.pathname.startsWith("/api/")) return;
  // Lesson videos list: network first, so new videos show up without an app update.
  if (url.pathname.endsWith("/media.json")) {
    e.respondWith(fetch(req).then(r => { if (r && r.ok) { const copy = r.clone(); caches.open(VERSION).then(c => c.put(req, copy)); } return r; }).catch(() => caches.match(req)));
    return;
  }
  if (req.mode === "navigate") {
    // The front page (welcome.html, or /welcome once the host drops .html) is kept under its own name, never as the app.
    const key = /\/welcome(\.html)?$/.test(url.pathname) ? "./welcome.html" : "./index.html";
    e.respondWith(fetch(req).then(r => { if (r && r.ok && !r.redirected) { const copy = r.clone(); caches.open(VERSION).then(c => c.put(key, copy)); } return r; })
      .catch(() => caches.match(key).then(hit => hit || caches.match("./index.html"))));
    return;
  }
  e.respondWith(caches.match(req).then(hit => hit || fetch(req).then(r => {
    if (r && r.ok) { const copy = r.clone(); caches.open(VERSION).then(c => c.put(req, copy)); }
    return r;
  })));
});
