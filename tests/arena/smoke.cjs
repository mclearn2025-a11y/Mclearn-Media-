const {chromium}=require('playwright'),assert=require('node:assert/strict');
(async()=>{
const b=await chromium.launch({headless:true,executablePath:process.env.CHROME_BIN||'/usr/bin/chromium',args:['--no-sandbox']});
const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:1});
const errors=[];p.on('pageerror',e=>errors.push(e.message));
await p.route('**/*',route=>route.request().url().startsWith('http://127.0.0.1:8765')?route.continue():route.abort());
await p.goto('http://127.0.0.1:8765/arena/',{waitUntil:'domcontentloaded'});
await p.waitForFunction(()=>!!window.McShared?.go&&document.body.dataset.view==='lobby');
const entries=await p.evaluate(()=>window.McShared.catalog.map(x=>x.v));
assert.equal(new Set(entries).size,entries.length);console.log('Catalog entries',entries.length);
assert(entries.includes('fishfry')&&entries.includes('porchlight')&&entries.includes('blockline'));
await p.locator('.southern-welcome').screenshot({path:'/tmp/arena-hero.png'});
await p.screenshot({path:'/tmp/arena-mobile.png',fullPage:false});
const open=async(v)=>{await p.evaluate(v=>window.McShared.go(v),v);assert.equal(await p.locator('body').getAttribute('data-view'),v);await p.locator('#view-'+v+' [data-mode=custom]').click();await p.locator('#v8rounds-'+v).selectOption('3');await p.locator('#view-'+v+' [data-start]').click()};
const finish=async(v)=>{await p.locator('#view-'+v+' [data-next]').click()};
await open('fishfry');
for(let i=0;i<3;i++){let receipt=await p.locator('.southern-receipt').innerText();let m=receipt.match(/(\d+) fish plates? × \$(\d+)/),tea=receipt.match(/Sweet tea \$(\d+)/),paid=receipt.match(/Paid: \$(\d+)/);assert(m&&paid);let correct=+paid[1]-m[1]*m[2]-(tea?+tea[1]:0);await p.locator('[data-change="'+correct+'"]').click();await finish('fishfry')}
assert.match(await p.locator('#view-fishfry .v8-score').innerText(),/100/);console.log('Fish Fry 3 correct rounds, final 100');
await open('blockline');
for(let i=0;i<3;i++){const clues=await p.locator('.southern-clues li').allTextContents();const pairs=clues.map(c=>c.match(/^(.*?) performs immediately before (.*?)\.$/).slice(1));const next=new Map(pairs), end=new Set(pairs.map(x=>x[1]));let name=pairs.find(x=>!end.has(x[0]))[0];for(let k=0;name;k++){assert(k<6);await p.locator('[data-act] button').filter({hasText:new RegExp('^'+name+'$')}).click();name=next.get(name)}await p.locator('[data-submit]').click();await finish('blockline')}
assert.match(await p.locator('#view-blockline .v8-score').innerText(),/100/);console.log('Block Party lineup solved 3 rounds');
await open('porchlight');
for(let i=0;i<3;i++){let st=await p.locator('.southern-route button').evaluateAll(bs=>bs.map(b=>b.className));let n=Math.sqrt(st.length),q=[[0,[]]],seen=new Set([0]),solution;
while(q.length){let [pos,arr]=q.shift();if(pos===st.length-1){solution=arr;break}let r=Math.floor(pos/n),c=pos%n;for(let j of [r>0?pos-n:-1,r<n-1?pos+n:-1,c>0?pos-1:-1,c<n-1?pos+1:-1])if(j>=0&&st[j]!=='blocked'&&!seen.has(j)){seen.add(j);q.push([j,[...arr,j]])}}
assert.equal(solution.length,2*(n-1));for(let j of solution)await p.locator('.southern-route [data-cell="'+j+'"]').click();await finish('porchlight')}
assert.match(await p.locator('#view-porchlight .v8-score').innerText(),/100/);console.log('Porchlight shortest route 3 rounds');
await p.evaluate(()=>window.McShared.go('court'));assert.equal(await p.locator('#view-court [data-mode=trinity]').count(),0);assert.equal(await p.locator('#view-court [data-mode=tournament]').count(),0);await p.locator('#view-court [data-start]').click();await p.locator('[data-done]').click();await p.locator('[data-done]').click();await p.locator('[data-vote="0"]').click();assert.match(await p.locator('#view-court .v8-session').innerText(),/1 – 0/);console.log('Court jury score and modes pass');
for(const v of ['chess','dominoes','spades','bidwhist','showdown','ttt']){await p.evaluate(v=>window.McShared.go(v),v);assert.equal(await p.locator('body').getAttribute('data-view'),v)}
console.log('Six legacy game views open');
await p.evaluate(()=>window.McShared.go('lobby'));assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true);await p.screenshot({path:'/tmp/arena-mobile.png'});
await p.setViewportSize({width:1280,height:800});await p.screenshot({path:'/tmp/arena-desktop.png'});assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true);
console.log('Page errors',errors);assert.deepEqual(errors,[]); await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
