---
task: site-review
chunk: "10 live-browser-check"
version: V01
description: Load the live site in headless Chrome; test the homepage and crawl internal links
status: done
created: 2026-12-22
started: "2026-12-22 11:26:07"
finished: "2026-12-22 11:28:49"
produced_by: main session (inline), claude-opus-5-6, session 4247f0bd-bb49-4b6f-ba20-7695c44bdff4; Playwright with installed Google Chrome
inputs:
  - "https://jnskm.com (live, built from origin/main)"
  - "10-live-browser-check.py sha256 0a94bc31f4e58a183e5bbf10836a4fc65030d6c186e17a91bc499e6aaebb5cef"
outputs:
  - "10-live-browser-check-V01.json sha256 697500c284a0b88e0201ef73f55b4e1d09e5504570d38f999625894eca4f86c2"
method: Click all 8 chips at 1280 px and 375 px; Back; Forward; song link then Back. Follow every internal link from the homepage at 375 px.
verification: placeholder page count (69) matches a grep of _music source files (69 of 76)
limits: WebKit (Safari) not tested, its browser build is not installed. Back-from-song was tested headless only; a browser that keeps the page in memory may differ. Pages with no inbound link are not crawled.
supersedes: none
---
# Results

- 110 internal URLs reached: 108 returned 200, 2 returned 404.
- All 8 chips show scripture, passage and song at both widths. No console errors, no horizontal overflow.
- Browser Back returns to the chips. Forward after Back shows the chips, not the result.
- Opening the song link and pressing Back shows the chips, or a different result (the test does not tell the two apart).
- 69 song pages show "(Add lyrics here)" and "(Add inspiration and background for this song)"; 3 show "(Add Bible verse here)".
- Broken links: two relative links in _posts/blog/2023-01-06-nylon-diamine-alkyl-halide-methane-chloride.markdown lines 11 and 13.
- Missing image: /assets/images/Apple_AirPods_Pro_2_01.JPG, _posts/blog/2023-07-26-test-image-embed.md line 9.
