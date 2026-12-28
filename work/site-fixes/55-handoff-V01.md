---
task: site-fixes
chunk: 55 handoff
version: V01
description: State of the site after the inspiration texts were published; the Suno lookup waits for the owner's sign-in.
status: paused at the owner's request
created: 2026-12-28 08:23
produced_by: {session: 398f50e6-3d7b-4acc-9348-a92969f8a972, model: claude-opus-5-6, how: inline, tools: [Bash]}
inputs:
  - {file: work/PROGRESS.md, sha256: 506485cb1204ef4bdea9d6759385becccaf31ac207531474f7b3d17e1986b5c2, commit: a951dc0}
method: Written from PROGRESS.md, the chunk records 50-54, the owner's messages of 2026-12-28 and the git state.
verification: Git state, open alerts and the page counts were read when this file was written. The live site was compared at chunk 53.
limits: This file cannot name its own commit; use git log.
supersedes: 50-handoff-V01.md for the open questions and the next steps
---
# Published state

- origin/main is 99c8bbd, live on jnskm.com. 151 of 151 live files matched the build at chunk 53. Open Dependabot alerts: 0.
- Commits on task/site-fixes after origin/main are records only and are not pushed. The owner's yes on 2026-12-28 covered
  the push of 99c8bbd; the next push needs a new yes. The daily import job commits to main: run git fetch first.
- Song pages without inspiration text: 78 (chunk 52 says 79; that count included _template.md). Song pages without lyrics: all-i-got.md check-the-heart.md lean.md look-to-jesus.md 

# Owner answers, 2026-12-28

| Song | Answer | Page |
|---|---|---|
| God With Us | "sit" is the correct word; not sure about "give, walk in light" | has "sit" |
| Need Time Alone | "share the light" is probably right; the Korean verse was not mentioned | has "share the light" |
| Show Up | "shine or shout" is probably right | has it |
| Everything To Me | not sure about the first verse | unchanged |
| Korean spacing | 함께 하시네 is probably right | my-shepherd and my-shepherd-rmx-ko-20250414 have it |

The answers for chunks 51-52 (inspiration texts, Can't Feel, Steadiness) are in 52-inspirations-and-lyric-cuts-V01.md.

# Suno lookup, not done

The owner asked for a check of the lyrics in Suno. Chrome was not signed in to Suno, and the public profile suno.com/@jnskm
lists no songs. The owner has to sign in; Claude does not sign in. The sign-in page was left open in Chrome.

Look up in the signed-in library (read only):

1. All I Got, Check The Heart, Lean, Look To Jesus: full lyrics.
2. God's Got Me: the words after "I might feel shaken, but I'm".
3. God With Us: "But God says give, walk in light".
4. Everything To Me: the first verse ("Dear Lord / All I want / Is more of You").
5. God With Us, Need Time Alone, Show Up: the lines the owner answered above, and the Korean verse of Need Time Alone.

# Steps after the sign-in

1. Read each song's lyrics on its Suno page. For a public song page: save it as <slug>.html and run 46_suno_text.py in that folder.
   Leave out the text in square brackets.
2. A Suno text can differ from the published recording. Check The Heart has a local recording with verses that differ from its
   Keynote file. All I Got, Lean and Look To Jesus have no recording on this Mac.
3. Edit _music/<slug>.md. Build with /bin/bash work/site-fixes/build.sh OUTDIR production. Run check_site.py, check_song_pages.py
   and 51_inspirations.py check DIR OUTDIR (DIR holds the textutil output of the 12 Word files).
4. Commit, ask for the push, merge into main, push, then run check_live.py OUTDIR.

# Findings without a decision

- Golden: the page has "You already hear", as on the owner's slide; the transcripts have "you're already here".
- First Love has no inspiration text. MD_12, titled First Love, was used for You Stayed.
- The findings listed in 50-handoff-V01.md about the old scripts and the playlist links still apply.
