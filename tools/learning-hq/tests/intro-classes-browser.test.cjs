/* Actual isolated browser acceptance, run with local Playwright/Chromium (no live-site interactions).
   Start python -m http.server 8778; node tools/learning-hq/tests/intro-classes-browser.test.cjs */
'use strict';
const {chromium}=require('playwright'),assert=require('node:assert/strict');
const base=process.env.MCLEARN_BASE||'http://127.0.0.1:8778/';
if(!/^https?:\/\/(127\.0\.0\.1|localhost)(:\d+)?\/$/.test(base))throw Error('Local review URL only');
(async()=>{const browser=await chromium.launch({headless:true,executablePath:process.env.CHROME_BIN||undefined,args:['--no-sandbox']});let count=0;
const ctx=await browser.newContext({viewport:{width:390,height:844},reducedMotion:'reduce'});const page=await ctx.newPage();const errors=[];page.on('pageerror',e=>errors.push(String(e)));await page.route('**/*',r=>r.request().url().startsWith(base)?r.continue():r.abort());
await page.goto(base+'learn/electives.html');const D=await page.evaluate(()=>JSON.parse(document.getElementById('d').textContent));assert.equal(D.length,45);
const route=async hash=>{await page.evaluate(h=>location.hash=h,hash);await page.waitForTimeout(30)};
const answer=async (n,right)=>{await page.locator('#applied').check();for(let i=0;i<n;i++)await page.locator('input[name="q'+i+'"][value="'+(i<right?0:1)+'"]').check();await page.locator('#t button').click();await page.locator('#end h2').waitFor()};
for(const c of D){
 await route(c.id+'/3');assert((await page.locator('h1').innerText()).includes('First, pass'));
 for(let i=0;i<3;i++){
  await route(c.id+'/'+i);assert.equal(await page.locator('fieldset').count(),5);assert.equal(await page.locator('.visual .step').count(),3);await page.locator('#visNext').click();assert((await page.locator('#visCount').innerText()).includes('2 of 3'));
  await answer(5,c.s?5:4);assert((await page.locator('#end h2').innerText()).includes(c.s?'Excellence':'Passed'));count++;
 }
 await route(c.id+'/3');assert.equal(await page.locator('fieldset').count(),10);await answer(10,c.s?10:8);assert(await page.locator('#end .go-next a').count()>0);count++;
}
for(const w of [320,390,768,1280]){await page.setViewportSize({width:w,height:844});await route('adn/0');const x=await page.evaluate(()=>[document.documentElement.scrollWidth,document.documentElement.clientWidth]);assert(x[0]<=x[1]+1);count++}
await page.goto(base+'learn/#course-cna');await page.locator('.intro-prior').waitFor();assert(await page.locator('.intro-prior a[href="electives.html#patient_safety"]').count());await page.goto(base+'learn/#course-rn');await page.locator('.intro-prior').waitFor();assert(await page.locator('.intro-prior a[href="electives.html#rn"]').count());
await page.goto(base+'learn/electives.html#adn');assert((await page.locator('main').innerText()).includes('All three units and final passed.'));
assert.deepEqual(errors,[]);console.log('PASS '+count+' actual intro class/browser checks, 45 finals, routes and viewport tests.');await browser.close()})().catch(e=>{console.error(e);process.exitCode=1});
