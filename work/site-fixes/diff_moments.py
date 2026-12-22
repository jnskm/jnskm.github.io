"""Print every passage that differs between two moments.json files, then recheck the known defects.
Usage: diff_moments.py OLD NEW"""
import json, sys, re, difflib
a, b = (json.load(open(f)) for f in sys.argv[1:3])
print("moments equal:", a["moments"] == b["moments"], "| ids equal:", list(a["passages"]) == list(b["passages"]))
j = lambda p: "\n\n".join((f"“{s['v']}” — {s['ref']}" if s["t"] == "quote" else s["v"]) for s in p["segments"])
n = 0
for k in b["passages"]:
    x, y = j(a["passages"][k]), j(b["passages"][k])
    if x == y: continue
    n += 1
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes():
        if op != "equal": print(f"{k} {op}: ...{x[max(0,i1-25):i1]!r} [-{x[i1:i2]!r}-] [+{y[j1:j2][:110]!r}+] {x[i2:i2+20]!r}")
P = {k: j(p) for k, p in b["passages"].items()}
print("changed", n, "| number opens paragraph", sum(bool(re.search(r"\n\n\d{1,3} ", t)) for t in P.values()),
      "| opens with dash", sum(t[0] in "—–-" for t in P.values()),
      "| unfinished end", [k for k, p in b["passages"].items() if p["segments"][-1]["t"] == "text" and not re.search(r"[.!?…”\"’')\]]$", P[k])],
      "| shortest", min(len(t) for t in P.values()), "was", min(len(j(p)) for p in a["passages"].values()))
