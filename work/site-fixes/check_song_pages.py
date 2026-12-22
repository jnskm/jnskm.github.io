"""Compare built song pages with a baseline build: which sections were removed, and did any real text change?
Usage: check_song_pages.py BASELINE_SITE NEW_SITE"""
import re, sys, glob, os, collections, html
def main(p):
    s = open(p).read(); return re.search(r'<div class="post-content">(.*?)<div class="music-links">', s, re.S).group(1)
def secs(h):
    x = re.split(r'<h2[^>]*>(.*?)</h2>', h, flags=re.S)
    return {n: " ".join(html.unescape(re.sub(r'<[^>]+>', ' ', t)).split()) for n, t in zip(x[1::2], x[2::2])}
c = collections.Counter(); bad = []
for f in sorted(glob.glob(sys.argv[1] + "/music/*/index.html")):
    r = os.path.relpath(f, sys.argv[1]); a = secs(main(f)); b = secs(main(sys.argv[2] + "/" + r))
    for n, t in a.items():
        if n not in b: c["removed " + n] += 1; ("(Add " in t) or bad.append((r, n, t[:80]))
        elif b[n] != t: c["changed " + n] += 1; n == "Listen On" or bad.append((r, n, t[:60], b[n][:60]))
        else: c["same " + n] += 1
    if "(Add " in open(sys.argv[2] + "/" + r).read(): bad.append((r, "template text left"))
print(len(glob.glob(sys.argv[1] + "/music/*/index.html")), "pages"); [print(f"{v:4} {k}") for k, v in sorted(c.items())]; print("problems:", bad)
