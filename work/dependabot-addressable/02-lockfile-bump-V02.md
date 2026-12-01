---
task: dependabot-addressable
chunk: 02 lockfile-bump
version: V02
description: Change addressable 2.9.0 to 2.9.1 in Gemfile.lock and test the change with a site build and the advisory example inputs
status: done
created: 2026-12-01T11:42:09-0800
started: 2026-12-01T11:23:38-0800
finished: 2026-12-01T11:27-0800
produced_by:
  session_id: e7c9615d-233a-44d4-995e-a8083f7db05d
  model: claude-opus-5-5
  mode: inline
  tools: [Bash (ruby -S bundle, jekyll build, diff, sed, perl alarm), Write, Edit]
inputs:
  - file: Gemfile.lock (before)
    sha256: 2ea93579223687b8ab0806cc425dd751d43ec1b03e6949831f093738529c7f48
    commit: e3a2da1
  - file: Gemfile.lock (after)
    sha256: c824d8d4de2dbe32fa62f120bcb77ee2cb47d60b79f1c8bc57d3ce30fc2bd86d
    commit: (same commit as this file)
  - file: work/dependabot-addressable/02-addressable-checks.rb
    sha256: f986cde1bf9e49750c5eb1bf1b34a572a08e1ac241341416ead876dec4207e62
    commit: (same commit as this file)
  - file: work/dependabot-addressable/01-alert-inventory-V01.md
    commit: 159174d
method:
  - Ran `ruby -S bundle install` in the repository with frum Ruby 3.1.2 / Bundler 2.6.8. It rewrote Gemfile.lock (public_suffix 7.0.5 -> 6.0.2). Reverted with `git checkout -- Gemfile.lock`.
  - Copied Gemfile and Gemfile.lock to scratchpad/build/before; with BUNDLE_GEMFILE pointing there, ran bundle install and `jekyll build -s . -d scratchpad/build/site-before`.
  - Edited Gemfile.lock line 4 with sed (addressable (2.9.0) -> (2.9.1)).
  - Copied the edited files to scratchpad/build/after; bundle install; `jekyll build -s . -d scratchpad/build/site-after`.
  - '`diff -r` of the two site outputs.'
  - Ran 02-addressable-checks.rb for each alert against both scratch bundles, each run under a perl `alarm` wall-clock limit (20 s; 30 s for alert 7).
verification: Results below are command output copied from the session. Not reviewed by a second agent.
limits:
  - Builds used public_suffix 6.0.2, not the locked 7.0.5, because 7.0.5 requires Ruby >= 3.2 and the newest local Ruby is 3.1.2. The exact locked gem set (addressable 2.9.1 + public_suffix 7.0.5) was not installed or run.
  - The deployed site is built by GitHub Pages (legacy build), which does not use this Gemfile.lock; this chunk does not test the deployed build.
  - The checks show the advisory example inputs behave differently in 2.9.1. They do not show whether this site's build ever calls the affected functions; chunks 03-08 cover that.
  - Alert 8's input was run on Ruby 3.1.2, which the advisory lists as vulnerable. Alert 7's advisory lists Ruby 3.1 as vulnerable and 3.2+ as not affected.
supersedes: "02-lockfile-bump-V01.md. V01 front matter did not parse as YAML: 1 value(s) began with a backtick, which YAML does not allow in a plain scalar. V02 quotes those values. No other change."
---

# Lockfile bump: addressable 2.9.0 → 2.9.1

## Change

`Gemfile.lock`, one line (generated file):

```diff
-    addressable (2.9.0)
+    addressable (2.9.1)
       public_suffix (>= 2.0.2, < 8.0)
```

The dependency line under it is unchanged. The rubygems.org gemspec for addressable 2.9.1
declares `public_suffix >= 2.0.2, < 8.0` and `required_ruby_version >= 2.2`, the same as the
locked 2.9.0 entry. jekyll 4.3.4 requires `addressable ~> 2.4`, which 2.9.1 satisfies.

The line was edited with `sed` instead of `bundle lock --update addressable`. With the local
Ruby 3.1.2, Bundler re-resolves `public_suffix` to 6.0.2 (see the next section), so
`bundle lock` would also have changed that line.

## Local Ruby cannot install the locked public_suffix

- `public_suffix 7.0.5` declares `required_ruby_version >= 3.2`.
- Every Ruby on this machine is older: frum 3.1.2 (used by `bin/serve`), Homebrew 3.0.2, system 2.6.10.
- `public_suffix (7.0.5)` entered the lockfile in Dependabot PR #2 (commit `962cd4d`, 2026-04-08).
  Since then, `bundle install` on this machine re-resolves it to 6.0.2 and rewrites Gemfile.lock.
  `SESSION_HANDOFF.md:106-108` records a related build failure and a workaround (building with
  a standalone jekyll 4.4.1).
- Ruby 3.1 reached end of life in March 2025 (ruby-lang.org branch maintenance schedule; not
  re-checked in this session).

This condition existed before this task and is not changed by it.

## Build comparison

| Build | addressable | public_suffix | Result | Files |
|---|---|---|---|---|
| site-before | 2.9.0 | 6.0.2 | success, 0.58 s | 231 |
| site-after | 2.9.1 | 6.0.2 | success, 0.39 s | 231 |

`diff -rq` reports one differing file, `feed.xml`. With the feed-level `<updated>` element
removed (it holds the build time: 11:24:45 vs 11:24:53), `feed.xml` is identical. The other
230 files are byte-identical.

## Advisory example inputs, 2.9.0 vs 2.9.1 (Ruby 3.1.2)

| Alert | Input | 2.9.0 | 2.9.1 |
|---|---|---|---|
| 6 | `normalize_path("/../../public/x/../../secret")` | `"/public/x/secret"` | `"/secret"` (RFC 3986 result) |
| 9 | `normalize_path("/" + "a/"*4000 + "../"*4000)` (20 KB) | 0.859 s | 0.001 s |
| 10 | `display_uri.host` of `https://xn--google-.example.org/` | `"google.example.org"` | `"xn--google-.example.org"` |
| 11 | `display_uri.host` of `http://xn--abcmoc-dm0c.com/` | contains U+202E (bidi override) | `"xn--abcmoc-dm0c.com"`, no control characters |
| 7 | template `{/segments*}`, input `/` + n×`a` + `!`; n = 18, 20, 22, 24 | 0.015, 0.057, 0.230, 0.979 s | 0.000 s for each n |
| 8 | template `/repos{/owner,repo,ref}`, input `/repos/` + 2000×`a` + `!` | 8.976 s | 0.000 s |

All match results for alerts 7 and 8 were `nil` (no match) in both versions; only the time differs.

The first alert 7 input (30 `/` characters) ran in 0.000 s on both versions and did not reach the
slow path. The regex 2.9.0 generates for `{/segments*}` is
`(?:\/?(?:unreserved)*?)*`: the separator `/` is optional, so a run of letters can be split
in 2^n ways. 2.9.1 generates `(?:\/(?:unreserved)*?)*` (separator required). The input was changed
to letters, and the script records the new input.

## Changes to the local environment

`bundle install` installed `addressable 2.9.1` into frum Ruby 3.1.2's gem directory
(`~/.frum/versions/3.1.2/lib/ruby/gems/3.1.0`). Bundler reported `public_suffix 6.0.2` as "Using"
(already installed). No other gems were installed or removed.
Gemfile.lock in the repository has only the one-line change above.
