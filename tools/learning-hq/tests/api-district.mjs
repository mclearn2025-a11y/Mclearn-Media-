// School/district dashboard and written-work grading. Needs `wrangler pages dev` on :8788 with a fresh local D1.
const B = 'http://127.0.0.1:8788/api/';
const call = async (p, o = {}, t) => { const r = await fetch(B + p, {method:o.method || 'GET', headers:{'content-type':'application/json', ...(t ? {authorization:'Bearer ' + t} : {})}, body:o.body ? JSON.stringify(o.body) : undefined}); return [r.status, await r.json()]; };
const ok = (c, m) => { console.log((c ? 'ok   ' : 'FAIL ') + m); if (!c) process.exitCode = 1; };
const sfx = Date.now().toString(36).slice(-5);
const mk = async (h, role) => (await call('signup', {method:'POST', body:{handle:h + sfx, name:h, password:'password123', agree:true, role}}))[1].token;
const admin = await mk('adm', 'teacher'), t2 = await mk('tch', 'teacher'), s1 = await mk('sa', 'learner'), s2 = await mk('sb', 'learner');
const sum = (acc, done, ex) => ({courses:{praxis5205:{title:'Praxis 5205', done, total:34, list:[0, 1, 2], best:70, exam:ex, sets:1, hours:9}}, lessons:done, questions:100, accuracy:acc, streak:1, week:{}, badges:[], lastActive:new Date().toISOString()});
await call('sync', {method:'PUT', body:{data:{}, base:0, summary:sum(80, 34, 72)}}, s1); await call('sync', {method:'PUT', body:{data:{}, base:0, summary:sum(60, 10, null)}}, s2);

ok((await call('orgs', {method:'POST', body:{name:'X'}}, s1))[0] === 403, 'students cannot set up a school');
const [, O] = await call('orgs', {method:'POST', body:{name:'Lincoln Elementary', kind:'school'}}, admin); ok(!!O.code, 'admin creates school');
ok((await call('orgs/join', {method:'POST', body:{code:O.code}}, s1))[0] === 403, 'students cannot join staff');
ok((await call('orgs/join', {method:'POST', body:{code:'ZZZZZZ'}}, t2))[0] === 404, 'bad staff code');
ok((await call('orgs/join', {method:'POST', body:{code:O.code.toLowerCase()}}, t2))[1].id === O.id, 'teacher joins with code');
const [, C1] = await call('groups', {method:'POST', body:{name:'Room 4', kind:'class'}}, admin), [, C2] = await call('groups', {method:'POST', body:{name:'Room 9', kind:'class'}}, t2);
await call('groups/join', {method:'POST', body:{code:C1.code}}, s1); await call('groups/join', {method:'POST', body:{code:C2.code}}, s2);
await call(`groups/${C2.id}/assign`, {method:'POST', body:{course:'praxis5205', kind:'lesson', target:1, title:'Lesson 2'}}, t2);
ok((await call(`orgs/${O.id}/classes`, {method:'POST', body:{group:C2.id}}, admin))[0] === 400, 'cannot link someone else\'s class');
await call(`orgs/${O.id}/classes`, {method:'POST', body:{group:C1.id}}, admin); await call(`orgs/${O.id}/classes`, {method:'POST', body:{group:C2.id}}, t2);

// written work
ok((await call(`groups/${C2.id}/submissions`, {method:'POST', body:{course:'praxis5205', task:0, title:'Foundational task', text:'short', points:3}}, s2))[0] === 400, 'too-short response refused');
const essay = 'The student data show trouble blending consonant clusters, so I would teach continuous blending with Elkonin boxes.';
const [, Sb] = await call(`groups/${C2.id}/submissions`, {method:'POST', body:{course:'praxis5205', task:0, title:'Foundational task', text:essay, points:3}}, s2); ok(!!Sb.id, 'student sends written work');
ok((await call(`groups/${C2.id}/submissions`, {method:'POST', body:{course:'praxis5205', task:0, title:'Foundational task', text:essay + ' Revised.', points:3}}, s2))[1].updated === true, 'resend before scoring replaces copy');
ok((await call(`groups/${C2.id}/submissions`, {method:'POST', body:{course:'praxis5205', task:0, title:'x', text:essay, points:3}}, t2))[0] === 400, 'teacher cannot submit');
ok((await call(`groups/${C2.id}/submissions/${Sb.id}/grade`, {method:'POST', body:{score:2}}, s2))[0] === 403, 'student cannot grade');
ok((await call(`groups/${C2.id}/submissions/${Sb.id}/grade`, {method:'POST', body:{score:9}}, t2))[0] === 400, 'score above max refused');
ok((await call(`groups/${C2.id}/submissions/${Sb.id}/grade`, {method:'POST', body:{score:2, feedback:'Clear plan. Add how you will check progress.'}}, t2))[0] === 200, 'teacher scores');
const mine = (await call(`groups/${C2.id}/submissions`, {}, s2))[1].submissions; ok(mine.length === 1 && mine[0].score === 2 && /check progress/.test(mine[0].feedback), 'student sees score and feedback');
ok((await call(`groups/${C2.id}/submissions/${Sb.id}`, {method:'DELETE'}, s2))[0] === 200 && (await call(`groups/${C2.id}/submissions`, {}, t2))[1].submissions.length === 1, 'student cannot delete scored work');
const [, Sa] = await call(`groups/${C1.id}/submissions`, {method:'POST', body:{course:'praxis5205', task:1, title:'Comprehension task', text:essay, points:3}}, s1);
ok((await call(`groups/${C1.id}/submissions`, {}, t2))[0] === 404, 'other teacher cannot read a class');

// dashboard
const A = (await call('orgs/' + O.id, {}, admin))[1];
ok(A.org.admin && A.org.code === O.code && A.classes.length === 2, 'admin sees every class row and the code');
ok(A.totals.students === 2 && A.totals.classes === 2 && A.totals.teachers === 2, 'totals count students, classes, teachers');
ok(A.totals.accuracy === 70, 'weighted accuracy across classes (got ' + A.totals.accuracy + ')');
ok(A.totals.written.graded === 1 && A.totals.written.pending === 1, 'written totals');
const r2 = A.classes.find(c => c.id === C2.id); ok(r2.completion === 100 && r2.written.avg === 67, 'class row: assignment completion and written average');
ok(A.courses[0].id === 'praxis5205' && A.courses[0].learners === 2 && A.courses[0].finished === 1 && A.courses[0].avgExam === 72, 'course rollup');
ok(!JSON.stringify(A).includes('"sa'), 'no student names or usernames in the school view');
const T = (await call('orgs/' + O.id, {}, t2))[1];
ok(!T.org.admin && T.org.code === null && T.classes.length === 1 && T.hidden === 1 && T.totals.students === 2, 'teacher sees own row, school totals, no code');
ok((await call(`orgs/${O.id}/members/${A.staff.find(s => !s.me).id}`, {method:'PATCH', body:{role:'admin'}}, t2))[0] === 403, 'teacher cannot change staff');
const t2id = A.staff.find(s => !s.me).id;
await call(`orgs/${O.id}/members/${t2id}`, {method:'PATCH', body:{role:'admin'}}, admin); ok((await call('orgs/' + O.id, {}, t2))[1].classes.length === 2, 'promoted admin sees all rows');
await call(`orgs/${O.id}/members/${t2id}`, {method:'DELETE'}, admin); ok((await call('orgs/' + O.id, {}, admin))[1].classes.length === 1, 'removing a teacher unlinks their classes');
ok((await call('orgs/' + O.id, {}, t2))[0] === 404, 'removed teacher loses access');
await call(`groups/${C1.id}`, {method:'DELETE'}, admin); const A2 = (await call('orgs/' + O.id, {}, admin))[1]; ok(A2.classes.length === 0 && A2.totals.students === 0, 'deleting a class unlinks it');
ok((await call('orgs/' + O.id, {method:'DELETE'}, t2))[0] === 404 && (await call('orgs/' + O.id, {method:'DELETE'}, admin))[0] === 200, 'only the creator deletes');
ok((await call('orgs', {}, admin))[1].orgs.length === 0, 'school gone');
ok((await call('me', {method:'DELETE'}, s2))[0] === 200 && (await call(`groups/${C2.id}/submissions`, {}, t2))[1].submissions.length === 0, 'deleting an account removes its written work');
