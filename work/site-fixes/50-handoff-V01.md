---
task: site-fixes
chunk: 50 handoff
version: V01
description: State of the site and open questions after the lyrics and themes were published.
status: paused at the owner's request; chunks 43-49 are finished
created: 2026-12-24 12:10
produced_by: {session: 44bd8422-5731-4d28-b585-b02ba0981077, model: claude-opus-5-6, how: inline, tools: [Bash]}
inputs:
  - {file: work/PROGRESS.md, sha256: 91efacadaba77453f252fd39ba6c24d131cd8443ddc09cd49dc8b9c0ac7eb3b8, commit: 0c9cb8e}
method: Written from PROGRESS.md, the chunk records 43-48 and the git state.
verification: Git state and the list of pages without lyrics were read when this file was written. The live site was compared at chunk 49.
limits: The owner has not answered the questions below. This file cannot name its own commit; use git log.
supersedes: 33-handoff-V01.md for the open questions; its list of older defects still applies
---
# Published state

- `main` 610df6e is live on jnskm.com. 151 live files matched the build; Pages and CodeQL succeeded; 0 open Dependabot alerts.
- 94 of 98 song pages have lyrics. All 22 theme sets are approved and in the playlists.
- Branch `task/site-fixes` has the commits after 610df6e (records only). They are not pushed. The owner's approval covered
  the push of 610df6e; the next push needs a new yes. The daily import job commits to `main`: run `git fetch` first.

# Questions sent to the owner, not answered

1. Exactly As You Are: approve or change the proposed inspiration text. The draft is in `drafts/inspiration/exactly-as-you-are.md`
   (ignored by git, this Mac only). Do not put it on the page before the owner approves it.
2. All I Got, Check The Heart, Lean, Look To Jesus: Suno share links or lyrics. No lyrics were found for them. Check The Heart has a
   Keynote file and a recording with different verses. The other three have no recording on this Mac.
3. God's Got Me: the words after "I might feel shaken, but I'm". The recording goes directly to "God's got me".
4. God With Us: "sit" or "sing" with the Lord; "give, walk in light".
5. Need Time Alone: "share the light" or "share the life"; the Korean verse.
6. Show Up: "We don't need to shine or shout".
7. Steadiness: one verse is on the page twice in a row, as on the slides; the transcript has it once.
8. Can't Feel: is the last chorus in the published song? It was not found in the local recording.
9. Golden: "You already hear" or "You're already here".
10. Everything To Me: the first verse is not confirmed by a transcript.
11. Korean spacing: standard form (함께하시네) or as written (함께 하시네).

The owner was asked to read five pages written from audio: God's Got Me, God With Us, Need Time Alone, Show Up, Step By Step.
Smaller word differences are in 45a to 45f, 48a and 48b.

# Steps after the owner answers

1. Edit the lyrics in `_music/<slug>.md`. For a Suno link: save the page as `<slug>.html`, run `46_suno_text.py` in that folder, and
   leave out the text in square brackets. `43_lyrics_sources.py --write FILE` fills pages that still have the placeholder.
2. Build with `/bin/bash work/site-fixes/build.sh OUTDIR production`; run `check_site.py` and `check_song_pages.py`.
3. Commit, ask for the push, merge into `main`, then run `check_live.py OUTDIR`.

# Findings that no one has asked to change

- `~/Documents/Musical_Devotionals/` has Word files MD_01 to MD_12. MD_12 (First Love) has an "Inspiration" section, but the lyrics
  in it are those of You Stayed. The other eleven were not opened. They may hold inspiration texts for the song pages.
- `~/Documents/Code/jnskm.com/scripts/`: three old scripts were disabled in chunks 29 and 35; not committed in that repository.
- A playlist finds a song page only by its YouTube link.

# Files outside git

Transcripts, video frames and saved Suno pages are in the session's temporary folder and can be deleted by the system. The lyrics are on the
pages. `46_transcribe_windows.py` makes the transcripts again (openai-whisper in `~/Documents/Code/coqui-tts-env`).
