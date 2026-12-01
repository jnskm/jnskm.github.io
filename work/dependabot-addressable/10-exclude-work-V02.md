---
task: dependabot-addressable
chunk: 10 exclude-work
version: V02
description: Add work/ to the Jekyll exclude list so task records are not built or published, and fix the build failure they cause
status: done
created: 2026-12-01T11:42:09-0800
started: 2026-12-01T11:40:46-0800
finished: 2026-12-01T11:42-0800
produced_by:
  session_id: e7c9615d-233a-44d4-995e-a8083f7db05d
  model: claude-opus-5-5
  mode: inline
  tools: [Bash (jekyll build, diff, curl, ruby yaml), Write]
inputs:
  - file: _config.yml (before)
    sha256: bccc4bfa245aaa95262f4894d89939208bb5e948b257994e826c14b451ed52ca
    commit: 13632e6
  - file: _config.yml (after)
    sha256: b5c4227d1a8b2b45c8b95661812279d6465b6f5c61842fa22bea0b2a668cec63
    commit: (same commit as this file)
  - file: work/dependabot-addressable/07-verify-normalize-path-V01.md
    sha256: ff96c6b0f8dda41c070aec414da2682b7641708bdd234eac7f96efcb7a2167ad
    commit: 13632e6
  - file: work/dependabot-addressable/08-verify-template-match-V01.md
    sha256: 1dd8ca431b57fc9c53faa6e3edc57f0ade1adfddc608214ade415b94af267714
    commit: 13632e6
method:
  - Counted work/ files in the chunk 02 build outputs (find -path '*/work/*').
  - Reproduced the build failure reported by chunks 07 and 08 with `jekyll build --disable-disk-cache` (addressable 2.9.1 scratch bundle) to scratchpad/build/site-10-before.
  - Appended a comment line and `- work/` to the exclude list in _config.yml; parsed it with Ruby YAML.
  - Rebuilt to scratchpad/build/site-10-after and compared with chunk 02's site-after using `diff -rq -x work` and a timestamp-stripped diff of feed.xml.
  - Requested six paths on https://jnskm.com with curl to check how the live GitHub Pages build applies trailing-slash exclude entries.
verification: Command output copied from the session. Not reviewed by a second agent.
limits:
  - The local build ran Jekyll 4.3.4. GitHub Pages runs Jekyll 3.10.0; its handling of `work/` is inferred from the live 404 responses for other trailing-slash entries (scripts/, site-steward/), not from a Pages build of this branch.
  - '`bin/` is not excluded and https://jnskm.com/bin/serve returns 200. This chunk records that and does not change it.'
supersedes: "10-exclude-work-V01.md. V01 front matter did not parse as YAML: 1 value(s) began with a backtick, which YAML does not allow in a plain scalar. V02 quotes those values. No other change."
---

# Exclude work/ from the Jekyll build

## Problem

`_config.yml:79-89` (before this change) lists the files Jekyll excludes. `work/` was not in that list, which had
two effects:

1. Jekyll processes every `.md` file under `work/`, including its Liquid tags. On this branch,
   `jekyll build` stops with
   `Liquid syntax error (line 97): 'if' tag was never closed in work/dependabot-addressable/09-pages-build-V01.md`.
   That file quotes `{% if jekyll.environment == "development" %}` from `_layouts/music.html`.
   A merge of this branch into `main` would be expected to fail the GitHub Pages build in the same way.
   That expectation was not tested on GitHub Pages.
2. When the build succeeds, `work/` files are published on the site. The chunk 02 builds
   contained 3 such files: `work/PROGRESS.md`, `work/dependabot-addressable/01-alert-inventory-V01.json`
   and `.../01-alert-inventory-V01.html`. The site's own output in those builds was therefore
   228 files, not 231. This does not change the chunk 02 comparison, because both builds
   contained the same 3 work/ files.

## Change

```diff
-  - site-steward/
\ No newline at end of file
+  - site-steward/
+  # Task work records (work/PROGRESS.md and chunk files): kept in git, not published.
+  - work/
```

Ruby YAML parses the new `exclude` value as 11 entries ending in `"work/"`.

## Result

| Build | Exit | Files | Files under work/ |
|---|---|---|---|
| site-10-before (no `work/` exclude) | 1 (Liquid::SyntaxError) | - | - |
| site-10-after (`work/` excluded) | 0, 0.44 s | 228 | 0 |

`diff -rq -x work` between chunk 02's site-after and site-10-after lists only `feed.xml`, and
`feed.xml` is identical once the feed-level `<updated>` timestamp is removed.

## Live site check of trailing-slash exclude entries (2026-12-01)

| Path on https://jnskm.com | HTTP | Tracked in git | Excluded |
|---|---|---|---|
| scripts/README.md | 404 | yes | `scripts/` |
| site-steward/README.md | 404 | yes | `site-steward/` |
| drafts/ | 404 | no (gitignored) | `drafts/` |
| SESSION_HANDOFF.md | 404 | yes | yes |
| CONTENT_GUIDE.md | 404 | yes | yes |
| bin/serve | 200 | yes | no |

GitHub Pages applies directory entries written with a trailing slash, so `work/` is expected to
be excluded in the same way. `bin/serve` (the local preview script, 574 bytes, no credentials)
is published at https://jnskm.com/bin/serve because `bin/` is not in the list.
