---
task: site-fixes
chunk: 45d verify-lyrics
version: V01
description: Check of the lyrics added to 11 song pages (light to only-jesus) against slides and audio transcripts
status: done
finished: 2026-12-24 11:08
created: 2026-12-24 11:07 PST
produced_by: workflow agent (verifier), model claude-opus-5-6; tools Bash, Read
inputs:
  - _music/light.md (working tree, uncommitted) sha256 d2869f768d4b69a2d2a6d8f5a8b34a912d7396572e7ea2b14af2f0ae5cd2e437
  - _music/more-of-you.md (working tree, uncommitted) sha256 a4e86e63053d22a418f64f67d2cf2b73822ada8154c127563889369fb2513897
  - _music/more-than-sparrows.md (working tree, uncommitted) sha256 170dc9b56d1b49e8e97ce7f7a8d5312000f193b313999f7c3bb5a343b91cfc3f
  - _music/my-shepherd.md (working tree, uncommitted) sha256 7c9c0573167e18ed0bb3f322c2992becd79fbbe5cea79f977130a375737b84df
  - _music/my-shepherd-rmx-ko-20250414.md (working tree, uncommitted) sha256 8f2f03a5b598ca7d38507ae7f46e2e7a7cbeb14b6dfdb4eee55befcb59ca9f8f
  - _music/never-alone.md (working tree, uncommitted) sha256 561277e57f558112c46d294dd841930e117ddbcd8ff0b46c876aa845435bcebd
  - _music/never-changes.md (working tree, uncommitted) sha256 ba86344121d66c780766451b389a77ee148476c3b4a7ed0ff1d3be3f1aca9b4d
  - _music/never-let-go.md (working tree, uncommitted) sha256 e66089fba51c0ad8f6e0b0632eacd1da2cdd85ff43c1129d97e804d4c6bbd37a
  - _music/new-perspective.md (working tree, uncommitted) sha256 5a466ad80516889c99d1030f70a121e8e704cdf63c7e7a1ca1c34a692b887a9b
  - _music/one-more-step.md (working tree, uncommitted) sha256 1dd3f11b638b68b031c73eed7260bc1441924e504c93134a159622a0a3bafaa6
  - _music/only-jesus.md (working tree, uncommitted) sha256 7dbeea15dcb498cc023f89a534096f5eee708d38f89cb10b2d7bb32270f7e2c2
method: read page lyrics, compare with Whisper transcripts and with exported slide images
verification: not verified by a second reader
limits: see Not checked at the end; songs were read as one batch, so the record was written once after all songs and not after each song
supersedes: none
---

## VERDICT UP FRONT

All 11 pages carry the right song, and text and order match the exported slides. 11 defects listed: 6 certain (one apostrophe, one capital letter, Korean spacing), 5 resting on a transcript only. Completeness is uncertain for never-alone (outro line) and never-changes (closing phrases).

## light

- This song: yes. Complete: yes.
- Evidence: All lyrics slides viewed; page text and order match them. Transcript follows the page from 0:24 to the end; the first five lines (0:00-0:24) were not recognized by Whisper and rest on the slides.
- Defect (certain: true): `Let ‘em feel`. Opening quotation mark used where an apostrophe belongs; the slide has the same mark. Typographic only. Suggestion: Let ’em feel

## more-of-you

- This song: yes. Complete: yes.
- Evidence: All lyrics slides viewed; page text and order match them. Transcripts tr and tr4 cover all sections in page order, except the two lines from 'Closer than the air', the line 더 원해요 주님 and most Korean verse wording, which rest on the slides (the Korean verse appears translated in tr).

## more-than-sparrows

- This song: yes. Complete: yes.
- Evidence: All lyrics slides viewed; page text and order match them. Transcript covers every stanza in page order.
- Defect (certain: true): `“child, you’re worth`. Quoted sentence starts with a lowercase letter, while every other line on the page starts with a capital. Cosmetic. Suggestion: “Child, you’re worth
- Defect (certain: false): `Still light our souls`. Whisper hears 'To light our souls'; the slide has 'Still'. One word, meaning nearly the same. Suggestion: Owner to confirm by listening; keep the slide wording otherwise

## my-shepherd

- This song: yes. Complete: yes.
- Evidence: All lyrics slides viewed; page text and order match them. Transcript covers every stanza in page order.
- Defect (certain: true): `함께 하시네 (3 times)`. Korean spacing: 함께하다 is one word in standard spelling; the slides have the same spacing. Does not change meaning. Suggestion: 함께하시네
- Defect (certain: false): `Even when I walked`. Whisper hears 'walk'; the slide has 'walked', which fits the past tense of the verse. Small difference. Suggestion: Keep unless the owner hears 'walk'

## my-shepherd-rmx-ko-20250414

- This song: yes. Complete: yes.
- Evidence: All lyrics slides viewed; page text and order match them. Transcript covers every stanza in page order. Outside the lyrics: the title slides read RMXKO20260414 while the page slug has 20250414; which date is right was not determined.
- Defect (certain: true): `함께 하시네 (3 times)`. Korean spacing: 함께하다 is one word in standard spelling; the slides have the same spacing. Does not change meaning. Suggestion: 함께하시네
- Defect (certain: true): `주와 함께 해`. Korean spacing: 함께하다 is one word in standard spelling; the slides have the same spacing. Does not change meaning. Suggestion: 주와 함께해
- Defect (certain: true): `쉴만한 물가로`. Korean spacing: the dependent noun 만 is written apart; the slide has the same spacing. Does not change meaning. Suggestion: 쉴 만한 물가로

## never-alone

- This song: yes. Complete: uncertain.
- Evidence: All lyrics slides viewed; page text and order match them. Transcript covers every written stanza in page order; only the outro is in question.
- Defect (certain: false): `(after the last chorus)`. Whisper hears a closing line 'Keep walking... with the Lord' at 2:20 that is on neither the page nor the slides. It is an outro line, not a verse. Suggestion: Owner to confirm by listening, then add or leave out

## never-changes

- This song: yes. Complete: uncertain.
- Evidence: All lyrics slides viewed; page text and order match them. Transcripts confirm most sections in page order. 'Bodies weaken / Years go by' was not recognized (2:42-3:00) and rests on the slides, as does 'my hope is found'.
- Defect (certain: false): `(after the last 'You remain the same')`. Whisper (tr4, 4:12-4:36) hears short phrases such as 'You're love', 'You're alive' that are on neither the page nor the slides. They may be recognition errors on held notes. Suggestion: Owner to confirm by listening

## never-let-go

- This song: yes. Complete: yes.
- Evidence: All lyrics slides viewed; page text and order match them. tr and tr4 together cover every stanza in page order.

## new-perspective

- This song: yes. Complete: yes.
- Evidence: All lyrics slides viewed; page text and order match them. tr, tr3 and tr4 together cover the sections in page order; 'Restless nights' to 'things right' were not recognized and rest on the slides. The mixed line 'But from 위에서' is on the slide and treated as style.

## one-more-step

- This song: yes. Complete: yes.
- Evidence: All lyrics slides viewed; page text and order match them. Transcript covers every stanza in page order. The deck's closing title slide shows another song's title (Beloved); that text is not on the page.
- Defect (certain: false): `His steady love`. Whisper hears 'a steady love'; the slide has 'His'. One word. Suggestion: Keep the slide wording unless the owner hears 'a'

## only-jesus

- This song: yes. Complete: yes.
- Evidence: All lyrics slides viewed; page text and order match them. Transcript covers every stanza in page order.

## Not checked

- Audio was not listened to; only Whisper transcripts were read.
- Slides were viewed as contact sheets (480x270 per slide), so letter-level Korean and punctuation on slides was read at reduced size.
- Page front matter, titles, scripture references and rendered HTML were not checked.
