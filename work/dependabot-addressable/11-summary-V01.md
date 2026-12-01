---
task: dependabot-addressable
chunk: 11 summary
version: V01
description: Results of the dependabot-addressable task, open findings, and the decisions left to the user
status: done
created: 2026-12-01T11:44-0800
started: 2026-12-01T11:42:24-0800
finished: 2026-12-01T11:44-0800
produced_by:
  session_id: e7c9615d-233a-44d4-995e-a8083f7db05d
  model: claude-opus-5-5
  mode: inline
  tools: [Bash (git, grep, awk), Write]
inputs:
  - file: work/dependabot-addressable/01-alert-inventory-V02.md
    sha256: 961c4f0038e44081b62df99b6e6e4561e209840f80ab799262f5831d3bb5a21f
    commit: 51e806b
  - file: work/dependabot-addressable/02-lockfile-bump-V02.md
    sha256: 80ddc1fcac65c0f6d319e1bb0068d7d64b1190958ad950f75c707504b2b80380
    commit: c11efb1
  - file: work/dependabot-addressable/03-reach-idna-display-V01.md
    sha256: eb30d49fbf3f70fdd3abc29c67f8ba8090166ae4016eff83ff555fc58aa68620
    commit: 13632e6
  - file: work/dependabot-addressable/04-reach-normalize-path-V01.md
    sha256: 41309f22b7a8eca8e660c7375b699aba56afb45c684383020d514df8b7fac327
    commit: 13632e6
  - file: work/dependabot-addressable/05-reach-template-match-V01.md
    sha256: a0d78d98a27b181c985bc91bffbefdda7be49e64ac6c546d55e7a700dbb88873
    commit: 13632e6
  - file: work/dependabot-addressable/06-verify-idna-display-V01.md
    sha256: f70ec89c8048be51fdd3704ccd07ae865926d84953d3d4b7c023463a188ea519
    commit: 13632e6
  - file: work/dependabot-addressable/07-verify-normalize-path-V01.md
    sha256: ff96c6b0f8dda41c070aec414da2682b7641708bdd234eac7f96efcb7a2167ad
    commit: 13632e6
  - file: work/dependabot-addressable/08-verify-template-match-V01.md
    sha256: 1dd8ca431b57fc9c53faa6e3edc57f0ade1adfddc608214ade415b94af267714
    commit: 13632e6
  - file: work/dependabot-addressable/09-pages-build-V01.md
    sha256: e8b2ec0a23bf908973a51e3294d5c7c296f9256f52aeff0edf453bdbff1755f5
    commit: 13632e6
  - file: work/dependabot-addressable/10-exclude-work-V02.md
    sha256: a92b7472e52497d1eb1b7fd5405f224062708905bb2310decc240d6a47e33a3c
    commit: 18a8fec
method:
  - Read the conclusions, corrections and open questions of chunks 01-10 and copied the results into the tables below, with the chunk that holds the evidence.
  - 'git fetch origin; git merge-tree --write-tree origin/main HEAD to check the branch merges into origin/main without conflicts.'
verification: Each statement below cites the chunk file that holds its evidence. Not reviewed by a second agent.
limits:
  - The alerts are still open on GitHub. They close only after the Gemfile.lock change reaches the default branch on GitHub, which this task has not done.
  - The addressable version inside the GitHub Pages build image was not determined (chunk 09).
  - The YouTube-description-to-Liquid path (finding 3) was traced in code and tested with a scratch filter call; the full path from a description through check_new_music.py to a built page was not run (chunks 04, 07).
supersedes: none
---

# Summary: Dependabot alerts 6-11 (addressable 2.9.0)

## Changes on branch task/dependabot-addressable

| Commit | File | Change |
|---|---|---|
| c586073 | Gemfile.lock | `addressable (2.9.0)` → `addressable (2.9.1)`, 1 line. Fixes all six alerts. |
| 13632e6 | .gitignore | `work/**/*.jsonl.gz` (agent transcripts stay local) |
| f10b24a | _config.yml | `work/` added to `exclude`; without it the branch's own build fails (chunk 10) |

The other commits on the branch add files under `work/`. The branch is based on `e3a2da1`.
`origin/main` has 26 newer commits (music automation, 8 files under `_music/`,
`assets/images/music/` and two tracker JSON files); `git merge-tree` reports no conflicts.

Tests: a site build with 2.9.1 and one with 2.9.0 differ only in the `feed.xml` build timestamp.
Each advisory's example input behaves as the advisory describes on 2.9.0 and does not on 2.9.1;
for example, the alert 8 input took 8.976 s on 2.9.0 and 0.000 s on 2.9.1 (chunk 02).

## Reachability of each alert in this site's local build

| Alerts | Affected addressable code | Called during `jekyll build`? | Evidence |
|---|---|---|---|
| 10, 11 | `IDNA.to_unicode`, `URI#display_uri` | No. 0 calls in a traced build; a positive control in the same process recorded calls when made. | chunks 03, 06 (confirmed) |
| 7, 8 | `Template#match`, `Template#extract` | No. `addressable/template.rb` is never loaded; Jekyll requires only `addressable/uri`. | chunks 05, 08 (confirmed; one correction about octokit, which is not in Gemfile.lock) |
| 6, 9 | `URI.normalize_path` (via `URI#normalize`) | Yes. 231 calls per build: `relative_url` (`url_filters.rb:80`, 209) and `absolute_url` (`url_filters.rb:70`, 22). | chunks 04, 07 (confirmed; 209 distinct arguments, not 231; `URI#+` is also an in-gem caller) |

For alerts 6 and 9, current arguments are site paths with no `.` or `..` segment; the longest is
85 characters. Neither alert's condition occurs with the current content. Alert 6 changes the
URL string in generated HTML; the site has no allowlist check after these filters (chunk 04).

`jekyll serve` request handling (servlet, WEBrick, em-websocket) contains no Addressable reference
(grep only; a running server was not traced).

## Deployed site (GitHub Pages)

- jnskm.com is served by GitHub Pages (DNS 185.199.108-111.153, `Server: GitHub.com`; chunk 10 session).
- The legacy Pages build uses github-pages 232 and Jekyll 3.10.0 from its own Docker image and does not
  install gems from Gemfile.lock. Build log of run 39967081638 lists `addressable (2.9.0)` among
  Gemfile.lock gems missing from the image (chunk 09).
- The Gemfile.lock change therefore closes the alerts and changes the local build, and does not change
  the deployed build. The addressable version in the Pages image was not determined.
- In Jekyll 3.9.5 source (used in place of 3.10.0), `relative_url` and `absolute_url` also call
  `URI#normalize`, so the deployed build calls `normalize_path` with the same kind of input (chunk 09).

## Other findings

1. `.env` is tracked in this public repository (commit `7393a0f`, 2025-12-18). It holds
   `TINYPNG_API_KEY` (32 characters). The key is excluded from the built site (`_config.yml` exclude)
   but is readable on GitHub. Revoking the key at TinyPNG is the step that stops its use; removing the
   file from the tree does not remove it from git history (chunk 01).
2. The local Ruby (frum 3.1.2, used by `bin/serve`) cannot install the locked `public_suffix 7.0.5`,
   which requires Ruby >= 3.2. `bundle install` on this machine rewrites Gemfile.lock to
   `public_suffix 6.0.2`. The lock has been in this state since Dependabot PR #2 (commit `962cd4d`,
   2026-04-08). The test builds in this task used `public_suffix 6.0.2` (chunk 02).
3. `scripts/check_new_music.py:822-846` copies the "Bible Verse" section of a YouTube video description
   into the body of a new `_music/*.md` file (`:919`, `:973-974`) without escaping Liquid syntax, and
   Jekyll renders Liquid in that body (`document.rb:195-198`, `renderer.rb:78-80`). Liquid tags in a
   description of a video in playlist `PLyxPXRjXeZFtRQQdEXH_pMndVzNPRDqkO` would run in the build.
   No current `_music` file contains Liquid delimiters (0 of 76). Whether every video in that playlist
   is the site owner's upload was not checked (chunks 04, 07).
4. `bin/` is not excluded, so https://jnskm.com/bin/serve returns 200. The file is the local preview
   script and contains no credentials (chunk 10).
5. Corrections made during the task: chunk 01 V02 (header times), chunks 02 and 10 V02 (front matter
   did not parse as YAML). The chunk 02 build counts (231 files) included 3 files under `work/`; the
   site's own output is 228 files (chunk 10).

## Decisions left to the user

1. Merge the branch into `main` and push. This closes the alerts on GitHub. Pushing also publishes
   the `work/` records in the public repository (not on jnskm.com, because of the exclude entry).
2. Revoke the TinyPNG key, and whether to remove `.env` from git and add it to `.gitignore`.
3. Whether to install Ruby >= 3.2 locally, or pin `public_suffix < 7` in Gemfile.
4. Whether `check_new_music.py` should escape Liquid delimiters in the text it copies (for example by
   wrapping the section in raw tags). The front matter option `render_with_liquid: false` was added in
   Jekyll 4.0 (not re-checked in this session); GitHub Pages runs Jekyll 3.10.0, so that option may not
   apply to the deployed build.
