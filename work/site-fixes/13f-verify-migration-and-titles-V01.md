---
task: site-fixes
chunk: 13f verify migration and titles
version: V01
description: Independent check of contract 13b (migration scripts, guide, lesson title splitter)
status: done
created: "2026-12-23 11:37:21 PST"
started: "2026-12-23 11:37:21 PST"
finished: "2026-12-23 11:40:18 PST"
produced_by: workflow subagent (verifier), claude-opus-5-6; tools Bash; session, run and agent IDs not available to the agent
inputs: |
  Working tree files, uncommitted, compared with cca2280 (contracts file: commit 0a7ea62). sha256:
  152a9502b2259d163f59d521f1efcf7d959a9be972d1c64226d353b0fac35f0b  scripts/migrate_to_github_io.sh
  0e7010ddee86b710100070408041f1e5c20b0370f7d8ccb491d12cd8116ef6be  scripts/migrate_to_github_io_simple.sh
  f3ffa83590d495cbde6ba007ca33b5c14c7184edc182a2fe169648f37d96f6b9  MIGRATION_GUIDE.md
  038df9c6a0ece5b6e8fd4d4153dcd2bea1ae11ee56a1d16e02d18c6418e23c1e  scripts/split_lesson_titles.py
  784f934f3aa049b952f28d921d2c95029e08ad108dd576b19fa98334f2941ef8  work/site-fixes/13-contracts-V01.md
  40026003e5ce8b02f2793da5f8a8c13f4ffc7e7679c32f365e37634d0f98083e  work/site-fixes/test_split_titles.py
method: |
  Migration scripts run in a clone with every absolute path replaced; old scripts run there as a positive control.
  Splitter run on a copy of data/library/books with a local stub in place of the anthropic package; same tests on cca2280 as control.
  Prompt: contract 13b check from the workflow script (full text is held by the workflow run, not copied here).
verification: these are the verifier's own results; nobody has checked them
limits: |
  Real Anthropic API not called; .env not read; no interrupted write tested; no other Python version tested.
supersedes: none
---

# VERDICT UP FRONT

All four 13b contract items hold. One defect introduced by the change: MIGRATION_GUIDE.md says both scripts are disabled,
but its Quick Migration commands run the copies in ~/Documents/Code/jnskm.com/scripts, which are still enabled and
write into this repository. Two older behaviors remain in the splitter (missing or non-string subtitle is stored) and
one in the guide (step 6 overwrites .env).

# Evidence

## Migration scripts (clone)

Both scripts, started as executable, bash, sh, zsh and from stdin with "y" on input (10 runs): rc 1, no stdout,
one stderr line, clone and source folder unchanged (sha256 of every file outside .git).
Control: both cca2280 scripts in the same setup returned 0 and changed the tree. Diff: 2 lines added, 0 removed per file.

## jnskm.com copy, run with paths replaced by the clone

Differs from the cca2280 script only by trailing blank lines.

```
rc=0
 M _layouts/music.html
 M music.md
 M scripts/migrate_to_github_io_simple.sh
?? _music/planted.md
```

## Splitter, working tree

```
ok   1 real data, no key: rc 0, no call, no write (sha+mtime) (0, 'No lesson titles need splitting.\n', 0, 0)
ok   2a work present, no key: rc 1, no write ERROR: ANTHROPIC_API_KEY not found
ok   2b request has exactly the key-less titles titles=3
ok   2c data restored to original values; only 2 files written ['03-one-voice-one-leash-one-lord.json', '09-the-third-strand.json']
ok   2d second run: no call, no write 
ok   3 same title: only key-less chunk changes ['zz1.json']
     rc 0 
ok   4a absent/unusable titles keep no key 
ok   4b usable entry stored 
     observed GoodThenBad {'lesson_title': 'GB', 'lesson_subtitle': None}
     observed NoSub {'lesson_title': 'NS', 'lesson_subtitle': None}
     observed ListSub {'lesson_title': 'LS', 'lesson_subtitle': ['a']}
     observed IntSub {'lesson_title': 'IS', 'lesson_subtitle': 4}
     observed Pad {'lesson_title': '  P ', 'lesson_subtitle': 's'}
ok   4c next run resends exactly the unusable ones ['Split these titles:\n\n- Absent\n- EmptyT\n- IntT\n- ListT\n- NoT\n- NullT\n- TabT']
     reply null rc 1 chunk [{'lesson_title': 'Q'}] files changed [] TypeError: 'NoneType' object is not iterable
     reply object rc 0 chunk [{'lesson_title': 'Q'}] files changed [] 
     reply single object rc 0 chunk [{'lesson_title': 'Q'}] files changed [] 
     reply number rc 1 chunk [{'lesson_title': 'Q'}] files changed [] TypeError: 'int' object is not iterable
     reply empty list rc 0 chunk [{'lesson_title': 'Q'}] files changed [] 
     reply truncated rc 1 chunk [{'lesson_title': 'Q'}] files changed [] json.decoder.JSONDecodeError: Unterminated string starting at: line 1 column 15 
     reply fenced rc 0 chunk [{'lesson_title': 'R', 'lesson_subtitle': None}] files changed ['zz1.json'] 
```

Control on cca2280: checks 1, 2b, 2c, 2d and 3 fail there, so the tests detect the old behavior.
Real book data: hash unchanged; 954 text, 14 null, 85 chunks without title (matches the contract header).

## Test programs

### mig.sh
```bash
set -e
REPO=$1; T=$2; REV=$3; C=$T/Code
rm -rf "$C"; mkdir -p "$C"
git clone -q --no-hardlinks "$REPO" "$C/jnskm.github.io"
cd "$C/jnskm.github.io"
git remote remove origin
for f in scripts/migrate_to_github_io.sh scripts/migrate_to_github_io_simple.sh; do
  if [ "$REV" = wt ]; then cp "$REPO/$f" "$f"; else git -C "$REPO" show "$REV:$f" > "$f"; fi
  sed -i '' "s#/Users/jnskm/Documents/Code#$C#g" "$f"
  if grep -n "/Users/" "$f"; then echo "real path left"; exit 9; fi
  chmod +x "$f"
done
mkdir -p "$C/jnskm.com/_layouts" "$C/jnskm.com/_music" "$C/jnskm.com/scripts" "$C/jnskm.com/_includes"
echo PLANTED > "$C/jnskm.com/_layouts/music.html"; echo P > "$C/jnskm.com/_music/planted.md"
echo P > "$C/jnskm.com/music.md"; echo P > "$C/jnskm.com/index.html"; echo P > "$C/jnskm.com/_includes/header.html"
echo "title: x" > "$C/jnskm.com/_config.yml"
snap(){ (cd "$C"; find . -path '*/.git' -prune -o \( -type f -o -type d \) -print | sort | while read -r p; do [ -f "$p" ] && shasum -a 256 "$p" || echo "dir $p"; done) | shasum -a 256; }
B=$(snap)
for f in migrate_to_github_io.sh migrate_to_github_io_simple.sh; do
 for how in exec bash sh zsh stdin; do
  p="$C/jnskm.github.io/scripts/$f"; set +e
  case $how in
   exec) (cd "$C/jnskm.com"; echo y | "$p") ;; bash) echo y | /bin/bash "$p" ;; sh) echo y | /bin/sh "$p" ;;
   zsh) echo y | /bin/zsh -f "$p" ;; stdin) /bin/bash < "$p" ;;
  esac >"$T/o" 2>"$T/e"; rc=$?; set -e
  A=$(snap); [ "$A" = "$B" ] && ch=unchanged || ch=CHANGED
  echo "$REV $f $how rc=$rc out=$(wc -c <"$T/o"|tr -d ' ')B err=$(wc -l <"$T/e"|tr -d ' ')line tree=$ch"
  B=$A; [ "$REV" = wt ] || break
 done
done
[ "$REV" = wt ] && cat "$T/e" || true
```

### t.py
```python
import json, os, shutil, subprocess, sys, hashlib, copy
from pathlib import Path
REPO, T, ver = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
def fresh():
    w = T/"w"; shutil.rmtree(w, ignore_errors=True)
    (w/"scripts").mkdir(parents=True); (w/"data/library").mkdir(parents=True)
    src = (REPO/"scripts/split_lesson_titles.py").read_bytes() if ver=="wt" else subprocess.check_output(["git","-C",str(REPO),"show",ver+":scripts/split_lesson_titles.py"])
    (w/"scripts/split_lesson_titles.py").write_bytes(src)
    shutil.copytree(REPO/"data/library/books", w/"data/library/books")
    return w
def st(w): return {p.name:(hashlib.sha256(p.read_bytes()).hexdigest(), p.stat().st_mtime_ns) for p in sorted((w/"data/library/books").glob("*.json"))}
def run(w, reply="[]", key=True):
    (T/"reply").write_text(reply if isinstance(reply,str) else json.dumps(reply)); (T/"calls").write_text("")
    env={"PATH":os.environ["PATH"],"PYTHONPATH":str(T/"stub"),"PYTHONDONTWRITEBYTECODE":"1","CALLS":str(T/"calls"),"REPLY":str(T/"reply")}
    if key: env["ANTHROPIC_API_KEY"]="fake"
    r=subprocess.run([sys.executable,str(w/"scripts/split_lesson_titles.py")],env=env,capture_output=True,text=True)
    return r,[json.loads(l) for l in (T/"calls").read_text().splitlines()]
def load(w,n): return json.loads((w/"data/library/books"/n).read_text())
def save(w,n,d): (w/"data/library/books"/n).write_text(json.dumps(d,indent=2,ensure_ascii=False))
def ck(n,c,x=""): print(("ok   " if c else "FAIL ")+n, x)
def changed(a,b): return [k for k in a if a[k]!=b[k]]

w=fresh(); a=st(w); r,c=run(w,key=False)
ck("1 real data, no key: rc 0, no call, no write (sha+mtime)", r.returncode==0 and not c and not changed(a,st(w)), repr((r.returncode,(r.stdout+r.stderr)[:90],len(c),len(changed(a,st(w))))))

# 2 remove key from 3 chunks across 2 files
w=fresh(); B1,B2="03-one-voice-one-leash-one-lord.json","09-the-third-strand.json"
orig={}; picks=[]
for n,idx in ((B1,(0,-1)),(B2,(5,))):
    d=load(w,n); orig[n]=copy.deepcopy(d)
    cand=[i for i,x in enumerate(d["chunks"]) if x.get("lesson_title") and x.get("lesson_subtitle")]
    for i in idx:
        x=d["chunks"][cand[i]]; x["lesson_title"]=x["lesson_title"]+" "+x.pop("lesson_subtitle"); picks.append((n,cand[i],x["lesson_title"]))
    save(w,n,d)
a=st(w); r,c=run(w,key=False)
ck("2a work present, no key: rc 1, no write", r.returncode==1 and not c and not changed(a,st(w)), r.stderr.strip()[:60])
ts=sorted({p[2] for p in picks})
reply=[]
for n,i,t in picks:
    o=orig[n]["chunks"][i]; reply.append({"input":t.replace("\u2019","'"),"title":o["lesson_title"],"subtitle":o["lesson_subtitle"]})
r,c=run(w,reply)
ck("2b request has exactly the key-less titles", len(c)==1 and c[0]=="Split these titles:\n\n"+"\n".join("- "+t for t in ts), f"titles={len(ts)}")
ck("2c data restored to original values; only 2 files written", all(load(w,n)==orig[n] for n in orig) and sorted(changed(a,st(w)))==sorted(orig), changed(a,st(w)))
b=st(w); r,c=run(w,key=False); ck("2d second run: no call, no write", r.returncode==0 and not c and b==st(w))

# 3 same title, one with subtitle (same file and other file), one null, one without key
def mk(w,n,ch): save(w,n,{"book_id":n,"chunks":ch})
w=fresh(); mk(w,"zz1.json",[{"lesson_title":"Same","lesson_subtitle":"Mine"},{"lesson_title":"Same"},{"lesson_title":"Same","lesson_subtitle":None},{"lesson_title":"Same","lesson_subtitle":""},{"lesson_title":""},{"lesson_title":None},{"text":"x"}])
mk(w,"zz2.json",[{"lesson_title":"Same","lesson_subtitle":"Other"}]); a=st(w)
r,c=run(w,[{"input":"Same","title":"NewT","subtitle":"NewS"}]); 
ck("3 same title: only key-less chunk changes", load(w,"zz1.json")["chunks"]==[{"lesson_title":"Same","lesson_subtitle":"Mine"},{"lesson_title":"NewT","lesson_subtitle":"NewS"},{"lesson_title":"Same","lesson_subtitle":None},{"lesson_title":"Same","lesson_subtitle":""},{"lesson_title":""},{"lesson_title":None},{"text":"x"}] and changed(a,st(w))==["zz1.json"], changed(a,st(w)))

# 4 malformed entries
names=["Absent","NullT","IntT","ListT","EmptyT","TabT","NoT","Good","GoodThenBad","NoSub","ListSub","IntSub","Pad"]
w=fresh(); mk(w,"zz1.json",[{"lesson_title":t} for t in names]); a=st(w)
rep=[None,7,"str",[],{}, {"input":None,"title":"q"},{"input":5,"title":"q"},{"title":"q"},{"input":"Unknown","title":"q"},
 {"input":"NullT","title":None,"subtitle":"s"},{"input":"IntT","title":3},{"input":"ListT","title":["a"]},{"input":"EmptyT","title":""},{"input":"TabT","title":"\t\n"},{"input":"NoT","subtitle":"s"},
 {"input":"Good","title":"G","subtitle":"S"},{"input":"GoodThenBad","title":"GB","subtitle":None},{"input":"GoodThenBad","title":None},
 {"input":"NoSub","title":"NS"},{"input":"ListSub","title":"LS","subtitle":["a"]},{"input":"IntSub","title":"IS","subtitle":4},{"input":"Pad","title":"  P ","subtitle":"s"}]
r,c=run(w,rep); print("     rc",r.returncode,r.stderr[-200:])
if r.returncode==0:
    ch=dict(zip(names,load(w,"zz1.json")["chunks"])); bad=names[:7]
    ck("4a absent/unusable titles keep no key", all(ch[n]=={"lesson_title":n} for n in bad))
    ck("4b usable entry stored", ch["Good"]=={"lesson_title":"G","lesson_subtitle":"S"})
    for n in names[8:]: print("     observed",n,ch[n])
    r,c=run(w,"[]"); ck("4c next run resends exactly the unusable ones", c and c[0].split("\n\n")[1].split("\n")==["- "+x for x in sorted(bad)], c)

# 5 whole-reply shapes
for nm,rp in [("null","null"),("object",'{"results":[{"input":"Q","title":"R"}]}'),("single object",'{"input":"Q","title":"R"}'),("number","5"),("empty list","[]"),("truncated",'[{"input":"Q","ti'),("fenced",'```json\n[{"input":"Q","title":"R","subtitle":null}]\n```')]:
    w=fresh(); mk(w,"zz1.json",[{"lesson_title":"Q"}]); a=st(w); r,c=run(w,rp)
    print("     reply",nm,"rc",r.returncode,"chunk",load(w,"zz1.json")["chunks"],"files changed",changed(a,st(w)),(r.stderr.strip().splitlines() or [""])[-1][:80])
```

### anthropic.py stub
```python
import json, os
from types import SimpleNamespace as N
class Anthropic:
    def __init__(self, **kw):
        self.messages = self
    def create(self, **kw):
        open(os.environ["CALLS"], "a").write(json.dumps(kw["messages"][0]["content"]) + "\n")
        return N(content=[N(text=open(os.environ["REPLY"]).read())], usage=N(input_tokens=1, output_tokens=1))
```
