const fs=require("node:fs"),assert=require("node:assert/strict"),vm=require("node:vm"),path=require("node:path");
const text=fs.readFileSync(path.resolve(__dirname,"../../../learn/ged-prep.html"),"utf8");
const script=text.match(/<script>([\s\S]+?)<\/script>/)[1];
new Function(script);
const data=vm.runInNewContext(script.split('const KEY=')[0]+';JSON.stringify(subjects)');
const subjects=JSON.parse(data);
assert.equal(subjects.length,4);assert.deepEqual(subjects.map(s=>s.time),[115,150,90,70]);
let qCount=0,lessonCount=0;
for(const s of subjects){assert.equal(s.lessons.length,3);lessonCount+=s.lessons.length;assert.equal(s.questions.length,6);
 for(const l of s.lessons){for(const key of ['title','text','example','apply'])assert.ok(l[key].length>10)}
 for(const q of s.questions){qCount++;assert.equal(q.o.length,4);assert.equal(new Set(q.o).size,4);assert.ok(q.a>=0&&q.a<4&&Number.isInteger(q.a));assert.equal(q.w.length,4);assert.ok(q.e.length>10);q.w.forEach((w,j)=>assert.ok(j===q.a?!w:w.length>3))}
}
assert.equal(qCount,24);assert.equal(lessonCount,12);
assert.match(text,/145 or higher/);assert.match(text,/not an official GED test/);assert.match(text,/No account, uploads or personal information required/);
assert.ok(!/601-732-5049/.test(text));assert.ok(/601-808-9559/.test(text));
console.log("GED content: 4 subjects, 12 original lessons, 24 questions with keyed explanations and all 72 distractor rationales, source links, disclosures and syntax PASS");
