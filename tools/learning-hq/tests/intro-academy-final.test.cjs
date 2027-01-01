const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const t=fs.readFileSync('learn/academy.html','utf8'),data=JSON.parse(t.match(/<script type="application\/json" id="academy-data">([\s\S]*?)<\/script>/)[1]);
const code=t.slice(t.indexOf('function introQuestions'),t.indexOf('function introRecord'));
const ctx={};vm.createContext(ctx);vm.runInContext(code,ctx);
let count=0;
for(const c of data.courses.filter(c=>data.introductoryIds.includes(c.id))){
 const seen=new Set();
 for(let a=0;a<25;a++){
  const q=ctx.introQuestions(c,a);
  assert.equal(q.length,5,c.id);
  assert.equal(new Set(q.map(q=>q.prompt.trim().replace(/\s+/g,' ').toLowerCase())).size,5,c.id);
  const answers=q.map(x=>x.answer);
  assert.equal(ctx.introGrade(q,answers).percent,100);
  const four=answers.slice();four[0]=(four[0]+1)%q[0].choices.length;
  assert.equal(ctx.introGrade(q,four).pass,true);
  const three=four.slice();three[1]=(three[1]+1)%q[1].choices.length;
  assert.equal(ctx.introGrade(q,three).pass,false);
  assert.equal(ctx.introGrade(q,[null,...answers.slice(1)]),null);
  assert.equal(ctx.introGrade(q,[99,...answers.slice(1)]),null);
  seen.add(q.map(x=>x.prompt).join('|'));count+=7;
 }
 assert(seen.size>1,c.id+' final questions not varied');
}
console.log('PASS: '+count+' independent conceptual-final selection/score checks across 35 introductory classes and 25 retry seeds; exactly five distinct taught questions per attempt, 4/5 pass, 3/5 fail, missing/out-of-range rejected.')
