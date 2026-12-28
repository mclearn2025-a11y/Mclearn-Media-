// Deterministic checks for the Showtime layer content: every Potato Salad mystery has exactly one matching cook,
// at every difficulty, across many random deals; question pools are well formed.
const fs=require('node:fs'),vm=require('node:vm'),path=require('node:path'),assert=require('node:assert/strict');
const src=fs.readFileSync(path.join(__dirname,'../../arena/arena-v8.js'),'utf8');
const grab=n=>{const i=src.indexOf('const '+n+'=');const j=src.indexOf('];',i)+1;return vm.runInNewContext(src.slice(i+('const '+n+'=').length,j))};
const cooks=grab('cooks');
const fn=src.slice(src.indexOf(' function deduction('),src.indexOf(' function numbers('));
let deals=0;
for(let lv=0;lv<3;lv++)for(let t=0;t<400;t++){
  let html='',hits=[],outcome=null,st={used:[]};
  const shuffle=a=>{a=[...a];for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
  const ctx={Math,cooks,shuffle,pick:a=>a[Math.floor(Math.random()*a.length)],st,difficulty:()=>lv,esc:String,
    used:pool=>{let c=pool.filter(x=>!st.used.includes(x));if(!c.length){st.used=[];c=pool}const it=c[Math.floor(Math.random()*c.length)];st.used.push(it);return it},
    result:(s,m)=>{outcome=s},stage:(k,m)=>{html=m;return {querySelectorAll:()=>[]}}};
  vm.createContext(ctx);vm.runInContext(fn+'\ndeduction()',ctx);
  const clues=[...html.matchAll(/<span>(.*?)<\/span>/g)].map(x=>x[1]);
  const opts=[...html.matchAll(/data-cook="(\d+)"/g)].map(x=>cooks[+x[1]]);
  const match=opts.filter(c=>clues.every(cl=>c.slice(1).includes(cl)));
  assert.equal(match.length,1,`level ${lv}: ${match.length} cooks match clues ${clues}`);deals++;
}
for(const n of ['topics','sayings','bible']){const a=grab(n);assert(a.length>=40);for(const q of a){assert.equal(q[1].length,4);assert.equal(new Set(q[1]).size,4);assert.equal(q[2],0)}}
console.log(`${deals} Potato Salad deals: exactly one matching cook every time; 3 question pools of 42 well formed.`);
