import re
from playwright.sync_api import sync_playwright
def tab_to(pg,pred,limit=60):
    for i in range(limit):
        pg.keyboard.press('Tab')
        if pg.evaluate(pred): return i+1
    return None
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx=b.new_context(viewport={'width':390,'height':844});pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:160]))
    pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith('http://127.0.0.1:8765') else r.abort())
    pg.goto('http://127.0.0.1:8765/arena/');pg.wait_for_function("()=>window.McShared&&document.body.dataset.view==='lobby'")
    out=[]
    for v in ['fishfry','porchlight','blockline']:
        pg.evaluate(f"()=>McShared.go('{v}')");pg.wait_for_timeout(300)
        pg.locator(f'#view-{v} [data-mode=standard]').first.focus()
        pg.keyboard.press('Enter');pg.wait_for_timeout(250)
        foc=pg.evaluate("()=>document.activeElement.dataset.mode||document.activeElement.tagName")
        n=tab_to(pg,"()=>document.activeElement.hasAttribute('data-start')")
        pg.keyboard.press('Enter');pg.wait_for_timeout(300)
        inplay=pg.evaluate(f"()=>!!document.activeElement.closest('#view-{v} .v8-playbody')")
        # answer one round by keyboard: press Enter on whatever control has focus, repeat until result screen
        for k in range(40):
            if pg.locator(f'#view-{v} [data-next]').count(): break
            pg.keyboard.press('Enter');pg.wait_for_timeout(120)
            if not pg.evaluate(f"()=>!!document.activeElement.closest('#view-{v}')"): pg.keyboard.press('Tab')
        res=pg.locator(f'#view-{v} .v8-score').inner_text() if pg.locator(f'#view-{v} .v8-score').count() else None
        nxt=pg.evaluate("()=>document.activeElement.hasAttribute('data-next')")
        pg.keyboard.press('Enter');pg.wait_for_timeout(300)
        r2=pg.evaluate(f"()=>!!document.activeElement.closest('#view-{v} .v8-playbody')")
        out.append(dict(game=v,mode_focus_kept=foc,tabs_mode_to_start=n,focus_in_round=inplay,round_done_by_keyboard=res,next_focused=nxt,round2_focus=r2))
    # offline: register SW, go offline, reload
    pg.goto('http://127.0.0.1:8765/arena/');pg.wait_for_timeout(1500)
    reg=pg.evaluate("async()=>{const r=await navigator.serviceWorker.getRegistration('/arena/');await navigator.serviceWorker.ready;return !!r}")
    pg.reload();pg.wait_for_timeout(1200)
    pg.evaluate("()=>caches.open('mcl-learn-test').then(c=>c.put('/learn/x',new Response('keep')))")
    keys=pg.evaluate("()=>caches.keys()")
    ctx.set_offline(True);pg.reload();pg.wait_for_timeout(1500)
    off=pg.evaluate("()=>[!!window.McShared, document.title]")
    keys2=pg.evaluate("()=>caches.keys()")
    out.append(dict(sw=reg,caches=keys,offline_reload=off,caches_after=keys2,errors=errs))
    for o in out: print(o)
    b.close()
