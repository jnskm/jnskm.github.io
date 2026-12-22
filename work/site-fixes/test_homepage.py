"""Homepage navigation test in headless Chrome. Usage: test_homepage.py SITE_DIR [PORT]"""
import sys, threading, functools, http.server
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
port = int(sys.argv[2]) if len(sys.argv) > 2 else 4310
srv = http.server.ThreadingHTTPServer(("127.0.0.1", port), functools.partial(H, directory=sys.argv[1]))
threading.Thread(target=srv.serve_forever, daemon=True).start()
U = f"http://127.0.0.1:{port}/"; fails = 0
def ok(name, cond):
    global fails; fails += not cond; print("PASS" if cond else "FAIL", name)
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome")
    def new(delay=None):
        g = b.new_page(); g.set_default_timeout(5000); g.errs = []; g.on("pageerror", lambda e: g.errs.append(str(e))); g.held = []
        if delay: g.route("**/moments.json", lambda r: g.held.append(r))
        g.goto(U); return g
    chips = lambda g: g.locator("#sam-prompt").is_visible() and not g.locator("#sam-result").is_visible()
    res = lambda g: g.locator("#sam-result").is_visible() and not g.locator("#sam-prompt").is_visible()
    tap = lambda g, k: g.click(f'.sam-chip[data-key="{k}"]')
    g = new()
    for k in g.eval_on_selector_all(".sam-chip", "e=>e.map(x=>x.dataset.key)"):
        tap(g, k); g.wait_for_selector("#sam-result:not([hidden])"); g.go_back(); g.wait_for_timeout(60)
        ok(f"{k}: result, then Back shows chips", chips(g))
    tap(g, "weary"); g.wait_for_timeout(100); t = g.inner_text("#sam-result")
    g.go_back(); g.go_forward(); g.wait_for_timeout(150); ok("Forward shows the same result", res(g) and g.inner_text("#sam-result") == t)
    g.click(".sam-song-title a"); g.wait_for_load_state(); g.go_back(); g.wait_for_timeout(500)
    ok("Back from a song page shows a weary result", res(g) and "11:28" in g.inner_text("#sam-result"))
    g.go_back(); g.wait_for_timeout(150); ok("Back once more shows chips", chips(g)); ok("no page errors", not g.errs)
    g = new(True); tap(g, "weary"); g.wait_for_timeout(100); g.go_back(); g.wait_for_timeout(100)
    [r.continue_() for r in g.held]; g.wait_for_timeout(400); ok("late data does not replace the chips", chips(g))
    g = new(True); tap(g, "anxious"); g.wait_for_timeout(100); g.go_back(); g.wait_for_timeout(50); tap(g, "grateful"); g.wait_for_timeout(100)
    [r.continue_() for r in reversed(g.held)]; g.wait_for_timeout(400); ok("late first choice does not replace the second", res(g) and "Psalm 100" in g.inner_text("#sam-result"))
    g = new(True); tap(g, "weary"); g.wait_for_timeout(100); [r.abort() for r in g.held]; g.wait_for_timeout(200); ok("failed load shows the error message", g.locator(".sam-error").is_visible())
    b.close()
print("failures:", fails); sys.exit(bool(fails))
