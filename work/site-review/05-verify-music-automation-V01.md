---
task: site-review
chunk: "05 verify-music-automation"
version: V01
description: Independent check of findings MUS-1 to MUS-8 in 01-review-music-automation-V01.md
status: done
created: 2026-12-22 11:29:09 PST
started: 2026-12-22 11:29:09 PST
finished: 2026-12-22 11:31:09 PST
produced_by: workflow subagent (verifier), model claude-opus-5-6, tools Bash; session, run and agent IDs not available to the agent
inputs:
  - {file: scripts/check_new_music.py, sha256: e6cfa2f8532a3e560ef4d1e7ec792aadb1d1345786a883badab7eb65d8e1f607, commit: 5273d7d}
  - {file: scripts/fetch_streaming_urls.py, sha256: 128b923b224064aecac8e7030627576eb7e34d557a56d1c39185e7d0ce9c4eea, commit: c39e918}
  - {file: .github/workflows/check-new-music.yml, sha256: 5199d418493489e64d367dcff323b13ec7bda0ed7f86be6cb8c0de373b2c9cd0, commit: 294c92a}
  - {file: .music-tracker.json, sha256: 57255d46564acced19dfa8727d8d9116223a62cd58d0fdfae78b7900bef1edab, commit: d5f452e}
  - {file: .streaming-links-retry.json, sha256: b3bdaee6b228c06db8f9c0687bc0a38e67b35404dc82f6c32551690fe2930935, commit: d5f452e}
  - {file: _layouts/music.html, sha256: 09b726087e65fc0b7f7a1cb163117668e6a9aa426f133a9ebf0ee37da8cb1263, commit: 7a62c8a}
  - {file: SESSION_HANDOFF.md, sha256: e49542e37bffe4ac1c82e031a5dfcee1f3c10a7170a8c1df386409a44d0b7e2a, commit: 82ebd2e}
  - {file: work/site-review/01-review-music-automation-V01.md, sha256: a5a03b96895dee36de2fbca6a4d36f77e915081f1507eead57ed92aff6c935c6, commit: uncommitted}
method: private clone at ffb0036; fixtures with mocked network (work/site-review/05-verify-music-automation-V01-fix.py); counts (work/site-review/05-verify-music-automation-V01-count.py); public GETs; read-only gh commands; local Jekyll 4.4.1 build of a copy with two added song files. The prompt text is held by the workflow script.
verification: this file is the verification of chunk 01; its own results were not checked by a second party
limits: workflow not run; Jekyll 3.10 not used; logs before 2026-09-24 return HTTP 410; Spotify credentials not tested; date of Odesli withdrawal not established
supersedes: none
---
# VERDICT UP FRONT
All eight defects confirmed. Qualifications:
- MUS-3: Odesli failure confirmed; it is not shown to be the reason the-new-has-come has no links (added 2026-08-17, before the inferred stop date).
- MUS-4: the Jekyll effect was run here: empty heading, no streaming or YouTube links, empty link text on /music/.
- MUS-8: with one mocked link per song, the update reports 70 of 76 files updated and changes 0 files. This supports the stated cause of the 206 commits.

# Evidence
- MUS-1: tracker 78 IDs (78 unique), 75 in _music, difference T-UIgR08q_k, GXwPy0zu94k, ZEc1GFo_Ndw. oembed returns the public title. T-UIgR08q_k is in the public playlist page (78 videos). Run 51110779863: 78 videos, 76 unique, 0 new. Fixture: private import, page deleted, title made public: no page created. Live /music/: 0 matches.
- MUS-2: 76 songs; lyrics text 69, inspiration text 69, verse text 3 (subset of the 69). Live, 76 pages fetched: 69, 69, 3.
- MUS-3: Odesli GET 401 PUBLIC_API_ACCESS_DEPRECATED. Run 51110779863: 70 lookups, 70 401 lines. 2026-09-24 and 2026-09-25: 71 each. 2026-09-20 to -23: HTTP 410. Missing links of 76: Amazon 75, Apple 73, Spotify 57, YouTube Music 47.
- MUS-4: titles The "I Am" Song, A\\B and Ends with quote" fail yaml.safe_load; Plain: colon parses. Jekyll logs a YAML Exception and still completes the build.
- MUS-5: bash -e script with backticks and $(printf INJECTED) in the message: commit subject was "Love BACKTICK and INJECTED".
- MUS-6: real get_video_durations with HTTP 503: Short first gives grace.md = Short, then grace-1.md = full song; full song first gives one correct page.
- MUS-7: 45-day-old entry: queue {} on disk, new_music=false. 5-day-old entry stays. Run log shows expiry at 60 days; the committed queue still has the entry.
- MUS-8: two fixtures returned True with the file unchanged. Bot commits 219, without a _music file 206, 2026-01-17 to 2026-08-18.
- Correct-behaviour claims checked: parseable front matter for an ordinary title (confirmed, "Plain: colon"); 268 runs since 2026-04-03, 267 success, 1 failure on 2026-05-27 (confirmed; 261 successful scheduled, 6 manual).

# Missed defects
1. main() adds the ID to the tracker before create_music_entry. If creation raises for one song and another succeeds in the same run, the tracker is committed and the failed song is never retried (fixture).
2. A failed first playlist request ends with new_music=false and exit 0, so an API outage or an invalid key shows as a successful run (fixture, HTTP 503).
3. A failed thumbnail download is ignored: the page is written with a cover_image path to a file that does not exist (fixture). All 76 current cover_image files exist.
