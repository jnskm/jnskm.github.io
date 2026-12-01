# Work progress

## Task: dependabot-addressable

Branch: `task/dependabot-addressable` (from `main` at `e3a2da1`).
Goal: close Dependabot alerts 6-11 (addressable 2.9.0 → 2.9.1) and record whether each
advisory's vulnerable code is reachable from this site's builds.

| # | Chunk | Status | Output |
|---|---|---|---|
| 01 | alert-inventory | done (11:22:43-11:23:31, under 1 min) | `dependabot-addressable/01-alert-inventory-V02.md`, `01-alert-inventory-V01.json` |
| 02 | lockfile-bump | done (11:23:38-11:27, about 4 min) | `dependabot-addressable/02-lockfile-bump-V01.md`, `02-addressable-checks.rb` |
| 03 | reach-idna-display (workflow agent) | running | `dependabot-addressable/03-reach-idna-display-V01.md` |
| 04 | reach-normalize-path (workflow agent) | running | `dependabot-addressable/04-reach-normalize-path-V01.md` |
| 05 | reach-template-match (workflow agent) | running | `dependabot-addressable/05-reach-template-match-V01.md` |
| 06 | verify-idna-display (workflow agent) | running | `dependabot-addressable/06-verify-idna-display-V01.md` |
| 07 | verify-normalize-path (workflow agent) | running | `dependabot-addressable/07-verify-normalize-path-V01.md` |
| 08 | verify-template-match (workflow agent) | running | `dependabot-addressable/08-verify-template-match-V01.md` |
| 09 | pages-build (workflow agent) | running | `dependabot-addressable/09-pages-build-V01.md` |
| 10 | summary | not started | `dependabot-addressable/10-summary-V01.md` |

Chunks 03-09 run in workflow `wf_2127d054-214` (started 2026-12-01T11:29-0800), script `dependabot-addressable/reachability-workflow.js`.
