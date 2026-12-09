"use strict";
// Offline support for McLearn Media Learning HQ. Bump VERSION on every release.
const VERSION = "mclearn-hq-v121-2026-12-09-crosswalk";
const CORE = ["./", "./index.html", "./manifest.json", "./icon-192.png", "./icon-512.png", "./icon-maskable-512.png", "./apple-touch-icon.png", "./fonts/inter-latin-wght-normal.woff2", "./fonts/fraunces-latin-wght-normal.woff2", "./media.json", "./courses/praxis5358.json", "./courses/praxis5412.json", "./courses/praxis5362.json", "./courses/praxis5355.json", "./courses/act.json", "./courses/sat.json", "./courses/entrepreneurship.json", "./courses/filmmaking.json", "./courses/music.json", "./courses/publishing.json", "./courses/ai.json", "./courses/leadership.json", "./courses/for890.json", "./courses/praxis_plt.json", "./courses/praxis5752.json", "./courses/praxis5205.json", "./courses/workkeys.json"];

self.addEventListener("install", e => {
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(CORE)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== VERSION).map(k => caches.delete(k)))).then(() => self.clients.claim()));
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
    e.respondWith(fetch(req).then(r => { const copy = r.clone(); caches.open(VERSION).then(c => c.put("./index.html", copy)); return r; })
      .catch(() => caches.match("./index.html")));
    return;
  }
  e.respondWith(caches.match(req).then(hit => hit || fetch(req).then(r => {
    if (r && r.ok) { const copy = r.clone(); caches.open(VERSION).then(c => c.put(req, copy)); }
    return r;
  })));
});
