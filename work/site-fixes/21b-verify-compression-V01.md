---
task: site-fixes
chunk: 21b-verify-compression
version: V01
description: Independent check of commits 20c and 20d (image compression scripts)
status: done
created: "2026-12-23 11:55:26 PST"
started: "2026-12-23 11:55:26 PST"
finished: "2026-12-23 11:59:36 PST"
produced_by: verifier workflow agent, claude-opus-5-6; tools Bash and StructuredOutput; session, run and agent IDs not available to the agent
inputs: |
  scripts/compress_images.rb sha256 27a1e0f0ced23474030f1e1018244c14bd90fbf72fda535ab9c9c4840cc2f6c6 (commit 3f232b4)
  scripts/watch_images.rb sha256 50889a141c2b20a4a5301700e5b422c23e5b743cc1e7199009f988ffdb719f62 (commit 3f232b4)
  .gitignore sha256 6d6f779688fa9c2dc1c729579e11594b2bab6cc6f992030881d995c0771e5dcf (commit 3f232b4)
  scripts/compress_images.sh sha256 3bbd18413fcd43bfb64834faa00994fd8bd26c78684eacbb00d577f2d02ba73d (commit ec5d20c)
  scripts/setup_local_compression.sh sha256 0926bd34c0023bd0c7c31b7b0fd6b4bf82f6561d9e116a063eee047e2b144b27 (commit ec5d20c)
  scripts/README.md sha256 2e2c508c2409ec7b9e97b376d2511c32185e8e2b12bb1add30fd8a7cfdea0fef (commit ec5d20c)
  .git/hooks/pre-commit sha256 dbb29c0ba37ddfc020eff7741e0aa4228042bf611a04189978f4e995cd625f6c (commit not in git)
  work/site-fixes/13g-verify-compression-V01.md sha256 98f7f3a46a708104f367d5c4a2ceb24dab7ce78a013ee67a0a608cac3bcc3034 (commit a231afe)
  work/site-fixes/13h-review-clarity-V01.md sha256 de12df9df726277a525656960be95210db5225020ee1aaf9b99ab29023bc82f4 (commit a231afe)
method: |
  Copied the scripts to /private/tmp/claude-501/s/897870615757/scratchpad/v21b; ran new tests with a mocked Net::HTTP and a mock curl;
  ran the installed hook in two clones at ec5d20c. Test sources and output are below. The prompt is in the workflow script.
verification: This file is the verification of 20c and 20d; it has not been checked by another agent.
limits: |
  See "Not checked". The record was written at the start, once in between and at the end, not after every check as the
  brief asked. In the first hook run setup failed on a Latin-1 byte, so its key was not the one from setup; the second
  hook run used a key written by setup and is the one reported.
supersedes: none
---

## VERDICT UP FRONT

Not ready as committed. 20d broke contract 13d.2: compress_images.sh now installs a partly downloaded image and reports success when the connection drops after a 200 status. The original stays in .backup. The other defects from 13g that these commits target are corrected in the cases tested, except that a save in the short gap between the last comparison and the rename is lost. The watcher skips files first seen more than 5 seconds after their save, for example when several covers are saved together. With a key written by the setup script, the hook now runs and commits book covers at 300x450 and music covers at 300x300. Andon-cord: pulled for 13d.2 until the curl exit status is checked again.

## Claims

- HOLDS: No original image is lost in repeated runs. Ruby: 4 runs, original restored, 5th run. Shell: 3 runs. The first original stayed in .backup; later inputs went to .2/.3/.4.backup.
- HOLDS: No original image is lost when requests fail. Ruby: 401, connection reset, HTML reply, invalid JSON, resize timeout, resize 500 with download 404 or timeout: image unchanged. Shell: network error, 429, 403, empty reply: image unchanged. Where a bad body replaced the image (Ruby empty 200 reply, shell cut download) the original was in .backup; see defects.
- HOLDS: No image is lost with spaces and special characters in names. Names "Mom's  (new) é & $x.PNG" (Ruby) and "it's a  $b (2) é.png" (shell) in every test. The hook skips names with spaces; see defects.
- HOLDS: No original image is lost when a run is interrupted. SIGKILL during the backup write, during the .new.backup write, before the rename (Ruby) and during the download (shell): image intact; the next run kept the full original in a backup. Power loss was not tested.
- DOES NOT HOLD: No image is lost when saved during compression. Saves during the shrink request (both scripts) and during the download (shell) were kept. A save forced between the last comparison and the rename was overwritten and is in no backup, in both scripts. The gap is short.
- DOES NOT HOLD: The watcher compresses each save once, and also a save made during compression. One file: 1 save gave 1 compression; a save plus a save during its request brought the total to 3, as required. Five files saved together with 3 s per request: 2 of 5 compressed, 3 never compressed and no message.
- HOLDS: All other .env lines are kept. cmp with an independently built expected file: CRLF, quotes, a two-line value, UTF-8, a commented key, MY_TINYPNG_API_KEY, blank line, last line without newline; mode 600 kept; symbolic link kept. With a Latin-1 byte awk fails, .env is unchanged and the key is not saved.
- HOLDS: .gitignore's *.backup rule hides no tracked file. git ls-files -ci -x '*.backup': 0. No .backup path in any branch or remote ref. After hook runs, git add -A staged no backup.
- HOLDS: Installed hook with a key written by setup: images are compressed and re-staged. Clone at ec5d20c, mocked API. Requests: cover 300x450 for books (source 1000x1499), cover 300x300 for music (source 1080x1080), no resize elsewhere. Committed sizes: 300x450, 300x300, 800x700 unchanged. 'zz sp.png' was committed at 1080x1080 with no request; an uppercase .PNG was also skipped. With the pre-20d line without export: 0 requests.

## Defects

1. `scripts/compress_images.sh:50-54`: The exit status of the download curl is no longer checked. A connection cut after status 200 leaves a partial file, which replaces the image and is reported as compressed.
   - True: reproduced. Introduced by change: True.
   - Matters: Yes, moderate: a broken image can be published after a success message; violates contract 13d.2. The original is in .backup. The parent commit returns 1 and keeps the image in the same test.
   - Suggested fix: Use: if ! download_code=$(curl ...) || [ "$download_code" != 200 ] || [ ! -s "$tmp" ]; then ... Add a test with curl exit 18 and code 200.
2. `scripts/watch_images.rb:64-66`: A file first seen more than 5 seconds after its save is never compressed. This occurs when other files are compressed first; it also applies to an existing file that the watcher has not yet processed.
   - True: reproduced. Introduced by change: False.
   - Matters: Yes, moderate: copying several covers at once leaves some uncompressed without a message. No data is lost. The watcher before 20c gave the same result (2 of 5).
   - Suggested fix: Record the mtime of all files at start-up, then compress every file that is new or has a different mtime, without the 5-second limit.
3. `.git/hooks/pre-commit:38 with scripts/compress_images.rb:144-148, enabled by setup_local_compression.sh:28`: With the exported key the hook now works, so every added or changed book cover is committed at 300x450 and every music cover at 300x300, cropped if the ratio differs.
   - True: reproduced. Introduced by change: True.
   - Matters: Needs the user's decision before setup is run: tracked music covers are 720 to 3240 px wide and book covers 1000 or 2400 px, so new covers would be much smaller. The sizes are older; before 20d a key from setup produced 0 requests. The full-size original remains only in a local ignored .backup.
   - Suggested fix: Ask the user for the wanted cover sizes, or remove the resize; state the sizes in the README and in the setup output.
4. `.git/hooks/pre-commit:38-43 and scripts/compress_images.rb:143-153`: The Ruby script exits 0 when compression fails, so the hook runs git add on the working file and prints a success count. Unstaged edits to that image are then committed.
   - True: reproduced. Introduced by change: False.
   - Matters: Yes, low to moderate: with HTTP 429, staged content STAGED and working content UNSTAGED, the commit contained UNSTAGED and the hook printed 'Compressed 1 image(s)'. The code is older; the exported key makes it reachable after setup.
   - Suggested fix: Exit 1 from compress_images.rb if any file fails. In the hook, skip images whose working file differs from the staged version.
5. `.git/hooks/pre-commit:24,35`: The hook splits names at spaces and matches only lowercase extensions, so 'zz sp.png' and 'zz-UP.PNG' are committed uncompressed without a message.
   - True: reproduced. Introduced by change: False.
   - Matters: Low: no tracked cover name has a space or an uppercase extension. The hook is not in git.
   - Suggested fix: Read names with git diff --cached --name-only -z and a while read -d '' loop; use grep -i.
6. `scripts/compress_images.rb:108-113 and scripts/compress_images.sh:55-60`: A save between the last comparison and the rename is overwritten and is in no backup.
   - True: reproduced. Introduced by change: False.
   - Matters: Low: the save must fall in the gap, which is a few file operations in Ruby and the start of stat, chmod and mv in the shell script. The result is permanent loss of that save. Forced in the test by a mock.
   - Suggested fix: In the shell script, run chmod before cmp. To close the gap, rename the current image to a backup name first, compare it, then install the new file.
7. `scripts/compress_images.rb:92-105`: An empty body with status 200 replaces the image with a 0-byte file and prints '100.0% reduction'.
   - True: reproduced. Introduced by change: False.
   - Matters: Low: it needs an unusual server reply, and the original is in .backup.
   - Suggested fix: Require a non-empty body before replacing the image.
8. `scripts/setup_local_compression.sh:27`: macOS awk stops on a byte that is not valid UTF-8, so setup cannot save the key.
   - True: reproduced. Introduced by change: False.
   - Matters: Low: .env is unchanged and an error is shown. Whether the real .env has such bytes was not checked.
   - Suggested fix: Run awk with LC_ALL=C.
9. `scripts/README.md:43,81`: README names only assets/images/books/, but the watcher and the Ruby script also process assets/images/music/. It does not state the resize.
   - True: read-only. Introduced by change: False.
   - Matters: Low: a reader does not learn that music covers are compressed and resized.
   - Suggested fix: Name both folders and the output sizes.

## Not checked

- The real TinyPNG service; the mock 'cover' resize used sips and scaled without cropping.
- The contents of the real .env, and whether its key line has export.
- Power loss, a full disk, and an interruption while setup writes .env.
- The length in milliseconds of the gap between comparison and rename.
- Whether the pages need covers larger than 300 px at their display size.
- Files moved into a watched folder with an old modification time (by reading, first sight applies the same 5-second limit).
- Linux and real-image decoding of the Ruby/shell mock output outside the hook test.
- The existing work/site-fixes/test_* files were read, not run.

## Cut download, parent of 20d compared with 20d

Mock curl writes PART, prints 200, exits 18. Command: `/bin/bash <version>/compress_images.sh t.png`.

````text
parent of ec5d20c: Error: download failed; image not changed   rc=1 content=ORIG-cut
ec5d20c:           Compressed: 8 bytes -> 4 bytes              rc=0 content=PART
````

## Output and sources

### ruby.out

````text
[1] four runs on one file, then restored original and run
    Mom's  (new) é & $x.PNG           c(ORIGINAL-1)
    Mom's  (new) é & $x.PNG.2.backup  c(ORIGINAL-1)
    Mom's  (new) é & $x.PNG.3.backup  c(c(ORIGINAL-1))
    Mom's  (new) é & $x.PNG.4.backup  c(c(c(ORIGINAL-1)))
    Mom's  (new) é & $x.PNG.backup    ORIGINAL-1
[2] SHRINK=401
  ✗ Error compressing image: 401 - err
    Mom's  (new) é & $x.PNG           ORIGINAL-2
[2] SHRINK=reset
  ✗ Error: Connection reset by peer
    Mom's  (new) é & $x.PNG           ORIGINAL-3
[2] SHRINK=html
  ✗ Error compressing image: 200 - <html>
    Mom's  (new) é & $x.PNG           ORIGINAL-4
[2] SHRINK=badjson
  ✗ Error: unexpected character: '<html>'
    Mom's  (new) é & $x.PNG           ORIGINAL-5
[2] RESIZE=timeout
  ✗ Error: Net::ReadTimeout
    Mom's  (new) é & $x.PNG           ORIGINAL-6
[2] RESIZE=500 GET=404
  ⚠ Warning: Resize failed (500): err
  ✗ Error downloading compressed image: 404
    Mom's  (new) é & $x.PNG           ORIGINAL-7
[2] RESIZE=500 GET=timeout
  ⚠ Warning: Resize failed (500): err
  ✗ Error: Net::ReadTimeout
    Mom's  (new) é & $x.PNG           ORIGINAL-8
[2] RESIZE=422
  ⚠ Warning: Resize failed (422): err
  ✓ Compressed: 10 bytes → 13 bytes (-30.0% reduction)
    Mom's  (new) é & $x.PNG           c(ORIGINAL-9)
    Mom's  (new) é & $x.PNG.backup    ORIGINAL-9
[2] RESIZE=empty
  ✓ Compressed: 11 bytes → 0 bytes (100.0% reduction)
    Mom's  (new) é & $x.PNG           
    Mom's  (new) é & $x.PNG.backup    ORIGINAL-10
[3] save during request
  ✗ The image was saved again during compression; not replaced
    Mom's  (new) é & $x.PNG           SAVE-DURING
    Mom's  (new) é & $x.PNG.backup    ORIGINAL-11
[4] SIGKILL at backup, then a second run
    Mom's  (new) é & $x.PNG           ORIGINAL-12
    Mom's  (new) é & $x.PNG.backup    ORIGI
   after second run:
    Mom's  (new) é & $x.PNG           c(ORIGINAL-12)
    Mom's  (new) é & $x.PNG.2.backup  ORIGINAL-12
    Mom's  (new) é & $x.PNG.backup    ORIGI
[4] SIGKILL at new, then a second run
    Mom's  (new) é & $x.PNG           ORIGINAL-13
    Mom's  (new) é & $x.PNG.backup    ORIGINAL-13
    Mom's  (new) é & $x.PNG.new.backup c(ORIGI
   after second run:
    Mom's  (new) é & $x.PNG           c(ORIGINAL-13)
    Mom's  (new) é & $x.PNG.backup    ORIGINAL-13
[4] SIGKILL at prerename, then a second run
    Mom's  (new) é & $x.PNG           ORIGINAL-14
    Mom's  (new) é & $x.PNG.backup    ORIGINAL-14
    Mom's  (new) é & $x.PNG.new.backup c(ORIGINAL-14)
   after second run:
    Mom's  (new) é & $x.PNG           c(ORIGINAL-14)
    Mom's  (new) é & $x.PNG.backup    ORIGINAL-14
[5] save between the comparison and the rename
    Mom's  (new) é & $x.PNG           c(ORIGINAL-15)
    Mom's  (new) é & $x.PNG.backup    ORIGINAL-15
[6] two compressors on one file at once
    Mom's  (new) é & $x.PNG           c(ORIGINAL-16)
    Mom's  (new) é & $x.PNG.backup    ORIGINAL-16
[7] ruby 2.6 syntax
Syntax OK
````

### shell.out

````text
[ok3]
  ✓ Compressed: 12 bytes → 15 bytes (-25.0% reduction)
  ✓ Compressed: 15 bytes → 18 bytes (-20.0% reduction)
  ✓ Compressed: 18 bytes → 21 bytes (-16.7% reduction)
    it's a  $b (2) é.png              c(c(c(ORIGINAL-ok3)))
    it's a  $b (2) é.png.2.backup     c(ORIGINAL-ok3)
    it's a  $b (2) é.png.3.backup     c(c(ORIGINAL-ok3))
    it's a  $b (2) é.png.backup       ORIGINAL-ok3
[net]
  ✗ Error compressing image: HTTP 000
    it's a  $b (2) é.png              ORIGINAL-net
    it's a  $b (2) é.png.backup       ORIGINAL-net
[429]
  ✗ Error compressing image: HTTP 429
    it's a  $b (2) é.png              ORIGINAL-429
    it's a  $b (2) é.png.backup       ORIGINAL-429
[dl403]
  ✗ Error: download failed; image not changed
    it's a  $b (2) é.png              ORIGINAL-dl403
    it's a  $b (2) é.png.backup       ORIGINAL-dl403
[cut]
  ✓ Compressed: 12 bytes → 4 bytes (66.7% reduction)
    it's a  $b (2) é.png              PART
    it's a  $b (2) é.png.backup       ORIGINAL-cut
[empty]
  ✗ Error: download failed; image not changed
    it's a  $b (2) é.png              ORIGINAL-empty
    it's a  $b (2) é.png.backup       ORIGINAL-empty
[save1]
  ✗ The image was saved again during compression; not replaced
    it's a  $b (2) é.png              SAVE-DURING-SHRINK
    it's a  $b (2) é.png.backup       ORIGINAL-save1
[save2]
  ✗ The image was saved again during compression; not replaced
    it's a  $b (2) é.png              SAVE-DURING-DL
    it's a  $b (2) é.png.backup       ORIGINAL-save2
[kill]
    it's a  $b (2) é.png              ORIGINAL-kill
    it's a  $b (2) é.png.backup       ORIGINAL-kill
    it's a  $b (2) é.png.new.backup   HAL
   after second run:
    it's a  $b (2) é.png              c(ORIGINAL-kill)
    it's a  $b (2) é.png.backup       ORIGINAL-kill
[gap]
  ✓ Compressed: 12 bytes → 15 bytes (-25.0% reduction)
    it's a  $b (2) é.png              c(ORIGINAL-gap)
    it's a  $b (2) é.png.backup       ORIGINAL-gap
````

### watch.out

````text
[a] one save: 1 compressions (want 1)
[b] save plus save during compression: total 3 (want 3)
    existing.jpg                       OLD
    one cover.jpg                      c(S3-during
)
    one cover.jpg.2.backup             S2
    one cover.jpg.3.backup             S3-during
    one cover.jpg.backup               S1
[c] five files saved together, 3 s per request: 2 compressions (want 5)
    existing.jpg                       c(NEWSAVE
)
    existing.jpg.backup                NEWSAVE
    m1.jpg                             c(MULTI1
)
    m1.jpg.backup                      MULTI1
    m2.jpg                             MULTI2
    m3.jpg                             MULTI3
    m4.jpg                             MULTI4
    one cover.jpg                      c(S3-during
)
    one cover.jpg.2.backup             S2
    one cover.jpg.3.backup             S3-during
    one cover.jpg.backup               S1
[11:57:05] Detected: one cover.jpg
[11:57:14] Detected: one cover.jpg
  ✗ The image was saved again during compression; not replaced
[11:57:19] Detected: one cover.jpg
[11:57:28] Detected: existing.jpg
[11:57:31] Detected: m1.jpg
````

### oldwatch.out

````text
old watcher: 2 of 5
````

### hook.out

````text
clone HEAD ec5d20c site-fixes 20d: corrections from 13g and 13h (shell compression) V01
[setup]
awk: towc: multibyte conversion failure on: '�'

 input record number 7, file .env
 source line number 1
  (Get it from: https://tinypng.com/developers)
Error: could not update .env
mode 600
# c1^M
A="x y"
  export TINYPNG_API_KEY=old1
TINYPNG_API_KEY=old2
#TINYPNG_API_KEY=commented
MY_TINYPNG_API_KEY=z
L=caf�

LAST=no-newlinelrwxr-xr-x@ 1 jnskm  wheel  5 Dec 23 11:57 .env -> ../e2
ONLY=1
export TINYPNG_API_KEY=K2
sources: assets/images/music/99-and-one.png assets/images/books/book-cover-01-sit-stay-preach.jpg
🖼️  Compressing staged images...
  Compressing: assets/images/books/zz-book.png
  Compressing: assets/images/music/zz-album.png
  Compressing: assets/images/music/zzé.png
  Compressing: assets/images/zz-other.png
✅ Compressed 4 image(s)
[commit 1]
1798055825.48 POST /shrink up=155508 
1798055825.48 POST /output/k1 up=54 {"resize":{"method":"cover","width":300,"height":450}}
1798055825.6 POST /shrink up=148098 
1798055825.6 POST /output/k1 up=54 {"resize":{"method":"cover","width":300,"height":300}}
1798055825.71 POST /shrink up=148098 
1798055825.71 POST /output/k1 up=54 {"resize":{"method":"cover","width":300,"height":300}}
1798055825.82 POST /shrink up=93735 
1798055825.82 GET /output/k1 up=0 
A	assets/images/books/zz-book.png
A	assets/images/music/zz with space.png
A	assets/images/music/zz-UP.PNG
A	assets/images/music/zz-album.png
A	assets/images/music/zzé.png
A	assets/images/zz-other.png
committed assets/images/books/zz-book.png 300 450 
committed assets/images/music/zz with space.png 1000 1000 
committed assets/images/music/zz-UP.PNG 800 800 
committed assets/images/music/zz-album.png 300 300 
committed assets/images/music/zzé.png 300 300 
committed assets/images/zz-other.png 800 700 
[status after]
!! .env
!! assets/images/books/zz-book.png.backup
!! assets/images/music/zz-album.png.backup
!! assets/images/music/zzé.png.backup
!! assets/images/zz-other.png.backup
[commit 2] unchanged image, edited: failed API (429); staged version differs from working file
🖼️  Compressing staged images...
  Compressing: assets/images/zz-other.png
✅ Compressed 1 image(s)
[task/site-fixes 943da12] t2
 1 file changed, 0 insertions(+), 0 deletions(-)
committed content: UNSTAGED-EDIT
[ignore rule]
tracked files matched by *.backup in all refs:
       0
       0
````

### hook2.out

````text

✅ Git pre-commit hook is installed
   Images will be automatically compressed when you commit

Setup complete!
env: other lines identical, key last
mode 600
    1857
🖼️  Compressing staged images...
  Compressing: assets/images/books/zz-book.png
  Compressing: assets/images/music/zz-album.png
  Compressing: assets/images/zz-other.png
✅ Compressed 3 image(s)
POST /shrink up=197501 
POST /output/k1 up=54 {"resize":{"method":"cover","width":300,"height":450}}
POST /shrink up=166811 
POST /output/k1 up=54 {"resize":{"method":"cover","width":300,"height":300}}
POST /shrink up=93735 
GET /output/k1 up=0 
committed assets/images/books/zz-book.png 300 450 
committed assets/images/music/zz sp.png 1080 1080 
committed assets/images/music/zz-album.png 300 300 
committed assets/images/zz-other.png 800 700 
  pixelWidth: 1000
  pixelHeight: 1499
staged after add -A: []
--- 429 with staged != working
✅ Compressed 1 image(s)
UNSTAGED
--- same with the setup script before 20d (key line without export)
🖼️  Compressing staged images...
  Compressing: assets/images/music/zz-old.png
requests:        0
  pixelWidth: 1080
````

### mock.rb

````text
# loaded with RUBYOPT=-r; no network
require 'net/http'; require 'json'; require 'digest'; require 'tempfile'
class Net::HTTP
  def request(req, *_)
    b = req.body.to_s
    File.write(ENV['MLOG'], "#{Time.now.to_f.round(2)} #{req.method} #{req.path} up=#{b.bytesize} #{b if req.path != '/shrink'}\n", mode: 'a')
    rep = Struct.new(:code, :body)
    if req.path == '/shrink'
      File.binwrite(ENV['MLOG'] + '.up', b)
      sleep ENV['DELAY'].to_f
      if (p = ENV['RESAVE']) && !File.exist?(ENV['MLOG'] + '.once')
        File.write(ENV['MLOG'] + '.once', ''); File.write(p, 'SAVE-DURING')
      end
      raise Errno::ECONNRESET if ENV['SHRINK'] == 'reset'
      return rep.new('200', '<html>') if ENV['SHRINK'] == 'html'
      return rep.new('201', '<html>') if ENV['SHRINK'] == 'badjson'
      return rep.new(ENV['SHRINK'], 'err') if ENV['SHRINK']
      return rep.new('201', {input: {size: 1}, output: {url: 'https://api.tinify.com/output/k1'}}.to_json)
    end
    kind = req.method == 'POST' ? 'RESIZE' : 'GET'
    raise Net::ReadTimeout if ENV[kind] == 'timeout'
    return rep.new('200', '') if ENV[kind] == 'empty'
    return rep.new(ENV[kind], 'err') if ENV[kind]
    up = File.binread(ENV['MLOG'] + '.up')
    if ENV['REAL']
      ext = up[1, 3] == 'PNG' ? 'png' : 'jpg'
      i = "#{ENV['MLOG']}.i.#{ext}"; o = "#{ENV['MLOG']}.o.#{ext}"; File.binwrite(i, up)
      if kind == 'RESIZE'
        r = JSON.parse(b)['resize']; system('sips', '-z', r['height'].to_s, r['width'].to_s, i, '--out', o, out: File::NULL, err: File::NULL)
        return rep.new('200', File.binread(o))
      end
      return rep.new('200', up)
    end
    rep.new('200', "c(#{up[0, 40]})")
  end
end
if (k = ENV['KILL_AT'])
  class << File
    alias o_bw binwrite; alias o_mv rename
    def binwrite(p, d)
      if p.end_with?('.new.backup') ? ENV['KILL_AT'] == 'new' : (p.end_with?('.backup') && ENV['KILL_AT'] == 'backup')
        o_bw(p, d[0, d.size / 2]); Process.kill('KILL', $$); sleep 1
      end
      o_bw(p, d)
    end
    def rename(a, b)
      Process.kill('KILL', $$) && sleep(1) if ENV['KILL_AT'] == 'prerename'
      File.write(b, 'SAVE-IN-GAP') if ENV['KILL_AT'] == 'gap'
      o_mv(a, b)
    end
  end
end
````

### t_ruby.sh

````text
#!/bin/bash
R=/Users/jnskm/Documents/Code/jnskm.github.io; S=/private/tmp/claude-501/s/897870615757/scratchpad/v21b
n=0
fresh(){ n=$((n+1)); D=$S/ruby/$n/assets/images/books; mkdir -p "$D"; mkdir -p $S/ruby/$n/scripts; cp $R/scripts/*.rb $S/ruby/$n/scripts/; I="$D/Mom's  (new) é & \$x.PNG"; export MLOG=$S/ruby/$n/log; printf 'ORIGINAL-%s' $n > "$I"; }
run(){ env TINYPNG_API_KEY=k RUBYOPT=-r$S/mock.rb "$@" ruby $S/ruby/$n/scripts/compress_images.rb "$I" | cut -c1-110; }
echo "[1] four runs on one file, then restored original and run"; fresh; for i in 1 2 3 4; do run A=1 >/dev/null; done; cp "$I.backup" "$I"; run A=1 >/dev/null; bash $S/show.sh "$D"
for c in "SHRINK=401" "SHRINK=reset" "SHRINK=html" "SHRINK=badjson" "RESIZE=timeout" "RESIZE=500 GET=404" "RESIZE=500 GET=timeout" "RESIZE=422" "RESIZE=empty"; do echo "[2] $c"; fresh; run $c | grep -E '✗|⚠|✓'; bash $S/show.sh "$D"; done
echo "[3] save during request"; fresh; run RESAVE="$I"|grep ✗; bash $S/show.sh "$D"
for k in backup new prerename; do echo "[4] SIGKILL at $k, then a second run"; fresh; run KILL_AT=$k 2>/dev/null; bash $S/show.sh "$D"; echo "   after second run:"; run A=1 >/dev/null; bash $S/show.sh "$D"; done
echo "[5] save between the comparison and the rename"; fresh; run KILL_AT=gap >/dev/null; bash $S/show.sh "$D"
echo "[6] two compressors on one file at once"; fresh; run DELAY=0.3 >/dev/null & run DELAY=0.3 >/dev/null; wait; bash $S/show.sh "$D"
echo "[7] ruby 2.6 syntax"; env -u RUBYOPT /usr/bin/ruby -c $R/scripts/compress_images.rb $R/scripts/watch_images.rb
````

### t_shell.sh

````text
#!/bin/bash
R=/Users/jnskm/Documents/Code/jnskm.github.io; S=/private/tmp/claude-501/s/897870615757/scratchpad/v21b
mkdir -p $S/sh/bin; cat > $S/sh/bin/curl <<'M'
#!/bin/bash
o=; while [ $# -gt 0 ]; do case $1 in -o) o=$2; shift;; --data-binary) cp "${2#@}" $S/sh/up;; esac; shift; done
if [ -z "$o" ]; then [ "$MODE" = net ] && { printf '\n000'; exit 7; }; [ "$MODE" = 429 ] && { printf 'x\n429'; exit; }
 [ "$MODE" = save1 ] && printf SAVE-DURING-SHRINK > "$IMG"; printf '{"input":{"size":1},"output":{"url":"https://x/y"}}\n201'; exit; fi
case $MODE in dl403) printf ERR > "$o"; printf 403;; cut) printf PART > "$o"; printf 200; exit 18;; empty) : > "$o"; printf 200;;
 kill) printf HAL > "$o"; kill -9 $PPID; kill -9 $(ps -o ppid= -p $PPID); exit;;
 save2) printf SAVE-DURING-DL > "$IMG"; printf ok > "$o"; printf 200;;
 *) printf "c($(head -c 40 $S/sh/up))" > "$o"; printf 200;; esac
M
cat > $S/sh/bin/chmod <<'M'
#!/bin/bash
[ "$MODE" = gap ] && printf SAVE-IN-GAP > "$IMG"; exec /bin/chmod "$@"
M
/bin/chmod +x $S/sh/bin/*; export S PATH=$S/sh/bin:$PATH TINYPNG_API_KEY=k; n=0
for m in ok3 net 429 dl403 cut empty save1 save2 kill gap; do n=$((n+1)); D=$S/sh/$n/assets/images/books; mkdir -p "$D" $S/sh/$n/scripts; cp $R/scripts/compress_images.sh $S/sh/$n/scripts/; export IMG="$D/it's a  \$b (2) é.png" MODE=$m; printf "ORIGINAL-$m" > "$IMG"
echo "[$m]"; r=1; [ $m = ok3 ] && r=3; for i in $(seq $r); do /bin/bash $S/sh/$n/scripts/compress_images.sh "$IMG" 2>&1 | grep -E '✗|✓'; done; bash $S/show.sh "$D"
[ $m = kill ] && { echo "   after second run:"; MODE=ok /bin/bash $S/sh/$n/scripts/compress_images.sh "$IMG" >/dev/null; bash $S/show.sh "$D"; }; done
````

### t_watch.sh

````text
#!/bin/bash
R=/Users/jnskm/Documents/Code/jnskm.github.io; S=/private/tmp/claude-501/s/897870615757/scratchpad/v21b
W=$S/watch; D=$W/assets/images/music; mkdir -p "$D" $W/scripts; cp $R/scripts/*.rb $W/scripts/; export MLOG=$W/log; : > $MLOG
echo OLD > "$D/existing.jpg"; touch -t 202601010000 "$D/existing.jpg"
env TINYPNG_API_KEY=k DELAY=3 RUBYOPT=-r$S/mock.rb ruby $W/scripts/watch_images.rb > $W/out 2>&1 & P=$!
cnt(){ grep -c shrink $MLOG; }
sleep 1; echo "S1" > "$D/one cover.jpg"; sleep 9; echo "[a] one save: $(cnt) compressions (want 1)"
echo "S2" > "$D/one cover.jpg"; sleep 3; while [ $(cnt) -lt 2 ]; do sleep .1; done; sleep .5; echo "S3-during" > "$D/one cover.jpg"; sleep 11; echo "[b] save plus save during compression: total $(cnt) (want 3)"; bash $S/show.sh "$D"
b=$(cnt); for i in 1 2 3 4; do echo "MULTI$i" > "$D/m$i.jpg"; done; echo "NEWSAVE" > "$D/existing.jpg"; sleep 24; echo "[c] five files saved together, 3 s per request: $(( $(cnt)-b )) compressions (want 5)"; bash $S/show.sh "$D"
kill $P; wait $P 2>/dev/null; cat $W/out | grep -E 'Detected|✗|Error'
````

### t_oldwatch.sh

````text
R=/Users/jnskm/Documents/Code/jnskm.github.io; S=/private/tmp/claude-501/s/897870615757/scratchpad/v21b
W=$S/oldwatch; D=$W/assets/images/music; mkdir -p $D $W/scripts; for f in compress_images watch_images; do git -C $R show 3f232b4^:scripts/$f.rb > $W/scripts/$f.rb; done; export MLOG=$W/log; : > $MLOG
env TINYPNG_API_KEY=k DELAY=3 RUBYOPT=-r$S/mock.rb ruby $W/scripts/watch_images.rb >/dev/null 2>&1 & P=$!
sleep 1; for i in 1 2 3 4 5; do echo M$i > $D/m$i.jpg; done; sleep 20; echo "old watcher: $(grep -c shrink $MLOG) of 5"; kill $P
````

### t_hook.sh

````text
#!/bin/bash
R=/Users/jnskm/Documents/Code/jnskm.github.io; S=/private/tmp/claude-501/s/897870615757/scratchpad/v21b
C=$S/clone; git clone -q --no-hardlinks $R $C && cd $C || exit 1; git config user.name t; git config user.email t@example.invalid
echo "clone HEAD $(git log --oneline -1)"; cp $R/.git/hooks/pre-commit .git/hooks/pre-commit
unset TINYPNG_API_KEY; printf '# c1\r\nA="x y"\n  export TINYPNG_API_KEY=old1\nTINYPNG_API_KEY=old2\n#TINYPNG_API_KEY=commented\nMY_TINYPNG_API_KEY=z\nL=caf\351\n\nLAST=no-newline' > .env; chmod 600 .env
echo "[setup]"; echo "Test_key-9" | /bin/bash scripts/setup_local_compression.sh | sed -n '4,20p'; stat -f 'mode %Lp' .env; cat -v .env
printf 'ONLY=1' > e2; mkdir -p x/.git; (cd x; ln -s ../e2 .env; echo K2 | /bin/bash $C/scripts/setup_local_compression.sh >/dev/null; ls -l .env; cat ../e2); rm -rf x e2
src=$(git ls-files assets/images/music | grep png | head -1); jp=$(git ls-files assets/images | grep 'jpg$' | head -1); echo "sources: $src $jp"
sips -z 900 1200 "$src" --out assets/images/books/zz-book.png >/dev/null; sips -z 1000 1000 "$src" --out assets/images/music/zz-album.png >/dev/null
sips -z 1000 1000 "$src" --out "assets/images/music/zz with space.png" >/dev/null; sips -z 1000 1000 "$src" --out "assets/images/music/zzé.png" >/dev/null
sips -z 700 800 "$src" --out assets/images/zz-other.png >/dev/null; sips -z 800 800 "$src" --out assets/images/music/zz-UP.PNG >/dev/null
export MLOG=$S/hooklog REAL=1 RUBYOPT=-r$S/mock.rb; : > $MLOG
git add assets; git commit -qm t1; echo "[commit 1]"; cat $MLOG
git -c core.quotepath=off show --name-status --format= HEAD
git ls-tree -r --name-only -z HEAD assets/images | grep -z zz | while IFS= read -r -d '' f; do git show "HEAD:$f" > $S/o.png; echo "committed $f $(sips -g pixelWidth -g pixelHeight $S/o.png | awk '/pixel/{printf "%s ",$2}')"; done
echo "[status after]"; git status --short --ignored | grep -v pyc
echo "[commit 2] unchanged image, edited: failed API (429); staged version differs from working file"
printf STAGED > assets/images/zz-other.png; git add assets/images/zz-other.png; printf UNSTAGED-EDIT > assets/images/zz-other.png
SHRINK=429 git commit -m t2 | head -5; echo "committed content: $(git show HEAD:assets/images/zz-other.png)"
echo "[ignore rule]"; echo "tracked files matched by *.backup in all refs:"; git ls-files -ci -x '*.backup' | wc -l; for b in $(git for-each-ref --format='%(refname)'); do git ls-tree -r --name-only $b | grep '\.backup$'; done | wc -l
````

### t_hook2.sh

````text
#!/bin/bash
R=/Users/jnskm/Documents/Code/jnskm.github.io; S=/private/tmp/claude-501/s/897870615757/scratchpad/v21b
C=$S/clone2; git clone -q --no-hardlinks $R $C && cd $C || exit 1; git config user.name t; git config user.email t@example.invalid
cp $R/.git/hooks/pre-commit .git/hooks/pre-commit; unset TINYPNG_API_KEY
printf '# c1\r\nA="x y"\n  export TINYPNG_API_KEY=old1\nTINYPNG_API_KEY=old2\n#TINYPNG_API_KEY=commented\nMY_TINYPNG_API_KEY=z\nL=caf\303\251\n\nM="line1\nline2"\nLAST=no-newline' > .env; chmod 600 .env
grep -vE '^ *(export )?TINYPNG_API_KEY=' .env > $S/want; echo 'export TINYPNG_API_KEY=Test_key-9' >> $S/want
echo "Test_key-9" | /bin/bash scripts/setup_local_compression.sh | tail -5; cmp .env $S/want && echo "env: other lines identical, key last"; stat -f 'mode %Lp' .env; ls ${TMPDIR:-/tmp}/tmp.* 2>/dev/null | wc -l
src=assets/images/music/99-and-one.png
sips -z 1499 1000 $src --out assets/images/books/zz-book.png >/dev/null; sips -z 1080 1080 $src --out assets/images/music/zz-album.png >/dev/null; sips -z 1080 1080 $src --out "assets/images/music/zz sp.png" >/dev/null; sips -z 700 800 $src --out assets/images/zz-other.png >/dev/null
export MLOG=$S/hook2log REAL=1 RUBYOPT=-r$S/mock.rb; : > $MLOG
git add assets; git commit -qm t1; cut -d' ' -f2- $MLOG
git ls-tree -r --name-only -z HEAD assets/images | tr '\0' '\n' | grep zz | while IFS= read -r f; do git show "HEAD:$f" > $S/o2.png; echo "committed $f $(sips -g pixelWidth -g pixelHeight $S/o2.png | awk '/pixel/{printf "%s ",$2}')"; done
sips -g pixelWidth -g pixelHeight assets/images/books/zz-book.png.backup | tail -2
git add -A; echo "staged after add -A: [$(git status --short)]"
echo "--- 429 with staged != working"; printf STAGED > assets/images/zz-other.png; git add assets/images/zz-other.png; printf UNSTAGED > assets/images/zz-other.png; SHRINK=429 git commit -m t2 2>&1 | grep ✅; git show HEAD:assets/images/zz-other.png; echo
echo "--- same with the setup script before 20d (key line without export)"
sed -i '' 's/^export TINYPNG/TINYPNG/' .env; : > $MLOG; sips -z 1080 1080 $src --out assets/images/music/zz-old.png >/dev/null; git add assets/images/music/zz-old.png; git commit -qm t3; echo "requests: $(wc -l < $MLOG)"; git show HEAD:assets/images/music/zz-old.png > $S/o3.png; sips -g pixelWidth $S/o3.png | tail -1
````
