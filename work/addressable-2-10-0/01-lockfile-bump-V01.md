---
task: addressable-2-10-0
chunk: "01 lockfile-bump"
version: V01
description: addressable 2.9.1 to 2.10.0 in Gemfile.lock (Dependabot alerts 12-25)
status: done, not merged and not pushed
created: "2026-12-22 11:29:04"
produced_by: main session (inline), claude-opus-5-6, session 4247f0bd-bb49-4b6f-ba20-7695c44bdff4
inputs:
  - "Gemfile.lock at main 82ebd2e, sha256 c824d8d4de2dbe32fa62f120bcb77ee2cb47d60b79f1c8bc57d3ce30fc2bd86d"
  - "addressable-2.10.0.gem sha256 5e13b9c001adf01dd65ad6e0d2a91d2bc07885c0ff2b83f48cbcd95e08d9de62 (equal to the value from the rubygems.org API)"
method: One line edited directly, because bundle install on local Ruby 3.1.2 rewrites public_suffix.
verification: |
  bundle check satisfied; 02-addressable-checks.rb alert6-alert11 inputs run on 2.10.0; jekyll build under Bundler, 232 files.
  The test used a scratchpad copy of the lockfile with public_suffix 6.0.2 in place of 7.0.5.
limits: |
  The inputs of advisories 12-25 were not run; the fixed version comes from the GitHub alert data (first patched version 2.10.0).
  The GitHub Pages build ignores Gemfile.lock, so this change affects the alert list and local builds, not the live site.
supersedes: none
---
