/* ===================== Visual layer (art.js) =====================
   Original McLearn Media artwork: course covers, the dashboard picture, progress rings,
   readiness gauge, mastery charts and stat icons. Everything is hand-made SVG and CSS:
   no images to download, no outside services, works offline. Styles: source/premium.css.
   To give a new course its own cover, add an entry to COVERS keyed by the course id;
   courses without one get a cover generated from their division and title. */

Object.assign(I, {
  book:'<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 21a2 2 0 0 1 2-2h13v2"/><path d="M8 7h7"/>',
  clock:'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
  target:'<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.2" fill="currentColor"/>',
  flag:'<path d="M5 21V4"/><path d="M5 4h11l-2 4 2 4H5"/>',
  flame:'<path d="M12 3c1 3 5 5 5 10a5 5 0 0 1-10 0c0-2 1-3.5 2-4.5 0 1.5 1 2.5 2 2.5-1-3 0-6 1-8z"/>',
  check:'<circle cx="12" cy="12" r="9"/><path d="m8 12 3 3 5-6"/>',
  spark:'<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M6 18l2.5-2.5M15.5 8.5 18 6"/>',
  trophy:'<path d="M8 4h8v5a4 4 0 0 1-8 0z"/><path d="M8 6H5a3 3 0 0 0 3 4M16 6h3a3 3 0 0 1-3 4M12 13v4M8 21h8M9 17h6"/>',
  brain:'<path d="M9 4a3 3 0 0 0-3 3 3 3 0 0 0-2 5 3 3 0 0 0 2 5 3 3 0 0 0 3 3h1V4z"/><path d="M15 4a3 3 0 0 1 3 3 3 3 0 0 1 2 5 3 3 0 0 1-2 5 3 3 0 0 1-3 3h-1V4z"/>',
  sun:'<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>'
});

/* ---------- Course covers ---------- */
const W = 'fill="#fff"', WS = 'fill="none" stroke="#fff" stroke-linecap="round" stroke-linejoin="round"';
const COVERS = {
  small_biz_money:{c:["#1d2b4a", "#3a5a9a"], a:"#7fd1ae", code:'McLearn Financial Literacy', art:a => `
    <g ${WS} stroke-width="5" opacity=".85"><path d="M70 186V104l50-34 50 34v82z"/><rect x="104" y="140" width="32" height="46" rx="3"/></g>
    <g ${W} opacity=".9"><circle cx="120" cy="108" r="10" fill="${a}"/></g>
    <g ${WS} stroke-width="4" opacity=".7"><path d="M220 186h150"/><path d="M236 166l36-30 30 20 52-52"/><path d="M336 104h18v18"/></g>
    <g ${W} opacity=".25"><rect x="236" y="150" width="20" height="36"/><rect x="276" y="138" width="20" height="48"/><rect x="316" y="120" width="20" height="66"/></g>`},
  taxes101:{c:["#3b2a10", "#9a6b1f"], a:"#f5c451", code:'McLearn Financial Literacy', art:a => `
    <g ${WS} stroke-width="5" opacity=".85"><rect x="70" y="64" width="96" height="122" rx="8"/><path d="M88 92h60M88 112h60M88 132h40"/></g>
    <g ${W} opacity=".9"><circle cx="150" cy="160" r="10" fill="${a}"/></g>
    <g ${WS} stroke-width="4" opacity=".7"><path d="M220 170h150"/><rect x="236" y="96" width="110" height="60" rx="8"/><path d="M252 116h20M252 134h44"/></g>
    <g ${W} opacity=".25"><circle cx="318" cy="124" r="16"/></g>`},
  investing_basics:{c:["#0f3b2a", "#2e8b57"], a:"#f5c451", code:'McLearn Financial Literacy', art:a => `
    <g ${WS} stroke-width="5" opacity=".85"><path d="M56 170h132"/><path d="M70 170v-30M100 170v-48M130 170v-66M160 170v-90"/></g>
    <g ${W} opacity=".9"><circle cx="160" cy="76" r="8" fill="${a}"/></g>
    <g ${WS} stroke-width="4" opacity=".7"><path d="M220 160c30 -6 50 -30 70 -40s40 -30 70 -60"/><path d="M340 58l20 2 -2 20"/></g>
    <g ${W} opacity=".25"><circle cx="260" cy="150" r="10"/><circle cx="300" cy="118" r="14"/><circle cx="344" cy="86" r="18"/></g>`},
  college_pay:{c:["#123f3a", "#1f7a6b"], a:"#f5c451", code:'McLearn Financial Literacy', art:a => `
    <g ${WS} stroke-width="5" opacity=".85"><path d="M60 104l62 -30 62 30 -62 30z"/><path d="M88 118v26c20 14 48 14 68 0v-26"/><path d="M184 104v34"/></g>
    <g ${W} opacity=".9"><circle cx="184" cy="142" r="6" fill="${a}"/></g>
    <g ${WS} stroke-width="4" opacity=".7"><path d="M220 170h150"/><path d="M236 150c20 -40 60 -60 110 -64"/><path d="M332 80l16 6 -10 14"/></g>
    <g ${W} opacity=".25"><circle cx="250" cy="150" r="14"/><circle cx="290" cy="130" r="14"/><circle cx="330" cy="112" r="14"/></g>`},
  credit_debt:{c:["#2b1d4c", "#5a3f9a"], a:"#f5c451", code:'McLearn Financial Literacy', art:a => `
    <g ${WS} stroke-width="5" opacity=".85"><rect x="52" y="78" width="120" height="78" rx="10"/><path d="M52 100h120"/></g>
    <g ${W} opacity=".9"><rect x="66" y="120" width="34" height="20" rx="4" fill="${a}"/></g>
    <g ${WS} stroke-width="4" opacity=".7"><path d="M210 170h160"/><path d="M222 92l40 22 34 -6 62 56"/><path d="M340 164h20v-20"/></g>
    <g ${W} opacity=".25"><rect x="228" y="110" width="20" height="60" rx="4"/><rect x="268" y="126" width="20" height="44" rx="4"/><rect x="308" y="144" width="20" height="26" rx="4"/></g>`},
  financial_literacy:{c:["#123a2e", "#2a7a5e"], a:"#f5c451", code:'McLearn Financial Literacy', art:a => `
    <g ${WS} stroke-width="5" opacity=".85"><path d="M110 58l52 20v36c0 34-24 56-52 68-28-12-52-34-52-68V78z"/></g>
    <g ${W} opacity=".9"><circle cx="110" cy="116" r="24" fill="${a}"/></g>
    <g ${WS} stroke-width="4" opacity=".7"><path d="M210 170h160"/><path d="M222 152l38-26 34 14 64-58"/><path d="M336 82h22v22"/></g>
    <g ${W} opacity=".25"><rect x="228" y="138" width="20" height="32" rx="4"/><rect x="268" y="120" width="20" height="50" rx="4"/><rect x="308" y="102" width="20" height="68" rx="4"/></g>`},
  money_basics:{c:["#0f3d4c", "#1d7a8c"], a:"#f5c451", code:'McLearn Financial Literacy', art:a => `
    <g opacity=".9">${[0,1,2,3].map(i => `<ellipse cx="110" cy="${160 - i * 16}" rx="46" ry="12" fill="${a}"/><path d="M64 ${160 - i * 16}v8c0 7 21 12 46 12s46-5 46-12v-8" fill="${a}" opacity=".75"/>`).join('')}</g>
    <g ${WS} stroke-width="4" opacity=".7"><path d="M200 170h170"/><path d="M215 150l40-30 35 18 60-62"/><path d="M330 76h20v20"/></g>
    <g ${W} opacity=".25"><rect x="220" y="130" width="22" height="40" rx="4"/><rect x="262" y="112" width="22" height="58" rx="4"/><rect x="304" y="96" width="22" height="74" rx="4"/></g>`},
  praxis5358:{c:['#2a2466','#6b4fd8'], a:'#ffd36e', code:'Praxis 5358', art:a => `
    <g ${WS} stroke-width="2" opacity=".55"><path d="M70 150 120 96 178 120 236 62 300 86 350 40"/></g>
    ${[[70,150,5],[120,96,6],[178,120,5],[236,62,7],[300,86,5],[350,40,9]].map(([x,y,r]) => `<circle cx="${x}" cy="${y}" r="${r}" ${W}/>`).join('')}
    <path d="M350 18l5 15 16 1-12 10 4 16-13-9-13 9 4-16-12-10 16-1z" fill="${a}"/>
    ${[[40,40],[96,30],[150,52],[208,26],[270,150],[330,140],[380,110],[30,110]].map(([x,y]) => `<circle cx="${x}" cy="${y}" r="1.8" ${W} opacity=".7"/>`).join('')}`},
  praxis5412:{c:['#0d3b4f','#1f8a8a'], a:'#ffcf73', code:'Praxis 5412', art:a => `
    <path d="M150 170V96l60-36 60 36v74z" ${W} opacity=".16"/><path d="M150 96l60-36 60 36" ${WS} stroke-width="3" opacity=".7"/>
    <g ${W} opacity=".5">${[0,1,2].map(i => `<rect x="${166 + i * 30}" y="108" width="16" height="22" rx="3"/>`).join('')}<rect x="196" y="140" width="28" height="30" rx="14"/></g>
    <g transform="translate(318 66)"><circle r="34" ${WS} stroke-width="2.5" opacity=".7"/><path d="M0-26 8 0 0 26-8 0z" fill="${a}"/><path d="M0 26-8 0" fill="#fff" opacity=".5"/>
    <path d="M-26 0h-6M32 0h-6M0-32v6" ${WS} stroke-width="2.5" opacity=".7"/></g>
    <path d="M210 60V30h26l-7 7 7 7h-26" fill="${a}"/>`},
  praxis5362:{c:['#9c2f2a','#f08a4b'], a:'#ffe08a', code:'Praxis 5362', art:a => `
    <path d="M110 40h120a18 18 0 0 1 18 18v44a18 18 0 0 1-18 18h-70l-30 26v-26h-20a18 18 0 0 1-18-18V58a18 18 0 0 1 18-18z" ${W} opacity=".22"/>
    <path d="M220 86h110a16 16 0 0 1 16 16v38a16 16 0 0 1-16 16h-12v22l-26-22h-72a16 16 0 0 1-16-16v-38a16 16 0 0 1 16-16z" fill="${a}" opacity=".9"/>
    <text x="150" y="94" font-family="Georgia,serif" font-size="38" ${W}>Aa</text>
    <text x="246" y="136" font-family="Georgia,serif" font-size="30" fill="#7a2620">¡Hola!</text>
    <g ${W} opacity=".55"><circle cx="60" cy="150" r="5"/><circle cx="78" cy="150" r="5"/><circle cx="96" cy="150" r="5"/></g>`},
  praxis5355:{c:['#164a3c','#3f9b78'], a:'#ffd88a', code:'Praxis 5355', art:a => `
    <g ${WS} stroke-width="3" opacity=".75"><circle cx="150" cy="92" r="40"/><circle cx="200" cy="92" r="40"/><circle cx="175" cy="132" r="40"/></g>
    <circle cx="175" cy="105" r="10" fill="${a}"/>
    <g ${W} opacity=".35"><rect x="262" y="140" width="40" height="30" rx="4"/><rect x="302" y="110" width="40" height="60" rx="4"/><rect x="342" y="80" width="40" height="90" rx="4"/></g>
    <path d="M270 128l26-24 34-28 34-22" ${WS} stroke-width="2.5" stroke-dasharray="2 8"/><path d="M362 46l10 6-8 9" ${WS} stroke-width="2.5"/>`},
  for890:{c:['#7a3412','#e0913a'], a:'#fff1c9', code:'Test 890', art:a => `
    <path d="M110 150c30-12 60-12 90 0V62c-30-12-60-12-90 0z" ${W} opacity=".9"/><path d="M200 150c30-12 60-12 90 0V62c-30-12-60-12-90 0z" fill="${a}"/>
    <path d="M200 62v88" stroke="#7a3412" stroke-width="2" opacity=".4"/>
    <g stroke="#7a3412" stroke-width="3" stroke-linecap="round" opacity=".35"><path d="M124 82h60M124 98h52M124 114h60M214 82h60M214 98h48M214 114h56"/></g>
    ${[['A',56,62,'#fff'],['b',40,118,a],['c',336,54,a],['D',352,120,'#fff']].map(([t,x,y,f]) => `<g transform="translate(${x} ${y})"><rect width="34" height="34" rx="8" fill="${f}" opacity=".95"/><text x="17" y="25" text-anchor="middle" font-family="Georgia,serif" font-size="22" fill="#7a3412">${t}</text></g>`).join('')}`},
  praxis_plt:{c:['#4b1d52','#b5487a'], a:'#ffd36e', code:'PLT', art:a => `
    <rect x="70" y="44" width="180" height="110" rx="10" ${W} opacity=".16"/><rect x="70" y="44" width="180" height="110" rx="10" ${WS} stroke-width="3" opacity=".6"/>
    <g ${WS} stroke-width="3" opacity=".7"><path d="M92 76h80M92 98h120M92 120h64"/><path d="M182 124l12 12 22-26"/></g>
    <g transform="translate(316 92)"><circle cy="-10" r="34" fill="${a}"/><path d="M-12 26h24M-9 36h18" ${WS} stroke-width="4"/><path d="M-8 6l8-14 8 14" fill="none" stroke="#4b1d52" stroke-width="3" stroke-linejoin="round"/>
    <path d="M-50-40l-10-8M50-40l10-8M-56 0h-12M56 0h12" ${WS} stroke-width="3" opacity=".7"/></g>`},
  praxis5752:{c:['#1c3a6b','#3aa0c8'], a:'#ffd36e', code:'Core 5752', art:a => `
    <g transform="rotate(-24 200 100)"><rect x="70" y="86" width="220" height="30" rx="4" ${W} opacity=".9"/><g stroke="#1c3a6b" stroke-width="2" opacity=".5">${[...Array(21)].map((_, i) => `<path d="M${80 + i * 10} 86v${i % 5 ? 8 : 14}"/>`).join('')}</g></g>
    <g transform="rotate(30 300 90)"><rect x="236" y="80" width="130" height="20" rx="3" fill="${a}"/><path d="M366 80l22 10-22 10z" fill="#ffe9c4"/><rect x="226" y="80" width="12" height="20" rx="3" fill="#ff9c8a"/></g>
    <text x="48" y="60" font-family="Georgia,serif" font-size="34" ${W} opacity=".8">∑</text><text x="330" y="176" font-family="Georgia,serif" font-size="28" ${W} opacity=".7">¾</text>
    <text x="60" y="176" font-family="Georgia,serif" font-size="26" ${W} opacity=".6">x²</text>`},
  praxis5001:{c:['#123a6b','#3f7fd1'], a:'#ffd166', code:'Praxis 5001', art:a => `
    ${[['ABC',70,60],['1+2',170,60],['🌎',70,130],['⚗',170,130]].map(([t, x, y], i) => `<g transform="translate(${x} ${y})"><rect x="-38" y="-26" width="76" height="52" rx="10" ${i === 1 ? `fill="${a}"` : W} opacity="${i === 1 ? 1 : .8}"/><text y="8" text-anchor="middle" font-family="Georgia,serif" font-size="22" fill="#123a6b">${t}</text></g>`).join('')}
    <g transform="translate(300 96)"><path d="M-40 10l40-30 40 30v40h-80z" ${W} opacity=".85"/><rect x="-10" y="22" width="20" height="28" fill="${a}"/></g>`},
  praxis5205:{c:['#1f4d2e','#58a65c'], a:'#ffe08a', code:'Praxis 5205', art:a => `
    <path d="M90 150c28-10 56-10 84 0V70c-28-10-56-10-84 0z" ${W} opacity=".85"/><path d="M174 150c28-10 56-10 84 0V70c-28-10-56-10-84 0z" ${W} opacity=".6"/>
    <g transform="translate(290 82)"><circle r="36" ${WS} stroke-width="8" stroke="${a}"/><circle r="36" fill="#fff" opacity=".18"/><path d="M26 26l34 34" stroke="${a}" stroke-width="12" stroke-linecap="round"/></g>
    <text x="276" y="92" font-family="Georgia,serif" font-size="26" ${W}>ab</text>`},
  nbpts_ens:{c:['#3b1f5c','#8a5cc2'], a:'#ffd36e', code:'NB ENS', art:a => `
    <g transform="translate(110 100)"><circle r="56" ${W} opacity=".9"/><path d="M0-40l11 24 26 3-19 18 5 26-23-13-23 13 5-26-19-18 26-3z" fill="${a}"/></g>
    <g transform="translate(250 60)" opacity=".85">${[0,1,2].map(i => `<rect x="${i * 44}" y="${70 - i * 24}" width="34" height="${30 + i * 24}" rx="4" ${W} opacity="${.6 + i * .15}"/>`).join('')}</g>
    <text x="232" y="48" font-family="Georgia,serif" font-size="24" ${W} opacity=".75">I–XII</text>`},
  nbpts_ens_portfolio:{c:['#2e1a4f','#6d4bb0'], a:'#ffd36e', code:'NB ENS 2-4', art:a => `
    <g transform="translate(70 40)">${[0,1,2].map(i => `<rect x="${i * 18}" y="${i * 14}" width="120" height="96" rx="8" ${W} opacity="${.45 + i * .2}"/>`).join('')}<path d="M52 78h76M52 96h56M52 114h66" ${WS} stroke-width="3" opacity=".5"/></g>
    <g transform="translate(300 100)"><rect x="-46" y="-32" width="92" height="64" rx="10" ${WS} stroke-width="3" opacity=".8"/><path d="M-12-16v32l28-16z" fill="${a}"/></g>
    <text x="250" y="40" font-family="Georgia,serif" font-size="24" ${W} opacity=".75">2 · 3 · 4</text>`},
  nbpts_gifted:{c:['#40205e','#b0609a'], a:'#ffd36e', code:'NB Gifted 3', art:a => `
    <g transform="translate(110 100)"><circle r="54" ${W} opacity=".2"/><circle r="54" ${WS} stroke-width="3" opacity=".7"/><path d="M0-34l9 20 22 2-16 15 4 22-19-11-19 11 4-22-16-15 22-2z" fill="${a}"/></g>
    <g transform="translate(240 60)" opacity=".85">${[0,1,2].map(i => `<circle cx="${i * 44}" cy="${60 - i * 18}" r="${14 + i * 6}" ${W} opacity="${.5 + i * .2}"/>`).join('')}</g>
    <text x="232" y="176" font-family="Georgia,serif" font-size="24" ${W} opacity=".75">Part 3</text>`},
  workkeys:{c:['#12404a','#2a9d8f'], a:'#ffd166', code:'WorkKeys', art:a => `
    <g transform="translate(70 70)"><rect width="150" height="96" rx="8" ${W} opacity=".9"/>${[22,46,34,64,52].map((h, i) => `<rect x="${16 + i * 26}" y="${84 - h}" width="16" height="${h}" fill="${i === 3 ? a : '#2a9d8f'}" opacity="${i === 3 ? 1 : .75}"/>`).join('')}</g>
    <g transform="translate(300 98)"><circle r="44" fill="${a}"/><circle r="32" fill="none" stroke="#12404a" stroke-width="3" opacity=".5"/><path d="M-14 2l10 10 20-22" fill="none" stroke="#12404a" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><path d="M-26 38l-8 34 22-12 12 22 6-40" fill="#fff" opacity=".75"/></g>
    <text x="250" y="40" font-family="Georgia,serif" font-size="24" ${W} opacity=".7">3–7</text>`},
  act:{c:['#7d1424','#e0553b'], a:'#ffd36e', code:'ACT', art:a => `
    <g transform="translate(300 100)">${[70,52,34,16].map((r, i) => `<circle r="${r}" fill="${i % 2 ? '#fff' : 'none'}" ${i % 2 ? 'opacity=".2"' : `${WS} stroke-width="3" opacity=".7"`}/>`).join('')}<circle r="8" fill="${a}"/>
    <path d="M-6 6 70-70" ${WS} stroke-width="4"/><path d="M58-74l14 2 2 14" ${WS} stroke-width="4"/></g>
    ${[0,1,2,3].map(r => `<g>${['A','B','C','D'].map((t, k) => `<circle cx="${60 + k * 30}" cy="${52 + r * 32}" r="10" ${(r + k) % 3 === 1 ? `fill="${a}"` : `${WS} stroke-width="2" opacity=".7"`}/>`).join('')}</g>`).join('')}`},
  sat:{c:['#16205e','#3d5bd9'], a:'#7ee0c3', code:'Digital SAT', art:a => `
    <rect x="96" y="32" width="208" height="140" rx="14" ${W} opacity=".14"/><rect x="96" y="32" width="208" height="140" rx="14" ${WS} stroke-width="3" opacity=".7"/>
    <g ${WS} stroke-width="2" opacity=".35"><path d="M120 140h160M120 110h160M120 80h160"/></g>
    <path d="M120 140l36-22 30 10 36-38 28 8 30-36" fill="none" stroke="${a}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
    ${[[156,118],[186,128],[222,90],[250,98],[280,62]].map(([x,y]) => `<circle cx="${x}" cy="${y}" r="5" ${W}/>`).join('')}
    <g ${W} opacity=".6"><circle cx="50" cy="60" r="10"/><circle cx="350" cy="150" r="14"/><circle cx="356" cy="52" r="6"/></g>`},
  entrepreneurship:{c:['#0e4d3a','#25a56f'], a:'#ffd36e', code:'McLearn Original', art:a => `
    <rect x="70" y="96" width="150" height="76" rx="4" ${W} opacity=".2"/><path d="M62 76h166l-10 26H72z" fill="${a}"/>
    <g fill="#0e4d3a" opacity=".25">${[0,1,2,3,4].map(i => `<path d="M${72 + i * 30} 76h15l-3 26h-12z"/>`).join('')}</g>
    <rect x="128" y="120" width="34" height="52" rx="3" ${W} opacity=".7"/><rect x="82" y="112" width="34" height="28" rx="3" ${W} opacity=".5"/><rect x="174" y="112" width="34" height="28" rx="3" ${W} opacity=".5"/>
    <g ${W} opacity=".85"><rect x="262" y="130" width="22" height="40" rx="3"/><rect x="294" y="108" width="22" height="62" rx="3"/><rect x="326" y="80" width="22" height="90" rx="3"/></g>
    <path d="M256 110 300 76l22 14 44-50" ${WS} stroke-width="4"/><path d="M350 38h18v18" ${WS} stroke-width="4"/>`},
  filmmaking:{c:['#1b1420','#8e2b46'], a:'#ffcf73', code:'McLearn Original', art:a => `
    <path d="M330 0 210 200h-90L300 0z" fill="${a}" opacity=".14"/>
    <g transform="translate(96 70)"><rect y="30" width="150" height="90" rx="8" ${W} opacity=".92"/><g transform="rotate(-14)"><rect width="150" height="26" rx="5" fill="${a}"/>
    <g fill="#1b1420">${[0,1,2,3,4].map(i => `<path d="M${10 + i * 30} 0h14l-10 26H0z" transform="translate(6 0)"/>`).join('')}</g></g>
    <g stroke="#1b1420" stroke-width="3" opacity=".35"><path d="M16 56h118M16 76h80M16 96h100"/></g></g>
    <g transform="translate(286 118)"><rect width="100" height="56" rx="6" ${W} opacity=".2"/>${[0,1,2,3].map(i => `<rect x="${8 + i * 24}" y="6" width="14" height="8" rx="2" ${W} opacity=".7"/><rect x="${8 + i * 24}" y="42" width="14" height="8" rx="2" ${W} opacity=".7"/>`).join('')}</g>`},
  music:{c:['#3d1466','#c23fa3'], a:'#7ee0e8', code:'McLearn Original', art:a => `
    <g transform="translate(0 70)" fill="#fff" opacity=".9">${[...Array(36)].map((_, i) => { const h = 8 + Math.abs(Math.sin(i * .55) * 34 + Math.sin(i * 1.7) * 12); return `<rect x="${28 + i * 10}" y="${-h / 2}" width="5" height="${h}" rx="2.5" ${i > 12 && i < 24 ? `fill="${a}"` : ''}/>`; }).join('')}</g>
    <g transform="translate(60 128)"><rect width="280" height="52" rx="6" ${W}/>${[...Array(13)].map((_, i) => `<path d="M${i * 21.5} 0v52" stroke="#3d1466" stroke-width="1.5" opacity=".35"/>`).join('')}
    <g fill="#3d1466">${[1,2,4,5,6,8,9,11,12].map(i => `<rect x="${i * 21.5 - 6}" width="12" height="32" rx="2"/>`).join('')}</g></g>`},
  publishing:{c:['#1d2b4f','#b0573a'], a:'#ffd9a0', code:'McLearn Original', art:a => `
    <g><rect x="80" y="140" width="150" height="24" rx="4" ${W} opacity=".9"/><rect x="92" y="116" width="128" height="24" rx="4" fill="${a}"/><rect x="74" y="92" width="140" height="24" rx="4" ${W} opacity=".55"/>
    <g stroke="#1d2b4f" stroke-width="2" opacity=".3"><path d="M100 152h90M110 128h70M90 104h80"/></g></g>
    <g transform="translate(296 118) rotate(32)"><path d="M0-96c26 22 30 60 10 92L0 8l-10-12c-20-32-16-70 10-92z" ${W} opacity=".92"/><path d="M0-80V0" stroke="#1d2b4f" stroke-width="2" opacity=".4"/><path d="M-4 8 0 30 4 8" fill="${a}"/></g>
    <path d="M250 172c20-10 40 6 60-4s30-8 50 0" ${WS} stroke-width="3" opacity=".6"/>`},
  ai:{c:['#0b1a3a','#1d8fb0'], a:'#8ef0d0', code:'McLearn Original', art:a => { const L = [[[90,50],[90,100],[90,150]],[[180,36],[180,82],[180,128],[180,170]],[[270,60],[270,140]],[[340,100]]];
    let s = '<g stroke="#fff" stroke-width="1.5" opacity=".35">'; for (let i = 0; i < L.length - 1; i++) L[i].forEach(p => L[i + 1].forEach(q => { s += `<path d="M${p[0]} ${p[1]}L${q[0]} ${q[1]}"/>`; })); s += '</g>';
    return s + L.map((col, i) => col.map(([x, y], k) => `<circle cx="${x}" cy="${y}" r="${i === 3 ? 16 : 10}" ${i === 3 || (i + k) % 3 === 0 ? `fill="${a}"` : W}/>`).join('')).join('')
      + `<g ${W} opacity=".5"><rect x="26" y="40" width="30" height="6" rx="3"/><rect x="26" y="96" width="22" height="6" rx="3"/><rect x="26" y="146" width="30" height="6" rx="3"/></g>`; }},
  thinking:{c:['#0f3b4c','#1c8a8a'], a:'#ffd36e', code:'McLearn Original', art:a => `
    <g ${W} opacity=".92"><rect x="52" y="44" width="54" height="54" rx="10"/><rect x="116" y="44" width="54" height="54" rx="10"/><rect x="52" y="108" width="54" height="54" rx="10"/></g>
    <rect x="116" y="108" width="54" height="54" rx="10" fill="none" stroke="${a}" stroke-width="5" stroke-dasharray="9 7"/>
    <g fill="#0f3b4c"><circle cx="79" cy="71" r="11"/><circle cx="133" cy="71" r="9"/><circle cx="153" cy="71" r="9"/><path d="M79 122l13 24H66z"/></g>
    <path d="M136 142l7 8 14-18" fill="none" stroke="${a}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
    <path d="M286 40a50 50 0 0 0-30 90c7 6 9 12 9 20h42c0-8 2-14 9-20a50 50 0 0 0-30-90z" fill="${a}"/><path d="M268 160h36M272 172h28" stroke="#fff" stroke-width="7" stroke-linecap="round"/><path d="M270 96l12 12 22-26" fill="none" stroke="#0f3b4c" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>`},
  prompting:{c:['#1a1147','#6a3fd1'], a:'#ffd36e', code:'McLearn Original', art:a => `
    <rect x="46" y="40" width="190" height="62" rx="16" ${W} opacity=".92"/><path d="M76 102l-8 24 34-24z" ${W} opacity=".92"/>
    <g fill="#6a3fd1"><rect x="66" y="58" width="108" height="9" rx="4.5"/><rect x="66" y="76" width="74" height="9" rx="4.5" opacity=".6"/></g>
    <path d="M190 54v34" stroke="${a}" stroke-width="5" stroke-linecap="round"/>
    <rect x="166" y="112" width="190" height="62" rx="16" fill="${a}"/><path d="M326 112l10-22-34 22z" fill="${a}"/>
    <g fill="#1a1147" opacity=".8"><rect x="186" y="130" width="130" height="9" rx="4.5"/><rect x="186" y="148" width="92" height="9" rx="4.5" opacity=".7"/></g>
    <path d="M300 34l6 15 15 6-15 6-6 15-6-15-15-6 15-6z" ${W}/><path d="M342 62l3 8 8 3-8 3-3 8-3-8-8-3 8-3z" ${W} opacity=".7"/>`},
  black_history:{c:['#241208','#8a4a14'], a:'#f2c14e', code:'McLearn Original', art:a => `
    <circle cx="300" cy="58" r="30" fill="${a}" opacity=".9"/>
    <path d="M40 176 110 92l70 84z" ${W} opacity=".85"/><path d="M150 176l48-56 48 56z" ${W} opacity=".55"/>
    <path d="M250 196c10-30 40-40 30-70s20-44 40-58" ${WS} stroke-width="5" opacity=".5"/>
    <g ${WS} stroke-width="5"><rect x="268" y="138" width="34" height="20" rx="10"/><rect x="318" y="150" width="34" height="20" rx="10" transform="rotate(-24 335 160)" opacity=".8"/></g>
    <path d="M306 146l10 6" stroke="${a}" stroke-width="3"/>`},
  carpentry:{c:['#1e140c','#6b4423'], a:'#f0b46a', code:'Skilled Trades', art:a => `
    <path d="M80 150 200 50l120 100" ${WS} stroke-width="8" opacity=".85"/>
    <g ${WS} stroke-width="5" opacity=".55"><path d="M110 150V126M150 150V92M200 150V60M250 150V92M290 150V126"/><path d="M60 150h280"/></g>
    <g transform="rotate(-30 300 60)"><rect x="250" y="52" width="90" height="14" rx="3" fill="${a}" opacity=".9"/><rect x="232" y="44" width="24" height="30" rx="4" fill="${a}" opacity=".95"/></g>
    <g ${WS} stroke-width="3" opacity=".45"><path d="M40 176h320"/></g>`},
  jobsite_safety:{c:['#1d1608','#7a4a12'], a:'#ffb020', code:'Skilled Trades', art:a => `
    <path d="M120 120a80 70 0 0 1 160 0z" fill="${a}" opacity=".95"/><rect x="104" y="118" width="192" height="16" rx="8" fill="${a}" opacity=".95"/>
    <path d="M200 50v70" ${WS} stroke-width="6" opacity=".45"/>
    <g ${WS} stroke-width="5" opacity=".55"><path d="M40 176h320"/><path d="M60 176l20-30h240l20 30"/></g>
    <g opacity=".7">${[70,130,190,250,310].map(x => `<rect x="${x}" y="152" width="22" height="10" rx="2" fill="${a}"/>`).join('')}</g>`},
  hvac:{c:['#101c2a','#2c4f73'], a:'#ff9a4d', code:'Skilled Trades', art:a => `
    <g ${WS} stroke-width="6" opacity=".85"><path d="M120 40v100M77 65l86 50M77 115l86-50"/><path d="M108 46l12 12 12-12M108 134l12-12 12 12"/></g>
    <path d="M280 34c-24 34-40 54-40 78a40 40 0 0 0 80 0c0-14-6-26-14-36-2 14-10 22-18 22 6-20 0-44-8-64z" fill="${a}" opacity=".92"/>
    <g ${WS} stroke-width="4" opacity=".5"><path d="M40 166h320"/><path d="M60 180c20-10 40 10 60 0s40 10 60 0 40 10 60 0 40 10 60 0"/></g>`},
  plumbing:{c:['#0e1f24','#1f5a6a'], a:'#6fd3e6', code:'Skilled Trades', art:a => `
    <path d="M200 30c-26 40-44 64-44 90a44 44 0 0 0 88 0c0-26-18-50-44-90z" fill="${a}" opacity=".92"/>
    <g ${WS} stroke-width="10" opacity=".55"><path d="M40 160h70v-40h40"/><path d="M250 120h40v40h70"/></g>
    <g ${W} opacity=".6"><rect x="100" y="110" width="16" height="20" rx="3"/><rect x="284" y="150" width="16" height="20" rx="3"/></g>
    <path d="M186 118a16 16 0 0 0 14 18" ${WS} stroke-width="4" opacity=".6"/>`},
  electrician:{c:['#1f1a0e','#6a5a1f'], a:'#ffcf3f', code:'Skilled Trades', art:a => `
    <path d="M214 22 168 104h34l-22 74 62-96h-36l26-60z" fill="${a}" opacity=".95"/>
    <g ${WS} stroke-width="4" opacity=".7"><path d="M40 150h70c10 0 10-20 20-20s10 20 20 20h18"/><path d="M262 150h40c10 0 10-20 20-20s10 20 20 20h20"/></g>
    <g ${W} opacity=".5"><rect x="290" y="40" width="64" height="76" rx="6"/></g>
    <g ${WS} stroke-width="3" opacity=".8"><path d="M304 58h36M304 72h36M304 86h36M304 100h36"/></g>
    ${[[60,60],[96,44],[80,90]].map(([x,y]) => `<circle cx="${x}" cy="${y}" r="7" fill="${a}" opacity=".7"/>`).join('')}`},
  management:{c:['#14213d','#3d5a80'], a:'#f4c95d', code:'McLearn Original', art:a => `
    <g ${W} opacity=".22"><rect x="70" y="120" width="34" height="60" rx="3"/><rect x="118" y="96" width="34" height="84" rx="3"/><rect x="166" y="70" width="34" height="110" rx="3"/></g>
    <path d="M70 112l48-26 48-24 40-28" ${WS} stroke-width="4" opacity=".75"/><path d="M196 34h14v14" ${WS} stroke-width="4" opacity=".75"/>
    <g ${WS} stroke-width="4" opacity=".85"><circle cx="290" cy="64" r="14"/><path d="M290 78v22"/><path d="M250 132v-14h80v14"/><path d="M290 100v18"/></g>
    ${[[250,148],[290,148],[330,148]].map(([x,y]) => `<circle cx="${x}" cy="${y}" r="12" fill="${a}" opacity=".9"/>`).join('')}
    <path d="M230 180h120" ${WS} stroke-width="3" opacity=".5"/>`},
  civil_service:{c:['#1d2f4f','#3d6ea8'], a:'#f2c14e', code:'Civil Service', art:a => `
    <path d="M200 34l104 44H96z" fill="${a}" opacity=".92"/>
    <rect x="104" y="82" width="192" height="10" fill="${a}" opacity=".9"/>
    ${[124,164,204,244,284].map(x => `<rect x="${x - 8}" y="98" width="16" height="58" rx="3" ${W} opacity=".8"/>`).join('')}
    <rect x="92" y="160" width="216" height="12" fill="${a}" opacity=".9"/>
    <g ${WS} stroke-width="4" opacity=".7"><path d="M40 70h36M40 86h28M40 102h36"/><path d="M324 70l10 10 22-22"/><path d="M324 110l10 10 22-22"/></g>`},
  medterm:{c:['#2b1a4a','#7b4bb0'], a:'#f3e6ff', code:'Health Academy', art:a => `
    <g ${WS} stroke-width="5" opacity=".9"><path d="M150 40c-30 0-30 40 0 40s30 40 0 40-30 40 0 40"/><path d="M250 40c30 0 30 40 0 40s-30 40 0 40 30 40 0 40"/></g>
    ${[60,100,140].map(y => `<path d="M150 ${y}h100" stroke="${a}" stroke-width="4" stroke-linecap="round" opacity=".85"/>`).join('')}
    <g fill="${a}" opacity=".95" font-family="Georgia,serif" font-size="26" font-weight="700"><text x="40" y="70">cardi/o</text><text x="290" y="160">-itis</text></g>
    <path d="M30 180h340" ${WS} stroke-width="2" opacity=".4"/>`},
  cna:{c:['#5a1426','#c2456a'], a:'#ffe1e8', code:'Nurse Aide', art:a => `
    <path d="M200 168s-62-38-62-86a34 34 0 0 1 62-20 34 34 0 0 1 62 20c0 48-62 86-62 86z" fill="${a}" opacity=".92"/>
    <path d="M200 86v44M178 108h44" stroke="#c2456a" stroke-width="12" stroke-linecap="round"/>
    <path d="M40 120h50l12-26 16 52 14-34 10 8h32" ${WS} stroke-width="4" opacity=".7"/>
    <path d="M262 120h28l10-18 14 36 10-18h36" ${WS} stroke-width="4" opacity=".7"/>
    ${[[70,40],[330,46],[350,170],[52,172]].map(([x,y], i) => `<circle cx="${x}" cy="${y}" r="${5 + i % 2 * 4}" ${W} opacity=".55"/>`).join('')}`},
  citizenship:{c:['#10233f','#3a5f8f'], a:'#f4c95d', code:'McLearn Original', art:a => `
    <g ${WS} stroke-width="5" opacity=".85"><path d="M110 60v120"/><path d="M110 64h150v72H110"/></g>
    <g ${WS} stroke-width="4" opacity=".55"><path d="M110 88h150M110 112h150"/></g>
    <rect x="112" y="66" width="56" height="44" rx="2" fill="${a}" opacity=".9"/>
    <g ${W} opacity=".9">${[[124,78],[140,78],[156,78],[132,94],[148,94]].map(([x,y]) => `<circle cx="${x}" cy="${y}" r="3"/>`).join('')}</g>
    <g ${WS} stroke-width="4" opacity=".7"><rect x="282" y="104" width="76" height="62" rx="6"/><path d="M296 124h48M296 138h48M296 152h30"/></g>
    <path d="M60 186h300" ${WS} stroke-width="3" opacity=".4"/>`},
  ministry:{c:['#2a1a12','#6b4226'], a:'#f2c46d', code:'McLearn Original', art:a => `
    <rect x="186" y="36" width="28" height="120" rx="4" fill="${a}" opacity=".92"/><rect x="146" y="70" width="108" height="26" rx="4" fill="${a}" opacity=".92"/>
    <g ${WS} stroke-width="5" opacity=".6"><path d="M60 170c30-14 70-14 100 0 30-14 70-14 100 0"/><path d="M160 170v-40"/></g>
    <g ${W} opacity=".35"><rect x="290" y="96" width="70" height="80" rx="6"/></g>
    <g ${WS} stroke-width="3" opacity=".7"><path d="M304 116h42M304 130h42M304 144h30"/></g>`},
  mental_wellness:{c:['#12464d', '#3b8f8a'], a:'#ffd36e', code:'McLearn Original', art:a => `
    <path d="M196 52a62 62 0 0 0-62 62c0 20 8 34 20 44v24h64v-18h18c8 0 12-5 12-12v-22l14-4-14-30c-2-26-24-44-52-44z" fill="none" ${W}/>
    <path d="M190 138c-20-12-30-22-30-34a15 15 0 0 1 30-5 15 15 0 0 1 30 5c0 12-10 22-30 34z" fill="${a}"/>
    <path d="M288 176c0-34 14-54 42-62M300 150c-14-2-24-10-28-24 16 0 26 8 28 24zM312 130c2-16 10-26 26-30 2 16-8 28-26 30z" fill="none" ${W}/>`},
  substance_recovery:{c:['#23345c', '#4c6fb0'], a:'#8fe3c0', code:'McLearn Original', art:a => `
    <path d="M40 176h320" ${W}/><path d="M70 176c40-4 60-30 96-34s60-34 96-40 56-26 72-50" fill="none" stroke="${a}" stroke-width="9" stroke-linecap="round"/>
    <circle cx="336" cy="50" r="22" fill="#ffd36e"/><path d="M336 18v-8M336 90v-8M304 50h-8M376 50h-8" ${W}/>
    <g fill="#fff"><circle cx="146" cy="104" r="12"/><path d="M130 146c0-20 6-28 16-28s16 8 16 28z"/><circle cx="184" cy="92" r="12"/><path d="M168 138c0-22 6-32 16-32s16 8 16 26z"/></g><path d="M158 124l14-8" stroke="${a}" stroke-width="6" stroke-linecap="round"/>`},
  autism:{c:['#0f2f4a','#2a7f9e'], a:'#ffd36e', code:'McLearn Original', art:a => `
    <g fill="none" stroke-width="12" stroke-linecap="round" opacity=".95">
      <path d="M200 100c-30-46-96-46-96 0s66 46 96 0 96-46 96 0-66 46-96 0" stroke="${a}"/>
    </g>
    <path d="M200 100c-30-46-96-46-96 0s66 46 96 0" ${WS} stroke-width="3" opacity=".45"/>
    ${[[60,44],[340,40],[54,160],[346,158],[120,24],[282,176]].map(([x,y], i) => `<circle cx="${x}" cy="${y}" r="${6 + (i % 3) * 3}" ${i % 2 ? W : `fill="${a}"`} opacity=".8"/>`).join('')}
    <g ${WS} stroke-width="3" opacity=".6"><path d="M150 176h100"/><rect x="176" y="150" width="48" height="20" rx="6"/></g>`},
  leadership:{c:['#5a2a10','#d68a2e'], a:'#fff1c9', code:'McLearn Original', art:a => `
    <path d="M30 180 140 70l46 46 54-74 140 138z" ${W} opacity=".22"/><path d="M200 70 240 42l32 44" fill="${a}" opacity=".9"/>
    <path d="M240 42V8" ${WS} stroke-width="3"/><path d="M240 8h34l-8 9 8 9h-34" fill="${a}"/>
    <path d="M70 180c30-30 70-20 90-46s60-30 80-92" ${WS} stroke-width="3" stroke-dasharray="3 9"/>
    ${[[96,170],[150,140],[200,110]].map(([x,y], i) => `<g transform="translate(${x} ${y})"><circle cy="-14" r="7" ${W}/><path d="M-10 6c0-10 4-14 10-14s10 4 10 14z" ${W}/></g>`).join('')}`}
};
function hashN(s){ let h = 7; for (const ch of String(s)) h = (h * 31 + ch.charCodeAt(0)) >>> 0; return h; }
const FALLBACK = [['#2a2466','#6b4fd8'],['#0d3b4f','#1f8a8a'],['#7a3412','#e0913a'],['#164a3c','#3f9b78'],['#1c3a6b','#3aa0c8']];
function coverFor(c){
  const k = COVERS[c.id]; if (k) return k;
  const pal = FALLBACK[hashN(c.id) % FALLBACK.length], acad = c.division === 'academic', m = /^(Praxis [0-9]+|[A-Z]{2,}[^:]*?)(?::|\s\()/.exec(c.title || '');
  return {c:pal, a:'#ffd36e', code: acad ? (m ? m[1] : 'Exam prep') : 'McLearn Original', art:a => `
    <path d="M120 150c30-12 60-12 90 0V62c-30-12-60-12-90 0z" ${W} opacity=".85"/><path d="M210 150c30-12 60-12 90 0V62c-30-12-60-12-90 0z" ${W} opacity=".55"/>
    <path d="M330 40l6 18 18 2-14 11 5 18-15-10-15 10 5-18-14-11 18-2z" fill="${a}"/>`};
}
/* The art is decorative (the course title is always printed beside it), so it is hidden from screen readers. */
function cover(c, size){
  const k = coverFor(c);
  return `<div class="cover ${size || ''}" style="--c1:${k.c[0]};--c2:${k.c[1]}" aria-hidden="true"><svg viewBox="0 0 400 200" preserveAspectRatio="${size === 'wide' ? 'xMaxYMid meet' : 'xMidYMid slice'}" focusable="false">${k.art(k.a)}</svg><span class="cover-code">${esc(k.code)}</span></div>`;
}

/* ---------- Charts ---------- */
/* Progress ring: role=img with a spoken label. */
function ring(p, label, size){
  const r = 26, C = +(2 * Math.PI * r).toFixed(1), v = Math.max(0, Math.min(100, p || 0));
  return `<svg class="ring ${size || ''}" viewBox="0 0 64 64" role="img" aria-label="${esc(label || v + '% complete')}"><circle class="trk" cx="32" cy="32" r="${r}"/>
  <circle class="val" cx="32" cy="32" r="${r}" style="--full:${C};stroke-dasharray:${C};stroke-dashoffset:${(C * (1 - v / 100)).toFixed(1)}" transform="rotate(-90 32 32)"/>
  <text x="32" y="37" text-anchor="middle">${v}%</text></svg>`;
}
/* Readiness gauge: a half dial from 0 to 100% with the likely range shaded and the target marked. */
function gauge(lo, hi){
  const pt = (v, r) => { const a = Math.PI * (1 - v / 100); return [(100 + r * Math.cos(a)).toFixed(1), (100 - r * Math.sin(a)).toFixed(1)]; };
  const arc = (a, b, r) => { const [x1, y1] = pt(a, r), [x2, y2] = pt(b, r); return `M${x1} ${y1}A${r} ${r} 0 0 1 ${x2} ${y2}`; };
  const T = typeof TARGET === 'number' ? TARGET : 70, Cl = typeof CLOSE === 'number' ? CLOSE : 60, [tx1, ty1] = pt(T, 64), [tx2, ty2] = pt(T, 96);
  return `<svg class="gauge" viewBox="0 0 200 116" role="img" aria-label="Likely range ${lo} to ${hi} percent. Target ${T} percent.">
  <path class="g-low" d="${arc(0, Cl, 80)}"/><path class="g-mid" d="${arc(Cl, T, 80)}"/><path class="g-good" d="${arc(T, 100, 80)}"/>
  <path class="g-range" d="${arc(lo, Math.max(lo + 1, hi), 80)}"/>
  <path class="g-tgt" d="M${tx1} ${ty1}L${tx2} ${ty2}"/>
  <text x="100" y="92" text-anchor="middle" class="g-big">${lo}–${hi}%</text><text x="100" y="110" text-anchor="middle" class="g-small">likely range · target ${T}%</text></svg>`;
}
/* Horizontal mastery bars per test category. */
function masteryChart(rows){
  const T = typeof TARGET === 'number' ? TARGET : 70;
  return `<div class="mbars" role="img" aria-label="Accuracy by category. ${rows.map(r => `${r.label}: ${r.acc === null ? 'not practiced yet' : r.acc + '%'}`).join('. ')}">
  ${rows.map(r => `<div class="mb"><span class="mb-l">${esc(r.label)}</span><span class="mb-t"><i class="${r.acc === null ? '' : r.acc >= T ? 'good' : r.acc >= T - 10 ? 'mid' : 'low'}" style="width:${r.acc || 0}%"></i><b style="left:${T}%"></b></span><span class="mb-v">${r.acc === null ? '–' : r.acc + '%'}</span></div>`).join('')}</div>`;
}

/* ---------- Dashboard picture ---------- */
const HERO = `<svg class="heroart" viewBox="0 0 440 300" role="img" aria-label="Illustration of the McLearn Media learning headquarters: an academic wing, an originals wing and a central financial literacy tower, with a path leading to the door">
<defs><linearGradient id="hqSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--sky1)"/><stop offset="1" stop-color="var(--sky2)"/></linearGradient>
<linearGradient id="hqTower" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="var(--brand)"/><stop offset="1" stop-color="var(--brand-deep)"/></linearGradient></defs>
<rect x="8" y="8" width="424" height="284" rx="28" fill="url(#hqSky)"/>
<circle cx="350" cy="74" r="30" fill="var(--sun)"/><circle cx="350" cy="74" r="44" fill="var(--sun)" opacity=".25"/>
<g fill="var(--paper)" opacity=".85"><path d="M64 70a16 16 0 0 1 30-6 12 12 0 0 1 18 10H52a12 12 0 0 1 12-4z"/><path d="M262 48a12 12 0 0 1 22-4 9 9 0 0 1 14 8h-44a9 9 0 0 1 8-4z"/></g>
<path d="M8 220c70-24 150-26 214-10s140 14 210-8v62a28 28 0 0 1-28 28H36a28 28 0 0 1-28-28z" fill="var(--hill)"/>
<g><rect x="40" y="134" width="124" height="92" rx="8" fill="var(--brand)"/><path d="M34 138l68-30 68 30z" fill="var(--brand-deep)"/>
<g fill="var(--win)">${[0,1,2,3].map(i => [0,1].map(j => `<rect x="${54 + i * 26}" y="${150 + j * 30}" width="16" height="20" rx="3"/>`).join('')).join('')}</g></g>
<g><rect x="276" y="134" width="124" height="92" rx="8" fill="var(--sage)"/><path d="M270 138l68-30 68 30z" fill="var(--sage-deep)"/>
<g fill="var(--win)">${[0,1,2,3].map(i => [0,1].map(j => `<rect x="${290 + i * 26}" y="${150 + j * 30}" width="16" height="20" rx="3"/>`).join('')).join('')}</g></g>
<rect x="160" y="66" width="120" height="164" rx="10" fill="url(#hqTower)"/>
<path d="M220 66V30" stroke="var(--ink)" stroke-width="3"/><path d="M220 30h34l-9 9 9 9h-34z" fill="var(--gold)"/>
<circle cx="220" cy="98" r="18" fill="var(--paper)"/><text x="220" y="106" text-anchor="middle" font-family="Fraunces Variable,Georgia,serif" font-size="22" font-weight="700" fill="var(--brand)">M</text>
<g fill="var(--win)">${[0,1,2].map(i => [0,1].map(j => `<rect x="${178 + i * 30}" y="${128 + j * 30}" width="20" height="20" rx="3"/>`).join('')).join('')}</g>
<rect x="202" y="190" width="36" height="40" rx="18" fill="var(--paper)"/>
<path d="M220 230c-6 18-40 28-36 62h72c4-34-30-44-36-62z" fill="var(--path)"/>
<g fill="var(--sage-deep)"><circle cx="30" cy="214" r="14"/><circle cx="418" cy="212" r="16"/><circle cx="252" cy="246" r="7"/></g>
<g font-family="Inter Variable,system-ui,sans-serif" font-size="12" font-weight="600" fill="var(--ink)" text-anchor="middle"><text x="102" y="250">Academic</text><text x="338" y="250">Originals</text><text x="220" y="284">Financial literacy</text></g>
<g fill="var(--gold)"><path d="M120 40l3 8 8 1-6 5 2 8-7-5-7 5 2-8-6-5 8-1z"/><circle cx="160" cy="28" r="3"/><circle cx="300" cy="104" r="2.5"/></g>
</svg>`;

/* ---------- Put the artwork on the screens ---------- */
const _card = card;
card = c => { const html = _card(c), p = cpct(c);
  return html.replace('<article class="card">', `<article class="card has-cover">${cover(c)}<div class="card-body">`)
    .replace(/<div class="meter"[\s\S]*?<\/div>\s*<div class="meta">/, `<div class="meta">`)
    .replace(/<div class="meta">([\s\S]*?)<\/div>/, (m, inner) => `<div class="meta"><span class="meta-ring">${ring(p, p + '% of ' + c.title + ' complete', 'sm')}</span>${inner.replace(/<span>\d+%<\/span>$/, '')}</div>`)
    .replace(/<\/article>$/, '</div></article>'); };

const _homeArt = V.home;
V.home = () => _homeArt().replace(HQ, HERO).replace('<section class="hero">', '<section class="hero hero-premium">');

const _courseArt = V.course;
V.course = c => _courseArt(c).replace('<div class="band chead">', `<div class="band chead has-cover">${cover(c, 'wide')}`)
  .replace(/<div><dt>Progress<\/dt><dd>(\d+)%[\s\S]*?<\/dd><\/div>/, (m, p) => `<div class="prog-row"><dt>Progress</dt><dd>${ring(+p, p + '% of this course complete', 'lg')}</dd></div>`);

const _divArt = divisionView;
divisionView = d => _divArt(d).replace('<h1 tabindex="-1">', `<div class="divhead ${DIVCLS(d)}"><span class="divico" aria-hidden="true">${ico(d)}</span><div><h1 tabindex="-1">`).replace(/(<\/h1>)/, '$1</div></div>');

if (typeof readinessView === 'function') {
  const _ready = readinessView;
  readinessView = c => _ready(c).replace(/<div class="meter" role="img" aria-label="Likely range (\d+) to (\d+) percent">[\s\S]*?<\/i><\/div>/, (m, lo, hi) => gauge(+lo, +hi));
}

if (V.insights) {
  const _ins = V.insights;
  V.insights = () => { let html = _ins();
    if (typeof catGroups !== 'function' || typeof catStats !== 'function') return html;
    courses.filter(c => EXAMS[c.id] && c.full).forEach(c => {
      const mark = `<h2>${esc(c.title)}</h2><p>Mastery by category on the real test</p>`, at = html.indexOf(mark); if (at < 0) return;
      const t = html.indexOf('<table class="stack">', at); if (t < 0) return;
      const rows = catGroups(c).filter(g => g.idx.length).map(g => ({label:g.label, acc:catStats(c, g).acc}));
      html = html.slice(0, t) + masteryChart(rows) + html.slice(t);
    });
    return html; };
}

/* Spanish interface: the visual layer's own words (i18n.js translates them after each screen is drawn). */
if (typeof ES === 'object' && typeof ES_PATTERNS === 'object') {
  Object.assign(ES, {
    'McLearn Original':'Original de McLearn', 'Test 890':'Prueba 890', 'Originals':'Originales', 'Financial literacy':'Educación financiera', 'Exam prep':'Preparación de exámenes',
    'Illustration of the McLearn Media learning headquarters: an academic wing, an originals wing and a central financial literacy tower, with a path leading to the door':
      'Ilustración del centro de aprendizaje de McLearn Media: un ala académica, un ala de originales y una torre central de educación financiera, con un camino hasta la puerta'
  });
  ES_PATTERNS.push(
    [/^likely range · target (\d+)%$/, (m, a) => `rango probable · meta ${a}%`],
    [/^Likely range (\d+) to (\d+) percent\. Target (\d+) percent\.$/, (m, a, b, c) => `Rango probable: de ${a} a ${b} por ciento. Meta: ${c} por ciento.`],
    [/^(\d+)% of (.+) complete$/, (m, a, b) => `${a}% de ${b === 'this course' ? 'este curso' : b} completado`],
    [/^Accuracy by category\. ([\s\S]*)$/, (m, a) => `Precisión por categoría. ${a.replace(/not practiced yet/g, 'aún sin practicar')}`]
  );
}

/* Icons for the stat tiles, chosen from each tile's label. */
const STAT_ICONS = [[/lesson|lecci/i, 'book'], [/time|tiempo/i, 'clock'], [/question|answer|accuracy|pregunta/i, 'target'], [/point|punto/i, 'original'], [/goal/i, 'flag'], [/streak/i, 'flame'], [/memory|review/i, 'brain'], [/course/i, 'academic'], [/exam|score/i, 'trophy']];
function artAfterRender(){
  document.querySelectorAll('#main .stat:not(.iced)').forEach(s => {
    const l = s.querySelector('span'); if (!l) return; const hit = STAT_ICONS.find(([re]) => re.test(l.textContent));
    s.classList.add('iced'); if (hit) s.insertAdjacentHTML('afterbegin', `<span class="stat-ico" aria-hidden="true">${ico(hit[1])}</span>`);
  });
}
const _afterRenderArt = afterRender;
afterRender = function(){ _afterRenderArt.apply(this, arguments); artAfterRender(); };
if (/[?&]arttest\b/.test(location.search)) window.__art = {gauge, masteryChart, ring, cover};  // used by tests/run-art.js only
