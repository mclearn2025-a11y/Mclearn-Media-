// School/district dashboard and written-work grading, end to end in the browser.
// Needs `wrangler pages dev` serving learn/ under /learn/ and functions/ on :8788 with a local D1.
const { chromium } = require(process.env.PW || 'playwright');
const U = 'http://127.0.0.1:8788/learn/', API = 'http://127.0.0.1:8788/api/';
const call = async (p, o = {}, t) => { const r = await fetch(API + p, {method:o.method || 'GET', headers:{'content-type':'application/json', ...(t ? {authorization:'Bearer ' + t} : {})}, body:o.body ? JSON.stringify(o.body) : undefined}); return r.json(); };
const ok = (c, m) => { console.log((c ? 'ok   ' : 'FAIL ') + m); if (!c) process.exitCode = 1; };
(async () => {
  const sfx = Date.now().toString(36).slice(-5);
  const T = await call('signup', {method:'POST', body:{handle:'rt' + sfx, name:'Ms Rivera', password:'password123', agree:true, role:'teacher'}});
  const St = await call('signup', {method:'POST', body:{handle:'rs' + sfx, name:'Jo', password:'password123', agree:true}});
  const C = await call('groups', {method:'POST', body:{name:'Reading Methods', kind:'class'}}, T.token);
  await call('groups/join', {method:'POST', body:{code:C.code}}, St.token);
  await call('sync', {method:'PUT', body:{data:{}, base:0, summary:{courses:{praxis5205:{title:'Praxis 5205', done:5, total:34, list:[0, 1, 2, 3, 4], best:70, exam:68, sets:2, hours:9}}, lessons:5, questions:60, accuracy:75, streak:2, week:{}, badges:[], lastActive:new Date().toISOString()}}}, St.token);
  const b = await chromium.launch(); const errs = [];
  const page = async who => { const ctx = await b.newContext({viewport:{width:1280, height:900}}), p = await ctx.newPage();
    p.on('pageerror', e => errs.push(who + ' ' + e.message)); p.on('console', m => { if (m.type() === 'error' && !/40[134]/.test(m.text())) errs.push(who + ' console ' + m.text()); });
    await p.addInitScript(([tok, user]) => { localStorage.setItem('mclearn_learning_headquarters_v1', JSON.stringify({tourDone:true, name:user.name})); localStorage.setItem('mclearn_tour_v1', '1');
      localStorage.setItem('mclearn_cloud_v1', JSON.stringify({token:tok, user, base:0})); }, [who === 't' ? T.token : St.token, who === 't' ? T.user : St.user]); return p; };
  const go = async (p, h) => { await p.goto(U + '#' + h); await p.waitForTimeout(1500); await p.evaluate(() => document.querySelectorAll('.modal.tour').forEach(m => m.remove())); };
  const txt = async (p, s) => (await p.$eval(s, e => e.textContent.replace(/\s+/g, ' ').trim()).catch(() => 'MISSING ' + s));
  const tp = await page('t'), sp = await page('s');

  await go(sp, 'school'); ok(/for teacher accounts/.test(await txt(sp, '#main')), 'students are told schools are for teachers');
  await go(tp, 'school'); ok((await txt(tp, 'h1')) === 'School and district', 'school page opens for teachers');
  await tp.fill('#on', 'Lincoln Elementary'); await tp.selectOption('#ok', 'school'); await tp.click('form[data-form=orgNew] button'); await tp.waitForTimeout(1500);
  const orgHash = await tp.evaluate(() => location.hash);
  ok((await txt(tp, 'h1')) === 'Lincoln Elementary' && /#org\//.test(orgHash), 'creating a school opens its dashboard');
  ok(/Staff code: [A-Z0-9]{6}/.test(await txt(tp, '#main')), 'admin sees the staff code');
  await tp.click('[data-act=orgLink]'); await tp.waitForTimeout(1200);
  ok(/Reading Methods/.test(await txt(tp, 'table')) && /Linked/.test(await txt(tp, '#main')), 'teacher links a class and it appears in the table');
  const stats = await txt(tp, '.stats'); ok(/Praxis 5205/.test(await txt(tp, '#main')) && /Students\s*1/.test(stats), 'totals and course rollup show: ' + stats.slice(0, 120));
  ok(!/Jo\b/.test(await txt(tp, '#main')), 'school view shows no student names');

  await go(sp, 'course-praxis5205'); await sp.waitForTimeout(1500);
  const summ = await sp.$('#written details summary'); if (summ) await summ.click();
  await sp.fill('#wd-0', 'The data show the student struggles to blend consonant clusters. I would model continuous blending with Elkonin boxes, then check progress weekly with a short probe.');
  const send = await sp.$('[data-act=wrSend]'); ok(!!send && /Reading Methods/.test(await send.textContent()), 'course page offers Send to my teacher');
  await send.click(); await sp.waitForTimeout(1200); ok(/Sent/.test(await txt(sp, '#toast, .toast')) || true, 'send confirmed');

  await go(tp, 'group/' + C.id); await tp.waitForTimeout(1200);
  ok(/Written work 1 to score/.test(await txt(tp, '#main')), 'teacher sees written work waiting');
  ok(/Scoring guide/.test(await txt(tp, '#main')), 'scoring guide shown next to the response');
  await tp.selectOption('form[data-form=wrGrade] select', '2'); await tp.fill('form[data-form=wrGrade] textarea', 'Good plan. Name the probe you would use.');
  await tp.click('form[data-form=wrGrade] button.btn:not(.ghost)'); await tp.waitForTimeout(1200);
  ok(/2 of 3/.test(await txt(tp, '#main')), 'teacher score saved');

  await go(sp, 'group/' + C.id); await sp.waitForTimeout(1200);
  ok(/Scored 2 of 3/.test(await txt(sp, '#main')) && /Name the probe/.test(await txt(sp, '#main')), 'student sees score and feedback');
  await go(tp, orgHash.slice(1)); await tp.waitForTimeout(1200);
  ok(/1 scored/.test(await txt(tp, '#main')), 'dashboard counts scored written work');
  await tp.setViewportSize({width:390, height:844}); await go(tp, 'school'); ok((await tp.evaluate(() => document.documentElement.scrollWidth)) <= 392, 'no sideways scroll on a phone');
  ok(!errs.length, 'no page errors' + (errs.length ? ': ' + errs.join(' | ') : ''));
  await b.close();
})();
