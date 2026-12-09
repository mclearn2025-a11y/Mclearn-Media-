/* ===================== Video and audio for every lesson =====================
   Videos live free on YouTube (McLearn Media's channel). Each lesson shows its video when one is listed, and every lesson
   can always be heard with the device's own voice (full lesson or a 2-minute summary).

   HOW TO ADD A VIDEO (no rebuild needed):
   1. Record the lesson using the script from the Video studio page (#studio), and upload it to YouTube
      (Public or Unlisted).
   2. In the Video studio, paste the YouTube link next to the lesson, then press "Copy media file".
   3. On GitHub, open learn/media.json, replace its text with what you copied, and commit. It is live in about a minute.
   A lesson can also carry "video" (a YouTube link or ID) and "audio" (an .mp3 link) in its course source file.

   ACCESSIBILITY FIELDS (optional, per lesson in media.json):
     "captions": true          the YouTube video has edited (not only automatic) captions
     "mp4": "https://…mp4"     a self-hosted video instead of YouTube, played with the browser's own controls
     "vtt": "https://…vtt"     WebVTT captions for the mp4 (shown by default)
     "transcript": "text"      a full transcript, shown under the video or audio
   Nothing ever plays by itself: videos load only when the learner presses play. */
I.studio = '<rect x="3" y="6" width="13" height="12" rx="2"/><path d="M16 10l5-3v10l-5-3z"/>';
NAV.push(['studio', 'Video studio']);
const MEDIA = {data:{}, loaded:false, draft:null};
function loadMedia(){ return fetch('media.json', {cache:'no-cache'}).then(r => r.ok ? r.json() : {}).catch(() => ({})).then(j => { MEDIA.data = j && typeof j === 'object' ? j : {}; MEDIA.loaded = true; }); }
loadMedia().then(() => { if (/^#(lesson-|studio)/.test(location.hash)) redraw(); });
const ytId = v => { v = String(v || '').trim(); const m = v.match(/(?:youtu\.be\/|v=|embed\/|shorts\/|live\/)([A-Za-z0-9_-]{11})/); return m ? m[1] : /^[A-Za-z0-9_-]{11}$/.test(v) ? v : ''; };
function lessonMedia(c, i){ const l = c.lessons[i] || {}, m = (MEDIA.data[c.id] || {})[i] || {};
  const https = v => /^https:\/\//.test(v || '') ? v : '';
  return {yt:ytId(m.youtube || m.video || l.video), audio:https(m.audio || l.audio), mp4:https(m.mp4), vtt:https(m.vtt), captions:!!m.captions || !!https(m.vtt), transcript:String(m.transcript || l.transcript || ''), title:m.title || ''}; }

AFTER.push(() => {
  const m = location.hash.match(/^#lesson-(.+)-(\d+)$/), art = document.querySelector('#main article.reading'); if (!m || !art || document.getElementById('watch')) return;
  const c = bySlug(m[1]), i = +m[2], md = lessonMedia(c, i), anchor = art.querySelector('.objective'); if (!anchor) return;
  anchor.insertAdjacentHTML('afterend', `<section class="watch noprint" id="watch" aria-label="Watch or listen">
    ${md.mp4 ? `<video controls preload="none" playsinline style="width:100%;border-radius:14px" title="Video: ${esc(c.lessons[i].title)}"><source src="${esc(md.mp4)}" type="video/mp4">${md.vtt ? `<track kind="captions" srclang="en" label="English" src="${esc(md.vtt)}" default>` : ''}</video>`
      : md.yt ? `<div class="yt" data-yt="${md.yt}"><button class="ytplay" data-act="ytPlay" data-id="${md.yt}" aria-label="Play the video for this lesson: ${esc(c.lessons[i].title)}"><img src="https://i.ytimg.com/vi/${md.yt}/hqdefault.jpg" alt="" loading="lazy"><span aria-hidden="true">${PLAY}</span></button></div>` : ''}
    ${md.mp4 || md.yt ? `<p class="tiny muted">${md.yt && !md.mp4 ? `Video plays from YouTube${navigator.onLine ? '' : ' and needs a connection'}. ` : ''}${md.captions ? 'Captions are on by default.' : md.yt ? 'Captions coming soon; YouTube\'s automatic captions are on in the meantime.' : 'Captions coming soon.'}</p>` : ''}
    ${md.audio ? `<audio controls preload="none" src="${esc(md.audio)}" style="width:100%" title="Audio: ${esc(c.lessons[i].title)}"></audio>` : ''}
    ${md.yt || md.mp4 || md.audio ? `<details><summary>Transcript</summary>${md.transcript ? paras(md.transcript) : '<p class="small">A word-for-word transcript is coming soon. The full lesson text on this page covers everything in the recording.</p>'}</details>` : ''}
    <div class="row">${DEV.speech ? `<button class="btn sm quiet" data-act="listenSummary" data-c="${c.slug}" data-i="${i}">${PLAY}2-minute audio summary</button>` : ''}
    ${md.yt ? '' : '<span class="tiny muted">Video for this lesson is coming. Until then, listen with your device\'s voice.</span>'}</div></section>`);
});
function summaryText(c, i){ const l = c.lessons[i], ideas = keyIdeas(l, 7);
  return [`Lesson ${i + 1}: ${l.title}. In two minutes.`, `By the end, you should be able to ${String(l.objective || '').replace(/^[A-Z]/, x => x.toLowerCase())}`, ...ideas,
    (l.terms || []).length ? 'Key terms: ' + l.terms.slice(0, 5).map(t => t.t + ', ' + firstSentence(t.d)).join('. ') + '.' : '', 'Now try the quick check to lock it in.'].filter(Boolean); }

/* ---------- Video scripts, written from each lesson ---------- */
const wordsIn = t => String(t || '').split(/\s+/).filter(Boolean).length;
function videoScript(c, i){
  const l = c.lessons[i], ideas = keyIdeas(l, 8), ex = String(l.example || '').split(/\n\s*\n/).map(p => p.trim()).filter(Boolean), q = (l.quiz || [])[0], nx = c.lessons[i + 1];
  const S1 = [];
  S1.push(['TITLE CARD', `McLearn Media · ${c.title}\nLesson ${i + 1}: ${l.title}`]);
  S1.push(['HOOK (about 15 seconds)', `Welcome back to McLearn Media. In this lesson, "${l.title}," you'll learn to ${String(l.objective || '').replace(/^[A-Z]/, x => x.toLowerCase()).replace(/\.$/, '')}. ${c.division === 'academic' ? 'This shows up on the test, so stay with me.' : 'Let\'s get into it.'}`]);
  ideas.forEach((t, k) => { const term = (l.terms || []).find(x => lc(t).includes(lc(x.t)));
    S1.push([`TEACH ${k + 1}`, `${t}${term ? `\n[ON SCREEN: ${term.t}: ${term.d}]` : `\n[ON SCREEN: ${t.split(/[,:;]/)[0].slice(0, 70)}]`}`]); });
  if (ex.length) S1.push(['SHOW ME: WORKED EXAMPLE', ex.slice(0, 3).join('\n\n') + '\n[ON SCREEN: walk through each step as you say it]']);
  if ((l.terms || []).length) S1.push(['KEY TERMS RECAP', l.terms.map(t => `${t.t}: ${t.d}`).join('\n')]);
  if (q) S1.push(['CHECK YOURSELF', `Pause the video and answer this:\n${q.q}\n${q.choices.map((x, n) => 'ABCDE'[n] + ') ' + x).join('\n')}\n[PAUSE 3 SECONDS]\nThe answer is ${'ABCDE'[q.answer]}: ${q.choices[q.answer]}. ${q.explanation}`]);
  S1.push(['CLOSE (about 15 seconds)', `That's ${l.title}. Open the McLearn Media Learning Headquarters app to do the quick check, try the practice exercises and ask the AI tutor anything you're unsure about.${nx ? ` Next up: "${nx.title}."` : ' You have reached the end of this course. Take the final practice test next.'} See you there.`]);
  const words = S1.reduce((n, s) => n + wordsIn(s[1].replace(/\[[^\]]*\]/g, '')), 0);
  return {parts:S1, words, min:Math.max(1, Math.round(words / 140))};
}
const scriptText = (c, i) => { const s = videoScript(c, i); return `VIDEO SCRIPT · ${c.title} · Lesson ${i + 1}: ${c.lessons[i].title}\nAbout ${s.min} minute${s.min === 1 ? '' : 's'} at a relaxed pace (${s.words} words). Lines in [brackets] are on-screen or production notes, not spoken.\n\n` + s.parts.map(([h, t]) => `== ${h} ==\n${t}`).join('\n\n') + `\n\nSuggested YouTube title: ${c.lessons[i].title} | ${c.title} | McLearn Media\nSuggested description: ${c.lessons[i].objective} Free lesson, practice and AI tutor: https://mclearn-media.pages.dev/learn/#lesson-${c.slug}-${i}${c.division === 'academic' ? '\nIndependent study material. Not affiliated with or endorsed by ' + (c.publisher || 'the test publisher') + '.' : ''}`; };
function dl(name, text, type){ const blob = new Blob([text], {type:type || 'text/plain'}), url = URL.createObjectURL(blob), a = document.createElement('a'); a.href = url; a.download = name; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(url), 1000); }

const ST = {cid:null, open:null};
V.studio = () => {
  const c = byId(ST.cid) || courses.find(x => FULL[x.id]) || courses[0]; ST.cid = c.id;
  if (FULL[c.id] && !c.full) { ensureFull(c).then(() => location.hash === '#studio' && redraw()); return `<h1 tabindex="-1">Video studio</h1><p class="muted">Opening ${esc(c.title)}…</p>`; }
  const D = MEDIA.draft || (MEDIA.draft = JSON.parse(JSON.stringify(MEDIA.data || {}))), cm = D[c.id] || {}, have = c.lessons.filter((_, i) => lessonMedia(c, i).yt).length;
  return `<h1 tabindex="-1">Video studio</h1><p class="muted reading">For McLearn Media staff. Every lesson has a ready-to-record video script written from the lesson itself. Record it, upload it free to YouTube, then paste the link here so the video appears at the top of the lesson for every learner.</p>
  <section class="band"><div class="row"><label for="stc">Course</label><select id="stc" data-act="studioCourse" style="width:auto">${courses.filter(x => FULL[x.id]).map(x => opt(x.id, c.id, x.title)).join('')}</select>
    <button class="btn sm quiet" data-act="studioAll">Download all ${c.lessons.length} scripts</button></div>
    <p class="small" style="margin-top:10px">${have} of ${nLessons(c)} lessons have a video. Learners can always listen to any lesson with their device's voice.</p></section>
  <section class="band"><h2>Lessons</h2><ol class="lessons">${c.lessons.map((l, i) => { const md = lessonMedia(c, i), s = videoScript(c, i), cur = (cm[i] || {}).youtube || '';
    return `<li class="${md.yt ? 'done' : ''}"><span class="n" aria-hidden="true">${md.yt ? '▶' : i + 1}</span><div><b>${esc(l.title)}</b><small>Script: about ${s.min} min · ${md.yt ? 'video live' : 'no video yet'}</small>
      <div class="row" style="margin-top:6px"><label class="sr" for="yt${i}">YouTube link for lesson ${i + 1}</label><input id="yt${i}" data-yt="${i}" value="${esc(cur)}" placeholder="Paste YouTube link" style="flex:2 1 200px">
      <button class="btn sm quiet" data-act="studioScript" data-i="${i}">${ST.open === i ? 'Hide script' : 'Script'}</button><button class="btn sm ghost" data-act="studioDl" data-i="${i}">Download</button></div>
      ${ST.open === i ? `<pre class="script">${esc(scriptText(c, i))}</pre><button class="btn sm quiet" data-act="studioCopy" data-i="${i}">Copy script</button>` : ''}</div></li>`; }).join('')}</ol></section>
  <section class="band"><h2>Publish the videos</h2><p>When you have pasted links, copy the media file and paste it into <code>learn/media.json</code> on GitHub (open the file, press the pencil, replace everything, then "Commit changes"). The site updates in about a minute. No rebuild is needed.</p>
    <div class="row"><button class="btn" data-act="studioCopyMedia">Copy media file</button><button class="btn quiet" data-act="studioDlMedia">Download media.json</button>
    <a class="btn ghost" href="https://github.com/mclearn2025-a11y/Mclearn-Media-/edit/main/learn/media.json" target="_blank" rel="noopener">Open media.json on GitHub</a></div>
    <h3>Recording tips</h3><ul class="small"><li>Keep each video 3 to 7 minutes. The script's timing assumes a relaxed 140 words a minute.</li><li>Turn on YouTube's automatic captions, then correct them; captions help every learner and are needed for accessibility.</li><li>Use the lesson title in the video title so learners can find it, and link back to the lesson (the script includes a description).</li><li>For exam courses, keep the line saying the course is independent and not affiliated with the test publisher.</li></ul></section>`;
};
document.addEventListener('input', e => { const k = e.target.dataset.yt; if (k === undefined || !MEDIA.draft || e.target.tagName !== 'INPUT') return; const cid = ST.cid, id = ytId(e.target.value);
  MEDIA.draft[cid] = MEDIA.draft[cid] || {}; if (id) MEDIA.draft[cid][k] = {...(MEDIA.draft[cid][k] || {}), youtube:'https://youtu.be/' + id}; else if (!e.target.value.trim() && MEDIA.draft[cid][k]) delete MEDIA.draft[cid][k].youtube;
  e.target.setAttribute('aria-invalid', String(!!e.target.value.trim() && !id)); });
const mediaJSON = () => { const D = MEDIA.draft || MEDIA.data, out = {}; Object.keys(D).sort().forEach(cid => { const x = {}; Object.keys(D[cid] || {}).sort((a, b) => (a === 'intro' ? -1 : b === 'intro' ? 1 : a - b)).forEach(i => { const v = D[cid][i]; if (v && (v.youtube || v.audio || v.audio_es || v.youtube_es)) x[i] = v; }); if (Object.keys(x).length) out[cid] = x; }); return JSON.stringify(out, null, 2) + '\n'; };
Object.assign(A, {
  ytPlay(b){ const w = b.closest('.yt'); w.innerHTML = `<iframe src="https://www.youtube-nocookie.com/embed/${b.dataset.id}?autoplay=1&rel=0&cc_load_policy=1&cc_lang_pref=en" title="Lesson video: ${esc(b.getAttribute('aria-label').replace(/^Play the video for this lesson: /, ''))}" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen loading="lazy"></iframe>`; },
  listenSummary(b){ if (SPK.on) { speakStop(); return; } const c = bySlug(b.dataset.c), lines = summaryText(c, +b.dataset.i); speakStart(() => lines.map(t => { const p = document.createElement('p'); p.textContent = t; return p; })); },
  studioCourse(t){ ST.cid = t.value; ST.open = null; redraw(); },
  studioScript(b){ ST.open = ST.open === +b.dataset.i ? null : +b.dataset.i; redraw(); },
  studioDl(b){ const c = byId(ST.cid), i = +b.dataset.i; dl(`${c.id}-lesson-${String(i + 1).padStart(2, '0')}-script.txt`, scriptText(c, i)); },
  studioCopy(b){ copy(scriptText(byId(ST.cid), +b.dataset.i), 'Script copied.'); },
  studioAll(){ const c = byId(ST.cid); dl(`${c.id}-all-video-scripts.txt`, c.lessons.map((_, i) => scriptText(c, i)).join('\n\n' + '='.repeat(60) + '\n\n')); },
  studioCopyMedia(){ copy(mediaJSON(), 'Media file copied. Paste it into learn/media.json on GitHub.'); },
  studioDlMedia(){ dl('media.json', mediaJSON(), 'application/json'); }
});
