'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),path=require('node:path');
const root=path.resolve(__dirname,'../../..'),html=fs.readFileSync(path.join(root,'learn/electives.html'),'utf8');
const data=JSON.parse(html.match(/<script type="application\/json" id="d">([\s\S]*?)<\/script>/)[1]);
const src=html.match(/<script>("use strict";\{[\s\S]*?)<\/script>/)[1].replace('addEventListener("hashchange",route);route();','globalThis.test={D,S,rec,need,ok,first,pick,klass,over,home,route,complete,state};');
let selected=[],dom=new Map,fields=[],storage=new Map,checks=0;
const dummy=()=>({checked:false,value:'0',disabled:false,innerHTML:'',textContent:'',onclick:null,onsubmit:null,focus(){},remove(){},setAttribute(){},removeAttribute(){},classList:{add(){},toggle(){}},querySelector(){return dummy()},querySelectorAll(){return []}});
function get(sel){if(/^\[name=q\d+\]:checked$/.test(sel)){const n=+sel.match(/q(\d+)/)[1];return selected[n]==null?null:{value:String(selected[n])}}if(!dom.has(sel))dom.set(sel,dummy());return dom.get(sel)}
const main=get('#m');Object.defineProperty(main,'innerHTML',{get(){return this.h||''},set(v){this.h=v;const n=(v.match(/<fieldset>/g)||[]).length;fields=Array.from({length:n},()=>dummy());dom=new Map([['#m',main]]);selected=[]}});
main.querySelector=(x)=>get('main '+x);main.querySelectorAll=(x)=>x==='fieldset'?fields:[];
const loc={hash:''},ctx={console,document:{getElementById:()=>({textContent:JSON.stringify(data)}),querySelector:get,querySelectorAll:(s)=>s==='.visual .step'?[dummy(),dummy(),dummy()]:[],addEventListener(){},title:''},window:{},location:loc,scrollTo(){},addEventListener(){},localStorage:{getItem:k=>storage.get(k)||null,setItem:(k,v)=>storage.set(k,v)},setTimeout(){return 0},clearTimeout(){},Date,Math,Set,Map,JSON,globalThis:null};ctx.globalThis=ctx;
storage.set('mclearn_electives_v1',JSON.stringify({r:{'adn/0':{b:100,n:1}},w:{'adn/0':'previous draft'},o:['adn/0']}));
vm.runInNewContext(src,ctx);const T=ctx.test;
function check(x,desc){assert.ok(x,desc);checks++}
function score(c,i,right,{activity=true}={}){T.klass(c,i);get('#applied').checked=activity;selected=Array.from({length:i===3?10:5},(_,j)=>j<right?0:1);get('#t').onsubmit({preventDefault(){}});return T.rec(c.id+'/'+i)}
check(T.D.length===45,'45 classes');check(T.S.r['adn/0'].b===100&&T.S.w['adn/0']==='previous draft','old state preserved');check(T.first(T.D.find(x=>x.id==='adn'),1)===-1,'a check passed earlier keeps its place');check(T.first(T.D.find(x=>x.id==='adn'),2)===1,'and opens only the next unit');for(const k of Object.keys(T.S.r))delete T.S.r[k];T.S.o.length=0;
for(const c of T.D){
 for(let i=0;i<3;i++)check(T.pick(c,i).length===5&&new Set(T.pick(c,i).map(q=>q.k)).size===5,c.id+' 5 distinct items');check(T.pick(c,3).length===10&&new Set(T.pick(c,3).map(q=>q.k)).size===10,c.id+' 10 final distinct');
 check(T.first(c,3)===0,c.id+' final locked');
 for(let i=0;i<3;i++){
  check(T.first(c,i)===-1,c.id+' now open '+i);
  const r=score(c,i,5,{activity:false});check(!r.n,c.id+' activity required');
  const low=score(c,i,c.s?4:3);check(!T.ok(c,i)&&low.b===(c.s?80:60),c.id+' incorrect stays locked');
  const good=score(c,i,c.s?5:4);check(T.ok(c,i)&&good.b===(c.s?100:80),c.id+' passed');
 }
 check(T.first(c,3)===-1,c.id+' final unlocked');score(c,3,c.s?9:7);check(!T.complete(c),c.id+' final fail');score(c,3,c.s?10:8);check(T.complete(c),c.id+' final pass');
 score(c,3,0);check(T.complete(c),c.id+' lower retry does not erase best');
 check(c.next.length>0,c.id+' next route');
}
loc.hash='#%E0%A4%A';T.route();check(main.innerHTML.includes('Start here'), 'malformed bookmark falls back safely');
console.log('PASS '+checks+' exact-production simulated intro classroom checks ('+T.D.length+' classes). Real browser/device QA pending.');
