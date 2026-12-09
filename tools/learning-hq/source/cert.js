/* ===================== Shareable completion records and the public portfolio =====================
   Signed-in learners who finish every lesson of a course can claim a completion record of completion with its own
   web address (#cert/<id>) that anyone can open to check it, and share on LinkedIn as a post (not as a credential). Learners can also publish
   a portfolio page (#p/<username>) with only the items they choose. Both are optional and can be removed. */
const CERT = {mine:null, view:{}, err:''};
const certUrl = id => `https://mclearn-media.pages.dev/learn/#cert/${id}`;
const pfUrl = h => `https://mclearn-media.pages.dev/learn/#p/${h}`;
async function loadCerts(){ try { CERT.mine = (await api('certs')).certs; } catch (e) { CERT.mine = []; CERT.err = e.message; } }
const linkedInShare = url => 'https://www.linkedin.com/sharing/share-offsite/?url=' + encodeURIComponent(url);

function certSection(){
  const fin = courses.filter(isDone);
  if (!signedIn()) return `<section class="sec band"><h2>Shareable completion records</h2><p>${fin.length ? `You have finished ${fin.length} course${fin.length === 1 ? '' : 's'}. ` : ''}Sign in to a free account to turn each finished course into a completion record with its own web link that anyone can check, and add it to your LinkedIn profile.</p><a class="btn quiet" href="#account">Sign in or create a free account</a>
    ${fin.length ? `<p class="small" style="margin-top:10px">Or print your personal completion record: ${fin.map(c => `<a href="#certificate-${c.slug}">${esc(c.title)}</a>`).join(' · ')}</p>` : ''}</section>`;
  if (CERT.mine === null) { loadCerts().then(() => /^#(achievements|portfolio)$/.test(location.hash) && redraw()); return '<section class="sec band"><h2>Shareable completion records</h2><p class="muted">Loading…</p></section>'; }
  const has = new Set(CERT.mine.map(c => c.course)), claim = fin.filter(c => !has.has(c.id));
  return `<section class="sec band"><h2>Shareable completion records</h2>
    ${CERT.mine.length ? `<ul class="list">${CERT.mine.map(c => `<li><a href="#cert/${c.id}"><b>${esc(c.title)}</b></a> <span class="muted small">· issued ${esc(fmtDate(c.issued + 'T12:00'))}</span><br><div class="row" style="margin-top:6px"><a class="btn sm quiet" href="${esc(linkedInShare(certUrl(c.id)))}" target="_blank" rel="noopener">Share on LinkedIn</a><button class="btn sm quiet" data-act="certCopy" data-id="${c.id}">Copy link</button></div></li>`).join('')}</ul>` : ''}
    ${claim.length ? `<h3>Ready to claim</h3><ul class="list">${claim.map(c => `<li><b>${esc(c.title)}</b><br><button class="btn sm" data-act="certClaim" data-c="${c.id}" style="margin-top:6px">Get my completion record</button></li>`).join('')}</ul>` : ''}
    ${!CERT.mine.length && !claim.length ? '<p class="muted">Finish every lesson in a course to claim a completion record for it.</p>' : ''}
    <p class="tiny muted">McLearn completion records record that you completed every lesson of a McLearn Media course, as recorded in your account. They are not professional certifications, licenses or academic credit.</p></section>`;
}
PV.cert = id => {
  const v = CERT.view[id];
  if (!v) { api('certs/' + id).then(j => { CERT.view[id] = j.cert; }).catch(e => { CERT.view[id] = {error:e.message}; }).then(() => location.hash === '#cert/' + id && redraw()); return '<h1 tabindex="-1">Checking completion record…</h1>'; }
  if (v.error) return `<div class="band"><h1 tabindex="-1">Completion record not found</h1><p>${esc(v.error)}</p><p class="small">Check that the link was copied in full.</p><a class="btn quiet" href="#home">Go to McLearn Media Learning Headquarters</a></div>`;
  const c = byId(v.course), mine = CERT.mine && CERT.mine.some(x => x.id === v.id);
  return `<div class="row noprint" style="justify-content:space-between;margin-bottom:12px"><span class="ok small">✓ Verified: this completion record is on file at McLearn Media.</span><div class="row">${mine ? `<a class="btn sm quiet" href="${esc(linkedInShare(certUrl(v.id)))}" target="_blank" rel="noopener">Share on LinkedIn</a>` : ''}<button class="btn sm quiet" data-act="certCopy" data-id="${v.id}">Copy link</button><button class="btn sm quiet" data-act="print">Print or save PDF</button></div></div>
  <div class="cert"><p class="small">McLearn Media Learning Headquarters</p><h1 tabindex="-1">Course Completion Record</h1><p>This records that</p><p class="cname">${esc(v.name)}</p>
  <p>completed all ${v.lessons} lessons of the McLearn Media course</p><p class="ctitle">${esc(v.title)}</p>
  <p class="small">Issued ${esc(fmtDate(v.issued + 'T12:00'))}${v.hours ? ` · about ${v.hours} hours of lessons` : ''}</p>
  <p class="small">Issued by McLearn Media (independent, not accredited) · Record number <b>${esc(v.id)}</b> · check it at ${esc(certUrl(v.id))}</p>
  <p class="small cert-status"><b>Not accredited. Not a license, certification or academic credit.</b></p>
  <p class="tiny muted">Anyone with this link can view this record. Completion is recorded by the learner in their McLearn account. This is a record of course completion, not a professional certification, license, endorsement or academic credit.${c && c.division === 'academic' ? ` The course is independent study material, not affiliated with or endorsed by ${esc(c.publisher || 'the test publisher')}.` : ''}</p></div>
  <p class="noprint small" style="margin-top:14px"><a href="#explore">Explore free McLearn courses</a></p>`;
};
Object.assign(A, {
  async certClaim(b){ b.disabled = true; try { CL.dirty = true; await syncNow(false); const j = await api('certs', {method:'POST', body:{course:b.dataset.c, name:S.name || CL.user.name}}); CERT.mine = null; log(`Earned a completion record: ${j.cert.title}`); toast('Completion record issued.'); location.hash = 'cert/' + j.cert.id; } catch (e) { toast(e.message); b.disabled = false; } },
  certCopy(b){ copy(certUrl(b.dataset.id), 'Certificate link copied.'); }
});
/* Completion record page: offer the shareable version */
const _certRec = CV.certificate;
CV.certificate = c => { const html = _certRec(c); if (!isDone(c)) return html;
  return html.replace('<div class="cert">', `<p class="note noprint" style="margin-bottom:12px">${signedIn() ? `Want a completion record with a link anyone can check, for LinkedIn or a resume? <button class="link ilink" data-act="certClaim" data-c="${c.id}">Get my shareable completion record</button>` : 'Want a completion record with a link anyone can check, for LinkedIn or a resume? <a href="#account">Sign in to a free account</a>, then return here.'}</p><div class="cert">`); };

/* ---------- Public portfolio ---------- */
const PF = {view:{}};
function portfolioPayload(){
  const pick = new Set(S.pfProjects || []);
  return {headline:String(S.pfHeadline || '').slice(0, 120), bio:String(S.pfBio || '').slice(0, 800),
    courses:courses.filter(isDone).map(c => ({id:c.id, title:c.title, division:c.division})),
    progress:courses.filter(c => prog(c.id).started && !isDone(c)).map(c => ({title:c.title, pct:cpct(c)})),
    projects:S.projects.filter(p => pick.has(p.id)).map(p => ({title:p.title, text:String(p.text).slice(0, 3000), course:(byId(p.course) || {title:''}).title, date:p.date})),
    stats:{lessons:S.completedLessons.length, questions:S.questionAttempts, hours:Math.round(totalMin() / 6) / 10, streak:bestStreak(), badges:earnedBadges().map(b => b.name)}};
}
function publishSection(){
  if (!signedIn()) return `<section class="sec band noprint"><h2>Share your portfolio online</h2><p>Sign in to a free account to publish a portfolio page with a link you can put on a resume or LinkedIn. You choose exactly what it shows.</p><a class="btn quiet" href="#account">Sign in or create a free account</a></section>`;
  const on = !!S.pfOn, pick = new Set(S.pfProjects || []);
  if (isU13()) return `<section class="sec band noprint"><h2>Share your portfolio</h2><p>Public portfolio pages are turned off for learners under 13. You can still print your portfolio or save it as a PDF to share with family or a teacher.</p></section>`;
  return `<section class="sec band noprint"><h2>Share your portfolio online</h2><p>Publish a page that shows your finished courses, completion records, badges and the projects you pick. Your notes, scores by question and anything you don't tick stay private.</p>
    <form data-form="pf" class="form"><div style="grid-column:1/-1"><label for="pfh">Headline</label><input id="pfh" name="headline" maxlength="120" value="${esc(S.pfHeadline || '')}" placeholder="For example: Future special education teacher | Filmmaker"></div>
    <div style="grid-column:1/-1"><label for="pfb">About me (optional)</label><textarea id="pfb" name="bio" maxlength="800">${esc(S.pfBio || '')}</textarea></div>
    ${S.projects.length ? `<fieldset style="grid-column:1/-1"><legend class="small">Projects to show</legend>${S.projects.map(p => `<label class="check"><input type="checkbox" name="p" value="${esc(p.id)}" ${pick.has(p.id) ? 'checked' : ''}><span>${esc(p.title)}</span></label>`).join('')}</fieldset>` : ''}
    <div style="grid-column:1/-1" class="row"><button class="btn">${on ? 'Update my public page' : 'Publish my portfolio'}</button>${on ? '<button type="button" class="btn ghost" data-act="pfOff">Make it private</button>' : ''}</div></form>
    ${on ? `<p class="ok small" style="margin-top:12px">Live at <a href="#p/${esc(CL.user.handle)}">${esc(pfUrl(CL.user.handle))}</a> <button class="link ilink" data-act="pfCopy">Copy link</button> · <a href="${esc(linkedInShare(pfUrl(CL.user.handle)))}" target="_blank" rel="noopener">Share on LinkedIn</a></p>` : ''}</section>`;
}
const _pf = V.portfolio;
V.portfolio = () => _pf() + (typeof certSection === 'function' ? certSection() : '') + publishSection();
document.addEventListener('submit', async e => { const f = e.target; if (f.dataset.form !== 'pf') return; e.preventDefault(); const fd = new FormData(f);
  S.pfHeadline = String(fd.get('headline') || ''); S.pfBio = String(fd.get('bio') || ''); S.pfProjects = fd.getAll('p'); S.pfOn = true; save();
  try { await api('portfolio', {method:'PUT', body:{on:true, portfolio:portfolioPayload()}}); toast('Your portfolio page is live.'); log('Published my portfolio'); } catch (x) { S.pfOn = false; save(); toast(x.message); } redraw(); });
Object.assign(A, {
  async pfOff(){ try { await api('portfolio', {method:'PUT', body:{on:false, portfolio:{}}}); S.pfOn = false; save(); toast('Your portfolio is private again.'); } catch (e) { toast(e.message); } redraw(); },
  pfCopy(){ copy(pfUrl(CL.user.handle), 'Portfolio link copied.'); }
});
PV.p = h => {
  const v = PF.view[h];
  if (!v) { api('portfolio/' + encodeURIComponent(h)).then(j => { PF.view[h] = j; }).catch(e => { PF.view[h] = {error:e.message}; }).then(() => location.hash === '#p/' + h && redraw()); return '<h1 tabindex="-1">Opening portfolio…</h1>'; }
  if (v.error) return `<div class="band"><h1 tabindex="-1">Portfolio not available</h1><p>${esc(v.error)}</p><a class="btn quiet" href="#home">Go to McLearn Media Learning Headquarters</a></div>`;
  const p = v.portfolio || {}, s = p.stats || {};
  return `<div class="band"><p class="small muted">McLearn Media learning portfolio</p><h1 tabindex="-1">${esc(v.name)}</h1>${p.headline ? `<p><b>${esc(p.headline)}</b></p>` : ''}${p.bio ? paras(p.bio) : ''}
    <div class="stats" style="margin-top:14px"><div class="stat"><span>Courses completed</span><b>${(p.courses || []).length}</b></div><div class="stat"><span>Lessons</span><b>${s.lessons || 0}</b></div><div class="stat"><span>Practice questions</span><b>${s.questions || 0}</b></div><div class="stat"><span>Study time</span><b>${s.hours || 0} h</b></div></div></div>
  ${v.certs && v.certs.length ? `<section class="sec band"><h2>Completion records</h2><ul class="list">${v.certs.map(c => `<li><a href="#cert/${c.id}"><b>${esc(c.title)}</b></a> <span class="muted small">· ${esc(fmtDate(c.issued + 'T12:00'))} · verified</span></li>`).join('')}</ul></section>` : ''}
  ${(p.courses || []).length ? `<section class="sec band"><h2>Completed courses</h2><ul class="list">${p.courses.map(c => `<li>${esc(c.title)}</li>`).join('')}</ul></section>` : ''}
  ${(p.projects || []).length ? `<section class="sec band"><h2>Projects</h2>${p.projects.map(x => `<article style="margin-bottom:16px"><h3>${esc(x.title)}</h3><p class="small muted">${esc(x.course || 'Independent project')}${x.date ? ' · ' + esc(fmtDate(x.date)) : ''}</p>${paras(x.text)}</article>`).join('')}</section>` : ''}
  ${(s.badges || []).length ? `<section class="sec band"><h2>Badges</h2><div class="chips">${s.badges.map(b => `<span class="chip">${esc(b)}</span>`).join('')}</div>${s.streak ? `<p class="small">Best study streak: ${s.streak} days</p>` : ''}</section>` : ''}
  <p class="tiny muted">A personal learning portfolio published by the learner. Course records are not transcripts, certifications, licenses or academic credit. <a href="#explore">Explore free McLearn courses</a></p>`;
};
