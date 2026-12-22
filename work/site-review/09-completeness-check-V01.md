---
task: site-review
chunk: "09 completeness-check"
version: V01
description: Gaps, undetermined findings and contradictions across reviews 01-08, with 3 checks
status: done
created: 2026-12-22 11:35:04 PST
started: 2026-12-22 11:35:04 PST
finished: 2026-12-22 11:37:47 PST
produced_by: workflow agent (verifier), model claude-opus-5-6; tools Bash; session, run and agent IDs not established by the agent
inputs:
  - {file: work/site-review/01-review-music-automation-V01.md, sha256: a5a03b96895dee36de2fbca6a4d36f77e915081f1507eead57ed92aff6c935c6, commit: uncommitted}
  - {file: work/site-review/02-review-site-build-V01.md, sha256: a277ed80905371cb08a55d11bb175c879bbdd0f74cfaebf97069fb6b78f51827, commit: uncommitted}
  - {file: work/site-review/03-review-homepage-and-editor-V01.md, sha256: abf618bac6df5905deede5726457765f97fcf862b62c38579f85b8c324c646e1, commit: uncommitted}
  - {file: work/site-review/04-review-authoring-scripts-V01.md, sha256: 67825ec4bf55c8f4454cf5ebd0af0e29f0630c6268a5ed1a287579b1d7c673b4, commit: uncommitted}
  - {file: work/site-review/05-verify-music-automation-V01.md, sha256: e7ef14457dc49ac1813981d9ef0c7f01a69b944bf98e20986aaa49fe276b4a68, commit: uncommitted}
  - {file: work/site-review/06-verify-site-build-V01.md, sha256: de05bc1b6f40f8b9c88648ca7b207303a1baef5aa114607c966ae8b2d6d9f725, commit: uncommitted}
  - {file: work/site-review/07-verify-homepage-and-editor-V01.md, sha256: 1ea5da8b34d39e4f1a6f45f13704980e29253979f3a6d1b5b226f9a8cde773c1, commit: uncommitted}
  - {file: work/site-review/08-verify-authoring-scripts-V01.md, sha256: b8a51a142be322f399a8a2a1629ef9f3f524db2fd3e4db6c4a88a6ff108eefa8, commit: uncommitted}
  - {file: work/site-review/10-live-browser-check-V01.md, sha256: b39bcb9bba5f887c32f3a3d356b0def1c9e76129c8a5f29b409b6f642d9ddd1e, commit: ffb0036}
  - {file: scripts/tag_song_themes.py, sha256: ae65af1303b814efb04d30410c7405933378a5daa3b68b8f53bcf2156e139105, commit: c39e918}
  - {file: scripts/filter_chunks.py, sha256: bb728162ebe77bb4e8d367f10e012792ecb8458a6bb1860fcb1c21017bb156a5, commit: c39e918}
  - {file: scripts/draft_inspiration.py, sha256: 986c33133d47a10f5726d2d2cbba6fa0d736218be4776e482344dbbcfe4b2600, commit: 528283f}
  - {file: scripts/edit_server.py, sha256: a7cbc88b5eacdd9800be354780e668a20616c6cfa4820eaff9e48ad6dda7d603, commit: 528283f}
  - {file: assets/js/inline-edit.js, sha256: da8a110459dab4757d2c0bd6edddd4bc2a38e2525762da585cbfd72492ddae84, commit: 528283f}
  - {file: assets/js/stay-a-moment.js, sha256: 633b5d6adb3f3bd713c1b0c0704e51c2df406c0d1010a18f47e72b4ee1e19aab, commit: a8d05a2}
method: Read 01-08 and 10; git ls-files (361 files); file names searched in 01-08; private clone clone-09 at ffb0036; scripts saved beside this file with prefix 09-completeness-check-V01-. Prompt text is in the workflow script.
verification: not verified by a second party
limits: 3 checks only; model APIs mocked; Chrome only, headless; see Gaps
supersedes: none
---

## VERDICT UP FRONT

All 31 findings have a confirmed verdict. Three checks ran. The inline editor works; the HE-7 write is blocked by default in Chrome 159; HE-2 is confirmed on the live site; no current Short-as-song case was found. The main contradictions are the 64/69 placeholder count, the "builders reproduce" statement in 04, and the fix location for playlist links.

## Gaps
- Before this check, filter_chunks.py, tag_song_themes.py and draft_inspiration.py had not been run with a model reply (04 Not checked). Closed by check 3, mocked only.
- Before this check, inline-edit.js had not been executed and the HE-7 cross-origin write had not been sent from a browser (03, 07). Closed by check 2 for Chrome 159.
- MUS-6 was 'happening now: unknown'. Check 1 found no current case among the 71 song pages whose video duration was read.
- No review names these tracked files individually: assets/css/custom.css, _layouts/.gemini/settings.json, the 4 published _bible_studies pages, MIGRATION_GUIDE.md, .gitignore, the 2 scripts/__pycache__ .pyc files, .DS_Store, .vscode/settings.json, .claude/launch.json, the 3 prompt files (existence checked only), site-steward/tests. The rendered pages, stylesheet and fonts were covered only through page, link and asset checks.
- Not run by any review: bin/serve, setup_local_compression.sh in full, fetch_streaming_urls.py main(), extract_book.py on 9 of 10 books, site-steward screenshots.
- CONTENT_GUIDE.md, MIGRATION_GUIDE.md and docs/MUSIC-AUTOMATION.md were not compared with the current code. Book passages were checked by pattern, not read.
- Safari/WebKit was not tested. Jekyll 3.10 rendering of invalid front matter (MUS-4) was not tested; 05 used Jekyll 4.4.1.
- No finding lacks a verdict: all 31 (MUS 8, 02 8, HE 7, A 8) are recorded as confirmed. The 'missed defects' in 05-08 were each found by one agent and not checked by a second. Still undetermined: whether the 14 unlinked pages are intended (02-7), how many subtitles the real model would erase (A5), when Odesli stopped (MUS-3), and the cause of the 2026-05-27 failed run.

## Checks run
- 1. Shorts used as songs (MUS-6): 76 song files, 75 with a YouTube ID (come-and-rest has only a Spotify link). Duration read for 71; shortest 152 s; 4 not read. The /shorts/ address returned 200 for my-shepherd (178 s) and my-shepherd-rmx-ko-20250414 (172 s), so YouTube may treat them as Shorts, but they are not short clips.
- 2a. HE-7 in Chrome 159 (headless), from https://example.com to the real edit server handler on port 4279 in the clone: blocked by default ('Permission was denied ... loopback address space'), file unchanged. With the local-network-access permission granted, the POST succeeded and be-still.md changed. The defect is therefore limited in Chrome to sites given that permission; other browsers not tested.
- 2b. inline-edit.js in Chrome: 4 Edit buttons, section loaded, save reported 'Saved', and the text was written to be-still.md in the clone. Works. The page was live HTML with the script added, and port 4001 requests were forwarded to 4279; bin/serve was not run.
- 2c. HE-2 on the live site with moments.json held: after Back the chips show; when the data arrives the result replaces them. Confirmed in a real browser. A first attempt was inconclusive because its delay blocked the test driver; the second held the request.
- 3a. tag_song_themes.py (mock): full and fenced replies work; a reply with text after the closing fence, or a truncated one, raises JSONDecodeError and leaves songs.json unchanged; a reply covering half the songs sets the other 33 songs' themes to [] (67 to 34) with only a printed warning.
- 3b. filter_chunks.py (mock): a truncated reply leaves the book file unchanged; 5 omitted chunks are set to keep=false with filter_missing=true (line 140). A later complete run sets keep=true but never removes filter_missing. No other script reads that field, so there is no visible effect.
- 3c. draft_inspiration.py (mock): --all makes 0 calls because no current song is eligible; a fixture song produced one draft file and the song file was unchanged. Works.

## Contradictions and corrections
- HE-6 (03) says 64 of 76 song files contain '(Add lyrics here)'; 01, 02, 05, 06, 07 and 10 say 69. 69 is correct per the later counts.
- 04 'VERDICT UP FRONT' says the deterministic builders reproduce the committed output. Its own A1 says build_song_library.py output differs (100 to 107 songs), and 08 says build_scripture_library.py changes scripture.json (+14 -3). The statement holds only for build_library.py, build_playlists.py and build_moments.py.
- 04 lists extract_book.py on book 09 as working except keep/themes; 08 found lesson_title also reverts in 162 of 174 chunks.
- Fix location for the remix and First Of All links: 02/06 say correct the songs data source, 06 naming data/library/library.json. build_library.py reads songs.json and writes library.json, so an edit to library.json is overwritten by the next build. The fix belongs in build_song_library.py:419 and songs.json, as 04 A2 says.
- 02-7 counts 14 unlinked pages, 06 counts 20 unreachable. Both hold: 14 have no inbound link, 6 more are linked only from those.
- 04 A1 lists nine songs missing from the released set, 02 lists 10 song pages without a songs_lite entry. Consistent: the tenth is be-still-rmx20250501, stored under another slug with the wrong video (A2).
- 01 calls MUS-3 the reason three recent songs lack links; 05 says this is not shown for the-new-has-come (added 2026-08-17).
- Proposed fixes interact: removing empty sections from the song files (MUS-2) would remove the headings inline-edit.js needs for its Edit buttons, and edit_server.py returns 404 for a missing section. Hiding them in _layouts/music.html outside development avoids that. From reading the code, not tested.
- Duplicate findings to merge when reporting: 02-1 = A2; 02-2 is part of A1; 02-3 = MUS-2 = HE-6; MUS-8 = 06 missed defect 1.
