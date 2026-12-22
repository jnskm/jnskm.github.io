"""site-review 10: load the live site in headless browsers. GET requests only.
Usage: python3 10-live-browser-check.py OUT.json SCREENSHOT_DIR"""
import json, sys, time, collections
from urllib.parse import urljoin, urldefrag, urlparse
from playwright.sync_api import sync_playwright
B = "https://jnskm.com"
out = {"home": [], "pages": {}, "external_hosts": {}}
hosts = collections.Counter()

def watch(page, log):
    page.on("console", lambda m: log.append(f"console {m.type}: {m.text[:160]}") if m.type == "error" else None)
    page.on("pageerror", lambda e: log.append(f"pageerror: {str(e)[:160]}"))
    page.on("response", lambda r: log.append(f"{r.status} {r.url[:140]}") if r.status >= 400 else None)

def home(p, kind, w, h):
    b = getattr(p, kind).launch(**({"channel": "chrome"} if kind == "chromium" else {})); page = b.new_page(viewport={"width": w, "height": h})
    log = []; watch(page, log); page.goto(B + "/", wait_until="load")
    r = {"browser": kind, "width": w, "chips": {}, "log": log}
    keys = page.eval_on_selector_all(".sam-chip", "e=>e.map(x=>x.dataset.key)")
    for k in keys:
        page.click(f'.sam-chip[data-key="{k}"]')
        page.wait_for_selector("#sam-result:not([hidden])", timeout=8000)
        t = page.inner_text("#sam-result")
        o = page.evaluate("document.documentElement.scrollWidth-innerWidth")
        r["chips"][k] = {"chars": len(t), "sections": [s for s in ("a word", "a passage", "a song") if s in t.lower()],
                         "error": page.locator(".sam-error").count(), "overflow_px": o}
        if k == "weary": page.screenshot(path=f"{sys.argv[2]}/{kind}-{w}-weary.png")
        page.go_back(); page.wait_for_selector("#sam-prompt:not([hidden])", timeout=4000)
    page.go_forward(); page.wait_for_timeout(400)
    r["after_forward"] = "result" if page.locator("#sam-result").is_visible() else "chips"
    page.go_back(); page.wait_for_timeout(200)
    page.click('.sam-chip[data-key="weary"]'); page.wait_for_selector("#sam-result:not([hidden])")
    before = page.inner_text("#sam-result"); page.click(".sam-song-title a"); page.wait_for_load_state()
    r["song_page"] = page.url; page.go_back(); page.wait_for_timeout(800)
    r["back_from_song"] = ("same result" if page.locator("#sam-result").is_visible()
                           and page.inner_text("#sam-result") == before else "chips or different result")
    b.close(); return r

with sync_playwright() as p:
    for a in (("chromium", 1280, 800), ("chromium", 375, 720), ("webkit", 375, 720)):
        try: out["home"].append(home(p, *a))
        except Exception as e: out["home"].append({"browser": a, "failed": str(e)[:400]})
    b = p.chromium.launch(channel="chrome")
    todo, seen = [B + "/"], set()
    while todo:
        u = todo.pop(0)
        if u in seen: continue
        seen.add(u); log = []; page = b.new_page(viewport={"width": 375, "height": 720}); watch(page, log)
        try:
            resp = page.goto(u, wait_until="load", timeout=20000)
            info = page.evaluate("""()=>({title:document.title,
              over:document.documentElement.scrollWidth-innerWidth,
              badimg:[...document.images].filter(i=>i.complete&&!i.naturalWidth).map(i=>i.src),
              ph:(document.body.innerText.match(/\\(Add [^)]*\\)/g)||[]),
              links:[...document.querySelectorAll('a[href]')].map(a=>a.href)})""")
        except Exception as e:
            out["pages"][u] = {"failed": str(e)[:200]}; continue
        finally:
            page.close()
        for l in info.pop("links"):
            l = urldefrag(l)[0]; q = urlparse(l)
            if q.netloc == "jnskm.com":
                if l not in seen: todo.append(l.replace("http://", "https://"))
            elif q.scheme.startswith("http"): hosts[q.netloc] += 1
        out["pages"][u] = {"status": resp.status if resp else None, **info, "log": log}
    b.close()
out["external_hosts"] = dict(hosts.most_common())
json.dump(out, open(sys.argv[1], "w"), indent=1)
