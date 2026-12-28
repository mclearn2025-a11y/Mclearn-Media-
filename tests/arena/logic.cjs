// Execute the actual v8-derived game routines with a minimal synthetic DOM.
// This is not a browser or device test.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const source=fs.readFileSync(require('node:path').join(__dirname,'../../arena/arena-v8.js'),'utf8');
const f=(a,b)=>source.slice(source.indexOf(' function '+a+'('),source.indexOf(' function '+b+'('));
function node(){return {children:[],dataset:{},style:{},disabled:false,textContent:'',innerHTML:'',setAttribute(){},append(n){this.children.push(n)},replaceChildren(){this.children=[]},focus(){},querySelector(sel){return sel==='button:not(:disabled)'?this.children.find(x=>!x.disabled):null}}}
function env(lv){let saved={}, outcome=null,html='', host,dom;
 const shuffle=a=>{a=[...a];for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
 const context={Math,Set,Array,Map,shuffle,difficulty:()=>lv,esc:String,document:{createElement:()=>node()},result:(score,msg)=>{outcome={score,msg}},
 stage:(kind,markup)=>{html=markup;saved={};host={querySelector:(key)=>{if(!saved[key])saved[key]=node();return saved[key]},querySelectorAll:(key)=>{assert.equal(key,'[data-change]');return [...html.matchAll(/data-change="(\d+)"/g)].map(x=>({...node(),dataset:{change:x[1]}}))}};return host}};
 vm.createContext(context);return {context,get html(){return html},get outcome(){return outcome},get saved(){return saved},get host(){return host}}
}
let count=0;
for(let lv=0;lv<3;lv++)for(let t=0;t<30;t++){
 let e=env(lv),choices;const original=e.context.stage;e.context.stage=(...args)=>{const h=original(...args),q=h.querySelectorAll;h.querySelectorAll=(...a)=>(choices=q(...a));return h};
 vm.runInContext(f('change','route')+'\nchange()',e.context);
 let m=e.html.match(/(\d+) fish plates? × \$(\d+)/),tea=e.html.match(/Sweet tea \$(\d+)/),paid=e.html.match(/Paid: \$(\d+)/);
 const correct=+paid[1]-m[1]*m[2]-(tea?+tea[1]:0);let ans=choices.filter(x=>+x.dataset.change===correct);assert.equal(ans.length,1);ans[0].onclick();assert.equal(e.outcome.score,100);count++;
 e=env(lv);vm.runInContext(f('route','lineup')+'\nroute()',e.context);
 const board=e.saved['[data-board]'];const n=4+lv,goal=n*n-1;let q=[[0,[]]],seen=new Set([0]),solution;
 const initial=board.children.map(x=>x.className);
 while(q.length){let [pos,arr]=q.shift();if(pos===goal){solution=arr;break}let r=Math.floor(pos/n),c=pos%n;for(let j of [r>0?pos-n:-1,r<n-1?pos+n:-1,c>0?pos-1:-1,c<n-1?pos+1:-1])if(j>=0&&initial[j]!=='blocked'&&!seen.has(j)){seen.add(j);q.push([j,[...arr,j]])}}
 assert(solution);assert.equal(solution.length,2*(n-1));
 for(const j of solution){const b=board.children[j];assert.equal(b.disabled,false);b.onclick()}
 assert.equal(e.outcome.score,100);count++;
 e=env(lv);vm.runInContext(f('lineup','next')+'\nlineup()',e.context);
 const pairs=[...e.html.matchAll(/<li>(.*?) performs immediately before (.*?)\.<\/li>/g)].map(x=>[x[1],x[2]]);
 const next=new Map(pairs),end=new Set(pairs.map(x=>x[1]));let name=pairs.find(x=>!end.has(x[0]))[0],a=e.saved['[data-act]'];
 for(let i=0;name;i++){assert(i<5);let btn=a.children.find(x=>x.textContent===name);assert(btn&&!btn.disabled);btn.onclick();name=next.get(name)}
 assert.equal(e.saved['[data-submit]'].disabled,false);e.saved['[data-submit]'].onclick();assert.equal(e.outcome.score,100);count++;
}
console.log(count+' generated challenges solved across all three difficulties (actual routines, mock DOM).');
assert(source.includes("d.kind==='court'?Object.entries(modeText).filter"));
assert(source.includes("options.filter(c=>a.every(i=>c[i]===p[i])).length===1"));
