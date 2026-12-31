const {chromium}=require("playwright"),fs=require("fs");
const B=process.env.HQ_TEST_URL||"http://127.0.0.1:8765/",out=process.env.HQ_SHOT_DIR||"/tmp/academy-preview-shots";
(async()=>{fs.mkdirSync(out,{recursive:true});let b=await chromium.launch({executablePath:process.env.CHROME_BIN||"/usr/bin/chromium",args:["--no-sandbox"]}),c=await b.newContext({viewport:{width:390,height:844},colorScheme:"light",reducedMotion:"reduce"}),p=await c.newPage();
await p.goto(B+"academy.html");await p.selectOption("#grade","5");await p.locator("#results-title").scrollIntoViewIfNeeded();await p.screenshot({path:out+"/grade5.png"});
await p.selectOption("#grade","11");await p.locator("#results-title").scrollIntoViewIfNeeded();await p.screenshot({path:out+"/grade11.png"});
await p.goto(B+"academy.html#course/academy-general-math");await p.locator("#stage").scrollIntoViewIfNeeded();await p.screenshot({path:out+"/teacher.png"});
await p.goto(B+"academy.html#course/academy-calculus");await p.locator("#lab-special-0").fill("3");await p.locator("#lab-title").scrollIntoViewIfNeeded();await p.screenshot({path:out+"/lab.png"});
await p.goto(B+"academy.html#course/academy-general-math");await p.locator("#quiz .q").first().locator(".choices button").first().click();await p.locator("#quiz .q").first().locator(".reason-map").scrollIntoViewIfNeeded();await p.screenshot({path:out+"/review.png"});
await c.close();await b.close()})().catch(e=>{console.error(e);process.exit(1)});
