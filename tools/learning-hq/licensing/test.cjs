/* Run: CHROME_BIN=/tmp/chromium node tools/learning-hq/licensing/test.cjs
 * Requires local Playwright module. Serves only the page and existing assets in an ephemeral local server.
 */
const {chromium}=require("playwright");
const assert=require("node:assert/strict");
const http=require("node:http"),fs=require("node:fs"),path=require("node:path");
const root=path.resolve(__dirname,"../../..");
const types={".html":"text/html; charset=utf-8",".woff2":"font/woff2",".png":"image/png",".svg":"image/svg+xml"};
const server=http.createServer((req,res)=>{
 const p=path.resolve(root,"."+new URL(req.url,"http://localhost").pathname);
 if(!p.startsWith(root+path.sep)){res.writeHead(403);return res.end()}
 try{res.writeHead(200,{"Content-Type":types[path.extname(p)]||"application/octet-stream"});res.end(fs.readFileSync(p))}
 catch(_){res.writeHead(404);res.end()}
});
const test=async()=>{
 await new Promise(resolve=>server.listen(0,"127.0.0.1",resolve));
 const browser=await chromium.launch({headless:true,executablePath:process.env.CHROME_BIN||undefined,args:["--no-sandbox","--disable-dev-shm-usage"]});
 let checks=0;
 const eq=(a,b)=>{assert.deepEqual(a,b);checks++};
 try{
  const base="http://127.0.0.1:"+server.address().port+"/learn/licensing-prep.html";
  const page=await browser.newPage({viewport:{width:1280,height:850}});
  const errors=[];page.on("pageerror",e=>errors.push(String(e)));
  const outbound=[];page.on("request",req=>{if(!req.url().startsWith(base.split("/learn/")[0]))outbound.push(req.url())});
  await page.goto(base);await page.waitForSelector("#quiz");
  const data=await page.evaluate(()=>JSON.parse(document.getElementById("licensing-data").textContent));
  eq(data.states.length,51);eq(new Set(data.states).size,51);eq(data.modules.length,7);
  eq(data.modules.reduce((sum,m)=>sum+m.questions.length,0),38);
  for(const m of data.modules){
   assert(m.lessons.length>=3&&m.checklist.length>=4&&m.questions.length>=5&&m.introClass.objective);
   for(const id of m.sources)assert(data.sources[id]&&new URL(data.sources[id][1]).protocol==="https:");
   for(const q of m.questions)assert(q.why.length>20&&q.answer>=0&&q.answer<q.options.length&&new Set(q.options).size===q.options.length&&data.sources[q.source]);
  }
  checks+=2;
  eq(await page.locator("#state option").count(),51);eq(await page.locator("#state").inputValue(),"Mississippi");
  eq(await page.locator("#state-links a").count(),6);
  await page.locator("#module-detail").locator("input[type=checkbox]").first().check();
  eq(await page.locator("progress").getAttribute("value"),"1");
  await page.locator("#state").selectOption("California");
  eq(await page.locator("#state-links a").count(),3);
  assert((await page.locator("#state-links").innerText()).includes("pending verification"));checks++;
  eq(await page.locator("progress").getAttribute("value"),"0");
  await page.locator("#state").selectOption("Mississippi");
  eq(await page.locator("progress").getAttribute("value"),"1");
  await page.locator("#state").selectOption("District of Columbia");
  eq(await page.locator("#state").inputValue(),"District of Columbia");
  for(const m of data.modules){
   await page.locator('[data-module="'+m.id+'"]').click();
   eq(await page.locator("#module-title").innerText(),m.title);
   await page.locator("#quiz input[type=checkbox]").check();
   for(let i=0;i<m.questions.length;i++) await page.locator(`input[name="q${i}"][value="${m.questions[i].answer}"]`).check();
   await page.getByRole("button",{name:"Check answers"}).click();
   assert((await page.locator("#quiz-result").innerText()).includes(m.questions.length+" of "+m.questions.length));checks++;
   eq(await page.locator(".answer").count(),m.questions.length);
   eq(await page.locator("fieldset.is-correct").count(),m.questions.length);
   eq(await page.locator("input[type=radio]:disabled").count(),m.questions.reduce((a,q)=>a+q.options.length,0));
   await page.getByRole("button",{name:"Try again"}).click();
   eq(await page.locator("input[type=radio]:checked").count(),0);
   assert((await page.locator("#quiz-result").innerText()).includes("Previous class best"));checks++;
  }
  await page.locator('[data-module="driver"]').click();
  await page.locator("#quiz input[type=checkbox]").check();
  for(let i=0;i<data.modules[0].questions.length;i++)await page.locator(`input[name="q${i}"][value="${(data.modules[0].questions[i].answer+1)%4}"]`).check();
  await page.getByRole("button",{name:"Check answers"}).click();
  eq(await page.locator("fieldset.is-incorrect").count(),data.modules[0].questions.length);
  assert((await page.locator("#quiz-result").innerText()).includes("0 of "+data.modules[0].questions.length));checks++;
  await page.reload();await page.waitForSelector("#quiz");
  eq(await page.locator("#state").inputValue(),"District of Columbia");
  assert((await page.locator("#quiz-result").innerText()).includes("Previous class best: "+data.modules[0].questions.length+"/"+data.modules[0].questions.length));checks++;
  await page.locator('[data-module="pilot"]').click();await page.locator("input[type=checkbox]").first().check();
  await page.locator("#state").selectOption("California");
  eq(await page.locator("progress").getAttribute("value"),"1");
  for(const width of [1280,720,390,320]){
   await page.setViewportSize({width,height:800});
   for(const m of data.modules){
    await page.locator('[data-module="'+m.id+'"]').click();
    assert(await page.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth),"Horizontal overflow "+width+" "+m.id);checks++;
   }
  }
  await page.goto(base);await page.keyboard.press("Tab");eq(await page.evaluate(()=>document.activeElement.textContent),"Skip to content");
  await page.keyboard.press("Enter");eq(await page.evaluate(()=>location.hash),"#main");
  eq(errors,[]);eq(outbound,[]);
  console.log("Licensing starter: "+checks+" checks passed; 51 jurisdictions, 7/7 module quiz and retry flows, score/checklist persistence and isolation, 4 viewport sizes, no JS errors or outbound network requests.");
 }finally{await browser.close();server.close()}
};
test().catch(e=>{console.error(e);server.close();process.exitCode=1});
