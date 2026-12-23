---
task: site-fixes
chunk: "13 contracts"
version: V01
description: Contracts for the local-tool fixes HE-7 and A4 to A8, one per implementer
status: done
created: "2026-12-23 11:40 PST"
started: "2026-12-23 11:37 PST"
finished: "2026-12-23 11:40 PST"
produced_by: main session (inline), claude-opus-5-6; tools Bash
inputs: |
  work/site-review/03, 04, 07, 08 (V01, commit c7be473); scripts/ and bin/serve at commit cca2280.
  Subtitle state counted on 2026-12-23 in data/library/books/*.json: 954 text, 14 null, 85 chunks without a title;
  0 chunks have a title and no lesson_subtitle key.
method: Read each script and its confirmed findings; wrote the required behavior and the file boundary for each implementer.
verification: not verified
limits: |
  Cover output size (300 px) and the installed .git/hooks/pre-commit are not changed. The hook is not in git.
supersedes: none
---

# Contracts: local tools

Each contract owns its listed files; no other file in the repository changes. "Retire" means keep the file.

## 13a edit-server (HE-7): `scripts/edit_server.py`, `bin/serve`

1. A POST whose `Origin` is missing or not in `ALLOWED_ORIGINS` gets 403 and changes no file.
2. A GET or POST whose `Host` is not `127.0.0.1:<PORT>` or `localhost:<PORT>` gets 403 (DNS rebinding).
3. A POST whose media type is not `application/json` gets 415. A JSON body that is not an object gets 400.
4. The requests that `assets/js/inline-edit.js` sends from `http://127.0.0.1:4000` and `http://localhost:4000` still work.
5. `bin/serve` uses `exec` after setting an EXIT trap. Establish by test whether the writer keeps running after the
   script ends (Ctrl-C, TERM, normal exit). If it does, correct it so that neither the writer nor Jekyll remains.

## 13b migration-and-lesson-titles (A4, A5): `scripts/migrate_to_github_io.sh`, `scripts/migrate_to_github_io_simple.sh`, `MIGRATION_GUIDE.md`, `scripts/split_lesson_titles.py`

1. Both migration scripts exit 1 with a one-sentence reason before they change anything. The old content stays below.
2. `MIGRATION_GUIDE.md` states at the top that the migration is finished and the scripts are disabled.
3. `split_lesson_titles.py` sends only titles of chunks that have `lesson_title` and no `lesson_subtitle` key, and
   writes only those chunks. Existing subtitles, including null, never change. With no such chunk it reports that,
   makes no API call, needs no API key and writes no file. Unchanged book files are not rewritten.
4. A title missing from the reply, or with an unusable `title`, stays without the key, so a later run sends it again.

## 13c ruby-compression (A6, A7): `scripts/compress_images.rb`, `scripts/watch_images.rb`

1. The resize reply (HTTP 200) is the image itself, as the TinyPNG reference states. Its body is written; no JSON parse
   and no second download. Without a resize, the download stays as it is.
2. A failed resize keeps the current behavior (compressed image without resize).
3. An existing `.backup` is never overwritten with different content; a further original gets a distinct name that
   also ends in `.backup`.
4. The watcher handles each save once and does not detect its own output. A later save of the same file is handled.

## 13d shell-compression (A8 and setup): `scripts/compress_images.sh`, `scripts/setup_local_compression.sh`, `scripts/README.md`

1. `compress_images.sh` parses and runs under `/bin/bash` 3.2, with and without file arguments, and reports an empty folder.
2. A failed download never replaces the image, and an existing `.backup` with different content is not overwritten.
3. `setup_local_compression.sh` keeps all other lines of an existing `.env` and replaces only the `TINYPNG_API_KEY` line.
   It does not tell the user to copy `scripts/pre-commit`, which does not exist, and claims automatic compression only
   when the hook is installed.
4. `scripts/README.md` contains no command that overwrites `.env`.
