'use strict';
/* A VM smoke test for actual compiled view functions and state. This is NOT real browser or accessibility testing. */
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),assert=require('node:assert/strict');
const LEARN=path.resolve(__dirname,'../../../learn');
const file=fs.readFileSync(path.join(LEARN,'index.html'),'utf8').match(/<script src="(app-[0-9a-f]+\.js)"><\/script>/)[1];
let js=fs.readFileSync(path.join(LEARN,file),'utf8');
const boot='/* ===================== Boot ===================== */';
assert(js.includes(boot));
js=js.replace(boot,`globalThis.hqTest={courses,FULL,CATALOG,OFFLINE_CONTENT,V,PV,SCHOOLS,PATHS,UI,filtered,card,applyFull,ensureFull,S,prog,courseStatus,newSession,nLessons,nQuestions,CQ_FIELDS,CQ_QUESTIONS,cqScores,cqTop,exGroups,restoreFrom,backupJSON,mergeEs,speechConfig,hdAnswer,HD,CV,TUT};\n}`);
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
ctx.speechSynthesis={getVoices:()=>[{name:"English local",lang:"en-US",localService:true,voiceURI:"en-local"},{name:"Spanish local",lang:"es-US",localService:true,voiceURI:"es-local"}],cancel:noop,addEventListener:noop};ctx.SpeechSynthesisUtterance=function(t){this.text=t};
ctx.window=ctx;ctx.self=ctx;ctx.top=ctx;ctx.globalThis=ctx;
vm.createContext(ctx);
vm.runInContext(js,ctx,{filename:file,timeout:15000});
const H=ctx.hqTest;
(async()=>{
 assert.equal(H.courses.length,84); assert(H.V.videos().includes('1,596'));
 H.S.voice='es-local';assert.equal(H.speechConfig({},'en-US',1).voice.voiceURI,'en-local');assert.equal(H.speechConfig({},'es-US',.75).voice.voiceURI,'es-local');assert.equal(H.speechConfig({},'es-US',.75).rate,.75);
 const fresh=H.courses.find(c=>c.id==='praxis5358');assert(!fresh.full);
 H.HD.cid=fresh.id;H.TUT.ready=true;H.S.tutorMode='offline';
 const reply=await H.hdAnswer('tutor','Explain acceleration and enrichment');assert(fresh.full&&reply.html&&reply.eng==='offline');
 console.log('PASS tutor loaded full course before answering a fresh selection.');
 let count=0, slides=0, minimum=100, maximum=0;
 for(const c of H.courses){
   await H.ensureFull(c);
   const playlist=H.CV.videos(c);
   assert.equal((playlist.match(/class="vc-track"/g)||[]).length,c.lessons.length,c.id);
   for(let i=0;i<c.lessons.length;i++){
     const sl=ctx.lessonVideoSlides(c,i);count++;slides+=sl.length;minimum=Math.min(minimum,sl.length);maximum=Math.max(maximum,sl.length);
     assert(sl.length>=4,c.id+' '+i);assert.equal(sl[0].kind,'title');assert.equal(sl.at(-1).kind,'end');
     assert(sl.some(x=>x.kind==='check'&&x.pause===true)); assert(!sl.some(x=>x.kind==='answer'));
     assert(sl.every(x=>x.say.trim().length&&x.html.trim().length),c.id+' '+i+' blank slide');
   }
 }
 assert.equal(count,1596);
 console.log(`PASS media inventory: ${count} playable lesson sequences, ${slides} nonempty slides, ${minimum}–${maximum} slides per lesson, 84 exact-count playlists; ungraded reflection pause; language-specific voice policy.`);
})().catch(e=>{console.error(e.stack||e);process.exitCode=1});
