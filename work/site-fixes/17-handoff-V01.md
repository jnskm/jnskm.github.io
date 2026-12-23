---
task: site-fixes
chunk: 17 handoff
version: V01
description: Session handoff for 2026-12-22 - published state, owner actions, unanswered questions, unfixed defects, and commands to resume
status: done
created: 2026-12-22T14:05:45-08:00
started: 2026-12-22T14:05:40-0800
finished: 2026-12-22T14:05:45-08:00
produced_by:
  session_id: 4247f0bd-bb49-4b6f-ba20-7695c44bdff4
  model: claude-opus-5-6
  mode: inline
  tools: [Bash]
inputs:
  - file: work/PROGRESS.md
    sha256: 511b75add94612bd92059732973bce1062a27f4b738ac5dfa94723ed6206c2c9
    commit: 3571940
  - file: work/site-fixes/00-fixes-record-V01.md
    sha256: a50f627fc5e933921676ace9cd915ba9bafa2f07937273c0090ca48dc288b18b
    commit: 3675359
  - file: work/site-review/11-summary-V01.md
    sha256: 8d0df42ebda09380a11956ca2ea5f238fb1e43063170d8669ff2fc9f37c619a1
    commit: c7be473
  - file: data/library/library.json
    sha256: af0cadcd5f4292efbfddcba0a8ff0aec1b8e5dcd5b4b33e707721474a9987864
    commit: 78869ae
method: Read the records above and the repository state; built the working tree and compared it with jnskm.com; wrote this file and a pointer section in SESSION_HANDOFF.md.
verification: Live comparison and open-alert count were run while this file was written. Not reviewed by a second agent.
limits: |
  Safari, Firefox and real phones were not tested. The exact GitHub Pages build (Jekyll 3.10) was not run locally.
  This file cannot name the commit that adds it; git log -- work/site-fixes/17-handoff-V01.md gives it.
supersedes: none
---

# Handoff: code review, site fixes and import job, session 2026-12-22

## Published state

- `origin/main` and local `main` are at `12ffedb`. jnskm.com serves that commit; every built page matches the live page.
- Dependabot: 0 open alerts (`addressable` 2.10.0 closed alerts 12-25).
- Import job: run 51181358538 succeeded on GitHub with the new script and created `_music/exactly-as-you-are.md`.
  The Apple Music lookup worked there. The Spotify lookup failed with HTTP 400.
- `task/site-fixes` holds record commits that are not pushed. They contain only `work/` files and
  `SESSION_HANDOFF.md`, which the site build excludes. `task/site-review` and `task/addressable-2-10-0` are merged.

## User decisions on 2026-12-22

- Fix visitor-facing problems first, then the import job.
- Automate streaming links as much as possible.
- Merge both branches, push, and run the import job once: approved and done. A later push needs a new approval.
- The user has Spotify Premium, so the automatic Spotify lookup stays.

## Actions for the site owner

1. **Spotify login.** `SPOTIFY_CLIENT_ID` and `SPOTIFY_CLIENT_SECRET` exist in GitHub (saved 2026-07-12), but
   Spotify answers `invalid_client`. Copy both values from one app at https://developer.spotify.com/dashboard into
   https://github.com/jnskm/jnskm.github.io/settings/secrets/actions. Do not paste the secret into a chat.
   Check that the site fits the "personal, non-commercial project" terms. 58 of 77 song pages have no Spotify link.
2. **DistroKid.** 23 song pages have no Apple Music link because the Apple catalogue has no release with the same
   title. Examples: Rest, Joy, First Love. Check whether they were released or have other titles.
3. **TinyPNG API key.** Revoke it if that has not been done. It remains in the public git history.
4. **"Exactly As You Are" page.** Add the Bible verse, inspiration and lyrics. Empty sections are hidden until then.

## Questions the user has not answered

1. Should the Music page link to the 8 playlist pages? Nothing links to them.
2. Are these themes right? They were proposed from the title and Scripture reference, and they decide which playlists
   and homepage results show the song.

| Song | Proposed themes |
|---|---|
| 99 and One | lonely, forgotten, loved, restored |
| Forgiven | guilty, ashamed, forgiven |
| He Knows Your Name | afraid, forgotten, loved |
| King of Kings | hopeful, trusting |
| My Shepherd | afraid, peaceful, trusting |
| My Shepherd remix (Korean) | afraid, peaceful, trusting |
| Step By Step | waiting, hopeful, trusting |
| The New Has Come | ashamed, restored, hopeful |
| Three Days | guilty, forgiven, loved |

3. Should the local tools below be fixed next?

## Unfixed defects in local tools (chunk 13)

Visitors are not affected directly. Details: `work/site-review/03-*` and `04-*`; confirmations: `07-*` and `08-*`.

| Finding | Location | Defect |
|---|---|---|
| HE-7 | `scripts/edit_server.py:121` | Accepts writes from any web origin while `bin/serve` runs. Chrome 159 blocked the cross-site write by default. |
| A4 | `scripts/migrate_to_github_io_simple.sh:28` and the full version | Running either script again overwrites current songs, layouts and scripts with old copies. Do not run them. |
| A5 | `scripts/split_lesson_titles.py:153` | A second run can erase saved lesson subtitles. |
| A6 | `scripts/compress_images.rb:76` | Compressing book and album covers fails; the file stays unchanged. |
| A7 | `scripts/watch_images.rb:69` | Compresses its own output again and overwrites the backup. Fix together with A6. |
| A8 | `scripts/compress_images.sh:86` | Syntax error; the script compresses nothing. |

Known behavior that was not changed: a longer re-upload with an existing title creates a second song page
(`scripts/check_new_music.py`), and content typed under "Listen On" in a song file is not shown in production
(`_layouts/music.html`).

## Next steps

1. When the user says the Spotify secrets are saved, run the lookup without saving:
   `gh workflow run check-new-music.yml --ref main -f test_spotify=true`, then read the log. If the matches are
   right, the next daily run adds the links.
2. Rebuild the song library so that "Exactly As You Are" appears in "Stay a Moment" and the playlists. Order:
   `build_song_library.py` (needs the local .wav folder), `build_playlists.py`, `build_library.py`, `build_moments.py`,
   all in `scripts/`. The song has no themes yet; propose them to the user.
3. Apply the user's answers to the three questions.
4. Possible addition, not requested: fill in the Bible verse for new songs automatically.

## Commands for checks

Run from the repository root. `OUT` is any temporary directory.

- Build: `/bin/bash work/site-fixes/build.sh OUT production`
- Links and pages: `python3 work/site-fixes/check_site.py OUT`
- Homepage in Chrome: `python3 work/site-fixes/test_homepage.py OUT 4317` (connection-reset messages from its local server are harmless)
- Import job with a mocked network: `python work/site-fixes/test_import_job.py`, in a virtual environment with `python-slugify`, `SPOTIFY_*` unset
- Live site against the build: `python3 work/site-fixes/check_live.py OUT`

Before a push: `git fetch` first, because the daily job commits to `main`. `git push` waits for a macOS Keychain
prompt that the user must answer.
