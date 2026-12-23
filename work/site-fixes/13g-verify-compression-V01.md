---
task: site-fixes
chunk: "13g verify compression"
version: V01
description: Independent check of contracts 13c and 13d (image compression scripts)
status: done
created: "2026-12-23 11:38:08 PST"
started: "2026-12-23 11:38:08 PST"
finished: "2026-12-23 11:42:57 PST"
produced_by: verifier workflow agent, claude-opus-5-6; tool Bash; session, run and agent IDs not available to the agent
inputs: |
  scripts/compress_images.rb sha256 2e14a699f4c049a1ed9849b48eec40702194bbd22bf1dc4985ea0e810156ca02
  scripts/watch_images.rb sha256 f859334711e4cbc0911a70f93fee3d1b22ebdaa86d798332230bcdea0335ec0e
  scripts/compress_images.sh sha256 217b5aff6a1b482e22868bf63d2d6c819b9ac960819ae5878abb59101b9086f7
  scripts/setup_local_compression.sh sha256 1fedf8a4137efc690e15f9015dce9e2f916fd9d1df2153bafacede20696c2546
  scripts/README.md sha256 cf41afb3c418d9a6f622f2464230b5d816366bbbbbbf58d83a0a6c82c3185b9c
  work/site-fixes/13-contracts-V01.md sha256 784f934f3aa049b952f28d921d2c95029e08ad108dd576b19fa98334f2941ef8
  Scripts are uncommitted working-tree changes compared with cca2280; the contract is in commit 0a7ea62.
  https://tinypng.com/developers/reference (one GET, HTTP 200)
method: |
  Copied new and cca2280 scripts to a scratch folder; ran own tests with a mocked Net::HTTP and a mock curl; ran the
  real pre-commit hook in a scratch repository. Test sources and output are below. The prompt is in the workflow script.
verification: This file is the verification of 13c and 13d; it has not been checked by another agent.
limits: |
  See "Not checked". This record was written at the start and at the end, not after every check as the brief asked.
  The work took longer than 5 minutes if finished minus started exceeds that; one test waited 2 minutes on a watcher.
supersedes: none
---

# VERDICT UP FRONT

7 of 8 contract items hold. 13c.4 holds for saves made after compression ends and does not hold for a save made while the compressor runs. 9 defects were reproduced: 5 introduced or made reachable by the change, 4 older or outside it. The TinyPNG reference confirms that the resize reply is the image itself. Andon-cord: 13c.4 is not met as written; correct the watcher and compressor, or have the Director narrow the contract to exclude saves during compression.

## Contract items

- HOLDS: 13c.1 resize reply body is written; no JSON parse, no second download; no-resize download unchanged. Public reference (GET, HTTP 200): POST /output/... returns HTTP 200, Content-Type image/jpeg, [binary]. Mock test: written bytes ffd80052530d0a6f726967 equal the reply (NUL and CRLF kept); log shows only POST /shrink and POST /output/zz9. A path without /books/ or /music/ wrote the downloaded bytes.
- HOLDS: 13c.2 failed resize keeps the compressed image without resize. Resize 422: the image became the downloaded bytes and the backup held the original. Resize 422 plus download 503: image unchanged.
- HOLDS: 13c.3 an existing .backup is never overwritten with different content; further originals get a distinct name ending in .backup. Three runs on "My Book (v2) é.jpg" left .backup (first original), .2.backup and .3.backup.
- DOES NOT HOLD: 13c.4 watcher handles each save once, ignores its own output, handles a later save. Holds for saves made after compression ends: one save gave 1 compression, and a later save by rename gave 1 more. Does not hold for a save made while the compressor runs: 1 compression for 2 saves in both timings tested (during the request, and after the image write but before the watcher reads the mtime).
- HOLDS: 13d.1 compress_images.sh parses and runs under /bin/bash 3.2 with and without arguments, reports an empty folder. bash -n passes; empty folder prints "No images found", rc 0; runs with and without an argument on "two  words & $x.jpg" returned 0. The cca2280 script has a syntax error at line 86.
- HOLDS: 13d.2 failed download never replaces the image; an existing different .backup is not overwritten. HTTP 500 with a body, connection cut after partial data (curl exit 18), and an empty 200 reply: image unchanged, no .download file left. Existing .backup OLDER kept; NEWIMG saved as .2.backup.
- HOLDS: 13d.3 setup keeps other .env lines, replaces only the key line, no scripts/pre-commit copy advice, claims automatic compression only with the hook installed. Other keys, a commented key line, MY_TINYPNG_API_KEY, the export prefix, a last line without newline and mode 600 were kept. Key a\b&c/d|e$f"g%h=i\n#j was stored literally. Without an executable hook there is no claim. The claim made with the hook installed can still be false; see defects.
- HOLDS: 13d.4 README contains no command that overwrites .env. grep for .env in scripts/README.md: the only write is printf ... >> .env at line 70.

## Defects

1. `scripts/watch_images.rb:68-70`: A save that lands after the compressor writes the image and before the watcher reads its mtime is recorded as processed, so it is not compressed until the next save.
   - True: reproduced. Introduced by change: True.
   - Matters: Low to moderate: the window is short (compressor process exit) and the image content is kept, but it stays uncompressed with no message.
   - Evidence: Mock wrote E2 50 ms after the image write: new code 1 compression and after.jpg = E2 (uncompressed); cca2280 watcher 2 compressions.
   - Suggested fix: Have the compressor report the mtime or hash of what it wrote, and record that value instead of the mtime read after exit.
2. `scripts/compress_images.rb:36,93-103`: A save made during the API request is overwritten on disk by the compressed older image. The newer save remains only in the .backup file, and the watcher does not handle it.
   - True: reproduced. Introduced by change: True.
   - Matters: Moderate: the site image is the older version while the script reports success. It needs a second save within the request time.
   - Evidence: Input D1, D2 saved during the request: during.jpg = ffd80052530d0a4431 (contains D1), during.jpg.backup = D2, 1 compression. At cca2280 the live file stayed D2, because its resize path always failed at the JSON parse. The code order is older; for book and music images the overwrite is reachable only since the resize fix.
   - Suggested fix: Before writing, compare the file with image_data; if it differs, do not write and let the watcher process it again. Write the backup from image_data.
3. `scripts/compress_images.sh:33-53`: A save made during the API request is overwritten and is not in any backup, because the backup is taken before the request.
   - True: reproduced. Introduced by change: False.
   - Matters: Low to moderate: the newer save is lost, but this script is run by hand and has no watcher.
   - Evidence: FIRST, then SAVED-MEANWHILE written during the request: sd.png = tiny, sd.png.backup = FIRST. By reading, cca2280 had the same order, but that script did not parse.
   - Suggested fix: Before mv, check cmp -s "$image_path" "$backup_path"; if they differ, keep the image and return 1.
4. `scripts/setup_local_compression.sh:37-39 with .git/hooks/pre-commit:10-15,38`: With the key only in .env, setup says images are compressed on commit, but the hook does not export the key, so Ruby exits 1 and the image is committed uncompressed without a warning.
   - True: reproduced. Introduced by change: False.
   - Matters: Moderate: this is the normal result of running the setup script. "source .env" followed by the Ruby script fails for the same reason.
   - Evidence: Real hook in a scratch repository: committed content IMGDATA, 0 requests. With the key exported: compressed and re-staged. After source .env, Ruby printed "TINYPNG_API_KEY environment variable is not set".
   - Suggested fix: Write "export TINYPNG_API_KEY=..." in setup and README, or use set -a around source in the hook (the hook is outside the contract and not in git).
5. `scripts/README.md:113 and .gitignore`: README says .backup files are ignored by git; they are not. Repeated compression now adds .2.backup, .3.backup and so on, so more untracked files can be committed to this public repository.
   - True: reproduced. Introduced by change: False.
   - Matters: Low to moderate: git add on the image folder would publish the originals. No .backup file is tracked now.
   - Evidence: git check-ignore on x.jpg.backup: not ignored. Three Ruby runs created three backups. The false README line is older; the extra files are required by contracts 13c.3 and 13d.2.
   - Suggested fix: Add *.backup and *.backup.download to .gitignore.
6. `scripts/compress_images.sh:27-33`: When the shrink request fails, a .backup copy of the unchanged image remains.
   - True: reproduced. Introduced by change: True.
   - Matters: Low: one extra file per failed image; a retry reuses it.
   - Evidence: HTTP 401 and network error: image and .backup both keep-this. By reading, cca2280 moved the backup back over the image.
   - Suggested fix: Remove the backup on failure when this run created it.
7. `scripts/compress_images.sh:52`: If the image path is a symbolic link, mv replaces the link with a regular file and leaves the target uncompressed. The image also gets default permissions.
   - True: reproduced. Introduced by change: True.
   - Matters: Does not matter at present: assets/images has 0 tracked symbolic links.
   - Evidence: ln.png became a regular file, mode 644; target (mode 600) still TARGET.
   - Suggested fix: Use cat "$tmp" > "$image_path" && rm -f "$tmp".
8. `scripts/watch_images.rb:70`: If the image is deleted during compression, File.mtime raises; the watcher prints an error and waits 5 seconds.
   - True: reproduced. Introduced by change: True.
   - Matters: Low: the watcher continues, but the wait equals the 5-second detection limit, so another save in that time could be missed (inferred, not tested).
   - Evidence: Output: Error: No such file or directory @ rb_file_s_mtime.
   - Suggested fix: Record the mtime only if the file exists.
9. `scripts/setup_local_compression.sh:20-22`: A key with shell special characters is stored literally without quotes, so source .env fails or gives another value.
   - True: reproduced. Introduced by change: False.
   - Matters: Probably does not matter: the keys shown in the TinyPNG reference are alphanumeric.
   - Evidence: source .env printed: unexpected EOF while looking for matching quote; the key was empty. By reading, cca2280 also wrote it unquoted.
   - Suggested fix: Write the value in single quotes with escaping, or reject unexpected characters.

## Not checked

- The real TinyPNG service was not called; only the reply format in the public reference was checked.
- compress_images.sh does not find the URL when the JSON has a space after "url": (the reference prints it that way). Reproduced with a mock; whether the service sends that form is unknown. The extraction line is unchanged from cca2280.
- Webp and png decoding: mock bodies were short byte strings, not real images.
- Two compressors running on the same file at the same time.
- Linux and bash versions other than the macOS /bin/bash.
- Failure of the disk during a write.
- The implementers' test files were not run or reviewed.

## Output

The setup and hook output was read in the terminal and is quoted in the items above; src/setup.sh reproduces it.

### new.log

````text
##### new
== ruby name with spaces, 3 repeated runs, unchanged input after
1
1
1
tr: Illegal byte sequence
   My Book (v2) é.jpg = 
tr: Illegal byte sequence
   My Book (v2) é.jpg.2.backup = 
tr: Illegal byte sequence
   My Book (v2) é.jpg.3.backup = 
   My Book (v2) é.jpg.backup = original-A-0123456789
   3 POST api.tinify.com/output/zz9
   3 POST api.tinify.com/shrink
== ruby resizefail
  Using compressed image without resize
  ✓ Compressed: 10 bytes → 15 bytes (-50.0% reduction)
  Backup saved to: /private/tmp/claude-501/s/897870615757/scratchpad/v13g/run-new/i0A1/assets/images/music/a b.png.backup
tr: Illegal byte sequence
   a b.png = 
   a b.png.backup = orig-music
== ruby dlfail / bothfail / shrinkfail
  ✗ Error downloading compressed image: 503
   dlfail x.webp = keep-me
  ✗ Error downloading compressed image: 503
   bothfail x.webp = keep-me
  ✗ Error compressing image: 429 - {"error":"TooManyRequests"}
   shrinkfail x.webp = keep-me
== ruby no resize
tr: Illegal byte sequence
   p.jpeg = 
   p.jpeg.backup = plain-img
== ruby save during compression
tr: Illegal byte sequence
   sd.jpg = 
   sd.jpg.backup = SECOND
== sh parse
parse-ok
== sh empty
No images found in /private/tmp/claude-501/s/897870615757/scratchpad/v13g/run-new/i0A1/scripts/../assets/images/books
   rc=0
== sh spaces, repeated x3, no-arg
Found 1 image(s) to compress...

Compressing: /private/tmp/claude-501/s/897870615757/scratchpad/v13g/run-new/i0A1/scripts/../assets/images/books/two  words & $x.jpg
  ✓ Compressed: 14 bytes → 4 bytes (71.4% reduction)
  Backup saved to: /private/tmp/claude-501/s/897870615757/scratchpad/v13g/run-new/i0A1/scripts/../assets/images/books/two  words & $x.jpg.backup

Compression complete: 1/1 images compressed
   rc=0
Compressing: /private/tmp/claude-501/s/897870615757/scratchpad/v13g/run-new/i0A1/assets/images/books/two  words & $x.jpg
  ✓ Compressed: 4 bytes → 4 bytes (0.0% reduction)
  Backup saved to: /private/tmp/claude-501/s/897870615757/scratchpad/v13g/run-new/i0A1/assets/images/books/two  words & $x.jpg.2.backup
   rc=0
Compressing: /private/tmp/claude-501/s/897870615757/scratchpad/v13g/run-new/i0A1/assets/images/books/two  words & $x.jpg
  ✓ Compressed: 4 bytes → 4 bytes (0.0% reduction)
  Backup saved to: /private/tmp/claude-501/s/897870615757/scratchpad/v13g/run-new/i0A1/assets/images/books/two  words & $x.jpg.2.backup
   rc=0
   two  words & $x.jpg = tiny
   two  words & $x.jpg.2.backup = tiny
   two  words & $x.jpg.backup = original-shell
== sh dl500
Compressing: /private/tmp/claude-501/s/897870615757/scratchpad/v13g/run-new/i0A1/assets/images/books/dl500 f.png
  ✗ Error: download failed; image not changed
   rc=1
   dl500 f.png = keep-this
   dl500 f.png.backup = keep-this
== sh dlcut
Compressing: /private/tmp/claude-501/s/897870615757/scratchpad/v13g/run-new/i0A1/assets/images/books/dlcut f.png
  ✗ Error: download failed; image not changed
   rc=1
   dlcut f.png = keep-this
   dlcut f.png.backup = keep-this
== sh dlempty
Compressing: /private/tmp/claude-501/s/897870615757/scratchpad/v13g/run-new/i0A1/assets/images/books/dlempty f.png
  ✗ Error: download failed; image not changed
   rc=1
   dlempty f.png = keep-this
   dlempty f.png.backup = keep-this
== sh shrinkfail
Compressing: /private/tmp/claude-501/s/897870615757/scratchpad/v13g/run-new/i0A1/assets/images/books/shrinkfail f.png
  ✗ Error compressing image: HTTP 401
  Response: {"error":"x"}
   rc=1
   shrinkfail f.png = keep-this
   shrinkfail f.png.backup = keep-this
== sh neterr
Compressing: /private/tmp/claude-501/s/897870615757/scratchpad/v13g/run-new/i0A1/assets/images/books/neterr f.png
  ✗ Error compressing image: HTTP 000
  Response: 
   rc=1
   neterr f.png = keep-this
   neterr f.png.backup = keep-this
== sh pretty
Compressing: /private/tmp/claude-501/s/897870615757/scratchpad/v13g/run-new/i0A1/assets/images/books/pretty f.png
  ✗ Error: Could not extract output URL from response
   rc=1
   pretty f.png = keep-this
   pretty f.png.backup = keep-this
== sh backup exists different
   bk.png = tiny
   bk.png.2.backup = NEWIMG
   bk.png.backup = OLDER
== sh save during
   sd.png = tiny
   sd.png.backup = FIRST
== sh symlink and mode 600
    -rw-r--r--@ /assets/images/books/ln.png  
    -rw-------@ /other/t.png  
   t.png = TARGET
````

### wn.log

````text
#### watcher new
after save1: 1
after rename-save2: 2
tr: Illegal byte sequence
   one two.jpg = 
   one two.jpg.2.backup = S2
   one two.jpg.backup = S1
save during request: compressions 1
tr: Illegal byte sequence
   during.jpg = 
   during.jpg.backup = D2
save after write, before mtime read: compressions 1
   after.jpg = E2
   after.jpg.backup = E1
````

### wo.log

````text
#### watcher old
after save1: 1
after rename-save2: 2
   one two.jpg = S2
save during request: compressions 2
   during.jpg = D2
save after write, before mtime read: compressions 2
   after.jpg = E2
````

### extra.log

````text
== exact bytes
during.jpg: ffd80052530d0a4431
a b.png: ffd80043506f7269672d6d75736963
p.jpeg: ffd8004350706c61696e2d696d67
resize reply written: ffd80052530d0a6f726967
POST api.tinify.com/shrink
POST api.tinify.com/output/zz9
== source .env (plain key), then ruby compressor
Error: TINYPNG_API_KEY environment variable is not set.
Please set it with: export TINYPNG_API_KEY='your-api-key'
== awk key with special characters after source, bash
./.env: line 3: unexpected EOF while looking for matching `"'
./.env: line 7: syntax error: unexpected end of file
[]
== .backup ignored by git?
not ignored
tracked image symlinks: 0
tracked .backup: 0
== watcher, file deleted during compression

[11:40:12] Detected: d.jpg
Error: No such file or directory @ rb_file_s_mtime - /private/tmp/claude-501/s/897870615757/scratchpad/v13g/set/del.EnTS/scripts/../assets/images/books/d.jpg
 M MIGRATION_GUIDE.md
 M bin/serve
 M scripts/README.md
 M scripts/compress_images.rb
 M scripts/compress_images.sh
 M scripts/edit_server.py
 M scripts/migrate_to_github_io.sh
 M scripts/migrate_to_github_io_simple.sh
 M scripts/setup_local_compression.sh
 M scripts/split_lesson_titles.py
 M scripts/watch_images.rb
?? work/site-fixes/13a-edit-server-V01.md
?? work/site-fixes/13a-edit-server-V01.partial.json
?? work/site-fixes/13b-migration-and-lesson-titles-V01.md
?? work/site-fixes/13b-migration-and-lesson-titles-V01.partial.json
?? work/site-fixes/13c-ruby-compression-V01.md
?? work/site-fixes/13c-ruby-compression-V01.partial.json
?? work/site-fixes/13d-shell-compression-V01.md
?? work/site-fixes/13d-shell-compression-V01.partial.json
?? work/site-fixes/13e-verify-edit-server-V01.md
?? work/site-fixes/13f-verify-migration-and-titles-V01.md
?? work/site-fixes/13f-verify-migration-and-titles-V01.partial.json
?? work/site-fixes/13g-verify-compression-V01.md
?? work/site-fixes/test_compress_ruby.rb
?? work/site-fixes/test_compress_shell.sh
?? work/site-fixes/test_edit_server.py
?? work/site-fixes/test_split_titles.py
.rw-r--r--@  273 jnskm 2026-12-23 11:38 13g-verify-compression-V01.md
2026-12-23 11:42:14 PST
````

## Test sources

### src/mock.rb

````
require 'net/http'; require 'json'; require 'digest'
class Net::HTTP
  R=Struct.new(:code,:body)
  def request(q,*)
    File.open(ENV['MLOG'],'a'){|f|f.puts "#{q.method} #{address}#{q.path}"}
    if q.path=='/shrink'
      raise "unexpected host" unless address=='api.tinify.com'
      $sent=q.body
      if (s=ENV['SAVE_DURING']) && File.exist?(s); d=File.read(s); File.delete(s); sleep 0.3; File.binwrite(ARGV[0],d); end
      return R.new('429','{"error":"TooManyRequests"}') if ENV['M']=='shrinkfail'
      return R.new('201',{output:{url:'https://api.tinify.com/output/zz9'}}.to_json)
    end
    if q.method=='POST'
      return R.new('422','bad') if %w[resizefail bothfail].include?(ENV['M'])
      return R.new('200',"\xFF\xD8\x00RS\r\n".b+$sent[0,12])
    end
    %w[dlfail bothfail].include?(ENV['M']) ? R.new('503','busy') : R.new('200',"\xFF\xD8\x00CP".b+$sent[0,12])
  end
end
if (s=ENV['SAVE_AFTER']) && $0.end_with?('compress_images.rb')
  at_exit{ if File.exist?(s); d=File.read(s); File.delete(s); sleep 0.05; File.binwrite(ARGV[0],d); end }
end
````

### bin/curl

````
#!/bin/bash
out=; url=; data=
while [ $# -gt 0 ]; do case "$1" in -o) out="$2"; shift;; -w|--user) shift;; --data-binary) data="${2#@}"; shift;; http*) url="$1";; esac; shift; done
echo "$url" >> "$MLOG"
case "$url" in
*/shrink) [ -f "$data" ] || exit 26
 [ -n "$SAVE_DURING" ] && printf 'SAVED-MEANWHILE' > "$data"
 [ "$M" = neterr ] && { printf '\n000'; exit 6; }
 [ "$M" = shrinkfail ] && { printf '{"error":"x"}\n401'; exit 0; }
 [ "$M" = pretty ] && { printf '{\n "output": {\n "url": "https://api.tinify.com/output/q1"\n }\n}\n201'; exit 0; }
 printf '{"input":{"size":9},"output":{"size":4,"url":"https://api.tinify.com/output/q1"}}\n201';;
*) case "$M" in dl500) printf 'ERRPAGE' > "$out"; printf 500;; dlcut) printf 'HAL' > "$out"; printf 200; exit 18;; dlempty) : > "$out"; printf 200;; *) printf 'tiny' > "$out"; printf 200;; esac;;
esac
````

### src/run.sh

````
#!/bin/bash
# usage run.sh new|old
T=/private/tmp/claude-501/s/897870615757/scratchpad/v13g; V=$1; W=$T/run-$V; mkdir -p $W; W=$(mktemp -d $W/XXXX)
export TINYPNG_API_KEY=mock MLOG=$W/log; : > $MLOG
export PATH=$T/bin:$PATH
mkdir -p $W/scripts "$W/assets/images/books" $W/assets/images/music $W/other; cp $T/$V/scripts/* $W/scripts/
B=$W/assets/images/books; MU=$W/assets/images/music
show(){ for f in "$1"*; do printf '   %s = %s\n' "${f##*/}" "$(head -c 60 "$f" | cat -v | tr '\n' '|')"; done; }
rb(){ RUBYOPT="-r$T/src/mock.rb" ruby $W/scripts/compress_images.rb "$@"; }
echo "##### $V"; echo "== ruby name with spaces, 3 repeated runs, unchanged input after"
f="$B/My Book (v2) é.jpg"; printf 'original-A-0123456789' > "$f"; for i in 1 2 3; do rb "$f" | grep -c '✓'; done; show "$f"; cat $MLOG | sort | uniq -c
echo "== ruby resizefail"; f="$MU/a b.png"; printf 'orig-music' > "$f"; M=resizefail rb "$f" | tail -3; show "$f"
echo "== ruby dlfail / bothfail / shrinkfail"; for m in dlfail bothfail shrinkfail; do d=$W/other; [ $m = bothfail ] && d=$B; f="$d/$m x.webp"; printf 'keep-me' > "$f"; M=$m rb "$f" | tail -1; show "$f"; done
echo "== ruby no resize"; f=$W/other/p.jpeg; printf 'plain-img' > $f; rb $f >/dev/null; show $f
echo "== ruby save during compression"; f="$B/sd.jpg"; printf 'FIRST' > $f; printf 'SECOND' > $W/sv; SAVE_DURING=$W/sv rb $f > /dev/null; show $f
echo "== sh parse"; /bin/bash -n $W/scripts/compress_images.sh && echo parse-ok
rm -f "$B"/* ; sh1(){ /bin/bash $W/scripts/compress_images.sh "$@"; echo "   rc=$?"; }
echo "== sh empty"; sh1
echo "== sh spaces, repeated x3, no-arg"; f="$B/two  words & \$x.jpg"; printf 'original-shell' > "$f"; sh1; sh1 "$f"; sh1 "$f"; show "$f"
for m in dl500 dlcut dlempty shrinkfail neterr pretty; do echo "== sh $m"; f="$B/$m f.png"; printf 'keep-this' > "$f"; M=$m sh1 "$f"; show "$f"; done
echo "== sh backup exists different"; f=$B/bk.png; printf NEWIMG > $f; printf OLDER > $f.backup; sh1 $f >/dev/null; show $f
echo "== sh save during"; f=$B/sd.png; printf FIRST > $f; SAVE_DURING=1 sh1 $f >/dev/null; show $f
echo "== sh symlink and mode 600"; printf TARGET > $W/other/t.png; chmod 600 $W/other/t.png; ln -s ../../../other/t.png $B/ln.png; sh1 $B/ln.png >/dev/null; ls -l $B/ln.png $W/other/t.png | awk '{print "   ",$1,$9,$10,$11}' | sed "s#$W##g"; show $W/other/t.png
````

### src/setup.sh

````
#!/bin/bash
T=/private/tmp/claude-501/s/897870615757/scratchpad/v13g; S=$T/new/scripts/setup_local_compression.sh; unset TINYPNG_API_KEY
t(){ D=$(mktemp -d $T/set/XXXX); cd $D; }
K='a\b&c/d|e$f"g%h=i\n#j'
t; printf '# c\nOTHER_ONE="x y"\nexport TINYPNG_API_KEY=old\nMY_TINYPNG_API_KEY=keep\n#TINYPNG_API_KEY=commented\nLAST=no newline' > .env; chmod 600 .env
printf '%s\n' "$K" | /bin/bash $S > out; echo "rc=$?"; cat .env; stat -f 'mode %Lp' .env; grep -qF "TINYPNG_API_KEY=$K" .env && echo key-literal-ok; tail -4 out
echo "== key absent, no trailing newline"; t; printf 'A=1\nB=2' > .env; echo k1 | /bin/bash $S >/dev/null; cat .env
echo "== no .env"; t; echo k1 | /bin/bash $S >/dev/null; cat .env
echo "== rerun"; echo k2 | /bin/bash $S >/dev/null; cat .env
echo "== empty key"; echo | /bin/bash $S | tail -1; cat .env
echo "== non-executable hook"; t; mkdir -p .git/hooks; touch .git/hooks/pre-commit; echo k | /bin/bash $S | grep -iE 'hook|automatic|cp '
echo "== exec hook, .env-only key: does the real hook compress?"; t; git init -q .; git config user.email a@b; git config user.name t; mkdir -p scripts "assets/images/books"; cp $T/new/scripts/compress_images.rb scripts/; cp $T/src/hook .git/hooks/pre-commit; chmod +x .git/hooks/pre-commit
echo k9 | /bin/bash $S | grep -iE 'hook|automatic'; export MLOG=$PWD/log RUBYOPT=-r$T/src/mock.rb; : > log
printf IMGDATA > assets/images/books/a.jpg; git add assets; git commit -qm x; echo "committed: $(git show HEAD:assets/images/books/a.jpg)"; echo "requests: $(wc -l < log)"
printf IMGDATA2 > assets/images/books/b.jpg; git add assets; TINYPNG_API_KEY=k git commit -qm y; echo "exported key, committed: $(git show HEAD:assets/images/books/b.jpg | cat -v)"; git status --short
````

### src/watch.sh

````
#!/bin/bash
T=/private/tmp/claude-501/s/897870615757/scratchpad/v13g; V=$1; W=$(mktemp -d $T/set/w$V.XXXX); mkdir -p $W/scripts $W/assets/images/{books,music}; cp $T/$V/scripts/*.rb $W/scripts/
export TINYPNG_API_KEY=mock MLOG=$W/log RUBYOPT=-r$T/src/mock.rb SAVE_DURING=$W/sd SAVE_AFTER=$W/sa; : > $MLOG
B=$W/assets/images/books; ruby $W/scripts/watch_images.rb > $W/out 2>&1 & P=$!
n(){ grep -c 'POST.*shrink' $MLOG; }; sleep 1
show(){ for f in "$1"*; do printf '   %s = %s\n' "${f##*/}" "$(cat -v "$f" | tr '\n' '|')"; done; }
echo "#### watcher $V"; f="$B/one two.jpg"; printf S1 > "$f"; sleep 8; echo "after save1: $(n)"
printf S2 > "$f.tmp"; mv "$f.tmp" "$f"; sleep 8; echo "after rename-save2: $(n)"; show "$f"
a=$(n); g=$B/during.jpg; printf D2 > $W/sd; printf D1 > $g; sleep 8; echo "save during request: compressions $(( $(n)-a ))"; show $g
a=$(n); g=$B/after.jpg; printf E2 > $W/sa; printf E1 > $g; sleep 8; echo "save after write, before mtime read: compressions $(( $(n)-a ))"; show $g
kill $P; wait $P 2>/dev/null
````
