---
task: site-fixes
chunk: 56 suno lyrics
version: V01
description: Lyrics for the last four song pages without lyrics and corrections on three pages, from the owner's Suno library.
status: done locally; not pushed; one line waits for the owner's check
created: 2026-12-28 09:29
started: 2026-12-28 09:06 (first check of the sign-in; includes the wait for the owner)
finished: 2026-12-28 09:29
produced_by: {session: 398f50e6-3d7b-4acc-9348-a92969f8a972, model: claude-opus-5-6, how: inline, tools: [Bash, claude-in-chrome]}
inputs: the Suno songs in the table; recordings Christian_Songs_*.wav of the same songs (outside git)
method: |
  The owner signed in to Suno in Chrome. The library was read only. Versions with a like were used where one exists (the
  owner's rule) and compared with the track length in the Apple catalogue. 56_suno_lyrics.py wrote the text without labels
  and dividers. Unclear lines were transcribed and scored with openai-whisper medium.
verification: |
  Own checks only. Each line of the four new lyrics is in the raw text read from Suno. check_site.py: 149 pages, no problems.
  check_song_pages.py against 4703af6: changed lyrics only on the three corrected pages. 51_inspirations.py check: 0 different.
limits: |
  No person listened to the recordings. All I Got, Lean and Look To Jesus have no recording on this Mac; their text was not
  compared with audio. The Suno length of Look To Jesus is 3 s longer than the published one. The script file is above
  100 lines because it holds the lyrics.
supersedes: the open questions of 55-handoff-V01.md
---
| Page | Suno song | Liked | Length Suno / Apple |
|---|---|---|---|
| all-i-got | 6cc964e9-daf2-47d6-b8dc-2f8b5b6c9dd4 | yes | 2:58 / 2:58 |
| lean | 550e8b0a-1079-4698-9cdf-623a43b5a8bf | yes | 2:27 / 2:27 |
| look-to-jesus | a355d911-6876-4c49-87c2-0db71380d88b | yes | 3:03 / 3:00 |
| gods-got-me | 92a7aad7-5038-4caa-b8cf-bc144bbecdb3 | yes | 2:50 / 2:50 |
| god-with-us | f6ea2aaf-4758-4c22-8477-614bb6e83885 | yes | 2:35 / 2:35 |
| show-up | 5352eeba-09a9-4d9f-a9ed-8c245c25e270 | no | 2:45 / 2:45 |
| need-time-alone | d669aa0f-dd91-44ce-a3e5-d956b7cddae9 and b767f25b-91a3-4e4d-a731-e205de687322, same text | no | 3:39 / 3:39 |
| check-the-heart | 3c7f1805-ea49-4fc2-a709-6eb65e043a78 (text), 3669845a-5bc1-403e-8e78-d3f60b106592 (outro, length) | no | 2:40 / 2:40 |

# Findings

- Show Up: the two liked versions (2:45 and 4:01) are from 2025-07-11 and have other lyrics. The 2:45 one has the length of
  Tails_Of_Grace/On_Business/L01_Show_Up.wav. The released song is of 2025-05-09.
- Check The Heart: the recording has the verses of the earlier text and the outro of the later text. The Keynote file has only the
  later text. Uncertain line: "That's where real love gets its spark" (later text) or "That's where every good thing starts"
  (earlier text). The transcripts have "love wake up and sparks"; the model scores favour the earlier text by 2 to 5 log units.
- God's Got Me: "never lost" is in the Suno text and not in the recording. The page now has it. "God's got me" was added
  before "yeah, I'm safe and sound", as in Suno and the transcript.
- God With Us "sit" and "give, walk in light", Need Time Alone "share the light" and the Korean verse, and Show Up "shine or shout"
  are confirmed by Suno. Everything To Me is not in the Suno library; a transcript of its first 45 s confirms the first verse.
