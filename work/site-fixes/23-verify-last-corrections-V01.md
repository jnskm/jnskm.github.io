---
task: site-fixes
chunk: 23-verify-last-corrections
version: V01
description: Independent check of commits site-fixes 22a (f96a8bb) and 22b (cb16ff3)
status: done
created: 2026-12-23 12:02:46 PST
started: 2026-12-23 12:02:46 PST
finished: 2026-12-23 12:08:43 PST
produced_by: verifier subagent, claude-opus-5-6; tool Bash; session and agent IDs not available to the agent
inputs: |
  d1c7a70ca2efc11031500951a1107ea4b666679c448d87ffa6225fbead13b463  bin/serve (last commit f96a8bb)
  731daccfc9811e44758386da366a3b91210eb32346579c5f2fc01ed356dca025  scripts/edit_server.py (last commit f96a8bb)
  138369f1fe6a8679abf35134b515ec312beaad71052df8ed263916f97f8fc63e  scripts/compress_images.rb (last commit cb16ff3)
  3c9627b964dd686c467e270f82f2ce6bbcfeee2391ceccf7f426f6a2f703fd5b  scripts/compress_images.sh (last commit cb16ff3)
  e1aafcb2452cde8abc7fa450a9b8bb181fcaf316203011ce9f663aa0da10d832  scripts/watch_images.rb (last commit cb16ff3)
  6597a2c2819f582670424423f7ad13a2a9a38c126ff97ea55cbccab4241dff4d  scripts/setup_local_compression.sh (last commit cb16ff3)
  dccdc6ef5501b708a6c58111a7c147a23ceb21ac60df873470ff25cf514e5add  scripts/README.md (last commit cb16ff3)
  44b52b01957046a72bf4f5b95207805f427f84ec0a359bc0dfde60d00df2f751  work/site-fixes/21a-verify-tools-V01.md (last commit 7270188)
  bcc22129dd338c577d6febd781995a6498be05a03ab4d3c9de88924e5deab092  work/site-fixes/21b-verify-compression-V01.md (last commit 7270188)
  dbb29c0ba37ddfc020eff7741e0aa4228042bf611a04189978f4e995cd625f6c  .git/hooks/pre-commit (last commit not in git)
method: |
  Brief in summary: check whether 22a and 22b correct the defects from 21a and 21b and whether they introduce new ones;
  own tests only, mocks only, scratch copies only, about 5 minutes; five named items are accepted as open and not reported.
  Steps: read both diffs; exported the versions before (7270188, ec5d20c) and after (cb16ff3); ran the same tests on both
  in /private/tmp/claude-501/s/897870615757/scratchpad/v23 and /private/tmp/claude-501/s/897870615757/scratchpad/v23e: preloaded Net::HTTP mock, mock curl, stub ruby,
  ports 4931 to 4933. Test sources and output are below.
verification: Results come from the runs below. Not checked by another agent.
limits: |
  See "Not checked". The record was written at the start and at the end, not after every check as the brief asked.
  The run took longer than about 5 minutes because N1 needed three more test runs.
supersedes: none
---

## VERDICT UP FRONT

All ten targeted defects are corrected. The commits introduced two defects. N1 (bin/serve:14): the new running() check sometimes returns false for a running writer, and bin/serve then hangs on stop and ignores Ctrl-C and TERM; a one-line correction is recommended before closing. N2 (watch_images.rb:17-18): a broken symbolic link in a cover folder now ends the watcher at start; low effect. Andon-cord: not pulled, because N1 can be corrected by revision.

## Targeted defects

| Item | Defect | Corrected | Evidence |
|---|---|---|---|
| 21a-1 | bin/serve signals saved process ids that can be reused | yes | Every kill call logged: 7270188 signalled ended ids (writer_dead, ctrl_c, jekyll_exits); cb16ff3 signalled only live children in the same 5 cases. Actual id reuse was not repeated. The correction introduced N1. |
| 21a-2 | lone surrogate empties the song file; non-UTF-8 locale | yes | 7270188: no reply, file 0 bytes. cb16ff3: 400, file unchanged. Korean text and emoji saved and read under en_US.ISO8859-1. |
| 21a-3 | no socket timeout | yes | Short body: connection closed after 10.0 s, file unchanged. A body sent in 3 parts over 12 s was saved. The missing 400 reply is the accepted open item. |
| 21b-1 | shell: partial download replaces the image | yes | curl exit 18 and 56 with status 200: before rc 0 and PART installed; after rc 1, original kept, no temporary file left. |
| 21b-2 | watcher skips files first seen after 5 s | yes | 5 files saved together plus one moved in with an old mtime, 1.5 s per request: before 2 of 6 compressed, after 6 of 6 with exactly 6 requests. A save during compression was compressed next. The correction introduced N2. |
| 21b-4 | Ruby exits 0 on failure, so the hook stages the working file | yes | Installed hook with HTTP 429: before UNSTAGED was committed; after STAGED was committed. A mixed run (good, missing, good) exits 1 and still processes the third file. On success the hook commits the compressed file. |
| 21b-6 | chmod before cmp in the shell script | yes | Read in the diff; mode 640 kept in the run. The remaining gap is the accepted open item. |
| 21b-7 | Ruby: empty 200 body replaces the image | yes | Empty and nil bodies: before 0-byte image and rc 0; after image kept and rc 1. |
| 21b-8 | setup fails on a non-UTF-8 byte | yes | Latin-1 byte, LC_ALL=en_US.UTF-8: before rc 1; after .env equals the expected bytes. CRLF and last line without newline kept. |
| 21b-9 | README omits the music folder and sizes | yes | Read: lines 43 and 81 match the code. The shell-script section still correctly names only books. |

21a-4 to 21a-6, 21b-3 and 21b-5 were not targeted by these commits.

## New defects

### N1: `bin/serve:14`

- What: `jobs -pr | grep -qx` runs under `set -o pipefail`. grep -q can exit at the first matching line while jobs is still writing the second; jobs then ends with SIGPIPE (141) and running() returns false for a process that is running. Measured in the writer position only: 18 of 12,000 calls had status '141 0' (14 and 4 of 6,000 in two loops run at the same time); 0 of 12,000 in the Jekyll position. An earlier loop had 3 false results in 6,000 calls. When the writer check is false, the writer is not signalled and the final `wait` does not return, with INT and TERM ignored. This effect was shown by forcing one false result in the real script; it was not observed in an unforced stop.
- True: reproduced. Introduced by: f96a8bb (22a).
- Matters: Moderate effect, low frequency: about 0.1% to 0.2% of stops in the timing test. When it occurs, bin/serve does not return, ignores Ctrl-C and TERM, and the writer keeps port 4001 until SIGKILL. Should be corrected before this work is closed; the change is one line.
- Suggested fix: `running() { [ -n "$1" ] && jobs -pr | grep -x "$1" >/dev/null; }   (0 false results in 24,000 calls)`

### N2: `scripts/watch_images.rb:17-18`

- What: The start-up File.mtime calls are outside the loop's rescue. A broken symbolic link in a cover folder (or, by reading, a file deleted between glob and mtime) ends the watcher with Errno::ENOENT. The previous version logged the error, stayed running and compressed the other file in the same test.
- True: reproduced. Introduced by: cb16ff3 (22b).
- Matters: Low: neither cover folder contains a symbolic link now, and the watcher shows the error if it runs in a terminal. With the nohup command from the README, which discards output, there is no message.
- Suggested fix: `Use .select { |path| File.exist?(path) } before .to_h, or rescue ENOENT per file.`

## Not checked

- The real TinyPNG service, real images and the real .env.
- Actual process id reuse with the new bin/serve; real Jekyll; Ctrl-C from a real terminal; bash versions other than /bin/bash 3.2.57 (the only bash on this PATH).
- An unforced hang of bin/serve; the rate comes from a loop of the same function, run while other tests were running.
- Saving from a real browser after 22a (sockets only); Python versions other than 3.11.3.
- The committed test files work/site-fixes/test_* were neither run nor reviewed.
- Linux; the stat -c branches of the shell script.

## Output

p1.sh (first version of the cause test) is omitted: its loop ran inside a pipeline subshell that has no jobs, so its result was invalid. p4.sh replaced it.

### o_sh

````text
ec5d20c [RC=18 BODY=PART] rc=0 content=PART mode=640 backup=ORIGINAL left=0 ::   ✓ Compressed: 8 bytes → 4 bytes (50.0% reduction)
ec5d20c [RC=0] rc=0 content=SMALL mode=640 backup=ORIGINAL left=0 ::   ✓ Compressed: 8 bytes → 5 bytes (37.5% reduction)
ec5d20c [RC=0 CODE=500] rc=1 content=ORIGINAL mode=640 backup=ORIGINAL left=0 ::   ✗ Error: download failed; image not changed
ec5d20c [RC=0 BODY=] rc=1 content=ORIGINAL mode=640 backup=ORIGINAL left=0 ::   ✗ Error: download failed; image not changed
ec5d20c [RC=56 BODY=PART] rc=0 content=PART mode=640 backup=ORIGINAL left=0 ::   ✓ Compressed: 8 bytes → 4 bytes (50.0% reduction)
cb16ff3 [RC=18 BODY=PART] rc=1 content=ORIGINAL mode=640 backup=ORIGINAL left=0 ::   ✗ Error: download failed; image not changed
cb16ff3 [RC=0] rc=0 content=SMALL mode=640 backup=ORIGINAL left=0 ::   ✓ Compressed: 8 bytes → 5 bytes (37.5% reduction)
cb16ff3 [RC=0 CODE=500] rc=1 content=ORIGINAL mode=640 backup=ORIGINAL left=0 ::   ✗ Error: download failed; image not changed
cb16ff3 [RC=0 BODY=] rc=1 content=ORIGINAL mode=640 backup=ORIGINAL left=0 ::   ✗ Error: download failed; image not changed
cb16ff3 [RC=56 BODY=PART] rc=1 content=ORIGINAL mode=640 backup=ORIGINAL left=0 ::   ✗ Error: download failed; image not changed
````

### o_rb

````text
ec5d20c [A=1] rc=0 content=SMALL ::   ✓ Compressed: 8 bytes → 5 bytes (37.5% reduction)
ec5d20c [EMPTY=1] rc=0 content= ::   ✓ Compressed: 8 bytes → 0 bytes (100.0% reduction)
ec5d20c [EMPTY=nil] rc=0 content= ::   ✓ Compressed: 8 bytes → 0 bytes (100.0% reduction)
ec5d20c [SHRINK=429] rc=0 content=ORIGINAL ::   ✗ Error compressing image: 429 - limit
ec5d20c good,missing,good rc=0 b=SMALL
ec5d20c good,good rc=0
cb16ff3 [A=1] rc=0 content=SMALL ::   ✓ Compressed: 8 bytes → 5 bytes (37.5% reduction)
cb16ff3 [EMPTY=1] rc=1 content=ORIGINAL ::   ✗ Error downloading compressed image: 200
cb16ff3 [EMPTY=nil] rc=1 content=ORIGINAL ::   ✗ Error downloading compressed image: 200
cb16ff3 [SHRINK=429] rc=1 content=ORIGINAL ::   ✗ Error compressing image: 429 - limit
cb16ff3 good,missing,good rc=1 b=SMALL
cb16ff3 good,good rc=0
````

### o_watch

````text
  cb16ff3 restart after start: FRESH
  ec5d20c restart after start: SMALL
ec5d20c broken alive=yes shrink_requests=1 files: a.png=SMALL link.png=  :: Error: No such file or directory @ rb_file_s_mtime - /private/tmp/claude-501/s/897870615757/scratchpad/v23/t/w.2v40/scripts/../assets/images/books/link.png
Error: No such file or directory @ rb_file_s_mtime - /private/tmp/claude-501/s/897870615757/scratchpad/v23/t/w.2v40/scripts/../assets/images/books/link.png
cb16ff3 broken alive=no shrink_requests=0 files: a.png=NEW link.png=  :: /private/tmp/claude-501/s/897870615757/scratchpad/v23/t/w.y2ng/scripts/watch_images.rb:18:in `mtime': No such file or directory @ rb_file_s_mtime - /private/tmp/claude-501/s/897870615757/scratchpad/v23/t/w.y2ng/scripts/../assets/images/books/link.png (Errno::ENOENT)
cb16ff3 fail alive=yes shrink_requests=1 files: a.png=NEW  ::   ✗ Error compressing image: 429 - limit
ec5d20c fail alive=yes shrink_requests=1 files: a.png=NEW  ::   ✗ Error compressing image: 429 - limit
cb16ff3 restart alive=yes shrink_requests=1 files: pre.png=SMALL  :: 
ec5d20c restart alive=yes shrink_requests=2 files: pre.png=SMALL  :: 
cb16ff3 burst alive=yes shrink_requests=6 files: n1.png=SMALL n2.png=SMALL n3.png=SMALL n4.png=SMALL n5.png=SMALL oldmtime.png=SMALL pre.png=OLD  :: 
ec5d20c burst alive=yes shrink_requests=2 files: n1.png=SMALL n2.png=SMALL n3.png=NEW3 n4.png=NEW4 n5.png=NEW5 oldmtime.png=OLDM pre.png=OLD  ::
````

### o_during

````text
during: final=SMALL backups=V2V1 shrink=2
  ✗ The image was saved again during compression; not replaced
  ✓ Compressed: 2 bytes → 5 bytes (-150.0% reduction)
t_during.sh: line 2: 72143 Terminated: 15          MSLEEP=2 ruby $R/scripts/watch_images.rb > $R/out 2>&1
````

### o_hook

````text
ec5d20c hook 429: committed=UNSTAGED :: ✅ Compressed 1 image(s)
ec5d20c hook ok: committed=SMALL :: ✅ Compressed 1 image(s)
cb16ff3 hook 429: committed=STAGED :: 
cb16ff3 hook ok: committed=SMALL :: ✅ Compressed 1 image(s)
````

### o_setup

````text
ec5d20c LC_ALL=en_US.UTF-8 rc=1 .env=DIFFERS
ec5d20c LC_ALL=C rc=0 .env=exact
cb16ff3 LC_ALL=en_US.UTF-8 rc=0 .env=exact
cb16ff3 LC_ALL=C rc=0 .env=exact
````

### o_pipe

````text
false negatives of 6000: 3
````

### o4a

````text
6000 jekyll-position: jobs/grep status 0 0
5986 writer-position: jobs/grep status 0 0
  14 writer-position: jobs/grep status 141 0
p4.sh: line 4: 53333 Terminated: 15          sleep 90
p4.sh: line 4: 53337 Terminated: 15          sleep 90
````

### o4b

````text
6000 jekyll-position: jobs/grep status 0 0
5996 writer-position: jobs/grep status 0 0
   4 writer-position: jobs/grep status 141 0
p4.sh: line 4: 53334 Terminated: 15          sleep 90
p4.sh: line 4: 53338 Terminated: 15          sleep 90
````

### o2

````text
without -q: false negatives of 12000: 0
````

### o2b

````text
without -q: false negatives of 12000: 0
````

### o3.1

````text
false negative on call 1: serve STILL RUNNING after 8 s, second TERM ignored; Jekyll stub finished its INT handler: yes; children: /Library/Frameworks/Python.framework/Versions/3.11/Resources/Python.app/Contents/MacOS/Pyt|
````

### o3.2

````text
false negative on call 2: serve STILL RUNNING after 8 s, second TERM ignored; Jekyll stub finished its INT handler: no; children: /Library/Frameworks/Python.framework/Versions/3.11/Resources/Python.app/Contents/MacOS/Pyt|
````

### o3.3

````text
false negative on call 3: serve stopped; Jekyll stub finished its INT handler: no; children:
````

### o3.99

````text
false negative on call 99: serve stopped; Jekyll stub finished its INT handler: yes; children:
````

### o_edit

````text
7270188  surrogate ('closed, no reply', 0.0) changed size=0 tail=''
7270188  surrogate pair ok ('HTTP/1.0 200 OK {"ok": true}', 0.0) changed size=70 tail='---\n## Lyrics\n😀 주님\n\n## Inspiration\n은혜 é\n'
7270188  korean ('HTTP/1.0 200 OK {"ok": true}', 0.0) changed size=69 tail='-\n## Lyrics\nAbc\n사랑\n\n## Inspiration\n은혜 é\n'
7270188 {} GET {'content': '은혜 é'}
   stderr: ["UnicodeEncodeError: 'utf-8' codec can't encode character '\\ud83d' in position 29: surrogates not allowed"]
cb16ff3  surrogate ('HTTP/1.0 400 Bad Request {"error": "content has an invalid character"}', 0.0) unchanged
cb16ff3  surrogate pair ok ('HTTP/1.0 200 OK {"ok": true}', 0.0) changed size=70 tail='---\n## Lyrics\n😀 주님\n\n## Inspiration\n은혜 é\n'
cb16ff3  korean ('HTTP/1.0 200 OK {"ok": true}', 0.0) changed size=69 tail='-\n## Lyrics\nAbc\n사랑\n\n## Inspiration\n은혜 é\n'
cb16ff3  short body ('closed, no reply', 10.0) unchanged
cb16ff3  body in 3 parts, 4 s apart ('HTTP/1.0 200 OK {"ok": true}', 12.0) changed size=63 tail='---\n## Lyrics\nSlow\n\n## Inspiration\n은혜 é\n'
cb16ff3 {} GET {'content': '은혜 é'}
   stderr: []
cb16ff3 en_US.ISO8859-1 surrogate ('HTTP/1.0 400 Bad Request {"error": "content has an invalid character"}', 0.0) unchanged
cb16ff3 en_US.ISO8859-1 surrogate pair ok ('HTTP/1.0 200 OK {"ok": true}', 0.0) changed size=70 tail='---\n## Lyrics\n😀 주님\n\n## Inspiration\n은혜 é\n'
cb16ff3 en_US.ISO8859-1 korean ('HTTP/1.0 200 OK {"ok": true}', 0.0) changed size=69 tail='-\n## Lyrics\nAbc\n사랑\n\n## Inspiration\n은혜 é\n'
cb16ff3 {'LC_ALL': 'en_US.ISO8859-1', 'PYTHONUTF8': '0'} GET {'content': '은혜 é'}
   stderr: []
````

### o_serve

````text


7270188 /bin/bash ctrl_c rc 0 stop 1.1 left [] kills ['kill 62994 alive=62994', 'kill -INT 62995 alive=', 'kill -0 62995 alive='] n 4 stderr 
7270188 /bin/bash ignores_int rc 143 stop 5.8 left [] kills ['kill 62974 alive=62974', 'kill -INT 62975 alive=62975', 'kill -0 62975 alive=62975'] n 53 stderr : 62975 Killed: 9               ruby -S bundle exec jekyll serve --host 127.0.0.1 --port 4000 --watch --livereload "$@"
7270188 /bin/bash jekyll_exits rc 3 stop 0.1 left [] kills ['kill 62980 alive=62980', 'kill -INT 62981 alive=', 'kill -0 62981 alive='] n 4 stderr 
7270188 /bin/bash normal_term rc 143 stop 1.2 left [] kills ['kill 62966 alive=62966', 'kill -INT 62968 alive=62968', 'kill -0 62968 alive=62968'] n 14 stderr 
7270188 /bin/bash writer_dead rc 143 stop 1.1 left [] kills ['kill 62963 alive=', 'kill -INT 62965 alive=62965', 'kill -0 62965 alive=62965'] n 13 stderr 
cb16ff3 /bin/bash ctrl_c rc 0 stop 1.1 left [] kills ['kill 62996 alive=62996'] n 1 stderr 
cb16ff3 /bin/bash ignores_int rc 143 stop 5.7 left [] kills ['kill 62988 alive=62988', 'kill -INT 62989 alive=62989', 'kill -KILL 62989 alive=62989'] n 3 stderr : 62989 Killed: 9               ruby -S bundle exec jekyll serve --host 127.0.0.1 --port 4000 --watch --livereload "$@"
cb16ff3 /bin/bash jekyll_exits rc 3 stop 0.1 left [] kills ['kill 62999 alive=62999'] n 1 stderr 
cb16ff3 /bin/bash normal_term rc 143 stop 1.2 left [] kills ['kill 62990 alive=62990', 'kill -INT 62991 alive=62991'] n 2 stderr 
cb16ff3 /bin/bash writer_dead rc 143 stop 1.2 left [] kills ['kill -INT 62978 alive=62978'] n 1 stderr
````

## Test sources

### mock.rb

````text
require 'net/http'
class Net::HTTP
  R=Struct.new(:code,:body)
  def request(q)
    File.open(ENV['MLOG'],'a'){|f|f.puts "#{q.method} #{q.path}"} if ENV['MLOG']
    sleep ENV['MSLEEP'].to_f if ENV['MSLEEP']
    return R.new(ENV['SHRINK']||'429','limit') if q.path=='/shrink' && ENV['SHRINK']
    return R.new('201','{"output":{"url":"https://x.invalid/o"}}') if q.path=='/shrink'
    return R.new('200',ENV['EMPTY'] ? (ENV['EMPTY']=='nil' ? nil : '') : 'SMALL')
  end
end
````

### mockbin/curl

````text
#!/bin/bash
o=; while [ $# -gt 0 ]; do [ "$1" = -o ] && o=$2; a=$1; shift; done
if [ -z "$o" ]; then printf '{"output":{"url":"https://x.invalid/o"}}\n201'; exit 0; fi
printf "${BODY-SMALL}" > "$o"; printf '%s' "${CODE:-200}"; exit ${RC:-0}
````

### t_sh.sh

````text
V=$1; export TINYPNG_API_KEY=fake PATH=$V/mockbin:$PATH
for c in ec5d20c cb16ff3; do for case in "RC=18 BODY=PART" "RC=0" "RC=0 CODE=500" "RC=0 BODY=" "RC=56 BODY=PART"; do
 d=$(mktemp -d $V/t/sh.XXXX); printf ORIGINAL > "$d/a b.png"; chmod 640 "$d/a b.png"
 env $case /bin/bash $V/$c/scripts/compress_images.sh "$d/a b.png" >$d/out 2>&1; rc=$?
 echo "$c [$case] rc=$rc content=$(cat "$d/a b.png") mode=$(stat -f%Lp "$d/a b.png") backup=$(cat "$d/a b.png.backup") left=$(ls $d | grep -c new.backup) :: $(grep -E '✓|✗' $d/out)"
done; done
````

### t_rb.sh

````text
V=$1; export TINYPNG_API_KEY=fake RUBYOPT="-r$V/mock.rb"
for c in ec5d20c cb16ff3; do for case in A=1 EMPTY=1 EMPTY=nil SHRINK=429; do
 d=$(mktemp -d $V/t/rb.XXXX); printf ORIGINAL > $d/a.png; 
 env $case ruby $V/$c/scripts/compress_images.rb $d/a.png >$d/out 2>&1; echo "$c [$case] rc=$? content=$(cat $d/a.png) :: $(grep -E '✓|✗' $d/out)"
done
d=$(mktemp -d $V/t/rb.XXXX); printf O > $d/a.png; printf O > $d/b.png
ruby $V/$c/scripts/compress_images.rb $d/a.png $d/missing.png $d/b.png >/dev/null; echo "$c good,missing,good rc=$? b=$(cat $d/b.png)"
ruby $V/$c/scripts/compress_images.rb $d/a.png $d/b.png >/dev/null; echo "$c good,good rc=$?"
done
````

### t_watch.sh

````text
V=$1; export TINYPNG_API_KEY=fake RUBYOPT="-r$V/mock.rb"
run(){ c=$1; name=$2; R=$(mktemp -d $V/t/w.XXXX); cp -R $V/$c/scripts $R/; mkdir -p $R/assets/images/books $R/assets/images/music; B=$R/assets/images/books; export MLOG=$R/log; : >$MLOG
 case $name in
 burst) printf OLD >$B/pre.png; touch -t 202001010000 $B/pre.png; MSLEEP=1.5 ruby $R/scripts/watch_images.rb >$R/out 2>&1 & p=$!; sleep 2; for i in 1 2 3 4 5; do printf NEW$i >$B/n$i.png; done; printf OLDM > $R/x; touch -t 201901010000 $R/x; mv $R/x $B/oldmtime.png; sleep 28;;
 restart) printf FRESH >$B/pre.png; ruby $R/scripts/watch_images.rb >$R/out 2>&1 & p=$!; sleep 4; echo "  $c restart after start: $(cat $B/pre.png)"; printf SAVE2 >$B/pre.png; sleep 14;;
 broken) ln -s /nonexistent/zz $B/link.png; ruby $R/scripts/watch_images.rb >$R/out 2>&1 & p=$!; sleep 3; printf NEW >$B/a.png; sleep 8;;
 fail) SHRINK=429 ruby $R/scripts/watch_images.rb >$R/out 2>&1 & p=$!; sleep 3; printf NEW >$B/a.png; sleep 9;;
 esac
 kill -0 $p 2>/dev/null && alive=yes || alive=no; kill $p 2>/dev/null; wait $p 2>/dev/null
 echo "$c $name alive=$alive shrink_requests=$(grep -c shrink $MLOG) files: $(cd $B; for f in *.png; do printf '%s=%s ' $f "$(cat $f 2>/dev/null)"; done) :: $(grep -i -m2 'error\|enoent' $R/out)"; }
for c in ec5d20c cb16ff3; do for n in burst restart broken fail; do run $c $n & done; done; wait
````

### t_during.sh

````text
V=$1; export TINYPNG_API_KEY=fake RUBYOPT="-r$V/mock.rb"; R=$(mktemp -d $V/t/d.XXXX); cp -R $V/cb16ff3/scripts $R; mkdir -p $R/assets/images/books $R/assets/images/music; B=$R/assets/images/music; export MLOG=$R/log; :>$MLOG
MSLEEP=2 ruby $R/scripts/watch_images.rb >$R/out 2>&1 & p=$!; sleep 3; printf V1 >$B/a.png; until grep -q shrink $MLOG; do sleep .1; done; sleep .5; printf V2 >$B/a.png; sleep 14; kill $p; echo "during: final=$(cat $B/a.png) backups=$(cat $B/*.backup | tr '\n' ' ') shrink=$(grep -c shrink $MLOG)"; grep -E '✓|✗' $R/out
````

### t_hook.sh

````text
V=$1; SRC=$2; for c in ec5d20c cb16ff3; do for s in 429 ok; do R=$(mktemp -d $V/t/h.XXXX); cd $R; git init -q .; git config user.name t; git config user.email t@invalid; cp -R $V/$c/scripts .; mkdir -p assets/images/books; cp $SRC/.git/hooks/pre-commit .git/hooks/
printf STAGED > assets/images/books/a.png; git add assets; [ $s = 429 ] && { printf UNSTAGED > assets/images/books/a.png; export SHRINK=429; } || unset SHRINK
TINYPNG_API_KEY=fake RUBYOPT="-r$V/mock.rb" git commit -qm x >out 2>&1; echo "$c hook $s: committed=$(git show HEAD:assets/images/books/a.png) :: $(grep Compressed out)"; done; done
````

### t_setup.sh

````text
V=$1; unset TINYPNG_API_KEY
for c in ec5d20c cb16ff3; do for loc in en_US.UTF-8 C; do d=$(mktemp -d $V/t/s.XXXX); cd $d; printf 'A=\xe9x\r\nTINYPNG_API_KEY=old\nB=\xed\x95\x9c\nexport TINYPNG_API_KEY=old2\n#c\nLAST=1' > .env
echo newkey | LC_ALL=$loc /bin/bash $V/$c/scripts/setup_local_compression.sh >out 2>&1; rc=$?
printf 'A=\xe9x\r\nB=\xed\x95\x9c\n#c\nLAST=1\nexport TINYPNG_API_KEY=newkey\n' > exp; cmp -s .env exp && r=exact || r=DIFFERS; echo "$c LC_ALL=$loc rc=$rc .env=$r"; done; done
````

### t_pipe.sh

````text
set -euo pipefail
sleep 60 & A=$!; sleep 60 & B=$!
running() { [ -n "$1" ] && jobs -pr | grep -qx "$1"; }
bad=0; for i in {1..3000}; do running $A || bad=$((bad+1)); running $B || bad=$((bad+1)); done
echo "false negatives of 6000: $bad"; kill $A $B
````

### p2.sh

````text
set -euo pipefail
sleep 90 & A=$!; sleep 90 & B=$!
running() { [ -n "$1" ] && jobs -pr | grep -x "$1" >/dev/null; }
bad=0; for i in {1..6000}; do running $A || bad=$((bad+1)); running $B || bad=$((bad+1)); done
echo "without -q: false negatives of 12000: $bad"; kill $A $B
````

### p3.sh

````text
V=$1; N=$2; R=$(mktemp -d $V/t/f.XXXX); mkdir $R/bin $R/scripts $R/stub; cp $V/cb16ff3/bin/serve $R/bin/
echo 'import time; time.sleep(40)' > $R/scripts/edit_server.py
printf '#!/usr/bin/env python3\nimport signal,time,sys\nsignal.signal(2,lambda *a:(time.sleep(1),open("%s/clean","w"),sys.exit(0)))\ntime.sleep(40)\n' $R > $R/stub/ruby; chmod +x $R/stub/ruby
printf '#!/bin/bash\necho x >> %s/n\n[ $(wc -l < %s/n) -eq %s ] && { cat >/dev/null; exit 1; }\nexec /usr/bin/grep "$@"\n' $R $R $N > $R/stub/grep; chmod +x $R/stub/grep
PATH=$R/stub:$PATH /bin/bash $R/bin/serve >/dev/null 2>&1 & p=$!; sleep 2; s=$(date +%s); kill -TERM $p; sleep 8; kill -0 $p 2>/dev/null && st="STILL RUNNING after 8 s" || st="stopped"; kill -TERM $p 2>/dev/null; sleep 1; kill -0 $p 2>/dev/null && st="$st, second TERM ignored"
[ -e $R/clean ] && c=yes || c=no; echo "false negative on call $N: serve $st; Jekyll stub finished its INT handler: $c; children: $(ps -o command= -p $(pgrep -P $p | paste -sd, -) 2>/dev/null | sed "s#$V##g" | cut -c1-90 | tr '\n' '|')"
pkill -KILL -P $p 2>/dev/null; kill -KILL $p 2>/dev/null; wait 2>/dev/null
````

### p4.sh

````text
set -uo pipefail
sleep 90 & A=$!; sleep 90 & B=$!; : > $1
for i in {1..6000}; do for x in $A $B; do jobs -pr | grep -qx "$x"; s="${PIPESTATUS[*]}"; [ $x = $A ] && w=writer || w=jekyll; echo "$w-position: jobs/grep status $s" >> $1; done; done
kill $A $B; sort $1 | uniq -c
````

### t_edit.py

````text
import subprocess,socket,json,time,sys,os,pathlib,threading
V=pathlib.Path(sys.argv[1]);SRC=sys.argv[2]
def setup(c,port,env):
    d=V/f"{c}-{port}";(d/"scripts").mkdir(parents=True,exist_ok=True);(d/"_music").mkdir(exist_ok=True)
    s=subprocess.run(["git","-C",SRC,"show",f"{c}:scripts/edit_server.py"],capture_output=True,text=True).stdout
    (d/"scripts/edit_server.py").write_text(s.replace('"127.0.0.1", 4001',f'"127.0.0.1", {port}'))
    p=subprocess.Popen([sys.executable,str(d/"scripts/edit_server.py")],env={**os.environ,**env},stdout=subprocess.DEVNULL,stderr=subprocess.PIPE);
    time.sleep(1.2);return d,p
ORIG="---\ntitle: 한국\n---\n## Lyrics\nold\n\n## Inspiration\n은혜 é\n"
def req(port,body,cl=None,trickle=0,wait=15):
    s=socket.create_connection(("127.0.0.1",port));s.settimeout(wait);t=time.time()
    h=f"POST /api/section HTTP/1.1\r\nHost: 127.0.0.1:{port}\r\nOrigin: http://localhost:4000\r\nContent-Type: application/json\r\nContent-Length: {cl if cl is not None else len(body)}\r\n\r\n".encode()
    s.sendall(h)
    if trickle:
        n=len(body)//trickle+1
        for i in range(0,len(body),n): s.sendall(body[i:i+n]);time.sleep(4)
    else: s.sendall(body)
    try:
        r=b""
        while (x:=s.recv(4096)): r+=x
        out=r.split(b"\r\n")[0].decode()+" "+r.split(b"\r\n\r\n")[-1].decode() if r else "closed, no reply"
    except Exception as e: out=type(e).__name__
    return out,round(time.time()-t,1)
for c,port,env in [("7270188",4931,{}),("cb16ff3",4932,{}),("cb16ff3",4933,{"LC_ALL":"en_US.ISO8859-1","PYTHONUTF8":"0"})]:
    d,p=setup(c,port,env);f=d/"_music/s.md"
    def t(name,body,**k):
        f.write_text(ORIG,encoding="utf-8");r=req(port,body,**k);print(c,env.get("LC_ALL",""),name,r,"unchanged" if f.read_bytes()==ORIG.encode() else f"changed size={f.stat().st_size} tail={f.read_bytes().decode()[-40:]!r}",flush=True)
    B=lambda s:json.dumps({"slug":"s","section":"Lyrics","content":s}).encode()
    t("surrogate",B("x\ud83d"));t("surrogate pair ok",B("😀 주님"));t("korean",B("abc\n사랑"))
    if port==4932: t("short body",B("zz"),cl=len(B("zz"))+50); t("body in 3 parts, 4 s apart",B("slow"),trickle=3)
    s=socket.create_connection(("127.0.0.1",port));s.settimeout(5);s.sendall(f"GET /api/section?slug=s&section=Inspiration HTTP/1.1\r\nHost: 127.0.0.1:{port}\r\n\r\n".encode());r=b""
    try:
        while (x:=s.recv(4096)): r+=x
        print(c,env,"GET",json.loads(r.split(b"\r\n\r\n")[1]),flush=True)
    except Exception as e: print("GET",e,r)
    p.terminate();e=p.stderr.read().decode();print("   stderr:",[l for l in e.splitlines() if "Error" in l])
````

### t_serve.py

````text
# kill is replaced by a logging function (exported) that records whether the target is a live child of serve
import subprocess,os,sys,time,signal,pathlib,itertools
V=pathlib.Path(sys.argv[1]);SRC=sys.argv[2]
def go(c,bash,case):
    d=V/f"serve-{c}-{bash.replace('/','_')}-{case}";(d/"bin").mkdir(parents=True,exist_ok=True);(d/"scripts").mkdir(exist_ok=True)
    (d/"bin/serve").write_text(subprocess.run(["git","-C",SRC,"show",f"{c}:bin/serve"],capture_output=True,text=True).stdout)
    (d/"scripts/edit_server.py").write_text("import sys,time\n"+("sys.exit(1)" if case=="writer_dead" else "time.sleep(60)"))
    (d/"stub").mkdir(exist_ok=True);j=d/"stub/ruby"
    j.write_text("#!/usr/bin/env python3\nimport signal,time,sys\n"+{"jekyll_exits":"time.sleep(1);sys.exit(3)","ignores_int":"signal.signal(2,signal.SIG_IGN);time.sleep(60)"}.get(case,"signal.signal(2,lambda *a:(time.sleep(1),sys.exit(0)))\ntime.sleep(60)"));j.chmod(0o755)
    (d/"env.sh").write_text('kill() { echo "kill $* alive=$(ps -o pid= -p "${@: -1}" | tr -d " ")" >> "$KLOG"; builtin kill "$@"; }\n')
    k=d/"klog";k.write_text("")
    p=subprocess.Popen([bash,str(d/"bin/serve")],env={**os.environ,"PATH":f"{d/'stub'}:{os.environ['PATH']}","BASH_ENV":str(d/"env.sh"),"KLOG":str(k)},start_new_session=True,stderr=subprocess.PIPE,stdout=subprocess.DEVNULL)
    time.sleep(2);t=time.time()
    if case!="jekyll_exits": p.send_signal(signal.SIGTERM) if case!="ctrl_c" else os.killpg(p.pid,2)
    try: rc=p.wait(12)
    except subprocess.TimeoutExpired: rc="HANG"
    left=subprocess.run(["pgrep","-g",str(p.pid)],capture_output=True,text=True).stdout.split()
    print(c,bash,case,"rc",rc,"stop",round(time.time()-t,1),"left",left,"kills",[l for l in k.read_text().splitlines()][:3],"n",len(k.read_text().splitlines()),"stderr",p.stderr.read().decode()[-120:] if not left else "",flush=True)
    if left: os.killpg(p.pid,9)
import concurrent.futures as cf
B=[b for b in ("/bin/bash","/opt/homebrew/bin/bash","/usr/local/bin/bash") if os.path.exists(b)]
with cf.ThreadPoolExecutor(12) as e:
    list(e.map(lambda a:go(*a),itertools.product(["7270188","cb16ff3"],B,["writer_dead","normal_term","ctrl_c","jekyll_exits","ignores_int"])))
````
