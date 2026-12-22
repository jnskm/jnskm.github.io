"""Check a built site: internal links and images resolve; no template text or Liquid; list pages and files.
Usage: check_site.py SITE [OLD_SITE]"""
import sys, os, re, html
from urllib.parse import urljoin, urlparse, unquote
R = sys.argv[1]
def files(r): return {os.path.relpath(os.path.join(d, f), r) for d, _, fs in os.walk(r) for f in fs}
F = files(R); pages = sorted(f for f in F if f.endswith(".html")); bad = set(); n = 0
for f in pages:
    s = open(os.path.join(R, f)).read(); base = "/" + re.sub(r"index\.html$", "", f)
    for u in re.findall(r'(?:href|src)="([^"]*)"', s):
        q = urlparse(urljoin("https://jnskm.com" + base, html.unescape(u)))
        if q.netloc != "jnskm.com" or not q.scheme.startswith("http"): continue
        n += 1; t = unquote(q.path).lstrip("/")
        if not ({t, t.rstrip("/") + "/index.html", t + ".html"} & F or t == ""): bad.add((f, u))
    for w in ("(Add ", "{{", "{%"):
        if w in s: bad.add((f, "contains " + w))
print(len(pages), "pages", n, "internal links; problems:", sorted(bad))
if len(sys.argv) > 2: O = files(sys.argv[2]); print("no longer published:", sorted(O - F)); print("new:", sorted(F - O))
