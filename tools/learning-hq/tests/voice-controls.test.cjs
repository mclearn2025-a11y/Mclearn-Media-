'use strict';
/* Voice policy regression tests using the actual compiled app and simulated browser speech/media APIs. */
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),assert=require('node:assert/strict');
const LEARN=path.resolve(__dirname,'../../../learn');
const file=fs.readFileSync(path.join(LEARN,'index.html'),'utf8').match(/<script src="(app-[0-9a-f]+\.js)"><\/script>/)[1];
let js=fs.readFileSync(path.join(LEARN,file),'utf8');
const boot='/* ===================== Boot ===================== */';
assert(js.includes(boot));
js=js.replace(boot,`globalThis.hqTest={fresh,normalize,voiceList,voiceOptions,speechConfig,speechPlay,soundOn,setSound,resolveVoice,applyState,retainDeviceAudio,getState:()=>S,STORAGE_KEY,A,lgVoiceChoices,lgStore,lgVoice,voiceQuality,voiceStudio,rvOn,rvReady,rvStop,rvPlay,rvSample,VREC,rvKey,voiceMove,qvLoad};\n}`);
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
let voices=[
 {name:'English local',lang:'en-US',localService:true,voiceURI:'en-local'},
 {name:'English device default',lang:'en-US',default:true,voiceURI:'en-default'},
 {name:'Spanish local',lang:'es-US',localService:true,voiceURI:'es-local'},
 {name:'Spanish Spain',lang:'es-ES',localService:true,voiceURI:'es-spain'},
 {name:'Japanese local',lang:'ja-JP',localService:true,voiceURI:'ja-local'}
];
const spoken=[];let cancels=0;
ctx.speechSynthesis={getVoices:()=>voices,speak:u=>spoken.push(u),cancel:()=>cancels++,addEventListener:noop};
ctx.SpeechSynthesisUtterance=function(text){this.text=text};
ctx.window=ctx;ctx.self=ctx;ctx.top=ctx;ctx.globalThis=ctx;
vm.createContext(ctx);
vm.runInContext(js,ctx,{filename:file,timeout:15000});
const H=ctx.hqTest;
assert.equal(H.soundOn(),false);
assert.equal(H.fresh().soundEnabled,false);
assert.equal(H.normalize({voice:'es-local'}).soundEnabled,false);
assert.equal(H.normalize({soundEnabled:'true'}).soundEnabled,false);
assert.equal(H.normalize({soundEnabled:true}).soundEnabled,true);
assert.equal(H.speechConfig({},'en-US').volume,0);
assert.equal(H.speechPlay({}),false); assert.equal(spoken.length,0);
assert.equal(H.resolveVoice('en-US','').voiceURI,'en-local');
assert.equal(H.resolveVoice('en-US','@device').voiceURI,'en-default');
assert.equal(H.resolveVoice('es-US','es-spain').voiceURI,'es-spain');
assert.equal(H.resolveVoice('en-US','es-spain').voiceURI,'en-local');
assert.equal(H.resolveVoice('ja-JP','missing').voiceURI,'ja-local');
assert.equal(H.resolveVoice('ar-SA','missing'),null);
assert(H.voiceOptions().includes('Japanese local'));
assert(H.voiceOptions('unavailable').includes('Saved voice (not currently available)'));
H.setSound(true);assert(H.soundOn());assert.equal(JSON.parse(state.get(H.STORAGE_KEY)).soundEnabled,true);
let u=H.speechConfig({},'es-ES',.75,'es-spain');
assert.equal(u.voice.voiceURI,'es-spain');assert.equal(u.rate,.75);assert.equal(u.pitch,1);assert.equal(u.volume,1);
assert(H.speechPlay(u)); assert.equal(spoken.length,1);
const audio={tagName:'AUDIO',paused:false,muted:false,dataset:{},pause(){this.paused=true;}};
const video={tagName:'VIDEO',paused:false,muted:false,dataset:{},pause(){this.paused=true;}};
const alreadyMuted={...video,muted:true,dataset:{}};
document.querySelectorAll=(q)=>q==='audio,video'?[audio,video,alreadyMuted]:[];
const n=cancels; H.setSound(false); assert(cancels>n);assert(audio.paused&&audio.muted&&video.muted);assert(!video.paused);
assert.equal(H.speechPlay({}),false);assert.equal(spoken.length,1);
assert.equal(JSON.parse(state.get(H.STORAGE_KEY)).soundEnabled,false);
H.getState().voice='es-local';H.getState().speechRate=.75;
H.applyState({...H.fresh(),soundEnabled:true,voice:'ja-local',speechRate:1.5,completedLessons:['sample']});
assert.equal(H.soundOn(),false);assert.equal(H.getState().voice,'es-local');assert.equal(H.getState().speechRate,.75);assert.equal(H.getState().completedLessons[0],'sample');
H.setSound(true);assert(!audio.muted&&!video.muted&&alreadyMuted.muted);assert(audio.paused);assert.equal(spoken.length,1);
voices=[];assert.equal(H.resolveVoice('en-US'),null);assert.equal(H.speechConfig({},'es-US').lang,'es-US');
voices=[{name:'New voice',lang:'en-GB',voiceURI:'new',localService:true}];assert(H.voiceOptions().includes('New voice'));assert.equal(H.resolveVoice('en-US','missing').voiceURI,'new');
H.setSound(false);assert.equal(H.speechPlay({}),false);
// Natural ranking must prefer a better voice over alphabetical novelty and respect explicit choices.
voices=[
 {name:'Albert',lang:'en-US',voiceURI:'novelty',localService:true,default:true},
 {name:'Samantha (Enhanced)',lang:'en-US',voiceURI:'enhanced',localService:true},
 {name:'Microsoft Jenny Natural',lang:'en-US',voiceURI:'natural',localService:false},
 {name:'Zoe Premium',lang:'en-US',voiceURI:'zoe',localService:true},
 {name:'My Personal Voice',lang:'en-US',voiceURI:'personal',localService:true},
 {name:'Spanish premium',lang:'es-US',voiceURI:'spanish',localService:true},
];
H.getState().voice='';
assert.equal(H.resolveVoice('en-US','').voiceURI,'enhanced');
assert.equal(H.resolveVoice('en-US','@device').voiceURI,'novelty');
assert.equal(H.resolveVoice('en-US','personal').voiceURI,'personal');
assert.equal(H.resolveVoice('es-US','@calm').voiceURI,'spanish');
assert.equal(H.speechConfig({},'en-US',1,'@calm').rate,.86);
assert.equal(H.speechConfig({},'en-US',1,'@clear').pitch,1);
assert.equal(H.resolveVoice('en-US','@natural').voiceURI,'enhanced');
assert.equal(H.resolveVoice('en-US','@calm').voiceURI,'zoe');
assert.equal(H.resolveVoice('en-US','@clear').voiceURI,'natural');
assert.equal(H.speechConfig({},'en-US',1,'@natural')._rv,0);
assert.equal(H.speechConfig({},'en-US',1,'')._rv,1);
assert.equal(H.speechConfig({},'en-US',1,'@calm')._rv,0);
assert(H.voiceOptions().includes('Calm tutor · slower device voice — Zoe Premium'));
H.getState().voice='personal';H.getState().rvSet=0;H.voiceMove();assert.equal(H.getState().voice,'personal');
assert(H.voiceOptions().includes('McLearn Voice')&&H.voiceOptions().includes('Offline voice')&&H.voiceOptions().includes('My Personal Voice'));
ctx.navigator.onLine=false;
assert.equal(H.resolveVoice('en-US','natural').voiceURI,'enhanced');
voices=[{name:'Microsoft Jenny Natural',lang:'en-US',voiceURI:'natural',localService:false}];
assert.equal(H.resolveVoice('en-US','@offline'),null);
assert.equal(H.speechConfig({},'en-US',1,'@offline')._hqVoiceUnavailable,true);
H.setSound(true);assert.equal(H.speechPlay(H.speechConfig({},'en-US',1,'@offline')),false);
assert.equal(H.voiceStudio.audioType({name:'voice.mp3',type:''}),'audio/mpeg');
assert.equal(H.voiceStudio.audioType({name:'voice.m4a',type:'audio/mp4'}),'audio/mp4');
assert.equal(H.voiceStudio.audioType({name:'script.html',type:'text/html'}),'');
assert.equal(H.voiceStudio.audioType({name:'fake.mp3',type:'text/javascript'}),'');
H.setSound(false);
// A delayed voice fetch must never play after mute or overwrite a new choice.
(async()=>{
  const st=H.getState();st.voice='';ctx.navigator.onLine=true;H.setSound(true);
  H.VREC.idx=Promise.resolve({courses:['rn'],v:'test'});
  H.VREC.course.rn={lessons:{0:{f:'rn-test.mp3',k:{hello:[0,3]}}}};
  let respond;ctx.fetch=()=>new Promise(r=>{respond=r;});
  const pending=H.rvReady('rn',0);await new Promise(setImmediate);assert.equal(typeof respond,'function');
  H.setSound(false);respond(new Response(new Uint8Array([1,2,3]),{status:200}));
  assert.equal(await pending,false);assert.equal(H.VREC.clips,null);
  assert.equal(H.rvPlay({text:'hello',lang:'en',_rv:1}),false);
  H.setSound(true);st.voice='@natural';H.VREC.clips={buf:new ArrayBuffer(3),k:{}};
  assert.equal(await H.qvLoad('rn',0),false);assert.equal(H.VREC.clips,null);
  st.voice='';let plays=0;ctx.Audio=function(){this.paused=true;this.play=()=>{plays++;return Promise.resolve();};this.pause=()=>{this.paused=true;};};
  const sample=H.rvSample();H.setSound(false);respond(new Response(new Uint8Array([1,2,3]),{status:200}));await sample;
  assert.equal(plays,0);assert.equal(H.VREC.clips,null);
  console.log('PASS shared choice, distinct available presets, no personal-voice auto reset, and mute during recording/sample fetch.');
})().catch(e=>{console.error(e.stack||e);process.exitCode=1;});
console.log('PASS quiet first launch and legacy migration; strict saved sound state; device default, standard selection, exact voice and language fallback; late/empty inventories; native media mute, pause and restore; current-device preferences retained across cloud sync; no automatic audio on re-enable or speech while muted.');
