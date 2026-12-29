# Work progress

## Task: site-fixes

Branch: `task/site-fixes` (from `task/site-review`). Decisions 2026-12-22: visitor-facing fixes first, then the
import job; automate streaming links as much as possible.

| # | Chunk | Status | Output |
|---|---|---|---|
| 01-10 | fixes (one commit each) | done | `site-fixes/00-fixes-record-V01.md` |
| 11 | review-import-job (workflow agent) | done; no blocking defect | `site-fixes/11-review-import-job-V01.md` |
| 12 | review-public-site (workflow agent) | done; no blocking defect | `site-fixes/12-review-public-site-V01.md` |
| 14 | fixes from chunks 11 and 12 | done | commit `site-fixes 14` |
| 15 | merge, push, live check | done | `main` b7a75c3 pushed 2026-12-22; 129 live files match the tested build; 25 of 25 Dependabot alerts fixed |
| 16 | import job run 51181358538 | done | created `_music/exactly-as-you-are.md` (12ffedb); Apple lookup works from GitHub Actions; Spotify lookup failed with HTTP 400 (login rejected) |
| 17 | handoff | done | `site-fixes/17-handoff-V01.md` |
| 13 | contracts and local tools HE-7, A4 to A8 (workflow `wf_4b535da7-6f1`) | done | `site-fixes/13-contracts-V01.md`, `13a-` to `13d-*-V01.md` |
| 13e-13h | verification and clarity review of 13a-13d (13e took about 10 minutes) | done; defects corrected in 20 | `site-fixes/13e-` to `13h-*-V01.md` |
| 18 | shorten playlist "For drawing near to God", 60 to 15 songs (user decision 2026-12-23) | done | commit `site-fixes 18` |
| 19 | playlist links on the Music page (user decision 2026-12-23) | done | commit `site-fixes 19` |
| 20a-20d | corrections from 13e-13h | done | commits `site-fixes 20a` to `20d` |
| 21a-21c | verification of 18-20 (workflow `wf_2194a51b-e17`) | done; 18 and 19 pass, defects in 20 corrected in 22 | `site-fixes/21a-` to `21c-*-V01.md` |
| 22a-22b | corrections from 21a, 21b | done | commits `site-fixes 22a`, `22b` |
| 23 | verification of 22 (subagent, about 6 minutes) | done; 10 of 10 corrections hold, 2 new defects corrected in 23b | `site-fixes/23-verify-last-corrections-V01.md` |
| 23b | `bin/serve` process check; watcher start with a broken link | done; own tests only, not checked by a second agent | commit `site-fixes 23b` |
| 24 | handoff | done | `site-fixes/24-handoff-V01.md` |
| 25 | merge, push, live check (user approved 2026-12-23) | done | `main` 46d84d0 pushed; 130 live files match the build; Music page has 8 playlist links; drawing-near lists 15 songs; 0 open Dependabot alerts |
| 26 | spotify-lookup-check: the secrets saved by the user on 2026-12-23 work; 35 matches equal the public discography | done; check the committed links after the next scheduled run | `site-fixes/26-spotify-lookup-check-V01.md` |
| 27 | "For drawing near to God" description matches its themes (user decision 2026-12-24) | done | commit `site-fixes 27` |
| 28 | cover size 1000 px in the compression scripts (user decision 2026-12-24) | done | commit `site-fixes 28` |
| 29 | the two migration scripts in the jnskm.com folder stop at the start (user decision 2026-12-24) | done | `site-fixes/29-disable-old-migration-scripts-V01.patch` |
| 30 | `bin/serve` and `build.sh` use Ruby 3.3.14 and the locked gems; preview at port 4010 (user decision 2026-12-24) | done | commit `site-fixes 30` |
| 31a-31b | verification of 23b and 26-30 (workflow `wf_d44f29ea-9e6`, 6.5 minutes) | done; commits hold, small defects corrected in 32 | `site-fixes/31a-`, `31b-*-V01.md` |
| 32 | corrections from 31: watcher with a broken link, `.claude/launch.json`, cover sizes in the guides, README limits | done; own tests only | commit `site-fixes 32` |
| 33 | handoff | done | `site-fixes/33-handoff-V01.md` |
| 34 | merge, push, live check (user approved 2026-12-24) | done | `main` ad5c17c pushed; 130 live files match the build; import run 51622331586 added 35 Spotify links; 54 of 54 Spotify links equal the public list; 0 open Dependabot alerts |
| 35 | `setup_local_compression.sh` in the jnskm.com folder stops at the start (user decision 2026-12-24) | done | `site-fixes/35-disable-old-setup-script-V01.md` |
| 36 | verse (from the cover) and lyrics (from the song's Keynote file) for "Exactly As You Are" | done | commit `site-fixes 36` |
| 37 | the daily import adds a video to the song's existing page when that page has no YouTube link | done; 24 of 24 tests pass, the new test fails on the old code | commit `site-fixes 37` |
| 38 | pages and covers for the 22 Spotify releases without a page (user decision 2026-12-24) | done | `site-fixes/38-pages-for-22-releases-V01.md` |
| 39a-39b | verification of 35-38 (workflow `wf_f4d75f7a-f60`, 135 s) | done; defects corrected in 40 | `site-fixes/39a-`, `39b-*-V01.md` |
| 40 | corrections from 39: heading of the next psalm removed from four verses (one was on `god-with-us.md`), wrong words in `forgiven.md` and `more-than-sparrows.md`, "KINGS OF KINGS" in the library; import compares titles without apostrophe or case differences and checks the Bible chapter before it adds a video to a page | done; own tests only | commit `site-fixes 40` |
| 41 | merge, push, live check of 34-40 (user approved 2026-12-24) | done | `main` 9d5f01f pushed; Pages deployment and CodeQL succeeded; 152 live files and 22 covers match the build; 0 open Dependabot alerts |
| 42 | "Literally Serious" page and cover removed from the site (user decision 2026-12-24); both files stay in git at 9d5f01f | done | commit `site-fixes 42` |
| 43 | lyrics on 66 song pages from the Keynote files, compared with audio transcripts; 24 pages have none | done; pushed 2026-12-24; longer than 5 minutes (transcription) | `site-fixes/43-lyrics-V01.md` |
| 44 | themes for the 22 new songs; song library, playlists and homepage data rebuilt | done; all themes approved by the owner 2026-12-24; pushed 2026-12-24 | `site-fixes/44-themes-and-library-V01.md` |
| 45a-45f | check of the lyrics by six agents (workflow `wf_a745b477-5ab`, 185 s) | done; certain English errors corrected in 43 | `site-fixes/45-agents-V01.md` |
| 46-47 | lyrics on 20 more song pages: 15 from the owner's text, 5 from recordings; 4 pages have none | done; pushed 2026-12-24; 5 songs wait for the owner's check | `site-fixes/46-more-lyrics-V01.md` |
| 48a-48b | check of 46-47 by two agents (workflow `wf_245a3701-9fb`, 86 s) | done; corrections in 46-47 | `site-fixes/48-agents-V01.md` |
| 49 | merge, push, live check of 43-48 (user approved 2026-12-24) | done | `main` 610df6e pushed; Pages deployment and CodeQL succeeded; 151 live files match the build; 0 open Dependabot alerts |
| 50 | handoff: published state, 11 questions for the owner, steps after the answers | done; paused at the owner's request | `site-fixes/50-handoff-V01.md` |
| 51 | evidence for questions 7-9 and inspiration drafts for 12 songs from the owner's Word files | done; waits for the owner | `site-fixes/51-devotional-sources-V01.md` |
| 52 | inspiration texts on 13 song pages; unsung text removed from Can't Feel and Steadiness (user decisions 2026-12-28) | done; own tests only; pushed 2026-12-28 | `site-fixes/52-inspirations-and-lyric-cuts-V01.md` |
| 53 | merge, push, live check of 49-52 (user approved 2026-12-28) | done; questions 2-6, 10 and 11 of chunk 50 wait for the user | `site-fixes/53-publication-V01.md` |
| 54 | Suno lookup: lyrics for All I Got, Check The Heart, Lean, Look To Jesus; wording in God's Got Me, God With Us ("give, walk in light"), Everything To Me (first verse). User answers 2026-12-28: "sit" (God With Us), "share the light" (Need Time Alone, probable), "shine or shout" (Show Up, probable), spacing "함께 하시네" (probable); the pages already have these four | done in chunk 56 | -- |
| 55 | handoff: published state, owner answers, Suno lookup steps | done; paused at the owner's request | `site-fixes/55-handoff-V01.md` |
| 56 | lyrics for the last 4 pages and corrections on 3 pages from the owner's Suno library | done; own tests only; pushed 2026-12-28; one line of Check The Heart waits for the user | `site-fixes/56-suno-lyrics-V01.md` |
| 57 | merge, push, live check of 53-56 (user approved 2026-12-28) | done; one Check The Heart line waits for the user | `site-fixes/57-publication-V01.md` |
| 58 | Suno profile names Mareon and KA Choir removed from the playlist pages (user decisions 2026-12-29) | done; own tests only | `site-fixes/58-playlist-profile-labels-V01.md` |
| -- | open after 40: 22 new songs and "Exactly As You Are" have no themes, so they are in no playlist; `data/library` rebuild needs the two "you-see-me" songs separated; playlist layout finds a song page only by its YouTube link; Short imported before the full video keeps the page | waits for the user | `site-fixes/38-*`, `39b-*` |

## Task: streaming-links

| # | Chunk | Status | Output |
|---|---|---|---|
| 01-03 | sources: apple, spotify, amazon-and-aggregators (workflow `wf_231736db-1bb`) | done | `streaming-links/01-` to `03-*-V01.md` |
| 04 | verify-sources (workflow agent) | done; no claim refuted | `streaming-links/04-verify-sources-V01.md` |

## Task: site-review

Branch: `task/site-review` (from `main` at `82ebd2e`). Started 2026-12-22.
Goal: answer "is our code working correctly?" with checked findings. Findings are reported to the
user; site code is not changed by the review.

| # | Chunk | Status | Output |
|---|---|---|---|
| 00 | overlay (007 overlay, `_config.yml` exclude, `.gitignore`) | done | `CLAUDE.md`, `.claude/memory/` |
| 01 | review-music-automation (workflow agent) | done | `site-review/01-review-music-automation-V01.md` |
| 02 | review-site-build (workflow agent) | done | `site-review/02-review-site-build-V01.md` |
| 03 | review-homepage-and-editor (workflow agent) | done | `site-review/03-review-homepage-and-editor-V01.md` |
| 04 | review-authoring-scripts (workflow agent) | done | `site-review/04-review-authoring-scripts-V01.md` |
| 05-08 | verify 01-04 (workflow agents) | done | `site-review/05-` to `08-verify-*-V01.md` |
| 09 | completeness-check (workflow agent) | done | `site-review/09-completeness-check-V01.md` |
| 10 | live-browser-check (main session) | done (11:26-11:28) | `site-review/10-live-browser-check-V01.md` |
| 11 | summary | done | `site-review/11-summary-V01.md` |

Chunks 01-09 ran in workflow `wf_d1afb100-d92` (755 s). Agent index: `site-review/agents-V01.md`. Fixes wait for the user's decision.

## Task: dependabot-addressable

Branch: `task/dependabot-addressable` (from `main` at `e3a2da1`).
Goal: close Dependabot alerts 6-11 (addressable 2.9.0 → 2.9.1) and record whether each
advisory's vulnerable code is reachable from this site's builds.

| # | Chunk | Status | Output |
|---|---|---|---|
| 01 | alert-inventory | done (11:22:43-11:23:31, under 1 min) | `dependabot-addressable/01-alert-inventory-V02.md`, `01-alert-inventory-V01.json` |
| 02 | lockfile-bump | done (11:23:38-11:27, about 4 min) | `dependabot-addressable/02-lockfile-bump-V02.md`, `02-addressable-checks.rb` |
| 03 | reach-idna-display (workflow agent) | done (11:28:47-11:30:33) | `dependabot-addressable/03-reach-idna-display-V01.md` |
| 04 | reach-normalize-path (workflow agent) | done (11:28:46-11:33:33) | `dependabot-addressable/04-reach-normalize-path-V01.md` |
| 05 | reach-template-match (workflow agent) | done (11:28:46-11:32:17) | `dependabot-addressable/05-reach-template-match-V01.md` |
| 06 | verify-idna-display (workflow agent) | done (11:32:01-11:34:39) | `dependabot-addressable/06-verify-idna-display-V01.md` |
| 07 | verify-normalize-path (workflow agent) | done (11:34:00-11:36:44) | `dependabot-addressable/07-verify-normalize-path-V01.md` |
| 08 | verify-template-match (workflow agent) | done (11:32:36-11:35:17) | `dependabot-addressable/08-verify-template-match-V01.md` |
| 09 | pages-build (workflow agent) | done (11:28:46-11:32:19) | `dependabot-addressable/09-pages-build-V01.md` |
| 10 | exclude-work (add work/ to _config.yml exclude) | done (11:40:46-11:42, about 2 min) | `dependabot-addressable/10-exclude-work-V02.md` |
| 11 | summary | done (11:42:24-11:44, about 2 min) | `dependabot-addressable/11-summary-V01.md` |
| 12 | untrack-env (git rm --cached .env; .gitignore) | done (11:43:51-11:45) | `dependabot-addressable/12-untrack-env-V01.md` |
| 13 | merge-push (merge into main, build, push) | done (11:44:39-11:46) | `dependabot-addressable/13-merge-push-V01.md` |
| 14 | post-push-check (alerts closed, Pages build) | done (11:45:30-12:35; 47 min of it was the push waiting on a Keychain prompt) | `dependabot-addressable/14-post-push-check-V01.md` |
| 15 | handoff | done (12:54:03-13:00) | `dependabot-addressable/15-handoff-V02.md`; pointer section at the top of `SESSION_HANDOFF.md` |
| 16 | env-restore (merge in chunk 13 deleted local .env; restored from e3a2da1) | done (12:55:30-12:58) | `dependabot-addressable/16-env-restore-V01.md` |

Chunks 03-09 ran in workflow `wf_2127d054-214` (11:28:46-11:38, 569 s, 7 agents, 0 errors), script `dependabot-addressable/reachability-workflow.js`. Every agent finished in under 5 minutes; the longest was chunk 04 (4 min 47 s). Header fields workflow_run_id, agent_id, transcript and prompt were filled by the main session (`fill-agent-headers.py` plus a second pass, described in that file). Transcripts are gzipped next to each chunk file and are not committed (`.gitignore`: `work/**/*.jsonl.gz`).

Decisions (2026-12-01): merge to main and push — user chose yes; `.env` — user chose untrack and ignore (chunk 12; key revocation is the user's step). Still open: local Ruby < 3.2; Liquid escaping in `check_new_music.py`.

Result (2026-12-01 12:35): main pushed at 35ebcfc; Dependabot alerts 6-11 fixed; Pages build 46738947089 succeeded; work/ and .env return 404 on jnskm.com. Chunk 14 and this line are committed after the push and go out with the next push of main.

## Task: addressable-2-10-0

Branch: `task/addressable-2-10-0` (from `main` at `82ebd2e`). Goal: close Dependabot alerts 12-25.

| # | Chunk | Status | Output |
|---|---|---|---|
| 01 | lockfile-bump | done; merged and pushed 2026-12-22, alerts 12-25 fixed | `addressable-2-10-0/01-lockfile-bump-V01.md` |
