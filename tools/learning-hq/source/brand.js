/* ===== McLEARN BRAND LAYER: course covers (brand.js, with brand.css) =====
   Keeps every course's own illustration and code chip, but paints the background in one brand family per school
   (terracotta, slate, deep teal, wine, sage, ochre on charcoal) instead of 24 unrelated gradients.
   To change a school's cover colors, edit BRAND_COVERS. Built in last, after structure.js. */
const BRAND_COVERS = {
  education: [['#2b1810', '#b4532a'], ['#24160f', '#8f3d1d'], ['#2e1b12', '#c2683f']],
  prep: [['#18202b', '#4d6a8a'], ['#141c26', '#3d5f8a']],
  business: [['#10282a', '#2f7a72'], ['#0f2326', '#1f6a6a']],
  arts: [['#25141d', '#8a3e5c'], ['#21121a', '#a0496b']],
  humanities: [['#1a2219', '#5b7a4a'], ['#182019', '#3f6b4f']],
  family: [['#2a1f0f', '#a2742a'], ['#271c0d', '#8a6110']],
};
if (typeof cover === 'function' && typeof schoolOf === 'function') {
  const _brandCover = cover;
  cover = function (c, size) {
    let html = _brandCover(c, size);
    try {
      const s = schoolOf(c), set = BRAND_COVERS[s && s.id];
      if (set) {
        const k = set[hashN(c.id) % set.length];
        html = html.replace(/--c1:[^;]+;--c2:[^"]+"/, `--c1:${k[0]};--c2:${k[1]}"`);
      }
    } catch (e) { /* keep the original cover */ }
    return html;
  };
}
