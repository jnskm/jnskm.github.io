---
task: site-fixes
chunk: 43 lyrics
version: V01
description: Lyrics on 66 song pages, taken from the Keynote and text files of the songs.
status: done locally; not pushed
created: 2026-12-24 11:11
started: 2026-12-24 10:33 (first commit after chunk 42)
finished: 2026-12-24 11:11
produced_by: {session: 44bd8422-5731-4d28-b585-b02ba0981077, model: claude-opus-5-6, how: inline, tools: [Bash]}
inputs: the source files in the table, with sha256; they are outside this repository and not committed
method: |
  43_lyrics_sources.py reads the slide text (keynote_text.py), makes one stanza of each slide, applies the corrections
  in FIX, and replaces the placeholder on the page. The text was compared with transcripts of the local .wav files
  (openai-whisper, model medium, on this Mac: whole file, whole file with English set, and 18 s windows every 12 s).
verification: |
  Six independent agents (chunk 45) checked the pages; their certain findings on English spelling, punctuation and
  line breaks are in FIX. After the corrections the author ran the build and page checks: no problems. No second
  independent check of the corrections, and no person listened to the recordings.
limits: |
  The time from start to finish is longer than 5 minutes because of the transcription, and the page changes exceed the
  100-line limit because they are generated from the source files.
  Open for the owner: Steadiness has one verse twice in a row on the slides and once in the transcript; the last chorus of
  Can't Feel was not found in the local recording; the first verse of Everything To Me was not confirmed;
  small word differences between slides and recording are listed in 45a to 45f. Korean spacing was left as written.
supersedes: none
---
| Page | Source file | sha256 |
|---|---|---|
| 99-and-one | Christian_Songs_99_and_One_inspired_by_Luke_15_3-7.key | 617a23ac7cfb92cb27c48021adff48fd236b12c14d78ea5309a28c28730a7430 |
| be-still | Christian_Songs_Be_Still_based_on_Psalm_46.key | 02a58605ad586da32a7134dcc8effa1d7ecdd722ee07f60a07ffca45a2efaebd |
| be-still-rmx20250501 | Christian_Songs_Be_Still_RMX20250501_inspired_by_Psalm_46_LoRez.key | b91ed8a1a045135b735af72acaea74668c6369211cdecbeac907864e79e91970 |
| beloved | Christian_Songs_Beloved_inspired_by_Ephesians_2_7-8.key | 0984cbe41caa08c5dbf10437003b5843f64b3f81247a8b61df73dea2414907bf |
| beyond | Christian_Songs_Beyond_inspired_by_2_Corinthians_5_7.key | a162119f56132f73cc0177d3300b7bfdc7f0c1deefc6927ca35096d4e512ff2e |
| blessed | Christian_Songs_Blessed_based_on_Matthew_5_3-10.key | 89235010cd313c294c110fadb87ee7a4a732855c1f7867bef966ad9aabaa2f8a |
| breathe-my-soul | Christian_Songs_Breathe_My_Soul_inspired_by_Exodus_14_14.key | 11dcc77e06a5e9f4d45ca35769c53112fe9df6642eae80118f38f2c05238c403 |
| cant-feel | Christian_Songs_Cant_Feel_inspired_by_Psalm_13_1_5.key | ce0b49b4bbc4dbbf546aba8cbc3b9098f9ba1c75090fc6e891e5e2793e612d19 |
| center | Christian_Songs_Center_inspired_by_Galatians_5_22.key | 6bc39227ff35eeb5884ee6b29e2499a5b7c850e42f6a57f4e26d06667d1951b5 |
| choice | Christian_Songs_Choice_inspired_by_Romans_8_28.key | 681c6b04fa5fb8972d92ce257d74988c13b0f26a1827906706b985858d062dbf |
| christ-in-me | Christian_Songs_Christ_in_Me_inspired_by_Galatians_2_20.key | 0b347006312b62bee02bc0d128b39a08aea3937d3c472fb9a66b28fe571b26b9 |
| closer | Christian_Songs_Closer_inspired_by_Psalm_139_1-4.key | 8f8728ced438c7081cf75aed20ba709f16fa79fb940e7a729f6d50b540edcda7 |
| come-and-rest | Christian_Songs_Come_And_Rest_inspired_by_Matthew_11_28-29.key | 7fae6d1bafe23e451e3b603b3ea5b3f972c2e3166d34e1c9136ec446da2be032 |
| dance | Christian_Songs_Dance_Inspired_By_Habakkuk_3_17-19.key | 838fff56cbd24ec6ede5a8dadc7f9826ac15f23d85239b01a16fdb8ae712a1bb |
| dance-sing-celebrate | Christian_Songs_Dance_Sing_ Celebrate_inspired_by_Psalm_16_11.key | e0827a87730eac9f56934cd99638e404b904868124e763289f3771f60aedfaf7 |
| done | Christian_Songs_Done_inspired_by_Psalm_18_30.key | d0d4563f2a7019e659958f7126c5fe59a0f5caeb65566b4ce36fececae4083aa |
| eternal | Christian_Songs_Eternal_inspired_by_2_Corinthians_4_16-18.key | d696244200cdc8bb0f9c4878b58335325cb2c0399ba91c4b185ba9559b1f886c |
| everything-to-me | Christian_Songs_Everything_To_Me_inspired_by_Psalm_73_25-26.key | 1a7bd031fe632c93efa359c3fc20626c030dff25fcefd81b71d6309afb8a2286 |
| faithful-and-true | Christian_Songs_Faithful_and_True_inspired_by_John_8_31-32.key | 5bb4c956fea9bdb8d7a53c3e53d8cdf24e7082a2700033ec9bd4760395086aa0 |
| fear-not | Christian_Songs_Fear_Not_based_on_Isaiah_41_10.key | b8cbe0e4933ccb6d7ad219732533b562190d7dffd15ed1872c9973ff314003f2 |
| follow-me | Christian_Songs_Follow_Me_inspired_by_Hebrews_7_25.key | c5fff94f897f88281616aa36abcf5ed3d95d1daea5334eafdacc4b029df33617 |
| forever | Christian_Songs_Forever_inspired_by_Philippians_4_7.key | 7da3b9c7f5fff63c2a9982cb05f445201ba2463121e75274b2ef45fd2a28dea7 |
| forgiven | Christian_Songs_Forgiven_inspired_by_Colossians_2_13–14.key | e70f27633142b957083a762ab517acb11cab11b53e2f7a4ff14880993bd3a639 |
| full-of-mercy | Christian_Songs_Full_of_Mercy_inspired_by_Ephesians_2_4-5.key | d2fa1cee9eef6c229faa267f143d9ef9052725c2b382c11aaac6793172ce0bb7 |
| go-to-him | Christian_Songs_Go_To_Him_inspired_by_Psalm_100_4-5_BlueBlack.key | 9fefc4615278b4d32a13deee55b5347734fb311fbaba3a0ee22cfe9815df21e8 |
| gold-in-the-fire | Christian_Songs_Gold_in_the_Fire_inspired_by_Zechariah_13_9.key | 0d50c14643d2fd28f2539d05f9ed6f6ad22fa1b62d95afd8248bf2a3b311994b |
| golden | Christian_Songs_Golden_inspired_by_Psalm_27_14.key | 880b2558d5a55a4b4a70a717135e1cb78b627200f5cbb52d61371ea5a747507c |
| guide-me | Christian_Songs_Guide_Me_inspired_by_Psalm_32_8.key | e9eea99b19da6075cb2c71aec2c299a4d7930c7f7c8d2f5ecb7a08dc53f8fab6 |
| he-knows-your-name | Christian_Songs_He_Knows_Your_Name_inspired_by_Isaiah_43_1.key | 44433bd58355e51957990e6b6e52b9e536c392346508a4fb6f1a45318d682309 |
| he-will-provide | Christian_Songs_He_Will_Provide_inspired_by_Philippians_4_19.key | 3144987ed2c3e48562c003f13ab95922a7bbe71fb728db71f00f408361c21765 |
| home | Christian_Songs_Home_inspired_by_Isaiah_26_3_v02.key | 7cd681e0aa068bbf992d764fdd262ae504287b437e7bb2afd811828b1010e3b4 |
| joy | Christian_Songs_Joy_inspired_by_James_1_2-4.key | e4a2b8cc71f2ef698a118e9d39cd091c72faba28147f1448687003c8778a8883 |
| king-of-kings | Christian_Songs_King_of_Kings_inspred_by_Revelation_19_16.key | 5dcb6fd5084996d4194ddb3234809973419d5ba80e2c41342a427e2af2066224 |
| light | Christian_Songs_Light_inspired_by_1_John_4_12.key | 2d30f3dbebffb21e9599515251848b3694a03aca171081a760225ff406ed3131 |
| more-of-you | Christian_Songs_More_of_You_inspired_by_Psalm_73_25-26.key | 1d268722bed63b0cd254a2563e78dea0de6a9cc4cb941d2ff94e70dfdf137d44 |
| more-than-sparrows | Christian_Songs_Mareon_More_Than_Sparrows_inspired_by_Matthew_6_26_10_29-31.key | 5cfc3213cef523f152e635ed469de16edacdb9ed92285d51f18130e74b64bc47 |
| my-shepherd | Christian_Songs_My_Shepherd_inspired_by_Psalm_23.key | a29ca8b8d7910d03c1bd7c0ec7aa2d18320a4f2f5a7de9b6c361d01c47906a03 |
| my-shepherd-rmx-ko-20250414 | Christian_Songs_My_Shepherd_RMX_KO_inspired_by_Psalm_23.key | 614b5eb00cad24f040a619be5383cd3185b1586ec42eb587dea91ccd2dcb9436 |
| never-alone | Christian_Songs_Never_Alone_inspired_by_Psalm_63_7-8.key | 5dd9ff078f378b5fe380765829fb246ce031eef158043b0b0c040b51a626ebf9 |
| never-changes | Christian_Songs_KAChoir_Never_Changes_inspired_by_Lamentations_3_22-23.key | 620838eb9ec0ced89ea82f6378b01ec8973e84ab31b479b018904814d9ebbc7a |
| never-let-go | Christian_Songs_Never_Let_Go_inspired_by_Psalm_37_23-24.key | 17b930a8f3ae174439dcb7e470f3f21f2afa75bd33446f6a8d33803265a8a142 |
| new-perspective | Christian_Songs_New_Perspective_2_Corinthians_4_17-18.key | ea845582e838c2279904cda2f9c3b94c9e83d7218a38f5b29bfcf209ed1f05f5 |
| one-more-step | Christian_Songs_One_More_Step_inspired_by_Psalm_37_23-24.key | fb3a818ca0b8add3ecaa775b3e0a31feafb6232f125341d0305af60f272dfb25 |
| only-jesus | Christian_Songs_Only_Jesus_inspired_by_Psalm_37_4.key | 2c9d1a84bc0f3082da15133682b29da998d0cfcff08607cc5fd64706b9d99f54 |
| peace | Christian_Songs_Peace_inspired_by_Colossians_3_15-17.key | c51eeadc2953a487b0d916e3daed61b37a1f88e13f0e566d8a854e6bfa540cf9 |
| perfect-peace | Christian_Songs_Perfect_Peace_inspired_by_Isaiah_26_3.key | 401a5cc00b0b284ef22dcdca686535508428110297292adfcb13c823e86f56d7 |
| rest | Christian_Songs_Rest_inspired_by_Philippians_4_13.key | 2f60c87170dc411ba83d7290bcdba71171c8368c8fc1a163475ef0342bce2aa8 |
| rest-in-me | Christian_Songs_Rest_in_Me_inspired_by_Matthew_11_28-29.key | ab724c3e3460bfe5d4ddab981115264adf6f6c742debb54635c6dd45963d17ab |
| rest-in-the-lord | Christian_Songs_Rest_in_the_Lord_inspired_by_Psalm_62_5.key | 975253f1a9f176a6b5a86d22c82c8177b43b15eb82aed1dc57a2c266cd8abaa3 |
| rise | Christian_Songs_Rise_inspired_by_John_16_33.key | 6561c4581ea022f08522b713657de704259fd0869a067c4a7418abb6ffc486e3 |
| shine | Christian_Songs_Shine_inspired_by_Isaiah_58_11.key | d7432583c2502c403ffe68d52bf93b90b1d4862c1c7d170d603ed8386e9c1ba7 |
| steadiness | Christian_Songs_Steadiness_inspired_by_Psalm_112_7.key | ccfd8000d65ba890a5871feb328168986c18175a577387824fc6fa0e54530390 |
| still-you-see-me | Christian_Songs_Mareon_Still_You_See_Me_inspired_by_Philippians_1_6.key | 0ea98514f77769e42dc2b692d2acc0a40cccb082ead42a8ddf0737de0d5cb3d1 |
| strength-in-weakness | Christian_Songs_Strength_in_Weakness_inspired_by_2_Corinthians_12_9.key | 426b79d406e8165e7e58797cb304259088a4db20b2aacb494ae8d6d6cb9a0ce5 |
| surrender | Christian_Songs_Surrender_inspired_by_Matthew_16_24-25.key | 50355141de8dbd8fcc7840985597f5648703c68331f5198e99c9c4e2603e91a8 |
| take-me | Christian_Songs_Take_Me_inspired_by_Matthew_11_28-30.key | 033d9c0a75370c6c3c1abb606302a38e719af66166de8adb1149b648b84ab012 |
| the-little-things | Christian_Songs_The_Little_Things_inspired_by_Psalm_103_2.key | a1b7d55e0234f1bde2c080af6fca5b62cd7d3dfe02369ce1b2420528b9fb413b |
| the-new-has-come | Christian_Songs_The_New_Has_Come_inspired_by_2_Corinthians_5_17_Lyrics.txt | 58479a5b079b3a55e547a25c0d7181e94efa03db5479b38f177f9ce36c07fe37 |
| the-word-made-flesh | Christian_Songs_The_Word_Made_Flesh_inspired_by_John_1_14-18.key | 02bd6b905fcb7e5566cbeed53a89cbf333d6c4634c7490e891285d80a71c59f4 |
| three-days | Christian_Songs_Three_Days_inspired_by_Isaiah_53_5.key | b5fc8a4eefed150cb1f1bbb7502d26d49e22c72a0780fc1d37c893b9ce92f441 |
| trust-first | Christian_Songs_Trust_First_inspired_by_Proverbs_3_5-6.key | 854039cb6baaddd8e52dec9f2bdd41af957ea455a1135f9ac51fbcd356c515a2 |
| walk-humbly | Christian_Songs_Walk_Humbly_inspired_by_Micah_6_8_Lyrics.txt | caad3534625ac1b2e157410c57a83caf14ff56a153163c85f7197d9524ca5c34 |
| you-know-me | Christian_Songs_You_Know_Me_inspired_by_Psalm_139_1-2.key | 779e099bdfdd1426c5a6c85dd5b819ea2fd2f031905716e5dbe6f68a84584b7b |
| you-stayed | Christian_Songs_You_Stayed_inspired_by_Hebrews_4_15.key | 62052640fea766c12fd75866dabf9ef014218409fa5dbe2bf002a987647b57d3 |
| your-peace | Christian_Songs_Your_Peace_inspired_by_Numbers_6_25-26.key | 0b82cc807a2ca973fa432b5f82fad4e5e1292187f105afd61f6eda23508775be |
| yours | Christian_Songs_Yours_inspired_by_Ephesians_2_8_v02.key | b44d01ec3bc90a05cd48b56101974c68b168e85f47965e2cba56cdcc98d5a49c |

Pages without lyrics (24):

- Check The Heart: the recording has other verses than the file. Either Way: verses of the recording are missing in the file.
- First Love, In His Love, Life Will Change, Real Love: the file has another song's text, or only a part of the song.
- No file, or a file without lyrics: All I Got, Every Moment, God With Us, God's Got Me, Keep Going, Lean, Look To Jesus,
  Love Is Not Easy, Need Time Alone, Not My Will, Right Now, Set Free, Show Up, Stars, Step By Step, Two Fish, Unlovable, You See Me.
