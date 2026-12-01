---
task: dependabot-addressable
chunk: 14 post-push-check
version: V01
description: Results of the push of main (35ebcfc) - Dependabot alert states, the GitHub Pages build, and live site responses
status: done
created: 2026-12-01T12:35-0800
started: 2026-12-01T11:45:30-0800
finished: 2026-12-01T12:35-0800
produced_by:
  session_id: e7c9615d-233a-44d4-995e-a8083f7db05d
  model: claude-opus-5-5
  mode: inline
  tools: [Bash (git push, gh api, gh run watch/view, curl), AskUserQuestion, Write]
inputs:
  - commit: 35ebcfc (main, pushed)
  - source: 'GET repos/jnskm/jnskm.github.io/dependabot/alerts (2026-12-01 12:33 -0800)'
  - source: 'GET repos/jnskm/jnskm.github.io/pages/builds/latest; gh run view 46738947089 --log'
  - source: 'https://jnskm.com (curl, 2026-12-01 12:34 -0800)'
method:
  - 'git push origin main (started 11:45:30). git-credential-osxkeychain waited for a macOS Keychain prompt; the user chose to answer it. The push finished at 12:32:56: d5f452e..35ebcfc main -> main.'
  - 'gh api .../dependabot/alerts, filtered to alerts 6-11.'
  - 'gh run watch 46738947089 --exit-status; gh run view 46738947089 --json and --log.'
  - 'curl -o /dev/null -w %{http_code} for 9 paths on https://jnskm.com with a cache-busting query string.'
verification: API, log and curl output copied from the session. Not reviewed by a second agent.
limits:
  - This file and its PROGRESS.md update are committed locally after the push; they reach GitHub with the next push of main.
  - The deployed build's addressable version is still not known; the Pages image does not contain 2.9.1 (log line 190).
supersedes: none
---

# Post-push check

## Push

`git push origin main` started at 11:45:30 and waited on `git-credential-osxkeychain get`
(a macOS Keychain prompt). After the user answered the prompt, it finished at 12:32:56:
`d5f452e..35ebcfc  main -> main`.

## Dependabot alerts

| Alert | State | fixed_at (UTC) |
|---|---|---|
| 6 | fixed | 2026-12-01T20:33:01Z |
| 7 | fixed | 2026-12-01T20:33:01Z |
| 8 | fixed | 2026-12-01T20:33:02Z |
| 9 | fixed | 2026-12-01T20:33:02Z |
| 10 | fixed | 2026-12-01T20:33:02Z |
| 11 | fixed | 2026-12-01T20:33:02Z |

No Dependabot alert for this repository is open.

## GitHub Pages build of 35ebcfc

Run 46738947089 (`pages-build-deployment`): completed, success; jobs build, deploy and
report-build-status all succeeded. `pages/builds/latest`: status `built`, commit `35ebcfc`, no error.

Lines from the build log:

| Log line | Text |
|---|---|
| 188-190 | `The following gems are missing` ... `* addressable (2.9.1)` |
| 208 | `##[warning]The github-pages gem can't satisfy your Gemfile's dependencies.` |
| 212-213 | `GitHub Pages: github-pages v232`, `GitHub Pages: jekyll v3.10.0` |
| 268 | `EntryFilter: excluded /work/dependabot-addressable` |

Line 268 shows that Jekyll 3.10.0 applies the `work/` exclude entry added in chunk 10. Lines
188-190 show that the Pages image does not contain addressable 2.9.1, so the deployed build
does not use the locked version (as chunk 09 found for 2.9.0).

## Live site (https://jnskm.com, 12:34 -0800)

| Path | HTTP |
|---|---|
| / | 200 |
| /work/PROGRESS.md | 404 |
| /work/dependabot-addressable/11-summary-V01.html | 404 |
| /work/dependabot-addressable/11-summary-V01.md | 404 |
| /.env | 404 |
| /music/99-and-one/ | 200 |
| /music/he-knows-your-name/ | 200 |
| /music/the-new-has-come/ | 200 |
