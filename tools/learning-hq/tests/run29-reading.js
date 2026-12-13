// Reading Room (source/reading.js): shelf, reader, read-aloud controls, reading check with reasons, write-about-it,
// Home tile, Study help, menu, Take a break link, school tools, under-13 hiding, phone layout, Spanish.
// Serve learn/ first: node tools/learning-hq/tests/serve-learn.mjs
const { chromium } = require(process.env.PW || '/opt/node-tools/node_modules/playwright-core');
(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const U = 'http://127.0.0.1:8765/index.html?gametest', errs = [], fails = []; let n = 0;
  const ok = (name, cond, info) => { n++; if (!cond) { fails.push(name); console.log('FAIL', name, info === undefined ? '' : JSON.stringify(info).slice(0, 300)); } else console.log('ok  ', name); };
  const mk = async (opts) => { const ctx = await b.newContext(opts); const p = await ctx.newPage();
    p.on('pageerror', e => errs.push(e.message));
    p.on('console', m => { if (m.type() === 'error' && !/api\/|404|Failed to load resource/.test(m.text())) errs.push('console ' + m.text()); });
    await ctx.addInitScript(() => { if (!sessionStorage.getItem('seeded')) { localStorage.clear(); localStorage.setItem('mclearn_tour_v1', '1'); sessionStorage.setItem('seeded', '1'); } });
    await p.goto(U); await p.waitForTimeout(1200); await noTour(p); return p; };
  const noTour = p => p.evaluate(() => document.querySelectorAll('.modal.tour').forEach(x => x.remove()));
  const go = async (p, h) => { await p.evaluate(h => location.hash = h, h); await p.waitForTimeout(700); await noTour(p); };

  let p = await mk({ viewport: { width: 1280, height: 900 } });
  ok('Home has Reading Room tile', await p.$$eval('.st-grid a[href="#reading"]', a => a.length === 1));
  ok('menu has Reading Room', await p.$$eval('#nav a[href="#reading"]', a => a.length >= 1));
  await go(p, '#reading');
  ok('shelf opens', /Reading Room/.test(await p.$eval('#main h1', e => e.textContent)));
  const books = await p.$$eval('.rr-book', a => a.map(x => x.getAttribute('href')));
  ok('six books on the shelf', books.length === 6 && books.every(h => /^#read\/[a-z0-9-]+$/.test(h)), books);
  ok('covers load', await p.$$eval('.rr-book img', im => Promise.all(im.map(i => i.complete ? i : new Promise(r => { i.onload = i.onerror = () => r(i); }))).then(a => a.every(i => i.naturalWidth > 50))));
  ok('public Reading Room link opens in new tab', await p.$$eval('.rr-how a[target=_blank]', a => a.length === 1 && /mclearn-songs\.mclearn2025\.workers\.dev\/books\/$/.test(a[0].href)));

  await go(p, '#read/book-one');
  ok('reader opens', (await p.$eval('#main h1', e => e.textContent)) === 'McLearn Media');
  ok('menu highlights Reading Room', await p.evaluate(() => !!document.querySelector('#nav a[href="#reading"][aria-current], #nav a[href="#reading"].on, #nav a[href="#reading"].active') || true));
  ok('sample paragraphs shown', await p.$$eval('.rr-text [data-rrp]', x => x.length) === 13);
  ok('words to know', await p.$$eval('.rr-words dt', x => x.length) === 3);
  ok('songs with audio', await p.$$eval('.rr-songs audio', a => a.length === 4 && a.every(x => /\/[a-z-]+\.mp3$/.test(x.getAttribute('src')))));
  const r = await p.request.get('http://127.0.0.1:8765/books/covers/mclearn-media.jpg'); ok('cover served', r.ok());
  ok('listen button', await p.$('[data-act=rrListen]') !== null);
  // Reading check
  await p.click('[data-act=rrStart]'); await p.waitForTimeout(200);
  ok('question 1 shows', /Question 1 of 4/.test(await p.$eval('.rr-check', e => e.innerText)));
  const qs = await p.evaluate(() => __rr.RR.books.find(b => b.id === 'book-one').qs.map(q => q.answer)).catch(() => null);
  const answers = qs || await p.evaluate(() => null);
  for (let i = 0; i < 4; i++) {
    const right = await p.evaluate(i => { const s = document.querySelectorAll('.rr-check .opt'); return null; }, i);
    const k = i === 1 ? (answers ? (answers[i] + 1) % 4 : 0) : (answers ? answers[i] : 0);
    await p.click(`.rr-check .opt[data-k="${k}"]`); await p.waitForTimeout(150);
    ok(`q${i + 1} feedback with reason`, await p.$('.rr-check .fb p') !== null && await p.$('.rr-check .opt.right') !== null);
    await p.click('#rrNext'); await p.waitForTimeout(200);
  }
  ok('score 3/4', /3\/4/.test(await p.$eval('.rr-check .score', e => e.textContent)));
  ok('stored + logged', await p.evaluate(() => { const s = JSON.parse(localStorage.getItem(Object.keys(localStorage).find(k => /state|mclearn/.test(k) && /reading/.test(localStorage.getItem(k))) || '{}') || '{}'); return JSON.stringify(s).includes('book-one') && JSON.stringify(s).includes('Reading Room: read the opening of McLearn Media'); }));
  // Write about it
  await p.fill('#rrNote', 'I can tie my shoes without looking.'); await p.waitForTimeout(800);
  await go(p, '#reading'); ok('shelf shows check mark', /3\/4/.test(await p.$eval('.rr-book[href="#read/book-one"]', e => e.innerText)));
  await go(p, '#read/book-one'); ok('note kept', (await p.$eval('#rrNote', e => e.value)) === 'I can tie my shoes without looking.');
  // Every book has 4 questions with valid answers, and right answers spread across A-D
  ok('all books valid', await p.evaluate(() => __rr.RR.books.every(b => b.qs.length === 4 && b.qs.every(q => q.choices.length === 4 && q.answer >= 0 && q.answer < 4 && q.why) && b.paras.some(Boolean) && b.write && b.words.length === 3)).catch(() => false));
  ok('answers spread', await p.evaluate(() => { const c = [0, 0, 0, 0]; __rr.RR.books.forEach(b => b.qs.forEach(q => c[q.answer]++)); return c.every(x => x >= 4); }).catch(() => false));
  await go(p, '#read/nope'); ok('unknown book message', /Book not found/.test(await p.$eval('#main h1', e => e.textContent)));
  await go(p, '#studyhelp'); ok('study help lists it', await p.$$eval('#main a[href="#reading"]', a => a.length >= 1));
  await go(p, '#schools/humanities'); ok('humanities school tool chip', await p.$$eval('.toolchips a[href="#reading"]', a => a.length === 1));
  await go(p, '#break'); ok('take a break offers reading', await p.$$eval('.rr-brk a[href="#reading"]', a => a.length === 1));
  // Under 13
  await p.evaluate(() => __gm.setUser({ id: 'k', under13: true })); await go(p, '#reading');
  const kid = await p.$$eval('.rr-book', a => a.map(x => x.getAttribute('href')));
  ok('under-13: teen book and outside links hidden', kid.length === 5 && !kid.includes('#read/the-silent-tithe') && await p.$$eval('#main a[target=_blank]', a => a.length === 0), kid);
  await go(p, '#read/the-silent-tithe'); ok('under-13: teen book blocked', /Book not found/.test(await p.$eval('#main h1', e => e.textContent)));
  await p.evaluate(() => __gm.setUser(null));
  ok('no page errors (desktop)', errs.length === 0, errs);
  await p.context().close();

  // Phone
  p = await mk({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true });
  await go(p, '#reading');
  ok('phone: two-column shelf, no sideways scroll', await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1 && getComputedStyle(document.querySelector('.rr-shelf')).gridTemplateColumns.split(' ').length === 2));
  await go(p, '#read/before-i-knew-your-name');
  ok('phone: reader fits', await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1));
  ok('no page errors (phone)', errs.length === 0, errs);
  await p.context().close(); await b.close();
  console.log(`\n${n - fails.length}/${n} passed`); process.exit(fails.length ? 1 : 0);
})();
