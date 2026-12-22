---
task: site-fixes
chunk: "01-10 fixes record"
version: V01
description: What each fix commit changed and how it was checked
status: done; independent review in chunks 11 and 12
created: "2026-12-22 11:46:42"
produced_by: main session (inline), claude-opus-5-6, session 4247f0bd-bb49-4b6f-ba20-7695c44bdff4
inputs: work/site-review/11-summary-V01.md; branch base c7be473
method: User decision 2026-12-22 - fix visitor-facing problems first, then the import job; automate streaming links as much as possible.
verification: |
  check_song_pages.py, check_site.py (127 pages, 1347 internal links, 0 problems), test_homepage.py (15 checks in Chrome),
  test_import_job.py (18 checks, network mocked). Jekyll 4.4.1 and 3.9.5 builds differ only in feed.xml.
limits: |
  The GitHub workflow was not run. Spotify was tested with mocked replies only. Safari was not tested.
  Themes of 9 songs were proposed from title and Scripture reference; the user has not confirmed them.
supersedes: none
---
| Commit | Findings | Change |
|---|---|---|
| 01 | MUS-2, 02-3, 02-4, HE-6 | _layouts/music.html leaves out template-only sections and the repeated link list |
| 02 | HE-1, HE-4, HE-5 | build_moments.py: page numbers, missing verses, unfinished endings; 33 passages changed |
| 03 | HE-2, HE-3 | stay-a-moment.js: Forward, late data, return from a song page |
| 04 | A1, A2, A3, 02-1, 02-2 | build_song_library.py: remix pages, pages without .wav; 67 to 76 songs in the library |
| 05 | 02-5, 02-6, 02-8 | menu, broken links, test post, files no longer published |
| 06-07 | MUS-3 | streaming_links.py; 50 Apple Music and 46 YouTube Music links added |
| 08-09 | MUS-1, MUS-4 to MUS-8 | import job, workflow, tracker, document; fetch_streaming_urls.py and the retry queue removed |
| 10 | - | playlist pages read links from the song pages |

Not changed: HE-7, A4 to A8 (local tools), 02-7 (pages without an inbound link; the user decides).
