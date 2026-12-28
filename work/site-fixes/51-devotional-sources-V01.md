---
task: site-fixes
chunk: 51 devotional sources
version: V01
description: Evidence for questions 7, 8 and 9 of the handoff, and inspiration texts for 12 songs found in the owner's Word files.
status: done; waits for the owner's decisions; no page was changed
created: 2026-12-28 07:16
started: 2026-12-28, before 07:15 (exact start not recorded)
finished: 2026-12-28 07:16
produced_by: {session: 398f50e6-3d7b-4acc-9348-a92969f8a972, model: claude-opus-5-6, how: inline, tools: [Bash, Read]}
inputs:
  - {file: work/site-fixes/50-handoff-V01.md, sha256: 185bddef93fa1ee72e317d0fb0aecb8f91e477c658aed993fc0f24f5d6628470, commit: 23c489d}
  - the Word files in the table and the PDF files named below, in ~/Documents/Musical_Devotionals (outside git)
method: |
  textutil extracted the Word files. The text between "Inspiration" and "God's Story, Then and Now" was copied to
  drafts/inspiration/<slug>.md (ignored by git) with only blank lines between paragraphs added. pdftotext located the
  PDF pages with the disputed lines; Golden page 11 and Can't Feel pages 26-29 were rendered and viewed. Video
  lengths came from the YouTube page, the file length from afinfo.
verification: Own checks only. Song lyrics in each Word file were compared with the page of the same name by script.
limits: |
  No recording was listened to. The PDFs were exported from Keynote, so they are not independent of the slides used
  in chunk 43. The Steadiness PDF pages rendered blank at 40 dpi; its result comes from the extracted text of pages 5 and 6.
supersedes: none
---
# Lyrics questions

| Song | Evidence | Proposal |
|---|---|---|
| Golden (question 9) | PDF page 11 reads "You already hear." The transcripts have "you're already here". | keep the page text |
| Can't Feel (question 8) | The PDF and the Word file have the last chorus. The local file is 228.7 s, the YouTube video 231 s; the last line found in the audio is at about 222 s. The chorus and outro do not fit in the remaining time. | remove the text from the last "When I can't feel You" to the end, if the page should follow the recording |
| Steadiness (question 7) | The PDF repeats the verse on pages 5 and 6, as the slides do. The transcript has it once. | remove the second copy, if the page should follow the recording |

# Inspiration texts

The site has 92 song pages with the inspiration placeholder. Drafts now exist for these 12:

| Page | Source | sha256 | Words |
|---|---|---|---|
| be-still | MD_01_Be_Still.docx | a5516d54e846c0d5a2d0e77885833b6ab5bdc3a9c24daece7caa88cfc6c55407 | 70 |
| beyond | MD_02_Beyond.docx | 292102057cf9fd66f0f1fb727c90fe2b26f81fda24e9c2defd3d0a2e94d8ed0e | 76 |
| blessed | MD_03_Blessed.docx | 8961e8ffa0a6bec88a27197f14eed5bee621b5cc4d74ae5c5ca2930181fe4996 | 99 |
| cant-feel | MD_04_Cant_Feel.docx | 824d09f856f5c9159f5d29eeeb4e4ef988252cc695e2379557466f9c2d62c9e9 | 101 |
| center | MD_05_Center.docx | 3457219e2023b7e470d7d27b7994f606a1b8a956279991320c8dbc8c7a695aae | 100 |
| choice | MD_06_Choice.docx | 4d15a4971b2d46944fdcfc3c02f5f42226f495feebd55726b0442d37854cf4f4 | 104 |
| closer | MD_07_Closer.docx | 39110ed37c17b0b865bef970a0a8e9d1163ddbd14d32266885ef6237e533b873 | 126 |
| dance | MD_08_Dance.docx | f77596464872446aaae23515b9b849b749c7090e0619a01de769d3d3eaa16845 | 131 |
| done | MD_09_Done.docx | a53b936bb0ad428b6d97b05d3e3e026025476499b4987b1766a4faae4f0c6444 | 101 |
| eternal | MD_10_Eternal.docx | 4fbd741e618f828983f413869f9e539d27896460a2fd55a5ccf1bb24dc3d9cbf | 126 |
| fear-not | MD_11_Fear_Not.docx | 632da22862bf21eb8600a1f61a05bd842bf5d67795dc15721fa358b802d947ce | 79 |
| you-stayed | MD_12_First_Love.docx | b087e60ac2a6276f1926778b8011d32525728d5855410f6762e7ab93c4155d63 | 91 |

- `MD_12_First_Love.docx` has the title and verse of First Love (Colossians 1:27) and the lyrics of You Stayed: 37 of 39 phrases
  match `you-stayed.md`, 0 of 39 match `first-love.md`. The draft is stored as `you-stayed.md`. That page quotes Hebrews 4:15.
- The drafts quote modern Bible translations (the wording resembles ESV and NIV; not checked). The pages quote the ASV.
- The draft for Be Still refers to a season of the writer's life. The owner has to confirm it before publication.
