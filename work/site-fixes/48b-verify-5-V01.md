---
task: site-fixes
chunk: 48b-verify-5
version: V01
description: Check of 5 lyric pages written from recordings against the speech-recognition transcripts
status: done
started: 2026-12-24 11:36 PST
finished: 2026-12-24 11:37 PST
created: 2026-12-24 11:36 PST
produced_by: workflow agent (verifier), claude-opus-5-6; tools Bash, Read, Write
inputs:
  - _music/god-with-us.md sha256 368e3dc3aade927b774408b27447f673f2b37e2f2adbf4f00641266531080dd3
  - scratch/tr5/god-with-us.json sha256 74d35160040cbd026da074cc085978adb51c15751719084f941be45be7a28bfb
  - scratch/tr2/god-with-us.json sha256 f47b0eae962a605c9d942311f4ec1243f4e947000da590dcfd21e4113c70e850
  - _music/gods-got-me.md sha256 a231c6a51b31fff8e0c0a634eeca06bd9dc034fb5aa0c294153b4f56c4991175
  - scratch/tr5/gods-got-me.json sha256 289cffab347d006cdb94798813502ced8f41673295816055b96fc5b5bc42b5df
  - scratch/tr2/gods-got-me.json sha256 3e1425b25b5a926d772e7558d2421dcfa9c49af201771cb0e585c8a55f0d993d
  - _music/need-time-alone.md sha256 0f73d4acc446f0df26e6b5aa8cc62bd01003a6858de7f29ef3a14080515e0ebd
  - scratch/tr5/need-time-alone.json sha256 daed2ed481ea599f906b9c0860b97cd5649f7b710cef70333a4346a5692f83be
  - scratch/tr2/need-time-alone.json sha256 e11bdcbf9ae8a9b2f4db67e061b6787e7714c27a238e895ea0a01a9cc0a3790f
  - _music/show-up.md sha256 4f2a4d9fc1c39f6313e89ab89bad535338ceb097ba1b6a926888d47f60298173
  - scratch/tr5/show-up.json sha256 5a10694381b58b0cc5fcbd4703c9331e175fb2a797415d1412f7042b9d5c6659
  - scratch/tr2/show-up.json sha256 c59bd54cd0f657d1c4e6bb1da69fa9c13738ba5c0c1871c898ab32b145ee555c
  - _music/step-by-step.md sha256 3dbbceba571b8608cfc76d3af74c5dbfe4ba7b3dacffc73992383a79f3236416
  - scratch/tr5/step-by-step.json sha256 630efe4e0c05f50bbd739e878a088ce1345ab67670993783df7c1529306c4519
method: read each page against each transcript; then a script looked up every distinct page line, without punctuation and case, in each transcript segment
verification: not verified
limits: see 'Not checked'; prompt text and agent transcript are not copied here (the launching session holds them)
supersedes: none
---

## VERDICT UP FRONT

All 5 songs checked. No defect is certain: only transcripts support the findings.

- Page words that no transcript contains: gods-got-me "not lost" (the transcript stops at "but I'm").
- Page phrases supported only in part or by similar sound: god-with-us "walk in light", show-up line 1.
- Transcripts differ, owner choice needed: god-with-us "sing"/"sit", gods-got-me "cost"/"price",
  need-time-alone "light"/"life" and Korean line 3.
- Line break to review: gods-got-me verse 2, "ready, pray / To the Lord".
- No verse or chorus found in a transcript is missing on a page.

`matches_source` is false where a phrase on the page appears in no transcript.

## god-with-us

matches_source: false

- **We sing with the Lord**: Verse 1 line 2. tr5 (0:10): 'sing with'. tr2 (0:19): 'sit with'. The two models differ. Suggestion: Owner to confirm 'sing' or 'sit'. 'Sit' fits the quiet setting of line 1; that is a reading of the text, not evidence from the audio.
- **give, walk in light**: Verse 2 line 4. No transcript has 'walk in light'. tr5 (0:50 and 1:00): 'give walking light'. tr2 (1:01): 'give, walk, and lie'. The page wording sounds close to both. Suggestion: Owner to confirm 'walk in light'.

Other differences are single-window recognition variants: tr2 1:31 has an extra word after 'Stay close to Him'; tr5 2:00 'He is with us' where 1:50 has the page's 'His joy is'; tr5 1:50 and tr2 1:52 garble 'wipes each tear', which other windows support. Wordless 'ooh' passages are not on the page. No sung verse or chorus is missing.

## gods-got-me

matches_source: false

- **but I'm not lost**: Verse 3 line 4. No transcript has 'not lost'. tr5 (1:50) has 'I might feel shaken but I'm' and then the chorus; the next window starts at the chorus; tr2 recognised nothing here. The origin of 'not lost' is not recorded in the files checked; it rhymes with 'cost'. Suggestion: Owner to supply the words after 'I'm'.
- **He paid the cost**: Verse 3 line 3. tr5 differs between windows: 1:40 'price', 1:50 'cost'. tr2 has nothing here. Suggestion: Owner to confirm 'cost' or 'price'.
- **I get ready, pray / To the Lord**: Verse 2 lines 1-2, line break only. The words match tr5. The page breaks after 'pray', which splits 'pray to the Lord' and places the rhyme 'ready'/'steady' inside line 1. Suggestion: Break after 'ready' and start line 2 with 'Pray to the Lord'. Owner to confirm.
- **Yeah, He's in control (after choruses)**: Sung repeat not on the page: tr5 repeats this line after choruses 1 and 2 and at the end (0:50, 1:40, 2:30-2:40). Overlapping windows can duplicate text, but 1:40 and 2:30 each contain it twice in one window. Suggestion: Optional: add the repeats, or leave out as an ad-lib.

Verses 2 and 3 have one transcript only (tr5); tr2 returned 'oh' repetitions for them. tr5 1:10 'That's got me' and 'with you' are single-window variants of chorus words that other windows support.

## need-time-alone

matches_source: true

- **we share the light**: Verse 1 line 3. tr5 differs between windows: 0:10 'the life', 0:20 'the light'. tr2 recognised nothing here. Suggestion: Owner to confirm. 'Light' rhymes with 'night' in the next line.
- **my coffee and the Word**: Chorus line 1. 'the word' in tr5 2:10, 3:00 and tr2 1:27, 2:15. Other tr5 windows: 'the words' 0:20, 'a word' 0:30, 'in the world' 1:20 and 1:30, 'and the world' 2:00. Suggestion: Keep 'the Word'; most supported.
- **음성 들려오는 속삭임**: Korean line 3. tr5 1:50 '들려오는'; 2:40 '들으려는'; 2:50 '흘려오는'. tr2 has no Korean text. Suggestion: Owner to confirm '들려오는'.
- **세상의 소음에서 / 내 안의 혼란**: Korean lines 2 and 4, particles. tr5 first pass (1:50) '세상의', '내 안의'; second pass (2:30-2:50) '세상이', '내 안에'. The variants sound almost the same; the page forms are the grammatical ones. Suggestion: Keep the page wording.

Verse 1, verse 2 and the Korean passage have one transcript only (tr5); tr2 has filler text before 1:27. tr5 1:40 and tr2 2:38 give English renderings of Korean line 1, consistent with its sense. tr5 1:20 and 1:30 have 'be(ing) in a quiet place' once in chorus 2. No sung passage is missing.

## show-up

matches_source: false

- **We don't need to shine or shout**: Verse 1 line 1. No single transcript has the whole line. tr5 0:00 'need to shout'; tr5 0:10 'to shine a shower'; tr2 0:00 'to shine a shadow'. 'Shine' and 'shout' are each supported, 'or' is not. Suggestion: Owner to confirm. 'Shout' rhymes with 'day out' in line 2.
- **in work and play**: Verse 2 line 3. tr5 (1:00) 'in work'; tr2 (1:08) 'and work'. Suggestion: Keep 'in work and play'.

tr2 has no text for chorus 2 (about 1:15-1:44) and for 'Stick with love...'; tr5 has both. Closing hum is not on the page. No sung verse or chorus is missing.

## step-by-step

matches_source: true

- **He's still inside**: Verse 3 line 3. tr5 differs between windows: 2:10 ends at 'He still is' (window cut), 2:20 has the full line 'He's still inside'. Suggestion: Keep the page wording; owner to confirm, because 'inside'/'night' is a near rhyme only.
- **No need to rush / no need to run**: tr5 single-window variants: 0:50 'to be afraid' for 'rush' (1:00 has 'rush'); 1:20 'to hide' for 'run' (0:40, 1:30, 2:40 have 'run'). Suggestion: Keep the page wording.
- **Oh yeah (before verse 2)**: Sung ad-lib in tr5 0:50, not on the page. Suggestion: Optional.

Only one transcript exists (tr5); there is no second model to compare. Verse 3 lines 1, 2 and 4 match tr5. No recognised text between about 1:50 and 2:00; tr5 has only a filler word there. No verse or chorus in the transcript is missing on the page.

## Not checked

- The recordings were not listened to; every finding rests on speech-recognition text only.
- No tr3 transcript exists for these 5 songs.
- step-by-step has no tr2 transcript, so it was compared with one transcript only.
- tr2 has no usable text for gods-got-me verses 2 and 3 and for need-time-alone before 1:27, including the first Korean passage; those passages rest on tr5 only.
- Rendering of the pages in a browser was not checked.
