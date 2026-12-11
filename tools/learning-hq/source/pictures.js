/* ===================== Pictures: lesson diagrams, concept maps and section icons (pictures.js) =====================
   Every picture is original McLearn artwork drawn in code (SVG): nothing to download, no outside service, works offline,
   follows light/dark mode and the learner's text size, and every picture has a text description for screen readers.

   WHAT LEARNERS SEE
   - "Picture this": a topic diagram (process flow, cycle, pyramid, timeline, chart...) in lessons that match an entry
     in PICS below. It sits after the lesson's opening paragraphs.
   - "Key ideas map": a concept map of the lesson's key terms, in EVERY lesson, just above "Key terms".
   - Each picture has an "Enlarge" button (handy on phones) and appears again inside the lesson's slide video.

   HOW TO ADD A PICTURE
   Add an entry to PICS: {re:/words in the lesson title/i, c:/course id/ (optional), t:'Caption title', k:'kind', ...data}.
   Kinds: flow, cycle, pyramid, columns, hub, timeline, continuum, matrix, venn, donut, bars, or a custom drawing (k:'x', f:fn).
   A lesson shows at most two topic pictures. Keep facts checkable: name the model or source in "src". */
(() => {
const PW = 640, PN = 340;                       // wide and narrow drawing widths
let uid = 0;
const e = s => String(s == null ? '' : s).replace(/[&<>"']/g, ch => ({'&':'&amp;', '<':'&lt;', '>':'&gt;', '"':'&quot;', "'":'&#39;'})[ch]);
function wrap(s, max){ const out = []; let cur = ''; String(s || '').split(/\s+/).filter(Boolean).forEach(w => { if (!cur) cur = w; else if ((cur + ' ' + w).length <= max) cur += ' ' + w; else { out.push(cur); cur = w; } }); if (cur) out.push(cur); return out; }
const fit = (w, fs, b) => Math.max(6, Math.floor(w / (fs * (b ? 0.62 : 0.56))));
// multi-line text centred (a='middle') or left (a='start') at x,y (y = first baseline)
function T(x, y, s, o){ o = o || {}; const fs = o.fs || 18, lines = Array.isArray(s) ? s : (o.w ? wrap(s, fit(o.w, fs, o.b)) : [String(s)]), lh = o.lh || fs * 1.25;
  return `<text x="${x}" y="${y}" font-size="${fs}" text-anchor="${o.a || 'middle'}" class="${o.c || 't'}"${o.b ? ' font-weight="700"' : ''}>${lines.map((l, i) => `<tspan x="${x}" dy="${i ? lh : 0}">${e(l)}</tspan>`).join('')}</text>`; }
const nLines = (s, w, fs) => wrap(s, fit(w, fs)).length;
const defs = id => `<defs><marker id="${id}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="ar"/></marker></defs>`;
const arrow = (x1, y1, x2, y2, id, cls) => `<path d="M${x1} ${y1}L${x2} ${y2}" class="${cls || 'ln'}" stroke-width="2.5" marker-end="url(#${id})"/>`;
const svg = (w, h, label, body) => `<svg viewBox="0 0 ${w} ${h}" role="img" aria-label="${e(label)}" focusable="false">${body}</svg>`;
const FILL = n => 'f' + (n % 4), KEY = n => 'k' + (n % 5), STR = n => 's' + (n % 4);
const box = (x, y, w, h, n, r) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r == null ? 12 : r}" class="${FILL(n)} ${STR(n)}" stroke-width="2"/>`;
const pair = it => Array.isArray(it) ? it : [it, ''];

/* ---------- Generic kinds. Each returns {w: wide svg, n: narrow svg (optional), alt} ---------- */
const K = {};
// Process flow: steps [[title, detail]]
K.flow = (p, label) => {
  const st = p.steps.map(pair), id = 'pa' + (++uid), n = st.length, per = n <= 4 ? n : Math.ceil(n / 2), rows = Math.ceil(n / per);
  const gap = 34, bw = (PW - 20 - gap * (per - 1)) / per, fs = per >= 4 ? 15 : 17, bh = Math.max(...st.map(s => 30 + wrap(s[0], fit(bw - 16, fs, 1)).length * fs * 1.25 + (s[1] ? nLines(s[1], bw - 16, 13) * 16 + 6 : 0))) + 10;
  let b = defs(id), H = 10 + rows * bh + (rows - 1) * 44 + 10;
  st.forEach((s, i) => { const r = Math.floor(i / per), cIdx = i % per, col = r % 2 ? per - 1 - cIdx : cIdx, x = 10 + col * (bw + gap), y = 10 + r * (bh + 44);
    b += box(x, y, bw, bh, i) + `<circle cx="${x + 16}" cy="${y + 16}" r="11" class="${KEY(i)}"/>` + T(x + 16, y + 21, String(i + 1), {fs:13, c:'tw', b:1});
    const tl = wrap(s[0], fit(bw - 16, fs, 1)); b += T(x + bw / 2, y + 34 + fs, tl, {fs, b:1});
    if (s[1]) b += T(x + bw / 2, y + 38 + fs + tl.length * fs * 1.25, s[1], {fs:13, w:bw - 16, c:'tm'});
    if (i < n - 1) { const nr = Math.floor((i + 1) / per); if (nr === r) { const dir = r % 2 ? -1 : 1, ax = dir > 0 ? x + bw + 4 : x - 4; b += arrow(ax, y + bh / 2, ax + dir * (gap - 8), y + bh / 2, id); } else b += arrow(x + bw / 2, y + bh + 4, x + bw / 2, y + bh + 38, id); } });
  // narrow: vertical
  const nb = PN - 20, nfs = 15; let y = 10, nbody = defs(id + 'n');
  st.forEach((s, i) => { const tl = wrap(s[0], fit(nb - 44, nfs, 1)), dl = s[1] ? wrap(s[1], fit(nb - 44, 13)) : [], h = 16 + tl.length * nfs * 1.25 + (dl.length ? dl.length * 16 + 4 : 0) + 6;
    nbody += box(10, y, nb, h, i) + `<circle cx="30" cy="${y + h / 2}" r="11" class="${KEY(i)}"/>` + T(30, y + h / 2 + 5, String(i + 1), {fs:13, c:'tw', b:1}) + T(50, y + 12 + nfs, tl, {fs:nfs, a:'start', b:1});
    if (dl.length) nbody += T(50, y + 16 + nfs + tl.length * nfs * 1.25, dl, {fs:13, a:'start', c:'tm'});
    y += h; if (i < n - 1) { nbody += arrow(PN / 2, y + 3, PN / 2, y + 23, id + 'n'); y += 28; } });
  return {w:svg(PW, H, label, b), n:svg(PN, y + 10, label, nbody)};
};
// Cycle: items [[title, detail]] arranged in a loop
K.cycle = (p, label) => {
  const it = p.items.map(pair), n = it.length, id = 'pc' + (++uid), cx = PW / 2, cy = 215, R = n <= 3 ? 130 : 150, bw = n > 5 ? 150 : 170, fs = 15;
  let b = defs(id) + `<circle cx="${cx}" cy="${cy}" r="${R}" class="ln" stroke-width="2" stroke-dasharray="6 7"/>`;
  if (p.center) b += T(cx, cy - 4, wrap(p.center, 16), {fs:16, b:1, c:'tm'});
  it.forEach((s, i) => { const a = -Math.PI / 2 + i * 2 * Math.PI / n, a2 = a + Math.PI / n, x = cx + R * Math.cos(a), y = cy + R * Math.sin(a);
    b += `<path d="M${cx + (R + 0) * Math.cos(a2 - 0.08)} ${cy + R * Math.sin(a2 - 0.08)}L${cx + R * Math.cos(a2 + 0.02)} ${cy + R * Math.sin(a2 + 0.02)}" class="ln" stroke-width="3" marker-end="url(#${id})"/>`;
    const tl = wrap(s[0], fit(bw - 14, fs, 1)), dl = s[1] ? wrap(s[1], fit(bw - 14, 12)) : [], h = 14 + tl.length * fs * 1.2 + dl.length * 15 + 4;
    b += box(x - bw / 2, y - h / 2, bw, h, i) + T(x, y - h / 2 + 10 + fs, tl, {fs, b:1}) + (dl.length ? T(x, y - h / 2 + 14 + fs + tl.length * fs * 1.2, dl, {fs:12, c:'tm'}) : ''); });
  const fl = K.flow({steps:it}, label);
  return {w:svg(PW, 430, label, b), n:fl.n.replace('</svg>', '') + '</svg>', loop:true};
};
// Pyramid (top level first). invert:true draws widest at top.
K.pyramid = (p, label) => {
  const lv = p.levels.map(pair), n = lv.length, rowH = n > 5 ? 50 : 60;
  const draw = (W, fs, side) => { let b = ''; const maxW = side ? W * 0.6 : W - 20, minW = maxW * 0.5, x0 = side ? 10 : 10;
    lv.forEach((s, i) => { const k = p.invert ? n - 1 - i : i, w = minW + (maxW - minW) * (n === 1 ? 1 : k / (n - 1)), x = x0 + (maxW - w) / 2, y = 10 + i * (rowH + 4);
      b += `<rect x="${x}" y="${y}" width="${w}" height="${rowH}" rx="8" class="${FILL(i)} ${STR(i)}" stroke-width="2"/>`;
      if (side) { const tl = wrap(s[0], fit(w - 12, fs, 1)).slice(0, 2); b += T(x0 + maxW / 2, y + rowH / 2 + fs * 0.36 - (tl.length - 1) * fs * 0.62, tl, {fs, b:1}); if (s[1]) b += T(x0 + maxW + 16, y + rowH / 2 - (nLines(s[1], W - maxW - 30, 13) - 1) * 8 + 4, s[1], {fs:13, w:W - maxW - 30, a:'start', c:'tm'}); }
      else { const t = wrap(s[0], fit(w - 12, fs)); b += T(x + w / 2, y + (s[1] ? 20 : rowH / 2 + 6), t.slice(0, 1), {fs, b:1}); if (s[1]) b += T(x + w / 2, y + 40, wrap(s[1], fit(w - 10, 12)).slice(0, 1), {fs:12, c:'tm'}); } });
    return b; };
  const H = 20 + n * (rowH + 4);
  return {w:svg(PW, H, label, draw(PW, 16, true)), n:svg(PN, H, label, draw(PN, 14, false))};
};
// Columns: cols [[heading, [lines]]]
K.columns = (p, label) => {
  const cols = p.cols, n = cols.length, per = n <= 4 ? n : 3, rows = Math.ceil(n / per), gap = 12, bw = (PW - 20 - gap * (per - 1)) / per, fs = n >= 4 ? 15 : 16, bs = n >= 4 ? 13 : 14;
  const hOf = (c, w) => 20 + wrap(c[0], fit(w - 16, fs, 1)).length * fs * 1.25 + 8 + (c[1] || []).reduce((a, l) => a + wrap(l, fit(w - 26, bs)).length * bs * 1.3 + 5, 0) + 6;
  const draw = (W, per, bw) => { let b = '', y = 10; for (let r = 0; r < Math.ceil(n / per); r++) { const row = cols.slice(r * per, r * per + per), h = Math.max(...row.map(c => hOf(c, bw)));
      row.forEach((c, k) => { const i = r * per + k, x = 10 + k * (bw + gap), tl = wrap(c[0], fit(bw - 16, fs, 1)); b += box(x, y, bw, h, i) + `<rect x="${x}" y="${y}" width="${bw}" height="6" rx="3" class="${KEY(i)}"/>` + T(x + bw / 2, y + 14 + fs, tl, {fs, b:1});
        let yy = y + 22 + fs + tl.length * fs * 1.25; (c[1] || []).forEach(l => { const ll = wrap(l, fit(bw - 26, bs)); b += `<circle cx="${x + 13}" cy="${yy - bs / 3}" r="2.6" class="${KEY(i)}"/>` + T(x + 21, yy, ll, {fs:bs, a:'start', lh:bs * 1.3}); yy += ll.length * bs * 1.3 + 5; }); });
      y += h + gap; } return {b, H:y}; };
  const wd = draw(PW, per, bw), nd = draw(PN, 1, PN - 20);
  return {w:svg(PW, wd.H, label, wd.b), n:svg(PN, nd.H, label, nd.b)};
};
// Hub: center + spokes
K.hub = (p, label) => {
  const it = p.items.map(pair), n = it.length, cx = PW / 2, cy = n > 6 ? 230 : 200, R = n > 6 ? 175 : 150, bw = n > 6 ? 150 : 168, fs = 14;
  let b = '';
  it.forEach((s, i) => { const a = -Math.PI / 2 + i * 2 * Math.PI / n; b += `<line x1="${cx}" y1="${cy}" x2="${cx + R * Math.cos(a) * 1.15}" y2="${cy + R * 0.82 * Math.sin(a)}" class="ln" stroke-width="2"/>`; });
  const ct = wrap(p.center, 14); b += `<ellipse cx="${cx}" cy="${cy}" rx="88" ry="${30 + ct.length * 9}" class="k0"/>` + T(cx, cy + 6 - (ct.length - 1) * 9, ct, {fs:16, b:1, c:'tw'});
  it.forEach((s, i) => { const a = -Math.PI / 2 + i * 2 * Math.PI / n, x = cx + R * Math.cos(a) * 1.15, y = cy + R * 0.82 * Math.sin(a), tl = wrap(s[0], fit(bw - 12, fs, 1)), dl = s[1] ? wrap(s[1], fit(bw - 12, 12)) : [], h = 12 + tl.length * fs * 1.2 + dl.length * 15 + 6;
    b += box(x - bw / 2, y - h / 2, bw, h, i + 1) + T(x, y - h / 2 + 8 + fs, tl, {fs, b:1}) + (dl.length ? T(x, y - h / 2 + 12 + fs + tl.length * fs * 1.2, dl, {fs:12, c:'tm'}) : ''); });
  // narrow: center bar then a tree list
  let y = 10, nb = ''; const cl = wrap(p.center, fit(PN - 40, 16)); nb += `<rect x="10" y="${y}" width="${PN - 20}" height="${18 + cl.length * 20}" rx="12" class="k0"/>` + T(PN / 2, y + 24, cl, {fs:16, b:1, c:'tw'}); y += 18 + cl.length * 20 + 12;
  const top = y; it.forEach((s, i) => { const tl = wrap(s[0], fit(PN - 70, 14)), dl = s[1] ? wrap(s[1], fit(PN - 70, 12)) : [], h = 12 + tl.length * 17 + dl.length * 15 + 6;
    nb += `<path d="M24 ${y + h / 2}h16" class="ln" stroke-width="2"/>` + box(40, y, PN - 50, h, i + 1) + T(50, y + 8 + 14, tl, {fs:14, a:'start', b:1}) + (dl.length ? T(50, y + 12 + 14 + tl.length * 17, dl, {fs:12, a:'start', c:'tm'}) : ''); y += h + 8; });
  nb = `<path d="M24 ${top - 12}V${y - 8 - 14}" class="ln" stroke-width="2"/>` + nb;
  return {w:svg(PW, n > 6 ? 460 : 400, label, b), n:svg(PN, y + 4, label, nb)};
};
// Timeline: ev [[date, text]]
K.timeline = (p, label) => {
  const ev = p.ev, n = ev.length, x0 = 86, x1 = PW - 86, y = 180, step = (x1 - x0) / Math.max(1, n - 1), bw = Math.min(160, step * 1.75);
  let b = `<path d="M${x0 - 20} ${y}H${x1 + 20}" class="ln" stroke-width="4"/>`;
  ev.forEach(([d, t], i) => { const x = n === 1 ? PW / 2 : x0 + i * step, up = i % 2 === 0, tl = wrap(t, fit(bw, 13)).slice(0, 5), h = tl.length * 16;
    b += `<circle cx="${x}" cy="${y}" r="9" class="${KEY(i)}"/><path d="M${x} ${y + (up ? -12 : 12)}V${up ? y - 34 : y + 34}" class="ln" stroke-width="2"/>`;
    b += up ? T(x, y - 44 - h, d, {fs:15, b:1}) + T(x, y - 40 - h + 18, tl, {fs:13, c:'tm', lh:16}) : T(x, y + 54, d, {fs:15, b:1}) + T(x, y + 72, tl, {fs:13, c:'tm', lh:16}); });
  let yy = 14, nb = ''; const top = yy;
  ev.forEach(([d, t], i) => { const tl = wrap(t, fit(PN - 120, 13)); nb += `<circle cx="26" cy="${yy + 6}" r="8" class="${KEY(i)}"/>` + T(44, yy + 12, d, {fs:14, a:'start', b:1}) + T(44, yy + 30, tl, {fs:13, a:'start', c:'tm', lh:16}); yy += 30 + tl.length * 16 + 10; });
  nb = `<path d="M26 ${top + 6}V${yy - 20}" class="ln" stroke-width="3"/>` + nb;
  return {w:svg(PW, 330, label, b), n:svg(PN, yy, label, nb)};
};
// Continuum: items in order from simple/early to complex/late
K.continuum = (p, label) => {
  const it = p.items.map(pair), n = it.length, id = 'pq' + (++uid), gap = 8, bw = (PW - 20 - gap * (n - 1)) / n, fs = n > 5 ? 13 : 15;
  let b = defs(id) + `<path d="M14 40H${PW - 18}" class="ln" stroke-width="4" marker-end="url(#${id})"/>` + T(14, 26, p.left || '', {fs:13, a:'start', c:'tm', b:1}) + T(PW - 14, 26, p.right || '', {fs:13, a:'end', c:'tm', b:1});
  const hMax = Math.max(...it.map(s => 16 + wrap(s[0], fit(bw - 10, fs, 1)).length * fs * 1.2 + (s[1] ? wrap(s[1], fit(bw - 10, 12)).length * 15 + 4 : 0)));
  it.forEach((s, i) => { const x = 10 + i * (bw + gap), y = 58 + i * (p.stairs === false ? 0 : 10), tl = wrap(s[0], fit(bw - 10, fs, 1));
    b += box(x, y, bw, hMax, i) + T(x + bw / 2, y + 8 + fs, tl, {fs, b:1}) + (s[1] ? T(x + bw / 2, y + 12 + fs + tl.length * fs * 1.2, s[1], {fs:12, w:bw - 10, c:'tm', lh:15}) : ''); });
  const fl = K.flow({steps:it}, label);
  return {w:svg(PW, 58 + hMax + n * 10 + 10, label, b), n:fl.n};
};
// 2x2 matrix: x/y axes [low, high, name]; q = [TL, TR, BL, BR] as [title, detail]; mid optional center item
K.matrix = (p, label) => {
  const draw = (W, fs) => { const L = 46, top = 10, cw = (W - L - 10) / 2, ch = W > 400 ? 130 : 120; let b = '';
    p.q.map(pair).forEach((s, i) => { const x = L + (i % 2) * cw, y = top + Math.floor(i / 2) * ch, tl = wrap(s[0], fit(cw - 16, fs)); b += `<rect x="${x + 3}" y="${y + 3}" width="${cw - 6}" height="${ch - 6}" rx="10" class="${FILL(i)} ${STR(i)}" stroke-width="2"/>` + T(x + cw / 2, y + 18 + fs, tl, {fs, b:1}) + (s[1] ? T(x + cw / 2, y + 24 + fs + tl.length * fs * 1.2, wrap(s[1], fit(cw - 16, 12)).slice(0, 4), {fs:12, c:'tm', lh:15}) : ''); });
    if (p.mid) b += `<rect x="${L + cw - 70}" y="${top + ch - 20}" width="140" height="40" rx="20" class="f4 s3" stroke-width="2"/>` + T(L + cw, top + ch + 5, p.mid, {fs:13, b:1});
    const by = top + 2 * ch; b += `<path d="M${L} ${top}V${by}H${W - 6}" class="ln" stroke-width="2.5"/>` + T(L + cw / 2, by + 20, p.x[0], {fs:12, c:'tm'}) + T(L + cw * 1.5, by + 20, p.x[1], {fs:12, c:'tm'}) + T(L + cw, by + 40, p.x[2], {fs:14, b:1});
    b += `<g transform="translate(18 ${top + ch}) rotate(-90)">${T(0, 0, p.y[2], {fs:14, b:1})}</g>` + `<g transform="translate(36 ${top + ch * 1.5}) rotate(-90)">${T(0, 0, p.y[0], {fs:11, c:'tm'})}</g><g transform="translate(36 ${top + ch * 0.5}) rotate(-90)">${T(0, 0, p.y[1], {fs:11, c:'tm'})}</g>`;
    return {b, H:by + 50}; };
  const w = draw(PW, 16), n = draw(PN, 14); return {w:svg(PW, w.H, label, w.b), n:svg(PN, n.H, label, n.b)};
};
// Venn (two sets)
K.venn = (p, label) => {
  const li = (arr, x, y, w) => { let s = '', yy = y; arr.forEach(t => { const l = wrap(t, fit(w, 13)); s += T(x, yy, l, {fs:13, lh:15}); yy += l.length * 15 + 5; }); return s; };
  let b = `<circle cx="235" cy="190" r="170" class="f0 s0" stroke-width="2" fill-opacity=".8"/><circle cx="405" cy="190" r="170" class="f2 s2" stroke-width="2" fill-opacity=".8"/>`;
  b += T(190, 72, p.a, {fs:17, b:1}) + T(450, 72, p.b, {fs:17, b:1}) + T(320, 75, p.bothT || 'Both', {fs:15, b:1, c:'tm'});
  b += li(p.ai, 160, 105, 130) + li(p.bi, 480, 105, 130) + li(p.both, 320, 110, 100);
  const cols = K.columns({cols:[[p.a + ' only', p.ai], [p.bothT || 'Both', p.both], [p.b + ' only', p.bi]]}, label);
  return {w:svg(PW, 380, label, b), n:cols.n};
};
// Donut: data [[label, value]] (values are shares that add to 100)
K.donut = (p, label) => {
  const tot = p.data.reduce((a, d) => a + d[1], 0), draw = (W, side) => { const cx = side ? 170 : W / 2, cy = 160, R = 130, r = 74; let a0 = -Math.PI / 2, b = '';
    p.data.forEach((d, i) => { const a1 = a0 + 2 * Math.PI * d[1] / tot, lg = a1 - a0 > Math.PI ? 1 : 0, P = (rr, a) => `${cx + rr * Math.cos(a)} ${cy + rr * Math.sin(a)}`;
      b += `<path d="M${P(R, a0)}A${R} ${R} 0 ${lg} 1 ${P(R, a1)}L${P(r, a1)}A${r} ${r} 0 ${lg} 0 ${P(r, a0)}z" class="${KEY(i)} pslice" stroke-width="3"/>`;
      const am = (a0 + a1) / 2; if (d[1] / tot >= 0.07) b += T(cx + (R + r) / 2 * Math.cos(am), cy + (R + r) / 2 * Math.sin(am) + 5, Math.round(d[1] / tot * 100) + '%', {fs:15, b:1, c:'tw'}); a0 = a1; });
    if (p.center) b += T(cx, cy + 5 - (wrap(p.center, 12).length - 1) * 8, wrap(p.center, 12), {fs:14, b:1, c:'tm'});
    let ly = side ? 60 : 310; p.data.forEach((d, i) => { const lx = side ? 330 : 20, tl = wrap(d[0] + ' — ' + Math.round(d[1] / tot * 100) + '%', fit(side ? W - lx - 40 : W - 60, 14)); b += `<rect x="${lx}" y="${ly - 13}" width="16" height="16" rx="4" class="${KEY(i)}"/>` + T(lx + 26, ly, tl, {fs:14, a:'start'}); ly += tl.length * 18 + 10; });
    return {b, H:side ? Math.max(330, ly) : ly + 4}; };
  const w = draw(PW, true), n = draw(PN, false); return {w:svg(PW, w.H, label, w.b), n:svg(PN, n.H, label, n.b)};
};
// Horizontal bars: data [[label, value, shown text]]
K.bars = (p, label) => {
  const max = Math.max(...p.data.map(d => d[1])), lab = Math.max(...p.data.map(d => String(d[2] || d[1]).length)), draw = (W, lw) => { let b = '', y = 14; const room = Math.max(60, W - lw - 40 - lab * 8.2); p.data.forEach((d, i) => { const tl = wrap(d[0], fit(lw, 14, 1)), bw = room * d[1] / max, h = Math.max(28, tl.length * 17 + 8);
      b += T(10, y + h / 2 + 5 - (tl.length - 1) * 8.5, tl, {fs:14, a:'start', b:1}) + `<rect x="${lw + 20}" y="${y + 3}" width="${Math.max(3, bw)}" height="${h - 6}" rx="6" class="${KEY(p.one ? 0 : i)}"/>` + (W - lw - 40 - bw < String(d[2] || d[1]).length * 8.2 - 2 ? T(lw + 20, y + h + 14, d[2] || String(d[1]), {fs:13, a:'start', b:1}) : T(lw + 28 + bw, y + h / 2 + 5, d[2] || String(d[1]), {fs:14, a:'start', b:1})); y += h + (W - lw - 40 - bw < String(d[2] || d[1]).length * 8.2 - 2 ? 26 : 10); });
    return {b, H:y + 4}; };
  const w = draw(PW, 190), n = draw(PN, 110); return {w:svg(PW, w.H, label, w.b), n:svg(PN, n.H, label, n.b)};
};

/* ---------- Custom drawings (fixed layout that reads well on phones and computers) ---------- */
const X = {};
const axes = (x0, y0, x1, y1, id) => `${defs(id)}<path d="M${x0} ${y1}V${y0}" class="ln" stroke-width="2" marker-end="url(#${id})"/><path d="M${x0} ${y1}H${x1}" class="ln" stroke-width="2" marker-end="url(#${id})"/>`;
X.slope = () => { const id = 'px' + (++uid), O = [150, 250], u = 36, P = (x, y) => [O[0] + x * u, O[1] - y * u]; let b = defs(id);
  for (let i = -3; i <= 8; i++) b += `<path d="M${O[0] + i * u} 20V380" class="grid"/>`; for (let j = -3; j <= 6; j++) b += `<path d="M20 ${O[1] - j * u}H470" class="grid"/>`;
  b += `<path d="M20 ${O[1]}H470M${O[0]} 380V20" class="ln" stroke-width="2"/>`;
  const a = P(-2, -3), c = P(2.5, 6); b += `<path d="M${a[0]} ${a[1]}L${c[0]} ${c[1]}" class="s0" stroke-width="4"/>`;
  const p1 = P(0, 1), p2 = P(1, 3), p3 = P(1, 1); b += `<path d="M${p1[0]} ${p1[1]}H${p3[0]}" class="s2" stroke-width="4" stroke-dasharray="6 4"/><path d="M${p3[0]} ${p3[1]}V${p2[1]}" class="s1" stroke-width="4" stroke-dasharray="6 4"/>`;
  b += `<circle cx="${p1[0]}" cy="${p1[1]}" r="7" class="k3"/><circle cx="${p2[0]}" cy="${p2[1]}" r="6" class="k0"/>` + T(p3[0] + 30, (p3[1] + p2[1]) / 2 + 5, 'rise 2', {fs:15, b:1, a:'start'}) + T((p1[0] + p3[0]) / 2, p1[1] + 24, 'run 1', {fs:15, b:1});
  b += T(p1[0] - 12, p1[1] - 10, 'b = 1 (y-intercept)', {fs:14, a:'end', b:1}) + T(470, 46, 'y = 2x + 1', {fs:20, a:'end', b:1}) + T(470, 72, 'slope m = rise ÷ run = 2', {fs:15, a:'end', c:'tm'}) + T(470, O[1] - 8, 'x', {fs:14, c:'tm'}) + T(O[0] + 10, 30, 'y', {fs:14, a:'start', c:'tm'});
  return svg(490, 400, 'Coordinate plane showing the line y equals 2x plus 1. It crosses the y-axis at 1, the y-intercept b. From that point the line rises 2 units for every 1 unit of run, so the slope m is 2.', b); };
X.pyth = () => { let b = `<path d="M80 320H400V80z" class="f2 s2" stroke-width="3"/><path d="M380 320V300H400" class="ln" stroke-width="2"/>`;
  b += T(240, 350, 'a = 4', {fs:18, b:1}) + T(420, 205, 'b = 3', {fs:18, b:1, a:'start'}) + T(215, 185, 'c = 5', {fs:18, b:1, a:'end'}) + T(240, 30, 'a² + b² = c²', {fs:24, b:1}) + T(240, 58, '4² + 3² = 16 + 9 = 25 = 5²', {fs:16, c:'tm'}) + T(110, 308, 'θ', {fs:16, c:'tm'});
  return svg(490, 370, 'Right triangle with legs a equals 4 and b equals 3 and hypotenuse c equals 5. The Pythagorean theorem: a squared plus b squared equals c squared; 16 plus 9 equals 25, which is 5 squared.', b); };
X.trig = () => { let b = `<path d="M70 320H390V90z" class="f1 s1" stroke-width="3"/><path d="M370 320V300H390" class="ln" stroke-width="2"/><path d="M118 320A48 48 0 0 0 110 291" class="ln" stroke-width="2"/>`;
  b += T(128, 306, 'θ', {fs:18, b:1, a:'start'}) + T(230, 348, 'adjacent', {fs:16, b:1}) + T(400, 210, 'opposite', {fs:16, b:1, a:'start'}) + T(200, 190, 'hypotenuse', {fs:16, b:1, a:'end'});
  [['SOH', 'sin θ = opposite ÷ hypotenuse'], ['CAH', 'cos θ = adjacent ÷ hypotenuse'], ['TOA', 'tan θ = opposite ÷ adjacent']].forEach((r, i) => { b += `<rect x="20" y="${18 + i * 0}" width="0" height="0"/>` + T(20, 30 + i * 24, r[0] + ':  ' + r[1], {fs:15, a:'start', b:i === 0}); });
  return svg(490, 370, 'Right triangle labeled from angle theta: the side across from theta is opposite, the side next to it is adjacent, the longest side is the hypotenuse. SOH CAH TOA: sine is opposite over hypotenuse, cosine is adjacent over hypotenuse, tangent is opposite over adjacent.', b); };
X.circle = () => { const cx = 190, cy = 200, r = 140; let b = `<circle cx="${cx}" cy="${cy}" r="${r}" class="f0 s0" stroke-width="3"/><path d="M${cx - r} ${cy}H${cx + r}" class="s2" stroke-width="3"/><path d="M${cx} ${cy}L${cx + r * Math.cos(-1)} ${cy + r * Math.sin(-1)}" class="s1" stroke-width="3"/><circle cx="${cx}" cy="${cy}" r="5" class="k3"/>`;
  b += T(cx, cy + 26, 'diameter d = 2r', {fs:15, b:1}) + T(cx + 58, cy - 66, 'r', {fs:18, b:1}) + T(cx - 8, cy - 10, 'center', {fs:13, c:'tm', a:'end'});
  [['C = 2πr = πd', 'circumference (distance around)'], ['A = πr²', 'area (space inside)'], ['arc = (angle ÷ 360°) × C', 'part of the way around'], ['360° in a full circle', '2π radians']].forEach((t, i) => { b += T(360, 80 + i * 66, t[0], {fs:17, a:'start', b:1}) + T(360, 102 + i * 66, t[1], {fs:13, a:'start', c:'tm'}); });
  return svg(600, 380, 'Circle with its center, a radius r and a diameter d equal to 2r. Formulas: circumference C equals 2 pi r, area A equals pi r squared, an arc is the angle over 360 degrees times the circumference, and a full circle is 360 degrees or 2 pi radians.', b); };
X.normal = p => { p = p || {}; const W = 600, base = 280, cx = 300, sd = 80, f = x => base - 210 * Math.exp(-((x - cx) ** 2) / (2 * sd * sd)); let d = ''; for (let x = 20; x <= 580; x += 4) d += (x === 20 ? 'M' : 'L') + x + ' ' + f(x).toFixed(1);
  let b = ''; [[2, 'f4'], [1, 'f2'], [0, 'f1']].forEach(() => {});
  const band = (k, cls) => { let s = `M${cx - k * sd} ${base}`; for (let x = cx - k * sd; x <= cx + k * sd; x += 4) s += 'L' + x + ' ' + f(x).toFixed(1); return `<path d="${s}L${cx + k * sd} ${base}z" class="${cls}"/>`; };
  b += band(3, 'f3') + band(2, 'f2') + band(1, 'f0') + `<path d="${d}" class="s0" stroke-width="3" fill="none"/><path d="M20 ${base}H580" class="ln" stroke-width="2"/><path d="M${cx} ${base}V${f(cx)}" class="ln" stroke-dasharray="5 5" stroke-width="2"/>`;
  const lab = p.scores ? ['55', '70', '85', '100', '115', '130', '145'] : ['−3 SD', '−2 SD', '−1 SD', 'mean', '+1 SD', '+2 SD', '+3 SD'], pct = ['<1st', '2nd', '16th', '50th', '84th', '98th', '>99th'];
  lab.forEach((l, i) => { const x = cx + (i - 3) * sd; b += `<path d="M${x} ${base}v8" class="ln" stroke-width="2"/>` + T(x, base + 26, l, {fs:14, b:1}) + (p.scores ? T(x, base + 46, pct[i], {fs:12, c:'tm'}) : ''); });
  b += T(cx, 120, '68%', {fs:18, b:1}) + T(cx, 140, 'within 1 SD', {fs:12, c:'tm'}) + T(cx - 1.5 * sd, 245, '95% within 2 SD', {fs:12, c:'tm'}) + T(cx + 2.55 * sd, 220, '99.7% within 3 SD', {fs:12, c:'tm'});
  if (p.scores) b += T(580, 40, 'Standard scores: mean 100, SD 15', {fs:15, a:'end', b:1}) + T(580, 60, 'top row: score · bottom row: percentile', {fs:12, a:'end', c:'tm'});
  else b += T(580, 40, 'Normal distribution: mean = median = mode', {fs:15, a:'end', b:1});
  return svg(W, p.scores ? 340 : 320, p.scores ? 'Bell curve of standard scores with mean 100 and standard deviation 15. A score of 85 is about the 16th percentile, 100 the 50th, 115 the 84th, 130 the 98th. About 68 percent of scores fall within one standard deviation of the mean, 95 percent within two and 99.7 percent within three.' : 'Bell-shaped normal distribution. The mean, median and mode are equal at the center. About 68 percent of values fall within one standard deviation of the mean, 95 percent within two and 99.7 percent within three.', b); };
X.parabola = () => { const id = 'px' + (++uid), O = [200, 160], u = 34, P = (x, y) => [O[0] + x * u, O[1] - y * u]; let b = defs(id);
  for (let i = -4; i <= 7; i++) b += `<path d="M${O[0] + i * u} 10V340" class="grid"/>`; for (let j = -5; j <= 4; j++) b += `<path d="M40 ${O[1] - j * u}H450" class="grid"/>`;
  b += `<path d="M40 ${O[1]}H450M${O[0]} 340V10" class="ln" stroke-width="2"/>`; let d = ''; for (let x = -1.9; x <= 3.91; x += 0.1) { const q = P(x, (x - 1) ** 2 - 4); d += (d ? 'L' : 'M') + q[0].toFixed(1) + ' ' + q[1].toFixed(1); }
  const v = P(1, -4), r1 = P(-1, 0), r2 = P(3, 0); b += `<path d="${d}" class="s0" stroke-width="4" fill="none"/><path d="M${v[0]} 10V340" class="s2" stroke-width="2" stroke-dasharray="6 5"/>`;
  b += `<circle cx="${v[0]}" cy="${v[1]}" r="7" class="k3"/><circle cx="${r1[0]}" cy="${r1[1]}" r="7" class="k1"/><circle cx="${r2[0]}" cy="${r2[1]}" r="7" class="k1"/>`;
  b += T(v[0] + 12, v[1] + 4, 'vertex (1, −4)', {fs:14, a:'start', b:1}) + T(r1[0] - 6, r1[1] - 12, 'root x = −1', {fs:14, a:'end', b:1}) + T(r2[0] + 8, r2[1] - 12, 'root x = 3', {fs:14, a:'start', b:1}) + T(v[0] + 6, 26, 'axis of symmetry x = 1', {fs:13, a:'start', c:'tm'});
  b += T(600, 60, 'y = (x − 1)² − 4', {fs:18, a:'end', b:1}) + T(600, 86, '= x² − 2x − 3', {fs:15, a:'end', c:'tm'}) + T(600, 110, '= (x + 1)(x − 3)', {fs:15, a:'end', c:'tm'});
  return svg(610, 350, 'Graph of the parabola y equals x minus 1 squared minus 4, which also equals x squared minus 2x minus 3 and factors as x plus 1 times x minus 3. Its vertex is at 1, negative 4, its axis of symmetry is x equals 1, and its roots are x equals negative 1 and x equals 3.', b); };
X.fractions = () => { let b = ''; const W = 560, x0 = 20, w = 520; [[1, '1 whole'], [2, '½ = 0.5 = 50%'], [4, '¼ = 0.25 = 25%'], [5, '⅕ = 0.2 = 20%'], [10, '1/10 = 0.1 = 10%']].forEach(([n, lab], r) => { const y = 16 + r * 62;
    for (let i = 0; i < n; i++) b += `<rect x="${x0 + i * w / n}" y="${y}" width="${w / n}" height="34" class="${i === 0 ? KEY(r) : 'f4'} s3" stroke-width="1.5"/>`; b += T(x0, y + 54, lab, {fs:14, a:'start', b:1}); });
  b += T(W - 20, 342, 'The same amount, three ways: fraction = decimal = percent', {fs:13, a:'end', c:'tm'});
  return svg(W, 356, 'Fraction strips: one whole, then one half equals 0.5 equals 50 percent, one fourth equals 0.25 equals 25 percent, one fifth equals 0.2 equals 20 percent, and one tenth equals 0.1 equals 10 percent.', b); };
X.rope = () => { let b = ''; const L = [['Background knowledge'], ['Vocabulary'], ['Language structures'], ['Verbal reasoning'], ['Literacy knowledge']], R = [['Phonological awareness'], ['Decoding (and spelling)'], ['Sight recognition']];
  const strand = (y, cls, i, n) => { const yy = 170 + (i - (n - 1) / 2) * 7 + (cls === 's0' ? -18 : 18); return `<path d="M200 ${y}C300 ${y} 320 ${yy} 420 ${yy}S560 ${yy + (i % 2 ? 6 : -6)} 610 ${170}" class="${cls}" stroke-width="5" fill="none" stroke-linecap="round"/>`; };
  L.forEach((s, i) => { const y = 30 + i * 30; b += strand(y, 's0', i, L.length) + T(190, y + 5, s[0], {fs:14, a:'end'}); });
  R.forEach((s, i) => { const y = 250 + i * 30; b += strand(y, 's2', i, R.length) + T(190, y + 5, s[0], {fs:14, a:'end'}); });
  b += T(10, 20, '', {}) + `<rect x="560" y="140" width="120" height="60" rx="12" class="k1"/>` + T(620, 166, 'Skilled', {fs:15, b:1, c:'tw'}) + T(620, 186, 'reading', {fs:15, b:1, c:'tw'});
  b += T(400, 18, 'Language comprehension: increasingly strategic', {fs:14, b:1, c:'tm'}) + T(400, 352, 'Word recognition: increasingly automatic', {fs:14, b:1, c:'tm'});
  return svg(690, 364, "Scarborough's Reading Rope. Language comprehension strands (background knowledge, vocabulary, language structures, verbal reasoning, literacy knowledge) become increasingly strategic. Word recognition strands (phonological awareness, decoding, sight recognition) become increasingly automatic. The strands twist together into skilled reading.", b); };
X.zpd = () => { let b = `<circle cx="300" cy="190" r="170" class="f3 s3" stroke-width="2"/><circle cx="300" cy="190" r="115" class="f1 s1" stroke-width="2"/><circle cx="300" cy="200" r="50" class="f0 s0" stroke-width="2"/>`;
  b += T(300, 198, 'Can do', {fs:15, b:1}) + T(300, 216, 'alone', {fs:15, b:1}) + T(300, 102, 'Zone of proximal', {fs:15, b:1}) + T(300, 120, 'development', {fs:15, b:1}) + T(300, 138, 'can do with help', {fs:12, c:'tm'}) + T(300, 48, 'Not yet, even with help', {fs:14, b:1});
  b += T(300, 384, 'Teach here: scaffold in the middle ring, then fade the support.', {fs:13, c:'tm'});
  return svg(600, 394, "Vygotsky's zone of proximal development: three rings. The center is what a learner can do alone; the middle ring, the zone of proximal development, is what they can do with help; the outer ring is what they cannot do yet even with help. Teach in the middle ring with scaffolds, then fade the support.", b); };
X.targets = () => { let b = ''; const tg = (cx, hits, t, d) => { let s = ''; [70, 50, 30, 12].forEach((r, i) => s += `<circle cx="${cx}" cy="110" r="${r}" class="${i % 2 ? 'f4' : 'f0'} s0" stroke-width="1.5"/>`); hits.forEach(([x, y]) => s += `<circle cx="${cx + x}" cy="${110 + y}" r="5" class="k2"/>`); return s + T(cx, 210, t, {fs:15, b:1}) + T(cx, 230, d, {fs:12, c:'tm', w:170}); };
  b += tg(100, [[-38, -30], [-30, -38], [-44, -36], [-34, -26], [-40, -42]], 'Reliable, not valid', 'Consistent, but off target') + tg(300, [[-4, 2], [3, -3], [0, 5], [-2, -4], [4, 3]], 'Reliable and valid', 'Consistent and on target') + tg(500, [[-50, 20], [30, -40], [44, 30], [-10, 52], [12, -14]], 'Neither', 'Scattered and off target');
  return svg(600, 270, 'Three targets. Left: shots grouped tightly away from the center, reliable but not valid. Middle: shots grouped tightly in the center, reliable and valid. Right: shots scattered, neither reliable nor valid. A test cannot be valid without being reliable.', b); };
X.renzulli = () => { let b = `<circle cx="230" cy="150" r="115" class="f0 s0" stroke-width="2" fill-opacity=".85"/><circle cx="370" cy="150" r="115" class="f2 s2" stroke-width="2" fill-opacity=".85"/><circle cx="300" cy="265" r="115" class="f1 s1" stroke-width="2" fill-opacity=".85"/>`;
  b += T(190, 120, 'Above-average', {fs:15, b:1}) + T(190, 139, 'ability', {fs:15, b:1}) + T(410, 120, 'Creativity', {fs:15, b:1}) + T(300, 320, 'Task commitment', {fs:15, b:1}) + T(300, 200, 'Gifted', {fs:14, b:1}) + T(300, 216, 'behavior', {fs:14, b:1});
  return svg(600, 390, "Renzulli's Three-Ring Conception of Giftedness: three overlapping circles labeled above-average ability, creativity and task commitment. Gifted behavior is where all three overlap.", b); };
X.canvas = () => { const W = 640, c = [['Key partners', 0, 0, 1, 2], ['Key activities', 1, 0, 1, 1], ['Key resources', 1, 1, 1, 1], ['Value propositions', 2, 0, 1, 2], ['Customer relationships', 3, 0, 1, 1], ['Channels', 3, 1, 1, 1], ['Customer segments', 4, 0, 1, 2], ['Cost structure', 0, 2, 2.5, 1], ['Revenue streams', 2.5, 2, 2.5, 1]]; let b = ''; const cw = 124, rh = 92;
  c.forEach(([t, x, y, w, h], i) => { b += `<rect x="${10 + x * cw}" y="${10 + y * rh}" width="${w * cw - 6}" height="${h * rh - 6}" rx="10" class="${FILL(i)} ${STR(i)}" stroke-width="2"/>` + T(10 + x * cw + (w * cw - 6) / 2, 10 + y * rh + 26, wrap(t, w > 1.5 ? 30 : 12), {fs:14, b:1}); });
  return svg(W, 3 * rh + 14, 'The Business Model Canvas by Alexander Osterwalder: nine blocks. Top row from left: key partners, key activities and key resources, value propositions, customer relationships and channels, customer segments. Bottom row: cost structure and revenue streams.', b); };
X.breakeven = () => { const id = 'px' + (++uid), x0 = 70, y0 = 310, sx = 1.25, sy = 0.026, P = (u, d) => [x0 + u * sx, y0 - d * sy]; let b = axes(x0, 20, 560, y0, id);
  const fc = P(0, 2000), fe = P(380, 2000), tc = P(380, 2000 + 15 * 380), rv = P(380, 25 * 380), be = P(200, 5000);
  b += `<path d="M${fc[0]} ${fc[1]}H${fe[0]}" class="s3" stroke-width="3" stroke-dasharray="7 5"/><path d="M${fc[0]} ${fc[1]}L${tc[0]} ${tc[1]}" class="s0" stroke-width="4"/><path d="M${x0} ${y0}L${rv[0]} ${rv[1]}" class="s1" stroke-width="4"/>`;
  b += `<circle cx="${be[0]}" cy="${be[1]}" r="8" class="k2"/><path d="M${be[0]} ${be[1]}V${y0}" class="ln" stroke-dasharray="4 4" stroke-width="2"/>` + T(be[0], y0 + 22, '200 units', {fs:13, b:1}) + T(be[0] - 12, be[1] - 14, 'break-even', {fs:14, b:1, a:'end'});
  b += T(fe[0] - 4, fc[1] + 22, 'fixed costs $2,000', {fs:13, a:'end', c:'tm'}) + T(tc[0] - 6, tc[1] + 30, 'total cost', {fs:14, a:'end', b:1}) + T(rv[0] - 10, rv[1] - 8, 'revenue', {fs:14, a:'end', b:1}) + T(P(345, 0)[0], P(0, 7900)[1], 'profit', {fs:13, b:1, c:'tm'}) + T(P(110, 0)[0], P(0, 3300)[1], 'loss', {fs:13, b:1, c:'tm'});
  b += T(x0 + 16, 36, 'Break-even units = fixed costs ÷ (price − variable cost)', {fs:14, a:'start', b:1}) + T(x0 + 16, 58, '$2,000 ÷ ($25 − $15) = 200 units', {fs:14, a:'start', c:'tm'}) + T(300, y0 + 44, 'units sold', {fs:13, c:'tm'}) + `<g transform="translate(24 170) rotate(-90)">${T(0, 0, 'dollars', {fs:13, c:'tm'})}</g>`;
  return svg(600, 370, 'Break-even chart. Fixed costs are 2,000 dollars, price is 25 dollars a unit and variable cost is 15 dollars a unit. The revenue line crosses the total cost line at 200 units, the break-even point. Below it the business loses money, above it the business makes a profit. Formula: fixed costs divided by price minus variable cost.', b); };
X.compound = () => { const id = 'px' + (++uid), yrs = 40, r = 0.07 / 12, x0 = 70, y0 = 300, W = 600; let pts = [], save = []; for (let y = 0; y <= yrs; y++) { const n = y * 12; pts.push(100 * ((Math.pow(1 + r, n) - 1) / r)); save.push(100 * n); }
  const max = pts[yrs], P = (y, v) => [x0 + y * (W - x0 - 60) / yrs, y0 - v / max * 250], path = a => a.map((v, y) => { const q = P(y, v); return (y ? 'L' : 'M') + q[0].toFixed(1) + ' ' + q[1].toFixed(1); }).join('');
  const money = v => '$' + (Math.round(v / 100) * 100).toLocaleString('en-US');
  let b = axes(x0, 20, W - 20, y0, id) + `<path d="${path(pts)}L${P(yrs, 0)[0]} ${y0}L${x0} ${y0}z" class="f1"/><path d="${path(save)}L${P(yrs, 0)[0]} ${y0}L${x0} ${y0}z" class="f0"/><path d="${path(pts)}" class="s1" stroke-width="4" fill="none"/><path d="${path(save)}" class="s0" stroke-width="3" fill="none"/>`;
  [0, 10, 20, 30, 40].forEach(y => b += T(P(y, 0)[0], y0 + 22, y + ' yr', {fs:13, c:'tm'}));
  const e1 = P(yrs, pts[yrs]), e2 = P(yrs, save[yrs]); b += T(e1[0] - 10, e1[1] + 30, money(pts[yrs]) + ' with growth', {fs:14, a:'end', b:1}) + T(e2[0] - 6, e2[1] - 10, money(save[yrs]) + ' put in', {fs:14, a:'end', b:1});
  b += T(x0 + 14, 40, '$100 a month for 40 years', {fs:16, a:'start', b:1}) + T(x0 + 14, 62, 'Green: invested, assumed 7% a year', {fs:12, a:'start', c:'tm'}) + T(x0 + 14, 80, 'Red: the money you put in', {fs:12, a:'start', c:'tm'}) + T(x0 + 14, 98, 'Returns are not guaranteed.', {fs:12, a:'start', c:'tm'});
  return svg(W, 330, `Compound growth chart. Saving 100 dollars a month for 40 years puts in ${money(save[yrs])}. Invested at an assumed 7 percent a year, compounded monthly, it would grow to about ${money(pts[yrs])}. Most of the growth comes in the later years. Returns are not guaranteed.`, b); };
X.simplecompound = () => { const yrs = 30, data = [['Simple interest, 5%', 1000 * (1 + 0.05 * yrs)], ['Compound interest, 5% yearly', 1000 * Math.pow(1.05, yrs)]];
  const r = K.bars({data:data.map(d => [d[0], d[1], '$' + Math.round(d[1]).toLocaleString('en-US')])}, ''); const lab = `$1,000 left for 30 years at 5%: simple interest grows to $${Math.round(data[0][1]).toLocaleString('en-US')}; compound interest grows to $${Math.round(data[1][1]).toLocaleString('en-US')}, because each year earns interest on earlier interest.`;
  return {w:r.w.replace(/aria-label="[^"]*"/, `aria-label="${e(lab)}"`), n:r.n.replace(/aria-label="[^"]*"/, `aria-label="${e(lab)}"`)}; };
X.amort = () => { const P0 = 20000, r = 0.06 / 12, n = 60, pmt = P0 * r / (1 - Math.pow(1 + r, -n)); let bal = P0, yrs = []; for (let y = 0; y < 5; y++) { let I = 0, Pr = 0; for (let m = 0; m < 12; m++) { const i = bal * r; I += i; Pr += pmt - i; bal -= pmt - i; } yrs.push([I, Pr]); }
  const W = 600, x0 = 60, y0 = 320, bw = 70, sc = 200 / (pmt * 12); let b = `<path d="M${x0} ${y0}H${W - 20}" class="ln" stroke-width="2"/>`;
  yrs.forEach(([I, Pr], i) => { const x = x0 + 20 + i * 100, hI = I * sc, hP = Pr * sc; b += `<rect x="${x}" y="${y0 - hP}" width="${bw}" height="${hP}" class="k1"/><rect x="${x}" y="${y0 - hP - hI}" width="${bw}" height="${hI}" class="k0"/>` + T(x + bw / 2, y0 + 20, 'Year ' + (i + 1), {fs:13, c:'tm'}) + T(x + bw / 2, y0 - hP - hI - 8, '$' + Math.round(I).toLocaleString('en-US'), {fs:12, b:1}); });
  b += `<rect x="${W - 160}" y="14" width="14" height="14" rx="3" class="k0"/>` + T(W - 140, 26, 'interest', {fs:13, a:'start'}) + `<rect x="${W - 160}" y="36" width="14" height="14" rx="3" class="k1"/>` + T(W - 140, 48, 'principal', {fs:13, a:'start'}) + T(x0, 24, `$20,000 loan, 6% APR, 5 years`, {fs:15, a:'start', b:1}) + T(x0, 44, `Payment about $${pmt.toFixed(2)} a month`, {fs:13, a:'start', c:'tm'});
  const tot = yrs.reduce((a, y) => a + y[0], 0);
  return svg(W, 350, `Amortization of a 20,000 dollar loan at 6 percent APR for 5 years, payment about ${pmt.toFixed(0)} dollars a month. Each year's payments are the same, but the interest share shrinks from about ${Math.round(yrs[0][0])} dollars in year 1 to about ${Math.round(yrs[4][0])} dollars in year 5, while more goes to principal. Total interest is about ${Math.round(tot)} dollars.`, b); };
X.minpay = () => { const sim = (fixed) => { let bal = 3000, m = 0, I = 0; while (bal > 0.005 && m < 600) { const i = bal * 0.22 / 12; I += i; bal += i; const pay = Math.min(bal, fixed || Math.max(25, bal * 0.03)); bal -= pay; m++; } return [m, I]; };
  const a = sim(0), c = sim(150); const r = K.bars({data:[['Minimum payment (3% or $25)', a[0], `${(a[0] / 12).toFixed(1)} years · $${Math.round(a[1]).toLocaleString('en-US')} interest`], ['Fixed $150 a month', c[0], `${(c[0] / 12).toFixed(1)} years · $${Math.round(c[1]).toLocaleString('en-US')} interest`]]}, '');
  const lab = `Paying off 3,000 dollars on a card at 22 percent APR. Paying only the minimum (3 percent of the balance or 25 dollars) takes about ${(a[0] / 12).toFixed(1)} years and about ${Math.round(a[1])} dollars of interest. Paying a fixed 150 dollars a month takes about ${(c[0] / 12).toFixed(1)} years and about ${Math.round(c[1])} dollars of interest.`;
  return {w:r.w.replace(/aria-label="[^"]*"/, `aria-label="${e(lab)}"`), n:r.n.replace(/aria-label="[^"]*"/, `aria-label="${e(lab)}"`), note:'Months to pay off $3,000 at 22% APR. Bar length is months.'}; };
X.brackets = () => { const B = [[0.10, 12400], [0.12, 50400], [0.22, 105700], [0.24, 201775]], inc = 60000; let prev = 0, tax = 0, rows = [];
  B.forEach(([rt, top]) => { const part = Math.max(0, Math.min(inc, top) - prev); if (part > 0) { tax += part * rt; rows.push([`${Math.round(rt * 100)}% bracket`, part, `$${part.toLocaleString('en-US')} taxed at ${Math.round(rt * 100)}% = $${Math.round(part * rt).toLocaleString('en-US')}`]); } prev = top; });
  const r = K.bars({data:rows}, ''); const lab = `Marginal tax illustration using 2026 single-filer brackets on 60,000 dollars of taxable income: ${rows.map(x => x[2]).join('; ')}. Total about ${Math.round(tax)} dollars, an effective rate of about ${(tax / inc * 100).toFixed(1)} percent, even though the top marginal rate is 22 percent.`;
  return {w:r.w.replace(/aria-label="[^"]*"/, `aria-label="${e(lab)}"`), n:r.n.replace(/aria-label="[^"]*"/, `aria-label="${e(lab)}"`), note:`2026 single brackets, $60,000 taxable income: total ≈ $${Math.round(tax).toLocaleString('en-US')}, effective rate ≈ ${(tax / inc * 100).toFixed(1)}%, top marginal rate 22%.`}; };
X.risk = () => { const id = 'px' + (++uid), x0 = 70, y0 = 300; let b = axes(x0, 20, 580, y0, id) + `<path d="M${x0 + 20} ${y0 - 30}C250 230 400 150 550 50" class="s0" stroke-width="3" stroke-dasharray="7 6" fill="none"/>`;
  [['Cash and savings', 110, 262, 0], ['Bonds', 230, 214, 2], ['Mix of stocks and bonds', 360, 160, 1], ['Stocks', 500, 82, 3]].forEach(([t, x, y, k]) => b += `<circle cx="${x}" cy="${y}" r="${12 + k * 3}" class="k${k}"/>` + T(x + 4, y - 20 - k * 3, t, {fs:14, b:1}));
  b += T(320, y0 + 28, 'more risk (bigger ups and downs) →', {fs:13, c:'tm'}) + `<g transform="translate(30 170) rotate(-90)">${T(0, 0, 'higher expected return over time →', {fs:13, c:'tm'})}</g>` + T(570, y0 - 14, 'A general pattern, not a promise', {fs:12, a:'end', c:'tm'});
  return svg(600, 340, 'Risk and return: cash and savings have the lowest risk and lowest expected return, then bonds, then a mix of stocks and bonds, and stocks have the most risk and the highest expected return over long periods. This is a general pattern, not a promise.', b); };
X.keyboard = () => { const ww = 60, W = 8 * ww + 40; let b = ''; const names = ['C', 'D', 'E', 'F', 'G', 'A', 'B', 'C'];
  names.forEach((n, i) => b += `<rect x="${20 + i * ww}" y="40" width="${ww}" height="200" rx="6" class="f4 s3" stroke-width="2"/><rect x="${20 + i * ww + 8}" y="200" width="${ww - 16}" height="30" rx="6" class="${i === 0 || i === 7 ? 'k0' : 'k1'}"/>` + T(20 + i * ww + ww / 2, 221, n, {fs:16, b:1, c:'tw'}));
  [0, 1, 3, 4, 5].forEach(i => b += `<rect x="${20 + i * ww + ww * 0.66}" y="40" width="${ww * 0.68}" height="120" rx="4" class="blackkey"/>`);
  ['W', 'W', 'H', 'W', 'W', 'W', 'H'].forEach((s, i) => b += `<path d="M${20 + i * ww + ww / 2 + 6} 270q${ww / 2 - 6} -22 ${ww - 12} 0" class="ln" stroke-width="2" fill="none"/>` + T(20 + i * ww + ww, 286, s, {fs:15, b:1, c:s === 'H' ? 'tb' : 't'}));
  b += T(W / 2, 26, 'C major scale: whole, whole, half, whole, whole, whole, half', {fs:15, b:1});
  return svg(W, 300, 'One octave of a piano keyboard from C to C. The C major scale uses only the white keys: C, D, E, F, G, A, B, C. The step pattern is whole, whole, half, whole, whole, whole, half; the half steps fall between E and F and between B and C.', b); };
X.notes = () => { let b = ''; const rows = [['Whole note', 4, 'o'], ['Half note', 2, 'h'], ['Quarter note', 1, 'q'], ['Eighth note', 0.5, 'e']], W = 600;
  rows.forEach(([t, beats, k], r) => { const y = 30 + r * 70; b += T(20, y + 30, t, {fs:15, a:'start', b:1}) + T(20, y + 48, beats + (beats === 1 ? ' beat' : ' beats') + ' in 4/4', {fs:12, a:'start', c:'tm'});
    const n = 4 / beats, w = 400 / n; for (let i = 0; i < n; i++) { const x = 170 + i * w; b += `<rect x="${x + 2}" y="${y + 10}" width="${w - 4}" height="44" rx="8" class="${FILL(r)} ${STR(r)}" stroke-width="2"/>`;
      const cx = x + w / 2, cy = y + 40; b += `<ellipse cx="${cx - 4}" cy="${cy}" rx="8" ry="6" transform="rotate(-20 ${cx - 4} ${cy})" class="${k === 'o' || k === 'h' ? 'hollow' : 'k3'}" stroke-width="2.4"/>`; if (k !== 'o') b += `<path d="M${cx + 3} ${cy - 2}V${cy - 28}" class="ln stem" stroke-width="2.4"/>`; if (k === 'e') b += `<path d="M${cx + 3} ${cy - 28}q10 8 8 18" class="ln stem" stroke-width="2.4" fill="none"/>`; } });
  return svg(W, 320, 'Note values in 4/4 time, where one measure holds four beats: a whole note lasts 4 beats, a half note 2 beats, a quarter note 1 beat and an eighth note half a beat. One measure holds 1 whole, 2 halves, 4 quarters or 8 eighths.', b); };
X.song = () => { const parts = [['Intro', 1, 4], ['Verse 1', 2, 0], ['Pre', 1, 3], ['Chorus', 2, 1], ['Verse 2', 2, 0], ['Pre', 1, 3], ['Chorus', 2, 1], ['Bridge', 1.5, 2], ['Chorus', 2, 1], ['Outro', 1, 4]], tot = parts.reduce((a, p) => a + p[1], 0), W = 640; let x = 10, b = '';
  parts.forEach(([t, w, k], i) => { const ww = (W - 20) * w / tot; b += `<rect x="${x + 1}" y="40" width="${ww - 2}" height="70" rx="8" class="${k === 4 ? 'f4 s3' : KEY(k)}" stroke-width="2"/>` + T(x + ww / 2, 80, t, {fs:t.length > 6 ? 11 : 13, b:1, c:k === 4 ? 't' : 'tw'}); x += ww; });
  b += T(10, 26, 'A common pop song map (sections vary from song to song)', {fs:14, a:'start', b:1}) + T(10, 140, 'The chorus returns three times and holds the hook; the bridge brings contrast before the last chorus.', {fs:13, a:'start', c:'tm', w:620});
  return svg(W, 170, 'A common pop song structure: intro, verse 1, pre-chorus, chorus, verse 2, pre-chorus, chorus, bridge, chorus, outro. The chorus returns three times and carries the hook; the bridge adds contrast before the final chorus. Structures vary.', b); };
X.eq = () => { const bands = [['Sub-bass', 20, 60], ['Bass', 60, 250], ['Low mids', 250, 500], ['Mids', 500, 2000], ['Upper mids', 2000, 4000], ['Presence', 4000, 6000], ['Air / brilliance', 6000, 20000]], W = 640, x0 = 20, x1 = 620, lx = f => x0 + (Math.log10(f) - Math.log10(20)) / 3 * (x1 - x0); let b = '';
  bands.forEach(([t, a, z], i) => { b += `<rect x="${lx(a)}" y="40" width="${lx(z) - lx(a)}" height="90" class="${FILL(i)} ${STR(i)}" stroke-width="1.5"/>`; const w = lx(z) - lx(a); b += w < 60 ? `<g transform="translate(${lx(a) + w / 2 + 4} 85) rotate(-90)">${T(0, 0, t, {fs:11, b:1})}</g>` : T(lx(a) + w / 2, 80, wrap(t, Math.max(5, Math.floor(w / 8))), {fs:12, b:1}); });
  [20, 100, 1000, 10000, 20000].forEach(f => b += `<path d="M${lx(f)} 130v8" class="ln" stroke-width="2"/>` + T(Math.min(x1 - 14, Math.max(x0 + 10, lx(f))), 156, f >= 1000 ? f / 1000 + ' kHz' : f + ' Hz', {fs:12, c:'tm'}));
  b += T(x0, 26, 'The range of human hearing, about 20 Hz to 20 kHz (approximate bands)', {fs:14, a:'start', b:1}) + T(x0, 186, 'Kick and bass live low; vocals and guitars in the mids; "air" and cymbal shimmer up top.', {fs:13, a:'start', c:'tm'});
  return svg(W, 200, 'Frequency spectrum from 20 hertz to 20 kilohertz with approximate bands: sub-bass 20 to 60 hertz, bass 60 to 250, low mids 250 to 500, mids 500 to 2,000, upper mids 2 to 4 kilohertz, presence 4 to 6 kilohertz, and air or brilliance 6 to 20 kilohertz.', b); };
X.stereo = () => { let b = `<path d="M60 250A260 220 0 0 1 580 250" class="ln" stroke-width="3" fill="none"/>` + T(60, 276, 'Left', {fs:14, b:1}) + T(320, 276, 'Center', {fs:14, b:1}) + T(580, 276, 'Right', {fs:14, b:1});
  [['Kick', 320, 160, 0], ['Bass', 320, 200, 0], ['Lead vocal', 320, 110, 1], ['Snare', 320, 70, 3], ['Guitar 1', 140, 150, 2], ['Guitar 2', 500, 150, 2], ['Keys', 200, 90, 3], ['Backing vocals', 450, 90, 1]].forEach(([t, x, y, k]) => b += `<rect x="${x - 56}" y="${y - 16}" width="112" height="30" rx="15" class="${FILL(k)} ${STR(k)}" stroke-width="2"/>` + T(x, y + 5, t, {fs:13, b:1}));
  return svg(640, 290, 'Stereo field from left to right. Kick, bass, snare and lead vocal sit in the center. Two guitars are panned left and right, with keys left of center and backing vocals right of center. A common starting layout, not a rule.', b); };
X.shots = () => { const W = 640, f = [['Extreme wide', 0.18], ['Wide', 0.4], ['Medium', 0.85], ['Close-up', 1.9], ['Extreme close-up', 4.2]]; let b = '';
  f.forEach(([t, s], i) => { const x = 10 + i * 126, fw = 118, fh = 80; b += `<svg x="${x}" y="20" width="${fw}" height="${fh}" viewBox="0 0 ${fw} ${fh}"><rect width="${fw}" height="${fh}" class="f2"/><g transform="translate(${fw / 2} ${s > 3 ? fh / 2 + 35 * s : fh * 0.55 + 40 * s * 0.55}) scale(${s})"><circle cx="0" cy="-34" r="11" class="k0"/><path d="M-16 -18h32l6 46h-44z" class="k0"/><circle cx="-4" cy="-35" r="1.6" class="eye"/><circle cx="4" cy="-35" r="1.6" class="eye"/></g></svg>`;
    b += `<rect x="${x}" y="20" width="${fw}" height="${fh}" class="ln" stroke-width="2" fill="none"/>` + T(x + fw / 2, 122, wrap(t, 12), {fs:13, b:1}); });
  return svg(W, 160, 'Five shot sizes of the same person: extreme wide (tiny figure in a big space), wide (whole body), medium (waist up), close-up (face) and extreme close-up (eyes only).', b); };
X.thirds = () => { const W = 600, H = 338; let b = `<rect x="10" y="10" width="${W - 20}" height="${H - 20}" rx="8" class="f2 s2" stroke-width="2"/><path d="M10 230Q150 200 300 240T590 220V328H10z" class="f1"/>`;
  [1, 2].forEach(k => { const x = 10 + (W - 20) * k / 3, y = 10 + (H - 20) * k / 3; b += `<path d="M${x} 10V${H - 10}M10 ${y}H${W - 10}" class="s0" stroke-width="2" stroke-dasharray="8 6"/>`; });
  const px = 10 + (W - 20) / 3, py = 10 + (H - 20) / 3; b += `<circle cx="${px}" cy="${py + 30}" r="22" class="k3"/><path d="M${px - 26} ${py + 56}h52l10 90h-72z" class="k3"/>`;
  [[1, 1], [2, 1], [1, 2], [2, 2]].forEach(([i, j]) => b += `<circle cx="${10 + (W - 20) * i / 3}" cy="${10 + (H - 20) * j / 3}" r="7" class="k0"/>`);
  b += T(W - 30, 46, 'Horizon on a third line,', {fs:13, a:'end', b:1}) + T(W - 30, 64, 'subject on an intersection', {fs:13, a:'end', b:1});
  return svg(W, H, 'Rule of thirds: the frame is split into a 3 by 3 grid. The subject stands on the upper-left intersection and the horizon sits near the lower third line instead of the middle.', b); };
X.threepoint = () => { let b = `<circle cx="300" cy="170" r="34" class="k0"/>` + T(300, 175, 'Subject', {fs:13, b:1, c:'tw'}) + `<rect x="270" y="320" width="60" height="38" rx="8" class="k2"/>` + T(300, 345, 'Camera', {fs:12, b:1, c:'tw'});
  const lamp = (x, y, t, d, k, tx, ty) => `<path d="M${x} ${y}L${tx} ${ty}" class="s3" stroke-width="2" stroke-dasharray="6 5"/><circle cx="${x}" cy="${y}" r="20" class="k${k}"/>` + T(x, y + (y > 170 ? 44 : -48), t, {fs:15, b:1}) + T(x, y + (y > 170 ? 62 : -30), d, {fs:12, c:'tm'});
  b += lamp(120, 290, 'Key light', 'main, brightest', 3, 270, 185) + lamp(490, 290, 'Fill light', 'softens shadows', 1, 330, 185) + lamp(420, 92, 'Back light', 'separates from background', 2, 318, 145);
  return svg(600, 380, 'Three-point lighting seen from above: the camera faces the subject; the key light, the main and brightest, is in front and to one side; the fill light on the other side softens shadows; the back light behind the subject separates it from the background.', b); };
X.plot = p => { const W = 640, pts = [[30, 250], [150, 250], [250, 190], [340, 130], [420, 60], [510, 180], [610, 200]]; let d = 'M' + pts.map(q => q.join(' ')).join('L'); let b = `<path d="${d}" class="s0" stroke-width="4" fill="none" stroke-linejoin="round"/>`;
  // [label, x on the line, dot?, dx, dy] : labels sit clear of the line
  const lab = p && p.film ? [['Act I: setup', 90, 0, 0, 34], ['Inciting incident', 150, 1, 0, -18], ['Act II: confrontation', 270, 0, 52, 36], ['Midpoint', 340, 1, -58, -6], ['Climax', 420, 1, 0, -18], ['Act III: resolution', 560, 0, 0, 34]] : [['Exposition', 90, 0, 0, 34], ['Conflict begins', 150, 1, 0, -18], ['Rising action', 270, 0, 56, 36], ['Climax', 420, 1, 0, -18], ['Falling action', 470, 0, 72, -10], ['Resolution', 580, 0, -10, 34]];
  lab.forEach(([t, x, dot, dx, dy], i) => { const y = (() => { for (let k = 1; k < pts.length; k++) if (x <= pts[k][0]) { const [a, c] = [pts[k - 1], pts[k]]; return a[1] + (c[1] - a[1]) * (x - a[0]) / (c[0] - a[0]); } return 200; })();
    b += (dot ? `<circle cx="${x}" cy="${y}" r="8" class="k${i % 4}"/>` : '') + T(x + dx, y + dy, t, {fs:14, b:1}); });
  if (p && p.film) b += `<path d="M180 290V310M470 290V310" class="ln" stroke-width="2"/>` + T(100, 320, '≈ 25%', {fs:12, c:'tm'}) + T(325, 320, '≈ 50%', {fs:12, c:'tm'}) + T(555, 320, '≈ 25%', {fs:12, c:'tm'});
  return svg(W, 334, p && p.film ? 'Three-act structure: Act I sets up the story, about the first quarter, and ends after the inciting incident; Act II, about half the story, is the confrontation with a midpoint turn; the climax leads into Act III, the resolution, about the last quarter.' : 'Plot diagram (Freytag\'s pyramid): exposition, the conflict begins, rising action builds to the climax, then falling action and resolution.', b); };
X.screenplay = () => { const W = 520; let b = `<rect x="60" y="10" width="400" height="420" rx="6" class="paper s3" stroke-width="2"/>`; const mono = (x, y, t, a) => `<text x="${x}" y="${y}" font-size="13" class="t mono" text-anchor="${a || 'start'}">${e(t)}</text>`;
  b += mono(90, 50, 'INT. DINER - NIGHT') + mono(90, 80, 'Rain streaks the window. MAYA (17)') + mono(90, 96, 'slides into a booth, soaked.') + mono(240, 130, 'MAYA', 'middle') + mono(240, 146, '(quietly)', 'middle') + mono(170, 162, 'Did anyone see me come in?') + mono(240, 196, 'COOK (O.S.)', 'middle') + mono(180, 212, 'Kitchen closes in ten.') + mono(440, 250, 'CUT TO:', 'end');
  [[50, 'Scene heading (slugline)'], [88, 'Action'], [130, 'Character'], [146, 'Parenthetical'], [162, 'Dialogue'], [250, 'Transition']].forEach(([y, t], i) => b += `<path d="M462 ${y - 4}H478" class="s${i % 4}" stroke-width="2"/>` + T(482, y, t, {fs:12, a:'start', b:1}));
  b += T(260, 300, 'One page ≈ one minute of screen time', {fs:14, b:1}) + T(260, 322, '12-point Courier is the standard font', {fs:12, c:'tm'});
  return svg(640, 440, 'A short screenplay page with its parts labeled: the scene heading or slugline (INT. DINER - NIGHT), action lines, the character name, a parenthetical, dialogue and a transition (CUT TO:). One page is roughly one minute of screen time, typed in 12-point Courier.', b); };
X.triangle = () => { let b = `<path d="M300 30L520 330H80z" class="f0 s0" stroke-width="3"/><path d="M300 30L520 330H80z" fill="none"/>`;
  b += `<circle cx="300" cy="30" r="9" class="k0"/><circle cx="520" cy="330" r="9" class="k1"/><circle cx="80" cy="330" r="9" class="k2"/>` + T(300, 200, 'Text', {fs:16, b:1}) + T(300, 220, 'complexity', {fs:16, b:1});
  b += T(330, 34, 'Quantitative', {fs:15, b:1, a:'start'}) + T(330, 52, 'word and sentence length, Lexile', {fs:12, a:'start', c:'tm'}) + T(70, 362, 'Qualitative', {fs:15, b:1, a:'start'}) + T(70, 380, 'meaning, structure, language, knowledge', {fs:12, a:'start', c:'tm'}) + T(530, 362, 'Reader and task', {fs:15, b:1, a:'end'}) + T(530, 380, 'motivation, knowledge, purpose', {fs:12, a:'end', c:'tm'});
  return svg(600, 392, 'The three-part model of text complexity: quantitative measures such as word and sentence length and Lexile, qualitative measures such as meaning, structure, language and knowledge demands, and reader and task considerations such as motivation, knowledge and purpose.', b); };
X.slave = () => { const id = 'px' + (++uid); let b = defs(id);
  b += `<rect x="40" y="40" width="170" height="70" rx="14" class="f2 s2" stroke-width="2"/><rect x="430" y="40" width="170" height="70" rx="14" class="f0 s0" stroke-width="2"/><rect x="430" y="270" width="170" height="70" rx="14" class="f3 s3" stroke-width="2"/>`;
  b += T(125, 82, 'The Americas', {fs:16, b:1}) + T(515, 82, 'Europe', {fs:16, b:1}) + T(515, 312, 'West and Central Africa', {fs:14, b:1, w:150});
  b += `<path d="M430 80H214" class="ln" stroke-width="3" marker-start="url(#${id})"/><path d="M515 114V266" class="ln" stroke-width="3" marker-end="url(#${id})"/><path d="M430 300Q200 300 130 114" class="s0" stroke-width="5" fill="none" marker-end="url(#${id})"/>`;
  b += T(322, 70, 'sugar, cotton, tobacco', {fs:13, c:'tm'}) + T(525, 190, 'cloth, guns,', {fs:13, a:'start', c:'tm'}) + T(525, 206, 'metal goods', {fs:13, a:'start', c:'tm'}) + T(250, 345, 'The Middle Passage:', {fs:15, b:1}) + T(250, 363, 'enslaved African people', {fs:13, b:1});
  b += T(320, 396, 'About 12.5 million people were forced onto ships; about 10.7 million survived the crossing (SlaveVoyages estimates).', {fs:13, c:'tm', w:600});
  return svg(640, 432, 'The so-called triangular trade: ships carried manufactured goods such as cloth, guns and metal goods from Europe to West and Central Africa; enslaved African people across the Atlantic to the Americas, the Middle Passage; and sugar, cotton and tobacco to Europe. About 12.5 million people were forced onto ships and about 10.7 million survived the crossing, by SlaveVoyages estimates.', b); };
X.nested = () => { let b = ''; [['Artificial intelligence', 'tasks that seem to need intelligence', 172, 'f4 s3'], ['Machine learning', 'learns patterns from data', 130, 'f2 s2'], ['Deep learning', 'many-layered neural networks', 90, 'f1 s1'], ['Generative AI', 'and large language models', 50, 'k0']].forEach(([t, d, r, c], i) => { const cy = 345 - r;
    b += `<circle cx="320" cy="${cy}" r="${r}" class="${c}" stroke-width="2"/>` + (i === 3 ? T(320, cy - 2, t, {fs:13, b:1, c:'tw'}) + T(320, cy + 14, wrap(d, 14), {fs:10, c:'tw', lh:12}) : T(320, cy - r + 22, t, {fs:15, b:1}) + T(320, cy - r + 38, d, {fs:12, c:'tm'})); });
  return svg(640, 352, 'Nested circles: artificial intelligence is the broadest field; inside it is machine learning, which learns patterns from data; inside that is deep learning, using many-layered neural networks; and inside that are generative AI and large language models, which create text, images and audio.', b); };
X.tree = () => { const n = (x, y, t, k) => `<rect x="${x - 56}" y="${y - 18}" width="112" height="32" rx="10" class="${FILL(k)} ${STR(k)}" stroke-width="2"/>` + T(x, y + 5, t, {fs:15, b:1}); const l = (a, b2, c, d) => `<path d="M${a} ${b2 + 14}L${c} ${d - 18}" class="ln" stroke-width="2"/>`;
  let b = l(320, 30, 170, 100) + l(320, 30, 470, 100) + l(170, 100, 110, 170) + l(170, 100, 230, 170) + l(470, 100, 400, 170) + l(470, 100, 540, 170) + l(540, 170, 490, 240) + l(540, 170, 590, 240);
  b += n(320, 30, 'Sentence', 0) + n(170, 100, 'Noun phrase', 1) + n(470, 100, 'Verb phrase', 2) + n(110, 170, 'Det', 3) + n(230, 170, 'Noun', 3) + n(400, 170, 'Verb', 3) + n(540, 170, 'Noun phrase', 1) + n(490, 240, 'Det', 3) + n(590, 240, 'Noun', 3);
  [[110, 'The'], [230, 'dog'], [400, 'chased']].forEach(([x, w]) => b += T(x, 222, w, {fs:16, c:'tm'})); b += T(490, 292, 'the', {fs:16, c:'tm'}) + T(590, 292, 'ball', {fs:16, c:'tm'});
  return svg(640, 310, 'A sentence tree for "The dog chased the ball." The sentence splits into a noun phrase (determiner "the", noun "dog") and a verb phrase (verb "chased" plus the noun phrase "the ball").', b); };
X.paycheck = () => { const parts = [['Federal income tax withheld (varies, set by your W-4)', 12], ['Social Security 6.2%', 6.2], ['Medicare 1.45%', 1.45], ['State income tax (varies; Mississippi 4% over $10,000 in 2026)', 3.5], ['Benefits and retirement (if you choose them)', 6], ['Net pay: what reaches your account', 70.85]];
  const r = K.donut({data:parts, center:'Gross pay'}, ''); const lab = 'Where a paycheck goes, an example only: from gross pay come federal income tax withholding, which depends on your W-4, Social Security at 6.2 percent, Medicare at 1.45 percent, state income tax, and any benefits or retirement you choose. What is left is net pay.';
  return {w:r.w.replace(/aria-label="[^"]*"/, `aria-label="${e(lab)}"`), n:r.n.replace(/aria-label="[^"]*"/, `aria-label="${e(lab)}"`), note:'Example shares only. Social Security (6.2%) and Medicare (1.45%) are the employee rates; your other amounts depend on your pay, W-4 and choices.'}; };
X.funnel = p => { const st = p.steps, n = st.length, W = 640; let b = ''; st.forEach(([t, d], i) => { const w = 600 - i * (330 / Math.max(1, n - 1)), x = (W - w) / 2, y = 14 + i * 62; b += `<path d="M${x} ${y}H${x + w}L${x + w - 40} ${y + 56}H${x + 40}z" class="${FILL(i)} ${STR(i)}" stroke-width="2"/>` + T(W / 2, y + 26, t, {fs:15, b:1}) + T(W / 2, y + 45, d || '', {fs:12, c:'tm'}); });
  return svg(W, 24 + n * 62, (p.t || 'Funnel') + ': ' + st.map(s => s[0] + (s[1] ? ' (' + s[1] + ')' : '')).join(', then ') + '. Fewer people remain at each step.', b); };
X.balance = () => { let b = `<path d="M320 70V300" class="ln" stroke-width="5"/><path d="M290 300h60l-30 -30z" class="k3"/><path d="M110 90H530" class="ln" stroke-width="5"/>`;
  b += `<path d="M150 90L110 180M150 90L190 180M490 90L450 180M490 90L530 180" class="ln" stroke-width="2"/><path d="M90 180h120a60 30 0 0 1 -120 0z" class="k1"/><path d="M430 180h120a60 30 0 0 1 -120 0z" class="k0"/>`;
  b += T(150, 240, 'Assets', {fs:17, b:1}) + T(150, 260, 'what you own', {fs:12, c:'tm'}) + T(490, 240, 'Liabilities + equity', {fs:17, b:1}) + T(490, 260, 'what you owe + what is yours', {fs:12, c:'tm'}) + T(320, 40, 'Assets = Liabilities + Equity', {fs:19, b:1}) + T(320, 340, 'For a person: net worth = assets − liabilities', {fs:14, c:'tm'});
  return svg(640, 356, 'A balance scale: assets, what you own, on one side always equal liabilities plus equity, what you owe plus what is yours, on the other. For a person, net worth equals assets minus liabilities.', b); };
X.process = () => { const r = K.flow({steps:[['Step A: cut', '20 units an hour'], ['Step B: assemble', '12 units an hour (bottleneck)'], ['Step C: pack', '18 units an hour']]}, ''); const lab = 'A three-step process: cutting handles 20 units an hour, assembly 12 and packing 18. The slowest step, assembly, is the bottleneck, so the whole process can produce only 12 units an hour. Speeding up any other step adds nothing.';
  return {w:r.w.replace(/aria-label="[^"]*"/, `aria-label="${e(lab)}"`), n:r.n.replace(/aria-label="[^"]*"/, `aria-label="${e(lab)}"`), note:'Process capacity = the capacity of the slowest step (the bottleneck): 12 units an hour.'}; };
X.chartparts = () => { const id = 'px' + (++uid), x0 = 80, y0 = 290; let b = axes(x0, 50, 600, y0, id); const v = [40, 65, 55, 90, 120], lab = ['2021', '2022', '2023', '2024', '2025'];
  v.forEach((h, i) => { const x = x0 + 30 + i * 100; b += `<rect x="${x}" y="${y0 - h * 1.8}" width="56" height="${h * 1.8}" rx="5" class="k2"/>` + T(x + 28, y0 + 20, lab[i], {fs:13, c:'tm'}); });
  b += `<path d="M${x0 + 58} ${y0 - 40 * 1.8 - 18}L${x0 + 458} ${y0 - 120 * 1.8 - 18}" class="s0" stroke-width="3" stroke-dasharray="7 5"/>` + T(340, 32, 'Title: Members by year', {fs:16, b:1}) + T(340, y0 + 44, 'x-axis: year', {fs:13, b:1, c:'tm'}) + `<g transform="translate(34 170) rotate(-90)">${T(0, 0, 'y-axis: members (thousands)', {fs:13, b:1, c:'tm'})}</g>` + T(470, 70, 'trend: rising', {fs:13, b:1, a:'end'});
  b += T(x0 + 14, 62, 'Read: title → axes → units → trend → the exact value asked', {fs:12, a:'start', c:'tm'});
  return svg(640, 350, 'A bar chart with its parts labeled: the title, Members by year; the x-axis, year from 2021 to 2025; the y-axis, members in thousands; and a dashed trend line that rises. Read a graphic in this order: title, axes, units, trend, then the exact value the question asks about.', b); };
X.wordbuild = p => { const parts = p.parts, W = 640; let b = '', x = 30; const ws = parts.map(s => Math.max(110, s[0].length * 18 + 40)), tot = ws.reduce((a, c) => a + c, 0) + (parts.length - 1) * 40; x = (W - tot) / 2;
  parts.forEach(([w, role, mean], i) => { b += `<rect x="${x}" y="30" width="${ws[i]}" height="64" rx="12" class="${FILL(i)} ${STR(i)}" stroke-width="2"/>` + T(x + ws[i] / 2, 70, w, {fs:22, b:1}) + T(x + ws[i] / 2, 118, role, {fs:14, b:1}) + T(x + ws[i] / 2, 136, mean, {fs:12, c:'tm'}); x += ws[i]; if (i < parts.length - 1) { b += T(x + 20, 70, '+', {fs:26, b:1, c:'tm'}); x += 40; } });
  b += T(W / 2, 186, '= ' + p.word, {fs:24, b:1}) + T(W / 2, 210, p.meaning, {fs:14, c:'tm'});
  return svg(W, 226, `Word building: ${parts.map(s => s[0] + ' (' + s[1] + ', ' + s[2] + ')').join(' plus ')} makes ${p.word}, ${p.meaning}.`, b); };
X.lrt = () => { const r = K.continuum({items:[['Least restrictive', 'general education class with supports'], ['General class + resource room', 'part of the day'], ['Separate special class', 'in a regular school'], ['Separate school', ''], ['Residential or home/hospital', 'most restrictive']], left:'Least restrictive', right:'Most restrictive'}, ''), lab = 'The continuum of special education placements, from least to most restrictive: general education class with supports; general class plus a resource room part of the day; a separate special class in a regular school; a separate school; residential or home and hospital settings.';
  return {w:r.w.replace(/aria-label="[^"]*"/, `aria-label="${e(lab)}"`), n:r.n.replace(/aria-label="[^"]*"/, `aria-label="${e(lab)}"`)}; };

/* ---------- The picture library: which lessons get which picture ---------- */
const PICS = [
  // Math
  {re:/linear (equations|functions|relationships|inequalities)|Modeling with linear|Linear equations, inequalities/i, t:'Slope and intercept', k:'x', f:X.slope},
  {re:/Pythagorean|Geometry: angles, triangles|Lines, angles and triangles/i, t:'The Pythagorean theorem', k:'x', f:X.pyth},
  {re:/Trigonometry|Right triangles and trig/i, t:'SOH CAH TOA', k:'x', f:X.trig},
  {re:/^Circles$|polygons and circles/i, t:'Parts of a circle', k:'x', f:X.circle},
  {re:/Statistics|center, spread|Probability, sampling/i, t:'The normal curve', k:'x', f:() => X.normal()},
  {re:/Quadratic|Quadratics/i, t:'Reading a parabola', k:'x', f:X.parabola},
  {re:/Fractions, decimals and percents/i, t:'Fractions, decimals and percents', k:'x', f:X.fractions},
  {re:/Probability|probability/i, t:'Probability rules', k:'columns', cols:[['Single event', ['P(A) = favorable outcomes ÷ total outcomes', 'Always between 0 and 1']], ['A and B (independent)', ['P(A and B) = P(A) × P(B)', 'Two coin heads: ½ × ½ = ¼']], ['A or B', ['P(A or B) = P(A) + P(B) − P(A and B)', 'Subtract the overlap once']], ['Not A', ['P(not A) = 1 − P(A)']]]},
  {re:/Ratios, (rates|proportions)|Rates, proportions/i, t:'Solving a proportion', k:'flow', steps:[['Name the two quantities', 'e.g., miles and hours'], ['Write equal ratios', '150 mi / 3 h = x mi / 5 h'], ['Cross-multiply', '3x = 750'], ['Solve and check units', 'x = 250 miles']]},
  {re:/Perimeter, area|Area, perimeter and volume/i, t:'Perimeter, area and volume', k:'columns', cols:[['Perimeter (distance around)', ['Rectangle: P = 2l + 2w', 'Units: cm, ft']], ['Area (surface covered)', ['Rectangle: A = lw', 'Triangle: A = ½bh', 'Circle: A = πr²', 'Units: square (ft²)']], ['Volume (space inside)', ['Box: V = lwh', 'Cylinder: V = πr²h', 'Units: cubic (ft³)']]]},
  {re:/Percent change, markups/i, t:'Percent change', k:'flow', steps:[['Find the change', 'new − original'], ['Divide by the original', 'change ÷ original'], ['Multiply by 100', 'read as a percent'], ['Example', '$40 → $50: 10 ÷ 40 = 25% increase']]},
  // Reading and writing
  {re:/Sentence boundaries|Boundaries: joining|sentence boundaries/i, t:'Sentence boundary errors and fixes', k:'columns', cols:[['Fragment', ['Missing a subject or verb, or only a dependent clause', '"Because the bus was late."']], ['Run-on / fused', ['Two sentences with no punctuation', '"The bus was late we ran."']], ['Comma splice', ['Two sentences joined by only a comma', '"The bus was late, we ran."']], ['Fixes', ['Period: two sentences', 'Semicolon between full clauses', 'Comma + and, but, or, so…', 'Make one clause dependent (because, when)']]]},
  {re:/^Transitions$|Transitions and logical|organization, transitions/i, t:'Transitions by job', k:'columns', cols:[['Add', ['also, furthermore, in addition']], ['Contrast', ['however, yet, on the other hand']], ['Cause and effect', ['therefore, as a result, consequently']], ['Example', ['for instance, for example']], ['Sequence', ['first, then, finally, meanwhile']], ['Conclude', ['in short, overall, ultimately']]]},
  {re:/Main idea|Central ideas/i, t:'Main idea and supporting details', k:'hub', center:'Main idea', items:[['Detail', 'a fact'], ['Detail', 'an example'], ['Detail', 'a reason'], ['Detail', 'a statistic']]},
  {re:/Evaluating arguments|language of argument|Author's craft, argument|Writing the argumentative/i, t:'How an argument is built', k:'flow', steps:[['Claim', 'the position'], ['Evidence', 'facts, data, examples'], ['Reasoning', 'why the evidence supports the claim'], ['Counterclaim', 'the other side'], ['Rebuttal', 'why the claim still holds']]},
  {re:/Text structure|text structure|Text structures and text features|Informational text: structure/i, t:'Five common text structures', k:'columns', cols:[['Description', ['for example, such as, characteristics']], ['Sequence', ['first, next, then, finally']], ['Compare and contrast', ['similarly, however, unlike']], ['Cause and effect', ['because, so, as a result']], ['Problem and solution', ['the problem is, one answer is']]]},
  {re:/Reading tables and graphs|Reading charts, graphs|data displays|Reading tables and simple graphs|Bar graphs, line graphs/i, t:'Reading a graph step by step', k:'x', f:X.chartparts},
  {re:/Experiments: design|study design/i, t:'Parts of an experiment', k:'flow', steps:[['Question and hypothesis', 'a testable prediction'], ['Independent variable', 'what you change'], ['Dependent variable', 'what you measure'], ['Controls', 'what you keep the same'], ['Conclusion', 'does the data support the hypothesis?']]},
  {re:/writing process|The writing process/i, t:'The writing process', k:'cycle', items:[['Plan', 'purpose, audience, ideas'], ['Draft', 'get it down'], ['Revise', 'ideas and order'], ['Edit', 'grammar and spelling'], ['Publish', 'share it']], center:'Writers loop back'},
  {re:/source-based informative essay|Writing the source-based/i, t:'Source-based essay plan', k:'flow', steps:[['Read both sources', 'note each main idea'], ['Thesis', 'the main point both sources inform'], ['Body 1', 'idea + cited evidence'], ['Body 2', 'idea + cited evidence'], ['Conclusion', 'what it adds up to']]},
  // Reading science (FoR 890, 5205)
  {re:/How skilled reading works|science of reading|How Praxis 5205 works/i, t:"Scarborough's Reading Rope", k:'x', f:X.rope, src:'Scarborough (2001)'},
  {re:/How skilled reading works|science of reading/i, t:'The Simple View of Reading', k:'flow', steps:[['Word recognition', 'decoding'], ['× Language comprehension', 'understanding spoken language'], ['= Reading comprehension', 'if either is zero, the product is zero']], src:'Gough and Tunmer (1986)'},
  {re:/phonological awareness continuum|Phonological awareness: the continuum/i, t:'The phonological awareness continuum', k:'continuum', items:[['Words', 'count words in a sentence'], ['Rhyme and alliteration', 'cat, hat'], ['Syllables', 'pen-cil'], ['Onset and rime', 'c-at'], ['Phonemes', '/k/ /a/ /t/']], left:'Larger units, easier', right:'Smaller units, harder'},
  {re:/phonemic awareness|Phonemic awareness/i, t:'Phonemic awareness tasks', k:'columns', cols:[['Isolate', ['"What is the first sound in map?" /m/']], ['Blend', ['/s/ /u/ /n/ → sun']], ['Segment', ['ship → /sh/ /i/ /p/ (3 sounds)']], ['Manipulate', ['Say "slip" without /l/ → sip', 'Change /k/ in cat to /h/ → hat']]]},
  {re:/Syllable types/i, t:'The six syllable types', k:'columns', cols:[['Closed', ['ends in a consonant; short vowel: cat, nap-kin']], ['Open', ['ends in a vowel; long vowel: go, ti-ger']], ['Vowel-consonant-e', ['silent e; long vowel: cake, hope']], ['Vowel team', ['two letters, one vowel sound: rain, boat']], ['R-controlled', ['vowel + r: car, her, bird']], ['Consonant-le', ['final syllable: ta-ble, puz-zle']]]},
  {re:/Morphology/i, t:'Building words from morphemes', k:'x', f:() => X.wordbuild({parts:[['un', 'prefix', 'not'], ['break', 'base', 'to split'], ['able', 'suffix', 'can be']], word:'unbreakable', meaning:'cannot be broken'})},
  {re:/orthographic mapping|High-frequency words/i, t:'Orthographic mapping', k:'flow', steps:[['Hear and say the word', 'ship'], ['Segment its sounds', '/sh/ /i/ /p/'], ['Link sounds to letters', 'sh – i – p'], ['Read and spell it', 'connect all three'], ['Stored for instant recall', 'a "sight word" for life']], src:'Ehri'},
  {re:/What fluency is|Reading fluency: accuracy/i, t:'The three parts of fluency', k:'columns', cols:[['Accuracy', ['reading words correctly']], ['Rate (automaticity)', ['reading at a natural speed without effort']], ['Prosody', ['expression, phrasing and intonation that show meaning']], ['Why it matters', ['frees attention for comprehension: the bridge from decoding to understanding']]]},
  {re:/Measuring fluency|WCPM/i, t:'Words correct per minute', k:'flow', steps:[['Time a 1-minute read', 'grade-level passage'], ['Count words read', 'e.g., 112'], ['Subtract errors', 'e.g., 6'], ['WCPM', '112 − 6 = 106'], ['Compare to norms', 'e.g., Hasbrouck and Tindal']]},
  {re:/comprehension works|What comprehension is/i, t:'From words to a mental model', k:'flow', steps:[['Words and sentences', 'decode and parse'], ['Text base', 'what the text says'], ['Situation model', 'text + background knowledge + inferences']], src:'Kintsch'},
  {re:/Literary elements|story elements|Reading literature/i, t:'The plot diagram', k:'x', f:() => X.plot()},
  {re:/vocabulary matters|Vocabulary knowledge and choosing|Explicit vocabulary instruction/i, t:'Three tiers of words', k:'pyramid', levels:[['Tier 3: domain-specific', 'rare, subject words: photosynthesis, isotope. Teach when the topic needs them.'], ['Tier 2: high-utility academic', 'across subjects: analyze, reluctant, contrast. Teach these most.'], ['Tier 1: everyday', 'common spoken words: happy, walk, dog. Most children know them.']], src:'Beck, McKeown and Kucan'},
  {re:/MTSS|PBIS and MTSS|intervention systems|Positive behavior support|Positive behavior supports/i, t:'Multi-tiered system of supports', k:'pyramid', levels:[['Tier 3: intensive', 'individual, most intensive help (roughly 1 to 5% of students)'], ['Tier 2: targeted', 'small groups, extra practice (roughly 10 to 15%)'], ['Tier 1: universal', 'strong core teaching for everyone (roughly 80%)']]},
  {re:/Types and purposes of (reading )?assessment|Purposes and types of assessment|Assessment purposes and types|Types of reading assessment/i, t:'Four purposes of assessment', k:'columns', cols:[['Screening', ['Who might be at risk?', 'quick, everyone, early in the year']], ['Diagnostic', ['What exactly is the gap?', 'deeper, for some students']], ['Progress monitoring / formative', ['Is the teaching working?', 'frequent, short checks']], ['Summative / outcome', ['Did they meet the goal?', 'end of unit or year']]]},
  {re:/running records|miscues|Interpreting reading data/i, t:'Reading levels from accuracy', k:'bars', data:[['Independent', 98, '95–100% accurate: reads alone'], ['Instructional', 92, '90–94%: reads with teacher support'], ['Frustration', 85, 'below 90%: too hard for now']], note:'Accuracy = (words read − errors) ÷ words read × 100. Common cut points; programs vary.'},
  {re:/Text complexity/i, t:'Three parts of text complexity', k:'x', f:X.triangle},
  {re:/Spelling development/i, t:'Stages of spelling development', k:'continuum', items:[['Emergent', 'scribbles, letters'], ['Letter name–alphabetic', 'BD for bed'], ['Within word pattern', 'TRANE for train'], ['Syllables and affixes', 'HOPING for hopping'], ['Derivational relations', 'compose–composition']], left:'Early', right:'Advanced', src:'Bear, Invernizzi, Templeton and Johnston (Words Their Way)'},
  {re:/Summarizing, note-taking|graphic organizers/i, t:'A summary frame for stories', k:'flow', steps:[['Somebody', 'the main character'], ['Wanted', 'the goal'], ['But', 'the problem'], ['So', 'what they did'], ['Then', 'how it ended']]},
  // Special education, teaching and learning
  {re:/^The IEP and measurable|IDEA principles, IEPs|Referral, evaluation and eligibility|School rights: IDEA/i, t:'The IEP process under IDEA', k:'flow', steps:[['Referral', 'with parent consent to evaluate'], ['Evaluation', 'within 60 days of consent (or the state timeline)'], ['Eligibility', 'one of the IDEA categories and a need for special education'], ['IEP meeting', 'within 30 days of eligibility'], ['Services begin', 'as soon as possible'], ['Review', 'IEP every year; reevaluation at least every 3 years']]},
  {re:/Least restrictive environment|continuum of placements/i, t:'The continuum of placements', k:'x', f:X.lrt},
  {re:/Federal laws that shape|Legal foundations of English learner|Section 504, the ADA/i, t:'Federal laws over time', k:'timeline', ev:[['1965', 'ESEA'], ['1973', 'Section 504 of the Rehabilitation Act'], ['1975', 'Education for All Handicapped Children Act (P.L. 94-142)'], ['1990', 'Renamed IDEA; the ADA passes'], ['2004', 'IDEA reauthorized (IDEIA)'], ['2015', 'ESSA replaces No Child Left Behind']]},
  {re:/Landmark court cases|landmark cases/i, t:'Landmark cases', k:'timeline', ev:[['1954', 'Brown v. Board of Education'], ['1972', 'PARC v. Pennsylvania; Mills v. Board of Education'], ['1974', 'Lau v. Nichols'], ['1982', 'Board of Education v. Rowley'], ['1999', 'Cedar Rapids v. Garret F.'], ['2017', 'Endrew F. v. Douglas County']]},
  {re:/Functional behavioral assessment|FBA and behavior plans/i, t:'The ABC model and functions of behavior', k:'flow', steps:[['Antecedent', 'what happens right before'], ['Behavior', 'what the student does (observable)'], ['Consequence', 'what happens right after'], ['Function', 'escape, attention, tangible or sensory']]},
  {re:/Applied behavior analysis|reinforcement, consequences/i, t:'Reinforcement and punishment', k:'matrix', x:['Add something', 'Take something away', ''], y:['Behavior decreases', 'Behavior increases', ''], q:[['Positive reinforcement', 'add praise after work is done'], ['Negative reinforcement', 'remove a chore after work is done'], ['Positive punishment', 'add extra laps after talking'], ['Negative punishment', 'remove recess minutes']]},
  {re:/Bloom's taxonomy/i, t:"Bloom's taxonomy (revised)", k:'pyramid', levels:[['Create', 'design, compose, construct'], ['Evaluate', 'judge, defend, critique'], ['Analyze', 'compare, organize, examine'], ['Apply', 'use, solve, demonstrate'], ['Understand', 'explain, summarize, classify'], ['Remember', 'recall, list, define']], src:'Anderson and Krathwohl (2001)'},
  {re:/Cognitive development: Piaget|Child growth and development theories/i, t:"Piaget's stages", k:'continuum', items:[['Sensorimotor', 'birth to about 2: object permanence'], ['Preoperational', 'about 2 to 7: symbols, egocentrism'], ['Concrete operational', 'about 7 to 11: conservation, logic with real things'], ['Formal operational', 'about 11 up: abstract reasoning']], left:'Birth', right:'Adolescence'},
  {re:/Cognitive development: Piaget|scaffolding and differentiation|Scaffolding and differentiation/i, t:'The zone of proximal development', k:'x', f:X.zpd},
  {re:/Universal Design for Learning|Universal design, inclusion/i, t:'Universal Design for Learning', k:'columns', cols:[['Engagement (the why)', ['choice, relevance, self-regulation']], ['Representation (the what)', ['text, audio, visuals, vocabulary support']], ['Action and expression (the how)', ['write, speak, build, use tools']]], src:'CAST'},
  {re:/Differentiation: content|Differentiation and Universal|Differentiation by/i, t:'Four ways to differentiate', k:'columns', cols:[['Content', ['what students learn and the materials']], ['Process', ['how they make sense of it']], ['Product', ['how they show learning']], ['Learning environment', ['how the room and groups work']]], src:'Tomlinson'},
  {re:/Backward design/i, t:'Backward design', k:'flow', steps:[['Identify desired results', 'what should students understand and do?'], ['Determine acceptable evidence', 'how will we know?'], ['Plan learning experiences', 'then choose activities']], src:'Wiggins and McTighe'},
  {re:/Validity, reliability|Scores, reliability, validity|Fairness, validity and bias/i, t:'Reliability and validity', k:'x', f:X.targets},
  {re:/Understanding test scores|Interpreting scores|Scores, reliability/i, t:'Standard scores and percentiles', k:'x', f:() => X.normal({scores:true})},
  {re:/^Motivation|Motivation and engagement/i, t:'What drives motivation', k:'columns', cols:[['Autonomy', ['some choice and control']], ['Competence', ['tasks that are hard but doable']], ['Relatedness', ['belonging and connection']]], src:'Self-determination theory (Deci and Ryan)'},
  {re:/Learning theories: behaviorism/i, t:'Four families of learning theory', k:'columns', cols:[['Behaviorism', ['learning = changed behavior', 'reinforcement (Skinner)']], ['Cognitivism', ['learning = processing and storing information', 'memory, schema']], ['Constructivism', ['learners build meaning', 'Piaget, Vygotsky, Bruner']], ['Social learning', ['learning by watching others', 'modeling (Bandura)']]]},
  {re:/Stages of acquisition and proficiency/i, t:'Stages of second language acquisition', k:'continuum', items:[['Preproduction', 'silent period; listens, points'], ['Early production', 'one or two words'], ['Speech emergence', 'short phrases, simple sentences'], ['Intermediate fluency', 'longer sentences, some errors'], ['Advanced fluency', 'near-native in most settings']], left:'New to English', right:'Advanced', src:'Krashen and Terrell'},
  {re:/Theories of second language acquisition/i, t:"Krashen's five hypotheses", k:'hub', center:'Krashen', items:[['Acquisition–learning', 'picking up vs. studying'], ['Monitor', 'learned rules edit output'], ['Natural order', 'some forms come first'], ['Input (i + 1)', 'just beyond current level'], ['Affective filter', 'anxiety blocks input']]},
  {re:/Program models for English learners/i, t:'Program models for English learners', k:'continuum', items:[['ESL pull-out or push-in', 'English only'], ['Sheltered English / SEI', 'English with supports'], ['Transitional bilingual', 'home language early, then English'], ['Developmental bilingual', 'keeps the home language'], ['Dual language', 'two languages, two groups']], left:'English only', right:'Bilingual goals'},
  {re:/SIOP/i, t:'The eight SIOP components', k:'hub', center:'SIOP', items:[['Lesson preparation'], ['Building background'], ['Comprehensible input'], ['Strategies'], ['Interaction'], ['Practice and application'], ['Lesson delivery'], ['Review and assessment']], src:'Echevarría, Vogt and Short'},
  {re:/Syntax: how sentences/i, t:'A sentence tree', k:'x', f:X.tree},
  {re:/Phonetics and phonology/i, t:'Describing consonant sounds', k:'columns', cols:[['Voicing', ['voiced: vocal cords vibrate /b/, /z/', 'voiceless: /p/, /s/']], ['Place', ['where: bilabial /p b m/, alveolar /t d s/, velar /k g/']], ['Manner', ['how: stop /p/, fricative /f/, nasal /m/, liquid /l/']], ['Example', ['/b/ = voiced bilabial stop']]]},
  {re:/Asynchronous development/i, t:'Asynchronous development (an example)', k:'bars', data:[['Reasoning', 12, 'like age 12'], ['Reading', 11, 'like age 11'], ['Fine motor (handwriting)', 8, 'like age 8'], ['Emotional regulation', 7, 'like age 7']], note:'One illustrative 8-year-old: development runs at different speeds in different areas.'},
  {re:/Theoretical models: Renzulli|Theories of giftedness/i, t:"Renzulli's three rings", k:'x', f:X.renzulli},
  {re:/curriculum compacting/i, t:'Curriculum compacting', k:'flow', steps:[['Name the objectives', 'for the unit'], ['Pre-assess', 'find what is already mastered'], ['Cut mastered content', 'document it'], ['Replace the time', 'enrichment or acceleration']], src:'Renzulli and Reis'},
  {re:/Five Core Propositions/i, t:'The Five Core Propositions', k:'flow', steps:[['Committed to students', 'and their learning'], ['Know the subjects', 'and how to teach them'], ['Manage and monitor', 'student learning'], ['Think systematically', 'about practice and learn from experience'], ['Learning communities', 'teachers are members of them']], src:'NBPTS'},
  {re:/sensory world/i, t:'The eight senses', k:'hub', center:'Senses', items:[['Sight'], ['Hearing'], ['Touch'], ['Taste'], ['Smell'], ['Vestibular', 'balance and movement'], ['Proprioception', 'body position'], ['Interoception', 'hunger, thirst, pain inside']]},
  {re:/Medical, social and neurodiversity/i, t:'Three ways to see disability', k:'columns', cols:[['Medical model', ['disability is in the person', 'goal: treat or fix']], ['Social model', ['barriers in society disable', 'goal: remove barriers']], ['Neurodiversity', ['brain differences are natural variation', 'goal: acceptance and support']]]},
  {re:/meltdowns and shutdowns/i, t:'Stims, meltdowns and shutdowns', k:'columns', cols:[['Stimming', ['repetitive movement or sound', 'often helps self-regulate; usually leave it alone']], ['Meltdown', ['involuntary outward overload', 'help: lower demands, quiet, safety']], ['Shutdown', ['involuntary inward overload', 'help: space, time, fewer words']]]},
  {re:/^AAC|augmentative and alternative/i, t:'The range of AAC', k:'continuum', items:[['No-tech', 'gestures, signs, facial expression'], ['Low-tech', 'picture boards, PECS, letter boards'], ['High-tech', 'speech-generating devices and apps']], left:'', right:'', stairs:false},
  {re:/Accommodations, modifications|Test accommodations|Accommodations, alternate/i, t:'Accommodation or modification?', k:'venn', a:'Accommodation', b:'Modification', ai:['changes HOW', 'same standard', 'e.g., extra time, read aloud'], bi:['changes WHAT', 'lower or different expectation', 'e.g., fewer, simpler items'], both:['written in the IEP or 504 plan']},
  {re:/IEPs, 504 plans|Section 504 plans|Disabilities, IDEA, Section 504/i, t:'IDEA or Section 504?', k:'venn', a:'IDEA', b:'Section 504', ai:['education law', '13 categories', 'IEP; special education'], bi:['civil rights law', 'any disability that limits a major life activity', '504 plan; access'], both:['free appropriate public education', 'evaluation', 'protects students']},
  // Business, leadership, management
  {re:/business model canvas/i, t:'The Business Model Canvas', k:'x', f:X.canvas, src:'Osterwalder and Pigneur'},
  {re:/Break-even/i, t:'Break-even analysis', k:'x', f:X.breakeven},
  {re:/Managing cash flow|Cash flow vs profit/i, t:'The cash conversion cycle', k:'cycle', items:[['Cash'], ['Buy supplies or inventory'], ['Make and sell'], ['Send invoice', 'money owed to you'], ['Collect payment']], center:'Shorter loop = healthier cash'},
  {re:/Testing with a minimum viable|Customer discovery|Finding problems worth|testing demand/i, t:'Build, measure, learn', k:'cycle', items:[['Idea'], ['Build', 'smallest test'], ['Product'], ['Measure', 'real behavior'], ['Data'], ['Learn', 'keep, change or stop']], src:'Ries, The Lean Startup'},
  {re:/legal structure|business structure/i, t:'Business structures compared', k:'columns', cols:[['Sole proprietorship', ['one owner, simple', 'owner personally liable', 'income on owner\'s return']], ['Partnership', ['two or more owners', 'general partners personally liable', 'pass-through taxes']], ['LLC', ['limited liability', 'pass-through by default', 'can elect corporate tax']], ['Corporation', ['limited liability', 'C corp: taxed at entity and on dividends', 'S corp election: pass-through']]]},
  {re:/Competition and positioning/i, t:'A positioning map', k:'matrix', x:['Low price', 'High price', 'Price'], y:['Basic', 'Full service', 'Service level'], q:[['Value-plus', 'gap to look for?'], ['Premium', 'high price, high service'], ['Budget', 'low price, basic'], ['Weak spot', 'high price, basic service']]},
  {re:/How teams develop/i, t:"Tuckman's stages of team development", k:'continuum', items:[['Forming', 'polite, unsure'], ['Storming', 'conflict over roles'], ['Norming', 'agreements form'], ['Performing', 'high trust, results'], ['Adjourning', 'wrap up, recognize']], left:'New team', right:'Mature team', src:'Tuckman (1965, 1977)'},
  {re:/Making good decisions|Decisions under pressure/i, t:'A decision process', k:'flow', steps:[['Define the decision', 'and who decides'], ['Gather facts', 'and the views of those affected'], ['List real options', 'at least three'], ['Weigh them', 'criteria, risks'], ['Decide and act'], ['Review the result', 'learn for next time']]},
  {re:/Solving problems/i, t:'Problem-solving loop', k:'cycle', items:[['Define the problem'], ['Find root causes', '5 whys'], ['Generate solutions'], ['Test one'], ['Check results']]},
  {re:/Giving useful feedback|Feedback and performance conversations/i, t:'Situation, behavior, impact', k:'flow', steps:[['Situation', '"In Tuesday\'s meeting…"'], ['Behavior', '"…you cut off Ana twice…"'], ['Impact', '"…and the team stopped sharing ideas."'], ['Next step', 'ask, listen, agree']], src:'Center for Creative Leadership'},
  {re:/Emotional intelligence/i, t:'Five parts of emotional intelligence', k:'hub', center:'Emotional intelligence', items:[['Self-awareness'], ['Self-regulation'], ['Motivation'], ['Empathy'], ['Social skills']], src:'Goleman'},
  {re:/^Leading change|Leading through complexity and change/i, t:"Kotter's eight steps for leading change", k:'flow', steps:[['Create urgency'], ['Build a guiding coalition'], ['Form a strategic vision'], ['Enlist a volunteer army'], ['Remove barriers'], ['Generate short-term wins'], ['Sustain acceleration'], ['Institute change']], src:'Kotter'},
  {re:/Managing conflict/i, t:'Five conflict modes', k:'matrix', x:['Low cooperation', 'High cooperation', 'Cooperativeness'], y:['Low assertiveness', 'High assertiveness', 'Assertiveness'], q:[['Competing', 'my way'], ['Collaborating', 'our way, both win'], ['Avoiding', 'no way, for now'], ['Accommodating', 'your way']], mid:'Compromising', src:'Thomas–Kilmann'},
  {re:/Competitive strategy/i, t:"Porter's generic strategies", k:'matrix', x:['Lower cost', 'Differentiation', 'Source of advantage'], y:['Narrow target', 'Broad target', 'Scope'], q:[['Cost leadership'], ['Differentiation'], ['Cost focus'], ['Differentiation focus']], src:'Porter'},
  {re:/Lean and continuous improvement/i, t:'Plan, do, check, act', k:'cycle', items:[['Plan', 'find the problem, plan a change'], ['Do', 'try it small'], ['Check', 'study the results'], ['Act', 'adopt, adjust or drop']], src:'Deming'},
  {re:/Process flow, capacity/i, t:'Finding the bottleneck', k:'x', f:X.process},
  {re:/Reading financial statements|Bookkeeping and financial statements|Reading a profit and loss/i, t:'The three financial statements', k:'columns', cols:[['Income statement (P&L)', ['Revenue − expenses = net income', 'over a period']]], src:''},
  {re:/The balance sheet and key ratios|Net worth and your financial/i, t:'The balance sheet equation', k:'x', f:X.balance},
  {re:/Pricing your product|Setting prices: markup/i, t:'Three ways to set a price', k:'columns', cols:[['Cost-plus', ['cost + markup', '$10 cost + 50% = $15']], ['Competition-based', ['priced near rivals', 'adjust for differences']], ['Value-based', ['what the result is worth to the customer']]]},
  {re:/psychological safety|Psychological safety/i, t:'Psychological safety and accountability', k:'matrix', x:['Low safety', 'High safety', 'Psychological safety'], y:['Low standards', 'High standards', 'Accountability'], q:[['Anxiety zone', 'high pressure, fear'], ['Learning zone', 'speak up and deliver'], ['Apathy zone'], ['Comfort zone', 'pleasant, little stretch']], src:'Edmondson'},
  {re:/Coaching conversations|coaching approach/i, t:'The GROW coaching model', k:'flow', steps:[['Goal', 'what do you want?'], ['Reality', 'what is happening now?'], ['Options', 'what could you do?'], ['Will', 'what will you do, and when?']], src:'Whitmore'},
  {re:/Goals, roles and delegation|Setting money goals|Goal setting and the improvement/i, t:'SMART goals', k:'columns', cols:[['Specific', ['clear and focused']], ['Measurable', ['you can track it']], ['Achievable', ['stretching but possible']], ['Relevant', ['matters to the bigger aim']], ['Time-bound', ['has a deadline']]]},
  {re:/Running effective meetings/i, t:'A meeting that works', k:'flow', steps:[['Purpose', 'decide, plan or inform?'], ['Agenda', 'sent ahead, timed'], ['Roles', 'lead, timekeeper, notes'], ['Decide', 'name the decision rule'], ['Actions', 'who, what, by when']]},
  {re:/Designing performance measures/i, t:'The balanced scorecard', k:'hub', center:'Strategy', items:[['Financial'], ['Customer'], ['Internal processes'], ['Learning and growth']], src:'Kaplan and Norton'},
  {re:/Measuring performance with KPIs|Low-cost marketing|Marketing a release|Ongoing book marketing|Selling and closing/i, t:'The customer funnel', k:'x', f:() => X.funnel({t:'Customer funnel', steps:[['Awareness', 'they hear about you'], ['Interest', 'they look closer'], ['Consideration', 'they compare'], ['Purchase', 'they buy'], ['Loyalty', 'they return and refer']]})},
  {re:/Startup costs and funding|Bootstrapping|Investors and crowdfunding/i, t:'Funding options from first to later', k:'continuum', items:[['Savings and sales', 'keep full control'], ['Friends and family', 'put terms in writing'], ['Grants and competitions', 'no repayment; competitive'], ['Loans (SBA, banks, CDFIs)', 'repay with interest'], ['Investors', 'give up some ownership']], left:'Early', right:'Later'},
  // Personal finance
  {re:/compound growth|Why invest/i, t:'How compound growth adds up', k:'x', f:X.compound},
  {re:/Simple and compound interest|compound interest and inflation/i, t:'Simple versus compound interest', k:'x', f:X.simplecompound},
  {re:/Building a realistic budget|Choosing a budget method/i, t:'One starting point: the 50/30/20 budget', k:'donut', data:[['Needs (housing, food, utilities, minimum payments)', 50], ['Wants', 30], ['Savings and extra debt payments', 20]], center:'After-tax income', note:'A common rule of thumb, not a requirement. Adjust it to your income and costs.'},
  {re:/Credit scores in depth|Credit reports, credit scores|What credit is and why/i, t:'What goes into a FICO Score', k:'donut', data:[['Payment history', 35], ['Amounts owed', 30], ['Length of credit history', 15], ['New credit', 10], ['Credit mix', 10]], center:'FICO Score', src:'myFICO (general weights; they vary by person)'},
  {re:/How credit card interest is calculated/i, t:'How card interest is figured', k:'flow', steps:[['APR ÷ 365', '24% ÷ 365 ≈ 0.0658% a day'], ['× average daily balance', '× $1,000'], ['× days in the cycle', '× 30 days'], ['= interest this month', '≈ $19.73']]},
  {re:/Minimum payments, balance transfers/i, t:'The cost of minimum payments', k:'x', f:X.minpay},
  {re:/Comparing loans and reading amortization|How repayment works|Auto loans/i, t:'How a loan is paid down', k:'x', f:X.amort},
  {re:/Payoff strategies/i, t:'Snowball or avalanche?', k:'columns', cols:[['Snowball', ['pay minimums on all', 'extra to the SMALLEST balance', 'quick wins build momentum']], ['Avalanche', ['pay minimums on all', 'extra to the HIGHEST interest rate', 'least total interest']]]},
  {re:/Emergency funds and paying yourself first|Emergency savings|Saving for goals on autopilot/i, t:'Pay yourself first', k:'flow', steps:[['Paycheck arrives'], ['Automatic transfer to savings', 'before you can spend it'], ['Pay bills'], ['Spend what is left', 'guilt-free']]},
  {re:/Risk and return/i, t:'Risk and expected return', k:'x', f:X.risk},
  {re:/Diversification and asset allocation/i, t:'Diversification', k:'columns', cols:[['Concentrated', ['all money in one company', 'one bad year can wipe out a lot']], ['Diversified', ['many companies, industries and asset types', 'one loss is a small part of the whole']], ['Asset allocation', ['the mix of stocks, bonds and cash', 'set by goal, time and comfort with risk']]]},
  {re:/Where money is protected|Where to keep your savings/i, t:'Who protects your money', k:'columns', cols:[['FDIC', ['bank deposits', 'up to $250,000 per depositor, per insured bank, per ownership category']], ['NCUA', ['credit union deposits', 'same $250,000 standard']], ['SIPC', ['brokerage customers if the firm fails', 'up to $500,000 (incl. $250,000 cash)', 'does NOT cover market losses']]]},
  {re:/IRAs: traditional and Roth|Retirement accounts/i, t:'Traditional or Roth?', k:'columns', cols:[['Traditional', ['tax break now (if eligible)', 'withdrawals taxed later']], ['Roth', ['no tax break now', 'qualified withdrawals tax-free later']]]},
  {re:/Reading your paycheck|Understanding your paycheck|Reading a pay stub/i, t:'Where a paycheck goes', k:'x', f:X.paycheck},
  {re:/Marginal and effective tax rates|How federal income tax is figured/i, t:'Marginal brackets, step by step', k:'x', f:X.brackets},
  {re:/Credits versus deductions/i, t:'Deduction or credit?', k:'flow', steps:[['Income'], ['− Deductions', 'lower the income that is taxed'], ['= Taxable income'], ['× Tax rates', 'brackets'], ['− Credits', 'cut the tax itself, dollar for dollar'], ['= Tax owed']]},
  {re:/Fixed, variable and occasional/i, t:'Three kinds of expenses', k:'columns', cols:[['Fixed', ['same each month', 'rent, phone plan']], ['Variable', ['changes month to month', 'groceries, gas']], ['Occasional', ['a few times a year', 'car repair, gifts: save monthly for them']]]},
  {re:/How insurance works/i, t:'How insurance works', k:'flow', steps:[['Many people pay premiums', 'into a shared pool'], ['Something covered happens', 'you file a claim'], ['You pay the deductible', 'your share first'], ['Insurer pays the rest', 'up to the policy limit']]},
  {re:/What the FAFSA is|Your college money timeline/i, t:'From FAFSA to money for school', k:'flow', steps:[['Submit the FAFSA', 'free at studentaid.gov'], ['FAFSA Submission Summary', 'shows your Student Aid Index'], ['Schools send aid offers'], ['Compare offers', 'net price'], ['Accept or decline each part'], ['Aid is paid to the school']]},
  {re:/Reading and comparing aid offers/i, t:'Finding your net price', k:'flow', steps:[['Cost of attendance', 'tuition, housing, food, books, travel'], ['− Grants and scholarships', 'free money'], ['= Net price', 'what you must cover'], ['Pay with', 'savings, work, then loans if needed']]},
  {re:/Scams and identity theft|Fraud prevention and identity|Avoiding scams|Tax scams|Investment fraud/i, t:'Spot a scam', k:'flow', steps:[['Unexpected contact', 'call, text, email, DM'], ['Pressure', '"act now", fear or a prize'], ['Odd payment', 'gift cards, crypto, wire, payment apps'], ['Stop', 'hang up; contact the company yourself'], ['Report', 'ReportFraud.ftc.gov']]},
  {re:/Standard versus itemized/i, t:'Standard or itemized deduction?', k:'flow', steps:[['Add up itemized deductions', 'e.g., mortgage interest, SALT, gifts to charity'], ['Compare with the standard deduction', '2026 single: $16,100'], ['Take the larger one']]},
  // Music
  {re:/Notes, keys and scales/i, t:'The C major scale', k:'x', f:X.keyboard},
  {re:/Chords and progressions/i, t:'I–V–vi–IV in C major', k:'columns', cols:[['I', ['C major', 'C–E–G']], ['V', ['G major', 'G–B–D']], ['vi', ['A minor', 'A–C–E']], ['IV', ['F major', 'F–A–C']]]},
  {re:/Rhythm, tempo and groove/i, t:'Note values in 4/4 time', k:'x', f:X.notes},
  {re:/^Song structure/i, t:'A song map', k:'x', f:X.song},
  {re:/two copyrights in a song/i, t:'Two copyrights in every recording', k:'columns', cols:[['The composition (musical work)', ['melody and lyrics', 'owned by songwriters and publishers', '© symbol']], ['The sound recording (master)', ['that specific recording', 'owned by the artist or label', '℗ symbol']]]},
  {re:/Performance and mechanical royalties/i, t:'Where songwriter royalties come from', k:'columns', cols:[['Performance royalties', ['song played in public, broadcast or streamed', 'collected by PROs: ASCAP, BMI, SESAC, GMR']], ['Mechanical royalties', ['song copied or streamed on demand', 'U.S. digital: The MLC']], ['Who gets paid', ['songwriters and publishers']]]},
  {re:/EQ and compression/i, t:'The frequency spectrum', k:'x', f:X.eq},
  {re:/Gain staging, balance and panning/i, t:'A stereo mix layout', k:'x', f:X.stereo},
  // Film and writing
  {re:/Shots, angles and coverage/i, t:'Shot sizes', k:'x', f:X.shots},
  {re:/Composition, lenses/i, t:'The rule of thirds', k:'x', f:X.thirds},
  {re:/Lighting for film/i, t:'Three-point lighting', k:'x', f:X.threepoint},
  {re:/^Story structure$/i, c:/filmmaking/, t:'Three-act structure', k:'x', f:() => X.plot({film:true})},
  {re:/Scenes and story structure|What makes a story/i, t:'The plot diagram', k:'x', f:() => X.plot()},
  {re:/Screenplay format/i, t:'Anatomy of a screenplay page', k:'x', f:X.screenplay},
  {re:/Point of view and voice/i, t:'Points of view', k:'columns', cols:[['First person', ['"I"', 'close, limited to one mind']], ['Second person', ['"you"', 'rare, immersive']], ['Third limited', ['"she/he/they", one mind']], ['Third omniscient', ['"she/he/they", any mind', 'narrator knows all']]]},
  {re:/How traditional publishing works/i, t:'The traditional publishing path', k:'flow', steps:[['Finished manuscript'], ['Literary agent', 'query and sign'], ['Publisher', 'acquiring editor; advance'], ['Editing, design, production'], ['Sales and distribution', 'stores, libraries, online']]},
  {re:/Self-publishing platforms/i, t:'The self-publishing path', k:'flow', steps:[['Edit and proofread', 'hire help if you can'], ['Cover and interior'], ['ISBN and metadata'], ['Upload to platforms', 'ebook, print on demand, audio'], ['Launch and market']]},
  // AI and productivity
  {re:/What AI is and is not/i, t:'Where generative AI fits', k:'x', f:X.nested},
  {re:/How language models work/i, t:'How a language model writes', k:'flow', steps:[['Your text', 'the prompt'], ['Split into tokens', 'word pieces'], ['Predict the next token', 'probabilities learned from training data'], ['Pick one and add it'], ['Repeat', 'until done']]},
  {re:/Prompt fundamentals|Structured prompts/i, t:'Parts of a strong prompt', k:'columns', cols:[['Role and context', ['who it should act as; background']], ['Task', ['the exact job']], ['Constraints', ['length, audience, must/must-not']], ['Format', ['list, table, email…']], ['Examples', ['show one good answer']]]},
  {re:/Iterating and chaining prompts/i, t:'Iterate on a prompt', k:'cycle', items:[['Prompt'], ['Read the output'], ['Check it', 'facts, tone, fit'], ['Refine', 'add detail or examples']]},
  {re:/Research and verification|Accuracy and accountability/i, t:'Verify before you use it', k:'flow', steps:[['AI answer'], ['Find the claims', 'names, numbers, quotes'], ['Check each in a primary source'], ['Fix or remove what fails'], ['You are accountable', 'for what you publish']]},
  {re:/Managing tasks and time/i, t:'The urgent–important matrix', k:'matrix', x:['Urgent', 'Not urgent', ''], y:['Not important', 'Important', ''], q:[['Do now', 'crises, deadlines'], ['Schedule', 'planning, learning, health'], ['Delegate or limit', 'some interruptions'], ['Drop', 'time-wasters']]},
  // Black history
  {re:/Gold empires of the Sahel/i, t:'Empires of the Sahel', k:'timeline', ev:[['c. 300–1100s', 'Ghana (Wagadu): gold and salt trade'], ['c. 1235', 'Sundiata founds the Mali Empire'], ['1324', "Mansa Musa's pilgrimage to Mecca"], ['c. 1460s', 'Songhai rises under Sunni Ali'], ['1591', 'Songhai falls at Tondibi']]},
  {re:/Haitian Revolution/i, t:'The Haitian Revolution', k:'timeline', ev:[['1791', 'Uprising begins in the north (August)'], ['1793', 'Slavery abolished in Saint-Domingue'], ['1801', "Louverture's constitution"], ['1802', 'French expedition; Louverture seized'], ['1803', 'Victory at Vertières (November)'], ['1804', 'Independence of Haiti, January 1']]},
  {re:/Atlantic slave trade and the Middle Passage/i, t:'The Atlantic trade routes', k:'x', f:X.slave},
  {re:/Reconstruction and Mississippi/i, t:'Reconstruction milestones', k:'timeline', ev:[['1865', '13th Amendment ends slavery'], ['1868', '14th Amendment: citizenship, equal protection'], ['1870', '15th Amendment; Hiram Revels seated in the Senate'], ['1875', 'Blanche K. Bruce begins his Senate term'], ['1877', 'Federal troops withdrawn; Reconstruction ends']]},
  {re:/Mississippi frontlines/i, t:'Mississippi frontlines', k:'timeline', ev:[['1955', 'Emmett Till is murdered'], ['1962', 'James Meredith enters Ole Miss'], ['1963', 'Medgar Evers is assassinated'], ['1964', 'Freedom Summer; Fannie Lou Hamer speaks for the MFDP'], ['1966', '"Black Power" call in Greenwood']]},
  {re:/Great Migration/i, t:'The Great Migration', k:'timeline', ev:[['c. 1910', 'Movement out of the South grows'], ['1916–1940', 'First wave: about 1.6 million'], ['1940–1970', 'Second wave: about 5 million'], ['By 1970', 'About 6 million people had moved north and west']]},
  {re:/cradle of humanity/i, t:'Human origins in Africa', k:'timeline', ev:[['≈ 3.2 million years ago', '"Lucy" (Australopithecus afarensis), Ethiopia'], ['≈ 300,000 years ago', 'Oldest Homo sapiens fossils, Jebel Irhoud, Morocco'], ['≈ 70,000–50,000 years ago', 'Major dispersal of modern humans out of Africa']]},
  // WorkKeys
  {re:/The NCRC: Bronze/i, t:'NCRC levels', k:'pyramid', levels:[['Platinum', 'level 6 or higher on all three tests'], ['Gold', 'level 5 or higher on all three'], ['Silver', 'level 4 or higher on all three'], ['Bronze', 'level 3 or higher on all three']], note:'The three tests: Applied Math, Workplace Documents, Business Writing is separate. Graphic Literacy completes the NCRC trio.'},
  {re:/Following procedures and instructions/i, t:'Following a procedure', k:'flow', steps:[['Read every step first'], ['Note conditions', '"if", "unless", "before"'], ['Do steps in order'], ['Check the result', 'against the goal']]}
];
// fix the three-statement entry and NCRC note after declaration (kept readable above)
PICS.forEach(p => { if (p.t === 'The three financial statements') p.cols = [['Income statement (P&L)', ['revenue − expenses = net income', 'over a period']], ['Balance sheet', ['assets = liabilities + equity', 'at one moment']], ['Cash flow statement', ['operating, investing, financing', 'where cash came from and went']]]; if (p.t === 'NCRC levels') p.note = 'Based on the three NCRC tests: Applied Math, Workplace Documents and Graphic Literacy.'; });

/* ---------- Render ---------- */
const CACHE = {};
function render(p){
  const label = p.t + (p.src ? ' (' + p.src + ')' : '');
  let r = p.k === 'x' ? p.f(p) : K[p.k](p, altFor(p));
  if (typeof r === 'string') r = {w:r};
  return {t:p.t, src:p.src, note:p.note || r.note || '', w:r.w, n:r.n || '', loop:r.loop};
}
function altFor(p){ const s = x => Array.isArray(x) ? x.filter(Boolean).join(': ') : x;
  switch (p.k) {
    case 'flow': return `${p.t}. Steps in order: ${p.steps.map((x, i) => (i + 1) + ', ' + s(x)).join('; ')}.`;
    case 'cycle': return `${p.t}. A repeating cycle: ${p.items.map(s).join(', then ')}, then back to the start.`;
    case 'pyramid': return `${p.t}. Pyramid from top to bottom: ${p.levels.map(s).join('; ')}.`;
    case 'columns': return `${p.t}. ${p.cols.map(c => c[0] + ': ' + (c[1] || []).join(', ')).join('. ')}.`;
    case 'hub': return `${p.t}. ${p.center} at the center, connected to: ${p.items.map(s).join('; ')}.`;
    case 'timeline': return `${p.t}. Timeline: ${p.ev.map(x => x[0] + ', ' + x[1]).join('; ')}.`;
    case 'continuum': return `${p.t}. In order${p.left ? ' from ' + p.left.toLowerCase() + ' to ' + p.right.toLowerCase() : ''}: ${p.items.map(s).join('; ')}.`;
    case 'matrix': return `${p.t}. A two-by-two grid by ${p.x[2] || p.x.slice(0, 2).join(' or ')} and ${p.y[2] || p.y.slice(0, 2).join(' or ')}: ${p.q.map(s).join('; ')}${p.mid ? '; in the middle, ' + p.mid : ''}.`;
    case 'venn': return `${p.t}. ${p.a} only: ${p.ai.join(', ')}. ${p.b} only: ${p.bi.join(', ')}. Both: ${p.both.join(', ')}.`;
    case 'donut': return `${p.t}. ${p.data.map(d => d[0] + ' ' + d[1] + '%').join(', ')}.`;
    case 'bars': return `${p.t}. ${p.data.map(d => d[0] + ': ' + (d[2] || d[1])).join('; ')}.`;
  } return p.t; }
function picsFor(c, i){
  const l = c.lessons[i]; if (!l || l.lang === 'es') return [];
  const key = c.id + ':' + i; if (CACHE[key]) return CACHE[key];
  const out = [], seen = new Set();
  for (const p of PICS) { if (out.length >= 2) break; if (!p.re.test(l.title) || (p.c && !p.c.test(c.id)) || seen.has(p.t)) continue; seen.add(p.t); try { out.push(render(p)); } catch (err) { console.warn('picture', p.t, err); } }
  return (CACHE[key] = out);
}
// Concept map for every lesson: the lesson's own key terms around its title
function conceptMap(c, i){
  const l = c.lessons[i]; if (!l || !(l.terms || []).length) return null; const es = l.lang === 'es';
  const items = l.terms.slice(0, 8).map(t => [String(t.t).replace(/\s*\([^)]*\)\s*$/, '').slice(0, 44)]), title = String(l.title).replace(/:.*$/, '').slice(0, 48);
  const r = K.hub({center:title, items}, '');
  const lab = (es ? 'Mapa de ideas clave: ' : 'Key ideas map: ') + title + (es ? ' se conecta con ' : ' connects to ') + items.map(x => x[0]).join(', ') + '.';
  const fix = s => s.replace(/aria-label="[^"]*"/, `aria-label="${e(lab)}"`);
  return {t:es ? 'Mapa de ideas clave' : 'Key ideas map', note:es ? 'Los términos clave de esta lección. Lee lo que significa cada uno en "Key terms".' : 'The key terms in this lesson. Read what each one means under "Key terms" below.', w:fix(r.w), n:fix(r.n), map:true};
}
const figHTML = (p, k) => `<figure class="pic${p.map ? ' pic-map' : ''} noprint-no" data-pic="${k}"><div class="pic-head"><span class="pic-ico" aria-hidden="true">${ico(p.map ? 'brain' : 'picture')}</span><b>${e(p.t)}</b><button class="btn sm ghost pic-zoom" data-act="picZoom" aria-label="Enlarge picture: ${e(p.t)}">${ico('expand')}<span>Enlarge</span></button></div>
  <div class="pic-art${p.n ? ' has-n' : ''}"><div class="pw">${p.w}</div>${p.n ? `<div class="pn">${p.n}</div>` : ''}</div>
  <figcaption class="small muted">${p.note ? e(p.note) + ' ' : ''}${p.src ? 'Source: ' + e(p.src) + '. ' : ''}${p.loop ? 'The steps repeat as a cycle. ' : ''}${p.map ? '' : 'Original McLearn diagram.'}</figcaption></figure>`;

Object.assign(I, {
  picture:'<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="2"/><path d="m21 16-5-5-9 9"/>',
  expand:'<path d="M15 3h6v6M9 21H3v-6M21 3l-7 7M3 21l7-7"/>',
  teach:'<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 3 9 3 12 0v-5"/>',
  show:'<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
  key:'<circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M17 6l3 3M15 8l2 2"/>',
  pencil:'<path d="M4 20l4-1 11-11-3-3L5 16z"/><path d="M14 6l3 3"/>',
  quiz:'<circle cx="12" cy="12" r="9"/><path d="M9.5 9a2.5 2.5 0 1 1 3.5 2.3c-.7.3-1 .9-1 1.7M12 17h.01"/>',
  apply:'<path d="M14 7l3-3 3 3-3 3"/><path d="M17 4v7a4 4 0 0 1-4 4H4"/><path d="M7 12l-3 3 3 3"/>',
  links:'<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
  deeper:'<path d="M12 3v14M6 11l6 6 6-6"/><path d="M5 21h14"/>',
  video:'<rect x="3" y="5" width="18" height="14" rx="3"/><path d="M10 9l5 3-5 3z" fill="currentColor"/>'
});
// Icons for the lesson's own section headings
const HEAD_ICO = [[/^(Show me|Muéstrame)/i, 'show'], [/^(Go deeper|Profundiza)/i, 'deeper'], [/^(Key terms|Términos clave)/i, 'key'], [/^(Practice exercises|Ejercicios)/i, 'pencil'], [/^(Quick check|Comprobación)/i, 'quiz'], [/^(Apply it|Aplícalo)/i, 'apply'], [/^(Sources|Fuentes)/i, 'links'], [/^(My notes|Mis notas)/i, 'pencil'], [/^(Watch|Mira)/i, 'video'], [/^(Study aids|Ayudas)/i, 'book']];
window.lessonPictures = (c, i) => { const a = picsFor(c, i).slice(), m = conceptMap(c, i); if (m) a.push(m); return a; };

AFTER.push(() => {
  const m = location.hash.match(/^#lesson-(.+)-(\d+)$/), art = document.querySelector('#main article.reading'); if (!m || !art) return;
  art.querySelectorAll('h2:not(.sr)').forEach(h => { if (h.querySelector('.h-ico')) return; const hit = HEAD_ICO.find(([re]) => re.test(h.textContent.trim())); if (hit) h.insertAdjacentHTML('afterbegin', `<span class="h-ico" aria-hidden="true">${ico(hit[1])}</span>`); });
  if (art.querySelector('figure.pic')) return;
  const c = bySlug(m[1]), i = +m[2]; if (!c || !c.lessons[i]) return;
  const pics = picsFor(c, i), teach = art.querySelector('h2.sr');
  if (pics.length && teach) { let n = teach, ps = 0; while (n.nextElementSibling && ps < 2 && /^(P|UL|OL)$/.test(n.nextElementSibling.tagName)) { n = n.nextElementSibling; ps++; } n.insertAdjacentHTML('afterend', pics.map((p, k) => figHTML(p, k)).join('')); }
  const cm = conceptMap(c, i); if (cm) { const kt = [...art.querySelectorAll('section > h2')].find(h => /Key terms|Términos clave/i.test(h.textContent)); (kt ? kt.parentElement : art.querySelector('.lessonnav, .row:last-of-type') || art).insertAdjacentHTML(kt ? 'beforebegin' : 'beforeend', figHTML(cm, 'map')); }
});
Object.assign(A, {
  picZoom(b){ const f = b.closest('figure.pic'), art = f.querySelector('.pw svg').outerHTML, t = f.querySelector('.pic-head b').textContent, d = document.createElement('dialog'); d.className = 'pic-dlg';
    d.innerHTML = `<div class="pic-dlg-bar"><b>${e(t)}</b><button class="btn sm" data-close>Close</button></div><div class="pic-dlg-art">${art}</div><p class="small muted">${f.querySelector('figcaption').innerHTML}</p>`;
    document.body.appendChild(d); d.addEventListener('close', () => { d.remove(); b.focus(); }); d.addEventListener('click', ev => { if (ev.target === d || ev.target.hasAttribute('data-close')) d.close(); }); d.showModal(); d.querySelector('[data-close]').focus(); }
});
window.PICTURE_COUNT = () => PICS.length;
window.pictureGallery = () => PICS.map(p => { try { return figHTML(render(p), 'g'); } catch (err) { return '<p>ERROR ' + e(p.t) + ': ' + e(err.message) + '</p>'; } }).join('');   // used by tests/run25-pictures.js
})();
