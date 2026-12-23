---
task: site-fixes
chunk: 13h review-clarity
version: V01
description: Code clarity review of the changed local tools (contracts 13a to 13d) and their tests
status: done
created: 2026-12-23 (time not available, no Bash tool)
started: not available
finished: not available
produced_by: workflow agent (reviewer-taste), claude-opus-5-6; tools Read, Grep, Write; session, run and agent IDs not available
inputs: |
  work/site-fixes/13-contracts-V01.md (commit 0a7ea62); records 13a, 13b, 13c, 13d V01 in the same folder (uncommitted).
  Working-tree versions of the nine scripts, scripts/README.md (search only) and the four test files.
  sha256 values not computed: no Bash tool.
method: Read the contracts, the four diffs in the records, the scripts and tests as they are in the working tree. The results of 13e to 13g were taken from the task text.
verification: By reading only. No script or test was run.
limits: |
  Nothing was executed. The record was written at the start and at the end, not after every check.
  MIGRATION_GUIDE.md was read only as a diff. Structure and test-suite quality belong to the other reviewer.
supersedes: none
---

## VERDICT UP FRONT

Eight clarity findings on the changed lines, none blocking. The first two to correct are the "Download" comment and
variable in compress_images.rb (they describe a request that is not made after a resize) and the undocumented awk
statement in setup_local_compression.sh that rewrites .env. The migration script changes and bin/serve have no
finding. This review does not change the open 13c.4 result in 13g.

## Findings (all by reading)

1. scripts/compress_images.rb:84-90. The comment says "Download the compressed (and optionally resized) image", but
   after a successful resize nothing is downloaded, and `download_response` then holds the reply to the resize POST.
   `resized` is a response object, not an image. Fix: `image_response = resize_response` in the 200 branch,
   `image_response ||= http.request(...)` below, and the comment "Without a resized image, download the compressed one".
2. scripts/setup_local_compression.sh:19-23. "Add to .env file" labels code that replaces an existing key line, keeps
   the others and appends only when no key line exists. The logic is one awk statement over two long lines. If a step
   fails, the script exits with no message of its own, and the temporary file, which can hold the key, stays.
3. scripts/compress_images.sh:50-53. One `A && B && C && D || { ... }` chain joins four steps; if `mv` fails, the
   message still says "download failed". `n`, `tmp` and `code` are not local, and `code` is a second name beside
   `http_code`. Fix: an `if ! { ...; }; then` block, `local`, and `download_code`.
4. scripts/watch_images.rb:69. The comment gives the purpose but not the consequence reproduced in 13g: a save made
   during compression is also recorded as processed. If the behavior stays, the comment has to state it.
5. scripts/split_lesson_titles.py:94 and 156. The selection rule (title present, no lesson_subtitle key) is written
   twice. If only one copy is changed, titles are sent and not written, or the reverse. Fix: one `needs_split(chunk)`.
6. scripts/split_lesson_titles.py:7-10. The docstring still says every unique title is split. Already in 13f.
7. scripts/edit_server.py:12-14. The "Hard-wired safety" list omits the new Host, Origin and Content-Type checks, so
   a person who calls the API with curl gets 403 without documentation of the required header.
8. work/site-fixes/test_split_titles.py:6-7. `calls, reply, sys.dont_write_bytecode = [], [], True` sets an interpreter
   option inside a list assignment, and the mkdtemp folder is never removed. test_edit_server.py:2-30 also puts several
   statements on one line in many places.

## Checked without a finding

- bin/serve:12-20: the comment about exec matches the code; the exit codes match the signals, except that HUP uses 143.
- Migration scripts: message and exit are before every command that changes files. Line 3 of the simple script says it
  "preserves existing files and creates backups", which its cp commands do not do; that line is unchanged.
- test_compress_ruby.rb and test_compress_shell.sh: check names match their assertions. No finding.
