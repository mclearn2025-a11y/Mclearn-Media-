/* Lesson tests: every full course, question quality, pass / mastered / not yet / safety rules, warm-up, phone width. */
const {chromium}=require('playwright');const U=process.env.U||'http://127.0.0.1:8099/learn/';
let n=0,f=0;const ok=(c,m,x='')=>{n++;if(!c){f++;console.log('FAIL',m,x)}else console.log('ok  ',m,x)};
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});const cx=await b.newContext({viewport:{width:390,height:844},serviceWorkers:'block'});const p=await cx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto(U+'?lttest#home');await p.waitForFunction(()=>window.__lt);
const r=await p.evaluate(async()=>{const T=window.__lt,out={courses:0,lessons:0,ready:0,not:[],bad:[],sizes:{},fresh2:0,longest:0,asked:0,samples:[]};
 for(const c of T.courses()){const w=T.full(c);if(w)await w;if(!c.full)continue;out.courses++;
  for(let i=0;i<c.lessons.length;i++){out.lessons++;const st=c.format==='career-primer';if(st&&i<c.lessons.length-1){out.starter=(out.starter||0)+1;continue}if(!T.ready(c,i)){out.not.push(c.id+':'+i);continue}out.ready++;
   const P=T.pool(c,i),t=P.bank.length+P.term.length+P.quiz.length;out.sizes[Math.min(t,10)]=(out.sizes[Math.min(t,10)]||0)+1;
   const a=T.pick(c,i),d=T.pick(c,i);if(a.length!==(st?10:5)||new Set(a.map(x=>x.id)).size!==a.length)out.bad.push([c.id,i,'count']);
   if(d.some(x=>!a.some(y=>y.id===x.id)))out.fresh2++;
   if(new Set(a.map(x=>T.q(c,i,x).q)).size!==a.length)out.bad.push([c.id,i,'repeat']);
   for(const x of a){const q=T.q(c,i,x),L=q.choices.map(s=>String(s).trim().toLowerCase());out.asked++;if(new Set(L).size!==L.length)out.bad.push([c.id,i,'same choices',q.q]);if(!(q.answer in q.choices)||!q.explanation)out.bad.push([c.id,i,'key']);if(x.order.length!==q.choices.length)out.bad.push([c.id,i,'order']);
    if(x.t==='term'){out.terms=(out.terms||0)+1;if(q.choices[0].length>Math.max(...q.choices.slice(1).map(s=>s.length)))out.longest++;if(out.samples.length<400)out.samples.push([c.id,c.lessons[i].title,q.q,q.choices.join(' | ')])}}}}
 return out});
require('fs').writeFileSync('/tmp/lt-samples.json',JSON.stringify(r.samples));
console.log(JSON.stringify({...r,samples:undefined,not:r.not.slice(0,12),nNot:r.not.length,bad:r.bad.slice(0,8)}));
ok(r.bad.length===0,'no broken questions',r.bad.length);ok(r.not.length===0,'every full-course lesson and every starter course has a test',r.ready);ok(r.longest/r.terms<.3,'right term is longest about as often as chance (25%)',Math.round(100*r.longest/r.terms)+'%');
const go=async(h)=>{await p.goto(U+'?lttest#home');await p.waitForFunction(()=>window.__lt);await p.evaluate(h=>{location.hash=h},h);await p.waitForSelector('.vc-step[data-s=check]',{timeout:15000});await p.click('.vc-step[data-s=check]');await p.waitForSelector('#lt')};
const play=async(wrong)=>{await p.click('#lt [data-act=ltStart]');const N=await p.evaluate(()=>window.__lt.cur().list.length);for(let i=0;i<N;i++){await p.waitForSelector('#ltq');const k=await p.evaluate(w=>{const L=window.__lt.cur(),q=window.__lt.q(window.__lt.byId(L.c),L.li,L.list[L.i]);return w?(q.answer+1)%q.choices.length:q.answer},wrong.includes(i));await p.click(`#lt [data-act=ltAnswer][data-k="${k}"]`);await p.click('#ltnext')}await p.waitForSelector('#lt .score')};
const txt=()=>p.textContent('#lt');
const id=await p.evaluate(()=>{const c=window.__lt.byId('leadership');return c.slug});
await go(`lesson-${id}-0`);await play([0,1]);ok(/Review and retry/.test(await txt()),'3 of 5 is Review and retry');ok(await p.evaluate(()=>!(window.__lt.S().progress.leadership||{completed:[]}).completed.includes(0)),'not marked complete below 80');
await play([2]);ok(/You passed/.test(await txt())&&!/Excellence!/.test(await txt()),'4 of 5 passes');ok(await p.evaluate(()=>window.__lt.S().progress.leadership.completed.includes(0)),'lesson marked complete');
await play([]);ok(/Excellence!/.test(await txt()),'5 of 5 is Excellence');await play([0,1,2]);ok(await p.evaluate(()=>window.__lt.rec(window.__lt.byId('leadership'),0).best===100),'best score kept');ok(await p.evaluate(()=>window.__lt.S().progress.leadership.completed.includes(0)),'lower retake does not undo progress');
await p.reload();await p.waitForSelector('.vc-step[data-s=check]');await p.click('.vc-step[data-s=check]');await p.waitForSelector('#lt');ok(/Excellence/.test(await txt()),'saved after reload');
const js=await p.evaluate(()=>window.__lt.byId('jobsite_safety').slug);await go(`lesson-${js}-0`);await play([3]);ok(/One step left: safety/.test(await txt()),'safety miss blocks the pass');ok(await p.evaluate(()=>window.__lt.rec(window.__lt.byId('jobsite_safety'),0).best<80),'not passed yet');
await p.click('[data-act=ltSafety]');await p.waitForSelector('#ltq');const ans=()=>p.evaluate(()=>{const L=window.__lt.cur();return window.__lt.q(window.__lt.byId(L.c),L.li,L.list[0]).answer});await p.click(`#lt [data-act=ltAnswer][data-k="${await ans()}"]`);await p.click('#ltnext');await p.waitForSelector('#lt .score');ok(/You passed/.test(await txt())&&/4\/5/.test(await txt()),'safety fixed: passes at 4/5');
await go(`lesson-${id}-1`);await p.click('[data-act=ltWarm]');for(let g=0;g<5;g++){const k=await p.evaluate(()=>{const m=window.__lt.cur().m;return m.L.find(x=>!m.got.includes(x))});if(k===undefined)break;await p.click(`#lt .term[data-k="${k}"]`);await p.click(`#lt .def[data-k="${k}"]`)}ok(/All matched/.test(await txt()),'warm-up works');
await go('lesson-'+await p.evaluate(()=>window.__lt.byId('bloodborne').slug)+'-5');await play([]);ok(/10\/10/.test(await txt())&&/Excellence!/.test(await txt()),'starter course test: 10 questions');await play([1,2]);ok(/One step left: safety/.test(await txt()),'starter safety course: missed must-know questions block the pass');await go(`lesson-${id}-1`);await p.click('[data-act=ltWarm]');for(const w of[320,390,1280]){await p.setViewportSize({width:w,height:800});ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'no sideways scroll at '+w)}
await p.setViewportSize({width:390,height:844});await p.locator('#lt').screenshot({path:'/tmp/lt-warm.png'});await p.click('#lt [data-act=ltStart]');await p.waitForSelector('#ltq');await p.locator('#lt').screenshot({path:'/tmp/lt-q.png'});
ok(!errs.length,'no page errors',errs.join('|'));console.log(n-f+'/'+n);await b.close();process.exit(f?1:0)})();
