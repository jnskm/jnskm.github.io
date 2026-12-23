---
task: site-fixes
chunk: 24 handoff
version: V01
description: Session handoff for 2026-12-23 - playlist changes, local tool fixes, open questions and next steps
status: done
created: 2026-12-23T12:03:04-08:00
produced_by: session d3e4938f-aecb-4808-8315-04f5c9fb79d7, claude-opus-5-6, inline; tools Bash
inputs:
  - {file: work/site-fixes/17-handoff-V01.md, sha256: 50eba967487b91dc916df661c229d3290c49f4068eb96ae10467339640e93f66, commit: cca2280}
  - {file: work/site-fixes/21c-verify-playlists-V01.md, sha256: a2f80772452eb573ea8530dfe5ba8c7f4151751d59be85d124a1ae76960b38ec, commit: 7270188}
  - {file: repository, commit: cb16ff3}
method: Summarized the commits after cca2280, the verification records 13e-13h and 21a-21c, and the user's answers.
verification: Test suites and site build passed at cb16ff3. Chunk 23 checks commits 22a and 22b independently.
limits: The real TinyPNG and Anthropic services were not called. Safari and Firefox were not tested.
supersedes: 17-handoff-V01.md, for the open questions and chunk 13
---

# Handoff: playlists and local tools, session 2026-12-23

## State

- Nothing from this session is published. `origin/main` is at `12ffedb`; the work is on `task/site-fixes`.
- Visitors see two changes after a push: 8 playlist links on the Music page, and a shorter "For drawing near to God".
- The other changes are in files that the site build excludes.

## User decisions on 2026-12-23

- Link the 8 playlist pages from the Music page, and shorten "For drawing near to God" first.
- The proposed themes of the 9 songs are correct.

## Questions for the user

1. Publish (merge into `main` and push)?
2. The description of "For drawing near to God" says "Songs of surrender, trust, and love". The songs are now chosen by
   surrendered, called and restored. Change the text?
3. Cover size: the compression scripts reduce book covers to 300x450 and music covers to 300x300 pixels. Existing covers
   are 720 to 3240 pixels wide. After `scripts/setup_local_compression.sh` saves a key, the pre-commit hook applies those
   sizes to every new cover. Decide the size before running setup.
4. Disable the two migration scripts in `/Users/jnskm/Documents/Code/jnskm.com/scripts`? They still run and overwrite
   current files in this repository.
5. Which Ruby should `bin/serve` use? Ruby 3.1.2 cannot install the locked `public_suffix` 7.0.5, so `bin/serve` does not
   start Jekyll. Docker also uses port 4000 on this Mac.
6. Themes for "Exactly As You Are". It is in no playlist until the song library is rebuilt with themes.

## Open defects in local tools

- A save between the last comparison and the rename in the compression scripts is lost.
- `.git/hooks/pre-commit` skips names with spaces and uppercase extensions, and stages unstaged edits of a compressed image.
- `split_lesson_titles.py`: two titles that differ only in dash or quote type get the same reply.
- The Music page has h2 headings and no h1.

## Owner actions from 17-handoff-V01.md that remain

Spotify secrets (the run of 2026-12-23 still got HTTP 400), DistroKid titles, TinyPNG key, page text for "Exactly As You Are".

## Tests

Run from the repository root; each uses temporary copies and mocks: `python3 work/site-fixes/test_edit_server.py`,
`python3 work/site-fixes/test_split_titles.py`, `ruby work/site-fixes/test_compress_ruby.rb`,
`/bin/bash work/site-fixes/test_compress_shell.sh`. Build and link checks are listed in `17-handoff-V01.md`.
