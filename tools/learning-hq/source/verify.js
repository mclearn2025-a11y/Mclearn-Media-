/* ===================== Verification stamp on every course page =====================
   "Aligned to [official spec, date]. Reviewed by [name]. Next review [date]."
   Edit VERIFY when a course is re-checked. Rules:
   - "checked" says honestly how far the alignment was confirmed. Never call a course fully verified until
     the official document itself was compared line by line.
   - "reviewer" stays empty until the owner supplies a real reviewer's name and credential. Never invent one.
   - Every course is re-checked by its "next" date, and within 30 days of any official blueprint change. */
const VERIFY_DEFAULT_NEXT_MONTHS = 6;
const VERIFY = {
  praxis5358:{aligned:'2026-12-09', checked:'Categories and topics checked against public summaries of the Study Companion; the official PDF has not yet been compared line by line.', reviewer:''},
  praxis5412:{aligned:'2026-12-09', checked:'Categories and topics checked against public summaries of the Study Companion; the official PDF has not yet been compared line by line.', reviewer:''},
  praxis5362:{aligned:'2026-12-09', checked:'Categories and topics checked against public summaries of the Study Companion; the official PDF has not yet been compared line by line.', reviewer:''},
  praxis5355:{aligned:'2026-12-09', checked:'Categories and question counts checked against public summaries of the Study Companion; the official PDF has not yet been compared line by line.', reviewer:''},
  praxis5205:{aligned:'2026-12-09', checked:'Categories checked against public summaries of the Study Companion; the official PDF has not yet been compared line by line.', reviewer:''},
  praxis_plt:{aligned:'2026-12-09', checked:'Format and categories checked against the ETS test page and public summaries; category question counts are approximate.', reviewer:''},
  praxis5752:{aligned:'2026-12-09', checked:'Mathematics format confirmed from ETS; Reading and Writing category shares come from public summaries.', reviewer:''},
  for890:{aligned:'2026-12-09', checked:'Subarea weights and the open-response scoring scale confirmed from the Pearson framework and study guide; objectives 0006 to 0009 are paraphrased from summaries.', reviewer:''},
  workkeys:{aligned:'2026-12-09', checked:'Test lengths and certificate levels confirmed from ACT\'s published pages; skill levels are McLearn\'s own tagging from ACT\'s skill descriptions.', reviewer:''},
  act:{aligned:'2026-12-09', checked:'Section lengths and reporting-category ranges confirmed from ACT\'s Enhanced ACT FAQ and design framework.', reviewer:''},
  sat:{aligned:'2026-12-09', checked:'Section format and content domains confirmed from College Board materials; Math domain shares are approximate; difficulty levels are McLearn estimates.', reviewer:''}
};
const ORIGINAL_STAMP = {aligned:'2026-12-09', checked:'Original McLearn Media course, written to its own published syllabus and rubric. There is no outside standard it claims to match.', reviewer:''};
const addMonths = (d, m) => { const x = new Date(d + 'T12:00'); x.setMonth(x.getMonth() + m); return x.toISOString().slice(0, 10); };
function verifyInfo(c){
  const v = VERIFY[c.id] || (c.division === 'original' ? ORIGINAL_STAMP : null); if (!v) return null;
  const spec = c.crosswalk && c.crosswalk.source ? c.crosswalk.source : c.division === 'original' ? 'McLearn Media course syllabus and rubric' : (c.publisher ? `${c.publisher} published test outline` : 'Published course outline');
  return {...v, spec, next:v.next || addMonths(v.aligned, VERIFY_DEFAULT_NEXT_MONTHS), due:new Date() > new Date((v.next || addMonths(v.aligned, VERIFY_DEFAULT_NEXT_MONTHS)) + 'T23:59')};
}
const verifyStamp = c => { const v = verifyInfo(c); if (!v) return '';
  return `<section class="sec band verify-stamp" aria-label="Verification status"><h2>Verification status</h2>
    <p><b>Aligned to:</b> ${esc(v.spec)}, as of ${esc(fmtDate(v.aligned + 'T12:00'))}.</p>
    <p class="small">${esc(v.checked)}</p>
    <p class="small"><b>Expert review:</b> ${v.reviewer ? esc(v.reviewer) : 'Not yet reviewed by an outside subject-matter expert.'} <b>Next review:</b> ${esc(fmtDate(v.next + 'T12:00'))}${v.due ? ' (due now)' : ''}, or within 30 days of any change to the official outline.</p>
    <p class="tiny muted">Spot an error? Use Report a problem on any lesson or question. Corrections are made as reports come in.</p></section>`; };
const _courseVerify = V.course;
V.course = c => { const html = _courseVerify(c), st = verifyStamp(c); if (!st) return html;
  const mk = '<section class="sec band" id="lessons">'; return html.includes(mk) ? html.replace(mk, st + mk) : html + st; };
