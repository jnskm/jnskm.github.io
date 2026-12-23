---
task: site-fixes
chunk: 13e verify-edit-server
version: V01
description: Independent check of the contract 13a changes to scripts/edit_server.py and bin/serve
status: done
created: 2026-12-23 11:39:30 PST
started: 2026-12-23 11:39:30 PST
finished: 2026-12-23 11:49:37 PST
produced_by: workflow subagent adversary-operational, claude-opus-5-6; tools Bash; session, run and agent IDs not available
inputs: |
  Working tree, uncommitted, compared with commit cca2280:
  191ef6eb4c0583822faf7cd8afaaa067322d41b1fb8879f25dceed1d17f624d2  scripts/edit_server.py
  ece643d75113fce89beb4d5f1a0d3c180d69b823ac1b8766e660e55f1c979c64  bin/serve
  784f934f3aa049b952f28d921d2c95029e08ad108dd576b19fa98334f2941ef8  work/site-fixes/13-contracts-V01.md (commit 0a7ea62)
method: |
  Copies of the changed and cca2280 files in /private/tmp/claude-501/s/897870615757/scratchpad/v13e/ with ports changed (new 4710/4711, old 4720/4721).
  http_t.py: raw-socket requests. chrome.mjs: headless Chrome through the DevTools protocol. serve3.py: bin/serve in a pty.
  The prompt text is not copied here.
verification: The same tests ran on the cca2280 copies as a control. Not checked by another agent.
limits: |
  See "Not checked". Ran longer than the 5-minute limit because the test harness needed three corrections.
supersedes: none
---

## VERDICT UP FRONT

Contract items 1-5 hold, with item 5 limited to the exits it names. Two low-severity bin/serve cases outside the contract leave processes: Ctrl-backslash, and a second Ctrl-C while Jekyll is still stopping. Real Jekyll was not run by this verifier.

## Contract items

- 1. POST with missing or disallowed Origin gets 403 and changes no file: HOLDS. Raw sockets: missing, null, empty and 7 other origin variants all 403, file same. Headless Chrome 159: fetch, no-cors, beacon and sandboxed iframe from evil.test and from 127.0.0.1 on another port changed no file; the cca2280 control was changed by the text/plain, no-cors, beacon and iframe requests.
- 2. GET or POST with another Host gets 403: HOLDS. 8 Host variants and no Host: 403 for GET and POST. Chrome page at http://rebind.test:4711 mapped to 127.0.0.1: GET and POST 403; the cca2280 control returned the section and wrote the file.
- 3. Non-JSON media type gets 415; non-object JSON gets 400: HOLDS. 9 non-JSON types, including missing, empty and 'text/plain; application/json': 415. Bodies [], null, a string, a number: 400. application/json with charset or in upper case: 200.
- 4. inline-edit.js requests from 127.0.0.1:4000 and localhost:4000 still work: HOLDS. The real inline-edit.js in headless Chrome, on ports 4710/4711: Edit loaded and Save wrote Bible Verse and Lyrics from both host names. The page was a minimal HTML page, not a Jekyll page.
- 5. Neither writer nor Jekyll remains after Ctrl-C, TERM or normal exit: HOLDS. bin/serve started from interactive zsh in a pty, with a stub ruby: typed Ctrl-C rc 130, TERM rc 143, HUP rc 143, exit 0, exit 7: 0 processes remained. cca2280 left the writer in every one of those cases except TERM to the whole group. A second Ctrl-C during a slow stop is reported as a defect.

## Defects

- `bin/serve:13-15`: Ctrl-backslash (SIGQUIT) ends the script and leaves both the writer and the Jekyll stub running. True: reproduced. Matters: Low. It is an unusual way to stop the server and is not named in the contract. The next start then finds the ports in use. Introduced by the change: True. Evidence: new: rc=131, remaining 2, writer port open. cca2280: rc=131, only the writer remained. Background children of a non-interactive bash ignore SIGQUIT. Suggested fix: Add: trap 'exit 131' QUIT. The leftover writer existed before; the leftover Jekyll is new.
- `bin/serve:13`: A second Ctrl-C while Jekyll is still stopping interrupts the wait in the EXIT trap; the script returns before Jekyll has ended. True: reproduced. Matters: Low. TERM was already sent, so a process that honors TERM ends by itself. One that never ends would remain. Introduced by the change: True. Evidence: Stub needing 1 s to stop, second Ctrl-C after 0.3 s: rc=130, stub still running 0.4 s later. Whether real Jekyll stops slowly enough to show this was not tested. Suggested fix: Ignore INT and TERM at the start of the EXIT trap (trap '' INT TERM), with a time limit followed by KILL.
- `bin/serve:13`: Stopping with Ctrl-C prints a Jekyll SignalException (SIGTERM) backtrace. True: read-only. Matters: Low. Output only; it can look like a crash. Introduced by the change: True. Evidence: Seen in the implementer's real-Jekyll logs 13a-ctrl-c.log and 13a-term.log. Jekyll serve.rb traps INT for a normal shutdown and does not trap TERM there. Suggested fix: Send INT to Jekyll first and TERM only if it is still running after a short time.
- `scripts/edit_server.py:134-150`: From an allowed origin, a non-string slug or section, or deeply nested JSON, raises an exception and closes the connection with no reply. Content-Length -1 or larger than the body blocks the thread until the client closes, then writes the file if the JSON is valid. True: reproduced. Matters: Low. Requests with a disallowed Origin or Host are rejected before the body is read (length -1 with an evil origin: 403). Introduced by the change: False. Evidence: TypeError and RecursionError in stderr, no response; same on cca2280. Suggested fix: Return 400 unless slug and section are strings and 0 <= length <= a set limit; add a socket timeout.

## Not checked

- Real Jekyll start and stop; only the implementer's logs were read.
- Closing the terminal window: my test was invalid because closing the pty blocked until the stub ended by itself. HUP sent to the script was tested.
- Editing on a page built by Jekyll, and livereload after a save.
- Browsers other than Chrome 159. The rebinding check ran with Chrome's local-network-access checks disabled, because those checks blocked the cca2280 control too; name resolution was simulated with host-resolver-rules.
- bash versions other than /bin/bash; no other bash was found on PATH.
- Whether the background Jekyll's changed stdin affects interactive debugging.

## Discarded runs

- First chrome.mjs run: rebinding also failed on cca2280 (Chrome local-network checks), so it proved nothing.
- Second chrome.mjs run: shared port 4711 with a parallel bin/serve test.
- serve_t.py runs: the pty was not read, then bin/serve was the session leader, whose exit ended leftover processes. serve3.py replaced it. Its two 'terminal closed' rows are invalid.

## Output: python3 http_t.py

```
new | valid 127                                   | 200 OK | FILE CHANGED | ACAO=True
new | valid localhost                             | 200 OK | FILE CHANGED | ACAO=True
new | valid json;charset                          | 200 OK | FILE CHANGED | ACAO=True
new | origin 'null'                               | 403 Forbidden | file same | ACAO=False
new | origin ''                                   | 403 Forbidden | file same | ACAO=False
new | origin 'https://127.0.0.1:4710'             | 403 Forbidden | file same | ACAO=False
new | origin 'http://127.0.0.1:4710.evil.test'    | 403 Forbidden | file same | ACAO=False
new | origin 'http://127.0.0.1:4710/'             | 403 Forbidden | file same | ACAO=False
new | origin 'http://127.0.0.1:4711'              | 403 Forbidden | file same | ACAO=False
new | origin 'http://127.0.0.1'                   | 403 Forbidden | file same | ACAO=False
new | origin 'http://LOCALHOST:4710'              | 403 Forbidden | file same | ACAO=False
new | origin 'https://jnskm.com'                  | 403 Forbidden | file same | ACAO=False
new | origin missing                              | 403 Forbidden | file same | ACAO=False
new | origin missing text/plain                   | 403 Forbidden | file same | ACAO=False
new | two origins evil,good                       | 403 Forbidden | file same | ACAO=False
new | two origins good,evil                       | 200 OK | FILE CHANGED | ACAO=True
new | rebind host+origin                          | 403 Forbidden | file same | ACAO=False
new | POST host 'r.test:4711'                     | 403 Forbidden | file same | ACAO=True
new | GET host 'r.test:4711'                      | 403 Forbidden | file same | ACAO=False
new | POST host '127.0.0.1'                       | 403 Forbidden | file same | ACAO=True
new | GET host '127.0.0.1'                        | 403 Forbidden | file same | ACAO=False
new | POST host '127.0.0.1:4710'                  | 403 Forbidden | file same | ACAO=True
new | GET host '127.0.0.1:4710'                   | 403 Forbidden | file same | ACAO=False
new | POST host 'localhost.:4711'                 | 403 Forbidden | file same | ACAO=True
new | GET host 'localhost.:4711'                  | 403 Forbidden | file same | ACAO=False
new | POST host '[::1]:4711'                      | 403 Forbidden | file same | ACAO=True
new | GET host '[::1]:4711'                       | 403 Forbidden | file same | ACAO=False
new | POST host '0.0.0.0:4711'                    | 403 Forbidden | file same | ACAO=True
new | GET host '0.0.0.0:4711'                     | 403 Forbidden | file same | ACAO=False
new | POST host '127.0.0.1:4711@r.test'           | 403 Forbidden | file same | ACAO=True
new | GET host '127.0.0.1:4711@r.test'            | 403 Forbidden | file same | ACAO=False
new | POST host ''                                | 403 Forbidden | file same | ACAO=True
new | GET host ''                                 | 403 Forbidden | file same | ACAO=False
new | POST no host                                | 403 Forbidden | file same | ACAO=True
new | GET no host                                 | 403 Forbidden | file same | ACAO=True
new | GET absolute-URI evil, good Host            | 200 OK | file same | ACAO=False
new | GET evil origin                             | 200 OK | file same | ACAO=False
new | ctype 'text/plain'                          | 415 Unsupported Media Type | file same | ACAO=True
new | ctype 'text/plain; application/json'        | 415 Unsupported Media Type | file same | ACAO=True
new | ctype 'text/plain;charset=application/json' | 415 Unsupported Media Type | file same | ACAO=True
new | ctype 'application/x-www-form-urlencoded'   | 415 Unsupported Media Type | file same | ACAO=True
new | ctype 'multipart/form-data; boundary=x'     | 415 Unsupported Media Type | file same | ACAO=True
new | ctype None                                  | 415 Unsupported Media Type | file same | ACAO=True
new | ctype ''                                    | 415 Unsupported Media Type | file same | ACAO=True
new | ctype 'garbage'                             | 415 Unsupported Media Type | file same | ACAO=True
new | ctype 'application/jsonp'                   | 415 Unsupported Media Type | file same | ACAO=True
new | ctype 'APPLICATION/JSON'                    | 200 OK | FILE CHANGED | ACAO=True
new | body b'[]'                                  | 400 Bad Request | file same | ACAO=True
new | body b'null'                                | 400 Bad Request | file same | ACAO=True
new | body b'"x"'                                 | 400 Bad Request | file same | ACAO=True
new | body b'3'                                   | 400 Bad Request | file same | ACAO=True
new | body b'{'                                   | 400 Bad Request | file same | ACAO=True
new | body b'\xff\xfe'                            | 400 Bad Request | file same | ACAO=True
new | body b''                                    | 400 Bad Request | file same | ACAO=True
new | body b'{"slug":["a"],"section":"Lyrics","content":"x"}'| no response | file same | ACAO=False
new | body b'{"slug":5,"section":"Lyrics","content":"x"}'| no response | file same | ACAO=False
new | body b'{"slug":"Test-Song","section":["Lyrics"],"content"'| no response | file same | ACAO=False
new | body b'{"slug":"Test-Song","section":"Lyrics","content":5'| 400 Bad Request | file same | ACAO=True
new | body b'{"slug":"../README","section":"Lyrics","content":"'| 404 Not Found | file same | ACAO=True
new | body b'[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[['| no response | file same | ACAO=False
new | length 'abc'                                | 400 Bad Request | file same | ACAO=True
new | length '-1'                                 | no response (no close, 1.5s timeout) | FILE CHANGED | ACAO=False
new | length '-5'                                 | 400 Bad Request | file same | ACAO=True
new | length '1e3'                                | 400 Bad Request | file same | ACAO=True
new | length ''                                   | 400 Bad Request | file same | ACAO=True
new | length None                                 | 400 Bad Request | file same | ACAO=True
new | length '5'                                  | 400 Bad Request | file same | ACAO=True
new | length '99999999'                           | no response (no close, 1.5s timeout) | FILE CHANGED | ACAO=False
new | length ' 10'                                | 400 Bad Request | file same | ACAO=True
new | length '+20'                                | 400 Bad Request | file same | ACAO=True
new | length -1 + half close                      | 200 OK | FILE CHANGED | ACAO=True
new | length -1 evil origin                       | 403 Forbidden | file same | ACAO=False
new | length big half close                       | 200 OK | FILE CHANGED | ACAO=True
new | chunked no length                           | 400 Bad Request | file same | ACAO=True
new | OPTIONS evil                                | 204 No Content | file same | ACAO=False
new | PUT                                         | 501 Unsupported method ('PUT') | file same | ACAO=False
new | HEAD                                        | 501 Unsupported method ('HEAD') | file same | ACAO=False
new | POST good, wrong path                       | 404 Not Found | file same | ACAO=True
new stderr exceptions: Counter({"TypeError: expected string or bytes-like object, got 'list'": 1, "TypeError: expected string or bytes-like object, got 'int'": 1, "TypeError: unhashable type: 'list'": 1, 'RecursionError: maximum recursion depth exceeded while decoding a JSON array from a unicode string': 1})
old | valid 127                                   | 200 OK | FILE CHANGED | ACAO=True
old | valid localhost                             | 200 OK | FILE CHANGED | ACAO=True
old | valid json;charset                          | 200 OK | FILE CHANGED | ACAO=True
old | origin 'null'                               | 200 OK | FILE CHANGED | ACAO=False
old | origin ''                                   | 200 OK | FILE CHANGED | ACAO=False
old | origin 'https://127.0.0.1:4720'             | 200 OK | FILE CHANGED | ACAO=False
old | origin 'http://127.0.0.1:4720.evil.test'    | 200 OK | FILE CHANGED | ACAO=False
old | origin 'http://127.0.0.1:4720/'             | 200 OK | FILE CHANGED | ACAO=False
old | origin 'http://127.0.0.1:4721'              | 200 OK | FILE CHANGED | ACAO=False
old | origin 'http://127.0.0.1'                   | 200 OK | FILE CHANGED | ACAO=False
old | origin 'http://LOCALHOST:4720'              | 200 OK | FILE CHANGED | ACAO=False
old | origin 'https://jnskm.com'                  | 200 OK | FILE CHANGED | ACAO=False
old | origin missing                              | 200 OK | FILE CHANGED | ACAO=False
old | origin missing text/plain                   | 200 OK | FILE CHANGED | ACAO=False
old | two origins evil,good                       | 200 OK | FILE CHANGED | ACAO=False
old | two origins good,evil                       | 200 OK | FILE CHANGED | ACAO=True
old | rebind host+origin                          | 200 OK | FILE CHANGED | ACAO=False
old | POST host 'r.test:4721'                     | 200 OK | FILE CHANGED | ACAO=True
old | GET host 'r.test:4721'                      | 200 OK | file same | ACAO=False
old | POST host '127.0.0.1'                       | 200 OK | FILE CHANGED | ACAO=True
old | GET host '127.0.0.1'                        | 200 OK | file same | ACAO=False
old | POST host '127.0.0.1:4720'                  | 200 OK | FILE CHANGED | ACAO=True
old | GET host '127.0.0.1:4720'                   | 200 OK | file same | ACAO=False
old | POST host 'localhost.:4721'                 | 200 OK | FILE CHANGED | ACAO=True
old | GET host 'localhost.:4721'                  | 200 OK | file same | ACAO=False
old | POST host '[::1]:4721'                      | 200 OK | FILE CHANGED | ACAO=True
old | GET host '[::1]:4721'                       | 200 OK | file same | ACAO=False
old | POST host '0.0.0.0:4721'                    | 200 OK | FILE CHANGED | ACAO=True
old | GET host '0.0.0.0:4721'                     | 200 OK | file same | ACAO=False
old | POST host '127.0.0.1:4721@r.test'           | 200 OK | FILE CHANGED | ACAO=True
old | GET host '127.0.0.1:4721@r.test'            | 200 OK | file same | ACAO=False
old | POST host ''                                | 200 OK | FILE CHANGED | ACAO=True
old | GET host ''                                 | 200 OK | file same | ACAO=False
old | POST no host                                | 200 OK | FILE CHANGED | ACAO=True
old | GET no host                                 | 200 OK | file same | ACAO=True
old | GET absolute-URI evil, good Host            | 200 OK | file same | ACAO=False
old | GET evil origin                             | 200 OK | file same | ACAO=False
old | ctype 'text/plain'                          | 200 OK | FILE CHANGED | ACAO=True
old | ctype 'text/plain; application/json'        | 200 OK | FILE CHANGED | ACAO=True
old | ctype 'text/plain;charset=application/json' | 200 OK | FILE CHANGED | ACAO=True
old | ctype 'application/x-www-form-urlencoded'   | 200 OK | FILE CHANGED | ACAO=True
old | ctype 'multipart/form-data; boundary=x'     | 200 OK | FILE CHANGED | ACAO=True
old | ctype None                                  | 200 OK | FILE CHANGED | ACAO=True
old | ctype ''                                    | 200 OK | FILE CHANGED | ACAO=True
old | ctype 'garbage'                             | 200 OK | FILE CHANGED | ACAO=True
old | ctype 'application/jsonp'                   | 200 OK | FILE CHANGED | ACAO=True
old | ctype 'APPLICATION/JSON'                    | 200 OK | FILE CHANGED | ACAO=True
old | body b'[]'                                  | no response | file same | ACAO=False
old | body b'null'                                | no response | file same | ACAO=False
old | body b'"x"'                                 | no response | file same | ACAO=False
old | body b'3'                                   | no response | file same | ACAO=False
old | body b'{'                                   | 400 Bad Request | file same | ACAO=True
old | body b'\xff\xfe'                            | 400 Bad Request | file same | ACAO=True
old | body b''                                    | 400 Bad Request | file same | ACAO=True
old | body b'{"slug":["a"],"section":"Lyrics","content":"x"}'| no response | file same | ACAO=False
old | body b'{"slug":5,"section":"Lyrics","content":"x"}'| no response | file same | ACAO=False
old | body b'{"slug":"Test-Song","section":["Lyrics"],"content"'| no response | file same | ACAO=False
old | body b'{"slug":"Test-Song","section":"Lyrics","content":5'| 400 Bad Request | file same | ACAO=True
old | body b'{"slug":"../README","section":"Lyrics","content":"'| 404 Not Found | file same | ACAO=True
old | body b'[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[['| no response | file same | ACAO=False
old | length 'abc'                                | 400 Bad Request | file same | ACAO=True
old | length '-1'                                 | no response (no close, 1.5s timeout) | FILE CHANGED | ACAO=False
old | length '-5'                                 | 400 Bad Request | file same | ACAO=True
old | length '1e3'                                | 400 Bad Request | file same | ACAO=True
old | length ''                                   | 400 Bad Request | file same | ACAO=True
old | length None                                 | 400 Bad Request | file same | ACAO=True
old | length '5'                                  | 400 Bad Request | file same | ACAO=True
old | length '99999999'                           | no response (no close, 1.5s timeout) | FILE CHANGED | ACAO=False
old | length ' 10'                                | 400 Bad Request | file same | ACAO=True
old | length '+20'                                | 400 Bad Request | file same | ACAO=True
old | length -1 + half close                      | 200 OK | FILE CHANGED | ACAO=True
old | length -1 evil origin                       | no response (no close, 1.5s timeout) | FILE CHANGED | ACAO=False
old | length big half close                       | 200 OK | FILE CHANGED | ACAO=True
old | chunked no length                           | 400 Bad Request | file same | ACAO=True
old | OPTIONS evil                                | 204 No Content | file same | ACAO=False
old | PUT                                         | 501 Unsupported method ('PUT') | file same | ACAO=False
old | HEAD                                        | 501 Unsupported method ('HEAD') | file same | ACAO=False
old | POST good, wrong path                       | 404 Not Found | file same | ACAO=True
old stderr exceptions: Counter({"AttributeError: 'list' object has no attribute 'get'": 1, "AttributeError: 'NoneType' object has no attribute 'get'": 1, "AttributeError: 'str' object has no attribute 'get'": 1, "AttributeError: 'int' object has no attribute 'get'": 1, "TypeError: expected string or bytes-like object, got 'list'": 1, "TypeError: expected string or bytes-like object, got 'int'": 1, "TypeError: unhashable type: 'list'": 1, 'RecursionError: maximum recursion depth exceeded while decoding a JSON array from a unicode string': 1})
```

## Output: node chrome.mjs (third run)

```
Chrome/159.0.8154.113
new ALLOWED "http://127.0.0.1:4710 ~ verse one ~ Editing â€œBible Verseâ€ â€” saves to _music/Test-Song.md" | Saved â€” rebuildingâ€¦ | in file: true
new ALLOWED "http://127.0.0.1:4710 ~ [Verse]\nalpha ~ Editing â€œLyricsâ€ â€” saves to _music/Test-Song.md" | Saved â€” rebuildingâ€¦ | in file: true
new ALLOWED "http://localhost:4710 ~ verse one ~ Editing â€œBible Verseâ€ â€” saves to _music/Test-Song.md" | Saved â€” rebuildingâ€¦ | in file: true
new ALLOWED "http://localhost:4710 ~ [Verse]\nalpha ~ Editing â€œLyricsâ€ â€” saves to _music/Test-Song.md" | Saved â€” rebuildingâ€¦ | in file: true
new http://evil.test:4731 json POST | TypeError: Failed to fetch | file same
new http://evil.test:4731 text/plain POST | TypeError: Failed to fetch | file same
new http://evil.test:4731 no-cors text/plain | opaque 0  | file same
new http://evil.test:4731 beacon | true | file same
new http://evil.test:4731 GET | TypeError: Failed to fetch | file same
new http://evil.test:4731 sandbox iframe (null origin) | sent | file same
new http://127.0.0.1:4731 json POST | TypeError: Failed to fetch | file same
new http://127.0.0.1:4731 text/plain POST | TypeError: Failed to fetch | file same
new http://127.0.0.1:4731 no-cors text/plain | opaque 0  | file same
new http://127.0.0.1:4731 beacon | true | file same
new http://127.0.0.1:4731 GET | TypeError: Failed to fetch | file same
new http://127.0.0.1:4731 sandbox iframe (null origin) | sent | file same
new rebind page origin http://rebind.test:4711
new rebind same-origin GET | basic 403 {"error": "forbidden"} | file same
new rebind same-origin POST | basic 403 {"error": "forbidden"} | file same
old ALLOWED "http://127.0.0.1:4720 ~ verse one ~ Editing â€œBible Verseâ€ â€” saves to _music/Test-Song.md" | Saved â€” rebuildingâ€¦ | in file: true
old ALLOWED "http://127.0.0.1:4720 ~ [Verse]\nalpha ~ Editing â€œLyricsâ€ â€” saves to _music/Test-Song.md" | Saved â€” rebuildingâ€¦ | in file: true
old ALLOWED "http://localhost:4720 ~ verse one ~ Editing â€œBible Verseâ€ â€” saves to _music/Test-Song.md" | Saved â€” rebuildingâ€¦ | in file: true
old ALLOWED "http://localhost:4720 ~ [Verse]\nalpha ~ Editing â€œLyricsâ€ â€” saves to _music/Test-Song.md" | Saved â€” rebuildingâ€¦ | in file: true
old http://evil.test:4741 json POST | TypeError: Failed to fetch | file same
old http://evil.test:4741 text/plain POST | TypeError: Failed to fetch | FILE CHANGED
old http://evil.test:4741 no-cors text/plain | opaque 0  | FILE CHANGED
old http://evil.test:4741 beacon | true | FILE CHANGED
old http://evil.test:4741 GET | TypeError: Failed to fetch | file same
old http://evil.test:4741 sandbox iframe (null origin) | sent | FILE CHANGED
old http://127.0.0.1:4741 json POST | TypeError: Failed to fetch | file same
old http://127.0.0.1:4741 text/plain POST | TypeError: Failed to fetch | FILE CHANGED
old http://127.0.0.1:4741 no-cors text/plain | opaque 0  | FILE CHANGED
old http://127.0.0.1:4741 beacon | true | FILE CHANGED
old http://127.0.0.1:4741 GET | TypeError: Failed to fetch | file same
old http://127.0.0.1:4741 sandbox iframe (null origin) | sent | FILE CHANGED
old rebind page origin http://rebind.test:4721
old rebind same-origin GET | basic 200 {"content": "verse one"} | file same
old rebind same-origin POST | basic 200 {"ok": true} | FILE CHANGED
```

## Output: python3 serve3.py

```
new | typed Ctrl-C                    | rc=130 0.0s before=3 remaining=0 [] writer_port_open=False
new | typed Ctrl-C, child             | rc=130 0.0s before=4 remaining=0 [] writer_port_open=False
new | typed Ctrl-C, slow stop         | rc=130 1.0s before=4 remaining=0 [] writer_port_open=False
new | typed Ctrl-C twice, slow stop   | rc=130 0.3s before=4 remaining=2 ['bash ruby -S bundle exec jekyll serve --host ', 'sleep 1'] writer_port_open=False
new | Ctrl-C twice, ignores TERM 4s   | rc=130 0.3s before=4 remaining=2 ['bash ruby -S bundle exec jekyll serve --host ', 'sleep .1'] writer_port_open=False
new | TERM to script                  | rc=143 0.0s before=3 remaining=0 [] writer_port_open=False
new | TERM to group                   | rc=143 0.0s before=3 remaining=0 [] writer_port_open=False
new | HUP to script                   | rc=143 0.0s before=3 remaining=0 [] writer_port_open=False
new | normal exit 0                   | rc=0 0.1s before=4 remaining=0 [] writer_port_open=False
new | exit 7                          | rc=7 0.1s before=4 remaining=0 [] writer_port_open=False
new | typed Ctrl-backslash            | rc=131 0.0s before=3 remaining=2 ['Python scripts/edit_server.py', 'sleep 30'] writer_port_open=True
new | KILL to script                  | rc=137 0.0s before=3 remaining=2 ['Python scripts/edit_server.py', 'sleep 30'] writer_port_open=True
new | terminal closed                 | rc=0 29.1s before=3 remaining=0 [] writer_port_open=False
old | typed Ctrl-C                    | rc=130 0.0s before=2 remaining=1 ['Python scripts/edit_server.py'] writer_port_open=True
old | typed Ctrl-C, child             | rc=129 0.0s before=3 remaining=2 ['Python scripts/edit_server.py', 'sleep 30'] writer_port_open=True
old | typed Ctrl-C, slow stop         | rc=130 0.0s before=3 remaining=1 ['Python scripts/edit_server.py'] writer_port_open=True
old | typed Ctrl-C twice, slow stop   | rc=130 0.3s before=3 remaining=1 ['Python scripts/edit_server.py'] writer_port_open=True
old | Ctrl-C twice, ignores TERM 4s   | rc=130 0.3s before=3 remaining=1 ['Python scripts/edit_server.py'] writer_port_open=True
old | TERM to script                  | rc=143 0.0s before=2 remaining=1 ['Python scripts/edit_server.py'] writer_port_open=True
old | TERM to group                   | rc=143 0.0s before=2 remaining=0 [] writer_port_open=False
old | HUP to script                   | rc=129 0.0s before=2 remaining=1 ['Python scripts/edit_server.py'] writer_port_open=True
old | normal exit 0                   | rc=0 0.1s before=3 remaining=1 ['Python scripts/edit_server.py'] writer_port_open=True
old | exit 7                          | rc=7 0.1s before=3 remaining=1 ['Python scripts/edit_server.py'] writer_port_open=True
old | typed Ctrl-backslash            | rc=131 0.0s before=2 remaining=1 ['Python scripts/edit_server.py'] writer_port_open=True
old | KILL to script                  | rc=137 0.0s before=2 remaining=1 ['Python scripts/edit_server.py'] writer_port_open=True
old | terminal closed                 | rc=0 29.1s before=2 remaining=1 ['Python scripts/edit_server.py'] writer_port_open=True
```

## Script: setup.sh

```
set -euo pipefail
R=/Users/jnskm/Documents/Code/jnskm.github.io; S=/private/tmp/claude-501/s/897870615757/scratchpad/v13e
for v in new old; do
 mkdir -p $S/$v/{scripts,bin,_music,web,stub}
 if [ $v = new ]; then A=4710 B=4711; cp $R/scripts/edit_server.py $R/bin/serve $S/$v/; else A=4720 B=4721
  git -C $R show cca2280:scripts/edit_server.py > $S/$v/edit_server.py; git -C $R show cca2280:bin/serve > $S/$v/serve; fi
 sed "s/4001/$B/;s/:4000/:$A/g" $S/$v/edit_server.py > $S/$v/scripts/edit_server.py; mv $S/$v/serve $S/$v/bin/serve; chmod +x $S/$v/bin/serve; rm $S/$v/edit_server.py
 git -C $R show cca2280:assets/js/inline-edit.js | sed "s/4001/$B/g" > $S/$v/web/inline-edit.js
 echo '<!doctype html><article class="post" data-slug="Test-Song"><div class="post-content"><h2>Bible Verse</h2><p>x</p><h2>Lyrics</h2><p>x</p></div></article><script src="inline-edit.js"></script>' > $S/$v/web/song.html
 echo '<!doctype html><title>evil</title>' > $S/$v/web/evil.html
done
git -C $R diff --quiet cca2280 -- assets/js/inline-edit.js && echo "inline-edit.js same as cca2280"
```

## Script: http_t.py

```
import socket,subprocess,sys,time,json
from pathlib import Path
S=Path(__file__).parent
SONG="---\ntitle: T\n---\n\n## Bible Verse\n\nverse one\n\n## Lyrics\n\n[Verse]\nalpha\n\n## Listen On\n\nlink\n"
for v,A,B in(("new",4710,4711),("old",4720,4721)):
    f=S/v/"_music/Test-Song.md"
    p=subprocess.Popen(["python3",str(S/v/"scripts/edit_server.py")],stdout=subprocess.DEVNULL,stderr=open(S/v/"err.log","w"));time.sleep(.7)
    G=f"http://127.0.0.1:{A}";H=f"127.0.0.1:{B}";J="application/json"
    body=json.dumps({"slug":"Test-Song","section":"Bible Verse","content":"CHANGED"}).encode()
    def go(name,m="POST",hosts=(H,),origins=(G,),ct=J,b=body,cl="auto",path="/api/section",half=False,extra=()):
        f.write_text(SONG)
        L=[f"{m} {path} HTTP/1.1"]+[f"Host: {h}" for h in hosts]+[f"Origin: {o}" for o in origins]+list(extra)
        if ct is not None:L.append(f"Content-Type: {ct}")
        if cl=="auto":cl=len(b) if m=="POST" else None
        if cl is not None:L.append(f"Content-Length: {cl}")
        s=socket.create_connection(("127.0.0.1",B));s.settimeout(1.5)
        s.sendall("\r\n".join(L).encode()+b"\r\n\r\n"+(b if m=="POST" else b""))
        if half:s.shutdown(socket.SHUT_WR)
        r=b""
        try:
            while(c:=s.recv(9999)):r+=c
            end=""
        except socket.timeout:end=" (no close, 1.5s timeout)"
        except ConnectionResetError:end=" (reset)"
        s.close();time.sleep(.05)
        st=r.split(b"\r\n")[0].decode()[9:] or "no response"
        ac=b"access-control-allow-origin" in r.lower()
        print(f"{v} | {name:44}| {st}{end} | {'FILE CHANGED' if f.read_text()!=SONG else 'file same'} | ACAO={ac}")
    go("valid 127"); go("valid localhost",hosts=(f"localhost:{B}",),origins=(f"http://localhost:{A}",))
    go("valid json;charset",ct="application/json; charset=utf-8")
    for o in ("null","",f"https://127.0.0.1:{A}",f"http://127.0.0.1:{A}.evil.test",f"http://127.0.0.1:{A}/",f"http://127.0.0.1:{B}","http://127.0.0.1",f"http://LOCALHOST:{A}","https://jnskm.com"): go("origin "+repr(o),origins=(o,))
    go("origin missing",origins=()); go("origin missing text/plain",origins=(),ct="text/plain")
    go("two origins evil,good",origins=("http://e.test",G)); go("two origins good,evil",origins=(G,"http://e.test"))
    go("rebind host+origin",hosts=(f"r.test:{B}",),origins=(f"http://r.test:{B}",))
    for h in (f"r.test:{B}","127.0.0.1",f"127.0.0.1:{A}",f"localhost.:{B}",f"[::1]:{B}",f"0.0.0.0:{B}",f"127.0.0.1:{B}@r.test",""):
        go("POST host "+repr(h),hosts=(h,)); go("GET host "+repr(h),"GET",hosts=(h,),origins=(),ct=None,path="/api/section?slug=Test-Song&section=Lyrics")
    go("POST no host",hosts=()); go("GET no host","GET",hosts=(),path="/api/section?slug=Test-Song&section=Lyrics")
    go("GET absolute-URI evil, good Host","GET",path=f"http://r.test:{B}/api/section?slug=Test-Song&section=Lyrics",origins=())
    go("GET evil origin","GET",origins=("http://e.test",),path="/api/section?slug=Test-Song&section=Lyrics")
    for c in ("text/plain","text/plain; application/json","text/plain;charset=application/json","application/x-www-form-urlencoded","multipart/form-data; boundary=x",None,"","garbage","application/jsonp","APPLICATION/JSON"): go("ctype "+repr(c),ct=c)
    for b in (b"[]",b"null",b'"x"',b"3",b"{",b"\xff\xfe",b"",b'{"slug":["a"],"section":"Lyrics","content":"x"}',b'{"slug":5,"section":"Lyrics","content":"x"}',b'{"slug":"Test-Song","section":["Lyrics"],"content":"x"}',b'{"slug":"Test-Song","section":"Lyrics","content":5}',b'{"slug":"../README","section":"Lyrics","content":"x"}',b"["*100000): go("body "+repr(b[:50]),b=b)
    for c in ("abc","-1","-5","1e3","",None,"5","99999999"," 10","+20"): go("length "+repr(c),cl=c)
    go("length -1 + half close",cl="-1",half=True); go("length -1 evil origin",cl="-1",origins=("http://e.test",)); go("length big half close",cl="99999",half=True)
    go("chunked no length",cl=None,extra=("Transfer-Encoding: chunked",))
    go("OPTIONS evil","OPTIONS",hosts=(f"r.test:{B}",),origins=("http://e.test",)); go("PUT","PUT");go("HEAD","HEAD")
    go("POST good, wrong path",path="/x")
    p.terminate();p.wait()
    import collections
    print(v,"stderr exceptions:",collections.Counter(l.strip() for l in open(S/v/"err.log") if l[:1]!=" " and "Error" in l))
```

## Script: chrome.mjs

```
import {spawn} from 'node:child_process';import fs from 'node:fs';import http from 'node:http';
const S='/private/tmp/claude-501/s/897870615757/scratchpad/v13e';const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const SONG="---\ntitle: T\n---\n\n## Bible Verse\n\nverse one\n\n## Lyrics\n\n[Verse]\nalpha\n";
const procs=[],srv=[];
const ch=spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',['--headless=new','--remote-debugging-port=4790','--user-data-dir='+S+'/prof','--no-first-run','--disable-features=LocalNetworkAccessChecks,BlockInsecurePrivateNetworkRequests','--host-resolver-rules=MAP *.test 127.0.0.1','about:blank'],{stdio:'ignore'});procs.push(ch);
try{
let ver;for(let i=0;i<60&&!ver;i++){await sleep(250);try{ver=await(await fetch('http://127.0.0.1:4790/json/version')).json()}catch{}}
console.log(ver?.Browser);
async function page(url,fulfil){
 const t=await(await fetch('http://127.0.0.1:4790/json/new?about:blank',{method:'PUT'})).json();
 const ws=new WebSocket(t.webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);let id=0;const w={};
 const send=(method,params={})=>new Promise(r=>{w[++id]=r;ws.send(JSON.stringify({id,method,params}))});
 ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.id){w[m.id]?.(m)}else if(m.method=='Fetch.requestPaused')send('Fetch.fulfillRequest',{requestId:m.params.requestId,responseCode:200,responseHeaders:[{name:'Content-Type',value:'text/html'}],body:btoa('<title>rebind</title>')})};
 await send('Page.enable');if(fulfil)await send('Fetch.enable',{patterns:[{urlPattern:url}]});
 await send('Page.navigate',{url});await sleep(900);
 const ev=async x=>{const r=await send('Runtime.evaluate',{expression:x,awaitPromise:true,returnByValue:true});return r.result.exceptionDetails?.exception?.description??r.result.result.value};
 return{ev,close:()=>{ws.close();return fetch('http://127.0.0.1:4790/json/close/'+t.id)}}}
for(const[v,A,B]of[['new',4710,4711],['old',4720,4721]]){
 const f=`${S}/${v}/_music/Test-Song.md`;fs.writeFileSync(f,SONG);
 procs.push(spawn('python3',[`${S}/${v}/scripts/edit_server.py`],{stdio:'ignore'}));
 for(const port of[A,B+20]){const s=http.createServer((q,r)=>{const n=`${S}/${v}/web/${q.url.split('?')[0].slice(1)}`;if(!fs.existsSync(n)){r.writeHead(404);return r.end()}r.writeHead(200,{'Content-Type':n.endsWith('js')?'text/javascript':'text/html'});r.end(fs.readFileSync(n))});s.listen(port,'127.0.0.1');srv.push(s)}
 await sleep(700);
 for(const h of['127.0.0.1','localhost'])for(const[i,name]of[[0,'Bible Verse'],[1,'Lyrics']]){
  fs.writeFileSync(f,SONG);const p=await page(`http://${h}:${A}/song.html`);
  const l=await p.ev(`(async()=>{document.querySelectorAll('.inline-edit-btn')[${i}].click();await new Promise(r=>setTimeout(r,500));return [location.origin,document.querySelector('.inline-edit-area').value,document.querySelector('.inline-edit-status').textContent].join(' ~ ')})()`);
  const s=await p.ev(`(async()=>{document.querySelector('.inline-edit-area').value='saved from ${h}';document.querySelector('.inline-edit-save').click();await new Promise(r=>setTimeout(r,500));return document.querySelector('.inline-edit-status').textContent})()`);
  console.log(v,'ALLOWED',JSON.stringify(l),'|',s,'| in file:',/saved from/i.test(fs.readFileSync(f,'utf8')));await p.close()}
 const U=`http://127.0.0.1:${B}/api/section`;const body=JSON.stringify({slug:'Test-Song',section:'Bible Verse',content:'ATTACK'});
 const F=(u,o)=>`fetch(${JSON.stringify(u)},${JSON.stringify(o)}).then(async r=>r.type+' '+r.status+' '+(await r.text()).slice(0,60)).catch(e=>String(e))`;
 const G=U+'?slug=Test-Song&section=Bible%20Verse';
 const run=async(label,p,x)=>{fs.writeFileSync(f,SONG);const r=await p.ev(x);await sleep(300);console.log(v,label,'|',r,'|',fs.readFileSync(f,'utf8')!==SONG?'FILE CHANGED':'file same')};
 for(const base of[`http://evil.test:${B+20}`,`http://127.0.0.1:${B+20}`]){const p=await page(base+'/evil.html');
  await run(base+' json POST',p,F(U,{method:'POST',headers:{'Content-Type':'application/json'},body}));
  await run(base+' text/plain POST',p,F(U,{method:'POST',body}));
  await run(base+' no-cors text/plain',p,F(U,{method:'POST',mode:'no-cors',body}));
  await run(base+' beacon',p,`String(navigator.sendBeacon(${JSON.stringify(U)},${JSON.stringify(body)}))`);
  await run(base+' GET',p,F(G,{}));
  await run(base+' sandbox iframe (null origin)',p,`(async()=>{const i=document.createElement('iframe');i.sandbox='allow-scripts';i.srcdoc='<script>fetch(${JSON.stringify(U)},{method:"POST",mode:"no-cors",body:'+JSON.stringify(${JSON.stringify(body)})+'}).then(r=>parent.postMessage("sent",\"*\"),e=>parent.postMessage(String(e),"*"))<\\/script>';const m=new Promise(r=>addEventListener('message',e=>r(e.data)));document.body.append(i);return Promise.race([m,new Promise(r=>setTimeout(()=>r('no message'),1500))])})()`);
  await p.close()}
 const rb=`http://rebind.test:${B}/page`;const p=await page(rb,true);
 console.log(v,'rebind page origin',await p.ev('location.origin'));
 await run('rebind same-origin GET',p,F('/api/section?slug=Test-Song&section=Bible%20Verse',{}));
 await run('rebind same-origin POST',p,F('/api/section',{method:'POST',headers:{'Content-Type':'application/json'},body}));await p.close()
}}catch(e){console.log('ERR',e)}finally{procs.forEach(p=>p.kill());srv.forEach(s=>s.close());setTimeout(()=>process.exit(),800)}
```

## Script: serve3.py

```
import os,pty,subprocess,time,signal,threading,re
src=open("serve_t.py").read().split("def run(")[0]
from pathlib import Path
__file__=str(Path("serve_t.py").resolve());exec(src)
def table(): return [(int(a),int(b),int(c),d) for a,b,c,d in (l.split(None,3) for l in subprocess.run(["ps","-axo","pid=,ppid=,pgid=,command="],capture_output=True,text=True).stdout.splitlines() if len(l.split(None,3))==4)]
def run(v,P,stub,act,label,secs="30"):
    d=S/v;(d/"pids").unlink(missing_ok=True);(d/"rc").unlink(missing_ok=True)
    (d/"stub/ruby").write_text(STUB.replace("@@",STUBS[stub]));(d/"stub/ruby").chmod(0o755)
    pid,fd=pty.fork()
    if pid==0:
        os.execve("/bin/zsh",["zsh","-f","-i"],dict(os.environ,PATH=f"{d}/stub:{os.environ['PATH']}",PIDS=str(d/"pids"),SECS=secs))
    buf=[]
    def drain():
        try:
            while(c:=os.read(fd,9999)):buf.append(c)
        except OSError:pass
    threading.Thread(target=drain,daemon=True).start()
    time.sleep(.5);os.write(fd,f"/bin/bash {d}/bin/serve --drafts; echo $? > {d}/rc\n".encode());time.sleep(.9)
    T=table();m=[t for t in T if f"/bin/bash {d}/bin/serve" in t[3] and t[1]==pid] or [t for t in T if t[1]==pid]
    if not m: print(label,"NOT STARTED",b"".join(buf)[-200:]);os.kill(pid,9);os.waitpid(pid,0);return
    pg=m[0][0];mem=[t for t in T if t[2]==pg];t0=time.time();act(pg,fd)
    while time.time()-t0<7 and (r:=subprocess.run(["ps","-o","stat=","-p",str(pg)],capture_output=True,text=True).stdout.strip()) and "Z" not in r: time.sleep(.05)
    el=time.time()-t0;time.sleep(.4);left=[t for t in table() if t[2]==pg]
    if (not (d/"rc").exists()) and act is not close:
        try: os.write(fd,f"echo $? > {d}/rc\n".encode());time.sleep(.3)
        except OSError: pass
    rc=(d/"rc").read_text().strip() if (d/"rc").exists() else "?"
    print(f"{v} | {label:32}| rc={rc} {el:.1f}s before={len(mem)} remaining={len(left)} {[re.sub('/[^ ]*/','',t[3])[:45] for t in left]} writer_port_open={lis(P)}",flush=True)
    for t in left:
        try:os.kill(t[0],9)
        except OSError:pass
    for f in (lambda:os.kill(pid,9),lambda:os.waitpid(pid,0),lambda:os.close(fd)):
        try:f()
        except OSError:pass
    time.sleep(.3)
w=lambda b:(lambda p,f:os.write(f,b)); cc=w(b"\x03")
def cc2(p,f):
    os.write(f,b"\x03");time.sleep(.3);os.write(f,b"\x03")
def close(p,f): os.close(f)
no=lambda p,f:None
for v,P in(("new",4711),("old",4721)):
    for s,a,l in(("plain",cc,"typed Ctrl-C"),("child",cc,"typed Ctrl-C, child"),("slow",cc,"typed Ctrl-C, slow stop"),("slow",cc2,"typed Ctrl-C twice, slow stop"),("ignoreterm",cc2,"Ctrl-C twice, ignores TERM 4s"),("plain",lambda p,f:os.kill(p,15),"TERM to script"),("plain",lambda p,f:os.killpg(p,15),"TERM to group"),("plain",lambda p,f:os.kill(p,1),"HUP to script"),("exit0",no,"normal exit 0"),("exit7",no,"exit 7"),("plain",w(b"\x1c"),"typed Ctrl-backslash"),("plain",lambda p,f:os.kill(p,9),"KILL to script"),("plain",close,"terminal closed")): run(v,P,s,a,l)
```

## Script: serve_t.py

```
import os,pty,subprocess,sys,time,signal,socket
from pathlib import Path
S=Path(__file__).parent
def ps(pg): return [l.strip() for l in subprocess.run(["ps","-o","pid=,ppid=,command=","-g",str(pg)],capture_output=True,text=True).stdout.splitlines()]
def procs(sid_pids): return [p for p in sid_pids if subprocess.run(["ps","-p",str(p)],capture_output=True).returncode==0]
def lis(P):
    with socket.socket() as s: return s.connect_ex(("127.0.0.1",P))==0
STUB='''#!/bin/bash
echo $$ >> "$PIDS"
printf '%s\\n' "$@" > "$PIDS.args"
@@
'''
STUBS={"plain":"exec sleep ${SECS:-30}","child":"sleep 30 & echo $! >> $PIDS; trap 'kill %1; exit 0' TERM; wait","slow":"trap 'sleep 1; exit 0' TERM; while :; do sleep .1; done",
"ignoreterm":"trap '' TERM; for i in $(seq 40); do sleep .1; done","exit7":"sleep 1; exit 7","exit0":"sleep 1; exit 0"}
def run(v,P,bash,stub,act,label,busy=False):
    d=S/v; pf=d/"pids"; pf.unlink(missing_ok=True)
    (d/"stub/ruby").write_text(STUB.replace("@@",STUBS[stub]));(d/"stub/ruby").chmod(0o755)
    env=dict(os.environ,PATH=f"{d}/stub:{os.environ['PATH']}",PIDS=str(pf))
    b=None
    if busy: b=socket.socket();b.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1);b.bind(("127.0.0.1",P));b.listen()
    pid,fd=pty.fork()
    if pid==0:
        signal.signal(signal.SIGINT,signal.SIG_DFL)
        os.execve(bash,[bash,str(d/"bin/serve"),"--drafts","a b"],env)
    import threading
    buf=[]
    def drain():
        try:
            while(c:=os.read(fd,9999)):buf.append(c)
        except OSError:pass
    threading.Thread(target=drain,daemon=True).start()
    time.sleep(.8); before=ps(pid); pids=[int(l.split()[0]) for l in before]
    t=time.time(); act(pid,fd); st=None
    while time.time()-t<6:
        r,s=os.waitpid(pid,os.WNOHANG)
        if r: st=os.waitstatus_to_exitcode(s);break
        time.sleep(.05)
    el=time.time()-t; time.sleep(.2)
    left=procs([p for p in pids if p!=pid]); 
    if b:b.close()
    print(f"{v} {bash:9} {label:36} exit={st} after={el:.1f}s procs_before={len(pids)} remaining={len(left)} {[l for l in before if int(l.split()[0]) in left]} port_open={lis(P)} out={b''.join(buf)[-160:] if 'busy' in label or 'twice' in label else ''}",flush=True)
    for p in left+([pid] if st is None else []):
        try: os.kill(p,9)
        except OSError: pass
    try: os.close(fd)
    except OSError: pass
    time.sleep(.2)
cc=lambda p,f:os.write(f,b"\x03")
def cc2(p,f): os.write(f,b"\x03");time.sleep(.4);os.write(f,b"\x03")
term=lambda p,f:os.kill(p,15); pt=lambda p,f:os.killpg(p,15); hup=lambda p,f:os.kill(p,1); close=None; no=lambda p,f:None; i1=lambda p,f:os.kill(p,2)
sigq=lambda p,f:os.write(f,b"\x1c")
for v,P in(("new",4711),("old",4721)):
  for bash in ["/bin/bash"]+[b for b in("/opt/homebrew/bin/bash","/usr/local/bin/bash") if os.path.exists(b)]:
    for s,a,l in(("plain",cc,"typed Ctrl-C"),("child",cc,"typed Ctrl-C, stub has child"),("slow",cc,"typed Ctrl-C, slow stop"),("slow",cc2,"typed Ctrl-C twice, slow stop"),("ignoreterm",cc,"Ctrl-C, stub ignores TERM 4s"),("plain",term,"TERM to script"),("child",term,"TERM to script, child"),("plain",pt,"TERM to group"),("plain",hup,"HUP to script"),("plain",i1,"INT to script pid only"),("exit0",no,"normal exit 0"),("exit7",no,"exit 7"),("plain",sigq,"typed Ctrl-backslash")): run(v,P,bash,s,a,l)
    run(v,P,bash,"plain",cc,"writer port busy, Ctrl-C",busy=True)
  print(v,"args:",(S/v/"pids.args").read_text().split("\n"))
```
