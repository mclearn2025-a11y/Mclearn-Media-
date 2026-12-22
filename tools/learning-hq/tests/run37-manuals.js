// Builds the student and instructor manual for every course, language and K-12 subject and checks them.
// Serve learn/ on :8799 first. Usage: node run37-manuals.js [outdir]   (outdir: also save a few files to look at)
const {chromium}=require(process.env.PW||'/opt/npm-tools/node_modules/playwright'),fs=require('fs'),path=require('path');
(async()=>{const out=process.argv[2],b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']}),p=await b.newPage({viewport:{width:390,height:664}}),er=[];p.on('pageerror',e=>er.push(e.message));p.on('console',m=>m.type()==='error'&&!/Failed to load|ERR_/.test(m.text())&&er.push(m.text()));
await p.addInitScript(()=>{localStorage.setItem('mclearn_tour_v1','1');const o=URL.createObjectURL;window.__f=[];URL.createObjectURL=x=>{if(x.type&&x.type.startsWith('text/html')){x.text().then(t=>window.__f.push(t));}return o.call(URL,x)};HTMLAnchorElement.prototype.click=function(){}});
await p.goto('http://localhost:8799/index.html#manuals');await p.waitForSelector('[data-act="mnDl"]',{timeout:30000});
const get=async k=>p.evaluate(async k=>{window.__f=[];document.querySelector(`[data-act="mnDl"][data-k="${k}"]`).click();for(let i=0;i<1200;i++){await new Promise(r=>setTimeout(r,25));if(window.__f.length)return window.__f[0]}return ''},k);
const ug=await get('user');const links=await p.$$eval('#main details a',a=>a.map(x=>x.getAttribute('href')));let bad=0,n=0;const flag=(h,m)=>{bad++;if(bad<40)console.log('BAD',h,m)};
if(ug.length<8000)flag('user guide','short');if(out)fs.writeFileSync(path.join(out,'user.html'),ug);
const vis=h=>h.replace(/<style[\s\S]*?<\/style>/g,'').replace(/<[^>]+>/g,' ');
for(const h of links){await p.evaluate(h=>location.hash=h,h);await p.waitForFunction(h=>location.hash===h&&document.querySelector('[data-act="mnDl"][data-k="teacher"]')&&document.querySelector('[data-act="mnDl"][data-k="teacher"]').dataset.key===h.replace(/^#manuals?[-/]/,''),h,{timeout:20000}).catch(()=>flag(h,'screen did not open'));
 const s=await get('student'),t=await get('teacher');n++;const vs=vis(s),vt=vis(t);
 for(const[k,v]of[['student',vs],['teacher',vt]]){const m=(k==="student"?s:t).match(/.{0,30}(>\s*(undefined|NaN)\s*<|\[object |%chart).{0,20}/);if(m)flag(h,k+': '+m[0]);if(v.length<5000)flag(h,k+' short '+v.length)}
 const ls=(s.match(/class="page mles"/g)||[]).length,lt=(t.match(/class="page mles"/g)||[]).length;if(!ls||ls!==lt)flag(h,`lessons ${ls}/${lt}`);
 if(/class="anskey"|class="key"/.test(s))flag(h,'answers in the student manual');
 const asks=(s.match(/<div class="ask"><b>\d/g)||[]).length,keys=[...t.matchAll(/<ol class="key">([\s\S]*?)<\/ol>(?=<)/g)].reduce((a,m)=>a+(m[1].match(/<li>(?:<i>Read aloud[^<]*<\/i> )?<b>/g)||[]).length,0);if(asks!==keys)flag(h,`questions ${asks} but answers ${keys}`);
 if(out&&/hipaa|sat$|lang-es|lang-ar|k12-K-math|k12-9-math|k12-3-ela|k12-2-spell|praxis5205/.test(h)){const f=h.replace(/\W+/g,'_');fs.writeFileSync(path.join(out,f+'_s.html'),s);fs.writeFileSync(path.join(out,f+'_t.html'),t)}}
console.log(`${n} subjects, ${n*2} manuals, problems ${bad}`,[...new Set(er)].slice(0,5));await b.close();process.exitCode=bad||er.length?1:0})()
