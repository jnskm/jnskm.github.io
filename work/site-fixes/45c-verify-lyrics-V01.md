---
task: site-fixes
chunk: 45c verify-lyrics
version: V01
description: Check of the lyrics added to 11 song pages against slides and audio transcripts
status: done
finished: 2026-12-24 11:08:49
created: 2026-12-24 11:07:58 PST
produced_by: verifier subagent (workflow agent), model claude-opus-5-6, tools Bash, Read, Write
inputs:
  - _music/forgiven.md sha256 8b287e22cb67f474c32324c38d6b35377b746a08c192e9aba190a0119b1210b5
  - _music/full-of-mercy.md sha256 62e9055e17ba4a8fbee8aaa7c454e9e786b306058ee17540769f064c2706f4d9
  - _music/go-to-him.md sha256 6777a7c946a220d6e9f50902ff024133b106d3665f84559e58a0baa6998b4bd2
  - _music/gold-in-the-fire.md sha256 5673920bed19dbcdebca128ff92a1e5745cc45d8ebb3bc6e2844b980ed3833a5
  - _music/golden.md sha256 8a19d829a1dd967ebe9fb5f09f758855225a3e82d3132fdc2e1ebd93b85ab14e
  - _music/guide-me.md sha256 cdb84e9c240dcd1d9c0c4f6add215d5c359b8b040b639a11687ce3221839cb3a
  - _music/he-knows-your-name.md sha256 4591fc9264b596f44e343d14d4e5a27c43d858b8582867469c637fd5a99abc50
  - _music/he-will-provide.md sha256 b91e0e91c20c9721cfa5200df037381a6b693fcf988da2ac765f636274c11a87
  - _music/home.md sha256 f1ae267959fe66dae6cdedf5a7d781c37c089dfa4c5db92e98353817b634b6d9
  - _music/joy.md sha256 a5dd7da751a2f2c91bc2770a398fb0b1ec79312e342c3e7334d4779b842d30ec
  - _music/king-of-kings.md sha256 dcd716dd3f3aad50e30f09cdf293476b2522244d1d55d4cd9abc8c3822b21e30
method: page text compared with exported slides (where a folder exists) and Whisper transcripts
verification: this file is itself a check; its findings were not checked by a second reviewer
limits: see "Not checked"; the record was filled in one write after all songs were compared, not after each song
supersedes: none
---

## VERDICT UP FRONT

All 11 pages have the text of the right song, complete and in sung order. No spelling or Korean grammar error found. Two certain defects, both apostrophe marks (guide-me, he-will-provide). Two uncertain wording differences from transcripts only (golden, guide-me).

## Songs

### forgiven

This song: yes. Complete: yes. All lyric slides viewed as contact sheets; text and order match the page. Transcript matches from 0:30 to the end; it has no text before 0:30, so the first stanza is supported by slide 3 only.

### full-of-mercy

This song: yes. Complete: yes. All lyric slides viewed as contact sheets; text and order match the page. Transcript matches from start to end.

### go-to-him

This song: yes. Complete: yes. All lyric slides viewed as contact sheets; text and order match the page. The first stanza is on two slides (3 and 4), so its repeat on the page is in the source. The transcript has it once in 0:00-0:23.

### gold-in-the-fire

This song: yes. Complete: yes. All lyric slides viewed as contact sheets; text and order match the page. Transcript matches in order, with recognition errors in the Korean rap lines.

### golden

This song: yes. Complete: yes. No slide folder. Three transcripts match all stanzas in order. A short ad-lib near 3:14 ("Oh deeper, Lord") is not on the page; it is not a missing verse.

- Defect (certain: false), line "You already hear": All three transcripts have "you're already here". The page wording is grammatical and could be the intended one; the two sound alike. Matters: small, wording only. Suggestion: Ask the owner: "hear" or "You're already here"

### guide-me

This song: yes. Complete: yes. All lyric slides viewed as contact sheets; text and order match the page. Transcript windows match all stanzas in order.

- Defect (certain: true), line "‘Cause Your love": Opening quote mark (U+2018) used where an apostrophe (U+2019) belongs; the same mark is on slide 12. Matters: typography only. Suggestion: ’Cause Your love

- Defect (certain: false), line "I'll trust in You": All three transcripts have "Trust in you" without "I'll"; slide 12 has "I'll". Matters: small. Suggestion: Keep, unless the owner says otherwise

### he-knows-your-name

This song: yes. Complete: yes. No slide folder. The Korean and English transcripts together cover every stanza in order from 0:18 to the end; some Korean lines are visible only as English translations.

### he-will-provide

This song: yes. Complete: yes. All lyric slides viewed as contact sheets; text and order match the page. Transcript matches from about 0:30; the first stanza is supported by slide 6 only. The first chorus is sung twice and written once, which the brief excludes as a defect.

- Defect (certain: true), line "Him callin' my name": Straight apostrophe; every other apostrophe on the page is curly. The same mark is on slide 15. Matters: typography only. Suggestion: callin’

### home

This song: yes. Complete: yes. All lyric slides viewed as contact sheets; text and order match the page. One difference: slide 7 has "You're hands", the page has the correct "Your hands". Transcript matches from the second line; the first line is supported by slide 3 only.

### joy

This song: yes. Complete: yes. All lyric slides viewed as contact sheets; text and order match the page. Transcript matches from start to end. Apostrophes are straight throughout the page, so they are consistent.

### king-of-kings

This song: yes. Complete: yes. All lyric slides viewed as contact sheets; text and order match the page. One difference: slide 12 has "rrom", the page has the correct "From". Transcript matches in order; its Korean lines are phonetic or translated.

## Not checked

- Audio was not listened to; only the Whisper transcripts were read.
- golden and he-knows-your-name have no slide folder, so their wording rests on transcripts only.
- Opening lines of forgiven, he-will-provide and home are missing from the transcripts; slides are the only support there.
- Slides were read as reduced contact sheets (480 px cells), so small punctuation differences could be missed.
- Rendered pages in a browser were not checked.
