/* node render.cjs <list.json> <out dir> <frames> <size> : turns each model all the way round and saves the frames. */
const {chromium}=require('/opt/npm-tools/node_modules/playwright');const fs=require('fs'),http=require('http'),path=require('path');
(async()=>{const [,,list,out,N,SZ]=process.argv,L=JSON.parse(fs.readFileSync(list));fs.mkdirSync(out,{recursive:true});
const srv=http.createServer((q,r)=>{const f=path.join(__dirname,decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,b)=>{r.writeHead(e?404:200,{'content-type':/\.js$/.test(f)?'text/javascript':/html$/.test(f)?'text/html':'application/octet-stream'});r.end(b)})}).listen(8911);
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>m.type()==='error'&&console.log(m.text()));
await p.goto('http://localhost:8911/turn.html');await p.waitForFunction('window.ready',{timeout:60000});
for(const [k,src,o] of L){try{const z=await p.evaluate(([s,o])=>make(s,o),[src,o||{}]);for(let i=0;i<+N;i++){const d=await p.evaluate(a=>shot(a),o&&o.swing?Math.sin(i/+N*Math.PI*2)*.7:i/+N*Math.PI*2);fs.writeFileSync(`${out}/${k}-${String(i).padStart(2,'0')}.png`,Buffer.from(d.split(',')[1],'base64'))}console.log(k,z.join('x'))}catch(e){console.log('FAIL',k,e.message.slice(0,200))}}
await b.close();srv.close()})();
