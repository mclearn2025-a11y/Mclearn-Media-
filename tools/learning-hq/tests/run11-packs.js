// Downloadable study packs: the hub page, the HTML pack, flashcards CSV and questions CSV. Needs the app served on :8788 (or set U).
const { chromium } = require(process.env.PW || 'playwright');
const fs = require('fs');
const U = process.env.U || 'http://127.0.0.1:8788/learn/';
const ok = (c, m) => { console.log((c ? 'ok   ' : 'FAIL ') + m); if (!c) process.exitCode = 1; };
(async () => {
  const b = await chromium.launch(), ctx = await b.newContext({viewport:{width:1280, height:900}, acceptDownloads:true}), p = await ctx.newPage(), errs = [];
  p.on('pageerror', e => errs.push(e.message));
  await p.addInitScript(() => { localStorage.setItem('mclearn_learning_headquarters_v1', JSON.stringify({tourDone:true, name:'Ada'})); localStorage.setItem('mclearn_tour_v1', '1'); });
  const go = async h => { await p.goto(U + '#' + h); await p.waitForTimeout(1500); await p.evaluate(() => document.querySelectorAll('.modal.tour').forEach(m => m.remove())); };
  const grab = async sel => { const [d] = await Promise.all([p.waitForEvent('download'), p.click(sel)]); const f = await d.path(); return [d.suggestedFilename(), fs.readFileSync(f, 'utf8')]; };

  await go('packs'); const links = await p.$$eval('#main a[href^="#pack-"]', a => a.length); ok(links >= 16, 'hub lists every full course (' + links + ')');
  await go('course-for890'); ok(!!(await p.$('#main a[href="#pack-for890"]')), 'course page links to its study pack');
  await go('pack-for890'); ok(/study pack/.test(await p.textContent('h1')), 'pack page opens');
  let [name, html] = await grab('[data-act=packDl]');
  ok(name === 'mclearn-for890-study-pack.html', 'pack file name');
  ok((html.match(/<section class="lesson" id="l\d+"/g) || []).length === 34, 'all 34 lessons included');
  ok(/id="glossary"/.test(html) && /id="written"/.test(html) && /id="key"/.test(html), 'glossary, written tasks and answer key included');
  ok(((html.split('id="practice"')[1] || '').split('id="key"')[0].match(/<li>/g) || []).length >= 50, 'practice set has 50 questions');
  ok(!/<script/i.test(html), 'pack has no scripts');
  // render the pack itself
  const q = await ctx.newPage(); const perr = []; q.on('pageerror', e => perr.push(e.message));
  await q.setContent(html); ok((await q.$$('h2')).length > 5 && !perr.length, 'pack opens as a page');
  await p.uncheck('[data-k=lessons]'); await p.waitForTimeout(300); await p.selectOption('#pkn', '25');
  [, html] = await grab('[data-act=packDl]'); ok(!/id="l0"/.test(html) && ((html.split('id="practice"')[1] || '').split('id="key"')[0].match(/<li>/g) || []).length >= 25, 'parts and size options respected');
  let csv; [name, csv] = await grab('[data-act=packCards]'); ok(name.endsWith('flashcards.csv') && csv.split('\r\n').length > 50 && /^﻿"Front","Back","Lesson"/.test(csv), 'flashcards CSV');
  [name, csv] = await grab('[data-act=packQs]'); ok(csv.split('\r\n').length === 1001, 'questions CSV has all 1,000 questions');
  await go('pack-act'); [, html] = await grab('[data-act=packDl]'); ok(/Answer key/.test(html), 'ACT pack builds (passage course)');
  await go('pack-music'); await p.check('[data-k=lessons]'); await p.waitForTimeout(300); [, html] = await grab('[data-act=packDl]'); ok(/id="l23"/.test(html) && !/id="written"/.test(html), 'original course pack builds without written tasks');
  await p.setViewportSize({width:390, height:844}); await go('pack-for890'); ok((await p.evaluate(() => document.documentElement.scrollWidth)) <= 392, 'no sideways scroll on a phone');
  ok(!errs.length, 'no page errors' + (errs.length ? ': ' + errs.join(' | ') : ''));
  await b.close();
})();
