---
task: site-review
chunk: "03 review-homepage-and-editor"
version: V01
description: Correctness review of the homepage picker, moments data and local inline editor
status: done
created: 2026-12-22 11:25:43 PST
started: 2026-12-22 11:25:43 PST
finished: 2026-12-22 11:27:49 PST
produced_by: workflow agent, role verifier, model claude-opus-5-6; tools Bash; session, run and agent IDs not available to the agent
inputs:
  - {file: index.html, sha256: e7181b1a7b3ea1151674387b03d7c3c8c56904d93a366d11a7fa544ecf84a1e6, commit: 99059d16c4a0a7e8469d4045c348f76fd69fcf2a}
  - {file: assets/js/stay-a-moment.js, sha256: 633b5d6adb3f3bd713c1b0c0704e51c2df406c0d1010a18f47e72b4ee1e19aab, commit: 99059d16c4a0a7e8469d4045c348f76fd69fcf2a}
  - {file: assets/css/stay-a-moment.css, sha256: 8606a43312325d0a24eeeffc3bcf09e50365ce01880f76cdc770c123772ad7dc, commit: 99059d16c4a0a7e8469d4045c348f76fd69fcf2a}
  - {file: assets/data/moments.json, sha256: 74d9d524c4f12a772cdcd8888b2f388393d79d7a78611cfe1d61b32213952013, commit: 99059d16c4a0a7e8469d4045c348f76fd69fcf2a}
  - {file: _data/moments.yml, sha256: cb44b40dbefef3b45ceb14c36269403eca8defdb05be03a58fded4d64439d9b0, commit: 99059d16c4a0a7e8469d4045c348f76fd69fcf2a}
  - {file: scripts/build_moments.py, sha256: bb476489b050ef7e6f01a4eb0480399642c1140167b28f29ed458f40d065d91d, commit: 99059d16c4a0a7e8469d4045c348f76fd69fcf2a}
  - {file: assets/js/inline-edit.js, sha256: da8a110459dab4757d2c0bd6edddd4bc2a38e2525762da585cbfd72492ddae84, commit: 99059d16c4a0a7e8469d4045c348f76fd69fcf2a}
  - {file: scripts/edit_server.py, sha256: a7cbc88b5eacdd9800be354780e668a20616c6cfa4820eaff9e48ad6dda7d603, commit: 99059d16c4a0a7e8469d4045c348f76fd69fcf2a}
  - {file: bin/serve, sha256: 171b6ff6dc5b749fb55464eb511246230f998ca367d9fb748316bc01b1ae555f, commit: 99059d16c4a0a7e8469d4045c348f76fd69fcf2a}
method: Clone of the repository; rebuild and compare; data scripts; node DOM stub; edit server on port 4177 against the clone; public GETs. Scripts saved next to this file with the same name prefix.
verification: Findings reproduced by the commands cited; not checked by a second reviewer
limits: See "Not checked"
supersedes: none
---

## VERDICT UP FRONT

The homepage works for all 8 feelings and its data file matches its sources. 7 findings, 1 of them already known. The first is 20 passages that show a page number mid-sentence.

## Evidence

### HE-1 scripts/build_moments.py:171

20 of the 331 homepage passages display a book page number in the middle of a sentence, with a paragraph break before the number. In all 20 the number equals the page field of that excerpt. strip_matched_pageno() (line 97) runs on one paragraph at a time and requires a word before the number, so a page number that opens a paragraph is not removed. SESSION_HANDOFF.md says the 2-digit case is handled; 18 of these 20 are 2-digit.

- Evidence: Script over moments.json and library.json printed '20 20', all with number == page and all at a paragraph start. Example 04-on-business-063: 'He could have' / '42 dominated any space he entered'. 07-torn-but-still-loved-021: 'everything reliable in our life' / '15 disappears'. Affected per feeling: ashamed 10/90, weary 6/106, hopeful 6/106, lonely 3/86, grateful 3/23, others 0. Live moments.json has the same sha256 prefix (74d9d524c4f12a77) as the committed file.
- Affected: Homepage visitors who are shown one of the 20 passages (about 1 in 9 taps on ashamed); happening now: yes
- Suggested fix: In clean_passage(), when a paragraph after the first starts with this excerpt's own page number followed by a lowercase word, remove the number and join the paragraph to the previous one. Then rebuild moments.json. Not prototyped.

### HE-2 assets/js/stay-a-moment.js:162

If the visitor presses Back while the data is still loading, the chips return, and then the result replaces them when the fetch completes. pick() calls showResult() in finally without checking that the pick is still current. The history entry has already been popped, so the next Back leaves the homepage.

- Evidence: DOM stub with a delayed fetch: 'back while loading prompt=true result=false', then 'fetch completes prompt=false loading=false result=true'.
- Affected: Visitors on slow connections who press Back during the first load (moments.json is 307 KB uncompressed); happening now: unknown
- Suggested fix: Keep a request counter; increment it in pick() and in the popstate handler, and skip rendering and showResult() when the counter has changed.

### HE-3 assets/js/stay-a-moment.js:180

Browser Forward after Back does not restore the result. The popstate handler ignores event.state and always shows the chips, although pushState stores {sam: key}.

- Evidence: DOM stub: popstate with state {sam:'weary'} gives 'prompt=true loading=false result=false'.
- Affected: Visitors who press Forward after Back; low impact because they can tap a chip again; happening now: yes
- Suggested fix: In the popstate handler, call pick(event.state.sam) when event.state.sam is set, otherwise showPrompt().

### HE-4 scripts/build_moments.py:74

4 passages open with a citation whose verse text is missing, for example a first paragraph that contains only an em dash and "Matthew 11:28-29". _LEADING_CITE requires whitespace after the reference, and here the reference is the whole paragraph, so it does not match.

- Evidence: Script listed 06-paws-and-reflect-059, 07-torn-but-still-loved-049, 07-torn-but-still-loved-090, 07-torn-but-still-loved-100 with a first segment starting with an em dash and a reference.
- Affected: Homepage visitors shown one of these 4 passages; happening now: yes
- Suggested fix: Drop a first paragraph that consists only of a citation, or restore the preceding verse with an excerpt_overrides entry. The next sentence often refers to the verse ("This invitation from Jesus"), so restoring it reads better.

### HE-5 assets/data/moments.json:1

KNOWN (SESSION_HANDOFF.md open item 5): passages that end mid-sentence. 9 passages have a final text segment without closing punctuation.

- Evidence: Script printed 'end not terminal 9', for example 08-not-just-pedigree-part-2-087 ends 'When she declined to participate in a ceremony' and 05-without-a-place-not-without-a-shepherd-038 ends 'He said:'.
- Affected: Homepage visitors shown one of these 9 passages; happening now: yes
- Suggested fix: Trim the last paragraph to its last complete sentence in clean_passage(), or add 9 excerpt_overrides entries.

### HE-6 _music/be-still.md:15

7 of the 8 songs linked from the homepage result open a page that shows template text: "(Add inspiration and background for this song)" once and "(Add lyrics here)" twice. Only a-place-for-me has none. The handoff lists Bible-verse placeholders, not these.

- Evidence: Public GET of the 8 live song pages; tag-stripped text of /music/be-still/ contains the placeholder lines. 64 of 76 song files (template excluded) contain "(Add lyrics here)".
- Affected: Visitors who follow the song link; happening now: yes
- Suggested fix: Fill in the 7 linked songs first; or have the layout omit sections that still contain placeholder text.

### HE-7 scripts/edit_server.py:121

The local edit server accepts writes from any web origin. do_POST does not check Origin, Host or Content-Type; ALLOWED_ORIGINS only controls a response header. A text/plain POST needs no CORS preflight, so another website open in the browser could change an existing _music file while bin/serve is running. Such a change could then be committed and published.

- Evidence: Clone, port 4177: POST with Origin https://evil.example, Host evil.example, Content-Type text/plain returned 200 {"ok": true} and be-still.md contained the sent text. Sent with Python, not from a browser; a browser's local-network permission prompt may block it.
- Affected: The site owner, only while bin/serve is running; happening now: unknown
- Suggested fix: In do_POST, return 403 unless Origin is in ALLOWED_ORIGINS and Host is 127.0.0.1:4001, and require Content-Type application/json.

## Confirmed working

- All 8 chips match the 8 moments.json entries (script compared the sets).
- All 520 passage references resolve; 331 unique ids, 331 in the pool, 0 unused.
- Rebuilding moments.json in the clone gives a byte-identical file (cmp).
- The 8 song links and 9 book links in moments.json return HTTP 200 on jnskm.com.
- Live moments.json and stay-a-moment.js match the committed files (first 16 hex digits of sha256).
- Chip click renders a result for all 8 feelings and Back returns to the chips (node DOM stub).
- Fetch rejection, an HTML 404 body, a missing song and an unknown feeling each show an error message; a later tap after a failed fetch works.
- HTML in every inserted text and link field tested is escaped; no raw img tag reached the output.
- edit_server.py HOST is 127.0.0.1; 6 traversal or malformed slugs returned 404.
- Saving an unchanged section keeps all text outside it identical in all 77 _music files x 4 sections. The section itself can change in blank lines only (Inspiration 76 files, Listen On 77, Bible Verse 2), so the whole file is not always byte-identical.
- inline-edit.js is not referenced on the live /music/be-still/ page (0 matches); the file itself is served (200) but its line 15 returns on any host other than localhost or 127.0.0.1 (read, not executed).

## Left out of the findings (1)

- A JSON list body makes do_POST raise AttributeError and drop the connection; no file is changed.

## Not checked

- Homepage in a real browser: layout, CSS rendering, back-forward cache.
- inline-edit.js executed in a DOM; its host check was read only.
- Cross-origin write from a real browser.
- bin/serve was read, not run, because it uses ports 4000 and 4001. Its publication on jnskm.com is a known item (HTTP 200 confirmed).
- Passages were checked by pattern, not read in full; wording errors without a pattern are not counted.
- External links (Bible Gateway, streaming).
- Fixes were not prototyped.
