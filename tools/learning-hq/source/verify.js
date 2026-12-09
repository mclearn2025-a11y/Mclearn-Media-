/* ===================== Course status and verification stamp on every course page =====================
   Status is derived from evidence, never typed by hand. The evidence lives in source/evidence.json; catalog.py turns it
   into CATALOG[id].status at build time:
   - Preview: the content exists, but a dated, documented content review (naming the reviewer) is missing.
   - Reviewed: a dated, documented content review exists.
   - Verified Alignment (official exam prep only): the official specification was compared line by line, named and
     qualified subject-matter and assessment reviews are recorded, every official topic maps to lessons and practice,
     and every bank question explains why each wrong choice is wrong.
   No reviewer is ever invented: blank reviews keep a course at Preview. Every course is re-checked by its next date,
   and within 30 days of any official blueprint change. */
const addMonths = (d, m) => { const x = new Date(d + 'T12:00'); x.setMonth(x.getMonth() + m); return x.toISOString().slice(0, 10); };
var STATUS_INFO = {
  'Preview':'Content is complete and checked by McLearn, but no documented outside review has been recorded yet.',
  'Reviewed':'A dated, documented content review is on record.',
  'Verified Alignment':'Checked line by line against the official specification, reviewed by named, qualified subject-matter and assessment reviewers, with every official topic covered.'
};
function verifyInfo(c){
  const k = CATALOG[c.id]; if (!k || !k.evidence || !k.status) return null; const v = k.evidence;
  const spec = c.crosswalk && c.crosswalk.source ? c.crosswalk.source : c.division === 'original' ? 'McLearn Media course syllabus and rubric' : (c.publisher ? `${c.publisher} published test outline` : 'Published course outline');
  const next = v.next || addMonths(v.aligned, EVIDENCE_NEXT_MONTHS);
  return {...v, spec, next, due:new Date() > new Date(next + 'T23:59'), status:k.status, stats:k};
}
function courseStatus(c){ return (CATALOG[c.id] && CATALOG[c.id].status) || null; }
function statusBadge(c){ const s = courseStatus(c); return s ? `<span class="tag status-${s.level.split(' ')[0].toLowerCase()}" title="${esc(STATUS_INFO[s.level])}">${esc(s.level)}</span>` : ''; }
const verifyStamp = c => { const v = verifyInfo(c); if (!v) return '';
  const rv = (v.reviews || []).filter(r => r && r.by && r.date);
  return `<section class="sec band verify-stamp" aria-label="Verification status"><h2>Verification status</h2>
    <p><b>Course status:</b> ${statusBadge(c)} ${esc(STATUS_INFO[v.status.level])}</p>
    <p><b>Aligned to:</b> ${esc(v.spec)}, as of ${esc(fmtDate(v.aligned + 'T12:00'))}.</p>
    <p class="small">${esc(v.checked)}</p>
    <p class="small"><b>Expert review:</b> ${rv.length ? rv.map(r => `${esc(r.by)}${r.credential ? ', ' + esc(r.credential) : ''} (${esc(r.kind || 'content')} review, ${esc(fmtDate(r.date + 'T12:00'))})${r.record ? ` <a href="${esc(r.record)}" target="_blank" rel="noopener">record</a>` : ''}`).join('; ') : 'Not yet reviewed by an outside subject-matter expert.'} <b>Next review:</b> ${esc(fmtDate(v.next + 'T12:00'))}${v.due ? ' (due now)' : ''}, or within 30 days of any change to the official outline.</p>
    ${v.status.missing.length ? `<details class="small"><summary>What this course still needs for ${v.status.level === 'Preview' ? 'the next level' : 'Verified Alignment'}</summary><ul>${v.status.missing.map(m => `<li>${esc(m)}</li>`).join('')}</ul></details>` : ''}
    <p class="tiny muted">Spot an error? Use Report a problem on any lesson or question. Corrections are made as reports come in.</p></section>`; };
const _courseVerify = V.course;
V.course = c => { const html = _courseVerify(c), st = verifyStamp(c); if (!st) return html;
  const mk = '<section class="sec band" id="lessons">'; return html.includes(mk) ? html.replace(mk, st + mk) : html + st; };
