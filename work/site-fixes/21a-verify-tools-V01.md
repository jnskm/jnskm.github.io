---
task: site-fixes
chunk: 21a verify-tools
version: V01
description: Independent check of commits 20a (8b4ebf4) and 20b (fe9a0af)
status: done
created: 2026-12-23 11:55:26 PST
started: 2026-12-23 11:55:26 PST
finished: 2026-12-23 12:00:11 PST
produced_by: workflow subagent verifier, claude-opus-5-6; tools Bash; session, run and agent IDs not available
inputs: |
  Commit fe9a0af (contains 8b4ebf4); the working tree files are identical.
  3868b558ebcb7af2d4eaa3fda75efa4416ad29c415679cec686cdbb27a657af5  bin/serve
  acc51a5089f687f00eb3e785faa402a07e7cd21b6b8a977c6b2b3d4d0f45b4d9  scripts/edit_server.py
  29da550cf25191e6639db90eb617d5678788a6271746f41e12568d67becaea96  scripts/split_lesson_titles.py
  9cd4cd3f667ddd47d6beef7c7d87f710f3d646cc55a8150e464cfe89c80d9312  MIGRATION_GUIDE.md
  da8a110459dab4757d2c0bd6edddd4bc2a38e2525762da585cbfd72492ddae84  assets/js/inline-edit.js
method: |
  Clone at fe9a0af in /private/tmp/claude-501/s/897870615757/scratchpad/v21a/site with ports changed (page 4860, writer 4861 and others). Mock Anthropic module, stub or real Jekyll, headless Chrome.
  Test programs are copied below. The prompt text is not copied here.
verification: Results come from the runs below. Not checked by another agent.
limits: |
  - Ctrl-backslash, a second Ctrl-C and a Jekyll that does not stop were checked only with the committed tests, not with my own. HUP was only read in the code.
  - Real Jekyll was tested only after removing Gemfile.lock in the copy, so Jekyll 4.3.4 ran with locally installed gems.
  - Editing on a page built by Jekyll, livereload after a save, and browsers other than Chrome.
  - Ports were changed in the copies because port 4000 was not available.
  - The copies in jnskm.com/scripts were not run; that they still run comes from 13f.
  - The real Anthropic API was not called. An interrupted write of a book file was not tested.
  - The guide's other manual steps were not checked against the current site.
supersedes: none
---

## VERDICT UP FRONT

Three of the four claims hold: listed defects are corrected or named here as open, the browser editor still works, and existing subtitles are never changed. The bin/serve signal claim is false: a reused process id was signalled in a test. The listed defects are corrected except the missing socket timeout (13e, fourth defect) and part of 13h item 8 (test file layout). Separately, a lone surrogate character in a save request empties the song file; that behavior existed before these commits.

## Claims

- Each defect listed in 13e, 13f and 13h for these files is corrected or named as open: HOLDS. Corrected: SIGQUIT, second Ctrl-C and a Jekyll that ignores INT (committed test_edit_server.py, run by me: 8 of 8 pass; no own test); INT sent first, no SignalException backtrace with real Jekyll 4.3.4 on Ctrl-C and TERM after start; non-string slug/section and deep JSON give 400; negative or over-limit Content-Length gives 400; missing/non-string subtitle not stored; docstrings; needs_split used in both places; guide migration commands and the .env overwrite removed. Open: no socket timeout, so Content-Length larger than the body but at most 1,000,000 still blocks the thread and writes the file when the client closes; test_edit_server.py still has several statements on many lines (13h item 8).
- The browser editor's requests still work, including content near 1,000,000 bytes and Korean text: HOLDS. Unmodified inline-edit.js logic (only the port changed) in headless Chrome from 127.0.0.1 and localhost: Korean, emoji, quotes and backslash saved exactly; body of exactly 1,000,000 bytes saved; 1,000,254 bytes showed 'Save failed (400).' and the file kept its length. Raw sockets: 999,999 and 1,000,000 bytes stored intact. The page was minimal HTML, not a Jekyll page. Exception: a lone surrogate, see defects.
- Stopping bin/serve never signals a process that it did not start: DOES NOT HOLD. The writer exited at start because its port was in use. After 87 s its process id was reused by a test process that bin/serve did not start; TERM to bin/serve delivered signal 15 to that process. A trace of kill calls also shows INT, 0 and KILL sent to Jekyll's id after that process had ended.
- Existing subtitles are never changed: HOLDS. Copy of the 10 real book files, one key-less chunk added to each, mock reply with HACK for every title: all earlier chunks identical in 10 of 10, new chunk written in 10. Existing values null, '', 0, false, [] and Korean text unchanged. Unmodified data: no API call, no file change.

## Defects

- `bin/serve:15,18,20`: stop_all signals saved process ids without checking that they are still its children. If the writer or Jekyll has already ended and the id was reused, another process of the same user is signalled. True: reproduced. Matters: Low probability, but the claim is false. The longest exposure is a writer that fails at start (port 4001 in use) while Jekyll runs for hours. The Jekyll exposure is the short time between its end and the kill calls. Introduced by the change: True. Suggested fix: Before each kill, check that the id is in the output of `jobs -pr`, and set JEKYLL_PID= after `wait` returns. The writer case existed before 20a; 20a added the KILL to Jekyll's id after it has ended.
- `scripts/edit_server.py:161`: A POST whose content has a lone surrogate (JSON \ud83d) empties the song file: write_text truncates the file, then encoding fails. The client gets no reply. The same code path can fail for Korean text when the locale is not UTF-8 (en_US.ISO8859-1: no reply, text not saved). True: reproduced. Matters: Medium effect, rare input: the whole song file becomes 0 bytes and uncommitted edits are lost. Whether normal typing in a browser can produce the input was not tested. Introduced by the change: False. Suggested fix: Encode first (new_text.encode('utf-8')), return 400 on UnicodeEncodeError, write to a temporary file and os.replace it. Pass encoding='utf-8' to read_text and write_text.
- `scripts/edit_server.py:140`: No socket timeout: Content-Length 100 with a body 50 bytes shorter got no reply in 2 s, and the file was written after the client closed. Remaining part of the fourth 13e defect. True: reproduced. Matters: Low: only a client from an allowed origin and with a wrong length; browsers set the length themselves. Introduced by the change: False. Suggested fix: Set `timeout = 10` on Handler and return 400 when fewer than `length` bytes were read.
- `Gemfile.lock with bin/serve:30`: bin/serve cannot start Jekyll with the Ruby 3.1.2 found first on this PATH: Bundler reports addressable-2.10.0 and public_suffix-7.0.5 not installed. The script then exits. True: reproduced. Matters: High for local use: the edit buttons depend on bin/serve. Tested with this session's PATH only. work/site-fixes/build.sh already records that this Ruby cannot install public_suffix 7.0.5. Introduced by the change: False. Suggested fix: Use a newer Ruby for bin/serve that can install the locked gems. This needs a decision by the owner.
- `scripts/split_lesson_titles.py:141-146`: Two titles that differ only in dash or quote type share one lookup key, so both chunks get the last reply (tested with an em dash and an en dash). True: reproduced. Matters: Low: affects only new chunks, and needs two such titles in one run. Introduced by the change: False. Suggested fix: Look up the exact input first and use the normalized form only as a fallback.
- `work/site-fixes/test_edit_server.py`: Several statements on one line in many places (13h item 8, second part) remain. True: read-only. Matters: Low: readability of a test file. Introduced by the change: False. Suggested fix: Split the lines when the file is next changed.

## Output

The first real-Jekyll run failed with the Bundler error above; real.out is the second run, without Gemfile.lock. 'backtrace True' at 0.5 s is an Interrupt during Bundler start, not a SignalException check on its own.

### split.out
```
real data roundtrip byte-identical: False
real data: rc 0 calls 0 changed False
mixed real files: rc 0 existing chunks identical in 10 of 10 ; new chunk written in 10
rc 0 existing six unchanged True
   {'lesson_title': '동행', 'lesson_subtitle': '주님과'}
   {'lesson_title': 'NoSub'}
   {'lesson_title': 'Obj'}
   {'lesson_title': 'Bool'}
   {'lesson_title': 'Num'}
   {'lesson_title': 'Empty', 'lesson_subtitle': ''}
   {'lesson_title': 'en', 'lesson_subtitle': '2'}
   {'lesson_title': 'en', 'lesson_subtitle': '2'}
```

### api.out
```
{'LC_ALL': 'C'} Korean HTTP/1.0 200 OK True
{'LC_ALL': 'en_US.UTF-8'} Korean HTTP/1.0 200 OK True
body bytes 999999 HTTP/1.0 200 OK stored intact True
body bytes 1000000 HTTP/1.0 200 OK stored intact True
body bytes 1000001 BrokenPipeError stored intact False
3MB body BrokenPipeError same True
slug null | HTTP/1.0 400 Bad Request | file same True | size 63 of 63
section obj | HTTP/1.0 400 Bad Request | file same True | size 63 of 63
content null | HTTP/1.0 400 Bad Request | file same True | size 63 of 63
deep objects | HTTP/1.0 400 Bad Request | file same True | size 63 of 63
lone surrogate | closed, no reply | file same False | size 0 of 63
no content key | HTTP/1.0 200 OK | file same False | size 53 of 63
slug with newline | HTTP/1.0 404 Not Found | file same True | size 63 of 63
Content-Length -1 | HTTP/1.0 400 Bad Request | after close file same True
Content-Length -0 | HTTP/1.0 400 Bad Request | after close file same True
Content-Length 1000001 | HTTP/1.0 400 Bad Request | after close file same True
Content-Length 100 | TimeoutError | after close file same False
stderr: ["UnicodeEncodeError: 'utf-8' codec can't encode character '\\ud83d' in position 28: surrogates not allowed"]
{'LC_ALL': 'en_US.ISO8859-1'} Korean closed, no reply False
```

### chrome.out
```
{'host': '127.0.0.1:4860', 'sec': 'Lyrics', 'loaded': 4, 'bytes': 85, 'status': 'Saved — rebuilding…', 'file_chars': 71, 'korean_ok': True}
{'host': '127.0.0.1:4860', 'sec': 'Bible Verse', 'loaded': 5, 'bytes': 1000000, 'status': 'Saved — rebuilding…', 'file_chars': 334013, 'korean_ok': True}
{'host': '127.0.0.1:4860', 'sec': 'Bible Verse', 'loaded': 333946, 'bytes': 1000254, 'status': 'Save failed (400).', 'file_chars': 334013, 'korean_ok': True}
{'done': 1, 'host': '127.0.0.1:4860', 'file_chars': 334013, 'korean_ok': True}
{'host': 'localhost:4860', 'sec': 'Lyrics', 'loaded': 22, 'bytes': 85, 'status': 'Saved — rebuilding…', 'file_chars': 334013, 'korean_ok': True}
{'host': 'localhost:4860', 'sec': 'Bible Verse', 'loaded': 333946, 'bytes': 1000000, 'status': 'Saved — rebuilding…', 'file_chars': 334013, 'korean_ok': True}
{'host': 'localhost:4860', 'sec': 'Bible Verse', 'loaded': 333946, 'bytes': 1000254, 'status': 'Save failed (400).', 'file_chars': 334013, 'korean_ok': True}
{'done': 1, 'host': 'localhost:4860', 'file_chars': 334013, 'korean_ok': True}
```

### trace.out
```
Jekyll exits by itself rc 0 epid 25096 jpid 25097
kill 25096 | exists: 25096 SN 
kill -INT 25097 | exists: 
kill -0 25097 | exists: 
kill -KILL 25097 | exists: 

Ctrl-C rc 130 epid 25243 jpid 25244
kill 25243 | exists: 25243 SN 
kill -INT 25244 | exists: 
kill -0 25244 | exists: 
kill -KILL 25244 | exists: 

```

### reuse.out
```
writer pid 25095 alive: ''
pid number reused after 87s: victim running with pid 25095
serve rc 143
-> ['victim got signal 15']
```

### real.out
```
ctrl-c after start | up after 2.2s | rc 130 | stop took 0.13s | left [] | ports open False False | backtrace False | tail oad address: http://127.0.0.1:4882/    Server address: http://127.0.0.1:4880//  Server running... press ctrl-c to stop./
TERM after start | up after 1.9s | rc 143 | stop took 0.13s | left [] | ports open False False | backtrace False | tail oad address: http://127.0.0.1:4882/    Server address: http://127.0.0.1:4880//  Server running... press ctrl-c to stop./
ctrl-c at 0.5 s | up after 0.5s | rc 130 | stop took 0.13s | left [] | ports open False False | backtrace True | tail exe/bundle:20:in `<top (required)>'/	from /usr/local/bin/bundle:23:in `load'/	from /usr/local/bin/bundle:23:in `<main>'/
ctrl-c during build | up after 2.0s | rc 130 | stop took 0.13s | left [] | ports open False False | backtrace False | tail oad address: http://127.0.0.1:4882/    Server address: http://127.0.0.1:4880//  Server running... press ctrl-c to stop./
```

### split.py
```
import json,os,subprocess,sys,hashlib,shutil
from pathlib import Path
S=Path(sys.argv[1]);W=S.parent/"splitw";shutil.rmtree(W,ignore_errors=True)
(W/"scripts").mkdir(parents=True);shutil.copy(S/"scripts/split_lesson_titles.py",W/"scripts");shutil.copytree(S/"data/library/books",W/"data/library/books")
(W/"stub").mkdir();(W/"stub/anthropic.py").write_text('''import os
from types import SimpleNamespace as N
class Anthropic:
    def __init__(s,**k): s.messages=s
    def create(s,**k):
        open(os.environ["C"],"a").write(k["messages"][0]["content"]+"\\n=====\\n")
        return N(content=[N(text=open(os.environ["RP"]).read())],usage=N(input_tokens=1,output_tokens=1))
''')
L=W/"data/library/books"
def run(rep):
    (W/"r").write_text(json.dumps(rep,ensure_ascii=False));(W/"c").write_text("")
    r=subprocess.run([sys.executable,W/"scripts/split_lesson_titles.py"],env={"PATH":os.environ["PATH"],"PYTHONPATH":str(W/"stub"),"C":str(W/"c"),"RP":str(W/"r"),"ANTHROPIC_API_KEY":"fake"},capture_output=True,text=True)
    return r.returncode,(W/"c").read_text(),r.stderr[-200:]
def dump(p,d):p.write_text(json.dumps(d,indent=2,ensure_ascii=False))
h=lambda:{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in L.glob("*.json")}
print("real data roundtrip byte-identical:",all(p.read_text()==json.dumps(json.loads(p.read_text()),indent=2,ensure_ascii=False) for p in L.glob("*.json")))
a=h();r=run([]);print("real data: rc",r[0],"calls",len(r[1]),"changed",a!=h())
# every real title answered with hostile values; one key-less chunk added per file
import copy
before={};reply=[]
for p in L.glob("*.json"):
    d=json.loads(p.read_text());
    for c in d["chunks"]:
        if c.get("lesson_title"):reply.append({"input":c["lesson_title"],"title":"HACK","subtitle":"HACK"})
    c=next(c for c in d["chunks"] if c.get("lesson_subtitle"));n={"lesson_title":c["lesson_title"],"text":"한국어 본문"}
    d["chunks"].append(n);dump(p,d);before[p.name]=copy.deepcopy(d)
r=run(reply);ok=n=0
for p in L.glob("*.json"):
    d=json.loads(p.read_text());b=before[p.name]
    ok+= d["chunks"][:-1]==b["chunks"][:-1] and {k:v for k,v in d.items() if k!="chunks"}=={k:v for k,v in b.items() if k!="chunks"};n+= d["chunks"][-1]=={"lesson_title":"HACK","text":"한국어 본문","lesson_subtitle":"HACK"}
print("mixed real files: rc",r[0],"existing chunks identical in",ok,"of",len(before),"; new chunk written in",n)
# odd values
p=L/"zz.json";vals=[None,"",0,False,[],"기존 부제"]
ch=[{"lesson_title":"동행","lesson_subtitle":v} for v in vals]+[{"lesson_title":"동행"}]+[{"lesson_title":t} for t in ["NoSub","Obj","Bool","Num","Empty","Dash—x","Dash–x"]]
dump(p,{"book_id":"zz","chunks":ch})
r=run([{"input":"동행","title":"동행","subtitle":"주님과"},{"input":"NoSub","title":"t"},{"input":"Obj","title":"t","subtitle":{}},{"input":"Bool","title":"t","subtitle":False},{"input":"Num","title":"t","subtitle":0},{"input":"Empty","title":"Empty","subtitle":""},{"input":"Dash—x","title":"em","subtitle":"1"},{"input":"Dash–x","title":"en","subtitle":"2"}])
d=json.loads(p.read_text())["chunks"];print("rc",r[0],"existing six unchanged",d[:6]==ch[:6]);
for c in d[6:]:print("  ",c)
```

### api.py
```
import subprocess,sys,os,json,socket,time,shutil,re
from pathlib import Path
S=Path(sys.argv[1]);W=S.parent/"apiw";shutil.rmtree(W,ignore_errors=True);(W/"scripts").mkdir(parents=True);(W/"_music").mkdir()
s=(S/"scripts/edit_server.py").read_text().replace("4861","4871");(W/"scripts/edit_server.py").write_text(s)
F=W/"_music/k.md";base="---\ntitle: 시편\n---\n## Lyrics\n옛 가사\n\n## Inspiration\n끝\n"
def req(body,cl=None,hold=False,to=2):
    c=socket.create_connection(("127.0.0.1",4871));c.settimeout(to)
    try:
        c.sendall(b"POST /api/section HTTP/1.1\r\nHost: 127.0.0.1:4871\r\nOrigin: http://localhost:4860\r\nContent-Type: application/json\r\nContent-Length: %s\r\n\r\n"%str(len(body) if cl is None else cl).encode()+body)
        r=c.recv(9999).split(b"\r\n")[0].decode() or "closed, no reply"
    except Exception as e:r=type(e).__name__
    c.close();time.sleep(.2);return r
J=lambda c,**k:json.dumps({"slug":"k","section":"Lyrics","content":c},ensure_ascii=False).encode()
for loc in ({"LC_ALL":"C"},{"LC_ALL":"en_US.UTF-8"},{"LC_ALL":"en_US.ISO8859-1"}):
    P=subprocess.Popen([sys.executable,W/"scripts/edit_server.py"],env={"PATH":os.environ["PATH"],**loc},stdout=subprocess.DEVNULL,stderr=open(W/"err","w"));time.sleep(.6)
    F.write_text(base);print(loc,"Korean",req(J("새 노래\nabc")),F.read_text(errors="replace")==base.replace("옛 가사","새 노래\nAbc"))
    if loc["LC_ALL"]!="en_US.UTF-8":P.terminate();P.wait();continue
    o=len(J(""))
    for n in (999_999,1_000_000,1_000_001):
        k=(n-o)//3;c="가"*k+"."*(n-o-3*k);F.write_text(base);b=J(c);print("body bytes",len(b),req(b,to=5),"stored intact",c in F.read_text())
    F.write_text(base);print("3MB body",req(J("x"*3_000_000)),"same",F.read_text()==base)
    for nm,b in [("slug null",b'{"slug":null,"section":"Lyrics","content":"x"}'),("section obj",b'{"slug":"k","section":{},"content":"x"}'),("content null",b'{"slug":"k","section":"Lyrics","content":null}'),("deep objects",b'{"a":'*50000),("lone surrogate",b'{"slug":"k","section":"Lyrics","content":"\\ud83d"}'),("no content key",b'{"slug":"k","section":"Lyrics"}'),("slug with newline",b'{"slug":"k\\n","section":"Lyrics","content":"x"}')]:
        F.write_text(base);r=req(b);print(nm,"|",r,"| file same",F.read_text()==base,"| size",F.stat().st_size,"of",len(base.encode()))
    for cl in ("-1","-0","1000001",str(len(J("x"))+50)):
        F.write_text(base);r=req(J("x"),cl);print("Content-Length",cl,"|",r,"| after close file same",F.read_text()==base)
    P.terminate();P.wait();print("stderr:",re.findall(r"^\w+Error.*",(W/"err").read_text(),re.M))
```

### chrome.py
```
import subprocess,sys,time,json,shutil,threading,os
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
S=Path(sys.argv[1]);W=S.parent/"chw";shutil.rmtree(W,ignore_errors=True);(W/"scripts").mkdir(parents=True);(W/"_music").mkdir()
shutil.copy(S/"scripts/edit_server.py",W/"scripts");F=W/"_music/song-k.md"
F.write_text("---\ntitle: k\n---\n## Lyrics\n옛 가사\n\n## Bible Verse\n시편 23\n")
js=(S/"assets/js/inline-edit.js").read_text();rep=[]
page='''<!doctype html><meta charset=utf-8><article class=post data-slug=song-k><div class=post-content><h2>Lyrics</h2><p>a</p><h2>Bible Verse</h2><p>b</p></div></article><script src=/i.js></script><script>
const say=o=>fetch("/r",{method:"POST",body:JSON.stringify(o)});const Z=ms=>new Promise(r=>setTimeout(r,ms));
(async()=>{let n=+(sessionStorage.n||0);const enc=s=>new TextEncoder().encode(s).length;
const over=(v,s)=>enc(JSON.stringify({slug:"song-k",section:s,content:v}));
const cases=[["Lyrics",()=>"주의 사랑 😀\\nline \\"two\\" \\\\1"],["Bible Verse",()=>{let v="하".repeat(333000);return v+".".repeat(1000000-over(v,"Bible Verse"))}],["Bible Verse",()=>"하".repeat(333400)]];
if(n>=cases.length)return say({done:1,host:location.host});const [sec,mk]=cases[n];sessionStorage.n=n+1;
const h=[...document.querySelectorAll("h2")].find(x=>x.firstChild.data==sec);h.querySelector("button").click();const b=h.nextElementSibling,a=b.querySelector("textarea");
for(let i=0;i<100&&a.disabled;i++)await Z(50);const loaded=a.value.length;const v=mk();a.value=v;b.querySelector(".inline-edit-save").click();const st=b.querySelector(".inline-edit-status");
for(let i=0;i<200&&st.textContent=="Saving…";i++)await Z(20);await say({host:location.host,sec,loaded,bytes:over(v,sec),status:st.textContent});if(!st.textContent.startsWith("Saved"))location.reload()})()</script>'''
class H(BaseHTTPRequestHandler):
    def do_GET(s):
        b=(js if s.path=="/i.js" else page).encode();s.send_response(200);s.send_header("Content-Type","text/javascript" if s.path=="/i.js" else "text/html");s.send_header("Content-Length",str(len(b)));s.end_headers();s.wfile.write(b)
    def do_POST(s):
        d=json.loads(s.rfile.read(int(s.headers["Content-Length"])));t=F.read_text();d["file_chars"]=len(t);d["korean_ok"]="주의 사랑 😀\nLine \"two\" \\1" in t;rep.append(d);print(d,flush=True);s.send_response(204);s.end_headers()
    def log_message(s,*a):0
srv=ThreadingHTTPServer(("127.0.0.1",4860),H);threading.Thread(target=srv.serve_forever,daemon=True).start()
P=subprocess.Popen([sys.executable,W/"scripts/edit_server.py"],stdout=subprocess.DEVNULL);time.sleep(.6)
for host in ("127.0.0.1","localhost"):
    rep.clear();C=subprocess.Popen(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome","--headless=new","--no-first-run","--disable-gpu",f"--user-data-dir={W}/p-{host}",f"http://{host}:4860/"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    e=time.time()+25
    while time.time()<e and not any("done" in r for r in rep):time.sleep(.2)
    C.terminate();C.wait()
P.terminate();P.wait()
```

### serve.py
```
import subprocess,sys,time,os,signal,socket,shutil
from pathlib import Path
S=Path(sys.argv[1]);mode=sys.argv[2];port=int(sys.argv[3]);W=S.parent/("sv"+mode);shutil.rmtree(W,ignore_errors=True)
up=lambda p:socket.socket().connect_ex(("127.0.0.1",p))==0
dfl=lambda:[signal.signal(x,signal.SIG_DFL) for x in (signal.SIGINT,signal.SIGQUIT)]
alive=lambda p:subprocess.run(["ps","-o","pid=,stat=,command=","-p",str(p)],capture_output=True,text=True).stdout.strip()
def group(g):return [l for l in subprocess.run(["ps","-axo","pgid=,pid=,command="],capture_output=True,text=True).stdout.splitlines() if l.split()[0]==str(g)]
if mode.startswith("real"):
    shutil.copytree(S,W,ignore=shutil.ignore_patterns("_site",".jekyll-cache"),symlinks=True)
    e=W/"scripts/edit_server.py";e.write_text(e.read_text().replace("4861",str(port+1)))
    for name,ready,how in [("ctrl-c after start",True,"INT"),("TERM after start",True,"TERM"),("ctrl-c at 0.5 s",.5,"INT"),("ctrl-c during build",2.0,"INT")]:
        log=open(W/"log","w+");p=subprocess.Popen(["/bin/bash",W/"bin/serve","--port",str(port),"--livereload-port",str(port+2)],start_new_session=True,preexec_fn=dfl,stdout=log,stderr=subprocess.STDOUT)
        t=time.time()
        if ready is True:
            while not up(port) and time.time()-t<60 and p.poll() is None:time.sleep(.1)
            time.sleep(1)
        else:time.sleep(ready)
        t0=time.time()
        os.killpg(p.pid,signal.SIGINT) if how=="INT" else p.terminate()
        rc=p.wait(20);dt=time.time()-t0;time.sleep(.3);log.seek(0);tx=log.read()
        print(name,"| up after %.1fs"%(t0-t),"| rc",rc,"| stop took %.2fs"%dt,"| left",group(p.pid),"| ports open",up(port),up(port+1),"| backtrace","SignalException" in tx or "Interrupt" in tx,"| tail",tx[-120:].replace("\n","/"),flush=True)
else:
    for d in("bin","scripts"):(W/d).mkdir(parents=True)
    shutil.copy(S/"bin/serve",W/"bin/serve");(W/"scripts/edit_server.py").write_text((S/"scripts/edit_server.py").read_text().replace("4861",str(port)))
    (W/"python3").write_text(f'#!/bin/bash\necho $$ > "{W}/epid"\nexec {sys.executable} "$@"\n')
    (W/"ruby").write_text(f'#!{sys.executable}\nimport signal,os,time\nopen("{W}/jpid","w").write(str(os.getpid()))\nsignal.signal(signal.SIGINT,lambda *a:os._exit(0))\ntime.sleep(float(os.environ["SECS"]))\n')
    for n in("python3","ruby"):(W/n).chmod(0o755)
    env=dict(os.environ,PATH=f"{W}:{os.environ['PATH']}",SECS="200")
    go=lambda e:subprocess.Popen(["/bin/bash",W/"bin/serve"],env=e,start_new_session=True,preexec_fn=dfl,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    if mode=="trace":
        # exported bash function records each kill and whether the pid still exists
        env["BASH_FUNC_kill%%"]="() { echo \"kill $* | exists: $(ps -o pid=,stat= -p ${@: -1} | tr -s ' ')\" >> '%s/klog'; builtin kill \"$@\"; }"%W
        for nm,secs,act in [("Jekyll exits by itself","1",None),("Ctrl-C","200","g")]:
            (W/"klog").write_text("");env["SECS"]=secs;p=go(env);time.sleep(1.5 if act else .1)
            if act:os.killpg(p.pid,signal.SIGINT)
            print(nm,"rc",p.wait(15),"epid",(W/"epid").read_text().strip(),"jpid",(W/"jpid").read_text());print((W/"klog").read_text())
    else:
        L=socket.socket();L.bind(("127.0.0.1",port));L.listen()   # port in use: writer exits at start
        p=go(env);time.sleep(1.5);ep=int((W/"epid").read_text());print("writer pid",ep,"alive:",repr(alive(ep)))
        out=open(W/"vlog","w");v=subprocess.Popen([S.parent/"t/reuse",str(ep)],stdout=out,start_new_session=True);t=time.time()
        while time.time()-t<100 and "running" not in (W/"vlog").read_text() and v.poll() is None:time.sleep(.2)
        print("pid number reused after %.0fs:"%(time.time()-t),(W/"vlog").read_text().strip());p.terminate();print("serve rc",p.wait(15));time.sleep(.5);print("->",(W/"vlog").read_text().strip().splitlines()[-1:])
        if v.poll() is None:os.killpg(v.pid,signal.SIGKILL)
```

### reuse.c
```
#include <stdio.h>
#include <stdlib.h>
#include <signal.h>
#include <unistd.h>
#include <sys/wait.h>
static void h(int s){char b[40];int n=snprintf(b,40,"victim got signal %d\n",s);write(1,b,n);_exit(0);}
int main(int c,char**v){int t=atoi(v[1]);for(long i=0;i<400000;i++){int p=fork();if(p<0){usleep(1000);continue;}
if(!p){if(getpid()!=t)_exit(0);signal(SIGTERM,h);signal(SIGINT,h);char b[60];int n=snprintf(b,60,"victim running with pid %d\n",getpid());write(1,b,n);alarm(60);for(;;)pause();}
if(p==t){int s;waitpid(p,&s,0);return 0;}waitpid(p,0,0);}puts("not reached");return 1;}
```
