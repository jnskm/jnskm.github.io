---
task: site-fixes
chunk: 33 handoff
version: V01
description: Session handoff for 2026-12-24 - Spotify lookup works, four user decisions applied, open questions
status: done
created: 2026-12-24T07:59:42-0800
produced_by: session 44bd8422-5731-4d28-b585-b02ba0981077, claude-opus-5-6, inline; tools Bash
inputs:
  - {file: work/site-fixes/24-handoff-V01.md, sha256: 6730ed7287b46f7b5641483036734b4195935ba9bd77a532173dd6e50555ceb9, commit: 57dff7a}
  - {file: repository, commit: 69f1d9d}
method: Summarized commits 5e6bdf1 to 69f1d9d and the verification records 31a and 31b.
verification: Site build, link check, compression tests and edit-server tests passed. Chunk 32 was not checked by a second agent.
limits: The real TinyPNG service was not called. The daily import of 2026-12-24 had not run when this was written.
supersedes: 24-handoff-V01.md, for the open questions
---

# Handoff: Spotify links, cover size and local preview, session 2026-12-24

## State

- `main` is at `46d84d0` and live. Chunks 25 to 33 are on `task/site-fixes`, not pushed.
- Visitors see one change after a push: the description of "For drawing near to God".
- The scheduled import run is expected to add 35 Spotify links to `main` by itself. Afterwards: fetch, merge, run
  `python3 work/site-fixes/check_spotify_links.py` (expected: 54 equal, 0 different, 23 without a release).

## User decisions on 2026-12-24, all applied

New playlist description; covers 1000x1000 and 1000x1500; both old migration scripts disabled; newer Ruby for this project.

## Questions for the user

1. Publish (merge into `main` and push)?
2. Disable `jnskm.com/scripts/setup_local_compression.sh` too? It replaces the whole `.env` of the folder it is run in.
3. Bible verse, inspiration, lyrics and themes for "Exactly As You Are".
4. 23 songs have no single on Spotify or Apple Music, and 22 releases have no song page
   (`check_spotify_links.py` prints both lists). Were the 23 released? Add the 22 to the YouTube playlist?
5. TinyPNG key: revoke it if that has not been done.

## Open defects in local tools

- A save between the last comparison and the rename in the compression scripts is lost.
- `.git/hooks/pre-commit` skips names with spaces and uppercase extensions, and stages unstaged edits of a compressed image.
- `split_lesson_titles.py`: two titles that differ only in dash or quote type get the same reply.
- The Music page has h2 headings and no h1.
