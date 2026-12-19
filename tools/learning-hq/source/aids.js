/* Unit study aids (data in src<tag>/aids.py, stored as unit.aids by merge.py): a quick-reference table, memory
   anchors and video search ideas for each unit. Shown inside each unit of the course outline and at the end of every
   lesson in that unit. Video ideas are search topics that open a YouTube search; McLearn does not pick the videos. */
function aidsHTML(c, u, ui, open){
  const a = u && u.aids; if (!a) return '';
  const t = a.table, es = a.lang === 'es', yt = s => 'https://www.youtube.com/results?search_query=' + encodeURIComponent(s);
  const L = es ? {sum:`Apoyos de estudio de la unidad ${ui + 1}`, sub:'tabla de referencia rápida, claves para recordar, ideas de videos', anc:'Claves para recordar', vid:'Temas de video para buscar',
      note:'Estos enlaces abren una búsqueda en YouTube, así que los resultados vienen de YouTube, no de McLearn. Verifica que el video sea correcto y actual, y revísalo antes de mostrarlo a niños.'}
    : {sum:`Unit ${ui + 1} study aids`, sub:'quick-reference table, memory anchors, video ideas', anc:'Memory anchors', vid:'Video topics to search',
      note:'These open a YouTube search, so results come from YouTube, not McLearn. Check that a video is accurate and recent, and preview it before sharing with children.'};
  return `<details class="aids" lang="${es ? 'es' : 'en'}"${open ? ' open' : ''}><summary><b>${L.sum}</b> <span class="muted small">· ${L.sub}</span></summary>
    <div class="aidsbody"><h3>${esc(t.title)}</h3>
    <table class="stack"><thead><tr>${t.head.map(h => `<th scope="col">${esc(h)}</th>`).join('')}</tr></thead><tbody>${t.rows.map(r => `<tr>${r.map((v, k) => k ? `<td data-l="${esc(t.head[k])}">${esc(v)}</td>` : `<th scope="row">${esc(v)}</th>`).join('')}</tr>`).join('')}</tbody></table>
    <h3>${L.anc}</h3><ul class="list">${(a.anchors || []).map(([cue, m]) => `<li><b>${esc(cue)}</b>: ${esc(m)}</li>`).join('')}</ul>
    ${a.videos && a.videos.length ? `<h3>${L.vid}</h3><p class="muted small">${L.note}</p><ul class="list">${a.videos.map(v=>`<li><a href="${esc(yt(v))}" target="_blank" rel="noopener">${esc(v)}</a></li>`).join('')}</ul>` : ''}</div></details>`;
}
function lessonAidsHTML(c, i){
  if (!c.units) return '';
  let n = 0;
  for (let ui = 0; ui < c.units.length; ui++){ n += c.units[ui].lessons.length; if (i < n) return aidsHTML(c, c.units[ui], ui, false); }
  return '';
}
