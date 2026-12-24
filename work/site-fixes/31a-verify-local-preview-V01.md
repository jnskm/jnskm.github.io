---
task: site-fixes
chunk: 31a verify-local-preview
version: V01
description: Independent check of commit site-fixes 30 and commit b7c73c8 (23b)
status: done
created: 2026-12-24 07:51:51
started: 2026-12-24 07:51:51
finished: 2026-12-24 07:57:48
produced_by: workflow agent (Verifier), claude-opus-5-6; tools Bash, Read, Write
inputs: commits 95cb8d8 (site-fixes 30) and b7c73c8 (23b)
method: own experiments in a mktemp copy; reading of the changed files
verification: not verified by a second agent
limits: see Not checked; agent ID, run ID and prompt text are not known to this agent and are not recorded here
supersedes: none
---

## VERDICT UP FRONT

Commit 30 works as intended: bin/serve starts, serves and stops correctly on port 4010 with Ruby 3.3.14 from three different calling shells, and the port change works in a real browser save. N1 is corrected. N2 is corrected for a broken link at start, but not for a file deleted between the check and the read. Four defects, three of low and one of moderate effect (.claude/launch.json does not start the preview); two are references to port 4000 or Ruby 3.1.2 that were not updated. Andon-cord: not pulled.

## Results

| Check | Holds | Evidence |
|---|---|---|
| 1a Ruby from .ruby-version | yes | Calling shells with Ruby 3.1.2 (frum), system Ruby and Homebrew ruby 3.0.2 first on PATH: the Jekyll process ran ~/.frum/versions/3.3.14/bin/ruby each time. |
| 1b start, serve, stop | yes | /, /music/ and /books/ gave 200. INT and TERM to the script, and INT to the whole process group, ended it within 0.2 s (exit 130 or 143); no process and no listener on 4010, 4001 or 35729 remained. |
| 1c port conflicts and missing Ruby | yes | 4010 or 35729 held on 127.0.0.1: exit 1 without a stop signal, nothing left. 4010 held by a wildcard listener: the preview still served 200 and stopped normally. 4001 held: the site runs without its own writer and stops in 0.2 s. Missing Ruby: exit 1 with the frum install command, nothing left. |
| 1d stop during start | yes | INT 0.02 to 0.07 s after start took 5.5 to 5.9 s, because the script waits 5 s and then sends KILL; from 0.1 s on it took 0.2 s. In two of the early runs fsevent_watch was still listed directly after exit; in four repeats it was gone 3 s later. No hang. |
| 2a origins | yes | Real server in a temporary copy: POST from http://127.0.0.1:4010 and http://localhost:4010 gave 200 and changed the file. Both port 4000 origins, https, port 40100, evil.example, null and no Origin gave 403 and left the file unchanged. GET answers 200 to every origin but sends the CORS header only to the two allowed ones. |
| 2b inline-edit.js | yes | Headless Chrome opened a song page on port 4010 in the temporary copy; a script clicked Edit, changed Lyrics and clicked Save; the line was in the song file afterwards. |
| 3a running(), N1 | yes | 0 false results in 24,000 calls (two loops of 12,000 at the same time) with the function text taken from bin/serve; an absent process id gives false. grep without -q reads all input, so jobs cannot receive SIGPIPE from an early exit. |
| 3b N2, broken link at start | yes | Watcher b7c73c8 stayed running; cb16ff3 ended in the same test. |
| 3c N2, file deleted between check and read | no | File.mtime was wrapped to delete the file just before the read; the watcher ended with Errno::ENOENT at watch_images.rb:19. |
| 4 build.sh | yes | Production and development both exit 0 with 232 files. Edit script on 0 production pages and 77 development pages. No localhost:4000 or 127.0.0.1:4000 in either output. |
| 5 remaining references | no | git grep over all tracked files: .claude/launch.json:16,20, site-steward/README.md:19 and SESSION_HANDOFF.md:146-147 are out of date. |
| Committed tests | yes | work/site-fixes/test_edit_server.py: 10 of 10 pass. |

## Defects

### 1. `scripts/watch_images.rb:18-19`

- What: A file deleted between File.exist? and File.mtime at start ends the watcher with Errno::ENOENT. The File.exist? check narrows the interval but does not remove it.
- True: Reproduced by forcing the deletion; not observed unforced.
- Matters: Low. The interval is very short and occurs only at start.
- Fix: `Replace the select and to_h lines with a per-file rescue, for example .filter_map { |p| [p, File.mtime(p)] rescue nil }.to_h`

### 2. `scripts/watch_images.rb:62`

- What: With a broken link in a cover folder the watcher stays running, but File.mtime raises in every pass and the rescue ends that pass. Files listed after the link, including the whole music folder when the link is in books, are never compressed. The error is printed every 5 seconds.
- True: Reproduced: with link m.jpg in books, a.jpg was compressed; z.jpg and music/b.jpg were not. The version before cb16ff3 behaves the same, so 23b did not introduce it.
- Matters: Low. Neither cover folder contains a symbolic link now.
- Fix: `Skip the file inside the inner loop: begin; mtime = File.mtime(image_path); rescue Errno::ENOENT; next; end`

### 3. `.claude/launch.json:16,20`

- What: The launch configuration still uses port 4000 and plain ruby. From this shell (Ruby 3.1.2) its command exits 1 because addressable 2.10.0 and public_suffix 7.0.5 are not installed for it. It also does not start the edit writer, and the writer now rejects port 4000 origins.
- True: Reproduced: the command was run in a temporary copy. The Ruby failure existed before commit 30; the rejected origin is new.
- Matters: Moderate for anyone who starts the preview from this configuration, because it does not start; no effect on bin/serve or the published site.
- Fix: `Set runtimeExecutable to bin/serve, remove runtimeArgs, and set port to 4010.`

### 4. `site-steward/README.md:19 and SESSION_HANDOFF.md:146-147`

- What: The README example reviews http://localhost:4000, which is now the Docker service and not the preview. The handoff's local preview instruction says bin/serve uses frum's Ruby 3.1.2.
- True: Read; a Docker process listens on port 4000.
- Matters: Low. Documentation only, but the README command would review a different site.
- Fix: `Change the README port to 4010. In SESSION_HANDOFF.md change the instruction to Ruby 3.3.14 and port 4010, or mark it as superseded.`

## Not checked

- Ctrl-C typed in a real terminal; signals were sent to the script and to its process group.
- An unforced occurrence of the deletion between check and read.
- The old grep -q form was not re-measured, so this run confirms 0 false results for the new form but does not reproduce N1.
- KILL sent to bin/serve itself; browsers other than headless Chrome; a machine without frum.
- MIGRATION_GUIDE.md:146 also names port 4000; it follows a plain jekyll serve command, whose default is still 4000, so it is not counted as a defect.
- The previous-Ruby output was not compared with the 3.3.14 output.
