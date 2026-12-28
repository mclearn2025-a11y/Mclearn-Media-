/* ===================== Teaching pictures (px.js) =====================
   Shows a real photo, a 3-D model that turns, or a moving picture where the lessons used to show a flat emoji.
   PX_MAP (px-data.js) says which pictures exist. px(e, form) draws one; pxSet(e) shows every kind side by side.
   Pictures are sheets of frames in learn/pics/, stepped by CSS, so a video can stop on any exact moment.
   The emoji stays in the page as text for copying and as the backup when a picture cannot load.
   With "reduce motion" on, and in print, the first frame is shown still. */
const PX_BASE = (typeof window !== 'undefined' && window.PX_ROOT) || 'pics/';
const PX_RE = /(?:[\u{1F1E6}-\u{1F1FF}]{2}|[\u{1F300}-\u{1FAFF}\u2600-\u27BF\u2B50\u2B55\u2B06\u2B07\u27A1\u23E9-\u23FA\u231A\u231B][\uFE0F\u{1F3FB}-\u{1F3FF}]*(?:\u200D[\u{1F300}-\u{1FAFF}\u2600-\u27BF]\uFE0F?)*)/gu;
const PX_SKIP = new Set(['⏸', '⏮', '⏭', '▶', '▶️', '✓', '✗', '✕', '☐', '⚑', '☰']);
const pxOf = e => PX_SKIP.has(e) ? null : PX_MAP[e] || PX_MAP[e + '\uFE0F'] || PX_MAP[e.replace(/\uFE0F/g, '')] || null;
/* form: '3' turning model, 'm' moving picture, 's' small still icon. Falls to the next best when one is missing. */
function pxKind(e, form){ const p = pxOf(e); if (!p) return ''; const [m, n, , d] = p; return form === '3' ? (d ? '3' : m ? 'm' : '') : form === 's' ? (m ? 's' : '3') : form === 'a' ? (d && (n < 2 || e.codePointAt(0) % 2) ? '3' : m ? 'm' : '3') : m ? 'm' : '3'; }
function px(e, form, at){
  const k = pxKind(e, form || 'm'); if (!k) return at ? '' : e; const [m, n, t, d] = pxOf(e), S = k === '3' ? 208 : k === 's' ? 96 : n > 1 ? 152 : 256, sheet = k === '3' || (k === 'm' && n > 1);
  const src = PX_BASE + (k === '3' ? `3d/${d}` : `${k}/${m}`) + '.webp', w = sheet ? S * 8 : S, h = k === '3' ? S * 5 : sheet ? S * 3 : S;
  return `<svg class="px px-${sheet ? k : k === 's' ? 's' : 'b'}" ${at ? `x="${at[0]}" y="${at[1]}" width="${at[2]}" height="${at[2]}"` : ''} viewBox="0 0 ${S} ${S}" data-e="${e}" aria-hidden="true" focusable="false"${sheet && k === 'm' ? ` style="--pt:${Math.max(1.2, t)}s"` : ''}><g class="px-r"><image class="px-c" href="${src}" width="${w}" height="${h}"/></g></svg>`;
}
/* For drawings: puts the picture where text of size z, centered on x with its foot at y, used to go. */
const pxAt = (x, y, e, z, form) => { const f = form || 'a', s = z * (pxKind(e, f) === '3' ? 1.5 : 1.24), r = px(e, f, [+(x - s / 2).toFixed(1), +(y - z * .36 - s / 2).toFixed(1), +s.toFixed(1)]); return r && `<g class="vz-emo">${r}</g>`; };
/* A sheet of frames is much wider than the picture it shows, so things that pop or grow need to be told where the middle is. */
const pxPivot = h => { const m = /<svg class="px[^>]*? x="([-\d.]+)" y="([-\d.]+)" width="([\d.]+)"/.exec(h); return m ? `<g style="transform-box:view-box;transform-origin:${+m[1] + m[3] / 2}px ${+m[2] + m[3] / 2}px">${h}</g>` : h; };
function pxSet(e, name){
  const p = pxOf(e); if (!p) return e; const [m, n, , d, ph] = p, L = [];
  if (ph) L.push(['Photo', `<img src="${PX_BASE}photo/${ph}.jpg" alt="" decoding="async">`]);
  const cl = typeof PX_CLIPS === 'object' && PX_CLIPS.emoji[e] || PX_CLIPS.emoji[e.replace(/\uFE0F/g, '')], still = typeof matchMedia === 'function' && matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (cl && !window.PX_NOCLIP) L.push(['Real video', `<video data-clip muted loop playsinline ${still ? 'controls preload="none"' : 'autoplay'} poster="${PX_BASE}../clips/${cl}.jpg" src="${PX_BASE}../clips/${cl}.mp4"></video>`]);
  if (d) L.push(['3-D model', px(e, '3')]); if (m) L.push([n > 1 ? 'Moving' : 'Picture', px(e, 'm')]);
  return `<span class="px-set" role="img" aria-label="${name ? String(name).replace(/["<>&]/g, '') : 'Picture'}, shown ${L.length} way${L.length > 1 ? 's' : ''}">${L.map(x => `<span class="px-tile">${x[1]}<span class="px-lab">${x[0]}</span></span>`).join('')}</span>`;
}
const PX_CSS = `.px{width:1.24em;height:1.24em;vertical-align:-.27em;overflow:hidden;display:inline-block}svg .px{display:inline}.pxw .px-3{width:1.5em;height:1.5em;margin:-.13em;vertical-align:-.27em}.px-t{font-size:0}.pxw{display:inline-block;white-space:nowrap}
.px-3 .px-r{animation:pxr3 6s steps(5) 1}.px-3 .px-c{animation:pxc3 1.2s steps(8) 5}.px-m .px-r{animation:pxrm var(--pt) steps(3) 2}.px-m .px-c{animation:pxcm calc(var(--pt)/3) steps(8) 6}
.px-b .px-r{transform-origin:128px 230px;animation:pxb 2.4s ease-in-out 2}
.px-go .px-3 .px-r,.px-go .px-3 .px-c,.px-go .px-m .px-r,.px-go .px-m .px-c,.px-go .px-b .px-r{animation-iteration-count:infinite}
.viz .vz:not(.on) .px-r,.viz .vz:not(.on) .px-c{animation:none}
@keyframes pxc3{to{transform:translateX(-1664px)}}@keyframes pxr3{to{transform:translateY(-1040px)}}@keyframes pxcm{to{transform:translateX(-1216px)}}@keyframes pxrm{to{transform:translateY(-456px)}}
@keyframes pxb{0%,100%{transform:rotate(-5deg)}50%{transform:rotate(5deg) scale(1.04)}}
.px-wide{display:block;white-space:normal}.px-set{display:flex;gap:clamp(8px,2vw,16px);justify-content:center;flex-wrap:nowrap;max-width:100%;font-size:1rem;line-height:1.2}
.px-tile{display:flex;flex-direction:column;align-items:center;justify-content:flex-end;background:#fffdf7;border:3px solid #14304a;border-radius:14px;padding:6px 6px 4px;box-sizing:border-box;flex:0 1 168px;min-width:0;color:#14304a}
.k12v-stage:has(.px-set){aspect-ratio:auto;max-height:none;height:auto;min-height:200px}.k12v-emo:has(.px-set){animation:none}.k12v-stage:has(.px-set) .k12v-bigplay{top:auto;bottom:8px}
@media(max-width:560px){.k12-pic .k12-gap{display:block;width:auto;height:6px}}
.px-tile .px{width:100%;height:auto;aspect-ratio:1}.px-set:has(.px-tile:nth-child(4)){flex-wrap:wrap}.px-set:has(.px-tile:nth-child(4)) .px-tile{flex-basis:clamp(84px,22%,150px)}@media(max-width:560px){.px-set:has(.px-tile:nth-child(4)) .px-tile{flex-basis:38%}}
.px-tile img,.px-tile video{width:100%;aspect-ratio:1;object-fit:cover;border-radius:8px;display:block}.px-lab{font-size:clamp(.68rem,2.6vw,.8rem);line-height:1.15;min-height:1.15em;font-weight:700;margin-top:3px}
@media (prefers-reduced-motion:reduce){.px .px-r,.px .px-c{animation:none!important}}@media print{.px .px-r,.px .px-c{animation:none!important}}`;
/* Changes emoji in page text into pictures as the page is drawn. Lesson areas get moving ones, menus get small still ones. */
const PX_NO = 'svg,script,style,textarea,input,select,option,title,noscript,code,pre,[contenteditable],[data-nopx],.pxw,.px-set';
const PX_TEACH = '.k12v-stage,.k12-pic,.k12-q,.viz,.board,.tg-q,.kw-q,.kw-room,[data-px]';
function pxText(node){
  const s = node.nodeValue; PX_RE.lastIndex = 0; if (!s || !PX_RE.test(s)) return; const p = node.parentElement; if (!p || p.closest(PX_NO)) return;
  PX_RE.lastIndex = 0; let m, i = 0, hit = 0; const box = document.createElement('template'); let h = ''; const esc1 = t => t.replace(/[&<>]/g, c => ({'&':'&amp;', '<':'&lt;', '>':'&gt;'}[c]));
  const big = p.closest('.k12v-word .k12v-emo,.k12-pic.big'), form = p.closest('.k12-em,.k12-pic') ? '3' : p.closest(PX_TEACH) ? 'a' : 's';
  while ((m = PX_RE.exec(s))) { const e = m[0]; if (!pxOf(e)) continue; hit = 1; h += esc1(s.slice(i, m.index)) + (big ? `<span class="pxw px-wide">${pxSet(e, big.getAttribute('aria-label') || '')}</span>` : `<span class="pxw">${px(e, form)}<span class="px-t">${e}</span></span>`); i = m.index + e.length; }
  if (!hit) return; box.innerHTML = h + esc1(s.slice(i)); node.replaceWith(box.content);
}
function pxScan(root){ if (root.nodeType === 3) return pxText(root); if (root.nodeType !== 1 || root.closest(PX_NO)) return; const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT), L = []; while (w.nextNode()) L.push(w.currentNode); L.forEach(pxText); }
function pxStart(){
  const st = document.createElement('style'); st.textContent = PX_CSS; document.head.append(st); pxScan(document.body);
  new MutationObserver(R => R.forEach(r => r.type === 'characterData' ? pxText(r.target) : r.addedNodes.forEach(n => n.isConnected && pxScan(n)))).observe(document.body, {childList:true, subtree:true, characterData:true});
  /* A picture that cannot load (offline, not saved yet) turns back into the emoji. */
  document.addEventListener('error', ev => { const t = ev.target; if (!t || !t.closest) return; const tile = t.closest('.px-tile'); if (tile) { const set = tile.closest('.px-set'), e = (set.querySelector('.px') || {dataset:{}}).dataset.e; tile.remove(); if (!set.children.length && e) { set.dataset.nopx = ''; set.textContent = e; set.style.fontSize = '3rem'; } return; }
    const s = t.closest('.px'); if (!s) return; const e = s.dataset.e, w = s.closest('.pxw'); if (w) { w.dataset.nopx = ''; w.textContent = e; return; }
    const b = s.viewBox.baseVal, x = s.x.baseVal.value, y = s.y.baseVal.value, z = s.width.baseVal.value, n = document.createElementNS('http://www.w3.org/2000/svg', 'text'); n.setAttribute('x', x + z / 2); n.setAttribute('y', y + z * .79); n.setAttribute('font-size', z / 1.24); n.setAttribute('text-anchor', 'middle'); n.textContent = e; s.replaceWith(n); }, true);
}
if (typeof document !== 'undefined' && typeof MutationObserver === 'function') { if (document.body) pxStart(); else document.addEventListener('DOMContentLoaded', pxStart); }
