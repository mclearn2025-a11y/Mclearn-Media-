# Plays McLearn Originals through the real UI and checks the Showtime layer (race, clock, points, stars, rival record).
import re,sys,json
from playwright.sync_api import sync_playwright
URL=sys.argv[1] if len(sys.argv)>1 else 'http://127.0.0.1:8765/arena/'
SHOT=sys.argv[2] if len(sys.argv)>2 else '/tmp/qa'
out={}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':390,'height':844});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
    pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith('http://127.0.0.1') else r.abort())
    pg.goto(URL);pg.wait_for_function("()=>window.McShared&&document.body.dataset.view==='lobby'")
    def ff_answer():
        rec=pg.locator('.southern-receipt').inner_text()
        m=re.search(r'(\d+) fish plates? × \$(\d+)',rec);t=re.search(r'Sweet tea \$(\d+)',rec);pd=re.search(r'Paid: \$(\d+)',rec)
        return int(pd[1])-int(m[1])*int(m[2])-(int(t[1]) if t else 0)
    for lvl,name in [(2,'Uncle Ray'),(0,'Cousin Dre')]:
        pg.evaluate("()=>McShared.go('fishfry')");pg.wait_for_timeout(250)
        if pg.locator('#view-fishfry [data-replay]').count(): pg.locator('#view-fishfry [data-replay]').click();pg.wait_for_timeout(200)
        pg.locator('#view-fishfry [data-mode=custom]').click()
        pg.select_option('#v8level-fishfry',str(lvl));pg.select_option('#v8rounds-fishfry','5')
        pg.locator('#view-fishfry [data-start]').click();pg.wait_for_timeout(200)
        race=pg.locator('#view-fishfry .sh-race').inner_text().replace('\n',' ')
        clock=pg.locator('#view-fishfry .sh-clock').count()
        if lvl==2: pg.screenshot(path=f'{SHOT}/showtime_round_390.png')
        brk=[]
        for i in range(5):
            c=ff_answer()
            pg.locator(f'#view-fishfry [data-change="{c}"]').click();pg.wait_for_timeout(150)
            brk.append(pg.locator('#view-fishfry .sh-gain').inner_text())
            if i==2 and lvl==2: pg.screenshot(path=f'{SHOT}/showtime_result_390.png')
            pg.locator('#view-fishfry [data-next]').click();pg.wait_for_timeout(150)
        fin=pg.locator('#view-fishfry .v8-finish').inner_text().replace('\n',' | ')
        stars=pg.locator('#view-fishfry .sh-stars span.on').count()
        if lvl==2: pg.screenshot(path=f'{SHOT}/showtime_final_390.png')
        rec=pg.evaluate(f"()=>{{const r=McShared.family.rec('{name}');return [r.ww,r.wl]}}")
        talk=pg.evaluate("()=>McShared.talk?McShared.talk.rival('fishfry'):null")
        out[f'fishfry_level{lvl}']=dict(race_start=race,clock=clock,gains=brk,stars=stars,final=fin[:220],family_week=rec,talk_rival=talk)
    # every other Original: start Standard, answer round 1 any way, confirm race + breakdown + next
    for v in ['pitmaster','potato','plate','backyard','dj','generations','grandma','sundayschool','porchlight','blockline','crown']:
        pg.evaluate(f"()=>McShared.go('{v}')");pg.wait_for_timeout(250)
        pg.locator(f'#view-{v} [data-mode=standard]').click();pg.locator(f'#view-{v} [data-start]').click();pg.wait_for_timeout(250)
        ok_race=pg.locator(f'#view-{v} .sh-race').count()==1
        for k in range(25):
            if pg.locator(f'#view-{v} [data-next]').count(): break
            btn=pg.locator(f'#view-{v} .v8-playbody button:not([disabled])')
            if btn.count()==0: pg.wait_for_timeout(400); continue
            btn.first.click(); pg.wait_for_timeout(120)
        got=pg.locator(f'#view-{v} .sh-gain').inner_text() if pg.locator(f'#view-{v} .sh-gain').count() else None
        out[v]=dict(race=ok_race,round1=got)
    pg.evaluate("()=>McShared.go('court')");pg.wait_for_timeout(250)
    out['court_has_no_race']=pg.locator('#view-court .sh-race').count()==0
    out['errors']=errs
    b.close()
print(json.dumps(out,indent=1,ensure_ascii=False))
