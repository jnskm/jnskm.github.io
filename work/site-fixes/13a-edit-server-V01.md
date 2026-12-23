---
task: site-fixes
chunk: 13a edit-server
version: V01
description: Request checks in the local edit writer and process cleanup in bin/serve (HE-7)
status: done
created: 2026-12-23 11:35:49 PST
started: 2026-12-23 11:35:49 PST
finished: 2026-12-23 11:39:07 PST
produced_by: workflow subagent, claude-sonnet-5-6, tools Bash; session, run and agent IDs not available
inputs: |
  commit 0a7ea62 (scripts/edit_server.py and bin/serve unchanged from cca2280)
  a7cbc88b5eacdd9800be354780e668a20616c6cfa4820eaff9e48ad6dda7d603  scripts/edit_server.py
  171b6ff6dc5b749fb55464eb511246230f998ca367d9fb748316bc01b1ae555f  bin/serve
  784f934f3aa049b952f28d921d2c95029e08ad108dd576b19fa98334f2941ef8  work/site-fixes/13-contracts-V01.md
method: Read contract and scripts, patch, test the new and cca2280 copies in temp folders with a fake ruby, then run real Jekyll in a clone on ports 4600/4601.
verification: The implementer's own runs below. Not independently verified.
limits: |
  inline-edit.js was not run in a browser; its request shape (lines 17, 79, 98-100) was reproduced with http.client.
  Real Jekyll was run only in a clone with a re-resolved Gemfile.lock; Ctrl-C was sent as SIGINT to the process group, not typed in a terminal.
  Stopping bin/serve now prints a Jekyll SignalException (SIGTERM) block.
  bin/serve with the committed Gemfile.lock fails on this Mac: public_suffix-7.0.5 is not installed (not changed; outside scope).
  Not handled, not in the contract: non-string slug or section values and a negative Content-Length.
supersedes: none
---

## VERDICT UP FRONT

Contract items 1-5 are met in the runs below. 5 tests pass on the changed files; on cca2280 the same file reports failures=9, errors=1. On cca2280 the writer kept running after Ctrl-C, TERM and normal exit.

## Run on changed files: `python3 work/site-fixes/test_edit_server.py`

```
.....
----------------------------------------------------------------------
Ran 5 tests in 2.196s

OK
```

## Run on cca2280: `ROOT=/private/tmp/claude-501/s/897870615757/scratchpad/13a-old python3 work/site-fixes/test_edit_server.py` (copies from `git show cca2280:<path>`)

```
AttributeError: 'list' object has no attribute 'get'
ERROR: test_rejected (__main__.T.test_rejected) (body='[1]')
FAIL: test_ctrl_c (__main__.T.test_ctrl_c)
AssertionError: False is not true
FAIL: test_normal_exit (__main__.T.test_normal_exit)
AssertionError: False is not true
FAIL: test_rejected (__main__.T.test_rejected) (Origin=None)
AssertionError: Tuples differ: (200, '## Lyrics\nNew\n\n') != (403, '## Lyrics\nold\n')
FAIL: test_rejected (__main__.T.test_rejected) (Origin='http://evil.example')
AssertionError: Tuples differ: (200, '## Lyrics\nNew\n\n') != (403, '## Lyrics\nold\n')
FAIL: test_rejected (__main__.T.test_rejected) (Host='evil.example:57563')
AssertionError: Tuples differ: (200, '## Lyrics\nNew\n\n') != (403, '## Lyrics\nold\n')
FAIL: test_rejected (__main__.T.test_rejected) (method='GET', Host='evil.example:57563')
AssertionError: Tuples differ: (200, '## Lyrics\nNew\n\n') != (403, '## Lyrics\nold\n')
FAIL: test_rejected (__main__.T.test_rejected) (Content-Type='text/plain')
AssertionError: Tuples differ: (200, '## Lyrics\nNew\n\n') != (415, '## Lyrics\nold\n')
FAIL: test_rejected (__main__.T.test_rejected) (Content-Type=None)
AssertionError: Tuples differ: (200, '## Lyrics\nNew\n\n') != (415, '## Lyrics\nold\n')
FAIL: test_term (__main__.T.test_term)
AssertionError: False is not true
Ran 5 tests in 17.164s
FAILED (failures=9, errors=1)
```

## Real Jekyll in a clone (`python3 /private/tmp/claude-501/s/897870615757/scratchpad/13a-real.py`)

```
Writing lockfile to /private/tmp/claude-501/s/897870615757/scratchpad/13a-clone/Gemfile.lock
Resolving dependencies...
ctrl-c alive True
ctrl-c before: jekyll True writer True
ctrl-c after: exit 130 jekyll False writer False
group members left: []
term alive True
term before: jekyll True writer True
term after: exit 143 jekyll False writer False
group members left: []
```

The first attempts failed before Jekyll started: `Could not find public_suffix-7.0.5 in locally installed gems (Bundler::GemNotFound)`. The run above used `bundle lock --local` in the clone.

## git diff --stat and diff

```
 bin/serve              | 10 ++++++++--
 scripts/edit_server.py | 11 +++++++++++
 2 files changed, 19 insertions(+), 2 deletions(-)
      50 work/site-fixes/test_edit_server.py
```

```diff
diff --git a/bin/serve b/bin/serve
index 46abebd..56b515f 100755
--- a/bin/serve
+++ b/bin/serve
@@ -9,6 +9,12 @@ cd "$(dirname "$0")/.."
 # pages by writing _music/*.md). Stops automatically when this script exits.
 python3 scripts/edit_server.py &
 EDIT_PID=$!
-trap 'kill "$EDIT_PID" 2>/dev/null || true' EXIT
+JEKYLL_PID=
+trap 'kill "$EDIT_PID" $JEKYLL_PID 2>/dev/null || true; wait' EXIT
+trap 'exit 130' INT
+trap 'exit 143' TERM HUP
 
-exec ruby -S bundle exec jekyll serve --host 127.0.0.1 --port 4000 --watch --livereload "$@"
+# Not exec: exec discards the traps, which left the writer running.
+ruby -S bundle exec jekyll serve --host 127.0.0.1 --port 4000 --watch --livereload "$@" &
+JEKYLL_PID=$!
+wait "$JEKYLL_PID"
diff --git a/scripts/edit_server.py b/scripts/edit_server.py
index 3e334a4..f6e2a9b 100644
--- a/scripts/edit_server.py
+++ b/scripts/edit_server.py
@@ -96,12 +96,17 @@ class Handler(BaseHTTPRequestHandler):
         self.end_headers()
         self.wfile.write(body)
 
+    def _bad_host(self) -> bool:  # DNS rebinding sends another Host name
+        return self.headers.get("Host") not in {f"127.0.0.1:{PORT}", f"localhost:{PORT}"}
+
     def do_OPTIONS(self):
         self.send_response(204)
         self._cors()
         self.end_headers()
 
     def do_GET(self):
+        if self._bad_host():
+            return self._json(403, {"error": "forbidden"})
         parsed = urlparse(self.path)
         if parsed.path != "/api/section":
             return self._json(404, {"error": "not found"})
@@ -119,6 +124,10 @@ class Handler(BaseHTTPRequestHandler):
         self._json(200, {"content": content})
 
     def do_POST(self):
+        if self._bad_host() or self.headers.get("Origin") not in ALLOWED_ORIGINS:
+            return self._json(403, {"error": "forbidden"})
+        if self.headers.get_content_type() != "application/json":
+            return self._json(415, {"error": "Content-Type must be application/json"})
         if urlparse(self.path).path != "/api/section":
             return self._json(404, {"error": "not found"})
         try:
@@ -126,6 +135,8 @@ class Handler(BaseHTTPRequestHandler):
             data = json.loads(self.rfile.read(length).decode("utf-8"))
         except (ValueError, json.JSONDecodeError):
             return self._json(400, {"error": "bad JSON"})
+        if not isinstance(data, dict):
+            return self._json(400, {"error": "JSON body must be an object"})
         slug = data.get("slug", "")
         section = data.get("section", "")
         content = data.get("content", "")
```

The test file is new (untracked):

```python
"""Contract 13a. Runs copies in a temp folder. ROOT = tree with the scripts under test."""
import http.client, json, os, shutil, signal, socket, subprocess, tempfile, time, unittest; from pathlib import Path
ROOT = Path(os.environ.get("ROOT", Path(__file__).parents[2]))
class T(unittest.TestCase):
    def setUp(self):
        with socket.socket() as s: s.bind(("127.0.0.1", 0)); self.port = s.getsockname()[1]
        d = self.d = Path(tempfile.mkdtemp()); self.addCleanup(shutil.rmtree, d)
        for n in ("scripts", "bin", "_music"): (d / n).mkdir()
        src = (ROOT / "scripts/edit_server.py").read_text().replace("4001", str(self.port))
        (d / "scripts/edit_server.py").write_text(src); shutil.copy(ROOT / "bin/serve", d / "bin/serve")
        self.song = d / "_music/a.md"; self.song.write_text("## Lyrics\nold\n")
        (d / "ruby").write_text(f'#!/bin/sh\necho $$ > "{d}/jpid"\nexec sleep "$SECS"\n'); (d / "ruby").chmod(0o755)
    def start(self, secs="20"):
        env = dict(os.environ, PATH=f"{self.d}:{os.environ['PATH']}", SECS=secs)
        self.p = subprocess.Popen(["/bin/bash", str(self.d / "bin/serve")], env=env, start_new_session=True,
            stdout=subprocess.DEVNULL, preexec_fn=lambda: signal.signal(signal.SIGINT, signal.SIG_DFL))
        self.addCleanup(self.kill)
        self.wait(lambda: self.listening() and (self.d / "jpid").exists())
    def kill(self): subprocess.run(["pkill", "-9", "-g", str(self.p.pid)]); self.p.wait()
    def listening(self):
        with socket.socket() as s: return s.connect_ex(("127.0.0.1", self.port)) == 0
    def wait(self, cond):
        end = time.time() + 5
        while not cond() and time.time() < end: time.sleep(0.05)
        self.assertTrue(cond())
    def req(self, method="POST", body=None, **h):
        c = http.client.HTTPConnection("127.0.0.1", self.port, timeout=5); head = {"Origin": "http://127.0.0.1:4000", "Content-Type": "application/json", **h}
        body = body or json.dumps({"slug": "a", "section": "Lyrics", "content": "new"})
        c.request(method, "/api/section?slug=a&section=Lyrics", body if method == "POST" else None, {k: v for k, v in head.items() if v})
        return c.getresponse().status
    def test_rejected(self):
        self.start(); evil = f"evil.example:{self.port}"
        for want, kw in [(403, {"Origin": None}), (403, {"Origin": "http://evil.example"}), (403, {"Host": evil}),
                         (403, {"method": "GET", "Host": evil}), (415, {"Content-Type": "text/plain"}),
                         (415, {"Content-Type": None}), (400, {"body": "[1]"})]:
            with self.subTest(**kw):
                self.assertEqual((self.req(**kw), self.song.read_text()), (want, "## Lyrics\nold\n"))
    def test_allowed(self):
        self.start()
        for name in ("127.0.0.1", "localhost"):
            h = {"Origin": f"http://{name}:4000", "Host": f"{name}:{self.port}"}
            self.assertEqual((self.req("GET", **h), self.req(**h)), (200, 200))
        self.assertIn("New", self.song.read_text())
    def stopped(self, secs, stop):
        self.start(secs); stop(); self.p.wait(5); jpid = (self.d / "jpid").read_text().strip()
        self.wait(lambda: not self.listening() and subprocess.run(["ps", "-p", jpid], capture_output=True).returncode)
    def test_ctrl_c(self): self.stopped("20", lambda: os.killpg(self.p.pid, signal.SIGINT))
    def test_term(self): self.stopped("20", lambda: self.p.terminate())
    def test_normal_exit(self): self.stopped("1", lambda: None)
unittest.main()
```
