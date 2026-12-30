const assert = require('assert');
const C = require('../player-core.js');
const m = require('../chapters.json');
let pass = 0, fail = 0;
function t(name, fn) { try { fn(); pass++; console.log('PASS', name); } catch (e) { fail++; console.log('FAIL', name, '-', e.message); } }
class Mem { constructor(){this.m=new Map()} getItem(k){return this.m.has(k)?this.m.get(k):null} setItem(k,v){this.m.set(k,String(v))} }
class Broken { getItem(){throw new Error('blocked')} setItem(){throw new Error('quota')} }

t('shipped manifest validates', () => assert.deepStrictEqual(C.validateManifest(m), []));
t('bad manifest reports errors', () => {
  const e = C.validateManifest({ chapters: [{ id: 'a', order: 1, status: 'available' }, { id: 'a', order: 'x', status: 'nope' }] });
  assert.ok(e.length >= 3, JSON.stringify(e));
});
t('chapters sorted by order, hidden excluded', () => {
  const mm = { chapters: [{id:'b',order:2,status:'available',sources:{wide:'b'}},{id:'a',order:1,status:'available',sources:{wide:'a'}},{id:'h',order:0,status:'hidden'}] };
  assert.deepStrictEqual(C.sortedChapters(mm).map(c=>c.id), ['a','b']);
});
t('Play All queue holds only available chapters', () => {
  const q = C.buildQueue(m, {});
  assert.deepStrictEqual(q.map(x=>x.id), ['ch2-who-am-i','ch2-who-am-i->ch3-i-cant-tell','ch3-i-cant-tell','ch4-words-dont-weigh']);
});
t('transition inserted only when the next chapter is available', () => {
  const mm = JSON.parse(JSON.stringify(m)); mm.chapters[2].status='in-production';
  assert.deepStrictEqual(C.buildQueue(mm,{}).map(x=>x.type+':'+x.id), ['chapter:ch2-who-am-i','chapter:ch4-words-dont-weigh']);
});
t('all four chapters available: full order with three transitions', () => {
  const mm = JSON.parse(JSON.stringify(m));
  mm.chapters.forEach(c=>{c.status='available'; c.sources=c.sources&&Object.keys(c.sources).length?c.sources:{wide:c.id+'.mp4'}});
  mm.chapters[2].transitionAfter={to:'ch4-words-dont-weigh',wide:'t34.mp4'};
  const q=C.buildQueue(mm,{});
  assert.deepStrictEqual(q.map(x=>x.type), ['chapter','transition','chapter','transition','chapter','transition','chapter']);
});
t('start from a chapter skips earlier ones', () => {
  const mm = JSON.parse(JSON.stringify(m)); mm.chapters.forEach(c=>{c.status='available';c.sources={wide:c.id}});
  assert.strictEqual(C.buildQueue(mm,{startId:'ch3-i-cant-tell'})[0].id,'ch3-i-cant-tell');
});
t('nextIndex ends at -1', () => { assert.strictEqual(C.nextIndex([1,2],0),1); assert.strictEqual(C.nextIndex([1,2],1),-1); });
t('auto shape: tall viewport -> vertical', () => { assert.strictEqual(C.pickShape(390,844,'auto'),'vertical'); assert.strictEqual(C.pickShape(1440,900,'auto'),'wide'); });
t('forced shape wins', () => assert.strictEqual(C.pickShape(390,844,'wide'),'wide'));
t('source falls back to other shape', () => assert.strictEqual(C.pickSource({sources:{wide:'w.mp4'}},'vertical',false).url,'w.mp4'));
t('data saver picks small copy', () => assert.strictEqual(C.pickSource(m.chapters[1],'vertical',true).key,'verticalSmall'));
t('no sources -> null', () => assert.strictEqual(C.pickSource({sources:{}},'wide',false),null));
t('resume saves and restores', () => { const s=new C.ResumeStore(new Mem()); s.save('x',73.6,199); assert.strictEqual(s.position('x',199),73); });
t('resume ignores first seconds', () => { const s=new C.ResumeStore(new Mem()); s.save('x',3,199); assert.strictEqual(s.position('x',199),0); });
t('near the end counts as watched and restarts', () => { const s=new C.ResumeStore(new Mem()); s.save('x',195,199); assert.strictEqual(s.position('x',199),0); assert.ok(s.watched('x')); });
t('blocked storage never throws', () => { const s=new C.ResumeStore(new Broken()); s.save('x',50,199); assert.strictEqual(s.position('x',199),0); assert.strictEqual(s.getPref('cc','1'),'1'); });
t('no storage at all works', () => { const s=new C.ResumeStore(null); s.save('x',50,199); assert.strictEqual(s.position('x'),0); });
t('NaN time ignored', () => { const s=new C.ResumeStore(new Mem()); s.save('x',NaN,199); assert.strictEqual(s.position('x',199),0); });
t('fmtTime', () => { assert.strictEqual(C.fmtTime(199),'3:19'); assert.strictEqual(C.fmtTime(5),'0:05'); });
console.log(`\n${pass} passed, ${fail} failed`); process.exit(fail?1:0);
