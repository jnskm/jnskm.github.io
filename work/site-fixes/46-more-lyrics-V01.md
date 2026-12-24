---
task: site-fixes
chunk: 46-47 more-lyrics
version: V01
description: Lyrics on 20 more song pages; 15 from the owner's own text (46), 5 written from the recordings (47).
status: done locally; the 5 songs from recordings wait for the owner's check; not pushed
created: 2026-12-24 11:39
started: 2026-12-24 11:15 (approximate)
finished: 2026-12-24 11:39
produced_by: {session: 44bd8422-5731-4d28-b585-b02ba0981077, model: claude-opus-5-6, how: inline, tools: [Bash, Read]}
inputs: the files in the table, with sha256; not committed
method: |
  Suno pages: the lyrics field without production directions and singer labels. Videos: read from frames, one per second.
  Two Fish: the .ass caption file. Five songs: openai-whisper large-v2 and medium, short overlapping windows, edited by hand.
verification: |
  Two independent agents (48a, 48b). The 15 texts match their sources. Changed after the check: "season" to "ceasing" in
  Every Moment (recording and 1 Thessalonians 5:17), two capital letters in Two Fish, "sing" to "sit" in God With Us,
  one line break in God's Got Me, and the words "not lost" in God's Got Me, which the author had guessed from the
  rhyme and which are not in the recording. These changes had no second check.
limits: |
  No person listened to the recordings. Most Korean lines were not recognised in the audio and rest on the written text.
  The Step By Step file is named "Cover"; it was not compared with the published recording.
  Uncertain words: God With Us "sit", "walk in light"; God's Got Me "but I'm"; Need Time Alone "share the light" and
  the Korean verse; Show Up line 1. No lyrics: All I Got, Check The Heart, Lean, Look To Jesus.
supersedes: none
---
| Song | Source | sha256 |
|---|---|---|
| either-way | the owner's Suno page, fetched 2026-12-24 | 447c6e49f8376f5882f2ccfcf835eb0c1655a9cd09372b3cb064249fdc5df954 |
| in-his-love | the owner's Suno page, fetched 2026-12-24 | a2245eb8af1cc14d7c01d4c0c918d8c56bb43ef5895903cf9753c9f0a481f795 |
| keep-going | the owner's Suno page, fetched 2026-12-24 | cd431a23837cbf23eadbcc612e9af2a2157f2c4419d5c63cfccca2311822223a |
| life-will-change | the owner's Suno page, fetched 2026-12-24 | 27d1ec620402d9298fadf73fec075374248b4c726c0884015a3264da0e56d11c |
| love-is-not-easy | the owner's Suno page, fetched 2026-12-24 | 713329dd5cfe0599857b776c0e19f3273e046daf7e4a4c47252af5cb9582807f |
| not-my-will | the owner's Suno page, fetched 2026-12-24 | 85f1f5f591dd9d50c456a8518723a8858d4a28e8d634f19464ce3935f4867319 |
| real-love | the owner's Suno page, fetched 2026-12-24 | d7f471ac7f2d1c29a97c58dc561a25f908d89125892666b2d94c8bf4a91e9dd4 |
| set-free | the owner's Suno page, fetched 2026-12-24 | 35b79ca3894918cb5d22aa4f8e076d52cca0f5ffbbdef59b0830c4021cb24061 |
| unlovable | the owner's Suno page, fetched 2026-12-24 | a1e7f2864c53f363aadbc9e475e18cc77ab3496e14e08c522152309f554102e4 |
| you-see-me | the owner's Suno page, fetched 2026-12-24 | c3d46ee019121d4d3f3c936c8fb547f823977fca4f9bc701472f81e2504ab00a |
| every-moment | Every_Moment_inspired_by_Proverbs_3_6_Final.mp4 | 4c625fce4df17827c41c757d33699e66a7dceb2ed6835e9314747d75b0e73b67 |
| first-love | First_Love_inspired_by_Colossians_1_27_03.mp4 | 7e280528b0fa778bb2f5b035b836d01592b74bbe64657992906a88938e65a72f |
| right-now | Right_Now_inspired_by_Psalm_118_24_Final.mp4 | 3e524b95a86e59f52647fd431dcd2cace1ce7ae2579c54de62eb588d1488f71e |
| stars | Stars_inspired_by_Amos_5_8_Final.mp4 | 3180adef498f6f2bab042159817b3c35a80a4ea0d218625990de2aa5606b515b |
| two-fish | Two Fish_inspired_by_John_6_1-14.ass | 0c95338b63005f89b783a9fa7236020be9f2f36295106806fd30c73291fee322 |
| god-with-us (audio) | God_With_Us_inspired_by_Psalm_16_11.wav | 21511ef5a833273635d6490a2b477a2638081ef6ffd03cedf27ffd0de8fbe271 |
| gods-got-me (audio) | Gods_Got_Me_inspired_by_John_16_33.wav | 6d5fc3cbbc65885765d8ec64b75cb02adfe49e0bcc26e6cbf3064ad58b8086d4 |
| need-time-alone (audio) | Need_Time_Alone_inspired_by_Mark_1_35_Vocals.wav | a9174bbafc1c861feb68606a19ff0ae303b69d081490be199c4cc59ed2140066 |
| show-up (audio) | Show_Up_inspired_by_1_Corinthians_4_2.wav | b262a89d5102cd4c2ae290a109310b0f9248720cc7a516af62b6f178ffc3a052 |
| step-by-step (audio) | Step By Step (Cover).wav, Downloads folder | 3da1e1f15dfbaf4a878c653646adc09af7b474e065a1a9e2b956d51d7d85b463 |
