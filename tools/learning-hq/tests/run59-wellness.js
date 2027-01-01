/* Wellness school, Wellness Center and the accessibility panel, in a real browser at desktop and phone size. */
const pw = require(process.env.PW || 'playwright'), fs = require('fs'); const B = process.env.BASE || 'http://127.0.0.1:8099/learn/';
const AXE = process.env.AXE && fs.existsSync(process.env.AXE) ? fs.readFileSync(process.env.AXE, 'utf8') : '';
let bad = 0, n = 0; const ok = (m, v, x) => { n++; if (!v) { bad++; console.log('FAIL', m, x === undefined ? '' : JSON.stringify(x).slice(0, 700)); } else console.log('ok', m); };
(async () => {
  const b = await pw.chromium.launch({executablePath:process.env.CHROME || '/usr/bin/google-chrome', args:['--no-sandbox']});
  for (const [name, vp] of [['desk', {width:1280, height:860}], ['phone', {width:360, height:780}]]) {
    const c = await b.newContext({viewport:vp, serviceWorkers:'block', bypassCSP:true}), p = await c.newPage(), errs = [], out = []; p.on('pageerror', e => errs.push(e.message)); p.on('request', r => { if (!r.url().startsWith('http://127.0.0.1') && !/^(data|blob):/.test(r.url())) out.push(r.url()); });
    const go = async h => { await p.goto(B + '#' + h); await p.waitForTimeout(900); };
    const wide = () => p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
    const axe = async m => { if (!AXE) return; await p.evaluate(AXE); const r = await p.evaluate(() => axe.run(document, {runOnly:['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa']}).then(r => r.violations.map(v => [v.id, v.nodes.length, v.nodes[0].target.join(' ')]))); ok(name + ' axe ' + m, !r.length, r); };
    await p.goto(B + 'index.html'); await p.waitForTimeout(1200);
    for (const h of ['schools', 'schools/wellness', 'course-mental-wellness', 'course-substance-recovery', 'course-autism', 'wellcenter', 'wellcenter/safety', 'wellcenter/well', 'wellcenter/two', 'wellcenter/breathe', 'wellcenter/talk', 'wellcenter/myth', 'wellcenter/craving', 'wellcenter/visit', 'wellcenter/team', 'gethelp']) {
      await go(h); const t = await p.textContent('main'); ok(`${name} ${h} draws`, t.length > 200 && !/undefined|\[object/.test(t), t.slice(0, 200)); ok(`${name} ${h} fits`, (await wide()) <= 1, await wide()); await axe(h);
      if (/^wellcenter|^course-(men|sub)/.test(h)) ok(`${name} ${h} shows 988`, await p.locator('main a[href="tel:988"]').first().isVisible());
    }
    /* always open lessons, for a brand new learner */
    const D = id => JSON.parse(fs.readFileSync(__dirname + `/../../../learn/courses/${id}.json`, 'utf8')).units.flatMap(u => u.lessons).map(l => l.title), at = (id, t) => D(id).indexOf(t);
    const locked = async (slug, id, t) => { await go(`lesson-${slug}-${at(id, t)}`); await p.waitForTimeout(500); return [await p.locator('.gt-lock').count() > 0, await p.textContent('main h1')]; };
    for (const [slug, id, ts] of [['mental-wellness', 'mental_wellness', ['Warning signs and 988', 'Five steps to help someone', 'When and how to ask for help', 'Your safety and wellness plan']], ['substance-recovery', 'substance_recovery', ['Overdose: see it and act', 'Safe withdrawal', 'How both are treated', 'The first conversation']]]) for (const t of ts) { const r = await locked(slug, id, t); ok(`${name} always open: ${t}`, !r[0] && r[1].includes(t), r); }
    ok(name + ' other lessons still need a pass', (await locked('mental-wellness', 'mental_wellness', D('mental_wellness')[3]))[0] && (await locked('substance-recovery', 'substance_recovery', D('substance_recovery')[3]))[0]);
    await go(`lesson-substance-recovery-${at('substance_recovery', 'Overdose: see it and act')}`); ok(name + ' overdose lesson reads', /naloxone/i.test(await p.textContent('main')) && (await wide()) <= 1, await wide()); await axe('overdose lesson');
    /* typed text stays private until the person says to save */
    await go('wellcenter/safety'); await p.fill('#wc-s4', 'PRIVATE-TEXT-77'); const has = () => p.evaluate(() => Object.keys(localStorage).filter(k => (localStorage.getItem(k) || '').includes('PRIVATE-TEXT-77')));
    ok(name + ' nothing saved by default', (await has()).length === 0); await p.check('[data-act=wcKeep]'); ok(name + ' saved only under its own key', JSON.stringify(await has()) === '["mclearn_wellness_v1"]', await has());
    await p.reload(); await p.waitForTimeout(900); ok(name + ' comes back after a reload', await p.inputValue('#wc-s4') === 'PRIVATE-TEXT-77'); await p.click('[data-act=wcErase]'); await p.waitForTimeout(200); const y = p.locator('dialog[open] button, [role=dialog] button, [role=alertdialog] button').filter({hasText:/yes|erase|ok|continue|go ahead/i}); if (await y.count()) await y.first().click(); await p.waitForTimeout(400); ok(name + ' erase really erases', (await has()).length === 0 && await p.inputValue('#wc-s4') === '');
    await go('wellcenter/two'); await p.fill('#wcm', '4'); await p.fill('#wcc', '7'); await p.click('[data-act=wcLog]'); ok(name + ' two-number check writes a row', await p.locator('main table tbody tr').count() === 1);
    await go('wellcenter/talk'); await p.click('[data-k=friend]'); for (const i of [1, 0, 0]) await p.click(`.wc-says button >> nth=${i}`); ok(name + ' practice talk reaches a good end', /You opened a door/.test(await p.textContent('main')));
    await go('wellcenter/myth'); await p.click('[data-act=wcMyth][data-v="0"]'); ok(name + ' myth card explains', /Right\./.test(await p.textContent('main')));
    /* accessibility panel */
    await go('home'); const btn = p.locator('#mla-open, [data-mla-open], .mla-btn').first(); ok(name + ' access button is there', await btn.count() === 1);
    await p.keyboard.press('Alt+a'); await p.waitForTimeout(300); const dlg = p.getByRole('dialog').filter({hasText:/How do you want to use this/i}); ok(name + ' Alt+A opens the choices', await dlg.count() > 0 && await dlg.first().isVisible()); await axe('access panel'); ok(name + ' panel fits', (await wide()) <= 1, await wide());
    if (process.env.SHOT) await p.screenshot({path:`${process.env.SHOT}/access-${name}.png`}); await p.keyboard.press('Escape'); await p.waitForTimeout(200); ok(name + ' Escape closes it', !(await dlg.count()) || !(await dlg.first().isVisible()));
    for (const z of [150, 200]) { await p.evaluate(z => MLAccess.set({size:z}), z); await p.waitForTimeout(300); for (const h of ['home', 'wellcenter', 'course-substance-recovery']) { await go(h); ok(`${name} ${h} at ${z}% has no sideways scroll`, (await wide()) <= 2, await p.evaluate(() => [...document.querySelectorAll('main *')].filter(e => e.getBoundingClientRect().right > innerWidth + 2 && e.getBoundingClientRect().width).slice(0, 8).map(e => e.tagName + '.' + (e.className.baseVal ?? e.className) + ' ' + Math.round(e.getBoundingClientRect().right)))); } } await p.evaluate(() => MLAccess.set({size:100}));
    await p.evaluate(() => MLAccess.caption('Caption test sentence.')); 
    if (process.env.SHOT) for (const h of ['schools/wellness', 'course-substance-recovery', 'wellcenter', 'wellcenter/talk']) { await go(h); await p.screenshot({path:`${process.env.SHOT}/${h.replace('/', '-')}-${name}.png`}); }
    ok(name + ' no page errors', !errs.length, errs); ok(name + ' nothing sent to another site', !out.length, out); await c.close();
  }
  await b.close(); console.log(`run59: ${n - bad} of ${n} passed`); process.exit(bad ? 1 : 0);
})();
