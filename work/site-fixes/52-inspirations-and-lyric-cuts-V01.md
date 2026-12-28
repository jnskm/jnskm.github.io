---
task: site-fixes
chunk: 52 inspirations and lyric cuts
version: V01
description: Inspiration texts on 13 song pages; unsung text removed from Can't Feel and Steadiness.
status: done locally; not pushed
created: 2026-12-28 07:21
started: 2026-12-28 07:17 (after the commit of chunk 51)
finished: 2026-12-28 07:21
produced_by: {session: 398f50e6-3d7b-4acc-9348-a92969f8a972, model: claude-opus-5-6, how: inline, tools: [Bash]}
inputs:
  - {file: work/site-fixes/51-devotional-sources-V01.md, sha256: a84f05bae8d7ea7e3b48f84d8ec212bceb9731cd28d1b1c67da9267c8a3e6d78, commit: 69195eb}
  - the 12 Word files listed in chunk 51, with sha256
method: 51_inspirations.py write; the Exactly As You Are text and the two lyric cuts were applied by a one-time script.
verification: |
  Own checks only. 51_inspirations.py check: 12 of 12 built pages equal the Word text line by line; the same check reported
  11 differences on the first, faulty build. check_site.py: 149 pages, 1597 internal links, no problems.
  check_song_pages.py against the build of 69195eb: only the lyrics of cant-feel and steadiness changed.
limits: No recording was listened to. Exactly As You Are was not compared by the script. No independent review.
supersedes: |
  the drafts of chunk 51 and its statement that only blank lines were added. That extraction turned line breaks (U+2028)
  inside paragraphs of 11 texts into separate paragraphs. The error was corrected before any page was committed.
---
# Owner decisions, 2026-12-28

- The 11 inspiration texts are used as written, with their Bible quotations.
- The text of MD_12 goes on You Stayed, with the song name in the text changed. First Love keeps an empty section.
- Can't Feel and Steadiness follow the recordings. The Can't Feel slides still have the last chorus and outro.
- The inspiration text for Exactly As You Are is approved.

Questions 1, 7 and 8 of chunk 50 are answered. Question 9 (Golden): the page keeps "You already hear", which is the owner's slide text.
Questions 2 to 6, 10 and 11 are open. 79 song pages have no inspiration text.
