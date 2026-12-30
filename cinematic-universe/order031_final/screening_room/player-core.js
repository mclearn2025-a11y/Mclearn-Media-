/* McLearn Media Screening Room — core logic (no DOM). Works in browsers and Node for tests. */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory();
  else root.ScreeningCore = factory();
})(typeof self !== 'undefined' ? self : this, function () {
  'use strict';
  var RESUME_TAIL_SECONDS = 8;   // closer than this to the end counts as finished
  var RESUME_MIN_SECONDS = 5;    // earlier than this starts from the top

  function validateManifest(m) {
    var errors = [];
    if (!m || !Array.isArray(m.chapters)) { errors.push('manifest.chapters must be an array'); return errors; }
    var ids = {};
    m.chapters.forEach(function (c, i) {
      var where = 'chapters[' + i + ']';
      if (!c.id) errors.push(where + ': missing id');
      if (ids[c.id]) errors.push(where + ': duplicate id ' + c.id);
      ids[c.id] = true;
      if (typeof c.order !== 'number') errors.push(where + ': order must be a number');
      if (['available', 'in-production', 'hidden'].indexOf(c.status) < 0) errors.push(where + ': bad status ' + c.status);
      if (c.status === 'available' && (!c.sources || (!c.sources.wide && !c.sources.vertical)))
        errors.push(where + ': available chapter needs sources.wide or sources.vertical');
    });
    return errors;
  }

  function sortedChapters(m) {
    return m.chapters.filter(function (c) { return c.status !== 'hidden'; })
      .slice().sort(function (a, b) { return a.order - b.order; });
  }

  function pickShape(viewW, viewH, pref) {
    if (pref === 'wide' || pref === 'vertical') return pref;
    return viewH > viewW * 1.15 ? 'vertical' : 'wide';
  }

  // Choose a playable source for a chapter: preferred shape, then the other shape; small copy when asked.
  function pickSource(ch, shape, preferSmall) {
    var s = ch.sources || {};
    var other = shape === 'wide' ? 'vertical' : 'wide';
    var order = preferSmall ? [shape + 'Small', shape, other + 'Small', other] : [shape, shape + 'Small', other, other + 'Small'];
    for (var i = 0; i < order.length; i++) if (s[order[i]]) return { url: s[order[i]], key: order[i] };
    return null;
  }

  // Build the Play All queue: available chapters in order, each followed by its transition (if the next chapter is available).
  function buildQueue(m, opts) {
    opts = opts || {};
    var list = sortedChapters(m).filter(function (c) { return c.status === 'available'; });
    if (opts.startId) {
      var k = list.findIndex(function (c) { return c.id === opts.startId; });
      if (k > 0) list = list.slice(k);
    }
    var q = [];
    list.forEach(function (c, i) {
      q.push({ type: 'chapter', id: c.id, chapter: c });
      var nxt = list[i + 1];
      if (opts.transitions !== false && nxt && c.transitionAfter && c.transitionAfter.to === nxt.id)
        q.push({ type: 'transition', id: c.id + '->' + nxt.id, chapter: c, transition: c.transitionAfter });
    });
    return q;
  }

  function nextIndex(queue, idx) { return idx + 1 < queue.length ? idx + 1 : -1; }

  // Resume store with injectable storage (localStorage in browsers, a Map in tests). All access guarded.
  function ResumeStore(storage, prefix) {
    this.s = storage; this.p = prefix || 'mclearn.screening.';
  }
  ResumeStore.prototype._get = function (k) { try { return this.s ? this.s.getItem(this.p + k) : null; } catch (e) { return null; } };
  ResumeStore.prototype._set = function (k, v) { try { if (this.s) this.s.setItem(this.p + k, v); } catch (e) { /* storage full or blocked */ } };
  ResumeStore.prototype.save = function (id, t, duration) {
    if (!isFinite(t) || t < 0) return;
    if (duration && t > duration - RESUME_TAIL_SECONDS) { this._set('pos.' + id, '0'); this._set('done.' + id, '1'); return; }
    this._set('pos.' + id, String(Math.floor(t)));
  };
  ResumeStore.prototype.position = function (id, duration) {
    var t = parseFloat(this._get('pos.' + id) || '0');
    if (!isFinite(t) || t < RESUME_MIN_SECONDS) return 0;
    if (duration && t > duration - RESUME_TAIL_SECONDS) return 0;
    return t;
  };
  ResumeStore.prototype.watched = function (id) { return this._get('done.' + id) === '1'; };
  ResumeStore.prototype.setPref = function (k, v) { this._set('pref.' + k, String(v)); };
  ResumeStore.prototype.getPref = function (k, d) { var v = this._get('pref.' + k); return v === null ? d : v; };

  function fmtTime(s) {
    s = Math.max(0, Math.floor(s || 0)); var m = Math.floor(s / 60), r = s % 60;
    return m + ':' + (r < 10 ? '0' : '') + r;
  }

  return { validateManifest: validateManifest, sortedChapters: sortedChapters, pickShape: pickShape, pickSource: pickSource,
    buildQueue: buildQueue, nextIndex: nextIndex, ResumeStore: ResumeStore, fmtTime: fmtTime,
    RESUME_TAIL_SECONDS: RESUME_TAIL_SECONDS, RESUME_MIN_SECONDS: RESUME_MIN_SECONDS };
});
