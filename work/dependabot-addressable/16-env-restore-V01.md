---
task: dependabot-addressable
chunk: 16 env-restore
version: V01
description: The merge in chunk 13 deleted the local .env file; restored from commit e3a2da1
status: done
created: 2026-12-01T12:58-0800
started: 2026-12-01T12:55:30-0800
finished: 2026-12-01T12:58-0800
produced_by:
  session_id: e7c9615d-233a-44d4-995e-a8083f7db05d
  model: claude-opus-5-5
  mode: inline
  tools: [Bash (git show, shasum, git check-ignore, bash source), Write]
inputs:
  - file: .env (blob in commit e3a2da1)
    sha256: 'same as the restored file (first 16 hex digits 8bdd713e1ca5b88a); full value not recorded here'
    commit: e3a2da1
  - file: work/dependabot-addressable/12-untrack-env-V01.md
    commit: 833c99c
  - file: work/dependabot-addressable/13-merge-push-V01.md
    commit: 35ebcfc
method:
  - 'Found .env missing when a check in chunk 15 failed with "sed: .env: No such file or directory".'
  - 'git show e3a2da1:.env > .env'
  - 'Checked: size (49 bytes), sha256 of the restored file equal to sha256 of the e3a2da1 blob, git ls-files .env (empty), git check-ignore -v .env (.gitignore:14), git status --porcelain (empty), and that `source .env` in bash sets a 32-character TINYPNG_API_KEY.'
verification: Command output copied from the session. Not reviewed by a second agent.
limits:
  - The restored content equals the committed version in e3a2da1. git status was clean at the start of the session, so the local file then had the same content; a local edit made outside git between then and 11:44 would not be recoverable this way. None is known.
  - No other ignored or untracked file was removed by the merge: .env was the only file deleted in the merge diff.
supersedes: none
---

# Local .env deleted by the merge, then restored

## What happened

| Time (-0800) | Event |
|---|---|
| 11:44:06 | Chunk 12 (`833c99c`, on `task/dependabot-addressable`): `git rm --cached .env`, `.env` added to `.gitignore`. The local file stayed (49 bytes). |
| 11:44:39 | Chunk 13: `git switch main` (tracks `.env`), `git merge --ff-only origin/main` (still tracks it), then `git merge --no-ff task/dependabot-addressable`. The merge applied `833c99c`'s deletion of `.env` to the working tree and removed the file from disk. |
| 11:45 onward | The pre-commit hook printed `TINYPNG_API_KEY not set` on each commit, because `.env` was missing. No images were staged, so no compression was skipped. |
| 12:55 | A check in chunk 15 failed with `sed: .env: No such file or directory`. |
| 12:56 | Restored with `git show e3a2da1:.env > .env`. |

Chunks 12, 13 and 15 V01 state or imply that the local `.env` was kept; that was true until the merge
at 11:44:39 and not after it, until 12:56.

## State after the restore

- `.env`: 49 bytes; sha256 equal to the `e3a2da1` blob.
- Not tracked (`git ls-files .env` is empty); ignored by `.gitignore:14`; `git status` is clean.
- `source .env` in bash sets a 32-character `TINYPNG_API_KEY`, which is what `.git/hooks/pre-commit` does.

## Procedure note

When a task branch stops tracking a file that the target branch still tracks, merging the task branch
into the target deletes the working-tree copy of that file. Copy the file aside before the merge, or
restore it afterwards with `git show <commit-before-the-removal>:<path> > <path>`.
