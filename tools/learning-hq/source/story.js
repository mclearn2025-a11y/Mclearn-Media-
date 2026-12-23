/* ===================== Storyboards for narrated lessons (story.js) =====================
   storySVG(parts, opt) turns what the narrator says into a row of pictures. Each picture belongs to a word and arrives when
   that word is spoken, joined to the one before it. Dollar amounts become money cards, percents become a pie that fills,
   years become a date card. The words and their pictures are in story-words.txt. A picture only shows for a word that is
   really spoken; it adds to the lesson's words and never replaces them. */
const SW = (() => { const m = new Map(); SW_TEXT.trim().split('\n').forEach(l => { const i = l.indexOf(' '), e = l.slice(0, i); l.slice(i + 1).split(',').forEach(w => { if (!m.has(w)) m.set(w, e); }); }); return m; })();
const SW_RE = new RegExp('\\$\\d[\\d,]*(?:\\.\\d\\d)?|\\b\\d{1,3}(?:\\.\\d+)?(?:%| percent\\b)|\\b(?:1[5-9]|20)\\d\\d\\b(?! (?:students|people|dollars|square))|\\b(?:' + [...SW.keys()].sort((a, b) => b.length - a.length).map(w => w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('|') + ')\\b', 'gi');
/* Words so common that they only earn a picture when nothing better is near. */
const SW_WEAK = new Set('📌 🔀 🔗 📅 ⏰ ⬆️ ❓ 💬 🧳 ⭐ 🤲 👥 🪜 🔁 ✅ 📋'.split(' '));
function storyPick(parts, max){
  const all = []; parts.forEach((t, k) => { let m; SW_RE.lastIndex = 0; while ((m = SW_RE.exec(t))) { const w = m[0], pc = /%|percent/i.test(w), e = w[0] === '$' ? '💵' : pc ? 'pie' : /^\d{4}$/.test(w) ? '📅' : SW.get(w.toLowerCase()); if (!e) continue; const num = /\d/.test(w); all.push({k, d:m.index / 14.5, w:pc ? w.replace(/ percent/i, '%') : w, e, num, s:num ? 3 : SW_WEAK.has(e) ? 1 : 2, o:all.length}); } });
  const strong = new Set(all.filter(x => x.s > 1).map(x => x.e)).size; if (strong > 2) for (let i = all.length - 1; i >= 0; i--) if (all[i].s < 2) all.splice(i, 1);
  const seen = new Set(), L = []; all.slice().sort((a, b) => b.s - a.s || a.o - b.o).forEach(x => { const key = x.num ? x.w : x.e; if (x.num && /^\d{4}$/.test(x.w) && L.filter(y => y.e === '📅').length > 1) return; if (seen.has(key)) return; seen.add(key); L.push(x); });
  /* spread across the parts, so every sentence gets its own pictures */
  const out = [], by = parts.map((_, k) => L.filter(x => x.k === k)); for (let r = 0; out.length < max && by.some(q => q.length > r); r++) by.forEach(q => { if (q[r] && out.length < max) out.push(q[r]); });
  return out.sort((a, b) => a.o - b.o);
}
function storySVG(parts, opt){
  opt = opt || {}; const L = storyPick(parts, opt.max || 5); if (L.length < 2 && opt.also) storyPick([opt.also], 4).filter(x => !L.some(y => y.e === x.e)).slice(0, 3 - L.length).reverse().forEach((x, i) => { x.k = 0; x.d = .2 + i * .5; L.unshift(x); }); if (!L.length) L.push({k:0, d:.3, w:opt.word || '', e:opt.icon || '💡', s:1});
  const n = L.length, w = 320 / n, r = Math.min(38, w * .37), y = 46, X = i => w * (i + .5);
  const body = L.map((x, i) => { const cx = X(i), lab = x.w.length > 13 ? x.w.slice(0, 12) + '…' : x.w; let pic;
    if (x.e === 'pie') { const p = Math.min(100, parseFloat(x.w)), a = p / 100 * 2 * Math.PI - Math.PI / 2, R = r - 5; pic = vC(cx, y, R, '#e5e7eb') + (p >= 100 ? vC(cx, y, R, VC1) : `<path d="M${cx} ${y}V${y - R}A${R} ${R} 0 ${p > 50 ? 1 : 0} 1 ${(cx + R * Math.cos(a)).toFixed(1)} ${(y + R * Math.sin(a)).toFixed(1)}Z" fill="${VC1}"/>`); } else pic = vE(cx, y + r * .42, x.e, r * 1.15);
    const c = [VC1, VC2, VC3, VC4, '#7e22ce'][i % 5], t = `rotate(${[-2, 1.5, -1, 2, -1.5][i % 5]} ${cx} ${y})`;
    return (i ? vA(x.k, Math.max(0, x.d - .35), vP(`M${X(i - 1) + r + 3} ${y}Q${(X(i - 1) + cx) / 2} ${y + (i % 2 ? -12 : 12)} ${cx - r - 5} ${y}M${cx - r - 11} ${y - 5}L${cx - r - 5} ${y}L${cx - r - 11} ${y + 5}`, '#6b7280', 2), 'draw') : '') +
      vA(x.k, x.d, `<g transform="${t}">${vP(`M${cx - r} ${y - r + 3}Q${cx} ${y - r - 3} ${cx + r - 2} ${y - r + 1}Q${cx + r + 3} ${y} ${cx + r} ${y + r - 2}Q${cx} ${y + r + 3} ${cx - r + 2} ${y + r}Q${cx - r - 3} ${y} ${cx - r} ${y - r + 3}Z`, c, 2.5, '#fff')}${pic}</g>`) + vA(x.k, x.d + .15, vT(cx, y + r + 19, lab, n > 4 ? 10.5 : 13, VINK, 700)); }).join('');
  return `<svg class="viz story" viewBox="0 0 320 116" role="img" aria-label="${esc('Pictures: ' + L.map(x => x.w).join(', '))}" data-n="${parts.length}">${body}</svg>`;
}
