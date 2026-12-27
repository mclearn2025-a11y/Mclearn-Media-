"""Screening Room playback tests in real Google Chrome (Playwright).
Run from the player folder:  python3 tests/test_screening_room.py  [cycle-name]
Starts a local web server on port 8765, runs every check, saves screenshots to tests/out/, prints PASS/FAIL per check
and writes tests/out/results_<cycle>.json. Exit code 1 if anything fails."""
import json, os, sys, time, threading, functools, http.server, socketserver
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CYCLE = sys.argv[1] if len(sys.argv) > 1 else "cycle"
OUT = os.path.join(ROOT, "tests", "out"); os.makedirs(OUT, exist_ok=True)
PORT = 8765
results = []

class Quiet(http.server.SimpleHTTPRequestHandler):
    """Static server with byte-range support, like any real web host (needed for seeking and resume)."""
    def log_message(self, *a): pass
    def handle(self):
        try: super().handle()
        except (ConnectionResetError, BrokenPipeError): pass      # the browser cancels video requests while seeking: normal
    def send_head(self):
        rng = self.headers.get("Range"); path = self.translate_path(self.path)
        if not rng or not os.path.isfile(path): return super().send_head()
        size = os.path.getsize(path); a, _, b = rng.replace("bytes=", "").partition("-")
        a = int(a) if a else 0; b = int(b) if b else size - 1; b = min(b, size - 1)
        f = open(path, "rb"); f.seek(a); self._remain = b - a + 1
        self.send_response(206); self.send_header("Content-Type", self.guess_type(path)); self.send_header("Accept-Ranges", "bytes")
        self.send_header("Content-Range", f"bytes {a}-{b}/{size}"); self.send_header("Content-Length", str(self._remain)); self.end_headers()
        return f
    def copyfile(self, src, dst):
        n = getattr(self, "_remain", None)
        if n is None: return super().copyfile(src, dst)
        while n > 0:
            buf = src.read(min(65536, n))
            if not buf: break
            dst.write(buf); n -= len(buf)
        self._remain = None
def serve():
    socketserver.ThreadingTCPServer.allow_reuse_address = True
    with socketserver.ThreadingTCPServer(("127.0.0.1", PORT), functools.partial(Quiet, directory=ROOT)) as s: s.serve_forever()
threading.Thread(target=serve, daemon=True).start(); time.sleep(0.5)
BASE = f"http://127.0.0.1:{PORT}/index.html"

def check(name, ok, detail=""):
    results.append({"check": name, "result": "PASS" if ok else "FAIL", "detail": detail})
    print(("PASS " if ok else "FAIL ") + name + (f"  [{detail}]" if detail else ""), flush=True)

def wait_for(page, js, timeout=15):
    t0 = time.time()
    while time.time() - t0 < timeout:
        try:
            if page.evaluate(js): return True
        except Exception: pass
        time.sleep(0.2)
    return False

def new_page(browser, w, h, mobile=False, storage=None):
    ctx = browser.new_context(viewport={"width": w, "height": h}, is_mobile=mobile, has_touch=mobile, device_scale_factor=2 if mobile else 1,
                              storage_state=storage)
    page = ctx.new_page(); errs = []
    page.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
    return ctx, page, errs

with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", headless=True, args=["--autoplay-policy=no-user-gesture-required"])

    # ---------- A. desktop, fixture library: select, play, captions, auto-advance, coming soon, bad file ----------
    ctx, page, errs = new_page(browser, 1440, 900)
    page.goto(BASE + "?library=tests/fixtures/library.test.json"); page.wait_for_selector(".card")
    check("A1 desktop: library loads with 4 chapter cards", page.locator(".card").count() == 4, f"{page.locator('.card').count()} cards")
    check("A2 welcome screen shows before playback", page.locator("#overlay.show").count() == 1)
    page.screenshot(path=f"{OUT}/{CYCLE}_A_desktop_welcome.png")
    page.get_by_role("button", name="Watch from Chapter 1").click()
    played = wait_for(page, "document.getElementById('video').currentTime > 0.8")
    check("A3 chapter 1 plays (time advances)", played, f"t={page.evaluate('document.getElementById(\"video\").currentTime'):.2f}s")
    check("A4 desktop uses the widescreen file", page.evaluate("document.getElementById('video').dataset.layout") == "wide"
          and page.evaluate("document.getElementById('video').currentSrc").endswith("clip1_wide.mp4"))
    check("A5 lyrics track is showing", page.evaluate("[...document.getElementById('video').textTracks].some(t=>t.mode==='showing')"))
    page.screenshot(path=f"{OUT}/{CYCLE}_A_desktop_playing.png")
    upnext = wait_for(page, "document.getElementById('ovKicker').textContent==='Up next'", 12)
    check("A6 'Up next' countdown appears when chapter 1 ends", upnext)
    page.screenshot(path=f"{OUT}/{CYCLE}_A_desktop_upnext.png")
    adv = wait_for(page, "window.__SR.idx===1 && document.getElementById('video').currentTime>0.5", 10)
    check("A7 chapter 2 starts by itself (continuous playback)", adv, f"idx={page.evaluate('window.__SR.idx')}")
    soon = wait_for(page, "window.__SR.idx===2 && document.getElementById('ovKicker').textContent==='Coming soon'", 12)
    check("A8 after chapter 2, the coming-soon chapter shows its preview card", soon)
    page.screenshot(path=f"{OUT}/{CYCLE}_A_desktop_comingsoon.png")
    page.locator(".card").nth(3).click()
    bad = wait_for(page, "document.getElementById('ovKicker').textContent===\"Can't play this file\"", 8)
    check("A9 a missing video file shows a clear message instead of a blank screen", bad)
    page.locator(".card").nth(0).click(); wait_for(page, "document.getElementById('video').currentTime>0.3")
    page.locator("#ccBtn").click()
    check("A10 lyrics button hides the lyrics", page.evaluate("[...document.getElementById('video').textTracks].every(t=>t.mode!=='showing')"))
    page.locator("#autoBtn").click()
    off = wait_for(page, "document.getElementById('ovKicker').textContent==='The end'", 10)
    check("A11 with continuous play off, playback stops at the end", off and page.evaluate("window.__SR.idx") == 0)
    page.locator("#playAllBtn").click()
    pa = wait_for(page, "window.__SR.idx===0 && document.getElementById('video').currentTime>0.3 && document.getElementById('video').currentTime<2", 8)
    check("A13 Play all starts Chapter 1 from the beginning with continuous play on", pa and page.evaluate("document.getElementById('autoBtn').getAttribute('aria-pressed')") == "true")
    page.locator("#fsBtn").click()
    fs = wait_for(page, "!!document.fullscreenElement && document.fullscreenElement.id==='stage'", 5)
    check("A14 Full screen button puts the player in full screen", fs)
    page.screenshot(path=f"{OUT}/{CYCLE}_A_desktop_fullscreen.png")
    page.locator("#fsExit").click(); ex = wait_for(page, "!document.fullscreenElement", 5)
    check("A15 an on-screen button leaves full screen (touchscreens have no Esc key)", ex)
    real_errs = [e for e in errs if "missing.mp4" not in e and "404" not in e]
    check("A12 no script errors on desktop (the deliberate missing-file 404 excluded)", not real_errs, "; ".join(real_errs)[:200])
    ctx.close()

    # ---------- B. phone portrait: vertical file, layout fits, orientation override ----------
    ctx, page, errs = new_page(browser, 390, 844, mobile=True)
    page.goto(BASE + "?library=tests/fixtures/library.test.json"); page.wait_for_selector(".card")
    page.get_by_role("button", name="Watch from Chapter 1").click()
    wait_for(page, "document.getElementById('video').currentTime > 0.5")
    check("B1 phone uses the vertical file", page.evaluate("document.getElementById('video').dataset.layout") == "vertical"
          and page.evaluate("document.getElementById('video').currentSrc").endswith("clip1_vertical.mp4"))
    check("B2 phone: nothing wider than the screen", page.evaluate("document.documentElement.scrollWidth <= window.innerWidth"),
          f"{page.evaluate('document.documentElement.scrollWidth')} vs {page.evaluate('window.innerWidth')}")
    vb = page.evaluate("(()=>{const r=document.getElementById('video').getBoundingClientRect();return [r.width,r.height]})()")
    check("B3 phone: vertical video keeps its 9:16 shape (not stretched)", abs(vb[1] / vb[0] - 16 / 9) < 0.03, f"{vb[0]:.0f}x{vb[1]:.0f}")
    page.screenshot(path=f"{OUT}/{CYCLE}_B_phone_playing.png", full_page=True)
    page.locator("#orientBtn").click()
    wait_for(page, "document.getElementById('video').dataset.layout==='wide' && document.getElementById('video').currentTime>0.2", 8)
    check("B4 view button forces widescreen on a phone", page.evaluate("document.getElementById('video').dataset.layout") == "wide")
    hb = page.evaluate("(()=>{const a=document.querySelector('.brand h1').getBoundingClientRect(),b=document.querySelector('.tools').getBoundingClientRect();return [a.right<=b.left||a.bottom<=b.top||b.bottom<=a.top, a.right, b.left, a.bottom, b.top]})()")
    check("B4b phone: title and header buttons don't overlap", hb[0], str([round(x) for x in hb[1:]]))
    check("B5 no script errors on phone", not errs, "; ".join(errs)[:200])
    ctx.close()

    # ---------- C. tablet both ways ----------
    for w, h, want, tag in ((820, 1180, "vertical", "portrait"), (1180, 820, "wide", "landscape")):
        ctx, page, errs = new_page(browser, w, h, mobile=True)
        page.goto(BASE + "?library=tests/fixtures/library.test.json"); page.wait_for_selector(".card")
        page.get_by_role("button", name="Watch from Chapter 1").click()
        wait_for(page, "document.getElementById('video').currentTime > 0.5")
        lay = page.evaluate("document.getElementById('video').dataset.layout")
        check(f"C tablet {tag}: uses the {want} file and fits the screen", lay == want and page.evaluate("document.documentElement.scrollWidth <= window.innerWidth"), lay)
        page.screenshot(path=f"{OUT}/{CYCLE}_C_tablet_{tag}.png")
        ctx.close()

    # ---------- D. real Chapter One files: playback, resume after reload ----------
    ctx, page, errs = new_page(browser, 1440, 900)
    page.goto(BASE); page.wait_for_selector(".card")
    check("D1 real library lists 4 chapters (1 playable, 3 coming soon)", page.locator(".card").count() == 4 and page.locator(".badge.soon").count() == 3)
    page.get_by_role("button", name="Watch from Chapter 1").click()
    ok = wait_for(page, "document.getElementById('video').currentTime > 1", 20)
    dur = page.evaluate("document.getElementById('video').duration")
    vw = page.evaluate("[document.getElementById('video').videoWidth, document.getElementById('video').videoHeight]")
    check("D2b lyrics already in the picture: captions stay off (no doubled lyrics)", page.evaluate("[...document.getElementById('video').textTracks].every(t=>t.mode!=='showing')"))
    page.locator("#ccBtn").click()
    check("D2c the viewer can still turn captions on for that chapter", page.evaluate("[...document.getElementById('video').textTracks].some(t=>t.mode==='showing')"))
    check("D2 Chapter One 16:9 test file plays in Chrome", ok and abs(dur - 70.0) < 0.2 and vw == [1920, 1080], f"duration {dur:.2f}s, {vw}")
    page.evaluate("document.getElementById('video').currentTime = 30")
    wait_for(page, "document.getElementById('video').currentTime > 31.5", 10); time.sleep(2.3)
    tnow = page.evaluate("document.getElementById('video').currentTime")
    cue = page.evaluate("(()=>{const t=document.getElementById('video').textTracks[0];return t&&t.activeCues&&t.activeCues.length?t.activeCues[0].text:''})()")
    import re as _re
    want = ""
    for blk in open(os.path.join(ROOT, "captions/ch1_test_lyrics.vtt")).read().split("\n\n")[1:]:
        m = _re.match(r"(\d+):(\d+):([\d.]+) --> (\d+):(\d+):([\d.]+)\n(.*)", blk.strip(), _re.S)
        if m:
            g = m.groups(); a = int(g[0]) * 3600 + int(g[1]) * 60 + float(g[2]); b = int(g[3]) * 3600 + int(g[4]) * 60 + float(g[5])
            if a <= tnow < b: want = g[6].strip()
    check("D3 seek works and the lyric on screen is the cue-file line for that second", tnow > 31 and cue == want and cue != "", f"t={tnow:.1f}s shown='{cue}' expected='{want}'")
    page.screenshot(path=f"{OUT}/{CYCLE}_D_real_ch1_desktop.png")
    state = ctx.storage_state(); ctx.close()
    ctx, page, errs2 = new_page(browser, 1440, 900, storage=state)
    page.goto(BASE); page.wait_for_selector(".card")
    btn = page.locator("#ovRow .btn").first.text_content()
    check("D4 after reload, the welcome screen offers to resume", btn.startswith("Resume Who Got Your Back?"), btn)
    page.locator("#ovRow .btn").first.click()
    res = wait_for(page, "document.getElementById('video').currentTime > 30", 15)
    check("D5 resume continues from the saved place", res, f"t={page.evaluate('document.getElementById(\"video\").currentTime'):.1f}s")
    check("D6 no script errors with the real library", not (errs + errs2), "; ".join(errs + errs2)[:200])
    ctx.close()

    # ---------- E. phone with the real vertical file ----------
    ctx, page, errs = new_page(browser, 390, 844, mobile=True)
    page.goto(BASE); page.wait_for_selector(".card")
    page.get_by_role("button", name="Watch from Chapter 1").click()
    ok = wait_for(page, "document.getElementById('video').currentTime > 1", 20)
    vw = page.evaluate("[document.getElementById('video').videoWidth, document.getElementById('video').videoHeight]")
    check("E1 Chapter One 9:16 test file plays on a phone-size screen", ok and vw == [1080, 1920], str(vw))
    page.screenshot(path=f"{OUT}/{CYCLE}_E_real_ch1_phone.png")
    ctx.close()

    browser.close()

json.dump(results, open(f"{OUT}/results_{CYCLE}.json", "w"), indent=1)
fails = [r for r in results if r["result"] == "FAIL"]
print(f"\n{CYCLE}: {len(results) - len(fails)} of {len(results)} checks passed")
sys.exit(1 if fails else 0)
