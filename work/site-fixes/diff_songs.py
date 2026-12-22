"""Compare two songs.json files. Usage: diff_songs.py OLD NEW"""
import json, sys, glob, re
a, b = (json.load(open(f))["songs"] for f in sys.argv[1:3])
k = lambda s: (s["slug"], s["source_wav"]); A = {k(s): s for s in a}; B = {k(s): s for s in b}; S = {s["slug"]: s for s in a}
print(len(a), "->", len(b), "| released", sum(s["is_released"] for s in a), "->", sum(s["is_released"] for s in b))
for s in b:
    o = A.get(k(s)) or S.get(s["slug"])
    if not o: print("NEW", s["slug"], s["is_released"], s["scripture_ref"], s["themes"]); continue
    for f in s:
        if o.get(f) != s[f] and not (f == "themes" and not s[f] and not o.get(f)): print("CHG", s["slug"], f, o.get(f), "->", s[f])
for s in a:
    if s["slug"] not in {x["slug"] for x in b}: print("GONE", s["slug"], s["is_released"])
ids = lambda t: set(re.findall(r"youtu\.be/([\w-]{11})", t)); have = {i for s in b if s["is_released"] for i in ids(json.dumps(s["streaming"]))}
for f in sorted(glob.glob("_music/*.md")):
    if "/_" not in f and not ids(open(f).read()) & have: print("PAGE NOT IN LIBRARY", f)
print("released without themes:", [s["slug"] for s in b if s["is_released"] and not s["themes"]])
