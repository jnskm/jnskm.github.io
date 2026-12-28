---
task: site-fixes
chunk: 57 publication
version: V01
description: Merge, push and live check of chunks 53 to 56.
status: done
created: 2026-12-28 09:37
finished: 2026-12-28 09:37
produced_by: {session: 398f50e6-3d7b-4acc-9348-a92969f8a972, model: claude-opus-5-6, how: inline, tools: [Bash]}
inputs: [main 99c8bbd, task/site-fixes 4c33bf4]
method: Merge without fast-forward, push (user approved 2026-12-28), wait for the deployment, compare with check_live.py.
verification: |
  main 491f1ba is on GitHub. Pages run 52349011495 and CodeQL run 52349013846 succeeded. 151 of 151 live files match a
  build of 491f1ba. 0 open Dependabot alerts. .env, .env.local and drafts/inspiration are on disk after the merge.
limits: No page was viewed in a browser. No person listened to the recordings.
supersedes: none
---
Open for the owner:

1. Check The Heart, first chorus, about 0:40-0:46: "That's where real love gets its spark" (on the page) or "That's where every
   good thing starts".
2. 78 song pages have no inspiration text.

A run of scripts/build_song_library.py on a copy of the working tree (chunk 56) changed one value in
data/library/songs.json: slug "you-see-me-psalm-139-1-2" became "you-see-me-psalm-1391-2". The cause was not examined.
