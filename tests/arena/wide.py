import json
from playwright.sync_api import sync_playwright
R={}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for w,h in [(390,844),(768,1024),(1280,800)]:
        pg=b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:160]))
        pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith('http://127.0.0.1:8765') else r.abort())
        pg.goto('http://127.0.0.1:8765/arena/');pg.wait_for_function("()=>window.McShared&&document.body.dataset.view==='lobby'")
        cat=pg.evaluate("()=>McShared.catalog.map(g=>g.v)")
        bad=pg.evaluate("""async(cat)=>{const out={};for(const v of cat){McShared.go(v);await new Promise(r=>setTimeout(r,180));
          const el=document.getElementById('view-'+v);const issues=[];if(document.body.dataset.view!==v)issues.push('view');if(!el||el.classList.contains('hidden'))issues.push('hidden');
          if(document.documentElement.scrollWidth>innerWidth+1)issues.push('hscroll '+document.documentElement.scrollWidth);
          if(issues.length)out[v]=issues}McShared.go('lobby');return out}""",cat)
        pg.screenshot(path=f'/tmp/qa/lobby_{w}.png')
        for v in ['fishfry','porchlight','blockline']:
            pg.evaluate(f"()=>McShared.go('{v}')");pg.wait_for_timeout(300)
            st=pg.locator(f'#view-{v} [data-mode=standard]')
            if st.count(): st.first.click(); pg.wait_for_timeout(300)
            pg.screenshot(path=f'/tmp/qa/{v}_{w}.png')
            small=pg.evaluate(f"""()=>[...document.querySelectorAll('#view-{v} button')].filter(b=>b.offsetParent).map(b=>{{const r=b.getBoundingClientRect();return [Math.round(r.width),Math.round(r.height),(b.textContent||b.getAttribute('aria-label')||'').trim().slice(0,18)]}}).filter(x=>x[0]<44||x[1]<44).slice(0,6)""")
            R.setdefault(v,{})[w]=small
        R[f'views_{w}']={'count':len(cat),'problems':bad,'errors':errs[:5]}
        pg.close()
    # keyboard-only + wrong answer + replay on Fish Fry
    pg=b.new_page(viewport={'width':390,'height':844});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:160]))
    pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith('http://127.0.0.1:8765') else r.abort())
    pg.goto('http://127.0.0.1:8765/arena/');pg.wait_for_function("()=>window.McShared&&document.body.dataset.view==='lobby'")
    pg.evaluate("()=>McShared.go('fishfry')");pg.wait_for_timeout(300)
    kb=[]
    for i in range(60):
        pg.keyboard.press('Tab');f=pg.evaluate("()=>{const a=document.activeElement;return a?[a.tagName,(a.dataset.mode||a.dataset.change||'')+'',a.textContent.trim().slice(0,20)]:null}")
        if f and f[1] and f[0]=='BUTTON' and f[1] in('standard',): pg.keyboard.press('Enter');kb.append('started by keyboard');break
    for i in range(80):
        pg.keyboard.press('Tab');has=pg.evaluate("()=>!!document.activeElement&&document.activeElement.hasAttribute('data-change')")
        if has:
            rec=pg.locator('.southern-receipt').inner_text();import re
            m=re.search(r'(\d+) fish plates? × \$(\d+)',rec);t=re.search(r'Sweet tea \$(\d+)',rec);pd=re.search(r'Paid: \$(\d+)',rec)
            cor=int(pd[1])-int(m[1])*int(m[2])-(int(t[1]) if t else 0)
            # find a wrong button by tabbing
            for k in range(8):
                val=pg.evaluate("()=>document.activeElement.dataset.change")
                if val is not None and int(val)!=cor: pg.keyboard.press('Enter');kb.append('wrong answer by keyboard');break
                pg.keyboard.press('Tab')
            break
    pg.wait_for_timeout(300)
    kb.append('score text: '+pg.locator('#view-fishfry .v8-score').inner_text().replace('\n',' ')[:80] if pg.locator('#view-fishfry .v8-score').count() else 'no score box')
    nx=pg.locator('#view-fishfry [data-next]')
    kb.append('next button visible '+str(nx.count() and nx.first.is_visible()))
    focus_ring=pg.evaluate("()=>{const b=document.querySelector('#view-fishfry button');b.focus();const s=getComputedStyle(b);return s.outlineStyle+' '+s.outlineWidth+' '+s.boxShadow.slice(0,40)}")
    kb.append('focus style: '+focus_ring)
    R['keyboard']=kb;R['keyboard_errors']=errs
    b.close()
print(json.dumps(R,indent=1))
