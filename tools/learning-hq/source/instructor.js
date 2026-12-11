/* ===================== Instructor Studio =====================
   Write, edit, review and publish McLearn courses in the browser, without touching code.
   - Drafts live on this device (localStorage key STUDIO_KEY, apart from learner progress and backups).
   - Start a course from scratch, copy any course in the catalog, or import a course file.
   - "Preview as a learner" opens the draft with the real course screens.
   - The review checklist follows COURSE-STANDARD.md; problems that would break the course block publishing.
   - Publishing (signed-in instructors only) stores the course on the McLearn server (functions/api, table "studio").
     Every visitor's app then lists it, or uses it in place of the built-in course it updates. No rebuild needed.
   - "Download course file" gives the same JSON as learn/courses/<id>.json for a permanent home in the repository. */
I.instructor = '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/><path d="M4 4h7M4 8h4"/>';
NAV.push(['instructor', 'Instructor Studio']);
const STUDIO_KEY = 'mclearn_studio_v1', STUDIO_PUB_KEY = 'mclearn_studio_pub_v1', STUDIO_CACHE = 'mclearn-studio-courses';
const IS = {drafts:{}, page:0, q:'', open:null, me:null, people:null, busy:false, bulk:'', importMsg:''};
try { IS.drafts = (JSON.parse(localStorage.getItem(STUDIO_KEY) || '{}') || {}).drafts || {}; } catch (e) {}
let stTimer = null, stQTimer = null;
function stSave(now){
  clearTimeout(stTimer);
  const w = () => { try { localStorage.setItem(STUDIO_KEY, JSON.stringify({drafts:IS.drafts})); } catch (e) { toast('This device is out of space for course drafts. Download a draft file, then delete drafts you no longer need.'); } };
  if (now) w(); else stTimer = setTimeout(w, 500);
}
const stDraft = id => IS.drafts[id] || null;
const stWords = t => String(t || '').trim() ? String(t).trim().split(/\s+/).length : 0;

/* ---------- Text formats authors type ---------- */
const FMT = {
  lines:{out:v => (v || []).join('\n'), in:t => t.split('\n').map(x => x.trim()).filter(Boolean)},
  csv:{out:v => (v || []).join(', '), in:t => t.split(',').map(x => x.trim()).filter(Boolean)},
  refs:{out:v => (v || []).map(r => r[1] ? r[0] + ' | ' + r[1] : r[0]).join('\n'), in:t => t.split('\n').map(x => x.trim()).filter(Boolean).map(x => { const k = x.lastIndexOf('|'); return k < 0 ? (/^https?:\/\//.test(x) ? [x, x] : [x, '']) : [x.slice(0, k).trim(), x.slice(k + 1).trim()]; })},
  terms:{out:v => (v || []).map(x => x.t + ': ' + x.d).join('\n'), in:t => t.split('\n').map(x => x.trim()).filter(Boolean).map(x => { const k = x.indexOf(':'); return k < 0 ? {t:x, d:''} : {t:x.slice(0, k).trim(), d:x.slice(k + 1).trim()}; })},
  practice:{out:v => (v || []).map(x => 'Task: ' + x.task + '\nAnswer: ' + (x.answer || '')).join('\n\n'),
    in:t => t.split(/\n\s*\n/).map(b => b.trim()).filter(Boolean).map(b => { const m = b.match(/^Task:\s*([\s\S]*?)(?:\nAnswer:\s*([\s\S]*))?$/i); return m ? {task:m[1].trim(), answer:(m[2] || '').trim()} : {task:b, answer:''}; })},
  quiz:{out:v => qText(v || []), in:t => parseQs(t).qs},
  num:{out:v => v == null ? '' : String(v), in:t => Math.max(0, Math.round(+t) || 0)},
  text:{out:v => v == null ? '' : String(v), in:t => t}
};
/* Question block format:
   Q: question text
   A) choice
   *B) correct choice (a star marks the right answer)
   Why: explanation
   Category: optional category */
function qText(qs){
  return qs.map(q => `Q: ${q.q}\n${q.choices.map((c, k) => (k === q.answer ? '*' : '') + 'ABCDEF'[k] + ') ' + c).join('\n')}\nWhy: ${q.explanation || ''}${q.category ? '\nCategory: ' + q.category : ''}`).join('\n\n');
}
function parseQs(t){
  const qs = [], bad = [];
  String(t || '').split(/\n\s*\n(?=\s*(?:\d+[.)]\s*)?Q:)/i).map(b => b.trim()).filter(Boolean).forEach((b, n) => {
    const q = {q:'', choices:[], answer:-1, explanation:'', category:''}; let cur = null;
    b.split('\n').forEach(line => { const x = line.trim(); let m;
      if ((m = x.match(/^(?:\d+[.)]\s*)?Q:\s*(.*)$/i))) { q.q = m[1]; cur = 'q'; }
      else if ((m = x.match(/^(\*)?\s*([A-F])[).:]\s*(.*)$/))) { if (m[1]) q.answer = q.choices.length; q.choices.push(m[3].replace(/\s*\*$/, '')); if (/\s\*$/.test(m[3])) q.answer = q.choices.length - 1; cur = 'c'; }
      else if ((m = x.match(/^(?:Why|Explanation):\s*(.*)$/i))) { q.explanation = m[1]; cur = 'w'; }
      else if ((m = x.match(/^Category:\s*(.*)$/i))) { q.category = m[1]; cur = null; }
      else if ((m = x.match(/^Answer:\s*([A-F])\b/i))) { q.answer = 'ABCDEF'.indexOf(m[1].toUpperCase()); }
      else if (x && cur === 'q') q.q += ' ' + x;
      else if (x && cur === 'w') q.explanation += ' ' + x;
      else if (x && cur === 'c' && q.choices.length) q.choices[q.choices.length - 1] += ' ' + x; });
    if (!q.category) delete q.category;
    if (q.q && q.choices.length >= 2 && q.answer >= 0 && q.answer < q.choices.length) qs.push(q); else bad.push(n + 1);
  });
  return {qs, bad};
}

/* ---------- Draft model ---------- */
const STD_STATUS = 'McLearn Media course written in Instructor Studio. Not yet reviewed by a subject expert.';
const blankLesson = () => ({title:'New lesson', objective:'', content:'', example:'', terms:[], apply:'', quiz:[], deeper:'', practice:[], sources:[]});
function newDraft(o){
  const id = 'd' + uid();
  return {id, base:null, pubId:null, title:'Untitled course', division:'original', category:'McLearn original', level:'Beginner', tagline:'', description:'', objectives:[], tags:[], refs:[],
    finalTest:{count:30, note:'A mixed review of the whole course. Aim for 80 percent before you call the course done.'}, reviewStatus:STD_STATUS, reviewed:localDay(), reviewer:'',
    units:[{title:'Unit 1', summary:'', lessons:[blankLesson()]}], questions:[], passages:null, keep:{}, raw:{}, created:new Date().toISOString(), updated:new Date().toISOString(), ...(o || {})};
}
const KEEP = ['outline', 'blueprint', 'written', 'legalNotice', 'bankSegments', 'schema'];
function draftFromCourse(c, asUpdate){
  const strip = l => { const {min, unit, ...x} = l; return JSON.parse(JSON.stringify(x)); };
  const units = c.units ? c.units.map(u => ({title:u.title, summary:u.summary || '', lessons:u.lessons.map(strip)})) : [{title:'Lessons', summary:'', lessons:c.lessons.map(strip)}];
  const keep = {}; KEEP.forEach(k => { if (c[k] != null) keep[k] = JSON.parse(JSON.stringify(c[k])); });
  return newDraft({base:asUpdate ? c.id : null, pubId:asUpdate ? null : null, title:asUpdate ? c.title : c.title + ' (copy)', division:c.division || 'original', category:c.category || '', level:c.level || '',
    tagline:c.tagline || '', description:c.description || '', objectives:[...(c.objectives || [])], tags:[...(c.tags || [])], refs:(c.refs || []).map(r => [...r]),
    finalTest:c.finalTest ? {...c.finalTest} : null, reviewStatus:c.reviewStatus || STD_STATUS, reviewed:c.reviewed || localDay(), units,
    questions:JSON.parse(JSON.stringify(c.questions || [])), passages:c.passages ? JSON.parse(JSON.stringify(c.passages)) : null, keep,
    baseQ:asUpdate ? (c.questions || []).map(q => q.q) : null, baseL:asUpdate ? c.lessons.length : null});
}
/* The published course file: same shape as learn/courses/<id>.json, plus the catalog card fields. */
function compile(d){
  const units = d.units.map(u => ({title:u.title, summary:u.summary || '', lessons:u.lessons.map(l => { const o = {}; Object.entries(l).forEach(([k, v]) => { if (v === '' || v == null || (Array.isArray(v) && !v.length)) return; o[k] = v; }); return o; })}));
  return {...d.keep, id:d.base || d.pubId || d.id, schema:1, title:d.title, tagline:d.tagline, description:d.description, division:d.division, category:d.category, level:d.level, tags:d.tags,
    objectives:d.objectives, refs:d.refs, reviewed:d.reviewed, reviewStatus:d.reviewStatus + (d.reviewer ? ' Reviewed by ' + d.reviewer + '.' : ''), finalTest:d.finalTest && d.finalTest.count ? d.finalTest : null,
    units, questions:d.questions, ...(d.passages ? {passages:d.passages} : {})};
}
function setPath(o, path, v){ const ks = path.split('.'); let x = o; for (let i = 0; i < ks.length - 1; i++) { if (x[ks[i]] == null) x[ks[i]] = /^\d+$/.test(ks[i + 1]) ? [] : {}; x = x[ks[i]]; } x[ks[ks.length - 1]] = v; }
function getPath(o, path){ return path.split('.').reduce((x, k) => x == null ? x : x[k], o); }

/* ---------- Review checklist (COURSE-STANDARD.md) ---------- */
function review(d){
  const errs = [], warns = [], oks = [], L = d.units.flatMap((u, ui) => u.lessons.map((l, li) => ({l, ui, li}))), acad = d.division === 'academic', nq = d.questions.length;
  const where = x => `Unit ${x.ui + 1}, lesson ${x.li + 1}`;
  if (!d.title.trim() || d.title === 'Untitled course') errs.push('Give the course a title.');
  if (!L.length) errs.push('Add at least one lesson.');
  L.forEach(x => { if (!String(x.l.title || '').trim()) errs.push(where(x) + ' needs a title.'); if (!String(x.l.content || '').trim()) errs.push(`${where(x)} ("${x.l.title}") has no lesson text.`); });
  d.questions.forEach((q, i) => { if (!String(q.q || '').trim() || (q.choices || []).length < 2 || q.choices.some(c => !String(c).trim()) || !(q.answer >= 0 && q.answer < q.choices.length)) errs.push(`Bank question ${i + 1} needs a question, at least two filled-in choices and a marked answer.`); });
  if (d.base && d.baseQ) {
    if (nq < d.baseQ.length) errs.push(`This updates a live course whose bank has ${d.baseQ.length} questions. Learners' history is kept by question position, so never delete questions: fix them in place and add new ones at the end.`);
    const changed = d.baseQ.filter((s, i) => d.questions[i] && d.questions[i].q !== s).length;
    if (changed) warns.push(`${changed} existing question${changed === 1 ? '' : 's'} changed wording. That is fine for fixes, but don't swap in a different question at the same position.`);
    if (d.baseL != null && L.length !== d.baseL) warns.push(`The live course has ${d.baseL} lessons and this draft has ${L.length}. Learners' finished lessons are kept by position, so tick "Lesson order changed" when you publish.`);
  }
  const chk = (ok, good, bad) => (ok ? oks : warns).push(ok ? good : bad);
  chk(d.description.trim().length >= 80, 'Course description written.', 'Write a course description of at least a few sentences.');
  chk(d.tagline.trim(), 'Tagline written.', 'Add a one-line tagline for the course card.');
  chk(d.objectives.length >= 3, `${d.objectives.length} learning objectives.`, 'List at least three learning objectives.');
  chk(d.units.length >= 6 && d.units.length <= 8, `${d.units.length} units.`, `The standard is 6 to 8 units (this course has ${d.units.length}).`);
  chk(L.length >= 30, `${L.length} lessons.`, `A complete McLearn course has about 30 to 40 lessons (this one has ${L.length}).`);
  const short = L.filter(x => stWords(x.l.content) + stWords(x.l.deeper) < 600);
  chk(!short.length, 'Every lesson has 600 or more words.', `${short.length} lesson${short.length === 1 ? ' is' : 's are'} under 600 words (Teach me should be 600 to 1,000): ${short.slice(0, 4).map(where).join('; ')}${short.length > 4 ? '…' : ''}.`);
  const noEx = L.filter(x => !String(x.l.example || '').trim()); chk(!noEx.length, 'Every lesson has a Show me example.', `${noEx.length} lesson${noEx.length === 1 ? ' has' : 's have'} no worked example.`);
  const noQ = L.filter(x => (x.l.quiz || []).length < 3); chk(!noQ.length, 'Every lesson has a 3-question quick check.', `${noQ.length} lesson${noQ.length === 1 ? ' has' : 's have'} fewer than 3 quick-check questions.`);
  const noAp = L.filter(x => !String(x.l.apply || '').trim()); chk(!noAp.length, 'Every lesson has an Apply it task.', `${noAp.length} lesson${noAp.length === 1 ? ' has' : 's have'} no Apply it task.`);
  const need = acad ? 150 : 60; chk(nq >= need, `${nq} bank questions.`, `The bank has ${nq} questions; the standard is ${need} or more for ${acad ? 'exam-prep and academic' : 'McLearn original'} courses.`);
  const noWhy = d.questions.filter(q => !String(q.explanation || '').trim()).length; chk(!noWhy, 'Every bank question has an explanation.', `${noWhy} bank question${noWhy === 1 ? ' has' : 's have'} no explanation.`);
  const seen = new Set(), dup = d.questions.filter(q => { const k = String(q.q).trim().toLowerCase(); if (seen.has(k)) return true; seen.add(k); return false; }).length;
  chk(!dup, 'No repeated questions.', `${dup} bank question${dup === 1 ? ' repeats' : 's repeat'} another word for word.`);
  const badRef = d.refs.filter(r => !/^https:\/\//.test(r[1] || '')).length;
  chk(d.refs.length && !badRef, `${d.refs.length} sources with links.`, d.refs.length ? `${badRef} source${badRef === 1 ? ' is' : 's are'} missing a secure https link.` : 'Add sources and official links.');
  chk(d.reviewed && d.reviewStatus.trim(), 'Last-reviewed date and review status set.', 'Set the last-reviewed date and a plain review status.');
  chk(!!d.finalTest && d.finalTest.count > 0, 'Final practice test set.', 'Set the size of the final practice test.');
  return {errs, warns, oks};
}

/* ---------- Published courses: every visitor's app loads the list ---------- */
const STP = {list:[], map:{}, loaded:false, builtinVer:{}};
function stApplyList(list){
  STP.list = list; STP.map = {}; const stale = [];
  const unload = c => { c.full = false; loading[c.id] = null; stale.push(c.id); };
  list.forEach(e => {
    if (e.replaces) {
      const c = byId(e.replaces), F = FULL[e.replaces]; if (!c || !F) return;
      if (!(e.replaces in STP.builtinVer)) STP.builtinVer[e.replaces] = F.version;
      STP.map[e.replaces] = e;
      if (c.full) { if (c.stSrc === e.updated) return; unload(c); }
      F.version = e.version > 1 ? STP.builtinVer[e.replaces] + 's' + e.version : STP.builtinVer[e.replaces]; F.lessons = e.lessons; F.questions = e.questions;
      return;
    }
    STP.map[e.id] = e;
    let c = byId(e.id);
    if (!c) { c = {id:e.id, studio:true, examples:[], projects:[], refs:[], publisher:null, reviewed:'', reviewStatus:'', readMin:0}; courses.push(c); }
    if (c.full) { if (c.stSrc === e.updated) return; unload(c); }
    Object.assign(c, {division:['academic', 'finance'].includes(e.division) ? e.division : 'original', category:e.category || 'McLearn original', title:e.title, description:e.description || '', tagline:e.tagline || '', level:e.level || '',
      tags:e.tags || [], slug:e.id.replace(/_/g, '-'), lessons:(e.lessonTitles || []).map(t => ({title:t, content:'', objective:''})), questions:[], objectives:[]});
    FULL[e.id] = {file:null, version:e.version, lessons:e.lessons, questions:e.questions, studio:true};
  });
  // An update that was unpublished: go back to the built-in course.
  courses.filter(c => c.full && c.stSrc && c.stSrc !== 'b' && !STP.map[c.id] && FULL[c.id] && FULL[c.id].file).forEach(c => { FULL[c.id].version = STP.builtinVer[c.id] || FULL[c.id].version; unload(c); });
  const gone = courses.filter(c => c.studio && !c.preview && !STP.map[c.id]); gone.forEach(c => { courses.splice(courses.indexOf(c), 1); delete FULL[c.id]; });
  return stale;
}
async function stFetchCourse(e){
  const url = API + 'studio/courses/' + e.id + '?u=' + e.updated;
  const cache = 'caches' in window ? await caches.open(STUDIO_CACHE).catch(() => null) : null;
  const hit = cache && await cache.match(url).catch(() => null); if (hit) return hit.json();
  const r = await fetch(url); if (!r.ok) throw new Error(r.status);
  if (cache) { cache.put(url, r.clone()).catch(() => {}); cache.keys().then(ks => ks.filter(k => k.url.includes('/studio/courses/' + e.id + '?') && !k.url.endsWith('u=' + e.updated)).forEach(k => cache.delete(k))).catch(() => {}); }
  return r.json();
}
const _ensureFullBuiltin = ensureFull;
ensureFull = c => {
  if (c.full) return null;
  if (loading[c.id]) return loading[c.id];
  const e = STP.map[c.id];
  if (!e) {
    const p = _ensureFullBuiltin(c); if (!p) return p;
    // If a published update arrived while the built-in file was loading, switch to it.
    return loading[c.id] = p.then(() => { c.stSrc = 'b'; if (STP.map[c.id]) { c.full = false; loading[c.id] = null; return ensureFull(c); } });
  }
  return loading[c.id] = stFetchCourse(e).then(d => {
    const cur = STP.map[c.id]; if (!cur || cur.updated !== e.updated) { loading[c.id] = null; return ensureFull(c); }   // the list changed while loading
    applyFull(c, d); c.stSrc = e.updated;
  }).catch(err => {
    loading[c.id] = null;
    if (e.replaces && FULL[c.id] && FULL[c.id].file) { delete STP.map[c.id]; FULL[c.id].version = STP.builtinVer[c.id] || FULL[c.id].version; return ensureFull(c); }
    throw err;
  });
};
function stLoadPublished(){
  try { const k = JSON.parse(localStorage.getItem(STUDIO_PUB_KEY) || 'null'); if (k && Array.isArray(k.courses)) stApplyList(k.courses); } catch (e) {}
  if (!navigator.onLine || !/^https?:$/.test(location.protocol)) return;
  fetch(API + 'studio/courses', {cache:'no-store'}).then(r => r.ok ? r.json() : null).then(j => {
    if (!j || !Array.isArray(j.courses)) return;
    const before = JSON.stringify(STP.list.map(e => [e.id, e.updated]));
    const stale = stApplyList(j.courses); STP.loaded = true;
    try { localStorage.setItem(STUDIO_PUB_KEY, JSON.stringify({courses:j.courses, at:Date.now()})); } catch (e) {}
    const r = courseRoute(decodeURIComponent(location.hash.slice(1))), onStale = r && stale.some(id => (byId(id) || {}).slug === r);
    if (onStale || (before !== JSON.stringify(j.courses.map(e => [e.id, e.updated])) && /^#?(home|explore|academic|original|instructor.*)?$/.test(location.hash.slice(1)))) render();
  }).catch(() => {});
}
stLoadPublished();

/* ---------- Server calls (need a signed-in account) ---------- */
async function stMe(force){
  if (!signedIn()) { IS.me = null; return null; }
  if (IS.me && !force) return IS.me;
  try { IS.me = await api('studio/me'); } catch (e) { IS.me = {publisher:false, error:e.message}; }
  return IS.me;
}

/* ---------- Screens ---------- */
const fld = (label, path, d, o) => {
  o = o || {}; const id = 'sf-' + path.replace(/[^a-z0-9]/gi, '-'), kind = o.kind || 'text', raw = d.raw && d.raw[path];
  const v = raw != null ? raw : FMT[kind].out(getPath(d, path));
  const attrs = `id="${id}" data-sf="${esc(path)}" data-sk="${kind}"${o.max ? ` maxlength="${o.max}"` : ''}${o.ph ? ` placeholder="${esc(o.ph)}"` : ''}${o.describe ? ` aria-describedby="${id}-h"` : ''}`;
  const ctl = o.rows ? `<textarea ${attrs} rows="${o.rows}" spellcheck="true">${esc(v)}</textarea>` : o.choices ? `<select ${attrs}>${o.choices.map(([k, t]) => `<option value="${esc(k)}"${String(getPath(d, path)) === k ? ' selected' : ''}>${esc(t)}</option>`).join('')}</select>` : `<input ${attrs} type="${o.type || 'text'}" value="${esc(v)}">`;
  return `<div${o.wide ? ' style="grid-column:1/-1"' : ''}><label for="${id}">${esc(label)}</label>${ctl}${o.hint ? `<p class="tiny muted" id="${id}-h">${esc(o.hint)}</p>` : ''}${o.count ? `<p class="tiny muted" data-wc="${esc(path)}">${stWords(getPath(d, path))} words</p>` : ''}</div>`;
};
const stTabs = (d, cur) => `<nav class="row" aria-label="Course editor sections" style="margin:6px 0 16px">${[['', 'Course details'], ['lessons', 'Units and lessons'], ['bank', 'Question bank'], ['review', 'Review and publish']].map(([k, t]) => `<a class="btn sm ${k === cur ? '' : 'quiet'}" href="#instructor/${d.id}${k ? '/' + k : ''}"${k === cur ? ' aria-current="page"' : ''}>${t}</a>`).join('')}</nav>`;
const stHead = d => `<p class="small"><a href="#instructor">Instructor Studio</a> · ${d.base ? 'Update to a live course' : d.pubId ? 'Published course' : 'Draft'}</p><h1 tabindex="-1">${esc(d.title)}</h1>
  <p class="tiny muted">Saved on this device as you type · last change ${esc(fmtDate(d.updated))}${d.publishedAt ? ' · last published ' + esc(fmtDate(d.publishedAt)) : ''}</p>`;

V.instructor = () => {
  const ds = Object.values(IS.drafts).sort((a, b) => (b.updated || '') < (a.updated || '') ? -1 : 1);
  const pubN = STP.list.length, me = IS.me;
  if (signedIn() && !me) stMe().then(() => location.hash === '#instructor' && redraw());
  return `<h1 tabindex="-1">Instructor Studio</h1>
  <p class="muted reading">Write, edit, review and publish McLearn courses right here, without touching code. Drafts are saved on this device as you type. When a course passes the review checklist, publish it and it appears for every learner within a minute.</p>
  <section class="sec band"><h2>Start a course</h2>
    <div class="row"><button class="btn" data-act="stNew">New course from scratch</button></div>
    <div class="form" style="margin-top:14px"><div><label for="stcopy">Or start from a course in the catalog</label><select id="stcopy">${courses.filter(c => !c.preview).map(c => `<option value="${esc(c.id)}">${esc(c.title)}</option>`).join('')}</select></div>
      <div style="align-self:end" class="row"><button class="btn quiet" data-act="stCopy" data-mode="update">Edit this course</button><button class="btn quiet" data-act="stCopy" data-mode="copy">Copy as a new course</button></div></div>
    <p class="tiny muted">"Edit this course" makes a draft that, once published, replaces the live course for everyone (to fix a typo, add questions or rewrite a lesson). "Copy" makes a separate new course.</p>
    <div style="margin-top:12px"><label for="stimp">Or import a course file (.json)</label><input id="stimp" type="file" accept="application/json,.json" data-act="stImport">${IS.importMsg ? `<p class="small" role="status">${esc(IS.importMsg)}</p>` : ''}</div>
  </section>
  <section class="sec band"><h2>My drafts</h2>${ds.length ? `<ul class="list">${ds.map(d => { const r = review(d), n = d.units.reduce((k, u) => k + u.lessons.length, 0);
    return `<li><a href="#instructor/${d.id}"><b>${esc(d.title)}</b></a> <span class="muted small">· ${n} lesson${n === 1 ? '' : 's'} · ${d.questions.length} questions · ${d.base ? 'updates a live course' : d.pubId ? 'published' : 'not published'} · ${r.errs.length ? `<span class="bad">${r.errs.length} to fix</span>` : `${r.warns.length} suggestion${r.warns.length === 1 ? '' : 's'}`}</span>
      <div class="row" style="margin-top:6px"><a class="btn sm" href="#instructor/${d.id}">Edit</a><button class="btn sm quiet" data-act="stPreview" data-id="${d.id}">Preview as a learner</button><button class="btn sm quiet" data-act="stExport" data-id="${d.id}">Download course file</button><button class="btn sm ghost" data-act="stDelete" data-id="${d.id}">Delete draft</button></div></li>`; }).join('')}</ul>` : '<p class="muted">No drafts yet. Start one above.</p>'}</section>
  <section class="sec band"><h2>Published from the studio</h2>${pubN ? `<ul class="list">${STP.list.map(e => `<li><b>${esc(e.title)}</b> <span class="muted small">· ${e.replaces ? 'updates the built-in course' : 'new course'} · ${e.lessons} lessons · ${e.questions} questions · ${esc(fmtDate(new Date(e.updated).toISOString()))}</span>
      <div class="row" style="margin-top:6px"><a class="btn sm quiet" href="#course-${esc((e.replaces || e.id).replace(/_/g, '-'))}">Open</a>${me && me.publisher ? `<button class="btn sm quiet" data-act="stPull" data-id="${esc(e.replaces || e.id)}">Edit a copy</button><button class="btn sm ghost" data-act="stUnpublish" data-id="${esc(e.id)}" data-t="${esc(e.title)}">Unpublish</button>` : ''}</div></li>`).join('')}</ul>` : `<p class="muted">${STP.loaded || !navigator.onLine ? 'Nothing published from the studio yet.' : 'Checking the McLearn server…'}</p>`}</section>
  ${stAccessSection()}
  <section class="sec band"><h2>How it works</h2><ol class="small reading">
    <li><b>Write.</b> Fill in the course details, add units and lessons (Teach me, Show me, quick check, Apply it, Go deeper, practice and sources), then build the question bank. You can paste many questions at once in a simple text format.</li>
    <li><b>Review.</b> The checklist follows the McLearn course standard. Red items must be fixed before publishing; the rest are suggestions.</li>
    <li><b>Preview.</b> Open the draft with the real learner screens to read it as a learner will.</li>
    <li><b>Publish.</b> Instructors who are signed in publish to the McLearn server. Learners see the course within a minute, offline too once opened.</li>
    <li><b>Keep a copy.</b> Download the course file now and then. It is the same format the app's built-in courses use, so it can also be added to the GitHub repository for a permanent home.</li></ol></section>`;
};
function stAccessSection(){
  if (!signedIn()) return `<section class="sec band"><h2>Publishing</h2><p>Writing and previewing work without an account. To publish, <a href="#account">sign in</a> with an instructor account.</p></section>`;
  const me = IS.me; if (!me) return '';
  if (me.error) return `<section class="sec band"><h2>Publishing</h2><p class="note">${esc(me.error)}</p></section>`;
  if (!me.publisher) return `<section class="sec band"><h2>Publishing</h2><p>Your account (<b>${esc(CL.user.handle)}</b>) can write and preview, but not publish yet. Ask the site owner to add your username as an instructor.</p>
    ${me.claimable ? `<form data-form="stClaim" class="row" style="margin-top:10px"><label class="sr" for="stc">Owner setup code</label><input id="stc" name="code" maxlength="40" autocomplete="off" placeholder="Site owner? Enter your setup code"><button class="btn quiet">Become the owner</button></form>` : ''}</section>`;
  const ppl = IS.people;
  if (me.owner && !ppl) api('studio/publishers').then(j => { IS.people = j.people; if (location.hash === '#instructor') redraw(); }).catch(() => {});
  return `<section class="sec band"><h2>Publishing</h2><p class="ok small">✓ ${esc(CL.user.handle)} can publish courses${me.owner ? ' and is the site owner' : ''}.</p>
    ${me.owner ? `<h3>Instructors</h3>${ppl ? `<ul class="list">${ppl.map(p => `<li>${esc(p.name)} <span class="muted small">(${esc(p.handle)}, ${esc(p.role)})</span>${p.role === 'instructor' ? ` <button class="link" data-act="stPeople" data-h="${esc(p.handle)}" data-m="DELETE">Remove</button>` : ''}</li>`).join('')}</ul>` : ''}
      <form data-form="stPeople" class="row" style="margin-top:8px"><label class="sr" for="sth">Username to add</label><input id="sth" name="handle" maxlength="24" placeholder="Their McLearn username" autocomplete="off"><button class="btn quiet">Add instructor</button></form>
      <p class="tiny muted">Instructors can publish and unpublish courses. They need a free McLearn account first.</p>` : ''}</section>`;
}

PV.instructor = arg => {
  const [id, sub, a, b] = arg.split('/'), d = stDraft(id);
  if (!d) return `<div class="band"><h1 tabindex="-1">Draft not found</h1><p>This draft is not on this device. Drafts are saved in the browser where they were written.</p><a class="btn" href="#instructor">Instructor Studio</a></div>`;
  if (sub === 'lesson') return stLesson(d, +a, +b);
  if (sub === 'lessons') return stLessons(d);
  if (sub === 'bank') return stBank(d);
  if (sub === 'review') return stReview(d);
  return stDetails(d);
};
function stDetails(d){
  return stHead(d) + stTabs(d, '') + `<section class="band"><h2>Course details</h2><div class="form">
    ${fld('Course title', 'title', d, {max:140, wide:true})}
    ${fld('Division', 'division', d, {choices:[['original', 'McLearn originals'], ['academic', 'Academic & exam prep'], ['finance', 'Financial literacy']]})}
    ${fld('Category', 'category', d, {max:60, ph:'For example: Business, Educator preparation'})}
    ${fld('Level', 'level', d, {max:40, ph:'Beginner, Intermediate, High school…'})}
    ${fld('Tagline (one line on the course card)', 'tagline', d, {max:200, wide:true})}
    ${fld('Description', 'description', d, {rows:4, max:1200, wide:true})}
    ${fld('Learning objectives (one per line)', 'objectives', d, {rows:5, kind:'lines', wide:true})}
    ${fld('Search tags (separated by commas)', 'tags', d, {kind:'csv', wide:true})}
    ${fld('Sources and official links (one per line: title | https://link)', 'refs', d, {rows:4, kind:'refs', wide:true})}
    ${fld('Final practice test: number of questions', 'finalTest.count', d, {kind:'num', type:'number'})}
    ${fld('Final test note', 'finalTest.note', d, {max:300})}
  </div></section>
  <div class="row" style="margin-top:16px"><a class="btn" href="#instructor/${d.id}/lessons">Next: units and lessons</a><button class="btn quiet" data-act="stPreview" data-id="${d.id}">Preview as a learner</button></div>`;
}
function stLessons(d){
  const total = d.units.reduce((n, u) => n + u.lessons.length, 0);
  return stHead(d) + stTabs(d, 'lessons') + `<p class="muted small">${d.units.length} unit${d.units.length === 1 ? '' : 's'} · ${total} lesson${total === 1 ? '' : 's'}. The standard is 6 to 8 units and about 30 to 40 lessons.</p>
  ${d.units.map((u, ui) => `<section class="sec band"><div class="form">${fld(`Unit ${ui + 1} title`, `units.${ui}.title`, d, {max:140})}${fld('Unit summary (optional)', `units.${ui}.summary`, d, {max:400})}</div>
    <ol class="list" style="margin-top:10px">${u.lessons.map((l, li) => { const w = stWords(l.content) + stWords(l.deeper), q = (l.quiz || []).length;
      return `<li><a href="#instructor/${d.id}/lesson/${ui}/${li}"><b>${esc(l.title || 'Untitled lesson')}</b></a> <span class="tiny muted">· ${w} words · ${q} quick-check · ${l.example ? 'example' : 'no example'} · ${l.apply ? 'apply task' : 'no apply task'}</span>
      <div class="row" style="margin-top:4px"><a class="btn sm quiet" href="#instructor/${d.id}/lesson/${ui}/${li}">Edit</a><button class="btn sm ghost" data-act="stMoveL" data-u="${ui}" data-l="${li}" data-d="-1" aria-label="Move ${esc(l.title)} up"${!ui && !li ? ' disabled' : ''}>↑</button><button class="btn sm ghost" data-act="stMoveL" data-u="${ui}" data-l="${li}" data-d="1" aria-label="Move ${esc(l.title)} down"${ui === d.units.length - 1 && li === u.lessons.length - 1 ? ' disabled' : ''}>↓</button><button class="btn sm ghost" data-act="stDelL" data-u="${ui}" data-l="${li}">Delete</button></div></li>`; }).join('')}</ol>
    <div class="row" style="margin-top:10px"><button class="btn sm" data-act="stAddL" data-u="${ui}">Add a lesson to unit ${ui + 1}</button><button class="btn sm ghost" data-act="stMoveU" data-u="${ui}" data-d="-1"${ui ? '' : ' disabled'}>Move unit up</button><button class="btn sm ghost" data-act="stMoveU" data-u="${ui}" data-d="1"${ui < d.units.length - 1 ? '' : ' disabled'}>Move unit down</button><button class="btn sm ghost" data-act="stDelU" data-u="${ui}">Delete unit</button></div></section>`).join('')}
  <div class="row" style="margin-top:16px"><button class="btn quiet" data-act="stAddU">Add a unit</button><a class="btn" href="#instructor/${d.id}/bank">Next: question bank</a></div>`;
}
function stLesson(d, ui, li){
  const u = d.units[ui], l = u && u.lessons[li]; if (!l) return stLessons(d);
  const p = `units.${ui}.lessons.${li}`, flat = d.units.flatMap((x, a) => x.lessons.map((_, b) => [a, b])), k = flat.findIndex(([a, b]) => a === ui && b === li);
  const qn = (l.quiz || []).length;
  return `<p class="small"><a href="#instructor">Instructor Studio</a> · <a href="#instructor/${d.id}/lessons">${esc(d.title)}</a> · Unit ${ui + 1}, lesson ${li + 1}</p><h1 tabindex="-1">${esc(l.title || 'Untitled lesson')}</h1>
  <p class="tiny muted">Saved on this device as you type. Leave a blank line between paragraphs. Start a line with "- " for a bulleted list.</p>
  <section class="band"><div class="form">
    ${fld('Lesson title', p + '.title', d, {max:160, wide:true})}
    ${fld('Objective (what the learner will be able to do)', p + '.objective', d, {max:300, wide:true})}
    ${fld('Teach me: the lesson (600 to 1,000 words)', p + '.content', d, {rows:16, wide:true, count:true})}
    ${fld('Show me: a worked example', p + '.example', d, {rows:6, wide:true})}
    ${fld('Key terms (one per line: Term: definition)', p + '.terms', d, {rows:5, kind:'terms', wide:true})}
    ${fld('Apply it: a task or reflection', p + '.apply', d, {rows:3, wide:true})}
    ${fld(`Quick check (3 questions) · ${qn} understood`, p + '.quiz', d, {rows:12, kind:'quiz', wide:true, describe:true, hint:'Format: "Q: question", then one choice per line as "A) …", "B) …" with a * before the right one, then "Why: explanation". Leave a blank line between questions.'})}
    ${fld('Go deeper (optional advanced reading)', p + '.deeper', d, {rows:8, wide:true, count:true})}
    ${fld('Practice exercises (Task: … then Answer: …, blank line between)', p + '.practice', d, {rows:6, kind:'practice', wide:true})}
    ${fld('Sources for this lesson (one per line: title | https://link)', p + '.sources', d, {rows:3, kind:'refs', wide:true})}
  </div></section>
  <nav class="lessonnav" aria-label="Lesson editor navigation">${k > 0 ? `<a class="btn quiet" href="#instructor/${d.id}/lesson/${flat[k - 1].join('/')}">Previous lesson</a>` : `<a class="btn quiet" href="#instructor/${d.id}/lessons">All lessons</a>`}
  <button class="btn quiet" data-act="stPreview" data-id="${d.id}" data-l="${k}">Preview this lesson</button>
  ${k < flat.length - 1 ? `<a class="btn" href="#instructor/${d.id}/lesson/${flat[k + 1].join('/')}">Next lesson</a>` : `<a class="btn" href="#instructor/${d.id}/lessons">All lessons</a>`}</nav>`;
}
function stBank(d){
  const cats = [...new Set(d.questions.map(q => q.category).filter(Boolean))], q = IS.q.trim().toLowerCase();
  const idx = d.questions.map((x, i) => i).filter(i => !q || (d.questions[i].q + ' ' + (d.questions[i].category || '')).toLowerCase().includes(q));
  const per = 20, pages = Math.max(1, Math.ceil(idx.length / per)); IS.page = Math.min(IS.page, pages - 1);
  const shown = idx.slice(IS.page * per, IS.page * per + per);
  const live = d.base && d.baseQ ? d.baseQ.length : 0;
  return stHead(d) + stTabs(d, 'bank') + `<p class="muted small">${d.questions.length} questions${cats.length ? ' in ' + cats.length + ' categories' : ''}. The standard is 60 or more for McLearn originals and 150 or more for exam prep.${live ? ` <b>This bank is live:</b> the first ${live} questions keep their place, so fix them in place and add new questions at the end.` : ''}</p>
  <section class="sec band"><h2>Add many questions at once</h2>
    <label for="stbulk">Paste questions in this format (blank line between questions)</label>
    <textarea id="stbulk" rows="9" data-stbulk placeholder="Q: What does a business model canvas map?&#10;A) Only costs&#10;*B) How a business creates, delivers and captures value&#10;C) A marketing calendar&#10;D) Tax rules&#10;Why: The canvas maps nine building blocks of value creation, delivery and capture.&#10;Category: Planning">${esc(IS.bulk)}</textarea>
    <div class="row" style="margin-top:8px"><button class="btn" data-act="stBulk">Add these questions</button><button class="btn quiet" data-act="stAddQ">Add one blank question</button></div></section>
  <section class="sec band"><h2>Questions</h2>
    <div class="row"><label class="sr" for="stq">Search questions</label><input id="stq" data-stq value="${esc(IS.q)}" placeholder="Search questions or categories" style="flex:1 1 240px"></div>
    <datalist id="stcats">${cats.map(c => `<option value="${esc(c)}">`).join('')}</datalist>
    ${shown.length ? shown.map(i => stQ(d, i)).join('') : '<p class="muted">No questions yet.</p>'}
    ${pages > 1 ? `<div class="row" style="margin-top:12px;align-items:center"><button class="btn sm quiet" data-act="stPage" data-d="-1"${IS.page ? '' : ' disabled'}>Previous 20</button><span class="small">Page ${IS.page + 1} of ${pages}</span><button class="btn sm quiet" data-act="stPage" data-d="1"${IS.page < pages - 1 ? '' : ' disabled'}>Next 20</button></div>` : ''}</section>
  <div class="row" style="margin-top:16px"><a class="btn" href="#instructor/${d.id}/review">Next: review and publish</a></div>`;
}
function stQ(d, i){
  const q = d.questions[i], open = IS.open === i, p = `questions.${i}`, locked = d.baseQ && i < d.baseQ.length;
  if (!open) return `<div class="qrow" style="padding:10px 0;border-top:1px solid var(--line)"><p><b>${i + 1}.</b> ${esc(q.q || '(empty question)')}</p><p class="tiny muted">${q.category ? esc(q.category) + ' · ' : ''}Answer: ${esc('ABCDEF'[q.answer] || '?')}${q.p ? ' · uses a reading passage' : ''}</p>
    <div class="row"><button class="btn sm quiet" data-act="stOpenQ" data-i="${i}">Edit</button>${locked ? '' : `<button class="btn sm ghost" data-act="stDelQ" data-i="${i}">Delete</button>`}</div></div>`;
  return `<div class="band" style="margin:10px 0"><h3>Question ${i + 1}</h3><div class="form">
    ${fld('Question', p + '.q', d, {rows:3, wide:true})}
    ${q.choices.map((c, k) => `<div style="grid-column:1/-1" class="row"><label class="check" style="flex:0 0 auto"><input type="radio" name="ans${i}" data-sf="${p}.answer" data-sk="num" value="${k}"${q.answer === k ? ' checked' : ''}> Correct</label>
      <span style="flex:1 1 260px"><label for="sf-${p.replace(/\./g, '-')}-c${k}" class="sr">Choice ${'ABCDEF'[k]}</label><input id="sf-${p.replace(/\./g, '-')}-c${k}" data-sf="${p}.choices.${k}" data-sk="text" value="${esc(c)}" placeholder="Choice ${'ABCDEF'[k]}"></span></div>`).join('')}
    <div style="grid-column:1/-1" class="row">${q.choices.length < 6 ? `<button class="btn sm quiet" data-act="stChoice" data-i="${i}" data-d="1">Add a choice</button>` : ''}${q.choices.length > 2 ? `<button class="btn sm ghost" data-act="stChoice" data-i="${i}" data-d="-1">Remove the last choice</button>` : ''}</div>
    ${fld('Why the answer is right (explanation)', p + '.explanation', d, {rows:3, wide:true})}
    <div><label for="sf-${p.replace(/\./g, '-')}-cat">Category</label><input id="sf-${p.replace(/\./g, '-')}-cat" data-sf="${p}.category" data-sk="text" list="stcats" value="${esc(q.category || '')}"></div>
  </div><div class="row" style="margin-top:8px"><button class="btn sm" data-act="stOpenQ" data-i="-1">Done</button></div></div>`;
}
function stReview(d){
  const r = review(d), me = IS.me;
  if (signedIn() && !me) stMe().then(() => /\/review$/.test(location.hash) && redraw());
  return stHead(d) + stTabs(d, 'review') + `<section class="band"><h2>Review checklist</h2>
    ${r.errs.length ? `<h3 class="bad">Fix before publishing (${r.errs.length})</h3><ul>${r.errs.slice(0, 30).map(x => `<li>${esc(x)}</li>`).join('')}${r.errs.length > 30 ? `<li>…and ${r.errs.length - 30} more</li>` : ''}</ul>` : '<p class="ok">✓ Nothing blocks publishing.</p>'}
    ${r.warns.length ? `<h3>Suggestions from the McLearn course standard (${r.warns.length})</h3><ul>${r.warns.map(x => `<li>${esc(x)}</li>`).join('')}</ul>` : ''}
    ${r.oks.length ? `<details><summary>Already meets the standard (${r.oks.length})</summary><ul class="checks">${r.oks.map(x => `<li class="ok"><span aria-hidden="true">✓</span> ${esc(x)}</li>`).join('')}</ul></details>` : ''}</section>
  <section class="sec band"><h2>Review record</h2><p class="small muted">Say plainly who checked the course and how. Never list a reviewer who did not review it.</p><div class="form">
    ${fld('Review status shown to learners', 'reviewStatus', d, {rows:3, wide:true})}
    ${fld('Reviewed by (optional)', 'reviewer', d, {max:120, ph:'Name and qualification of the person who reviewed it'})}
    ${fld('Last reviewed', 'reviewed', d, {type:'date'})}</div></section>
  <section class="sec band"><h2>Preview and keep a copy</h2><div class="row"><button class="btn quiet" data-act="stPreview" data-id="${d.id}">Preview as a learner</button><button class="btn quiet" data-act="stExport" data-id="${d.id}">Download course file</button></div>
    <p class="tiny muted">The course file uses the same format as the built-in courses (learn/courses/&lt;id&gt;.json), so it can also be added to the GitHub repository.</p></section>
  <section class="sec band"><h2>Publish</h2>
    ${!signedIn() ? '<p>Sign in with an instructor account to publish. <a href="#account">Sign in</a></p>' : !me ? '<p class="muted">Checking your account…</p>' : !me.publisher ? '<p>Your account can\'t publish yet. Ask the site owner to add you as an instructor on the <a href="#instructor">Instructor Studio</a> page.</p>' : `
      <p>${d.base ? `Publishing replaces the live <b>${esc((byId(d.base) || {}).title || d.base)}</b> course for every learner.` : d.pubId ? 'Publishing updates this course for every learner.' : 'Publishing adds this course to the catalog for every learner.'} Learners' progress is kept.</p>
      ${d.base || d.pubId ? `<label class="check"><input type="checkbox" id="streset"> Lesson order changed: start learners' lesson progress for this course over</label>` : ''}
      <div class="row" style="margin-top:10px"><button class="btn" data-act="stPublish" data-id="${d.id}"${r.errs.length || IS.busy ? ' disabled' : ''}>${IS.busy ? 'Publishing…' : d.base || d.pubId ? 'Publish update' : 'Publish course'}</button></div>
      ${r.errs.length ? '<p class="small bad">Fix the red items above first.</p>' : ''}`}</section>`;
}

/* ---------- Preview a draft with the learner screens ---------- */
function stPreview(d, lesson){
  const data = compile(d), id = 'pv' + d.id.replace(/[^a-z0-9]/gi, '').toLowerCase();
  let c = byId(id); if (c) courses.splice(courses.indexOf(c), 1);
  c = {id, preview:true, studio:true, division:d.division, category:'Draft preview', title:d.title + ' (preview)', description:d.description, tagline:d.tagline, level:d.level, tags:d.tags, slug:id,
    lessons:[], questions:[], examples:[], projects:[], refs:d.refs, objectives:d.objectives, publisher:null, reviewed:d.reviewed, reviewStatus:d.reviewStatus, readMin:0};
  courses.push(c); FULL[id] = {file:null, version:1, lessons:0, questions:d.questions.length, studio:true};
  applyFull(c, data);
  location.hash = lesson != null ? `lesson-${id}-${lesson}` : 'course-' + id;
  setTimeout(() => toast('This is a preview of your draft. Changes in the studio show after you preview again.'), 400);
}

function stDownload(name, text){
  const blob = new Blob([text], {type:'application/json'}), url = URL.createObjectURL(blob), a = document.createElement('a');
  a.href = url; a.download = name; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(url), 1000);
}
function stImportText(text){
  let o; try { o = JSON.parse(text); } catch (e) { IS.importMsg = 'That file is not a course file (it is not valid JSON).'; redraw(); return; }
  if (o && o.kind === 'mclearn-studio-draft' && o.draft && Array.isArray(o.draft.units)) { const d = {...newDraft(), ...o.draft, id:'d' + uid(), updated:new Date().toISOString()}; IS.drafts[d.id] = d; stSave(true); location.hash = 'instructor/' + d.id; return; }
  const c = o && (o.units ? o : o.course);
  if (!c || !Array.isArray(c.units)) { IS.importMsg = 'That file does not look like a McLearn course file (it has no units).'; redraw(); return; }
  const d = draftFromCourse({...c, lessons:c.units.flatMap(u => u.lessons), division:c.division || 'original', category:c.category || ''}, false);
  d.title = c.title || 'Imported course'; IS.drafts[d.id] = d; stSave(true); IS.importMsg = ''; location.hash = 'instructor/' + d.id;
}

/* ---------- Actions ---------- */
const stCur = () => { const m = decodeURIComponent(location.hash).match(/^#instructor\/([^/]+)/); return m ? stDraft(m[1]) : null; };
const touch = d => { d.updated = new Date().toISOString(); stSave(); };
Object.assign(A, {
  stNew(){ const d = newDraft(); IS.drafts[d.id] = d; stSave(true); location.hash = 'instructor/' + d.id; },
  stCopy(b){ const c = byId($('#stcopy').value); if (!c) return; const go = () => { const d = draftFromCourse(c, b.dataset.mode === 'update'); IS.drafts[d.id] = d; stSave(true); location.hash = 'instructor/' + d.id; };
    if (b.dataset.mode === 'update' && (c.preview || (c.studio && !STP.map[c.id]))) { toast('Choose a published course.'); return; }
    if (b.dataset.mode === 'update' && c.studio && STP.map[c.id]) { const p = ensureFull(c); (p || Promise.resolve()).then(() => { const d = draftFromCourse(c, false); d.pubId = c.id; d.title = c.title; IS.drafts[d.id] = d; stSave(true); location.hash = 'instructor/' + d.id; }, () => toast('That course could not be loaded. Check your connection.')); return; }
    const p = ensureFull(c); if (p) { toast('Loading the full course…'); p.then(go, () => toast('That course could not be loaded. Check your connection.')); } else go(); },
  stPull(b){ const c = byId(b.dataset.id); if (!c) return; $('#stcopy') && ($('#stcopy').value = c.id); A.stCopy({dataset:{mode:'update'}}); },
  stDelete(b){ const d = stDraft(b.dataset.id); ask(`Delete the draft "${d.title}" from this device? Published courses stay published.`, () => { delete IS.drafts[d.id]; stSave(true); redraw(); }, 'Delete draft'); },
  stExport(b){ const d = stDraft(b.dataset.id); const slug = (d.base || d.pubId || d.title).toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 40) || 'course';
    stDownload(`${slug}.json`, JSON.stringify(compile(d), null, 1)); toast('Course file downloaded.'); },
  stPreview(b){ const d = stDraft(b.dataset.id); if (d) stPreview(d, b.dataset.l != null ? +b.dataset.l : null); },
  stAddU(){ const d = stCur(); d.units.push({title:'Unit ' + (d.units.length + 1), summary:'', lessons:[blankLesson()]}); touch(d); redraw(); },
  stDelU(b){ const d = stCur(), u = +b.dataset.u; if (d.units.length < 2) { toast('A course needs at least one unit.'); return; }
    ask(`Delete unit ${u + 1} and its ${d.units[u].lessons.length} lessons?`, () => { d.units.splice(u, 1); d.raw = {}; touch(d); redraw(); }, 'Delete unit'); },
  stMoveU(b){ const d = stCur(), u = +b.dataset.u, t = u + +b.dataset.d; if (t < 0 || t >= d.units.length) return; [d.units[u], d.units[t]] = [d.units[t], d.units[u]]; d.raw = {}; touch(d); redraw(); },
  stAddL(b){ const d = stCur(), u = +b.dataset.u; d.units[u].lessons.push(blankLesson()); touch(d); location.hash = `instructor/${d.id}/lesson/${u}/${d.units[u].lessons.length - 1}`; },
  stDelL(b){ const d = stCur(), u = +b.dataset.u, l = +b.dataset.l, x = d.units[u].lessons[l];
    ask(`Delete the lesson "${x.title}"?`, () => { d.units[u].lessons.splice(l, 1); d.raw = {}; touch(d); redraw(); }, 'Delete lesson'); },
  stMoveL(b){ const d = stCur(), flat = d.units.flatMap((x, a) => x.lessons.map((_, k) => [a, k])), k = flat.findIndex(([a, c]) => a === +b.dataset.u && c === +b.dataset.l), t = k + +b.dataset.d;
    if (t < 0 || t >= flat.length) return; const [fu, fl] = flat[k], [tu, tl] = flat[t], les = d.units[fu].lessons.splice(fl, 1)[0];
    if (fu === tu) d.units[tu].lessons.splice(tl, 0, les); else if (+b.dataset.d > 0) d.units[tu].lessons.unshift(les); else d.units[tu].lessons.push(les);
    d.raw = {}; touch(d); redraw(); },
  stAddQ(){ const d = stCur(); d.questions.push({q:'', choices:['', '', '', ''], answer:0, explanation:''}); IS.open = d.questions.length - 1; IS.q = ''; IS.page = Math.floor(IS.open / 20); touch(d); redraw(); },
  stDelQ(b){ const d = stCur(), i = +b.dataset.i; ask(`Delete question ${i + 1}?`, () => { d.questions.splice(i, 1); IS.open = null; d.raw = {}; touch(d); redraw(); }, 'Delete question'); },
  stOpenQ(b){ IS.open = +b.dataset.i < 0 ? null : +b.dataset.i; redraw(); },
  stChoice(b){ const d = stCur(), q = d.questions[+b.dataset.i]; if (+b.dataset.d > 0) q.choices.push(''); else { q.choices.pop(); if (q.answer >= q.choices.length) q.answer = 0; } touch(d); redraw(); },
  stPage(b){ IS.page += +b.dataset.d; IS.open = null; redraw(); },
  stBulk(){ const d = stCur(), r = parseQs(IS.bulk); if (!r.qs.length) { toast(r.bad.length ? 'No questions could be read. Check the format: Q:, choices with a * on the right one, and Why:.' : 'Paste some questions first.'); return; }
    d.questions.push(...r.qs); IS.bulk = r.bad.length ? IS.bulk : ''; touch(d); redraw();
    toast(`Added ${r.qs.length} question${r.qs.length === 1 ? '' : 's'}.${r.bad.length ? ` ${r.bad.length} could not be read (number${r.bad.length === 1 ? '' : 's'} ${r.bad.slice(0, 6).join(', ')} in what you pasted) and stayed in the box.` : ''}`); },
  async stPublish(b){ const d = stDraft(b.dataset.id); if (!d || IS.busy) return; const r = review(d); if (r.errs.length) { toast('Fix the red items first.'); return; }
    const reset = !!($('#streset') && $('#streset').checked);
    ask(d.base ? `Replace the live "${(byId(d.base) || {}).title}" course for every learner with this version?` : 'Publish this course for every learner?', async () => {
      IS.busy = true; redraw();
      try { const j = await api('studio/courses', {method:'POST', body:{course:compile(d), id:d.pubId, replaces:d.base, resetProgress:reset}});
        if (!d.base) d.pubId = j.id; d.publishedAt = new Date().toISOString(); if (d.base) d.baseQ = d.questions.map(q => q.q), d.baseL = d.units.reduce((n, u) => n + u.lessons.length, 0);
        stSave(true); toast('Published. Learners will see it within a minute.');
        const c = byId(d.base || j.id); if (c && c.full) { c.full = false; loading[c.id] = null; }
        stLoadPublished();
      } catch (e) { toast(e.message); }
      IS.busy = false; redraw(); }, d.base ? 'Publish update' : 'Publish'); },
  stUnpublish(b){ ask(`Unpublish "${b.dataset.t}"? Learners will no longer see this version${STP.list.find(e => e.id === b.dataset.id && e.replaces) ? ' (the built-in course comes back)' : ''}.`, async () => {
      try { await api('studio/courses/' + b.dataset.id, {method:'DELETE'}); toast('Unpublished.'); stLoadPublished(); } catch (e) { toast(e.message); } }, 'Unpublish'); },
  async stPeople(b){ try { await api('studio/publishers', {method:b.dataset.m, body:{handle:b.dataset.h}}); IS.people = null; redraw(); toast('Removed.'); } catch (e) { toast(e.message); } }
});
document.addEventListener('input', e => {
  const t = e.target;
  if (t.dataset.stbulk !== undefined && t.id === 'stbulk') { IS.bulk = t.value; return; }
  if (t.dataset.stq !== undefined && t.id === 'stq') { IS.q = t.value; IS.page = 0; clearTimeout(stQTimer); stQTimer = setTimeout(() => { redraw(); const s = $('#stq'); if (s) { s.focus(); s.setSelectionRange(s.value.length, s.value.length); } }, 350); return; }
  if (!t.dataset.sf) return;
  const d = stCur(); if (!d) return;
  const kind = t.dataset.sk || 'text', path = t.dataset.sf;
  setPath(d, path, FMT[kind].in(t.value));
  if (!['text', 'num'].includes(kind)) { d.raw = d.raw || {}; d.raw[path] = t.value; } else if (d.raw) delete d.raw[path];
  const wc = document.querySelector(`[data-wc="${CSS.escape(path)}"]`); if (wc) wc.textContent = stWords(t.value) + ' words';
  if (kind === 'quiz') { const lab = document.querySelector(`label[for="${t.id}"]`); if (lab) lab.textContent = `Quick check (3 questions) · ${parseQs(t.value).qs.length} understood`; }
  touch(d);
});
document.addEventListener('change', e => {
  const t = e.target;
  if (t.dataset.act === 'stImport') { const f = t.files[0]; t.value = ''; if (!f) return; if (f.size > 8e6) { IS.importMsg = 'That file is too large.'; redraw(); return; } f.text().then(stImportText); return; }
  if (t.dataset.sf && (t.type === 'radio' || t.tagName === 'SELECT')) { const d = stCur(); if (!d) return; setPath(d, t.dataset.sf, FMT[t.dataset.sk || 'text'].in(t.value)); touch(d); }
});
document.addEventListener('submit', async e => {
  const f = e.target, k = f.dataset.form; if (k !== 'stClaim' && k !== 'stPeople') return; e.preventDefault(); const v = Object.fromEntries(new FormData(f));
  try {
    if (k === 'stClaim') { await api('studio/claim', {method:'POST', body:{code:v.code}}); toast('You are now the site owner and can publish courses.'); }
    else { await api('studio/publishers', {method:'POST', body:{handle:v.handle}}); IS.people = null; toast(`${v.handle} can now publish courses.`); }
    await stMe(true); redraw();
  } catch (err) { toast(err.message); }
});
