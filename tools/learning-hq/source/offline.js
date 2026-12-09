/* ===================== Offline: course files on demand =====================
   The service worker (learn/sw.js) installs only the app itself. Each course file is saved for offline use the
   first time it is opened. Learners who want everything offline (for a trip, or a classroom with weak Wi-Fi)
   can save every course at once from Settings. */
const offlineBox = () => `<section class="band"><h2>Use courses offline</h2>
  <p class="small">The app works offline after your first visit. Each course is saved on this device the first time you open it, so a first visit downloads only what you use. To study any course without internet, save them all now (about ${Math.round(Object.keys(FULL).length * 0.6)} MB).</p>
  <button class="btn quiet" data-act="saveAllOffline">Save every course for offline use</button></section>`;
Object.assign(A, {
  async saveAllOffline(b){ if (!navigator.onLine) { toast('Connect to the internet first.'); return; }
    b.disabled = true; let ok = 0; const ids = Object.keys(FULL);
    for (const id of ids) { b.textContent = `Saving ${ok + 1} of ${ids.length}…`; try { const r = await fetch(FULL[id].file); if (r.ok) ok++; } catch (e) {} }
    b.disabled = false; b.textContent = 'Save every course for offline use';
    toast(ok === ids.length ? `All ${ok} courses are saved on this device.` : `${ok} of ${ids.length} courses saved. Try again for the rest.`); }
});
const _prefsOffline = V.preferences;
V.preferences = () => { const h = _prefsOffline(), mk = '<section class="band"><h2>Back up your progress</h2>'; return h.includes(mk) ? h.replace(mk, offlineBox() + mk) : h + offlineBox(); };
