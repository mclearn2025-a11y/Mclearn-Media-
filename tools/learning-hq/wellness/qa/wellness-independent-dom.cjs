/* Independent DOM simulation QA. Not a browser, layout, native speech or device test.
 Usage: node wellness-independent-dom.cjs [app.js] [json ...]
 Defaults to sibling ui/app.js and all curriculum arrays available in parent folder.
 To test exact final balanced data, pass generated wellness.html as data argument. */
const fs=require('fs'),vm=require('vm'),path=require('path');
const app=process.argv[2]||path.join(__dirname,'../ui/app.js');
const args=process.argv.slice(3);
const files=args.length?args:fs.readdirSync(path.join(__dirname,'..')).filter(f=>['autism.json','mental.json','substance.json','dual.json','substance_use.json','recovery.json'].includes(f)).map(f=>path.join(__dirname,'..',f));
const actual=files.flatMap(f=>{let text=fs.readFileSync(f,'utf8');if(f.endsWith('.html')){const m=text.match(/<script id="curriculum" type="application\/json">([\s\S]*?)<\/script>/);if(!m)throw Error('Missing embedded curriculum '+f);if(!text.includes(fs.readFileSync(app,'utf8')))throw Error('Generated app JS differs from source');text=m[1]}const arr=JSON.parse(text);if(!Array.isArray(arr))throw Error('Not a curriculum array '+f);return arr});
const tracks=['Mental health','Autism & neurodiversity','Substance use & recovery','Co-occurring disorders'];
const lesson=(id,track)=>({id,title:track,track,audience:['Learners'],minutes:30,objective:'test fixture',reading:['a test'],visual:[{label:'a',text:'a'},{label:'b',text:'b'}],practice:{scenario:'Scenario',prompt:'Practice',choices:['A','B','C','D'],answer:1,feedback:['No','Yes','No','No']},questions:[0,1,2,3,4].map(i=>({prompt:'Question '+i,choices:['A','B','C','D'],answer:1,steps:['First','Then','Finally'],visual:'See',tutor:'Think',feedback:['No','Yes','No','No']})),sources:[{title:'NIMH',url:'https://www.nimh.nih.gov'}]});
const missing=tracks.filter(t=>!actual.some(x=>x.track===t));
const content=[...actual,...missing.flatMap((t,i)=>Array.from({length:11},(_,j)=>lesson('fixture-'+i+'-'+j,t)))];
class E {
 constructor(tag){this.tagName=tag;this.children=[];this.attrs={};this.events={};this.dataset={};this.style={};this._txt='';this.hidden=false;this.checked=false;this.disabled=false;this.value='';}
 set textContent(v){this._txt=v==null?'':String(v);this.children=[]}
 get textContent(){return [this._txt,...this.children.map(x=>x.textContent)].join(' ')}
 append(e){this.children.push(e)}
 replaceChildren(...c){this.children=c}
 setAttribute(k,v){this.attrs[k]=String(v)}
 addEventListener(k,fn){(this.events[k]??=[]).push(fn)}
 focus(){}
 scrollIntoView(){}
 descendants(){return this.children.flatMap(e=>[e,...e.descendants()])}
 querySelector(s){const m=s.match(/^input\[name='([^']+)'\]:checked$/);if(m)return this.descendants().find(x=>x.tagName==='input'&&x.name===m[1]&&x.checked);throw Error(s)}
 trigger(k){for(const fn of this.events[k]||[])fn({target:this,preventDefault(){}})}
}
let checks={},total=0;
function ok(name,val){checks[name]=val?'PASS':'FAIL';total++}
function launch(data,initialHash=""){
 const ids={};for(const id of ['curriculum','countLessons','countQuestions','countComplete','resume','saveProgress','saveStatus','stage','sourceList','lessonCards','track','audience','search','resultCount','classroom','lessonMeta','lessonTitle','objective','prevLesson','nextLesson','forget','back','catalog','startMixed','reviewTrack','mixedStage','topicAdvisory','openDual'])ids[id]=new E('div');
 const stages=['teach','show','practice','quiz'].map(s=>{let e=new E('button');e.dataset.stage=s;return e;});ids.curriculum.textContent=JSON.stringify(data);
 const store={};const key='mclearn_learning_academy_progress_v1';const timers=new Map();let timerSeq=0;const media={reduced:false};
 const printState={printed:0,classes:new Set(),after:[]};const location={hash:initialHash};const hashHandlers=[];const context={console,URL,location,setTimeout:(fn,delay)=>{const id=++timerSeq;timers.set(id,{fn,delay});return id;},clearTimeout:id=>timers.delete(id),document:{body:{classList:{add:v=>printState.classes.add(v),remove:v=>printState.classes.delete(v)}},addEventListener(){},createElement:tag=>new E(tag),getElementById:id=>ids[id],querySelectorAll:s=>{if(s==='[data-stage]')return stages;throw Error(s)}},window:{addEventListener:(event,fn)=>{if(event==='afterprint')printState.after.push(fn);if(event==='hashchange')hashHandlers.push(fn)},matchMedia:()=>({matches:media.reduced}),print:()=>{if(!printState.classes.has('print-dual'))throw Error('print scope not set');printState.printed++;}},localStorage:{getItem:k=>store[k]||null,setItem:(k,v)=>store[k]=v,removeItem:k=>delete store[k]}};
 vm.runInNewContext(fs.readFileSync(app,'utf8'),context);
 return {ids,store,key,timers,media,printState,changeHash:h=>{location.hash=h;for(const f of hashHandlers)f()},advance:()=>{const entry=timers.entries().next().value;if(entry){timers.delete(entry[0]);entry[1].fn();}},stage:s=>stages.find(e=>e.dataset.stage===s).trigger('click')};
}
function btn(root,t){return root.descendants().find(e=>e.tagName==='button'&&e.textContent===t)}
function choose(root,n,val){const fields=root.descendants().filter(e=>e.tagName==='input'&&e.name===n);for(const e of fields)e.checked=e.value===String(val);}
function submit(root){root.descendants().find(e=>e.tagName==='form').trigger('submit')}
let {ids,store,key,stage,timers,media,advance}=launch(content);
const s=ids.stage;
const l=content[0]; const isSafety=l=>["cod-03","cod-05"].includes(l.id)||/crisis|overdose|emergency|withdrawal|safety, body autonomy|meltdown|medication safety|opioid risks/i.test(l.title); if(isSafety(l)) throw Error('First lesson expected to be nonsafety for 4/5 test');
ok('counts',ids.countLessons.textContent===String(content.length)&&ids.countQuestions.textContent===String(content.length*5));
ok('default privacy',!store[key]);ids.track.value=l.track;ids.track.trigger('change');ok('track filter',ids.lessonCards.children.length===content.filter(x=>x.track===l.track).length);
ids.lessonCards.descendants().find(e=>e.tagName==='button').trigger('click');
ok('class session plan',s.textContent.includes('Suggested pacing'));
ok('distinct class accessible label',ids.lessonCards.descendants().find(e=>e.tagName==='button').attrs['aria-label'].includes(l.title));
stage('show');ok('visual starts in manual mode',timers.size===0&&s.textContent.includes('Step 1 of'));
if(btn(s,'Play visual lesson')){
  media.reduced=true;btn(s,'Play visual lesson').trigger('click');ok('reduced motion prevents auto-play',timers.size===0&&s.textContent.includes('Reduced motion'));
  media.reduced=false;btn(s,'Play visual lesson').trigger('click');ok('opt-in timed playback',timers.size===1&&[...timers.values()][0].delay===11000);
  advance();ok('visual playback advances one step',s.textContent.includes('Step 2 of'));
  if(btn(s,'Pause visual lesson'))btn(s,'Pause visual lesson').trigger('click');
  ok('pause clears active playback',timers.size===0&&!!btn(s,'Play visual lesson'));
  btn(s,'Play visual lesson').trigger('click');stage('teach');ok('leaving visual stage stops timers',timers.size===0);
}
stage('quiz');ok('quiz gate',s.textContent.includes('Complete the application lab'));
btn(s,'Open application lab').trigger('click');submit(s);ok('blank application validation',s.textContent.includes('Choose an option'));
ok('extended fictional activity',s.textContent.includes('Extended class activity'));
choose(s,'practice',(l.practice.answer+1)%4);submit(s);ok('application wrong stays gate',s.textContent.includes('Try another response'));stage('quiz');ok('incorrect no pass',s.textContent.includes('Complete the application lab'));stage('practice');
choose(s,'practice',l.practice.answer);submit(s);btn(s,'Take the class test').trigger('click');
choose(s,'test',(l.questions[0].answer+1)%4);submit(s);ok('quiz wrong explained',s.textContent.includes('Not quite'));
stage('teach');stage('quiz');
ok('answer locked across stage rerender',!btn(s,'Check answer')||btn(s,'Check answer').disabled);
if(btn(s,'Check answer')&&!btn(s,'Check answer').disabled){choose(s,'test',l.questions[0].answer);submit(s);}
btn(s,'Next question').trigger('click');
for(let i=1;i<5;i++){choose(s,'test',l.questions[i].answer);submit(s);btn(s,i===4?'See class result':'Next question').trigger('click')}
ok('mastery count 4/5',ids.countComplete.textContent==='1');
ok('privacy default after test',!store[key]);
ids.saveProgress.checked=true;ids.saveProgress.trigger('change');
let v=JSON.parse(store[key]);ok('storage allowed fields',Object.keys(v).sort().join()==='last,optIn,records'&&Object.keys(v.records[l.id]).sort().join()==='practice,score');
ok('stored best score correct',v.records[l.id].score===(checks['answer locked across stage rerender']==='PASS'?4:5));
btn(s,'Retry all five questions').trigger('click');for(let i=0;i<5;i++){choose(s,'test',(l.questions[i].answer+1)%4);submit(s);btn(s,i===4?'See class result':'Next question').trigger('click')}
v=JSON.parse(store[key]);ok('best score retained after failed retry',v.records[l.id].score===4&&ids.countComplete.textContent==='1');
ids.saveProgress.checked=false;ids.saveProgress.trigger('change');ok('disable removes storage',!store[key]);
ids.saveProgress.checked=true;ids.saveProgress.trigger('change');ids.forget.trigger('click');ok('clear all',!store[key]&&ids.countComplete.textContent==='0'&&ids.classroom.hidden);
const mix=ids.mixedStage;let offset=0;
for(const t of tracks){
 const ls=content.filter(x=>x.track===t);
 ids.reviewTrack.value=t;ids.startMixed.trigger('click');
 if(ls.length<5){ok(t+' review unavailable gracefully',mix.textContent.includes('Review not available'));continue;}
 function mixture(round,wrong=0){
  const prompts=[];
  for(let i=0;i<10;i++){
   const lessonIndex=(i+round)%ls.length,lesson=ls[lessonIndex],q=lesson.questions[ls.length===5?(lessonIndex+round+Math.floor(i/ls.length))%lesson.questions.length:(round+i)%lesson.questions.length];
   prompts.push(q.prompt);
   if(!mix.textContent.includes(q.prompt))throw Error('Unexpected mixed question '+i+' for '+t);
   if(i===0){submit(mix);ok(t+' round '+round+' blank feedback',mix.textContent.includes('Choose a response'))}
   choose(mix,'mixed',i<wrong?(q.answer+1)%4:q.answer);submit(mix);ok(t+' round '+round+' q'+i+' locked',btn(mix,'Check review answer').disabled);
   btn(mix,i===9?'Finish review':'Next review question').trigger('click')
  }
  return prompts;
 }
 const p1=mixture(offset++,2);ok(t+' score 8/10',mix.textContent.includes('Review complete · 8/10'));
 btn(mix,'Try a different 10-question review').trigger('click');
 const p2=mixture(offset++,3);ok(t+' retry score 7/10',mix.textContent.includes('Review complete · 7/10'));
 ok(t+' rotated review subset',p1.some(x=>!p2.includes(x)));ok(t+' 10 distinct questions per round',new Set(p1).size===10&&new Set(p2).size===10);if(ls.length===5){ok(t+' two distinct questions from each of five modules',ls.every(l=>p1.filter(p=>l.questions.some(q=>q.prompt===p)).length===2&&p2.filter(p=>l.questions.some(q=>q.prompt===p)).length===2));const covered=new Set();for(let round=0;round<5;round++)for(let i=0;i<10;i++){const li=(i+round)%ls.length;covered.add(ls[li].questions[(li+round+Math.floor(i/ls.length))%ls[li].questions.length].prompt)}ok(t+' rotating selection covers all 25 source questions in five rounds',covered.size===25);}
 ok(t+' mixed review not completion',ids.countComplete.textContent==='0');
 ok(t+' mixed review no persistence',!store[key]);
}
ids.forget.trigger('click');ok('forget removes review history from screen',mix.children.length===0);
// Dedicated branch-lab checks use only fictional fixed inputs, not diagnosis or patient data.
if(actual.some(x=>x.id==='cod-01')){
 const firstTitle=actual.find(x=>x.id==='cod-01').title;
 const boot=launch(actual,"#cod_dual_diagnosis");ok('direct bookmark opens cod-01 on initial boot',boot.ids.lessonTitle.textContent===firstTitle&&boot.ids.lessonCards.children.length===5);
 const changed=launch(actual);changed.changeHash("#cod_dual_diagnosis");ok('direct bookmark opens cod-01 after hashchange',changed.ids.lessonTitle.textContent===firstTitle&&changed.ids.lessonCards.children.length===5);
 const dual=launch(actual), a=dual.ids, r=a.stage;
 a.openDual.trigger('click');ok('dual course entry opens exact first class',a.lessonTitle.textContent===actual.find(x=>x.id==='cod-01').title);
 ok('dual filter lists exactly 5 classes',a.lessonCards.children.length===5);
 function openDual(i){a.lessonCards.children[i].descendants().find(e=>e.tagName==='button').trigger('click');dual.stage('practice');}
 openDual(0);btn(r,'Distress → coping through a substance').trigger('click');ok('cycle direction one',r.textContent.includes('One possible direction'));btn(r,'Substance effects → distress').trigger('click');ok('cycle direction two',r.textContent.includes('Another possible direction'));btn(r,'Shared factors').trigger('click');ok('cycle shared factors',r.textContent.includes('A third explanation'));
 openDual(1);btn(r,'Observation').trigger('click');ok('spot-check neutral observable fact',r.textContent.includes('A recorded attendance change'));r.descendants().filter(e=>e.tagName==='button'&&e.textContent==='Inference')[1].trigger('click');ok('spot-check diagnostic inference',r.textContent.includes('Fatigue can have many causes'));
 openDual(2);btn(r,'Integrated or coordinated care').trigger('click');ok('care comparison integrated',r.textContent.includes('co-located'));btn(r,'Residential / inpatient').trigger('click');ok('care comparison distinct settings',r.textContent.includes('distinct settings'));btn(r,'Medically managed withdrawal').trigger('click');ok('care comparison withdrawal safety',r.textContent.includes('qualified medical guidance'));
 openDual(3);const select=r.descendants().filter(x=>x.tagName==='select');ok('coping planner has only three fixed select controls',select.length===3);for(const t of select)t.value=t.children[0].value;btn(r,'Build fictional example').trigger('click');ok('coping planner creates fictional worksheet',r.textContent.includes('Fictional practice worksheet — Elena'));btn(r,'Print worksheet').trigger('click');ok('print worksheet retains scope while print dialog is open',dual.printState.printed===1&&dual.printState.classes.has('print-dual'));for(const f of dual.printState.after)f();ok('afterprint cleans up scope',!dual.printState.classes.has('print-dual'));ok('coping plan data not persisted',!dual.store[dual.key]);
 openDual(4);btn(r,'Tell Marcus to quit on his own immediately.').trigger('click');ok('conversation rejects risky cessation advice',r.textContent.includes('Sudden cessation can be dangerous'));
 btn(r,'Acknowledge the distress and ask if he would like help finding qualified support for both concerns.').trigger('click');ok('branch supports respectful opening',r.textContent.includes('Marcus says he is not ready'));
 btn(r,'Promise to hide all dangerous behavior from everyone.').trigger('click');ok('branch rejects secrecy and allows retry',r.textContent.includes('Do not promise secrecy')&&!!btn(r,'Respect his choice, offer information if wanted, check in later, and keep clear safety boundaries.'));btn(r,'Respect his choice, offer information if wanted, check in later, and keep clear safety boundaries.').trigger('click');ok('branch supports boundaries and emergency action',r.textContent.includes('Respectful next step'));
 ok('dual supplemental exercises never persisted without consent',!dual.store[dual.key]);
}
// Exercise every real curriculum record end to end, without synthetic fixture content.
if(actual.length){
 const all=launch(actual);const a=all.ids,root=a.stage;let mastered=0, failures=[], safetyCount=0;
 for(const [i,lesson] of actual.entries()){
  try{
   const open=a.lessonCards.children[i].descendants().find(x=>x.tagName==='button');open.trigger('click');
   if(a.lessonTitle.textContent!==lesson.title||!root.textContent.includes(lesson.reading[0]))throw Error('reading');
   all.stage('show');if(!root.textContent.includes(lesson.visual[0].text))throw Error('visual');
   all.stage('practice');choose(root,'practice',lesson.practice.answer);submit(root);btn(root,'Take the class test').trigger('click');
   if(isSafety(lesson)){
    for(let n=0;n<5;n++){const answer=lesson.questions[n].answer;choose(root,'test',n===0?(answer+1)%4:answer);submit(root);btn(root,n===4?'See class result':'Next question').trigger('click')}
    if(!root.textContent.includes('Keep practicing · 4/5')||a.countComplete.textContent!==String(mastered))throw Error('safety 4/5 unexpectedly passed');
    btn(root,'Retry all five questions').trigger('click');safetyCount++;
   }
   for(let n=0;n<5;n++){if(!root.textContent.includes(lesson.questions[n].prompt))throw Error('q '+n);choose(root,'test',lesson.questions[n].answer);submit(root);if(!root.textContent.includes(lesson.questions[n].feedback[lesson.questions[n].answer]))throw Error('feedback '+n);btn(root,n===4?'See class result':'Next question').trigger('click')}
   if(!root.textContent.includes('Class passed · 5/5'))throw Error('score');
   mastered++;if(a.countComplete.textContent!==String(mastered))throw Error('mastery counter');
  }catch(e){failures.push(lesson.id+': '+e.message)}
 }
 ok('all '+actual.length+' real module flows and their '+actual.length*5+' keyed answers',failures.length===0);
 if(failures.length)console.error(failures.join('; '));
 ok('all '+safetyCount+' safety-focused modules require 5/5; 4/5 stays incomplete',safetyCount>0&&failures.length===0);
 ok('all real module attempts remain session-only',!all.store[all.key]);
}
console.log(JSON.stringify({dataFiles:files,actualModules:actual.length,fixtureTracks:missing,checks,pass:Object.values(checks).filter(x=>x==='PASS').length,total},null,2));
if(Object.values(checks).some(x=>x==='FAIL'))process.exitCode=1;
