/* ===================== Charts inside passages (Graphic Literacy and any course) =====================
   A passage block that starts with "%chart bar", "%chart line" or "%chart pie" is drawn as an SVG chart.
   Lines after the first:  title: ...   y: axis label   series: A, B   then one data row per line, "Label: 12, 15".
   Every chart also carries the same numbers as a hidden table for screen readers. Course authors edit the
   numbers as plain text in the bank files, so a chart is as easy to update as a table. */
const CHART_COLORS = ['#2f6fb3', '#d9822b', '#3a9a5b', '#8a5cc2'];
const CHART_DASH = ['', '6 4', '2 3', '10 3 2 3'];
function chartSvg(block){
  const lines = block.trim().split('\n').map(x => x.trim()).filter(Boolean), type = (lines[0].split(/\s+/)[1] || 'bar').toLowerCase();
  let title = '', yl = '', series = [];
  const rows = [];
  lines.slice(1).forEach(l => { const m = l.match(/^(title|y|series):\s*(.*)$/i);
    if (m) { const k = m[1].toLowerCase(); if (k === 'title') title = m[2]; else if (k === 'y') yl = m[2]; else series = m[2].split(',').map(s => s.trim()); return; }
    const i = l.lastIndexOf(':'); if (i < 0) return;
    rows.push({label:l.slice(0, i).trim(), v:l.slice(i + 1).split(',').map(s => parseFloat(s.replace(/[^\d.\-]/g, '')) || 0)}); });
  if (!rows.length) return `<p>${esc(block)}</p>`;
  const ns = Math.max(...rows.map(r => r.v.length)); if (!series.length) series = ns > 1 ? [...Array(ns)].map((_, k) => 'Series ' + (k + 1)) : [];
  const fmt = n => (Math.round(n * 100) / 100).toLocaleString('en-US');
  const table = `<table class="sr"><caption>${esc(title)}${yl ? ' (' + esc(yl) + ')' : ''}</caption><tr><th>Item</th>${(series.length ? series : ['Value']).map(s => `<th>${esc(s)}</th>`).join('')}</tr>${rows.map(r => `<tr><td>${esc(r.label)}</td>${r.v.map(v => `<td>${fmt(v)}</td>`).join('')}</tr>`).join('')}</table>`;
  const legend = series.length > 1 ? `<div class="chartkey">${series.map((s, k) => `<span><i style="background:${CHART_COLORS[k % 4]}"></i>${esc(s)}</span>`).join('')}</div>` : '';
  let svg = '';
  if (type === 'pie') {
    const tot = rows.reduce((n, r) => n + r.v[0], 0) || 1; let a0 = -Math.PI / 2;
    const cx = 120, cy = 120, R = 100, parts = rows.map((r, k) => { const a1 = a0 + 2 * Math.PI * r.v[0] / tot, big = a1 - a0 > Math.PI ? 1 : 0;
      const p = `M${cx},${cy} L${(cx + R * Math.cos(a0)).toFixed(1)},${(cy + R * Math.sin(a0)).toFixed(1)} A${R},${R} 0 ${big} 1 ${(cx + R * Math.cos(a1)).toFixed(1)},${(cy + R * Math.sin(a1)).toFixed(1)} Z`;
      a0 = a1; return `<path d="${p}" fill="${CHART_COLORS[k % 4]}" fill-opacity="${1 - Math.floor(k / 4) * .35}" stroke="var(--paper,#fff)" stroke-width="2"/>`; });
    const key = rows.map((r, k) => `<g transform="translate(260,${30 + k * 26})"><rect width="14" height="14" fill="${CHART_COLORS[k % 4]}" fill-opacity="${1 - Math.floor(k / 4) * .35}"/><text x="20" y="12">${esc(r.label)}: ${fmt(r.v[0])}${/%/.test(yl) ? '%' : ''}</text></g>`).join('');
    svg = `<svg viewBox="0 0 560 ${Math.max(250, 40 + rows.length * 26)}" class="chart" aria-hidden="true">${parts.join('')}${key}</svg>`;
  } else {
    const W = 560, H = 300, L = 56, B = 52, T = 14, Rr = 12, max0 = Math.max(...rows.flatMap(r => r.v), 0), min0 = Math.min(...rows.flatMap(r => r.v), 0);
    const step = (() => { const raw = (max0 - min0) / 5 || 1, p = Math.pow(10, Math.floor(Math.log10(raw))); return [1, 2, 2.5, 5, 10].map(m => m * p).find(s => s >= raw); })();
    const lo = Math.floor(min0 / step) * step, hi = Math.ceil(max0 / step) * step || step, y = v => T + (H - T - B) * (1 - (v - lo) / (hi - lo));
    const pw = W - L - Rr, bw = pw / rows.length;
    let g = '';
    for (let v = lo; v <= hi + 1e-9; v += step) g += `<line x1="${L}" x2="${W - Rr}" y1="${y(v).toFixed(1)}" y2="${y(v).toFixed(1)}" class="grid"/><text x="${L - 6}" y="${(y(v) + 4).toFixed(1)}" text-anchor="end">${fmt(v)}</text>`;
    const xl = rows.map((r, k) => `<text x="${(L + bw * (k + .5)).toFixed(1)}" y="${H - B + 18}" text-anchor="middle">${esc(r.label)}</text>`).join('');
    let marks = '';
    if (type === 'line') {
      for (let s = 0; s < ns; s++) { const pts = rows.map((r, k) => [L + bw * (k + .5), y(r.v[s] || 0)]);
        marks += `<polyline points="${pts.map(p => p.map(n => n.toFixed(1)).join(',')).join(' ')}" fill="none" stroke="${CHART_COLORS[s % 4]}" stroke-width="3" stroke-dasharray="${CHART_DASH[s % 4]}"/>` + pts.map(p => `<circle cx="${p[0].toFixed(1)}" cy="${p[1].toFixed(1)}" r="4" fill="${CHART_COLORS[s % 4]}"/>`).join(''); }
    } else {
      const gw = bw * .72, one = gw / ns;
      rows.forEach((r, k) => r.v.forEach((v, s) => { const x = L + bw * k + (bw - gw) / 2 + one * s, y0 = y(Math.max(0, lo)), y1 = y(v);
        marks += `<rect x="${x.toFixed(1)}" y="${Math.min(y0, y1).toFixed(1)}" width="${(one - 2).toFixed(1)}" height="${Math.abs(y0 - y1).toFixed(1)}" fill="${CHART_COLORS[s % 4]}"/>`; }));
    }
    svg = `<svg viewBox="0 0 ${W} ${H}" class="chart" aria-hidden="true">${g}<line x1="${L}" x2="${W - Rr}" y1="${y(Math.max(0, lo)).toFixed(1)}" y2="${y(Math.max(0, lo)).toFixed(1)}" class="axis"/>${marks}${xl}${yl ? `<text x="14" y="${(H - B) / 2}" transform="rotate(-90 14 ${(H - B) / 2})" text-anchor="middle" class="yl">${esc(yl)}</text>` : ''}</svg>`;
  }
  return `<figure class="chartbox" role="img" aria-label="${esc((type === 'pie' ? 'Pie chart' : type === 'line' ? 'Line graph' : 'Bar graph') + ': ' + title + '. The data table follows.')}">${title ? `<figcaption>${esc(title)}</figcaption>` : ''}${legend}${svg}${table}</figure>`;
}
(() => { const st = document.createElement('style'); st.textContent = `.chartbox{margin:.4em 0 1em;font-family:var(--sans,inherit)}.chartbox figcaption{font-weight:700;font-size:.95rem;margin-bottom:4px}
.chart{width:100%;max-width:620px;height:auto;display:block}.chart text{font-size:12px;fill:currentColor}.chart .grid{stroke:var(--line,#ccc);stroke-width:1}.chart .axis{stroke:currentColor;stroke-width:1.5}.chart .yl{font-weight:600}
.chartkey{display:flex;flex-wrap:wrap;gap:12px;font-size:.85rem;margin:2px 0 4px}.chartkey i{display:inline-block;width:12px;height:12px;margin-right:5px;vertical-align:-1px}`; document.head.appendChild(st); })();
