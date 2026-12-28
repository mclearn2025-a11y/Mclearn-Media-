document.addEventListener('keydown',e=>{if(e.key==='Tab'||e.key==='Enter'||e.key===' '||e.key.startsWith('Arrow'))window.__v8key=Date.now()},true);
/* McLearn Arena 8 Grand Collection — original social games, deliberately local/offline.
   Existing v7 engines, progress, rules and navigation remain intact. */
(() => {
'use strict';
const S = window.McShared, $ = id => document.getElementById(id), L = S.LS;
const esc = x => String(x).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const shuffle = arr => {const a=[...arr];for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
const clamp=(x,a,b)=>Math.max(a,Math.min(b,x)), pick=a=>a[Math.floor(Math.random()*a.length)];
const groups = [
 {id:'cookout',name:'Saturday Cookout',sub:'Good food, backyard challenges and friendly rivalry.',art:4,c:'cookout'},
 {id:'friday',name:'Friday Night Live',sub:'Rhythm, music and friendly competition.',art:7,c:'friday'},
 {id:'sunday',name:"Sunday at Mama’s",sub:'Wisdom, fellowship and family traditions.',art:8,c:'sunday'},
 {id:'kitchen',name:'The Kitchen Table',sub:'Dominoes, cards and familiar faces.',art:0,c:'partner'},
 {id:'reunion',name:'Family Reunion',sub:'Generations come together for the crown.',art:11,c:'reunion'},
 {id:'quiet',name:'The Quiet Corner',sub:'Take a breath with a solo puzzle.',art:1,c:'quiet'}
];
const defs = [
 ['pitmaster','Pitmaster Championship','cookout',4,'grill','Master the grill in a simulated cooking contest.','Match the requested heat, time and seasoning to earn a judge’s score.','Game of simulated grilling; the values are fictional game units, not food-safety instructions.'],
 ['potato','Who Made the Potato Salad?','cookout',5,'detective','Follow clues to identify the mystery cook.','Read the clues and choose the only family cook matching all of them.','Deduction challenge'],
 ['plate','Fix Me a Plate','cookout',5,'plate','Remember a guest’s order, then build their plate.','Study the requested dishes; recreate the correct plate in order from memory.','Memory and service'],
 ['backyard','Backyard Boss','cookout',6,'aim','Aim and throw in three backyard contests.','Adjust aim and power for wind and distance; land close to the target.','Beanbag toss, ring toss and horseshoes simulation'],
 ['dj','DJ Battle: Control the Crowd','friday',7,'rhythm','Memorize and replay a sequence of rhythm pads.','Study the beat-pad sequence, then replay it in order.','Original rhythm challenge; no copyrighted recordings'],
 ['generations','Generations Battle','reunion',8,'quiz','Compete across generations of culture and knowledge.','Answer a rotating set of questions about everyday history, music, culture and technology.','Knowledge challenge'],
 ['grandma','Grandma Said What?','sunday',9,'sayings','Finish the familiar expression.','Choose the phrase that completes a traditional saying; review its meaning.','Wisdom and language challenge'],
 ['sundayschool','Sunday School Showdown','sunday',10,'bible','Explore Bible stories and characters.','Choose the correct answer to an original Bible knowledge question.','Bible knowledge; questions use broad familiar narratives'],
 ['court','Cookout Court','reunion',8,'court','Settle lighthearted family debates with a real local jury.','Pass the device to two advocates; each makes a case, then the jury votes.','Local group play; no AI impersonation or online voting'],
 ['fishfry','Fish Fry Change','cookout',5,'change','Run the family fish-fry counter with quick mental math.','Work out the change from a fictional order, then choose the exact amount.','Arithmetic practice; no real money, purchases or wagers.'],
 ['porchlight','Porchlight Paths','reunion',8,'route','Walk the neighborhood and find the shortest safe route home.','Move one space at a time along open sidewalks; reach the porch in the fewest steps.','Original grid-route puzzle; no timed reactions required.'],
 ['blockline','Block Party Lineup','friday',7,'lineup','Put the neighborhood performers in the correct order.','Use position clues to arrange the performers in order.','Original logic and sequencing challenge.'],
 ['crown','The Family Crown','reunion',11,'mix','Earn the crown across knowledge, memory and precision.','Alternate a quiz, a memory plate and a backyard throw.','Three-skill championship']
].map(([v,title,room,art,kind,sub,goal,theme])=>({v,title,room,art,kind,sub,goal,theme}));
const catalog=defs.map(d=>({v:d.v,title:d.title,sub:d.sub,cats:['orig',d.room],icon:'showdown',h1:'#2a1720',h2:'#cba45d',original:true,art:d.art,keys:'mclearn original '+d.room+' '+d.kind,stat:()=>{const p=L.get('v8-'+d.v+'-best',0);return p?'Best '+p:'New game'}}));
const topics=[
 ['Which decade first saw the Apollo 11 Moon landing?',['1960s','1970s','1950s','1980s'],0,'Apollo 11 landed in 1969.'],
 ['What device commonly played cassette tapes on the go?',['Portable cassette player','Slide projector','Typewriter','Film camera'],0,'Portable cassette players made music mobile.'],
 ['Which instrument has black and white keys?',['Piano','Trumpet','Violin','Drum'],0,'The piano uses a keyboard to produce notes.'],
 ['What is a vinyl record played on?',['Turntable','Scanner','Projector','Calculator'],0,'A turntable rotates a record beneath a stylus.'],
 ['Which state is home to Jackson and the Mississippi Delta?',['Mississippi','Alabama','Georgia','Texas'],0,'Jackson is Mississippi’s capital.'],
 ['What does a hometown library lend?',['Books','Driver licenses','Gasoline','Airline tickets'],0,'Libraries lend books and other resources.'],
 ['What carries a televised picture and sound through the air?',['Broadcast signal','Postal stamp','Compass','Thermometer'],0,'A broadcast signal carries information.'],
 ['Which artist is known for blues guitar and the song “The Thrill Is Gone”?',['B.B. King','Louis Armstrong','Duke Ellington','Scott Joplin'],0,'B.B. King was a major blues guitarist.'],
 ['What does an album’s liner note typically contain?',['Credits and recording information','A grocery receipt','A road map','A weather forecast'],0,'Liner notes identify contributors and context.'],
 ['What does a decade represent?',['Ten years','Five years','Twelve months','A century'],0,'A decade is ten years.'],
 ['What instrument is frequently associated with jazz musician Louis Armstrong?',['Trumpet','Harp','Tuba','Flute'],0,'Armstrong was a celebrated trumpet player.'],
 ['Which is a form of digital communication?',['Email','Stone carving','Smoke-free cooking','Handwritten postcard'],0,'Email sends electronic messages.']
];
const sayings=[
 ['A stitch in time saves…',['nine','twenty','money','daylight'],0,'Fix a small problem early before it becomes bigger.'],
 ['Don’t count your chickens before…',['they hatch','the bell rings','you eat','the rain stops'],0,'Avoid assuming a result before it happens.'],
 ['A watched pot never…',['boils','cools','shines','falls'],0,'Waiting can make time feel slower.'],
 ['Many hands make…',['light work','heavy bags','quick money','new shoes'],0,'Teamwork makes work easier.'],
 ['Look before you…',['leap','sleep','eat','sing'],0,'Think about the consequences before acting.'],
 ['Where there’s a will, there’s…',['a way','a wall','a wheel','a window'],0,'Determination helps overcome challenges.'],
 ['Actions speak louder than…',['words','music','cars','bells'],0,'What you do matters more than what you say.'],
 ['The early bird catches the…',['worm','rain','train','leaf'],0,'Getting started early can help.'],
 ['Don’t put all your eggs in one…',['basket','pan','box','cup'],0,'Avoid relying on a single option.'],
 ['Slow and steady wins the…',['race','raffle','game of chance','argument'],0,'Persistence can overcome haste.'],
 ['Two heads are better than…',['one','three','five','ten'],0,'Working together can improve decisions.'],
 ['Practice makes…',['perfect','a shortcut','a rule','a recipe'],0,'Repeated practice helps build skill.']
];
const bible=[
 ['Who built the ark in Genesis?',['Noah','Moses','David','Solomon'],0,'Noah builds the ark in Genesis 6–9.'],
 ['Who led the Israelites out of Egypt?',['Moses','Peter','Paul','Samuel'],0,'Exodus recounts Moses leading the Israelites.'],
 ['Which shepherd defeated Goliath?',['David','Joseph','Joshua','Jonah'],0,'The story appears in 1 Samuel 17.'],
 ['Who was swallowed by a great fish?',['Jonah','Daniel','Elijah','Isaiah'],0,'Jonah 1–2 tells this story.'],
 ['Which book opens with creation?',['Genesis','Revelation','Acts','Romans'],0,'Genesis opens with the creation account.'],
 ['Who was known for asking God for wisdom?',['Solomon','Cain','Esau','Saul'],0,'Solomon asks for wisdom in 1 Kings 3.'],
 ['Who was placed in a den of lions?',['Daniel','Noah','Aaron','John'],0,'Daniel 6 tells the account.'],
 ['What is the name of Jesus’ mother?',['Mary','Ruth','Esther','Martha'],0,'Mary is identified in the Gospel accounts.'],
 ['Who was Ruth’s mother-in-law?',['Naomi','Sarah','Rebecca','Deborah'],0,'The book of Ruth recounts their relationship.'],
 ['Which disciple denied knowing Jesus three times?',['Peter','Thomas','John','Andrew'],0,'The denial appears in the Gospel accounts.'],
 ['Which biblical book contains many songs and prayers?',['Psalms','Numbers','Esther','Acts'],0,'Psalms is a collection of poetic texts.'],
 ['Who received a coat of many colors in a familiar translation?',['Joseph','Jacob','Isaac','Abraham'],0,'Genesis 37 recounts Joseph’s distinctive garment.']
];
const foods=['Ribs','Cornbread','Mac & cheese','Baked beans','Coleslaw','Corn','Greens','Sweet potato','Fruit salad','Lemonade'];
const cooks=[['Mama Jean','yellow apron','pickle relish','green bowl'],['Uncle Ray','blue apron','dill','white bowl'],['Miss Loretta','yellow apron','mustard','blue bowl'],['Cousin Dre','blue apron','paprika','red bowl'],['Aunt Evelyn','red apron','pickle relish','white bowl'],['Brother Earl','green apron','dill','red bowl']];
const cases=['Who gets the last piece of cornbread?','Should the cook control the playlist?','Is the best seat saved for Grandma?','Should a domino slam count as style points?','Who should pack the leftovers first?','Is a second plate before dessert acceptable?','Should kids choose the next family game?','Who gets to name the family reunion team?','Should the dessert table open early?','Should the cookout start with music or games?'];
const modeText={standard:'Friendly defaults; play the regular game.',custom:'Choose difficulty and round count (and judge names in Court).',tournament:'Three equal-difficulty Intermediate heats; win by reaching the championship score. No money or external leaderboard.',trinity:'Three stages: Foundation, Focus and Mastery. Complete all three at rising difficulty; average 75 and score at least 60 in every stage.'};
const levels=['Beginner','Intermediate','Expert'];
const detail={
 change:['Read the fictional order, amount paid and price; choose the correct change.','Exact change earns 100 points; incorrect earns 0, with an explanation.','Beginner: single item; Intermediate: multiples; Expert: two item types.'],
 route:['Start at the street and move up, down, left, or right. Blocked tiles cannot be entered.','100 points for the shortest route; subtract 10 points for each extra move.','Beginner: 4×4; Intermediate: 5×5; Expert: 6×6, with more obstacles.'],
 lineup:['Read the position clues, select starting positions, and arrange the performers. Undo or reset before submitting.','Each correct position earns an equal share of 100 points.','Beginner: three performers; Intermediate: four; Expert: five.'],
 grill:['Set heat, time and seasoning to match the judge’s order. Fictional units only.','Score = 100 minus the combined absolute heat/time error and any seasoning penalty, multiplied by the difficulty penalty.','Beginner: 1.5× error; Intermediate: 2×; Expert: 3×.'],
 detective:['Read the clue cards and compare every cook’s apron, seasoning and bowl.','Select the uniquely matching cook. Correct earns 100; incorrect earns 0.','Beginner: 3 suspects/3 clues; Intermediate: 4 suspects/3 clues; Expert: 5 suspects/2 clues.'],
 plate:['Study the entire food order before hiding it, then tap foods in exactly that order.','Each correct position earns an equal share of 100 points.','Beginner: 3 foods; Intermediate: 4; Expert: 5.'],
 aim:['Read target distance and wind. Set aim near 50 minus wind, then use power to match distance.','Score is 100 minus distance error multiplied by the difficulty penalty.','Beginner: 1.5× error; Intermediate: 2×; Expert: 3×.'],
 rhythm:['Study the beat sequence, hide it, then tap the pads in the same order.','Each correct position earns an equal share of 100 points. No musical timing requirement.','Beginner: 3 beats; Intermediate: 4; Expert: 5.'],
 quiz:['Read the question, choose one answer, and review the explanation.','Correct earns 100; incorrect earns 0.','Beginner: 2 choices; Intermediate: 3; Expert: 4.'],
 sayings:['Complete each familiar expression, then review its meaning.','Correct earns 100; incorrect earns 0.','Beginner: 2 choices; Intermediate: 3; Expert: 4.'],
 bible:['Select an answer and review the associated Bible story reference.','Correct earns 100; incorrect earns 0.','Beginner: 2 choices; Intermediate: 3; Expert: 4.'],
 court:['Two advocates take turns presenting arguments. A separate jury records one collective verdict.','A jury verdict earns one point; a tie splits the point. Most points wins.','Beginner: informal discussion; Intermediate: give specific reasons; Expert: address a counterargument. Jury is responsible for judging the debate.'],
 mix:['Cycle between knowledge, memory and precision challenges.','Score each round out of 100; average all rounds.','Difficulty changes answer choices, sequence length and throw precision.']
};
const availableModes=d=>d.kind==='court'?Object.entries(modeText).filter(([k])=>k==='standard'||k==='custom'):Object.entries(modeText);
const guides=defs.reduce((o,d)=>(o[d.v]={goal:d.goal,turn:[detail[d.kind][0],detail[d.kind][1],'Select a format, then Start. After a round, read feedback and continue.'],win:[d.kind==='court'?'Each jury vote awards a point to an advocate. The advocate with the most votes wins; ties are shared.':'Every round earns 0–100 points. Your final score is the average. Reach the mode target to win.'],modes:availableModes(d).map(([k,v])=>[k[0].toUpperCase()+k.slice(1),d.kind==='court'?(k==='standard'?'Five jury verdicts; most points wins.':'Choose jury rounds and discussion difficulty.'):v]),keys:['Use touch, mouse, or Tab and Enter. Labeled sliders also support arrow keys.'],tips:[d.theme,detail[d.kind][2],d.kind==='court'?'Start with informal discussion; every verdict comes from the jury.':'Start at Beginner before attempting Expert or Trinity.']},o),{});
if(S.howto&&S.howto._G) Object.assign(S.howto._G,guides);
let current=null;
function renderGame(d){
 const root=$('view-'+d.v); if(!root)return;
 let st=null, memoryTimer=null, pending=0;
 const stop=()=>{clearTimeout(memoryTimer);pending++;};
 const saved=L.get('v8-'+d.v+'-config',{}), cfg={mode:availableModes(d).some(([m])=>m===saved.mode)?saved.mode:'standard',level:clamp(+saved.level||0,0,2),rounds:clamp(+saved.rounds||5,3,10)};
 let active=false;
 // keyboard players keep their place: after a redraw, move focus to the next sensible control (keyboard input only)
 function refocus(host,sel){if(Date.now()-(window.__v8key||0)>2000)return;const a=document.activeElement;if(a&&a!==document.body&&!root.contains(a))return;requestAnimationFrame(()=>{const t=host.querySelector(sel)||host.querySelector('button:not([disabled]),select,input');if(t)t.focus()})}
 function setup(){
   stop();active=false;st=null;
   // only replace the dedicated new-game panel; retain the common gbar
   const host=root.querySelector('.v8-game');
   host.innerHTML=`<div class="v8-gamehead art-${d.art}"><div><span class="v8-exclusive">McLearn Original</span><h1>${esc(d.title)}</h1><p>${esc(d.sub)}</p></div></div>
   <div class="v8-layout"><section class="v8-panel"><h2>Select your play</h2><div class="v8-modegrid">${availableModes(d).map(([m,t])=>`<button type="button" class="v8-mode ${cfg.mode===m?'selected':''}" data-mode="${m}" aria-pressed="${cfg.mode===m}"><b>${m==='custom'?'Custom Play':m==='standard'?'Standard Play':m==='tournament'?'Tournament Play':'Trinity Play'}</b><span>${esc(d.kind==='court'?(m==='standard'?'Five jury verdicts; most points wins.':'Choose discussion difficulty and verdict count.'):t)}</span></button>`).join('')}</div>
   <div class="v8-controls"><label>Difficulty<select id="v8level-${d.v}">${levels.map((x,i)=>`<option value="${i}" ${i===cfg.level?'selected':''}>${x}</option>`).join('')}</select></label><label>Rounds<select id="v8rounds-${d.v}">${[3,5,7,10].map(x=>`<option ${x===cfg.rounds?'selected':''}>${x}</option>`).join('')}</select></label></div>
   ${d.kind==='court'?'<p>Local multiplayer: you need two advocates and at least one separate juror. Hand the device to the current role.</p><label>Advocate A<input id="v8-a" maxlength="24" value="Team A"></label><label>Advocate B<input id="v8-b" maxlength="24" value="Team B"></label>':''}
   <button class="v8-action" data-start>Start game</button></section><aside class="v8-panel"><h2>How to play</h2><p>${esc(d.goal)}</p><ol><li>Choose your format and begin.</li><li>Follow the on-screen instructions to complete each round.</li><li>${d.kind==='court'?'A separate jury records its vote.':'Review your score and feedback, then advance.'}</li></ol><p><b>Scoring:</b> ${esc(detail[d.kind][1])}</p><p><b>Difficulty:</b> ${esc(detail[d.kind][2])}</p>${d.kind==='court'?'':`<p><b>Record:</b> ${L.get('v8-'+d.v+'-best',0)} / 100</p>`}<button class="v8-secondary" data-htopen="${d.v}">Full rules & controls</button></aside></div>`;
   host.querySelectorAll('[data-mode]').forEach(b=>b.onclick=()=>{cfg.mode=b.dataset.mode;setup()});
   $(`v8level-${d.v}`).onchange=e=>{cfg.level=+e.target.value;};
   $(`v8rounds-${d.v}`).onchange=e=>{cfg.rounds=+e.target.value;};
   $(`v8rounds-${d.v}`).disabled=cfg.mode!=='custom';
   refocus(host,`[data-mode="${cfg.mode}"]`);
   $(`v8level-${d.v}`).disabled=cfg.mode==='trinity'||cfg.mode==='tournament';
   host.querySelector('[data-start]').onclick=()=>{
     L.set('v8-'+d.v+'-config',cfg); active=true;
     const n=cfg.mode==='trinity'||cfg.mode==='tournament'?3:cfg.mode==='standard'?5:cfg.rounds;
     st={mode:cfg.mode,level:cfg.level,n,round:0,scores:[],wins:[0,0],names:d.kind==='court'?[$('v8-a').value.trim()||'Team A',$('v8-b').value.trim()||'Team B']:[],used:[],phase:'',seq:[],answer:[]};
     next();
   };
 }
 function difficulty(){return st.mode==='trinity'?st.round:st.mode==='tournament'?1:st.level;}
 function stage(kind, inner, instruction){
   const host=root.querySelector('.v8-game');
   host.innerHTML=`<div class="v8-playing"><div><span class="v8-exclusive">McLearn Original</span><h1>${esc(d.title)}</h1></div><div class="v8-session"><span>${esc(st.mode==='trinity'?['Foundation','Focus','Mastery'][st.round]:st.mode==='tournament'?'Championship heat':levels[difficulty()])}</span><strong>Round ${st.round+1} / ${st.n}</strong><span aria-live="polite">Score ${d.kind==='court'?st.wins.join(' – '):st.scores.length?Math.round(st.scores.reduce((a,b)=>a+b,0)/st.scores.length):'—'}</span></div></div>
   <div class="v8-stage"><p class="v8-instruction">${esc(instruction)}</p><div class="v8-playbody">${inner}</div></div><div class="v8-bottom"><button class="v8-secondary" data-exit>Exit to setup</button><button class="v8-secondary" data-htopen="${d.v}">Rules</button></div>`;
   host.querySelector('[data-exit]').onclick=()=>{if(confirm('End this round and return to setup?')) setup()};
   refocus(host,kind==='result'?'[data-next]':'.v8-playbody button:not([disabled]),.v8-playbody input,.v8-playbody select');
   return host.querySelector('.v8-playbody');
 }
 function result(score,msg){
   stop(); st.scores.push(clamp(Math.round(score),0,100));
   const last=st.round+1===st.n;
   const b=stage('result',`<section class="v8-result"><div class="v8-score">${d.kind==='court'?'Vote recorded':st.scores.at(-1)+'/100'}</div><p>${esc(msg)}</p><button class="v8-action" data-next>${last?'See final result':'Next round'}</button></section>`,'Round complete');
   b.querySelector('[data-next]').onclick=()=>{st.round++;last?finish():next()};
 }
 function finish(){
   stop();active=false;
   const score=Math.round(st.scores.reduce((a,b)=>a+b,0)/st.n), target=st.mode==='trinity'?75:st.mode==='tournament'?80:[65,70,75][st.level];
   const won=score>=target&&(st.mode!=='trinity'||st.scores.every(x=>x>=60));
   const verdict=d.kind==='court'?(st.wins[0]===st.wins[1]?'Shared verdict':st.names[st.wins[0]>st.wins[1]?0:1]+' wins the court'):(won?'Challenge complete!':'Keep practicing');
   if(d.kind!=='court'){L.set('v8-'+d.v+'-best',Math.max(score,L.get('v8-'+d.v+'-best',0)));S.onResult?.(d.v,won?'w':'l',{score,pro:won&&st.mode==='trinity'});}else{S.family?._stamp?.(d.v,false);}
   const host=root.querySelector('.v8-game');host.innerHTML=`<div class="v8-panel v8-finish"><span class="v8-exclusive">McLearn Original</span><h1>${esc(verdict)}</h1><div class="v8-score">${d.kind==='court'?st.wins.join(' – '):score+' / 100'}</div><p>${d.kind==='court'?'Your jury’s votes determined this result.':'Target: '+target+(st.mode==='trinity'?' · Each stage: 60+':'')+' · '+(won?'Goal achieved':'Try another round')}</p><div class="v8-heat">${st.scores.map((x,i)=>`<span>${st.mode==='trinity'?['Foundation','Focus','Mastery'][i]:'Round '+(i+1)}<b>${d.kind==='court'?'Vote':x}</b></span>`).join('')}</div><button data-replay class="v8-action">Play again</button><button class="v8-secondary" data-go="lobby">Back to Arena</button></div>`;host.querySelector('[data-replay]').onclick=setup;
   refocus(root.querySelector('.v8-game'),'button');
 }
 function used(pool){let choices=pool.filter(x=>!st.used.includes(x));if(!choices.length){st.used=[];choices=pool}const item=pick(choices);st.used.push(item);return item}
 function quiz(pool){
   const q=used(pool), choices=q[1].map((a,i)=>({a,i})), wrong=shuffle(choices.filter(x=>x.i!==q[2])), answers=shuffle([choices[q[2]],...wrong.slice(0,difficulty()+1)]);
   const b=stage('quiz',`<h2>${esc(q[0])}</h2><div class="v8-choice">${answers.map(x=>`<button data-ans="${x.i}">${esc(x.a)}</button>`).join('')}</div>${difficulty()===0?'<p>Take your time. Read every answer.</p>':''}`,'Choose one answer');
   b.querySelectorAll('[data-ans]').forEach(x=>x.onclick=()=>{const ok=+x.dataset.ans===q[2];result(ok?100:0,(ok?'Correct! ':'Correct answer: '+q[1][q[2]]+'. ')+q[3])})
 }
 function deduction(){
   const p=used(cooks); const options=shuffle([p,...shuffle(cooks.filter(c=>c!==p)).slice(0,2+difficulty())]); const pairs=shuffle([[1,2],[1,3],[2,3]]); const attrs=difficulty()===2?(pairs.find(a=>options.filter(c=>a.every(i=>c[i]===p[i])).length===1)||[1,2,3]):[1,2,3];
   const b=stage('deduction',`<div class="v8-clues"><h2>Clue cards</h2>${attrs.map(i=>`<span>${esc(p[i])}</span>`).join('')}</div><div class="v8-choice">${options.map((c,i)=>`<button data-cook="${cooks.indexOf(c)}"><b>${c[0]}</b><small>${c.slice(1).join(' · ')}</small></button>`).join('')}</div>`,'Which cook matches every clue?');
   b.querySelectorAll('[data-cook]').forEach(x=>x.onclick=()=>result(cooks[+x.dataset.cook]===p?100:0,'The mystery cook was '+p[0]+'. Their clues: '+p.slice(1).join(', ')+'.'));
 }
 function numbers(kind){
   const aim=kind==='aim',lv=difficulty(), item=aim?['Beanbag toss','Ring toss','Horseshoes'][st.round%3]:pick(['Southern ribs','Grilled corn','Barbecue chicken','Vegetable skewers']);
   const wind=aim?Math.floor(Math.random()*41)-20:0, dist=aim?40+Math.floor(Math.random()*41):0;
   const heat=aim?0:20+Math.floor(Math.random()*61), time=aim?0:25+Math.floor(Math.random()*51), season=aim?0:pick(['Smoky','Sweet','Savory']);
   let a=50,p=50,s='Smoky';
   const b=stage(kind,`<div class="v8-sim"><div class="v8-target art-${aim?6:4}"><h2>${esc(item)}</h2><p>${aim?'Target '+dist+' · wind '+(wind>=0?'+':'')+wind:'Judge’s order: heat '+heat+' · time '+time+' · '+season}</p></div><label>${aim?'Aim (left/right)':'Heat'} <output data-av>50</output><input data-a type="range" min="0" max="100" value="50"></label><label>${aim?'Power':'Cook time'} <output data-pv>50</output><input data-p type="range" min="0" max="100" value="50"></label>${aim?'':'<label>Seasoning<select data-s><option>Smoky</option><option>Sweet</option><option>Savory</option></select></label>'}<p>${aim?'A centered aim is 50. Wind shifts the throw; power determines distance.':'Use fictional game units and match the judge’s requested values.'}</p><button data-shoot class="v8-action">${aim?'Throw':'Serve the judges'}</button></div>` ,aim?'Set aim and power':'Match the judge’s order');
   b.querySelector('[data-a]').oninput=e=>{a=+e.target.value;b.querySelector('[data-av]').textContent=a};
   b.querySelector('[data-p]').oninput=e=>{p=+e.target.value;b.querySelector('[data-pv]').textContent=p};
   if(!aim)b.querySelector('[data-s]').onchange=e=>s=e.target.value;
   b.querySelector('[data-shoot]').onclick=()=>{
     const error=aim?Math.hypot(a-50+wind,p-dist):Math.abs(a-heat)+Math.abs(p-time)+(s!==season?20:0);
     const score=100-error*[1.5,2,3][lv];
     result(score,aim?'Your landing was '+Math.round(error)+' units from the target.':'Judge’s score: '+(s===season?'seasoning matched':'seasoning missed')+'; heat/time difference '+(Math.abs(a-heat)+Math.abs(p-time))+' units.');
   };
 }
 function recall(rhythm){
   const source=rhythm?['Kick','Snare','Hi-hat','Clap']:foods, count=3+difficulty();
   const seq=rhythm?Array.from({length:count},()=>pick(source)):shuffle(source).slice(0,count);
   let i=0,heard=[],audioOn=false;
   const tone=(name)=>{
     if(!rhythm||!audioOn)return;
     try{const C=window.AudioContext||window.webkitAudioContext;if(!C)return;const ctx=window.McArenaV8.audio||(window.McArenaV8.audio=new C());if(ctx.state==='suspended')ctx.resume().catch(()=>{});const osc=ctx.createOscillator(),gain=ctx.createGain();osc.type=['sine','triangle','square','triangle'][source.indexOf(name)];osc.frequency.value=[75,180,700,320][source.indexOf(name)];gain.gain.setValueAtTime(.055,ctx.currentTime);gain.gain.exponentialRampToValueAtTime(.001,ctx.currentTime+.18);osc.connect(gain);gain.connect(ctx.destination);osc.start();osc.stop(ctx.currentTime+.2)}catch{}
   };
   const b=stage('memory',`<h2>${rhythm?'Learn the beat':'Remember the order'}</h2><div class="v8-pattern ${rhythm?'v8-rhythm':''}" aria-live="polite">${seq.map((x,j)=>`<span data-beat="${j}" class="beat-${source.indexOf(x)}">${esc(x)}</span>`).join('')}</div>${rhythm?'<button class="v8-secondary" data-listen>Listen & watch</button>':''}<button class="v8-action" data-recall>Ready — hide the ${rhythm?'pattern':'order'}</button><p>Remember all ${count} items in sequence.</p>`,'Study the sequence');
   if(rhythm)b.querySelector('[data-listen]').onclick=()=>{
      audioOn=true;stop();const run=pending,play=b.querySelector('[data-listen]'),pads=[...b.querySelectorAll('[data-beat]')];play.disabled=true;let j=0;
      const step=()=>{if(run!==pending)return;pads.forEach(x=>x.classList.remove('beat-active'));if(j>=seq.length){play.disabled=false;return}pads[j].classList.add('beat-active');tone(seq[j++]);memoryTimer=setTimeout(step,420)};step();
   };
   b.querySelector('[data-recall]').onclick=()=>{stop();
      const bb=stage('memory',`<h2>${rhythm?'Rebuild the rhythm':'Build the plate'}</h2><p data-heard aria-live="polite">0 / ${count} selected</p><div class="v8-choice ${rhythm?'v8-rhythm':''}">${source.map((x,j)=>`<button data-item="${j}" class="beat-${j}">${esc(x)}</button>`).join('')}</div>`,'Choose the items in the same order');
      bb.querySelectorAll('[data-item]').forEach(x=>x.onclick=()=>{
        heard.push(source[+x.dataset.item]);tone(source[+x.dataset.item]); i++;
        bb.querySelector('[data-heard]').textContent=heard.join(' · ')+' ('+i+'/'+count+')';
        if(i===count){const correct=heard.filter((x,j)=>x===seq[j]).length;result(100*correct/count,'Correct order: '+seq.join(' · ')+'. You matched '+correct+' of '+count+'.')}
      });
   };
 }
 function court(){
   const q=used(cases);
   let turn=0;
   const say=()=>{const b=stage('court',`<h2>${esc(q)}</h2><p>Advocate: <strong>${esc(st.names[turn])}</strong></p><p>${difficulty()===2?'Present your case and respond to a counterargument.':difficulty()===1?'Present your case and give at least two specific reasons.':'Present your argument to the room.'}</p><button data-done class="v8-action">Argument complete</button>`,'Pass the device to the advocate');
     b.querySelector('[data-done]').onclick=()=>{if(turn++===0)say();else vote()}
   };
   const vote=()=>{const b=stage('court',`<h2>Jury verdict</h2><p>Jurors only: choose the stronger case. Do not vote for yourself.</p><div class="v8-choice">${st.names.map((x,i)=>`<button data-vote="${i}">${esc(x)}</button>`).join('')}<button data-vote="2">Tie / shared verdict</button></div>`,'Hand this device to the jury');
     b.querySelectorAll('[data-vote]').forEach(x=>x.onclick=()=>{const i=+x.dataset.vote;if(i===2){st.wins[0]+=.5;st.wins[1]+=.5}else st.wins[i]++;result(100,i===2?'Shared verdict.':st.names[i]+' receives the jury vote.')})
   };say();
 }
 function change(){
   const lv=difficulty(), a=2+Math.floor(Math.random()*8), n=lv?2+Math.floor(Math.random()*3):1, b=lv===2?1+Math.floor(Math.random()*5):0;
   const total=a*n+b, paid=Math.ceil((total+1)/5)*5, correct=paid-total;
   const distract=[...new Set([Math.max(0,correct-1),correct+1,correct+2,correct+3])].filter(x=>x!==correct);
   const choices=shuffle([correct,...shuffle(distract).slice(0,lv+1)]);
   const host=stage('change',`<div class="southern-receipt"><span>FAMILY FISH FRY · PRACTICE</span><h2>Order total</h2><p>${n} fish plate${n===1?'':'s'} × $${a}</p>${b?'<p>Sweet tea $'+b+'</p>':''}<hr><p>Paid: $${paid}</p></div><h2>How much change?</h2><div class="v8-choice">${choices.map(x=>'<button data-change="'+x+'">$'+x+'</button>').join('')}</div>`,'Work out the transaction. This is a fictional game, not a purchase.');
   host.querySelectorAll('[data-change]').forEach(x=>x.onclick=()=>result(+x.dataset.change===correct?100:0,'Total $'+total+'; paid $'+paid+'; change $'+correct+'.'));
 }
 function route(){
   const n=4+difficulty(), goal=n*n-1, blocked=new Set();
   const safe=new Set([0]);let row=0,col=0;
   while(row<n-1||col<n-1){if(row===n-1||(col<n-1&&Math.random()<.5))col++;else row++;safe.add(row*n+col);}
   for(let i=0;i<n*n;i++)if(!safe.has(i)&&Math.random()<.44)blocked.add(i);
   let pos=0,moves=0;
   const neighbors=i=>{const r=Math.floor(i/n),c=i%n;return [r>0?i-n:-1,r<n-1?i+n:-1,c>0?i-1:-1,c<n-1?i+1:-1].filter(j=>j>=0&&!blocked.has(j))};
   const best=2*(n-1);
   const host=stage('route',`<h2>Find the porch</h2><p>Shortest possible route: ${best} moves.</p><div data-board class="southern-route" style="--cols:${n}"></div><p data-route-log aria-live="polite"></p><button class="v8-secondary" data-reset-route>Restart path</button>`,'Select an open adjacent sidewalk tile. No diagonal moves.');
   const board=host.querySelector('[data-board]');
   function draw(){board.replaceChildren(); const legal=neighbors(pos);
     for(let i=0;i<n*n;i++){const b=document.createElement('button');b.type='button';b.dataset.cell=i;b.className=blocked.has(i)?'blocked':i===pos?'current':i===goal?'goal':'open';b.disabled=!legal.includes(i);b.textContent=i===pos?'You':i===goal?'Home':blocked.has(i)?'×':'·';b.setAttribute('aria-label','Row '+(Math.floor(i/n)+1)+', column '+(i%n+1)+': '+(i===pos?'your position':i===goal?'home':blocked.has(i)?'blocked':'walkway'));b.onclick=()=>{if(!neighbors(pos).includes(i))return;pos=i;moves++;if(pos===goal)result(Math.max(0,100-10*(moves-best)),'You reached home in '+moves+' moves. Best possible: '+best+'.');else{draw();board.querySelector('button:not(:disabled)')?.focus()}};board.append(b)}
     host.querySelector('[data-route-log]').textContent='Moves: '+moves+' · Position: row '+(Math.floor(pos/n)+1)+', column '+(pos%n+1);
   } host.querySelector('[data-reset-route]').onclick=()=>{pos=0;moves=0;draw()};draw();
 }
 function lineup(){
   const names=shuffle(['Poet','Drummer','Dancer','Comedian','Step team']).slice(0,3+difficulty());
   const answer=shuffle(names), placed=[];
   const clues=shuffle(answer.slice(0,-1).map((x,i)=>x+' performs immediately before '+answer[i+1]+'.'));
   const host=stage('lineup',`<h2>Set the running order</h2><ul class="southern-clues">${clues.map(x=>'<li>'+esc(x)+'</li>').join('')}</ul><ol data-line-slots aria-live="polite"></ol><div class="v8-choice" data-act></div><div class="southern-actions"><button class="v8-secondary" data-undo>Undo</button><button class="v8-secondary" data-reset>Reset</button><button class="v8-action" data-submit>Submit lineup</button></div>`,'Arrange each act once; read all clues before submitting.');
   const controls=host.querySelector('[data-act]'), slots=host.querySelector('[data-line-slots]');
   function draw(){slots.innerHTML=answer.map((_,i)=>'<li>'+esc(placed[i]||'Open slot')+'</li>').join('');controls.replaceChildren();for(const name of names){const b=document.createElement('button');b.textContent=name;b.disabled=placed.includes(name);b.onclick=()=>{placed.push(name);draw();controls.querySelector('button:not(:disabled)')?.focus()};controls.append(b)}host.querySelector('[data-submit]').disabled=placed.length!==answer.length;host.querySelector('[data-undo]').disabled=!placed.length}
   host.querySelector('[data-undo]').onclick=()=>{placed.pop();draw()};host.querySelector('[data-reset]').onclick=()=>{placed.length=0;draw()};host.querySelector('[data-submit]').onclick=()=>{if(placed.length!==answer.length)return;const correct=placed.filter((x,i)=>x===answer[i]).length;result(100*correct/answer.length,'Correct order: '+answer.join(' → ')+'. You matched '+correct+' of '+answer.length+'.')};draw();
 }
 function next(){
   const kind=d.kind==='mix'?['quiz','plate','aim'][st.round%3]:d.kind;
   if(kind==='quiz'||kind==='sayings'||kind==='bible')quiz(kind==='sayings'?sayings:kind==='bible'?bible:topics);
   else if(kind==='detective')deduction();else if(kind==='grill'||kind==='aim')numbers(kind);
   else if(kind==='plate'||kind==='rhythm')recall(kind==='rhythm');
   else if(kind==='court')court();else if(kind==='change')change();else if(kind==='route')route();else if(kind==='lineup')lineup();
 }
 S.games[d.v]={onShow(){if(!root.querySelector('.v8-game').children.length)setup()},onHide(){stop();const b=root.querySelector('[data-listen]');if(b)b.disabled=false;root.querySelectorAll('.beat-active').forEach(x=>x.classList.remove('beat-active'))},_v8:true};
}
for(const d of defs){const root=document.createElement('main');root.id='view-'+d.v;root.className='gwrap hidden v8-original';root.innerHTML='<div class="v8-game"></div>';document.getElementById('view-lobby').after(root);renderGame(d)}
window.McArenaV8={catalog,defs,groups,guides,modeText,version:'9.0-southern-preview'};
})();
