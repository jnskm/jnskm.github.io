---
task: site-review
chunk: "07 verify-homepage-and-editor"
version: V01
description: Independent check of findings HE-1 to HE-7
status: done
created: 2026-12-22 11:28:16 PST
started: 2026-12-22 11:28:16 PST
finished: 2026-12-22 11:29:33 PST
produced_by: workflow agent (verifier), model claude-opus-5-6; tools Bash; session, run and agent IDs not available to the agent
inputs:
  commit: 99059d16c4a0a7e8469d4045c348f76fd69fcf2a
  scripts/build_moments.py: bb476489b050ef7e6f01a4eb0480399642c1140167b28f29ed458f40d065d91d
  assets/js/stay-a-moment.js: 633b5d6adb3f3bd713c1b0c0704e51c2df406c0d1010a18f47e72b4ee1e19aab
  scripts/edit_server.py: a7cbc88b5eacdd9800be354780e668a20616c6cfa4820eaff9e48ad6dda7d603
  assets/data/moments.json: 74d9d524c4f12a772cdcd8888b2f388393d79d7a78611cfe1d61b32213952013
  data/library/library.json: 76901d51315d6b932f352fdf4c57685beb1580d622db743729c13aab67edd91d
  _music/be-still.md: 7928d7ff8137eeda44b378aec3443ed9c99eeb503bf7bcd35dd5c362cca8fa97
  03-review-homepage-and-editor-V01.md: abf618bac6df5905deede5726457765f97fcf862b62c38579f85b8c324c646e1 (uncommitted)
method: own scripts run against a private clone; public GETs. Scripts saved beside this file (v7a.py, v7b.py, v7edit.py, v7dom.js). The full prompt is in the workflow script, not copied here.
verification: not verified by another party
limits: no real browser used; suggested fixes not prototyped; no transcript copy made; this record was updated at the start and end, not after every check
supersedes: none
---
# VERDICT UP FRONT
- HE-1: confirmed; impact visitor-visible. 20 passages, 18 two-digit and 2 one-digit; all numbers open a paragraph and equal the page field. Correction: none
- HE-2: confirmed; impact visitor-visible. Own DOM stub: after Back during loading, the result replaces the chips at history position 0. Correction: none
- HE-3: confirmed; impact visitor-visible. Own DOM stub: Forward leaves the prompt visible at history position 1. Correction: none
- HE-4: confirmed; impact visitor-visible. Same 4 ids; the source chunks in library.json also begin with the citation. Correction: none
- HE-5: confirmed; impact visitor-visible. 9 passages; already listed as handoff open item 5. Correction: none
- HE-6: confirmed; impact visitor-visible. 7 of 8 live pages show 1 inspiration and 2 lyrics placeholders. Correction: 69 of 76 song files contain '(Add lyrics here)', not 64.
- HE-7: confirmed; impact local-tool-only. Clone, port 4283: cross-origin text/plain POST returned 200 and changed persist.md. Not sent from a browser. Correction: none

## Missed defects
- stay-a-moment.js:162: a slow first request can overwrite a later pick (Psalm 100 replaced by Psalm 46).
- edit_server.py:49,59: content containing a heading line is cut off on the next read; the remainder stays in the file after re-editing.

## Correct-behaviour claims checked
- Rebuild of moments.json is byte-identical (cmp): confirmed.
- Section round trip: text outside the section is unchanged in 77 files x 4 sections; whole file differs for Listen On 77, Inspiration 76, Bible Verse 2, Lyrics 0: confirmed.
- Also confirmed: 8 song and 9 book links return 200; live JSON and JS sha256 match; no inline-edit reference on the 8 live song pages.
