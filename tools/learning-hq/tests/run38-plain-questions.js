// Opens every lesson that has plain-words questions on a phone screen and checks both wordings against the source files.
// Serve learn/ on :8799 first. Usage: node run38-plain-questions.js
const {chromium}=require(process.env.PW||'/opt/npm-tools/node_modules/playwright'),fs=require('fs'),path=require('path'),R=path.join(__dirname,'../../..');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']}),p=await b.newPage({viewport:{width:390,height:664}}),er=[],bad=[];p.on('pageerror',e=>er.push(e.message));p.on('console',m=>m.type()==='error'&&!/Failed to load|ERR_/.test(m.text())&&er.push(m.text()));
await p.addInitScript(()=>localStorage.setItem('mclearn_tour_v1','1'));await p.goto('http://localhost:8799/index.html');await p.waitForTimeout(2500);
const P={};let c,last;for(const l of fs.readdirSync(path.join(__dirname,'../source')).filter(f=>/^qa-.*\.txt$/.test(f)).map(f=>fs.readFileSync(path.join(__dirname,'../source',f),'utf8')).join('').split('\n')){if(!l)last==='Q'&&(P[c][P[c].length-1].Q+='\n');else if(l[0]==='@')P[c=l.slice(1)]=[];else if(l.startsWith('G '))P[c].push({G:l.slice(2),c:[]});else{const x=P[c][P[c].length-1];if(/^[ETAQ] /.test(l)){x[l[0]]=l.slice(2);last=l[0]}else if(/^[*-] /.test(l)){const s=l[0]==='*'?' = ':' > ',k=l.indexOf(s);x.c.push([l[0]==='*',l.slice(2,k),l.slice(k+3)]);last='c'}else x.Q+='\n'+l}}
const N=s=>String(s).replace(/\s+/g,' ').trim(),txt=()=>p.evaluate(()=>{const m=document.querySelector('#main').cloneNode(true);m.querySelectorAll('.term-def').forEach(x=>x.remove());return m.textContent.replace(/\s+/g,' ')});let n=0;
for(const k in P){const ls=JSON.parse(fs.readFileSync(`${R}/learn/courses/${k}.json`)).units.flatMap(u=>u.lessons);for(let i=0;i<ls.length;i++){const x=P[k][i],o=ls[i],q=o.quiz[0];n++;
 await p.evaluate(h=>location.hash=h,`#lesson-${k.replace(/_/g,'-')}-${i}`);await p.waitForFunction(t=>document.querySelector('.pw-bar')&&document.querySelector('#main h1')?.textContent.includes(t),o.title,{timeout:9000}).catch(()=>bad.push([k,i,'open']));
 let t=await txt();const miss=(w,A)=>A.forEach(s=>{if(!t.includes(N(s)))bad.push([k,i,w,N(s).slice(0,60)])});
 miss('plain',[x.E,x.T,x.Q,...x.c.map(a=>a[1])]);if(t.includes(N(q.q))&&N(q.q)!==N(x.Q))bad.push([k,i,'old question still showing']);if(/undefined|\[object/.test(t))bad.push([k,i,'undefined']);
 await p.evaluate(()=>document.querySelector('.pw-bar [data-k="1"]').click());t=await txt();miss('original',[o.example,o.practice[0].task,q.q,...q.choices]);
 await p.evaluate(()=>document.querySelector('.pw-bar [data-k="0"]').click());
 // tap a wrong choice, then look for the reasons
 const w=x.c.findIndex(a=>!a[0]),r=x.c.find(a=>a[0]);const hit=await p.evaluate(s=>{const e=[...document.querySelectorAll('#qc button')].find(b=>b.textContent.replace(/\s+/g,' ').includes(s));if(!e)return false;e.click();return true},N(x.c[w][1]));if(!hit)bad.push([k,i,'no choice button']);
 t=await txt();miss('reasons',[r[2],x.c[w][2]]);}}
console.log(n,'lessons, problems',bad.length,JSON.stringify(bad.slice(0,10)),'errors',[...new Set(er)].slice(0,4));
await b.close();process.exitCode=bad.length||er.length?1:0})()
