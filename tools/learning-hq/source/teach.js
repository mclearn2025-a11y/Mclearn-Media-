/* ===================== Teaching layer (teach.js) =====================
   Built from src<tag>/teach*.py (merged into lesson.teach by merge.py). It makes a lesson talk with the learner,
   not at them:
   - "Let's talk" opener before Teach me: why it matters to you, an everyday comparison, the main jargon in plain words.
   - Jargon helper: the first time a key term appears in Teach me it becomes a tap-to-see plain definition
     (works on every lesson that has key terms, with or without a teaching layer).
   - "Another real-life example" after Show me.
   - "Think it through": open questions with a private answer box and "What a strong answer includes",
     plus a "What would you do?" situation with feedback.
   - Apply it: a "You're done when" checklist and a reflection question.
   - "Watch it done": a per-lesson video search (never a link to one specific video).
   Spanish lessons skip the English-only layer (the jargon helper still works with Spanish key terms). */
const tE = s => String(s == null ? '' : s).replace(/[&<>"']/g, ch => ({'&':'&amp;', '<':'&lt;', '>':'&gt;', '"':'&quot;', "'":'&#39;'})[ch]);
const TEACH_PICK = {};   // "What would you do?" picks this session: key -> choice index
const tOn = l => !!(l && l.teach && l.lang !== 'es');

function teachTalk(c, l){
  if (!tOn(l)) return '';
  return `<section class="teach-talk" aria-labelledby="tt-h"><p class="teach-kicker">Let's talk</p><h2 id="tt-h" class="sr">Let's talk about it</h2>${paras(l.teach.talk)}</section>`;
}
function teachExample2(l){
  if (!tOn(l) || !l.teach.example2) return '';
  return `<section class="ok teach-ex2" style="margin:22px 0"><h2 style="margin-top:0">Another real-life example</h2>${paras(l.teach.example2)}</section>`;
}
function teachThink(c, i){
  const l = c.lessons[i]; if (!tOn(l)) return '';
  if (!l.teach.think && !l.teach.decide) return '';
  const key = c.id + ':' + i, T = l.teach, d = T.decide, picked = TEACH_PICK[key];
  const think = (T.think || []).map(([q, a], k) => `<div class="band teach-q" style="box-shadow:none;margin-bottom:10px"><p style="font-weight:600">${k + 1}. ${tE(q)}</p>
    <label class="sr" for="th${k}">My answer to question ${k + 1}</label><textarea id="th${k}" data-note="think:${tE(key)}:${k}" maxlength="3000" rows="3" placeholder="Think it through and write your answer here. It saves on this device.">${tE(S.lessonNotes['think:' + key + ':' + k] || '')}</textarea>
    <details style="margin-top:8px"><summary>What a strong answer includes</summary><div style="margin-top:8px">${paras(a)}</div></details></div>`).join('');
  const L = 'ABCD';
  const decide = d && Array.isArray(d.choices) ? `<div class="band teach-decide" style="box-shadow:none"><p class="teach-kicker">What would you do?</p><p style="font-weight:600">${tE(d.q)}</p><div class="opts">
    ${d.choices.map((ch, n) => { const cls = picked === undefined ? '' : (n === d.answer ? 'right' : n === picked ? 'wrong' : ''); return `<button class="opt ${cls}" data-act="teachDecide" data-c="${c.id}" data-i="${i}" data-n="${n}" ${picked === undefined ? '' : 'disabled'}><span class="k">${L[n]}</span><span>${tE(ch)}</span></button>`; }).join('')}</div>
    ${picked === undefined ? '' : `<div class="fb ${picked === d.answer ? 'good' : 'bad'}" role="status" tabindex="-1"><b>${picked === d.answer ? 'Good call.' : 'Here is a better move.'}</b> ${picked === d.answer ? '' : 'The strongest choice is: ' + tE(d.choices[d.answer]) + '.'}<p style="margin:8px 0 0">${tE(d.why)}</p></div>`}</div>` : '';
  return `<section style="margin:22px 0" id="think"><h2>Think it through</h2><p class="muted small">There is no single right wording here. Write what you think, then compare it with what a strong answer includes.</p>${think}${decide}</section>`;
}
function teachApply(c, i){
  const l = c.lessons[i]; if (!tOn(l)) return '';
  if (!l.teach.done) return '';
  const key = c.id + ':' + i, T = l.teach;
  return `<div class="teach-apply"><p style="font-weight:600;margin-bottom:4px">You're done when:</p><ul class="teach-done">${T.done.map((x, k) => { const id = 'td' + k, on = S.lessonNotes['done:' + key + ':' + k] === '1';
      return `<li><input type="checkbox" id="${id}" data-act="teachDone" data-key="${tE(key)}" data-k="${k}" ${on ? 'checked' : ''}><label for="${id}">${tE(x)}</label></li>`; }).join('')}</ul>
    <p style="font-weight:600;margin:14px 0 4px">Reflect</p><p>${tE(T.reflect)}</p><label class="sr" for="trf">My reflection</label><textarea id="trf" data-note="reflect:${tE(key)}" maxlength="3000" rows="3" placeholder="A few honest sentences are enough. It saves on this device.">${tE(S.lessonNotes['reflect:' + key] || '')}</textarea></div>`;
}
function teachWatch(c, i){
  const l = c.lessons[i]; if (!tOn(l) || !l.teach.watch) return '';
  const u = 'https://www.youtube.com/results?search_query=' + encodeURIComponent(l.teach.watch);
  return `<p class="small teach-watch" style="margin:0 0 12px"><b>Watch it done:</b> <a href="${tE(u)}" target="_blank" rel="noopener">search videos for “${tE(l.teach.watch)}”<span class="sr"> (opens YouTube search in a new tab)</span></a><br><span class="tiny muted">Search results come from other creators, not McLearn. Check what you watch against this lesson, and preview videos before sharing them with children.</span></p>`;
}

/* Jargon helper: wrap the first use of each key term in Teach me with a tap-to-see definition. */
function jargonize(root, terms){
  if (!root || !terms || !terms.length || root.dataset.jz) return; root.dataset.jz = '1';
  const done = new Set();
  terms.forEach(t => {
    const name = String(t.t || '').replace(/\s*\(.*?\)\s*$/, '').trim(); if (name.length < 3 || done.has(name.toLowerCase())) return;
    const re = new RegExp('(^|[^\\p{L}\\p{N}])(' + name.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')(?![\\p{L}\\p{N}])', 'iu');
    const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, {acceptNode: n => n.parentElement.closest('.term-tip, h3, a, button') ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT});
    let n;
    while ((n = walker.nextNode())) {
      const m = n.nodeValue.match(re); if (!m) continue;
      const at = m.index + m[1].length, word = m[2];
      const after = n.splitText(at); after.nodeValue = after.nodeValue.slice(word.length);
      const w = document.createElement('span'); w.className = 'term-tip';
      w.innerHTML = `<button type="button" class="term-btn" data-act="termTip" aria-expanded="false" title="What does this mean?">${tE(word)}</button><span class="term-def" hidden> (${tE(t.d.replace(/\.$/, ''))})</span>`;
      n.parentNode.insertBefore(w, after); done.add(name.toLowerCase()); break;
    }
  });
}

Object.assign(A, {
  teachDecide(b){ const c = byId(b.dataset.c), i = +b.dataset.i, key = c.id + ':' + i; if (TEACH_PICK[key] !== undefined) return; TEACH_PICK[key] = +b.dataset.n;
    const sec = document.getElementById('think'), y = window.scrollY; if (!sec) return; sec.outerHTML = teachThink(c, i); window.scrollTo(0, y);
    const f = document.querySelector('#think .teach-decide .fb'); if (f) f.focus({preventScroll:true}); },
  teachDone(t){ S.lessonNotes['done:' + t.dataset.key + ':' + t.dataset.k] = t.checked ? '1' : ''; save(); },
  termTip(b){ const d = b.nextElementSibling, open = b.getAttribute('aria-expanded') === 'true'; b.setAttribute('aria-expanded', String(!open)); if (d) d.hidden = open; }
});
AFTER.push(() => {
  const m = location.hash.match(/^#lesson-(.+)-(\d+)$/); if (!m) return;
  const c = bySlug(m[1]), i = +m[2]; if (!c || !c.lessons || !c.lessons[i]) return;
  jargonize(document.querySelector('#main .teachme'), c.lessons[i].terms);
});
