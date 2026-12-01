---
task: dependabot-addressable
chunk: 01 alert-inventory
version: V02
description: Open Dependabot alerts on jnskm/jnskm.github.io, the locked versions, and how the site is built and deployed
status: done
created: 2026-12-01T11:28-0800
started: 2026-12-01T11:22:43-0800
finished: 2026-12-01T11:23:31-0800 (V01 commit 159174d)
produced_by:
  session_id: e7c9615d-233a-44d4-995e-a8083f7db05d
  model: claude-opus-5-5
  mode: inline
  tools: [Bash (gh api, jq, git, ruby -S bundle)]
inputs:
  - file: Gemfile.lock
    sha256: 2ea93579223687b8ab0806cc425dd751d43ec1b03e6949831f093738529c7f48
    commit: e3a2da1
  - file: Gemfile
    sha256: b96c3c35e260628f19a894535e87b2988a35e7708f8e3ed4cdc2d9f6a9f52e12
    commit: e3a2da1
  - file: work/dependabot-addressable/01-alert-inventory-V01.json
    sha256: 1a4aa43770b40bafab73893da2e733fb8842f5286640b65e6cd9a07658c13a14
    commit: (added in the same commit as this file)
  - source: GET repos/jnskm/jnskm.github.io/pages (fetched 2026-12-01)
method:
  - gh api repos/jnskm/jnskm.github.io/dependabot/alerts --paginate, saved to 01-alert-inventory-V01.json
  - Read Gemfile and Gemfile.lock; checked which locked gem declares a dependency on addressable
  - gh api repos/jnskm/jnskm.github.io/pages for the deploy build type
  - ruby -S bundle check with the frum Ruby 3.1.2 (the Ruby bin/serve uses)
verification: Alert table rows checked against 01-alert-inventory-V01.json (6 open, 5 fixed). Not independently reviewed.
limits: Reachability of each advisory in this site's build is not assessed here; chunks 03-08 cover that. The statement that a legacy Pages build ignores Gemfile.lock comes from SESSION_HANDOFF.md:109 and prior knowledge of GitHub Pages; it was not checked against current GitHub documentation in this chunk.
supersedes: "01-alert-inventory-V01.md. V01 header times (created 11:25, started 11:22, finished 11:26) were estimates written without reading the clock. V02 uses the time printed by `date` at branch creation (11:22:43) and the V01 commit time (11:23:31). The body is unchanged."
---

# Open Dependabot alerts: addressable 2.9.0

## Open alerts (6)

All six open alerts are for `addressable`, locked at 2.9.0 in `Gemfile.lock:4`. All six are
fixed in 2.9.1. Dependabot opened them on 2026-11-13; the advisories were published 2026-11-12.

| Alert | GHSA | CVE | Severity | CVSS 3.1 | Vulnerable range | Patched | Summary |
|---|---|---|---|---|---|---|---|
| 11 | GHSA-539f-xcgw-2gjg | CVE-2026-126349 | low | 3.1 | >= 2.0.0, < 2.9.1 | 2.9.1 | `display_uri` can show misleading hosts containing bidi and invisible characters |
| 10 | GHSA-9crm-g4mf-wc5j | CVE-2026-126348 | medium | 4.3 | >= 2.0.0, < 2.9.1 | 2.9.1 | `display_uri` can show misleading hosts with invalid Punycode A-labels |
| 9 | GHSA-qq38-m9mg-xjj5 | CVE-2026-126351 | medium | 5.9 | < 2.9.1 | 2.9.1 | Denial of service in URI path normalization (quadratic time) |
| 8 | GHSA-9f42-57jx-vpp3 | CVE-2026-126352 | medium | 5.9 | >= 2.3.0, < 2.9.1 | 2.9.1 | ReDoS in URI templates with multiple variables |
| 7 | GHSA-j82w-28jv-3pmj | CVE-2026-126350 | medium | 5.9 | >= 2.3.0, < 2.9.1 | 2.9.1 | ReDoS in URI templates with exploded expressions |
| 6 | GHSA-8gmh-2hhj-2hv9 | CVE-2026-126354 | medium | 4.8 | >= 2.2.5, < 2.9.1 | 2.9.1 | `normalize_path` resolves some `..` segments to the wrong path |

The six advisories fall into three code areas of addressable:

- IDNA / `display_uri`: alerts 10, 11
- `URI.normalize_path` (used by `normalize`, `join`, `==`): alerts 6, 9
- `Template#match` / `Template#extract`: alerts 7, 8

## Closed alerts (5)

Alerts 1-5 (rexml, addressable 2.8.7, concurrent-ruby 1.3.5) are in state `fixed`.

## Dependency path

- `Gemfile` declares `jekyll ~> 4.3.2`, `jekyll-paginate`, `jekyll-feed`. It does not name addressable.
- `Gemfile.lock:37` `jekyll (4.3.4)` depends on `addressable (~> 2.4)`. No other locked gem depends on it.
- `~> 2.4` allows 2.9.1, so the fix is a lockfile-only change: `bundle lock --update addressable`.
  The previous Dependabot fix (commit `76e77b8`, concurrent-ruby) used the same method.
- `addressable 2.9.0` depends on `public_suffix (>= 2.0.2, < 8.0)`; locked `public_suffix` is 7.0.5.

## How the site is built

- GitHub Pages: `build_type: legacy`, source branch `main`, path `/`, custom domain jnskm.com.
  A legacy Pages build runs GitHub's own `github-pages` gem set (Jekyll 3.10). It does not
  install gems from this repository's `Gemfile.lock`. The locked addressable version therefore
  applies to local builds (`bin/serve`, `bundle exec jekyll build`), not to the deployed build.
- `.github/workflows/check-new-music.yml` does not install Ruby gems (no `ruby`, `bundle`, or `jekyll` lines).
- Local builds use frum's Ruby 3.1.2 via `ruby -S bundle` (Bundler 2.6.8), per `bin/serve`
  and `SESSION_HANDOFF.md:105`. On 2026-12-01, `ruby -S bundle check` reported one missing gem:
  `public_suffix (7.0.5)`.

## Other finding during inventory: `.env` is tracked in a public repository

`git ls-files` lists `.env`. It contains one variable, `TINYPNG_API_KEY` (32-character value).
It was added in commit `7393a0f` (2025-12-18). The repository visibility is `PUBLIC`, and
`.gitignore` lists `.env.local` and `.env.*.local` but not `.env`. This finding is outside the
Dependabot task; it is recorded here and left for the user to decide. Removing the file from
the current tree does not remove it from git history; the key has to be revoked at TinyPNG to stop its use.
