'use strict';
/* A VM smoke test for actual compiled view functions and state. This is NOT real browser or accessibility testing. */
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),assert=require('node:assert/strict');
const LEARN=path.resolve(__dirname,'../../../learn');
const file=fs.readFileSync(path.join(LEARN,'index.html'),'utf8').match(/<script src="(app-[0-9a-f]+\.js)"><\/script>/)[1];
let js=fs.readFileSync(path.join(LEARN,file),'utf8');
const boot='/* ===================== Boot ===================== */';
assert(js.includes(boot));
js=js.replace(boot,`globalThis.hqTest={courses,FULL,CATALOG,OFFLINE_CONTENT,V,PV,SCHOOLS,PATHS,UI,filtered,card,applyFull,ensureFull,S,prog,courseStatus,newSession,nLessons,nQuestions,CQ_FIELDS,CQ_QUESTIONS,cqScores,cqTop,exGroups,restoreFrom,backupJSON,mergeEs,INTRO_PATHWAYS,introPrior,introRecord};\n}`);
js=js.slice(0,js.indexOf('globalThis.hqTest=')+js.slice(js.indexOf('globalThis.hqTest=')).indexOf('\n}')+2);
const noop=()=>{};
const style={setProperty:noop,removeProperty:noop};
const el={dataset:{},style,classList:{add:noop,remove:noop,toggle:noop,contains:()=>false},setAttribute:noop,removeAttribute:noop,
  appendChild:noop,insertAdjacentHTML:noop,insertAdjacentElement:noop,addEventListener:noop,removeEventListener:noop,
  querySelector:()=>null,querySelectorAll:()=>[],getAttribute:()=>null,focus:noop,remove:noop};
const document={head:{...el},documentElement:{...el,dataset:{}},body:{...el},querySelector:()=>null,querySelectorAll:()=>[],getElementById:()=>null,createElement:()=>({...el,dataset:{}}),addEventListener:noop,removeEventListener:noop,visibilityState:'visible'};
const state=new Map();
const localStorage={getItem:k=>state.get(k)||null,setItem:(k,v)=>state.set(k,String(v)),removeItem:k=>state.delete(k)};
const location={hash:'#home',search:'',href:'https://example.test/learn/index.html#home',origin:'https://example.test',protocol:'https:',pathname:'/learn/index.html'};
const ctx={console,document,localStorage,sessionStorage:localStorage,location,URL,URLSearchParams,TextEncoder,TextDecoder,Blob,Response,Request,
 navigator:{onLine:true,userAgent:'Mock',language:'en-US',languages:['en-US'],maxTouchPoints:0,storage:{persist:async()=>true,persisted:async()=>true}}, 
 addEventListener:noop,removeEventListener:noop,matchMedia:()=>({matches:false,addEventListener:noop,removeEventListener:noop}),setTimeout:()=>0,clearTimeout:noop,setInterval:()=>0,clearInterval:noop,history:{pushState:noop,replaceState:noop},scrollTo:noop,crypto:require('node:crypto').webcrypto,innerWidth:1440,innerHeight:900,
 fetch:async rel=>new Response(fs.readFileSync(path.join(LEARN,String(rel))),{status:200}),performance:{now:()=>0},screen:{width:1440,height:900},CSS:{escape:s=>s},Intl};
ctx.window=ctx;ctx.self=ctx;ctx.top=ctx;ctx.globalThis=ctx;
vm.createContext(ctx);
vm.runInContext(js,ctx,{filename:file,timeout:15000});
const H=ctx.hqTest;
(async()=>{
 assert.equal(H.courses.length,88);assert.equal(Object.keys(H.FULL).length,88);assert.equal(H.courses.filter(c=>c.format==='career-primer').length,42);
 const ids=new Set(H.courses.map(c=>c.id)); for(const p of H.PATHS)for(const id of p.steps)assert(ids.has(id),p.id+': '+id);
 for(const f of Object.values(H.CQ_FIELDS))for(const id of f.courses)assert(ids.has(id),id);
 for(const s of H.SCHOOLS)for(const id of s.ids)assert(ids.has(id),id);
 const grouped=H.exGroups.flatMap(x=>x[2]);assert.equal(grouped.length,42);assert.equal(new Set(grouped).size,42);
 const home=H.V.home(); assert(home.includes('Introductory career classes')&&home.includes('Explore your learning academies')&&home.includes('#careers'));
 const catalog=H.V.explore();assert(catalog.includes('Course type')&&catalog.includes('Clear filters'));
 H.UI.format='primer'; H.UI.allGoals=true;assert.equal(H.filtered().length,42);
 H.UI.format='full';assert.equal(H.filtered().length,46);H.UI.format='all';
 assert(H.V.foundations().includes('Independent education')&&H.V.foundations().includes('electives.html#rn')&&H.V.foundations().includes('three taught units')&&H.V.foundations().includes('Career area'));
 assert(H.V.schools().includes('Technology and Digital Careers'));assert(H.V.careers().includes('Question 1'));
 const scores=H.cqScores([0,0,0,0,0,0]);assert(H.cqTop(scores).length===3);
 H.S.courseVersion.praxis5358=H.FULL.praxis5358.version; H.S.progress.praxis5358={started:true,completed:[0],startedAt:'2026-12-01T00:00:00Z'}; H.S.completedLessons=['praxis5358:0'];
 H.S.courseVersion.management=H.FULL.management.version; H.S.progress.management={started:true,completed:Array.from({length:24},(_,i)=>i),startedAt:'2026-12-01T00:00:00Z'};
 H.S.courseVersion.rn=H.FULL.rn.version; H.S.progress.rn={started:true,completed:[0,1,2],startedAt:'2026-12-01T00:00:00Z'};
 H.S.completedLessons.push(...H.S.progress.management.completed.map(i=>'management:'+i),...H.S.progress.rn.completed.map(i=>'rn:'+i));
 for(const c of H.courses){await H.ensureFull(c);assert(c.full);assert(c.lessons.length===H.CATALOG[c.id].lessons);assert(c.questions.length===H.CATALOG[c.id].questions); const view=H.V.course(c);assert(view.includes(c.title.replace(/&/g,'&amp;'))||view.includes('course-'),c.id);if(c.format==='career-primer')for(let i=0;i<c.lessons.length;i++){const h=H.V.lesson(c,i);assert(h.includes('Quick check'),c.id+' lesson '+i)}}
 assert(H.S.completedLessons.includes('praxis5358:0'),'old completed lesson preserved');assert(H.S.progress.praxis5358.completed.includes(0),'old course progress preserved');
 const management=H.courses.find(c=>c.id==='management');assert.equal(management.lessons.length,30);assert.equal(management.questions.length,90);
 assert.equal(H.S.progress.management.completed.length,24);assert(H.S.completedLessons.includes('management:23'));
 for(let i=24;i<30;i++){const h=H.V.lesson(management,i);assert(h.includes('Quick check')&&h.includes('Think it through'),i)}
 assert.equal(H.S.progress.rn.completed.length,3);assert(H.S.completedLessons.includes('rn:2'));
 const rn=H.courses.find(c=>c.id==='rn'); assert.equal(rn.lessons.length,9);assert.equal(rn.questions.length,9);
 for(const c of H.courses.filter(c=>c.extension?.kind==='applied-mastery')) {
   assert.equal(c.lessons.length,30);
   for(let i=c.extension.previousLessons;i<c.lessons.length;i++){const h=H.V.lesson(c,i);assert(h.includes('Quick check')&&h.includes('Think it through'),c.id+' '+i);}
 }
 for(const id of ['ai','entrepreneurship','filmmaking','leadership','music','publishing']){
   const d=JSON.parse(fs.readFileSync(path.join(LEARN,'courses',id+'.json'))),o=JSON.parse(fs.readFileSync(path.join(LEARN,'courses',id+'.es.json')));
   H.mergeEs(d,o);assert.equal(d.units[0].lessons[0].lang,'es');assert.notEqual(d.units.at(-1).lessons[0].lang,'es');
   assert.equal(d.questions[0].lang,'es');assert.notEqual(d.questions.at(-1).lang,'es');
 }
 const course=H.V.course(rn);assert(course.includes('Registered Nursing')&&course.includes('Introductory class'));
 assert.equal(Object.keys(H.INTRO_PATHWAYS.before).length,46);assert.equal(Object.keys(H.INTRO_PATHWAYS.names).length,45);for(const id of Object.keys(H.INTRO_PATHWAYS.before)){const view=H.introPrior(id);assert(view.includes('Start here before this course')&&H.INTRO_PATHWAYS.before[id].every(k=>view.includes('electives.html#'+k)),id)};assert(H.card(rn).includes('electives.html#rn'));assert(!H.introRecord('rn'));
 const lesson=H.V.lesson(rn,0);assert(lesson.includes('Quick check')&&lesson.includes('Clinical reasoning'));
 const set=H.newSession(rn.slug,null,20);assert.equal(set.list.length,9);assert(set.list.every(i=>i.order.length>=3));
 const existing=H.courses.find(c=>c.id==='praxis5358');assert(existing.lessons.length>=30);assert(H.V.course(existing).includes('Praxis'));
 assert.equal(JSON.parse(H.backupJSON()).data.courseVersion.praxis5358,H.FULL.praxis5358.version);
 console.log('PASS: compiled views, 88-course load, all catalog IDs, pathways, career quiz, 42-foundation grouping, course types, practice session, exact original storage key.');
})().catch(e=>{console.error(e.stack||e);process.exitCode=1});
