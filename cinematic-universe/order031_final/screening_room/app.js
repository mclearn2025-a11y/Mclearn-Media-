/* McLearn Media Screening Room — UI. Depends on player-core.js. */
(function () {
  'use strict';
  var C = window.ScreeningCore;
  var $ = function (id) { return document.getElementById(id); };
  var video = $('video'), frame = $('frame'), grid = $('grid'), now = $('now');
  var storage = null; try { storage = window.localStorage; storage.getItem('x'); } catch (e) { storage = null; }
  var store = new C.ResumeStore(storage);
  var manifest = null, queue = [], qi = -1, countdown = null, lastSave = 0;

  var prefs = {
    shape: store.getPref('shape', 'auto'),
    small: store.getPref('small', '0') === '1',
    auto: store.getPref('auto', '1') === '1',
    cc: store.getPref('cc', '1') === '1'
  };
  $('selShape').value = prefs.shape; $('chkSmall').checked = prefs.small; $('chkAuto').checked = prefs.auto;
  $('btnCC').setAttribute('aria-pressed', String(prefs.cc));

  function shape() { return C.pickShape(window.innerWidth, window.innerHeight, prefs.shape); }

  function renderGrid() {
    grid.innerHTML = '';
    C.sortedChapters(manifest).forEach(function (c) {
      var li = document.createElement('li');
      li.className = 'card' + (c.status !== 'available' ? ' locked' : '');
      li.dataset.id = c.id;
      var pos = store.position(c.id, c.duration), pct = c.duration ? Math.round(100 * pos / c.duration) : 0;
      var poster = document.createElement('div'); poster.className = 'poster';
      if (c.poster) poster.style.backgroundImage = 'url("' + c.poster + '")';
      var body = document.createElement('div'); body.className = 'body';
      body.innerHTML = '<span class="num"></span><span class="ttl"></span><span class="meta"></span><div class="bar"><i></i></div>';
      body.querySelector('.num').textContent = c.number || '';
      body.querySelector('.ttl').textContent = c.title;
      body.querySelector('.meta').textContent = c.status === 'available'
        ? (store.watched(c.id) ? 'Watched' : pos ? 'Resume at ' + C.fmtTime(pos) : (c.duration ? C.fmtTime(c.duration) : 'Ready'))
        : (c.note || 'Coming soon');
      body.querySelector('.bar i').style.width = pct + '%';
      var b = document.createElement('button'); b.type = 'button';
      if (c.status === 'available') { b.textContent = pos ? 'Resume' : 'Play'; b.addEventListener('click', function () { playSingle(c.id); }); }
      else { b.textContent = 'In production'; b.disabled = true; }
      body.appendChild(b); li.appendChild(poster); li.appendChild(body); grid.appendChild(li);
    });
  }

  function setTracks(ch) {
    while (video.firstChild) video.removeChild(video.firstChild);
    (ch.captions || []).forEach(function (t) {
      var tr = document.createElement('track');
      tr.kind = 'subtitles'; tr.label = t.label; tr.srclang = t.lang; tr.src = t.src; if (t.default) tr.default = true;
      video.appendChild(tr);
    });
    applyCC();
  }
  var ccForced = null;  // set when the viewer presses CC during the current chapter
  function captionsOn() {
    var it = queue[qi], burned = it && it.type === 'chapter' && it.chapter.burnedInLyrics;
    if (ccForced !== null) return ccForced;
    return prefs.cc && !burned;  // avoid doubled lyrics on chapters with lyrics in the picture
  }
  function applyCC() {
    var on = captionsOn();
    for (var i = 0; i < video.textTracks.length; i++) video.textTracks[i].mode = on ? 'showing' : 'hidden';
    $('btnCC').setAttribute('aria-pressed', String(on));
  }

  function load(item) {
    hideOverlay(); ccForced = null;
    var sh = shape();
    var src = item.type === 'chapter' ? C.pickSource(item.chapter, sh, prefs.small) : null;
    if (item.type === 'transition') {
      var url = item.transition[sh] || item.transition.wide || item.transition.vertical;
      src = url ? { url: url, key: sh } : null;
    }
    if (!src) { advance(); return; }
    var vertical = /vertical/.test(src.key) || (item.type === 'transition' && sh === 'vertical');
    frame.classList.toggle('vertical', vertical);
    $('empty').hidden = true; $('overlay').hidden = true;
    video.pause();
    if (item.type === 'chapter') setTracks(item.chapter); else while (video.firstChild) video.removeChild(video.firstChild);
    video.src = src.url;
    var resumeAt = item.type === 'chapter' ? store.position(item.chapter.id, item.chapter.duration) : 0;
    video.addEventListener('loadedmetadata', function once() {
      video.removeEventListener('loadedmetadata', once);
      if (resumeAt) { try { video.currentTime = resumeAt; } catch (e) {} }
      applyCC();
    });
    var p = video.play(); if (p && p.catch) p.catch(function () { /* autoplay blocked: user presses play */ });
    now.textContent = item.type === 'chapter'
      ? 'Now playing · ' + (item.chapter.number ? item.chapter.number + ' — ' : '') + item.chapter.title + (resumeAt ? ' (resumed at ' + C.fmtTime(resumeAt) + ')' : '')
      : 'Transition';
    markPlaying(item.type === 'chapter' ? item.chapter.id : null);
  }

  function markPlaying(id) {
    Array.prototype.forEach.call(grid.children, function (li) { li.classList.toggle('playing', li.dataset.id === id); });
  }

  function playSingle(id) { queue = C.buildQueue(manifest, { startId: id }); qi = 0; load(queue[0]); }
  function playAll() {
    queue = C.buildQueue(manifest, {});
    if (!queue.length) { now.textContent = 'No chapters are ready yet.'; return; }
    qi = 0; load(queue[0]);
  }

  function advance() {
    var n = C.nextIndex(queue, qi);
    if (n < 0) { now.textContent = 'End of available chapters.'; markPlaying(null); renderGrid(); return; }
    qi = n; load(queue[qi]);
  }

  function upNext() {
    var n = C.nextIndex(queue, qi);
    if (n < 0 || !prefs.auto) { advance(); return; }
    if (queue[n].type === 'transition') { advance(); return; }  // transitions roll straight on
    var ch = queue[n].chapter, left = manifest.autoNextSeconds || 6;
    $('ovTitle').textContent = (ch.number ? ch.number + ' — ' : '') + ch.title;
    $('overlay').hidden = false;
    var tick = function () { $('ovCount').textContent = 'Starting in ' + left + 's'; if (left-- <= 0) { hideOverlay(); advance(); } };
    tick(); countdown = setInterval(tick, 1000);
  }
  function hideOverlay() { if (countdown) clearInterval(countdown); countdown = null; $('overlay').hidden = true; }

  video.addEventListener('timeupdate', function () {
    var it = queue[qi]; if (!it || it.type !== 'chapter') return;
    var t = Date.now(); if (t - lastSave < 2000) return; lastSave = t;
    store.save(it.chapter.id, video.currentTime, video.duration || it.chapter.duration);
  });
  video.addEventListener('pause', function () { var it = queue[qi]; if (it && it.type === 'chapter') store.save(it.chapter.id, video.currentTime, video.duration); });
  video.addEventListener('ended', function () {
    var it = queue[qi]; if (it && it.type === 'chapter') store.save(it.chapter.id, video.duration, video.duration);
    renderGrid(); upNext();
  });
  video.addEventListener('error', function () { now.textContent = 'This file could not be played. Check that it is in the media folder.'; });

  $('btnPlayAll').addEventListener('click', playAll);
  $('btnNext').addEventListener('click', function () { hideOverlay(); advance(); });
  $('btnPrev').addEventListener('click', function () { hideOverlay(); if (qi > 0) { qi--; if (queue[qi].type === 'transition' && qi > 0) qi--; load(queue[qi]); } });
  $('btnCC').addEventListener('click', function () {
    var on = !captionsOn(); ccForced = on;
    var it = queue[qi]; if (!(it && it.chapter && it.chapter.burnedInLyrics)) { prefs.cc = on; store.setPref('cc', on ? 1 : 0); }
    applyCC();
  });
  $('selShape').addEventListener('change', function () { prefs.shape = this.value; store.setPref('shape', this.value); if (queue[qi]) load(queue[qi]); });
  $('chkSmall').addEventListener('change', function () { prefs.small = this.checked; store.setPref('small', this.checked ? 1 : 0); if (queue[qi]) load(queue[qi]); });
  $('chkAuto').addEventListener('change', function () { prefs.auto = this.checked; store.setPref('auto', this.checked ? 1 : 0); });
  $('ovPlay').addEventListener('click', function () { hideOverlay(); advance(); });
  $('ovCancel').addEventListener('click', hideOverlay);
  $('btnFS').addEventListener('click', function () {
    var el = frame;
    if (document.fullscreenElement) { document.exitFullscreen(); return; }
    if (el.requestFullscreen) el.requestFullscreen().catch(function () {});
    else if (video.webkitEnterFullscreen) video.webkitEnterFullscreen();  // iPhone Safari
  });
  document.addEventListener('keydown', function (e) {
    if (e.target && /INPUT|SELECT|TEXTAREA/.test(e.target.tagName)) return;
    if (e.key === ' ' || e.key === 'k') { e.preventDefault(); video.paused ? video.play() : video.pause(); }
    else if (e.key === 'f') $('btnFS').click();
    else if (e.key === 'c') $('btnCC').click();
    else if (e.key === 'n') $('btnNext').click();
  });

  fetch('chapters.json', { cache: 'no-store' }).then(function (r) { return r.json(); }).then(function (m) {
    var errs = C.validateManifest(m);
    if (errs.length) { now.textContent = 'Chapter list has problems: ' + errs.join('; '); return; }
    manifest = m; renderGrid();
  }).catch(function () { now.textContent = 'Could not load chapters.json. Open this folder through a local web server.'; });
})();
