'use strict';
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),assert=require('node:assert/strict');
const scope='https://example.test/learn/';
const file=path.resolve(__dirname,'../../../learn/sw.js');
const code=fs.readFileSync(file,'utf8'), version=code.match(/const VERSION = "([^"]+)"/)[1];
const key=k=>new URL(typeof k==='string'?k:k.url,scope).href;
const store=new Map(), handlers={}, calls=[], missing=new Set();let offline=false, quota=false, claimed=false;
class Cache{
 constructor(name){this.name=name;this.m=new Map();}
 async keys(){return [...this.m.keys()].map(x=>new Request(x));}
 async match(k){return this.m.get(key(k))?.clone();}
 async put(k,r){if(quota&&this.name===version&&key(k).includes('quota.json'))throw Error('quota');this.m.set(key(k),r.clone());}
 async addAll(items){for(const i of items){const r=await net(new Request(key(i)));assert(r.ok);await this.put(i,r);}}
}
const caches={async keys(){return [...store.keys()]},async open(n){if(!store.has(n))store.set(n,new Cache(n));return store.get(n)},async delete(n){return store.delete(n)}};
async function net(req){calls.push(req.url);if(offline)throw Error('offline');if(missing.has(req.url))return new Response('server unavailable',{status:503});return new Response('network:'+req.url,{status:200})}
const self={registration:{scope},addEventListener:(name,fn)=>handlers[name]=fn,skipWaiting:async()=>{},clients:{claim:async()=>{claimed=true}}};
vm.runInNewContext(code,{self,caches,fetch:net,Response,Request,URL,console});
async function event(name,request){let out; handlers[name]({request,waitUntil(p){out=p},respondWith(p){out=p}});return out?await out:undefined;}
function req(p,headers={}){return new Request(new URL(p,scope),{headers})}
(async()=>{
 const foreign=await caches.open('mclearn-arena-v7');await foreign.put('https://example.test/arena/index.html',new Response('arena'));
 const old=await caches.open('mclearn-hq-v311');await old.put(req('courses/cna.json'),new Response('old course'));
 const shared=await caches.open('mclearn-hq-shared-foreign');await shared.put('https://example.test/other/index.html',new Response('other'));
 const bad=await caches.open('mclearn-hq-quota-old');await bad.put(req('courses/quota.json'),new Response('needed'));
 await event('install');assert(await (await caches.open(version)).match('./index.html'));quota=true;await event('activate');quota=false;
 assert(claimed);assert((await caches.keys()).includes('mclearn-arena-v7'));assert((await caches.keys()).includes('mclearn-hq-shared-foreign'));
 assert((await caches.keys()).includes('mclearn-hq-quota-old'));assert(!(await caches.keys()).includes('mclearn-hq-v311'));
 assert.equal(await (await (await caches.open(version)).match(req('courses/cna.json'))).text(),'old course');
 offline=true;assert.equal(await (await event('fetch',req('courses/cna.json'))).text(),'old course');
 assert.equal((await event('fetch',req('courses/unopened.json'))).status,503);
 assert.equal(await event('fetch',req('https://example.test/api/profile')),undefined);
 assert.equal(await event('fetch',req('courses/cna.json',{Authorization:'Bearer example'})),undefined);
 assert.equal(await event('fetch',req('courses/cna.json?token=private')),undefined);
 assert.equal(await event('fetch',req('https://example.test/arena/game.js')),undefined);
 offline=false;const fresh=await event('fetch',req('courses/cna.json'));assert((await fresh.text()).startsWith('network:'));
 offline=true;assert((await (await event('fetch',req('courses/cna.json'))).text()).startsWith('network:'));
 assert.equal(await (await foreign.match('https://example.test/arena/index.html')).text(),'arena');
 console.log('PASS: installation, cache namespace isolation, mixed-scope retention, quota-safe migration, offline fallback, refresh, API/auth/token bypass, cache preservation.');
})().catch(e=>{console.error(e);process.exitCode=1});
