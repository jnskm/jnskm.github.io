---
task: site-fixes
chunk: 45b verify-lyrics
version: V01
description: Check of the lyrics added to 11 song pages (closer to forever)
status: done
finished: 2026-12-24T11:08:50-08:00
created: 2026-12-24T11:07:56-08:00
produced_by: workflow agent (verifier), model claude-opus-5-6; tools Bash, Read
inputs:
  - scratchpad lyrics2.json (source names only) sha256 02e844c09ef8e4f01a1a17db20b4e54ff26d4f9302db4dce33759e2591d08eef
  - _music/closer.md (uncommitted) sha256 9b39ac3ddaeed762c537153571ede22161c66e5fe3cc1165034f39545764253b
  - _music/come-and-rest.md (uncommitted) sha256 e8c2e5b908c1710645fd069fe21c22ced3a76d035117512b4fe014c9cfc9f47f
  - _music/dance.md (uncommitted) sha256 cf936b25f6a8671666aa8ca21266c086dd2846d387bbc36b2193ee8a197b4660
  - _music/dance-sing-celebrate.md (uncommitted) sha256 c799b7439821570884f04c023c9865db12737df5e401e0a74fef2585fdda34cc
  - _music/done.md (uncommitted) sha256 ab5bef5b3724a5379e1ea754404ff90950f9f32a9e8d9ab7f94c088f62947ebe
  - _music/eternal.md (uncommitted) sha256 110c6733082b37a85240c9ee5e9c5c1c943c5c798f7b9b40cb6b8aeea8c059df
  - _music/everything-to-me.md (uncommitted) sha256 f22fceedeb48a4ecf5da8481e9202f96b216d4287c0136ca4b9eeeb47e85e5fa
  - _music/faithful-and-true.md (uncommitted) sha256 657fa5016fd42b9b49be4d78275ce7d583627f62eb8422ace1bc81333b650521
  - _music/fear-not.md (uncommitted) sha256 f59408e2fd1f1e4ed13e0bc9bea978d54bead889b25bfe0deaca249063b5a70f
  - _music/follow-me.md (uncommitted) sha256 96f62c53a9747d902f36d3d1998db94c77dead3b7b8748800890b87d41ea4745
  - _music/forever.md (uncommitted) sha256 62b510bdfd7327d19483f84b1964dc4e42493e81366dcf2b05b7c916b2fed7ff
method: read page text; compare with exported slide images and Whisper transcripts
verification: this file is a verification record; not itself verified
limits: see end of file
supersedes: none
---

## VERDICT UP FRONT

All 11 pages have the correct song. 10 are complete and in sung order; everything-to-me is uncertain (first verse not confirmed).
Two visible text errors: fear-not ('You hand') and done (missing space after a comma), both also on the slides.
Three cosmetic points are certain (come-and-rest two, faithful-and-true one). Six wording differences rest on transcripts only.

## Songs

### closer

- This song: yes. Complete and in order: yes.
- Evidence: All lyric slides viewed; text and order match the page. Transcript matches to 179 s; the last stanza (slide 13) falls where the transcript has only recognition errors (187-211 s), so slides alone confirm it.

### come-and-rest

- This song: yes. Complete and in order: yes.
- Evidence: No slide folder. Transcript follows every stanza in page order; the short 'saying it all along' stanza is garbled in it (209-213 s).
- Defect (certain: true): `The bravest thing / Is learning to stop`. A blank line splits one sentence across two stanzas. Matters little; may be a slide break kept as a stanza break. Suggestion: Remove the blank line.
- Defect (certain: true): `No guilt no shame (first chorus)`. Comma missing; the two later choruses have it. Cosmetic. Suggestion: No guilt, no shame.
- Defect (certain: false): `God doesn't need`. Transcript has "don't". Small wording difference. Suggestion: Owner to confirm: don't.
- Defect (certain: false): `Rest isn't wrong`. Transcript has "ain't". Small wording difference. Suggestion: Owner to confirm: ain't.
- Defect (certain: false): `In His light (before first chorus)`. Transcript has "life", twice. Possible recognition error. Suggestion: Owner to confirm by ear.
- Defect (certain: false): `Seen, always known`. Transcript has "He always knows". Possible recognition error. Suggestion: Owner to confirm by ear.

### dance

- This song: yes. Complete and in order: yes.
- Evidence: All lyric slides viewed; text and order match the page. Transcripts (tr, tr4) match; the third to sixth stanzas or part of them are sung again after the instrumental, which is repetition only.

### dance-sing-celebrate

- This song: yes. Complete and in order: yes.
- Evidence: All lyric slides viewed; text and order match the page. Transcript (of the v02 audio) matches the order, including the double final chorus.

### done

- This song: yes. Complete and in order: yes.
- Evidence: All lyric slides viewed; text and order match the page. Transcript matches from 29 s; it has a recognition error over the first verse, which slide 6 confirms.
- Defect (certain: true): `Step by step,breathin'`. Space missing after the comma. The slide has the same error. Visible typo. Suggestion: Step by step, breathin'.

### eternal

- This song: yes. Complete and in order: yes.
- Evidence: All lyric slides viewed; text and order match the page. Transcript matches in order.

### everything-to-me

- This song: yes. Complete and in order: uncertain.
- Evidence: No slide folder. The transcripts (tr, tr3) support the page from the second verse (52 s) to the end in order. Neither transcribes the first verse (0-30 s), so its text and completeness are not confirmed. Korean spelling read; no error found.

### faithful-and-true

- This song: yes. Complete and in order: yes.
- Evidence: All lyric slides viewed; text and order match the page. Transcript matches in order, Korean lines partly translated.
- Defect (certain: true): `Faithful and true (end of second verse)`. Lower-case 'true'; every other occurrence is 'True'. The slide has the same. Cosmetic. Suggestion: Faithful and True.

### fear-not

- This song: yes. Complete and in order: yes.
- Evidence: All lyric slides viewed; text and order match the page. Transcript (of the v2 audio) matches in order but stops after the first line of the last stanza (176 s); slide 11 has the whole stanza.
- Defect (certain: true): `You hand holds mine`. Wrong word: 'You' for 'Your'. The slide has the same error; the transcript has 'Your'. Visible grammar error. Suggestion: Your hand holds mine.
- Defect (certain: false): `You uphold me (both choruses)`. Transcript has "You'll" both times; slides have 'You'. Small wording difference. Suggestion: Owner to confirm: You'll.

### follow-me

- This song: yes. Complete and in order: yes.
- Evidence: All lyric slides viewed; text and order match the page. Transcript matches in order; it hears 'I'm in' for 'Amen' in both choruses, slides have Amen.

### forever

- This song: yes. Complete and in order: yes.
- Evidence: All lyric slides viewed; text and order match the page. 44 slides. Transcripts match where readable; the first pre-chorus and start of the first chorus (about 62-94 s) are not transcribed and rest on slides.
- Defect (certain: false): `Truth is the fire`. Both transcripts have 'a fire'; the slide has 'the'. Trivial. Suggestion: Owner to confirm.

## Limits

- everything-to-me: first verse (0-30 s) not confirmed by any transcript, and no slides exist.
- come-and-rest: no slides exist; four wording differences rest on the transcript only.
- Audio was not listened to; only existing Whisper transcripts were read.
- The .key source files were not opened.
- Slides were read as 480x270 thumbnails, so small punctuation differences could be missed.
- Page rendering in a browser was not checked.
- Record sections were written together after all songs were compared, not after each song as the brief asked.
