---
task: site-fixes
chunk: 48a-verify-15
version: V01
description: Check that the lyrics on 15 song pages match the owner's own text
status: done
created: 2026-12-24
finished: 2026-12-24 11:37
produced_by: workflow agent (verifier), model claude-opus-5-6; tools Bash, Read, Write; session, run and agent IDs not available to the agent
repository_head: dbbccbc9040dcc7cd4836dfa2f2b63d49404cc1f
inputs:
  - _music/either-way.md sha256 d070f660452b5fea103dd5419ef99e59c91c3603906c392d77f3850c3ebf1484
  - _music/in-his-love.md sha256 95a40a08140e1d2e282c205ad05dbad7da42fccd05b6520453877f4ef975a6ea
  - _music/keep-going.md sha256 61b15a243cf6af60c8afe62be7b8e24e445bfc72633ac1048550a90d15f5dd73
  - _music/life-will-change.md sha256 25b7fbb028ddb42c56b036428859edd8716a8358de3ff1de5b6a72498f6872b5
  - _music/love-is-not-easy.md sha256 5d2c12b3e6dd4730689fc72e1ab69fab8dd4d223c8d5117af210332e102bed54
  - _music/not-my-will.md sha256 cc3948f0dc1aa0113f4ca6c290e5965c5addc3b851a70d430230df31f5bcc3e0
  - _music/real-love.md sha256 2f50c4d862d02a4f93c4631a144ae44613894d055fac58d56517323542cae0d8
  - _music/set-free.md sha256 bd3726d235695be76d3b1aa80d86e5f99bf9ff324424c3813ad4555eb24b6c8e
  - _music/unlovable.md sha256 71ebc102e4226c02ed6a81e9bc13d4affa76587728f2e2f89fc9f4126584d99f
  - _music/you-see-me.md sha256 b0a9f7119a997ca24fabe30f4e3843c05d8cc30bf94ac89af92f3695873374f1
  - _music/every-moment.md sha256 27053e57f7111b10fd009c2533b9b210eee4bc20c5e0b882fbc5cb40ee6bc1bd
  - _music/right-now.md sha256 1bde3fe44771325dffc30a6a4477a08327f0c4608efd43cc2d0e13fa8c379174
  - _music/stars.md sha256 0ea6bcc0dc8cb413cfe9c6e10091a99182dea23ee4c7014ae13a5dc81f594d2a
  - _music/first-love.md sha256 1c8782366c6a1575af2d86ca5094817888543a1a10159627d9e778803a0d96a2
  - _music/two-fish.md sha256 f42788dd93598647a141a7b828e234cbbdc7bc6ed67ba93d4380db02054e08b5
  - scratchpad suno/either-way.html sha256 447c6e49f8376f5882f2ccfcf835eb0c1655a9cd09372b3cb064249fdc5df954
  - scratchpad suno/in-his-love.html sha256 a2245eb8af1cc14d7c01d4c0c918d8c56bb43ef5895903cf9753c9f0a481f795
  - scratchpad suno/keep-going.html sha256 cd431a23837cbf23eadbcc612e9af2a2157f2c4419d5c63cfccca2311822223a
  - scratchpad suno/life-will-change.html sha256 27d1ec620402d9298fadf73fec075374248b4c726c0884015a3264da0e56d11c
  - scratchpad suno/love-is-not-easy.html sha256 713329dd5cfe0599857b776c0e19f3273e046daf7e4a4c47252af5cb9582807f
  - scratchpad suno/not-my-will.html sha256 85f1f5f591dd9d50c456a8518723a8858d4a28e8d634f19464ce3935f4867319
  - scratchpad suno/real-love.html sha256 d7f471ac7f2d1c29a97c58dc561a25f908d89125892666b2d94c8bf4a91e9dd4
  - scratchpad suno/set-free.html sha256 35b79ca3894918cb5d22aa4f8e076d52cca0f5ffbbdef59b0830c4021cb24061
  - scratchpad suno/unlovable.html sha256 a1e7f2864c53f363aadbc9e475e18cc77ab3496e14e08c522152309f554102e4
  - scratchpad suno/you-see-me.html sha256 c3d46ee019121d4d3f3c936c8fb547f823977fca4f9bc701472f81e2504ab00a
  - scratchpad fr/Every_Moment/ 223 frames, sha256 of the concatenated files 07ab7e155b755fde70670822ff6cad862ecffd35f35ca2da60e8dff38d78314c
  - scratchpad fr/Right_Now/ 208 frames, sha256 of the concatenated files 1b0f06e5cd4782793639c0867f125e45d5b56ec93f08a7fd8d65cd4b396fbd7d
  - scratchpad fr/Stars_inspired/ 214 frames, sha256 of the concatenated files a0c521d626fb83fd722312a48323fb1c8bc99db35031f2bac188e5cb43631d98
  - scratchpad fr/First_Love/ 202 frames, sha256 of the concatenated files e881f2d461d83c887e41ed7638b217397964f4f9cdb8e870ce4090b6fb36cb36
  - two-fish caption file (.ass) sha256 0c95338b63005f89b783a9fa7236020be9f2f36295106806fd30c73291fee322
method:
  - "Suno songs and two-fish: line diff of source and page; spaces and curly quotes normalised; two-fish without regard to case; every differing line read"
  - "Video songs: owner-video frames read by eye, odd-numbered from the supplied sheets and even-numbered from new sheets; Korean screens also enlarged, except the last Korean screen of right-now"
verification: "The diff reported the one known change (intestin), so it detects a one-letter difference. No second reader."
limits:
  - "The recordings were not listened to; sung words were compared only with error-prone transcripts, and many Korean passages were not recognised there."
  - "Video frames are one per second; text shown for under one second would not be seen."
  - "Whether the saved Suno text is the version sung in the published recording. Example: not-my-will line 1, where the transcript omits \"came\" in two overlapping windows; this may be a recognition error."
  - "Stanza breaks and punctuation of the four video songs were not compared line by line."
supersedes: none
---

## VERDICT UP FRONT

All 15 pages match the source text: no sung line is missing, added or out of order. Five possible errors in the source text itself need the owner's decision (all certain=false).

## Results per song

| Song | Matches source | Possible error in the source |
|---|---|---|
| either-way | yes | none |
| in-his-love | yes | none |
| keep-going | yes | 머물게 하지마 -> 머물게 하지 마 |
| life-will-change | yes | none |
| love-is-not-easy | yes | none |
| not-my-will | yes | none |
| real-love | yes | none |
| set-free | yes | none |
| unlovable | yes | none |
| you-see-me | yes | none |
| every-moment | yes | Pray without season -> Pray without ceasing (owner decides) |
| right-now | yes | 그분이 함께 하시잖아 -> 그분이 함께하시잖아 |
| stars | yes | none |
| first-love | yes | But miss the One inside -> But missed the One inside (owner decides) |
| two-fish | yes | Put it in your hands, Lord / You’re the one -> Put it in Your hands, Lord / You’re the One |

## Differences that are not defects

- not-my-will: "intestin" corrected on purpose.
- real-love, two-fish, first-love: line starts are capitalised on the page.
- every-moment, right-now, first-love: the page capitalises some words for God (You, Your, Spirit) that are lower case in the video.
- first-love: the page adds a comma after "healing".
- unlovable: only the [Lead:]/[Choir:] labels and directions were left out.
- Titles of the 10 saved Suno pages match the songs.
- every-moment: lyrics end at frame 219; the frames after it have no text.
