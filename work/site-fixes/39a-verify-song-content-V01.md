---
task: site-fixes
chunk: 39a verify-song-content
version: V01
description: Independent check of the content added by site-fixes 36 and 38
status: done
created: 2026-12-24 09:51:38 PST
started: 2026-12-24 09:51:38 PST
finished: 2026-12-24 09:53:21 PST
produced_by: {how: workflow agent (verifier), model: claude-opus-5-6, tools: [Bash, Read], session and run ID: not visible to the agent}
inputs:
  - {file: "_music/all-i-got.md", sha256: 1a58fd429cda94ceccd93111f6cdd5f567a551b3bb2cd6936259efaab54b6f23, commit: "972d91a"}
  - {file: "_music/check-the-heart.md", sha256: 9a3015b513bc8f0548b47261d7b55727c805daf02a3f0ecadede6a09e6214a93, commit: "972d91a"}
  - {file: "_music/either-way.md", sha256: 44d7ec20beaee23af55969ca876ce0ee7792f85ecad69844d9f57401ab9a9cba, commit: "972d91a"}
  - {file: "_music/everything-to-me.md", sha256: 1115212c35fea913dd71a66211be7b262d242114e82af28865b2f64ee4ee1069, commit: "972d91a"}
  - {file: "_music/god-with-us.md", sha256: 3bdf9aa6165dbeb5b5714525fa81ec37c90de1a1f2556f95ff735e1c85076188, commit: "972d91a"}
  - {file: "_music/gods-got-me.md", sha256: b256bf86cce4964fecfe3c5b76cc4ff8f4b196c092439f91b3595744033ab76e, commit: "972d91a"}
  - {file: "_music/in-his-love.md", sha256: 87bdcc4949cedce1c1063da552d009e8410bf99bebcd9a0b0636673e6bbc09e9, commit: "972d91a"}
  - {file: "_music/keep-going.md", sha256: 828ce9721c27dbe80b20e23e871c142cb6e9f75e7e214669e2fe4c496e5889aa, commit: "972d91a"}
  - {file: "_music/lean.md", sha256: efad3aefab1450a9c75a046dcbb27ae6e18d858fdb96df306a11bc0387f3c767, commit: "972d91a"}
  - {file: "_music/life-will-change.md", sha256: c569835e50a4d7c4ea63410be3c9ff7d1851bd5f814918dbb9be80095e081584, commit: "972d91a"}
  - {file: "_music/literally-serious.md", sha256: 7f7e33faf00c361c56f7d5077260f2d1f870ffe50b04dcef33aeb7b01a0ec6da, commit: "972d91a"}
  - {file: "_music/look-to-jesus.md", sha256: f956f6fec8144c1ea12d83ed9348426b05aef747d11a28ab5e2c43befc34e867, commit: "972d91a"}
  - {file: "_music/love-is-not-easy.md", sha256: 3cbaa8e83684eb48204d4901c85a61682e9b01eb855cd6c4bd452ef231ee2b73, commit: "972d91a"}
  - {file: "_music/need-time-alone.md", sha256: f97e3bc6baf6db0619860da41f47045c9ed0c044ef6e56dc76bba901c7146ff6, commit: "972d91a"}
  - {file: "_music/new-perspective.md", sha256: 8c85eb4c3cae15317ebccc9bf6c77364e518dc11f5992303b89df9a4cb4e96f7, commit: "972d91a"}
  - {file: "_music/not-my-will.md", sha256: 81df9f38ce588b780e76452c216f6a75c975f707694724385236e414a095c252, commit: "972d91a"}
  - {file: "_music/real-love.md", sha256: 8c576c5f8612e9aa42dbacefd789dc7f96ca4c97ea4f35c7c1a329a8ebff1870, commit: "972d91a"}
  - {file: "_music/set-free.md", sha256: 6fc9fc7e919b8bbd8cae26af10b82772e18476ae5f8e8bba485d75a6e7901652, commit: "972d91a"}
  - {file: "_music/show-up.md", sha256: 49740db7863998bb78430ae332b7028da09549476725fb3c0cdfa5869d34a7bd, commit: "972d91a"}
  - {file: "_music/unlovable.md", sha256: 0279bfd802b801cb4a783337f376700e311427753c9f635564de49422155f41d, commit: "972d91a"}
  - {file: "_music/walk-humbly.md", sha256: 3201047039f4047f2c97cc0993d1a9f3c182ba2ebee338170f1580757ddca0b0, commit: "972d91a"}
  - {file: "_music/you-see-me.md", sha256: e9e6e27d0122f5f6af1c28615c9dd91ec97fa24ea4a80177829516424f158185, commit: "972d91a"}
  - {file: "assets/images/music/all-i-got.jpg", sha256: 2d828380e8c1e8dc2fec5496c73d98430a2fd223485d1939569746fe5eb7f60a, commit: "972d91a"}
  - {file: "assets/images/music/check-the-heart.jpg", sha256: c4a6ae80b0524d85461d165dc517419dba54897c87b1a0ccf3f4d80c72417ec5, commit: "972d91a"}
  - {file: "assets/images/music/either-way.jpg", sha256: ea5d23f33a8cf167bb81c83bcc20a3ac625019fe66fdc6797ef2a10bf7ece38c, commit: "972d91a"}
  - {file: "assets/images/music/everything-to-me.jpg", sha256: 33dccbc426f48c016f3e362f1c8829e14e2dfa3eeda7a4659b69cfd1d18278b4, commit: "972d91a"}
  - {file: "assets/images/music/god-with-us.jpg", sha256: 60bbdffe49baa1c9ec99c316ecf4d99bec5ad962fbfe63e1eb5d7571d830e665, commit: "972d91a"}
  - {file: "assets/images/music/gods-got-me.jpg", sha256: c67bdd1f46a296b172001641cc0ce7e3cb8076d0fd04f12111c6c3d6d64be3a6, commit: "972d91a"}
  - {file: "assets/images/music/in-his-love.jpg", sha256: 4c4c9bf6882cf755a2b5ffff7e12c9b645196f5467c00b183d595e53425ae62b, commit: "972d91a"}
  - {file: "assets/images/music/keep-going.jpg", sha256: e2bf857e752ca46fdb93d24976ef05dd47c3f745cbf2c1a8a76561db03946d7d, commit: "972d91a"}
  - {file: "assets/images/music/lean.jpg", sha256: a5db47502491eb2717025b4387024a0442c5de151098f904a811c71237a0cac9, commit: "972d91a"}
  - {file: "assets/images/music/life-will-change.jpg", sha256: e38e62741f027422fb1c5e3385b92ed9d4c7a0b9336b1b110d4275cbc59e490d, commit: "972d91a"}
  - {file: "assets/images/music/literally-serious.jpg", sha256: a5f665c6243060a1736adbe2c2449684e3a96c308182b1953dd33c5eab897c5e, commit: "972d91a"}
  - {file: "assets/images/music/look-to-jesus.jpg", sha256: 1ef2e185b25f5508ae2d51675f621b118711c07b653c10dbd4483ee9962bc9f4, commit: "972d91a"}
  - {file: "assets/images/music/love-is-not-easy.jpg", sha256: 591a0494c77399586a11ce3606e221f65a1f089153ee1f838434c6010bad9aad, commit: "972d91a"}
  - {file: "assets/images/music/need-time-alone.jpg", sha256: 7723aa010602cd2258aa924c5f8a0452aa61c9308e606a5a1ffee568ae44da58, commit: "972d91a"}
  - {file: "assets/images/music/new-perspective.jpg", sha256: 12d41e6b1f7c780a148d9fc3a1c9d24e2394c13afcc7298da8e1fd81a95bb3ac, commit: "972d91a"}
  - {file: "assets/images/music/not-my-will.jpg", sha256: ef20811e27409afc29eac555f4a6d5a5bacb643ea368b38009c0ac28223aa42b, commit: "972d91a"}
  - {file: "assets/images/music/real-love.jpg", sha256: 0fa6f8f545c7f46a794d9e9f65722d62fdb1ddab9084941c62615a9ce3706bf0, commit: "972d91a"}
  - {file: "assets/images/music/set-free.jpg", sha256: aae89734fba5073c9659e1effd655489baca091f975438ab5ac7b94ccbc3dc8b, commit: "972d91a"}
  - {file: "assets/images/music/show-up.jpg", sha256: e7ea495ae6a3c9a28c4b45edfed59d0b8b9114c669cd40662a0d2ad03975ddd9, commit: "972d91a"}
  - {file: "assets/images/music/unlovable.jpg", sha256: 2cb1d0c20e8e34adb8afcd689225d220f8028ea22a4bdf1d0b49ba56a8f86667, commit: "972d91a"}
  - {file: "assets/images/music/walk-humbly.jpg", sha256: 30728ede80255ab9dee0a693f7a41301368509425e3a967d83273d9c8b199976, commit: "972d91a"}
  - {file: "assets/images/music/you-see-me.jpg", sha256: 5000b7d90dfcda70ed9e204a53d672a9917297a42f09363a5803ec93a2006535, commit: "972d91a"}
  - {file: "_music/exactly-as-you-are.md", sha256: 54ed49b022d5f0b699d5fda9137b2c9f29769c6bed2b36bcbd1e5a1e6d27f95c, commit: "9308fd4"}
  - {file: "data/library/scripture.json", sha256: 3892a5bf7a0b86fa18110b5dd891dd78a797eb9f80294d96b95ee4a1a8ea3055, commit: "in HEAD 972d91a"}
  - {file: "iTunes lookup response", sha256: 9050ef72826448aad122455d96e30cdce6f73e864d4a1fac6801d8cbcb4719d8, commit: "not committed"}
  - {file: "ebible.org eng-asv_vpl.zip", sha256: 7102251c55f754e4799c5803bce501b0877e632508e0ac684822e5800ca1f7be, commit: "not committed"}
  - {file: "scrollmapper/bible_databases ASV.json", sha256: 602445e22c280a682ac4c489117ead179271f5ee50a78ee4531b249c71e7ce99, commit: "not committed"}
  - {file: "/Users/jnskm/Documents/JNSKM/JNSKM_YouTube/DDD/Christian_Songs/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5.001.png", sha256: 3ed390eb52fd9f46dca18fd5a84d31e8f8f489b8d05c3503ac652842140f86f7, commit: "outside the repository"}
  - {file: "/Users/jnskm/Documents/JNSKM/JNSKM_YouTube/DDD/Christian_Songs/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5.002.png", sha256: 488cfa5e067e962db9949d50c8c123b7f36b6296faa55648cacbd10367972932, commit: "outside the repository"}
  - {file: "/Users/jnskm/Documents/JNSKM/JNSKM_YouTube/DDD/Christian_Songs/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5.003.png", sha256: 96a374067a349b764232e78aebea1bd82362447bf8d9d2a9eb8a6a5196628a79, commit: "outside the repository"}
  - {file: "/Users/jnskm/Documents/JNSKM/JNSKM_YouTube/DDD/Christian_Songs/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5.004.png", sha256: d30ab221d79632f46d84f3174b43b56a2a7230e64b5448effc2795c63f121af6, commit: "outside the repository"}
  - {file: "/Users/jnskm/Documents/JNSKM/JNSKM_YouTube/DDD/Christian_Songs/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5.005.png", sha256: 4adab8536e50dbe502833b2de71f54488d1017fc4b538adc2af1acf66841e98a, commit: "outside the repository"}
  - {file: "/Users/jnskm/Documents/JNSKM/JNSKM_YouTube/DDD/Christian_Songs/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5.006.png", sha256: b665d513986ad2e75c174839141a32ab2446c0e3511ade43b06c952a68a9ed6b, commit: "outside the repository"}
  - {file: "/Users/jnskm/Documents/JNSKM/JNSKM_YouTube/DDD/Christian_Songs/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5.007.png", sha256: f20e2f52e7dfb71926db17848481b0e399e286e6377ec1f87a10ec9406a36810, commit: "outside the repository"}
  - {file: "/Users/jnskm/Documents/JNSKM/JNSKM_YouTube/DDD/Christian_Songs/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5.008.png", sha256: 272826dc0ff93d5910d792567b34c4cd65b792a3916cec11790f5acc8fbf8de0, commit: "outside the repository"}
  - {file: "/Users/jnskm/Documents/JNSKM/JNSKM_YouTube/DDD/Christian_Songs/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5.009.png", sha256: f070d4b355a1bb35d0a668ff3fcde3d8ea4d0763886dd910cf2f9a0164322dad, commit: "outside the repository"}
  - {file: "/Users/jnskm/Documents/JNSKM/JNSKM_YouTube/DDD/Christian_Songs/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5.010.png", sha256: b0179192c7cd4f85466018084f1ad2721300f70964ffa43dbfaf986fef7e70c8, commit: "outside the repository"}
  - {file: "/Users/jnskm/Documents/JNSKM/JNSKM_YouTube/DDD/Christian_Songs/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5.011.png", sha256: a2d5b9c7ab41075bd4347559194efa0312e28b3dffc7b028b7dc807d73f9e09b, commit: "outside the repository"}
  - {file: "/Users/jnskm/Documents/JNSKM/JNSKM_YouTube/DDD/Christian_Songs/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5.012.png", sha256: b665d513986ad2e75c174839141a32ab2446c0e3511ade43b06c952a68a9ed6b, commit: "outside the repository"}
  - {file: "/Users/jnskm/Documents/JNSKM/JNSKM_YouTube/DDD/Christian_Songs/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5.013.png", sha256: f20e2f52e7dfb71926db17848481b0e399e286e6377ec1f87a10ec9406a36810, commit: "outside the repository"}
  - {file: "/Users/jnskm/Documents/JNSKM/JNSKM_YouTube/DDD/Christian_Songs/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5.014.png", sha256: 272826dc0ff93d5910d792567b34c4cd65b792a3916cec11790f5acc8fbf8de0, commit: "outside the repository"}
  - {file: "/Users/jnskm/Documents/JNSKM/JNSKM_YouTube/DDD/Christian_Songs/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5.015.png", sha256: 1a58f15e1ab11ed33e50fc13aada56ca6fea35ef11456726f3e073de952d2ce5, commit: "outside the repository"}
  - {file: "/Users/jnskm/Documents/JNSKM/JNSKM_YouTube/DDD/Christian_Songs/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5.016.png", sha256: 2a8ad4eaefcad080069f07dfd1e56694cf1d7f92a202b3caa79ff32fb8c3e1d6, commit: "outside the repository"}
  - {file: "/Users/jnskm/Documents/JNSKM/JNSKM_YouTube/DDD/Christian_Songs/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5.017.png", sha256: e708352e17a6ce6c7886f6f8e540bd6266e5dda74835f3ce9b442ec7ef94c3e0, commit: "outside the repository"}
  - {file: "/Users/jnskm/Documents/JNSKM/JNSKM_YouTube/DDD/Christian_Songs/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5.018.png", sha256: 62d470b709e91722f33fb5de646afbc1c55d73c1fdadbf6fd03de29c7a759071, commit: "outside the repository"}
  - {file: "/Users/jnskm/Documents/JNSKM/JNSKM_YouTube/DDD/Christian_Songs/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5.019.png", sha256: bc48f3b75a146aacda51d309d5f8a0eeb78b1dddac0ec7eb9b5d628d3d886772, commit: "outside the repository"}
  - {file: "/Users/jnskm/Documents/JNSKM/JNSKM_YouTube/DDD/Christian_Songs/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5.020.png", sha256: 672f71640d393fe7d767bf12e9036cf68c598a46305b666d942ed6113a1bace0, commit: "outside the repository"}
  - {file: "/Users/jnskm/Documents/JNSKM/JNSKM_YouTube/DDD/Christian_Songs/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5.021.png", sha256: a6c7cc0596d2e9100d4a5d2e382e7a08c8d6954e4522f98e0922c084da5c59bc, commit: "outside the repository"}
  - {file: "/Users/jnskm/Documents/JNSKM/JNSKM_YouTube/DDD/Christian_Songs/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5.022.png", sha256: 99e58440201a3b58e7c230e48e1135964a5c851b16c276440b08d296f17536d8, commit: "outside the repository"}
  - {file: "/Users/jnskm/Documents/JNSKM/JNSKM_YouTube/DDD/Christian_Songs/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5.023.png", sha256: b665d513986ad2e75c174839141a32ab2446c0e3511ade43b06c952a68a9ed6b, commit: "outside the repository"}
  - {file: "/Users/jnskm/Documents/JNSKM/JNSKM_YouTube/DDD/Christian_Songs/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5.024.png", sha256: f20e2f52e7dfb71926db17848481b0e399e286e6377ec1f87a10ec9406a36810, commit: "outside the repository"}
  - {file: "/Users/jnskm/Documents/JNSKM/JNSKM_YouTube/DDD/Christian_Songs/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5.025.png", sha256: 272826dc0ff93d5910d792567b34c4cd65b792a3916cec11790f5acc8fbf8de0, commit: "outside the repository"}
  - {file: "/Users/jnskm/Documents/JNSKM/JNSKM_YouTube/DDD/Christian_Songs/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5.026.png", sha256: 48abf984cb904ce45ebf0381ea04b49fac856c80ba513b5b16cb885507a467d1, commit: "outside the repository"}
  - {file: "/Users/jnskm/Documents/JNSKM/JNSKM_YouTube/DDD/Christian_Songs/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5/Christian_Songs_Exactly_As_You_Are_inspired_by_Ephesians_1_4-5.027.png", sha256: 68cfa1e7cca9abf6d16e83294174e0fb5dc89960b42b5ea8c4b9cadfb50d50f8, commit: "outside the repository"}
method: |
  Prompt, in summary (the full text is in the workflow script): check covers, verse texts, iTunes and Spotify data, and the lyrics.
  1. Contact sheets of the 22 covers were read as images and compared with title and reference.
  2. Verse texts were compared by script with ebible.org and scrollmapper ASV, ignoring square brackets, apostrophe style and spacing.
  3. The iTunes lookup was fetched and compared by script; check_spotify_links.py was run; oembed titles were fetched for all 22 pages.
  4. The 27 slides were read as images and compared with the lyrics.
  Scripts and downloads: /private/tmp/claude-501/s/398902232225/scratchpad/39a-verify-song-content
verification: not verified by a second agent
limits: |
  - Whether the lyrics match the sung audio; they were compared with the slides only.
  - A printed 1901 ASV; the comparison used two digital texts, with square brackets and apostrophe style ignored.
  - Whether the links open in a browser; Spotify titles came from the oembed endpoint and Apple data from the iTunes lookup.
  - The rendered site; no Jekyll build was run in this check.
  - Verse text typed on pages from before these commits, except a search for the errors found in scripture.json.
  - The other differences between scripture.json and ebible.org (17 verses differ in total) were not judged one by one; some are psalm headings that ebible.org includes in verse 1.
supersedes: none
---

## VERDICT UP FRONT

One defect in the checked content: _music/god-with-us.md:14 has the heading of Psalm 17 after Psalm 16:11. The other checked content matches: 22 covers (title; reference on 21, none on Literally Serious), 20 of 21 new verse texts plus Ephesians 1:4-5, 22 iTunes titles, links and dates, 22 Spotify titles, and all 24 lyric stanzas. The same source error is in four scripture.json entries, and two older pages have a wrong word in a verse.

## Results

| Check | Result |
|---|---|
| 1. Covers | 22 of 22 titles match (covers use other capitalization); 21 of 21 references match; Literally Serious has none on cover or page |
| 2. Verses | 20 of 21 new pages and Ephesians 1:4-5 equal both sources; Psalm 16:11 differs |
| 3. iTunes | 22 of 22 titles, links and dates equal; 76 albums returned |
| 3. Spotify | check_spotify_links.py exit 0, 76 equal, 0 differ; 22 of 22 oembed titles equal |
| 4. Lyrics | Slides 003 to 026 equal the 24 stanzas in order, Korean text and repeats included; slide 002 is blank, 001 and 027 are title slides |

## Findings

### 1. god-with-us.md: the heading of Psalm 17 follows the text of Psalm 16:11

- True: yes
- Evidence: _music/god-with-us.md:14 ends 'pleasures for evermore. Psalm 17 A Prayer of David.' ebible.org and scrollmapper ASV texts both end at 'evermore.' bible-api.com returns the extra words in the text of Psalm 16:11, and data/library/scripture.json (lines 1910, 1917), which 38_make_release_pages.py reads, contains them.
- Effect: If published, the God With Us page shows words that are not part of Psalm 16:11. The other 20 new pages with a verse are not affected.
- Fix: Delete ' Psalm 17 A Prayer of David.' from _music/god-with-us.md:14.

### 2. scripture.json holds the next psalm's heading in four last verses

- True: yes
- Evidence: All 157 ASV verse entries in data/library/scripture.json were compared with ebible.org. Psalm 16:11, 23:6, 46:11 and 100:5 end with the heading of Psalm 17, 24, 47 and 101. The same text is in data/library/library.json.
- Effect: data/library/ is excluded from the site build, and in the searched site files only god-with-us.md contains such a heading. A page or script that later copies these entries will repeat the error.
- Fix: Correct the four entries, and remove a trailing 'Psalm N ...' heading where scripts store text from bible-api.com. Rebuild library.json afterwards.

### 3. Two older pages have wrong words in the ASV text (outside commits 36 and 38)

- True: yes
- Evidence: _music/forgiven.md:17 has 'taken it out that way'; both ASV sources have 'taken it out of the way' (Colossians 2:14). _music/more-than-sparrows.md:13 has 'much more value then they'; both have 'than they' (Matthew 6:26). scripture.json also has 'KINGS OF KINGS' for Revelation 19:16, where ebible.org has 'KING OF KINGS'; the search found that wording on no page.
- Effect: Two song pages show a wrong word in a verse. Not caused by the commits under check.
- Fix: Correct the two pages and the three scripture.json entries.
