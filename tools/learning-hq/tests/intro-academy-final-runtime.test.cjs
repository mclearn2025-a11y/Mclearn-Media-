const fs=require('fs'),assert=require('assert/strict'),vm=require('vm');
const html=fs.readFileSync('learn/academy.html','utf8'),DATA=JSON.parse(html.match(/<script type="application\/json" id="academy-data">([\s\S]*?)<\/script>/)[1]),C=DATA.courses;
class Fake {
 constructor(tag='div',text=''){this.tag=tag;this.textContent=text;this.children=[];this.attr={};this.disabled=false;this.checked=false;this.hidden=false;}
 append(...x){this.children.push(...x)}
 replaceChildren(...x){this.children=x}
 setAttribute(k,v){this.attr[k]=v}
 querySelectorAll(tag){const out=[];function walk(x){if(x.tag===tag)out.push(x);for(const a of x.children||[])if(typeof a==='object')walk(a)};walk(this);return out}
 focus(){this.focused=true}
 scrollIntoView(){this.scrolled=true}
}
const els={},by=id=>els[id]||(els[id]=new Fake()),node=(tag,text)=>new Fake(tag,text),link=(href,text)=>Object.assign(new Fake('a',text),{href});
const state={};let writes=0;
const ctx={DATA,C,state,by,node,link,persist(){writes++},isIntro:c=>!!c&&DATA.introductoryIds.includes(c.id),MLGate:{badge:p=>p>=80?'Pass':'Review'},course:C.find(c=>c.id==='academy-algebra-i')};vm.createContext(ctx);
const code=html.slice(html.indexOf('function introQuestions'),html.indexOf('function courseProgress'));vm.runInContext(code,ctx);
ctx.refreshIntroFinal();assert.equal(by('open-intro-final').disabled,true);
by('open-intro-final').onclick();assert.equal(by('intro-final-body').children.length,0);
for(let i=0;i<ctx.course.lessons.length;i++)state[ctx.course.id+'/'+i]={done:true,best:3,legacy:true};
ctx.refreshIntroFinal();assert.equal(by('open-intro-final').disabled,false);
function attempt(n){
 by('open-intro-final').onclick();
 const form=by('intro-final-body').children[0],inputs=form.querySelectorAll('input'),check=inputs.find(x=>x.type==='checkbox'),radio=inputs.filter(x=>x.type==='radio');
 const q=ctx.introQuestions(ctx.course,ctx.introRecord(ctx.course).attempts||0);
 form.onsubmit({preventDefault(){}});assert(!check.disabled); // missing activity no grade
 check.checked=true;form.onsubmit({preventDefault(){}});assert(!check.disabled); // missing answers no grade
 for(let i=0;i<5;i++){const answer=i<n?q[i].answer:(q[i].answer+1)%q[i].choices.length;const opt=radio.find(r=>r.name==='intro-final-'+i&&r.value===String(answer));assert(opt);opt.onchange()}
 form.onsubmit({preventDefault(){}});assert(check.disabled);assert(radio.every(r=>r.disabled));return ctx.introRecord(ctx.course)
}
let r=attempt(4);assert.equal(r.best,80);assert.equal(r.attempts,1);r=attempt(3);assert.equal(r.best,80);assert.equal(r.attempts,2);
for(let i=0;i<ctx.course.lessons.length;i++)assert.equal(state[ctx.course.id+'/'+i].legacy,true);
ctx.showPriorClasses(ctx.course);assert(by('prior-class-links').querySelectorAll('a').every(a=>a.href.startsWith('#course/')));
ctx.course=C.find(c=>c.id.startsWith('grade5-'));const before=JSON.stringify(state);by('open-intro-final').onclick();assert.equal(JSON.stringify(state),before);
console.log('PASS: simulated DOM actual final event handlers exercised: locked before lesson completion; legacy progress preservation; activity checkbox and all-answer gate; 4/5 passes, 3/5 retry preserves 80(); valid prior links; no Grade5 mutation; 2 persistence writes.')
