/* ===================== Pass rules for every page (gatekit.js) =====================
   One copy, used by the app, the Academy, the Grade 5 page and the electives page (pasted in when each is built).
   Levels: under 80 Review and retry, 80-89 Passed, 90-99 Mastered, 100 Excellence.
   Move-ahead record: a parent or instructor with the PIN can open a class. Every one is kept, with who, role, reason and
   date. Undoing one keeps it in the list and adds who undid it. Kept in this browser only, key mclearn_overrides_v1.
   The PIN is the home school parent PIN when one is set there, or one set here. It keeps children on task. It is not
   strong security: anyone who can clear this browser's data can clear it. */
const MLGate = (() => {
  const KEY = 'mclearn_overrides_v1', PIN = 'mclearn_grownup_pin_v1', APP = 'mclearn_learning_headquarters_v1';
  const read = (k, d) => { try { const v = JSON.parse(localStorage.getItem(k) || 'null'); return v && typeof v === 'object' ? v : d; } catch (e) { return d; } };
  const write = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); return true; } catch (e) { return false; } };
  const sane = l => (Array.isArray(l) ? l : []).filter(r => r && typeof r === 'object' && typeof r.key === 'string' && typeof r.scope === 'string' && typeof r.id === 'string').slice(0, 5000);
  let raw0 = null, set0 = new Set();
  const list = () => sane(read(KEY, []));
  const openSet = () => { let raw = ''; try { raw = localStorage.getItem(KEY) || ''; } catch (e) {} if (raw !== raw0) { raw0 = raw; set0 = new Set(list().filter(r => !r.undone).map(r => r.scope + '|' + r.key + '|' + (r.who || 'me'))); } return set0; };   // read again only when the saved list changes
  const hash = async (pin, salt) => { const b = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(salt + ':' + pin)); return [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join(''); };
  const pins = () => { const h = (read(APP, {}).home) || {}, p = read(PIN, {}), o = []; if (h.pinHash) o.push([h.pinHash, h.pinSalt]); else if (p.h) o.push([p.h, p.s]); return o; };
  const uid = () => Date.now().toString(36) + Math.random().toString(36).slice(2, 8), T = (v, n) => String(v == null ? '' : v).trim().slice(0, n);
  return {
    PASS:80,
    level:(p, es) => { p = Math.floor(+p || 0); return p >= 100 ? {id:'excellence', i:'★★', t:es ? 'Excelencia' : 'Excellence'} : p >= 90 ? {id:'mastered', i:'★', t:es ? 'Dominada' : 'Mastered'} : p >= 80 ? {id:'passed', i:'✓', t:es ? 'Aprobada' : 'Passed'} : {id:'review', i:'', t:es ? 'Repasa e inténtalo otra vez' : 'Review and retry'}; },
    badge(p, es){ const l = this.level(p, es); return (l.i ? l.i + ' ' : '') + l.t; },
    pct:(n, of) => of ? Math.floor(100 * n / of + 1e-9) : 0,
    list,
    has:(scope, key, who) => openSet().has(scope + '|' + key + '|' + (who || 'me')),
    pinSet:() => pins().length > 0,
    async check(pin){ for (const [h, s] of pins()) if (await hash(T(pin, 8), s) === h) return true; return false; },
    async make(pin){ if (!/^\d{4,8}$/.test(T(pin, 9)) || pins().length) return false; const s = uid(); return write(PIN, {h:await hash(T(pin, 8), s), s}); },
    /* rec: {scope, key, title, who, learner, by, role, why}. Returns '' or what is missing. */
    async add(rec, pin){
      if (!globalThis.crypto || !crypto.subtle) return 'This browser cannot check a PIN here.';
      if (T(rec.by, 60).length < 2) return 'Enter your name.'; if (T(rec.why, 300).length < 4) return 'Say why, in a few words.';
      if (!pins().length) { if (!await this.make(pin)) return 'Choose a PIN of 4 to 8 digits.'; } else if (!await this.check(pin)) return 'That PIN is not right.';
      if (this.has(rec.scope, rec.key, rec.who)) return 'This class is already open.';
      const l = list(); l.push({id:uid(), at:new Date().toISOString(), scope:rec.scope, key:rec.key, title:T(rec.title, 160), who:rec.who || 'me', learner:T(rec.learner, 60), by:T(rec.by, 60), role:rec.role === 'Instructor' ? 'Instructor' : 'Parent', why:T(rec.why, 300)});
      return write(KEY, l) ? '' : 'This browser did not save it.'; },
    async undo(id, by, pin){ if (T(by, 60).length < 2) return 'Enter your name.'; if (!await this.check(pin)) return 'That PIN is not right.'; const l = list(), r = l.find(x => x.id === id); if (!r || r.undone) return 'That was not found.'; r.undone = {at:new Date().toISOString(), by:T(by, 60)}; return write(KEY, l) ? '' : 'This browser did not save it.'; },
    /* Restoring a backup adds its records and never removes one. */
    merge(l){ const a = list(), ids = new Set(a.map(r => r.id)); return write(KEY, sane(a.concat(sane(l).filter(r => !ids.has(r.id))))); },
    form:(id, es) => `<details class="mlg"><summary>${es ? 'Para un padre, madre o instructor: abrir esta clase' : 'For a parent or instructor: open this class'}</summary><form data-mlg="${id}"><p>${es ? 'Úsalo si ya viste que el estudiante sabe esto. Quedará en el historial. No cuenta como una prueba aprobada.' : 'Use this if you have seen the learner do this work another way. It is kept in the history. It does not count as a passed test.'}</p>
      <label>${es ? 'Tu nombre' : 'Your name'} <input name="by" autocomplete="name" maxlength="60" required></label>
      <label>${es ? 'Eres' : 'You are the'} <select name="role"><option value="Parent">${es ? 'Padre, madre o tutor' : 'Parent or guardian'}</option><option value="Instructor">${es ? 'Instructor' : 'Instructor'}</option></select></label>
      <label>${es ? 'Motivo' : 'Reason'} <input name="why" maxlength="300" required></label>
      <label>${pins().length ? (es ? 'PIN de adulto' : 'Grown-up PIN') : (es ? 'Crea un PIN de adulto (4 a 8 números)' : 'Make a grown-up PIN (4 to 8 digits)')} <input name="pin" type="password" inputmode="numeric" autocomplete="off" maxlength="8" required></label>
      <button class="btn">${es ? 'Abrir la clase' : 'Open the class'}</button> <span class="mlg-msg" role="status"></span></form></details>`
  };
})();
