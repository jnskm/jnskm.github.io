---
task: site-fixes
chunk: 38 pages-for-22-releases
version: V01
description: Song pages and covers for the 22 singles that are on Spotify and Apple Music but had no page.
status: done
created: 2026-12-24 09:50
started: 2026-12-24 09:49
finished: 2026-12-24 09:52
produced_by: {session: 44bd8422-5731-4d28-b585-b02ba0981077, model: claude-opus-5-6, how: inline, tools: [Bash, Read]}
inputs:
  - {file: work/site-fixes/26-spotify-public-singles-V01.txt, sha256: ac804366ca07b4221ede087dd4db709360b060145ea185870d224161f1784f2d, commit: 5e6bdf1}
  - {file: data/library/scripture.json, sha256: 3892a5bf7a0b86fa18110b5dd891dd78a797eb9f80294d96b95ee4a1a8ea3055, commit: a46868c}
  - {file: "iTunes lookup, artist 1800973059, fetched 2026-12-24", sha256: 9050ef72826448aad122455d96e30cdce6f73e864d4a1fac6801d8cbcb4719d8, commit: not committed}
  - {file: "bible-api.com, ASV text of Mark 12:44, Proverbs 29:25, Micah 6:8, Luke 22:42, 2 Corinthians 4:17-18, Isaiah 43:1", commit: not committed}
method: |
  38_make_release_pages.py writes each page. Title, date (Apple release date), Apple link and cover come
  from the iTunes lookup; the Spotify link from the chunk 26 list; the Bible reference was read from the
  cover image. Owner decision 2026-12-24, answer 3 ("Yes. YouTube (not Music) and Spotify do not have
  the same list of songs.").
verification: check_spotify_links.py reports 76 of 76 releases with an equal link. Site build and independent check are in chunk 39.
limits: |
  No YouTube or YouTube Music links were looked up. Inspiration and lyrics are placeholders, which the public
  build leaves out. "Literally Serious" has no Bible reference on its cover. data/library/ was not rebuilt, so the
  22 songs have no themes and are in no playlist. A rebuild will find two local songs with the slug
  "you-see-me" (Isaiah 43:1, released; Psalm 139:1-2, Breakthru Me&You) and would mark both as released.
supersedes: none
---
Cover files (source: Apple Music artwork of each release, 1000x1000):

| File | Bytes | sha256 | Source |
|---|---|---|---|
| `assets/images/music/all-i-got.jpg` | 45283 | 2d828380e8c1e8dc2fec5496c73d98430a2fd223485d1939569746fe5eb7f60a | https://is1-ssl.mzstatic.com/image/thumb/Music221/v4/d7/50/1a/d7501ae8-e6e9-f2cf-6a47-802d5da84add/artwork.jpg/1000x1000bb.jpg |
| `assets/images/music/check-the-heart.jpg` | 44198 | c4a6ae80b0524d85461d165dc517419dba54897c87b1a0ccf3f4d80c72417ec5 | https://is1-ssl.mzstatic.com/image/thumb/Music221/v4/62/f7/26/62f72642-aab7-4802-ef13-4fc7a43ed552/artwork.jpg/1000x1000bb.jpg |
| `assets/images/music/either-way.jpg` | 53751 | ea5d23f33a8cf167bb81c83bcc20a3ac625019fe66fdc6797ef2a10bf7ece38c | https://is1-ssl.mzstatic.com/image/thumb/Music221/v4/af/84/d5/af84d50a-d079-ec51-ef8e-37a4b3dfb0df/artwork.jpg/1000x1000bb.jpg |
| `assets/images/music/everything-to-me.jpg` | 61270 | 33dccbc426f48c016f3e362f1c8829e14e2dfa3eeda7a4659b69cfd1d18278b4 | https://is1-ssl.mzstatic.com/image/thumb/Music211/v4/e0/f1/65/e0f16523-1383-1e64-db9d-d2de86648ed9/artwork.jpg/1000x1000bb.jpg |
| `assets/images/music/god-with-us.jpg` | 50691 | 60bbdffe49baa1c9ec99c316ecf4d99bec5ad962fbfe63e1eb5d7571d830e665 | https://is1-ssl.mzstatic.com/image/thumb/Music221/v4/b8/47/c1/b847c144-2374-a589-18cb-4e668f24c243/artwork.jpg/1000x1000bb.jpg |
| `assets/images/music/gods-got-me.jpg` | 49676 | c67bdd1f46a296b172001641cc0ce7e3cb8076d0fd04f12111c6c3d6d64be3a6 | https://is1-ssl.mzstatic.com/image/thumb/Music211/v4/ec/17/17/ec171718-b60e-aec8-d628-0a18371b81a3/artwork.jpg/1000x1000bb.jpg |
| `assets/images/music/in-his-love.jpg` | 52536 | 4c4c9bf6882cf755a2b5ffff7e12c9b645196f5467c00b183d595e53425ae62b | https://is1-ssl.mzstatic.com/image/thumb/Music211/v4/77/1a/7d/771a7dbf-271b-8859-222e-dee6dd0c4cc3/artwork.jpg/1000x1000bb.jpg |
| `assets/images/music/keep-going.jpg` | 53946 | e2bf857e752ca46fdb93d24976ef05dd47c3f745cbf2c1a8a76561db03946d7d | https://is1-ssl.mzstatic.com/image/thumb/Music211/v4/c8/db/d8/c8dbd8d4-5afd-5e79-a322-03f9869779d7/artwork.jpg/1000x1000bb.jpg |
| `assets/images/music/lean.jpg` | 41214 | a5db47502491eb2717025b4387024a0442c5de151098f904a811c71237a0cac9 | https://is1-ssl.mzstatic.com/image/thumb/Music211/v4/a8/00/5f/a8005f3e-df51-f69d-473b-a06af036961a/artwork.jpg/1000x1000bb.jpg |
| `assets/images/music/life-will-change.jpg` | 61838 | e38e62741f027422fb1c5e3385b92ed9d4c7a0b9336b1b110d4275cbc59e490d | https://is1-ssl.mzstatic.com/image/thumb/Music221/v4/88/74/4d/88744d90-99ed-9ca4-d4cc-85f9881b0504/artwork.jpg/1000x1000bb.jpg |
| `assets/images/music/literally-serious.jpg` | 253488 | a5f665c6243060a1736adbe2c2449684e3a96c308182b1953dd33c5eab897c5e | https://is1-ssl.mzstatic.com/image/thumb/Music221/v4/ab/5c/9f/ab5c9f29-8375-098b-66bc-dbcefb6c48cb/artwork.jpg/1000x1000bb.jpg |
| `assets/images/music/look-to-jesus.jpg` | 50354 | 1ef2e185b25f5508ae2d51675f621b118711c07b653c10dbd4483ee9962bc9f4 | https://is1-ssl.mzstatic.com/image/thumb/Music221/v4/66/99/6f/66996f4a-3f3c-9152-c61a-6046783f4f5e/artwork.jpg/1000x1000bb.jpg |
| `assets/images/music/love-is-not-easy.jpg` | 55803 | 591a0494c77399586a11ce3606e221f65a1f089153ee1f838434c6010bad9aad | https://is1-ssl.mzstatic.com/image/thumb/Music211/v4/0f/be/e8/0fbee8a8-c4f6-db52-e9b5-c64c2659f0a9/artwork.jpg/1000x1000bb.jpg |
| `assets/images/music/need-time-alone.jpg` | 43312 | 7723aa010602cd2258aa924c5f8a0452aa61c9308e606a5a1ffee568ae44da58 | https://is1-ssl.mzstatic.com/image/thumb/Music221/v4/4a/9b/91/4a9b9146-ce04-385a-98c1-34a1f75dc155/artwork.jpg/1000x1000bb.jpg |
| `assets/images/music/new-perspective.jpg` | 63101 | 12d41e6b1f7c780a148d9fc3a1c9d24e2394c13afcc7298da8e1fd81a95bb3ac | https://is1-ssl.mzstatic.com/image/thumb/Music221/v4/f5/8d/c2/f58dc290-4ac7-415f-0170-52fcc4742f72/artwork.jpg/1000x1000bb.jpg |
| `assets/images/music/not-my-will.jpg` | 54420 | ef20811e27409afc29eac555f4a6d5a5bacb643ea368b38009c0ac28223aa42b | https://is1-ssl.mzstatic.com/image/thumb/Music221/v4/14/8a/bc/148abc0a-197d-f194-2b03-616dfce2aa1c/artwork.jpg/1000x1000bb.jpg |
| `assets/images/music/real-love.jpg` | 49403 | 0fa6f8f545c7f46a794d9e9f65722d62fdb1ddab9084941c62615a9ce3706bf0 | https://is1-ssl.mzstatic.com/image/thumb/Music221/v4/5a/5f/45/5a5f45d9-d8eb-9863-712d-36a401ebd2e1/artwork.jpg/1000x1000bb.jpg |
| `assets/images/music/set-free.jpg` | 48990 | aae89734fba5073c9659e1effd655489baca091f975438ab5ac7b94ccbc3dc8b | https://is1-ssl.mzstatic.com/image/thumb/Music221/v4/2a/b0/70/2ab07004-e6d4-9eac-ef32-dab6484a4bae/artwork.jpg/1000x1000bb.jpg |
| `assets/images/music/show-up.jpg` | 44932 | e7ea495ae6a3c9a28c4b45edfed59d0b8b9114c669cd40662a0d2ad03975ddd9 | https://is1-ssl.mzstatic.com/image/thumb/Music211/v4/99/6b/51/996b5108-2f60-5345-c3d3-f9c97bdf8abd/artwork.jpg/1000x1000bb.jpg |
| `assets/images/music/unlovable.jpg` | 51276 | 2cb1d0c20e8e34adb8afcd689225d220f8028ea22a4bdf1d0b49ba56a8f86667 | https://is1-ssl.mzstatic.com/image/thumb/Music211/v4/76/fd/61/76fd616c-7e6f-c79c-1537-a49f546681cc/artwork.jpg/1000x1000bb.jpg |
| `assets/images/music/walk-humbly.jpg` | 47027 | 30728ede80255ab9dee0a693f7a41301368509425e3a967d83273d9c8b199976 | https://is1-ssl.mzstatic.com/image/thumb/Music221/v4/35/9a/98/359a9859-c4f2-372a-7ccb-58104acdf444/artwork.jpg/1000x1000bb.jpg |
| `assets/images/music/you-see-me.jpg` | 44615 | 5000b7d90dfcda70ed9e204a53d672a9917297a42f09363a5803ec93a2006535 | https://is1-ssl.mzstatic.com/image/thumb/Music221/v4/d1/75/d1/d175d13f-4016-03e8-5236-7376e5af96f2/artwork.jpg/1000x1000bb.jpg |
